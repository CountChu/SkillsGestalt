#!/usr/bin/env python3
"""Test the scripts of the reduce-md skill in a new temporary workspace.

Each case makes a workspace with a config.yaml and a small Markdown file - a frontmatter, headings, an
item with a bold first line and a line below it, a fenced block and a table - and runs list_lines.py,
make_review.py, apply_cuts.py and, when node is on the PATH, review_server.js on it. It compares the
exit status, a line of the output and the files with the case, and removes the workspace after it.

  python3 test_reduce_md.py

Every case prints one line, [PASS] or [FAIL], each failure followed by what the scripts gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import json, re, shutil, subprocess, sys, tempfile, time, urllib.parse, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
PY = sys.executable
DOC = """---
name: demo
---

# demo

## Rules

- **Keep the file short.**
  A long file costs tokens in each run.
- Write one sentence on each line.

```
- not a line to mark
```

| a | b |
| --- | --- |

## Steps

Run the check.
"""


def ws():
    d = Path(tempfile.mkdtemp())
    (d / 'config.yaml').write_text('skillGroups:\n  common: skill-groups/common\n', encoding='utf-8')
    (d / 'demo.md').write_text(DOC, encoding='utf-8')
    return d


def run(d, script, *args):
    r = subprocess.run([PY, str(HERE / script), *args, '--root', str(d)], capture_output=True, text=True, cwd=d)
    return r.returncode, r.stdout + r.stderr


def listed(d):
    code, out = run(d, 'list_lines.py', '--file', 'demo.md', '--run', '261129.1')
    return code, out, json.loads((d / 'checkpoints/reduce-md/261129.1/lines.json').read_text(encoding='utf-8'))


def marks(d, data, override=None):
    wd = d / 'checkpoints/reduce-md/261129.1'
    for p in data['parts']:
        rows = [r for r in data['lines'] if r['part'] == p['n']]
        out = []
        for r in rows:
            m = {'line': r['n'], 'mark': 'keep-rule', 'source': '', 'confidence': 'high', 'note': ''}
            if r['text'].startswith('- **Keep'):
                m.update(mark='cut-restated', source='demo.md:20')
            if r['text'].startswith('  A long file'):
                m.update(mark='cut-idle')
            out.append({**m, **(override or {}).get(r['n'], {})})
        (wd / f"marks-{p['n']}.json").write_text(json.dumps(out), encoding='utf-8')


def case_list(d):
    code, out, data = listed(d)
    ns = [r['n'] for r in data['lines']]
    item = next(r for r in data['lines'] if r['text'].startswith('- **Keep'))
    ok = code == 0 and ns == [9, 10, 11, 22] and item['below'] == [10] and data['line_count'] == len(DOC.split('\n'))
    return ok, out + json.dumps(data['lines'])


def case_build_fail(d):
    _, _, data = listed(d)
    marks(d, data, {9: {'source': ''}})
    code, out = run(d, 'make_review.py', 'build', '--run', '261129.1')
    return code == 1 and 'a cut-restated mark gives its source' in out, out


def case_build_and_cut(d):
    _, _, data = listed(d)
    marks(d, data)
    c1, o1 = run(d, 'make_review.py', 'build', '--run', '261129.1')
    wd = d / 'checkpoints/reduce-md/261129.1'
    (wd / 'review-status.json').write_text(json.dumps({'ticks': [9, 11]}), encoding='utf-8')
    c2, o2 = run(d, 'make_review.py', 'selections', '--run', '261129.1', '--json')
    sel = json.loads(o2) if c2 == 0 else {}
    c3, o3 = run(d, 'apply_cuts.py', '--run', '261129.1')
    left = (d / 'demo.md').read_text(encoding='utf-8')
    page = (wd / 'review.html').read_text(encoding='utf-8') if (wd / 'review.html').is_file() else ''
    ok = (c1 == 0 and all(f"'{k}'" in page for k in ('cut-restated', 'cut-enforced', 'cut-idle', 'keep-rule', 'keep-reason',
                                                     'keep-example', 'fix-conflict')) and 'id="legend"' in page and sel.get('cut') == [9, 10] and sel.get('refused') == [11]
          and c3 == 0 and 'Keep the file short' not in left and 'A long file' not in left and 'one sentence' in left)
    return ok, o1 + o2 + o3


def case_cut_refused(d):
    _, _, data = listed(d)
    marks(d, data)
    run(d, 'make_review.py', 'build', '--run', '261129.1')
    wd = d / 'checkpoints/reduce-md/261129.1'
    (wd / 'review-status.json').write_text(json.dumps({'ticks': [9]}), encoding='utf-8')
    (d / 'demo.md').write_text(DOC.replace('Keep the file short', 'Keep it short'), encoding='utf-8')
    code, out = run(d, 'apply_cuts.py', '--run', '261129.1')
    return code == 1 and 'not the line that Step 1 listed' in out and 'Keep it short' in (d / 'demo.md').read_text(encoding='utf-8'), out


def case_blank_lines(d):
    _, _, data = listed(d)
    marks(d, data, {22: {'mark': 'cut-idle', 'source': ''}})
    run(d, 'make_review.py', 'build', '--run', '261129.1')
    wd = d / 'checkpoints/reduce-md/261129.1'
    (wd / 'review-status.json').write_text(json.dumps({'ticks': [22]}), encoding='utf-8')
    code, out = run(d, 'apply_cuts.py', '--run', '261129.1')
    left = (d / 'demo.md').read_text(encoding='utf-8')
    return code == 0 and left.endswith('## Steps\n') and '\n\n\n' not in left, out + repr(left[-40:])


def page_data(wd):
    h = (wd / 'review.html').read_text(encoding='utf-8')
    return json.loads(re.search(r'const DATA = (.*?);\n', h).group(1))


def case_pairs(d):
    _, _, data = listed(d)
    marks(d, data, {11: {'mark': 'cut-restated', 'source': 'demo.md:22'}, 22: {'mark': 'cut-restated', 'source': 'demo.md:11'}})
    c1, o1 = run(d, 'make_review.py', 'build', '--run', '261129.1')
    wd = d / 'checkpoints/reduce-md/261129.1'
    page = page_data(wd) if c1 == 0 else {}
    (wd / 'review-status.json').write_text(json.dumps({'ticks': [11, 22]}), encoding='utf-8')
    c2, o2 = run(d, 'make_review.py', 'selections', '--run', '261129.1', '--json')
    sel = json.loads(o2) if c2 == 0 else {}
    ok = (c1 == 0 and page.get('pairs') == [[11, 22]] and 11 not in page['defaults'] and 22 in page['defaults']
          and sel.get('both_cut') == [[11, 22]])
    return ok, o1 + o2


def case_fix_below(d):
    _, _, data = listed(d)
    marks(d, data, {10: {'mark': 'fix-conflict', 'source': 'demo.md:22'}})
    c1, o1 = run(d, 'make_review.py', 'build', '--run', '261129.1')
    wd = d / 'checkpoints/reduce-md/261129.1'
    page = page_data(wd) if c1 == 0 else {}
    first = next((r for r in page.get('rows', []) if r['n'] == 9), {})
    (wd / 'review-status.json').write_text(json.dumps({'ticks': [9]}), encoding='utf-8')
    c2, o2 = run(d, 'make_review.py', 'selections', '--run', '261129.1', '--json')
    sel = json.loads(o2) if c2 == 0 else {}
    c3, o3 = run(d, 'apply_cuts.py', '--run', '261129.1')
    left = (d / 'demo.md').read_text(encoding='utf-8')
    ok = (c1 == 0 and first.get('tickable') is False and 9 not in page['defaults'] and sel.get('refused') == [9]
          and sel.get('cut') == [] and c3 == 1 and left == DOC)
    return ok, o1 + o2 + o3


def case_keep_below(d):
    _, _, data = listed(d)
    marks(d, data, {10: {'mark': 'keep-reason', 'source': ''}})
    c1, o1 = run(d, 'make_review.py', 'build', '--run', '261129.1')
    wd = d / 'checkpoints/reduce-md/261129.1'
    page = page_data(wd) if c1 == 0 else {}
    first = next((r for r in page.get('rows', []) if r['n'] == 9), {})
    (wd / 'review-status.json').write_text(json.dumps({'ticks': [9]}), encoding='utf-8')
    c2, o2 = run(d, 'make_review.py', 'selections', '--run', '261129.1')
    c3, o3 = run(d, 'apply_cuts.py', '--run', '261129.1')
    left = (d / 'demo.md').read_text(encoding='utf-8')
    ok = (c1 == 0 and first.get('tickable') is False and 9 not in page['defaults'] and c2 == 0
          and 'refused L9: L10 below it is keep-reason' in o2 and c3 == 1 and left == DOC)
    return ok, o1 + o2 + o3


def case_chain(d):
    _, _, data = listed(d)
    chain = {9: {'source': 'demo.md:11'}, 11: {'mark': 'cut-restated', 'source': 'demo.md:22'},
             22: {'mark': 'cut-idle', 'source': ''}}
    marks(d, data, chain)
    c1, o1 = run(d, 'make_review.py', 'build', '--run', '261129.1')
    wd = d / 'checkpoints/reduce-md/261129.1'
    page = page_data(wd) if c1 == 0 else {}
    (wd / 'review-status.json').write_text(json.dumps({'ticks': [9, 11, 22]}), encoding='utf-8')
    c2, o2 = run(d, 'make_review.py', 'selections', '--run', '261129.1', '--json')
    sel = json.loads(o2) if c2 == 0 else {}
    c3, o3 = run(d, 'apply_cuts.py', '--run', '261129.1')
    refused = (d / 'demo.md').read_text(encoding='utf-8') == DOC
    (wd / 'review-status.json').write_text(json.dumps({'ticks': [9, 22]}), encoding='utf-8')
    c4, o4 = run(d, 'apply_cuts.py', '--run', '261129.1')
    left = (d / 'demo.md').read_text(encoding='utf-8')
    ok = (c1 == 0 and page['defaults'] == [9, 10, 22] and sel.get('lost') == [[9, 11], [11, 22]] and c3 == 1
          and '[FAIL] L9' in o3 and refused and c4 == 0 and 'Keep the file short' not in left and 'one sentence' in left)
    return ok, o1 + o2 + o3 + o4


def case_chain_below(d):
    _, _, data = listed(d)
    marks(d, data, {22: {'mark': 'cut-restated', 'source': 'demo.md:10'}})
    run(d, 'make_review.py', 'build', '--run', '261129.1')
    wd = d / 'checkpoints/reduce-md/261129.1'
    (wd / 'review-status.json').write_text(json.dumps({'ticks': [9, 22]}), encoding='utf-8')
    c2, o2 = run(d, 'make_review.py', 'selections', '--run', '261129.1', '--json')
    sel = json.loads(o2) if c2 == 0 else {}
    c3, o3 = run(d, 'apply_cuts.py', '--run', '261129.1')
    ok = sel.get('lost') == [[22, 10]] and c3 == 1 and (d / 'demo.md').read_text(encoding='utf-8') == DOC
    return ok, o2 + o3


NUM = """# demo

