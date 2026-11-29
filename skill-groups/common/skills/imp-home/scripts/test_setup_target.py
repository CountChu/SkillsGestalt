#!/usr/bin/env python3
"""Test setup_target.py, the setup tool of the imp-home skill.

The cases make a workspace and a skill config in a new temporary directory, and run the script in
this process with that skill config in place of the one of the skill. setup must write the target
frame and its lifecycle record, and it must refuse a target that has a lifecycle record, for
example one after the first update. The imp-home README.md gives this check.

The test does not examine the refusal of gen after the first update: SKILL.md gives that rule,
and no script does it.

Run it after a change to setup_target.py:

  python3 test_setup_target.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directory it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import contextlib, importlib.util, io, json, shutil, sys, tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'setup_target.py'

SKILL_CONFIG = '''homes:
  demo:
    title: Demo Hub
    port: 4999
    links:
      - label: Docs
        href: https://example.com/
      - label: Share
        href: file:///share/index.html
apps:
  notes:
    label: Notes
    href: /notes/
    appDir: apps/notes
    skill: imp-app
'''


def load(skill_dir):
    spec = importlib.util.spec_from_file_location('setup_target', SCRIPT)
    st = importlib.util.module_from_spec(spec); spec.loader.exec_module(st)
    st.SKILL_DIR = str(skill_dir)
    st.SKILL_CONFIG = str(skill_dir / 'config.yaml')
    return st


def run(st, *args):
    argv, out, code = sys.argv, io.StringIO(), 0
    sys.argv = ['setup_target.py', *args]
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = st.main()
    except SystemExit as e:
        code = e.code
    finally:
        sys.argv = argv
    if isinstance(code, str):
        out.write(code)
        code = 1
    return code, out.getvalue()


def files(d):
    return sorted((p.relative_to(d).as_posix(), p.read_bytes()) for p in d.rglob('*') if p.is_file())


results = []
top = Path(tempfile.mkdtemp()).resolve()
root, skill = top / 'ws', top / 'ws/skill'
skill.mkdir(parents=True)
(root / 'config.yaml').write_text('skillGroups:\n  common: skill-groups/common\n', encoding='utf-8')
(skill / 'config.yaml').write_text(SKILL_CONFIG, encoding='utf-8')
st = load(skill)

code, out = run(st, '--hub', 'demo', '--target', 'hubs/demo', '--root', str(root), '--mount', 'notes')
t = root / 'hubs/demo'
try:
    cfg = json.loads((t / 'app.config.json').read_text(encoding='utf-8'))
    rec = json.loads((t / '.imp-home.json').read_text(encoding='utf-8'))
except (OSError, ValueError):
    cfg, rec = {}, {}
results.append(('correct: setup writes the target frame, and no server.js',
                code == 0 and sorted(p.name for p in t.iterdir()) == ['.imp-home.json', 'README.txt', 'app.config.json', 'public', 'start.cmd'], out))
results.append(('the app config has the seed entry, and the --mount after its links',
                cfg.get('title') == 'Demo Hub' and cfg.get('port') == 4999
                and [l['label'] for l in cfg.get('links', [])] == ['Docs', 'Share', 'Notes']
                and cfg['links'][2].get('mount', {}).get('appDir') == str((root / 'apps/notes').resolve()), out))
results.append(('the lifecycle record gives the phase setup and one history item',
                rec.get('hub') == 'demo' and rec.get('phase') == 'setup' and [h['command'] for h in rec.get('history', [])] == ['setup'], out))
results.append(('README.txt names the file:// link and the mount that has no app.js',
                'This frame has 1 such link: Share.' in (t / 'README.txt').read_text(encoding='utf-8')
                and '1 of them has no app.js yet: Notes.' in (t / 'README.txt').read_text(encoding='utf-8'), out))

before = files(t)
code, out = run(st, '--hub', 'demo', '--target', 'hubs/demo', '--root', str(root))
results.append(('incorrect: a second setup is refused, and names the next command gen',
                code == 1 and "is already set up - it is in phase 'setup'" in out and 'The command that follows is `gen`.' in out
                and files(t) == before, out))

rec['phase'] = 'update'
rec['history'] += [{'command': 'gen', 'at': 'x'}, {'command': 'update', 'at': 'y'}]
(t / '.imp-home.json').write_text(json.dumps(rec), encoding='utf-8')
before = files(t)
code, out = run(st, '--hub', 'demo', '--target', 'hubs/demo', '--root', str(root))
results.append(('incorrect: setup after the first update is refused, and names the next command update',
                code == 1 and "it is in phase 'update'" in out and 'The command that follows is `update`.' in out
                and files(t) == before, out))

code, out = run(st, '--target', 'hubs/other', '--root', str(root))
results.append(('incorrect: no --hub is refused, and names the hubs', code == 1 and 'no --hub given' in out and 'configured hubs: demo' in out, out))
code, out = run(st, '--hub', 'nope', '--target', 'hubs/other', '--root', str(root))
results.append(('incorrect: a hub that is not in homes is refused', code == 1 and "'nope' is not a key of `homes`" in out, out))
code, out = run(st, '--hub', 'demo', '--target', 'hubs/other', '--root', str(root), '--mount', 'nope')
results.append(('incorrect: a --mount that is not in apps is refused', code == 1 and "--mount 'nope' is not a key of `apps`" in out, out))
code, out = run(st, '--hub', 'demo', '--target', 'skill/frame', '--root', str(root))
results.append(('incorrect: a target in the directory of the skill is refused',
                code == 1 and "refusing to frame the skill's own directory" in out and not (skill / 'frame').exists(), out))
results.append(('a refused setup makes no target', not (root / 'hubs/other').exists(), ''))
shutil.rmtree(top)

bad = 0
for name, ok, out in results:
    print(f'{"[PASS]" if ok else "[FAIL]"} {name}')
    if not ok:
        bad += 1
        print('     ' + out.replace('\n', '\n     '))
print(f'{len(results) - bad} of {len(results)} cases passed')
sys.exit(1 if bad else 0)