1. **Locate.**
   Name the files.
2. **Change.**
   Make the edit.
3. **Test.**
4. **Prove.**
"""


def case_renumber(d):
    (d / 'demo.md').write_text(NUM, encoding='utf-8')
    _, _, data = listed(d)
    wd = d / 'checkpoints/reduce-md/261129.1'
    (wd / 'marks-1.json').write_text(json.dumps([{'line': r['n'], 'mark': 'cut-idle', 'source': '', 'confidence': 'high', 'note': ''}
                                                 for r in data['lines']]), encoding='utf-8')
    run(d, 'make_review.py', 'build', '--run', '261129.1')
    (wd / 'review-status.json').write_text(json.dumps({'ticks': [5]}), encoding='utf-8')
    c2, o2 = run(d, 'make_review.py', 'selections', '--run', '261129.1', '--json')
    sel = json.loads(o2) if c2 == 0 else {}
    c3, o3 = run(d, 'apply_cuts.py', '--run', '261129.1')
    left = (d / 'demo.md').read_text(encoding='utf-8')
    ok = (sel.get('renumber') == [7, 8] and c3 == 0
          and left == '# demo\n\n1. **Locate.**\n   Name the files.\n2. **Test.**\n3. **Prove.**\n')
    return ok, o2 + o3 + repr(left)


def case_server(d):
    if shutil.which('node') is None:
        return True, 'node is not on the PATH: skipped'
    _, _, data = listed(d)
    marks(d, data)
    run(d, 'make_review.py', 'build', '--run', '261129.1')
    p = subprocess.Popen(['node', str(HERE / 'review_server.js'), '--workspace', str(d), '--port', '0'],
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    try:
        port = None
        for _ in range(20):
            line = p.stdout.readline()
            m = re.search(r'serving\s+http://127\.0\.0\.1:(\d+)/', line)
            if m:
                port = int(m.group(1))
                break
        if not port:
            return False, 'the server gave no port'
        base = f'http://127.0.0.1:{port}/261129.1/'
        page = urllib.request.urlopen(base).read().decode()
        put = urllib.request.Request(base + 'status', data=json.dumps({'ticks': [9]}).encode(), method='PUT',
                                     headers={'Content-Type': 'application/json'})
        saved = json.loads(urllib.request.urlopen(put).read())
        bad = urllib.request.Request(base + 'status', data=json.dumps({'ticks': [3]}).encode(), method='PUT')
        try:
            urllib.request.urlopen(bad)
            refused = False
        except urllib.error.HTTPError as e:
            refused = e.code == 400
        status = json.loads((d / 'checkpoints/reduce-md/261129.1/review-status.json').read_text(encoding='utf-8'))
        shown = json.loads(urllib.request.urlopen(base + 'file?path=demo.md').read())
        codes = []
        # an absolute path to a file that is there on each system, outside the workspace: this test itself
        for q in (str(Path(__file__).resolve()), '../outside.md', 'checkpoints/reduce-md/261129.1/review.html'):
            try:
                urllib.request.urlopen(base + 'file?path=' + urllib.parse.quote(q))
                codes.append(200)
            except urllib.error.HTTPError as e:
                codes.append(e.code)
        ok = ('reduce-md' in page and '"file": "demo.md"' in page and 'id="panel"' in page and saved.get('saved') == 1
              and refused and status['ticks'] == [9] and shown.get('path') == 'demo.md' and shown['lines'][8].startswith('- **Keep')
              and codes == [403, 404, 403])
        return ok, json.dumps([saved, status, codes])
    finally:
        p.terminate()
        p.wait(timeout=5)


TMP = """# TERMINOLOGY

- **{TERM_1}** — {TERM_1_DEFINITION}

# MUST FOLLOW

- Run the workflow one step at a time, and show the number of each step.
- Run the script `{SCRIPT_PATH_1}` with the `--run` argument.
"""
SKILL = """# demo

## Rules

- Run the workflow one step at a time, and show the number of each step.
- Run the script `go.py` with the `--run` argument.
- **term** — a word.
- Write one sentence on each line.
"""


def case_template(d):
    (d / 'skill-groups/common/templates').mkdir(parents=True)
    (d / 'skill-groups/common/templates/SKILL-tmp.md').write_text(TMP, encoding='utf-8')
    (d / 'skill-groups/common/skills/demo').mkdir(parents=True)
    target = d / 'skill-groups/common/skills/demo/SKILL.md'
    target.write_text(SKILL, encoding='utf-8')
    c0, o0 = run(d, 'list_lines.py', '--file', 'skill-groups/common/skills/demo/SKILL.md', '--run', '261129.1')
    wd = d / 'checkpoints/reduce-md/261129.1'
    data = json.loads((wd / 'lines.json').read_text(encoding='utf-8'))
    tmpl = {r['n']: r.get('template') for r in data['lines']}
    (wd / 'marks-1.json').write_text(json.dumps([{'line': r['n'], 'mark': 'cut-idle', 'source': '', 'confidence': 'high', 'note': ''}
                                                 for r in data['lines']]), encoding='utf-8')
    c1, o1 = run(d, 'make_review.py', 'build', '--run', '261129.1')
    page = page_data(wd) if c1 == 0 else {'defaults': [], 'rows': []}
    (wd / 'review-status.json').write_text(json.dumps({'ticks': [5, 6, 8]}), encoding='utf-8')
    c2, o2 = run(d, 'make_review.py', 'selections', '--run', '261129.1', '--json')
    sel = json.loads(o2) if c2 == 0 else {}
    c3, o3 = run(d, 'apply_cuts.py', '--run', '261129.1')
    left = target.read_text(encoding='utf-8')
    _, _, other = listed(d)
    ok = (c0 == 0 and tmpl == {5: 'skill-groups/common/templates/SKILL-tmp.md:7', 6: 'skill-groups/common/templates/SKILL-tmp.md:8', 7: None, 8: None}
          and page['defaults'] == [7, 8] and 'template 行' in (wd / 'review.html').read_text(encoding='utf-8')
          and sel.get('refused') == [5, 6] and sel.get('cut') == [8] and c3 == 0
          and 'one step at a time' in left and 'one sentence' not in left
          and not any(r.get('template') for r in other['lines']))
    return ok, o0 + o1 + o2 + o3


def run_dir(d, run, files, key='target', target='demo.md'):
    wd = d / 'checkpoints/reduce-md' / run
    wd.mkdir(parents=True, exist_ok=True)
    (wd / 'step_0.yaml').write_text(f"{key}: {target}\nrun: '{run}'\n", encoding='utf-8')
    for f in files:
        (wd / f).write_text('{}\n', encoding='utf-8')


def case_runs(d):
    run_dir(d, '261129.1', ['step_1.yaml', 'step_2.yaml', 'step_3.yaml', 'review.html'])
    run_dir(d, '261129.2', ['step_1.yaml', 'step_2.yaml', 'step_3.yaml', 'review.html', 'review-status.json', 'step_4.yaml'])
    run_dir(d, '261129.10', ['step_1.yaml', 'step_2.yaml'])
    run_dir(d, '261129.3', ['step_1.yaml', 'step_2.yaml', 'step_3.yaml', 'review.html'])
    (d / 'checkpoints/reduce-md/261129.3/step_4.yaml').write_text('stopped: apply_cuts.py refused\n', encoding='utf-8')
    run_dir(d, '261128.5', ['step_1.yaml'], key='target_file')
    run_dir(d, '261130.1', ['step_1.yaml', 'step_2.yaml', 'step_3.yaml', 'review.html'], target='other.md')
    (d / 'checkpoints/reduce-md/notes').mkdir()
    code, out = run(d, 'make_review.py', 'runs', '--file', 'demo.md')
    got = json.loads(out) if code == 0 else []
    ok = (code == 0 and [(r['run'], r['state']) for r in got]
          == [('261129.10', 'marked'), ('261129.3', 'page made'), ('261129.2', 'cut'), ('261129.1', 'page made'), ('261128.5', 'listed')]
          and got[3]['review'] == 'checkpoints/reduce-md/261129.1/review.html' and got[3]['status'] is None
          and got[2]['status'] == 'checkpoints/reduce-md/261129.2/review-status.json'
          and got[1].get('stopped') == 'apply_cuts.py refused' and 'stopped' not in got[3]
          and got[0]['review'] is None and all(r['target'] == 'demo.md' for r in got))
    return ok, out


def case_runs_none(d):
    run_dir(d, '261129.1', ['step_1.yaml'], target='other.md')
    c1, o1 = run(d, 'make_review.py', 'runs', '--file', 'demo.md')
    c2, o2 = run(d, 'make_review.py', 'runs', '--file', str(d / 'other.md'))
    got = json.loads(o2) if c2 == 0 else []
    ok = c1 == 0 and json.loads(o1) == [] and c2 == 0 and [r['run'] for r in got] == ['261129.1']
    return ok, o1 + o2


CASES = [
    ('list_lines.py: only text and list lines, and the line below an item', case_list),
    ('make_review.py build: a cut-restated mark without a source fails', case_build_fail),
    ('make_review.py and apply_cuts.py: a ticked item goes with its line, a keep line is refused', case_build_and_cut),
    ('apply_cuts.py: a line that changed after Step 1 stops the cut', case_cut_refused),
    ('apply_cuts.py: a cut leaves no run of blank lines', case_blank_lines),
    ('make_review.py: of two cut lines that give each other as the source, one is ticked first, and a cut of both is shown', case_pairs),
    ('make_review.py and apply_cuts.py: the first line of an item with a fix-conflict line below it cannot be ticked', case_fix_below),
    ('make_review.py and apply_cuts.py: the first line of an item with a keep line below it cannot be ticked', case_keep_below),
    ('make_review.py and apply_cuts.py: a chain of sources that the cut takes is not ticked first, is shown, and stops the cut', case_chain),
    ('make_review.py and apply_cuts.py: a source that goes with a ticked first line of an item stops the cut', case_chain_below),
    ('make_review.py and apply_cuts.py: the numbered items that stay in a list are numbered again', case_renumber),
    ('list_lines.py, make_review.py and apply_cuts.py: a line of a skill that its template gives cannot be ticked, and a different file is not compared', case_template),
    ('make_review.py runs: the runs of a target file, newest first, each with its state, and a cut that stopped is not cut', case_runs),
    ('make_review.py runs: no run of the file gives an empty list, and an absolute path finds the run', case_runs_none),
    ('review_server.js: it serves the page, saves the ticks, refuses a line that is not markable, and gives only a text file of the workspace', case_server),
]

failed = 0
for name, fn in CASES:
    d = ws()
    try:
        ok, detail = fn(d)
    except Exception as e:   # a case that breaks is a failed case
        ok, detail = False, repr(e)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    print(f'[{"PASS" if ok else "FAIL"}] {name}')
    if not ok:
        failed += 1
        for ln in str(detail).splitlines():
            print(f'    {ln}')
print(f'{len(CASES) - failed} of {len(CASES)} cases passed')
sys.exit(1 if failed else 0)
