#!/usr/bin/env python3
"""Build the review page of the check-rsdc skill, and read the selections that the user made on it.

Step 4 of check-rsdc writes the report of a run twice: in the chat, and as entries.json in the
Checkpoint Dir of the run. This script reads entries.json and writes review.html beside it: one tab for
each checked RSDC, and in each tab the verdict of each check, its notes and one card for each entry
<check>.<n> - Problem and Fix for a direct fix, Original, Problem and Options for a decision entry -
with its severity.
Under the cards, the RSDC and its twin are side by side, each whole in a column that scrolls on its
own; a twin matches its RSDC line for line, so a click on a line reference scrolls the two columns to
that line, and marks it.

A line reference in the text of entries.json is {{en:N}} or {{tw:N}}: line N of the checked RSDC or of
its twin; N-M is a range and N,M a list. Each link of an RSDC that has a twin is followed by a link to
the same line of the other file, such as InvFinSight-RSDC.md:286 (InvFinSight-RSDC-tw.md:286): the line
under the same heading at the same distance from it, which is the same number for a twin written line
for line. An Original line is {"f": "en", "l": N}, and the page shows
the full text of that line, which it reads from the file itself. In a Problem, a Fix and the change of
an option, the lines that start with "- " make a list, and two more spaces before the "-" put a line
under the line above. An entry with options is a decision entry, and an entry without options is a direct
fix. Text in {{ and }} that is not a line reference, a line reference that names no line, an entry
number out of sequence, a severity that is not issue or recommendation, a direct fix without a fix, a
decision entry with fewer than two options or without its original lines or its why, or a best option
that is not one of its options fails the build: the script prints a [FAIL] line for each, and writes no
page.

Each card has a choice, which the user sets with a click: apply (a direct fix), one option letter (a
decision entry), skip, or ? - the user does not follow the entry, and the agent explains it in the chat;
a direct fix with no choice
is applied by default, and the page marks it (預設); a decision entry with no choice is pending.
A card also has a one-line comment. Served by the review server, review_server.js,
the page reads the latest choices of its run, and saves each change to review-status.json in the
Checkpoint Dir; the server is the one writer of that file. Opened as a file, the page says that a
change is not saved. An entry is known by a key made of its RSDC number, its entry number and a hash of
its content, so a choice never moves to an entry that changed.

Usage:
  python make_review.py build --dir <Checkpoint Dir> [--title "<title>"] [--workspace <root>]
  python make_review.py selections --dir <Checkpoint Dir> [--workspace <root>]

build writes review.html from entries.json, and starts the page with the choices of review-status.json
when it exists. selections prints, for each checked RSDC, each entry that has a choice or a comment, and each
direct fix with no choice as apply (default), and
then the selection line, for example `2.1, 4.3(a)`, or `#1 2.1, #2 4.1(a)` for more than one RSDC; it
also prints each entry that has `?`, and the number of direct fixes applied by default and of pending entries.

A relative --dir is read from the workspace root: the directory --workspace names, or else the nearest
directory, from the current directory up, whose config.yaml has skillGroups. Standard library only.
Exit status: 0 done; 1 entries.json does not agree with its rules or names a line that is not there, and
no page is written; 2 a bad argument, a file that cannot be read or parsed, or a relative path with no
workspace root.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import sys
from pathlib import Path

ENTRIES = 'entries.json'
PAGE = 'review.html'
STATUS = 'review-status.json'
REF_RE = re.compile(r'\{\{(en|tw):([0-9][0-9,\-]*)\}\}')
ID_RE = re.compile(r'^([1-8])\.([1-9][0-9]*)$')
LETTERS = 'abcdefghij'
VERDICTS = {'✅', '⚠️', '❌', '➖'}
SEVERITIES = {'issue', 'recommendation'}


def fail(message: str, code: int = 2) -> None:
    print(f'error: {message}', file=sys.stderr)
    sys.exit(code)


def has_skill_groups(directory: Path) -> bool:
    try:
        text = (directory / 'config.yaml').read_text(encoding='utf-8')
    except OSError:
        return False
    return re.search(r'^skillGroups:', text, re.M) is not None


def workspace_root(explicit: str | None) -> Path | None:
    if explicit:
        root = Path(explicit).resolve()
        if not has_skill_groups(root):
            fail(f'--workspace {explicit}: no config.yaml with skillGroups there')
        return root
    here = Path.cwd().resolve()
    for directory in (here, *here.parents):
        if has_skill_groups(directory):
            return directory
    return None


def run_dir(arg: str, workspace: str | None) -> Path:
    path = Path(arg)
    if not path.is_absolute():
        root = workspace_root(workspace)
        if root is None:
            fail(f'--dir {arg} is relative, and no directory from here up has a config.yaml with skillGroups')
        path = root / path
    if not path.is_dir():
        fail(f'--dir {path}: no such directory')
    return path


def read_lines(path: Path) -> list[str]:
    try:
        return path.read_text(encoding='utf-8').splitlines()
    except (OSError, UnicodeDecodeError) as e:
        fail(f'{path}: cannot be read: {e}')
    return []


def read_entries(directory: Path) -> dict:
    try:
        data = json.loads((directory / ENTRIES).read_text(encoding='utf-8'))
    except (OSError, ValueError) as e:
        fail(f'{directory / ENTRIES}: cannot be read: {e}')
    if not isinstance(data, dict) or not isinstance(data.get('rsdcs'), list) or not data['rsdcs']:
        fail(f'{directory / ENTRIES}: no rsdcs list')
    return data


def entry_key(n: int, entry: dict) -> str:
    digest = hashlib.sha1(json.dumps(entry, sort_keys=True, ensure_ascii=False).encode('utf-8')).hexdigest()
    return f'{n}:{entry["id"]}:{digest[:8]}'


def is_decision(entry: dict) -> bool:
    """An entry with options is a decision entry; one without is a direct fix. An old 'type' key is ignored."""
    return 'options' in entry


def choices_of(entry: dict) -> list[str]:
    if is_decision(entry):
        return [o.get('letter', '') for o in entry.get('options', [])] + ['skip', '?']
    return ['apply', 'skip', '?']


def ref_lines(spec: str) -> list[int] | None:
    out = []
    for part in spec.split(','):
        m = re.fullmatch(r'([0-9]+)(?:-([0-9]+))?', part)
        if not m:
            return None
        a, b = int(m.group(1)), int(m.group(2) or m.group(1))
        if a < 1 or b < a:
            return None
        out.extend(range(a, b + 1))
    return out


def texts_of(entry: dict) -> list[str]:
    out = [entry.get('title', ''), entry.get('problem', ''), entry.get('fix', ''), entry.get('why', '')]
    for o in entry.get('options', []):
        out += [o.get('change', ''), o.get('cost', '')]
    return [t for t in out if isinstance(t, str)]


# Every rule that the step gives entries.json; each defect is one [FAIL] line.
def validate(data: dict) -> tuple[list[str], dict]:
    fails: list[str] = []
    files: dict[int, dict[str, list[str]]] = {}
    seen_n = []
    for r in data['rsdcs']:
        n = r.get('n')
        where = f'RSDC #{n}'
        if not isinstance(n, int) or n in seen_n:
            fails.append(f'{where}: n must be a number that no other RSDC has')
            continue
        seen_n.append(n)
        en = Path(str(r.get('rsdc', '')))
        if not en.is_file():
            fails.append(f'{where}: rsdc {en}: no such file')
            continue
        files[n] = {'en': read_lines(en)}
        if r.get('twin'):
            tw = Path(str(r['twin']))
            if not tw.is_file():
                fails.append(f'{where}: twin {tw}: no such file')
            else:
                files[n]['tw'] = read_lines(tw)
        if r.get('verdict') not in VERDICTS:
            fails.append(f'{where}: verdict {r.get("verdict")!r} is not one of ✅ ⚠️ ❌ ➖')
        checks = r.get('checks')
        if not isinstance(checks, list) or [c.get('check') for c in checks] != list(range(1, 9)):
            fails.append(f'{where}: checks must be the eight checks 1 to 8, in sequence')
            continue
        for c in checks:
            cn = c['check']
            if c.get('verdict') not in VERDICTS:
                fails.append(f'{where} check {cn}: verdict {c.get("verdict")!r} is not one of ✅ ⚠️ ❌ ➖')
            entries = c.get('entries', [])
            decision_seen = False
            for k, entry in enumerate(entries, 1):
                iid = entry.get('id', '')
                at = f'{where} entry {iid or "?"}'
                m = ID_RE.match(str(iid))
                if not m or int(m.group(1)) != cn or int(m.group(2)) != k:
                    fails.append(f'{at}: the entry number must be {cn}.{k}')
                kind = 'decision' if is_decision(entry) else 'fix'
                if not entry.get('title') or not entry.get('problem'):
                    fails.append(f'{at}: an entry needs a title and a problem')
                if entry.get('severity') not in SEVERITIES:
                    fails.append(f'{at}: severity must be issue or recommendation')
                if kind == 'fix':
                    if decision_seen:
                        fails.append(f'{at}: each direct fix comes before each decision entry')
                    if not entry.get('fix'):
                        fails.append(f'{at}: a direct fix needs a fix, or options to be a decision entry')
                else:
                    decision_seen = True
                    opts = entry.get('options', [])
                    letters = [o.get('letter') for o in opts]
                    if len(opts) < 2 or letters != list(LETTERS[:len(opts)]):
                        fails.append(f'{at}: a decision entry needs two or more options, with the letters a, b and the subsequent letters')
                    if entry.get('best') not in letters:
                        fails.append(f'{at}: best {entry.get("best")!r} is not one of its options')
                    if not entry.get('why'):
                        fails.append(f'{at}: a decision entry needs its why')
                    if not entry.get('original'):
                        fails.append(f'{at}: a decision entry needs its original lines')
                    for o in entry.get('original', []):
                        f, line = o.get('f'), o.get('l')
                        if f not in files[n] or not isinstance(line, int) or not 1 <= line <= len(files[n][f]):
                            fails.append(f'{at}: original {f}:{line} names no line of its file')
                for text in texts_of(entry):
                    for token in re.findall(r'\{\{[^{}]*\}\}', text):
                        if not REF_RE.fullmatch(token):
                            fails.append(f'{at}: {token} is not a line reference such as {{{{en:4}}}} or {{{{tw:4}}}}')
                    for m2 in REF_RE.finditer(text):
                        f, spec = m2.group(1), m2.group(2)
                        lines = ref_lines(spec)
                        if f not in files[n]:
                            fails.append(f'{at}: {m2.group(0)}: this RSDC has no twin')
                        elif lines is None or lines[-1] > len(files[n][f]):
                            fails.append(f'{at}: {m2.group(0)} names no line of its file')
    return fails, files


FILES: dict = {}


def headings(lines: list[str]) -> list[tuple[str, int]]:
    out, fence = [], False
    for i, line in enumerate(lines, 1):
        if line.lstrip().startswith('```'):
            fence = not fence
        elif not fence and re.match(r'#{1,6} ', line):
            out.append((line.strip(), i))
    return out


def other_line(n: int, src: str, dst: str, line: int) -> int:
    """The line of dst that matches the line of src: under the same heading, at the same distance."""
    a, b = FILES[n][src], FILES[n][dst]
    here, theirs = None, {}
    for h, i in headings(b):
        theirs.setdefault(h, i)
    for h, i in headings(a):
        if i <= line:
            here = (h, i)
    m = theirs[here[0]] + (line - here[1]) if here and here[0] in theirs else line
    return max(1, min(m, len(b)))


def ref_link(n: int, f: str, spec: str, names: dict) -> str:
    """The link of a line reference, followed, when the RSDC has a twin, by the link of the same line of the other file."""
    def one(side: str, s: str, o: str) -> str:
        return (f'<a class="ref" href="#" data-r="{n}" data-f="{side}" data-l="{s}" data-o="{o}" '
                f'title="{html.escape(names[side])}">{html.escape(names[side])}:{s.replace("-", "–")}</a>')
    if not ({'en', 'tw'} <= set(FILES.get(n, {}))):
        return one(f, spec, spec)
    other = 'tw' if f == 'en' else 'en'
    parts = []
    for part in spec.split(','):
        ends = [other_line(n, f, other, int(x)) for x in part.split('-')]
        parts.append(str(ends[0]) if len(ends) == 1 or ends[0] == ends[1] else f'{ends[0]}-{ends[1]}')
    mapped = ','.join(parts)
    return one(f, spec, mapped) + ' <span class="pair">(' + one(other, mapped, spec) + ')</span>'


def inline(text: str, n: int, names: dict) -> str:
    out = html.escape(text, quote=False)
    out = re.sub(r'`([^`]+)`', r'<code>\1</code>', out)
    out = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', out)
    out = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2" target="_blank">\1</a>', out)
    out = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'\1', out)

    out = REF_RE.sub(lambda m: ref_link(n, m.group(1), m.group(2), names), out)
    return out.replace('\n', '<br>')


LIST_RE = re.compile(r'^( *)- (.*)$')


def blocks(text: str, n: int, names: dict) -> str:
    """A Problem, a Fix or an option's change: its lines that start with "- " are a list, two more
    spaces before the "-" put a line under the line above, and an indented line without "- " goes on
    with the line above. Text with no such line is one paragraph, as before."""
    lines = text.split('\n')
    if not any(LIST_RE.match(line) for line in lines):
        return inline(text, n, names)
    out, depth = [], -1  # depth: the level of the innermost open list, -1 for none
    for line in lines:
        m = LIST_RE.match(line)
        if m:
            level = min(len(m.group(1)) // 2, depth + 1)
            while depth > level:
                out.append('</li></ul>')
                depth -= 1
            out.append('</li><li>' if depth == level else '<ul class="bl"><li>')
            depth = level
            out.append(inline(m.group(2), n, names))
        elif depth >= 0 and line.startswith('  ') and line.strip():
            out.append('<br>' + inline(line.strip(), n, names))
        else:
            while depth >= 0:
                out.append('</li></ul>')
                depth -= 1
            if line.strip():
                out.append(f'<div>{inline(line, n, names)}</div>')
    out.extend(['</li></ul>'] * (depth + 1))
    return ''.join(out)


def card(n: int, entry: dict, files: dict, names: dict) -> str:
    key = entry_key(n, entry)
    choices = choices_of(entry)
    decision = is_decision(entry)
    kind = '需要你決定' if decision else '直接修正'
    default = '' if decision else 'apply'
    sev = entry['severity']
    parts = [f'<div class="card" data-key="{key}" data-choices="{" ".join(choices)}" data-def="{default}" data-id="{entry["id"]}" data-n="{n}">',
             f'<div class="ch"><b class="id">{entry["id"]}</b> {inline(entry["title"], n, names)} <span class="kind{" dec" if decision else ""}">{kind}</span>'
             f' <span class="sev {sev}">{sev}</span></div>']
    if decision:
        lines = []
        for o in entry['original']:
            f, line = o['f'], o['l']
            text = files[n][f][line - 1]
            lines.append(f'<div class="orig">{ref_link(n, f, str(line), names)}'
                         f'<blockquote>{html.escape(text) or "&nbsp;"}</blockquote></div>')
        parts.append(f'<div class="lab">Original</div>{"".join(lines)}')
    parts.append(f'<div class="lab">Problem</div><div>{blocks(entry["problem"], n, names)}</div>')
    if decision:
        opts = []
        for o in entry['options']:
            best = ' best' if o['letter'] == entry['best'] else ''
            cost = f'<div class="cost">代價：{inline(o["cost"], n, names)}</div>' if o.get('cost') else ''
            opts.append(f'<li class="opt{best}"><b>({o["letter"]})</b> {blocks(o.get("change", ""), n, names)}{cost}</li>')
        why = f'：{inline(entry["why"], n, names)}' if entry.get('why') else ''
        parts.append(f'<div class="lab">Options</div><ul class="opts">{"".join(opts)}</ul>'
                     f'<div class="best-line"><b>Best option</b> ({entry["best"]}){why}</div>')
    else:
        parts.append(f'<div class="lab">Fix</div><div>{blocks(entry["fix"], n, names)}</div>')
    buttons = []
    for c in choices:
        label = {'apply': '套用', 'skip': '略過', '?': '待解釋'}.get(c, f'({c})')
        buttons.append(f'<button type="button" class="cb" data-c="{html.escape(c)}">{label}</button>')
    parts.append(f'<div class="choice">{"".join(buttons)}<input class="comment" type="text" maxlength="200" placeholder="Comment (optional)"></div></div>')
    return ''.join(parts)


def pane(n: int, f: str, lines: list[str], name: str) -> str:
    rows = ''.join(f'<div class="ln" id="r{n}-{f}-{i}"><span class="no">{i}</span><span class="tx">{html.escape(t) or "&nbsp;"}</span></div>'
                   for i, t in enumerate(lines, 1))
    return f'<div class="col"><div class="cap">{html.escape(name)}</div><div class="scroll" id="r{n}-{f}">{rows}</div></div>'


def read_statuses(directory: Path, keys: dict) -> dict:
    try:
        j = json.loads((directory / STATUS).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    out = {}
    for k, v in (j.get('entries') or {}).items():
        if k in keys and isinstance(v, dict) and (v.get('c') in keys[k] or (not v.get('c') and v.get('comment'))):
            out[k] = {'c': v.get('c', ''), 'comment': str(v.get('comment', ''))[:200]}
    return out


STYLE = '''
:root{--bg:#fbfbfa;--fg:#1f2328;--mut:#6b7280;--line:#e5e7eb;--card:#fff;--acc:#2563eb;--hl:#fef3c7;--hl2:#fde68a;--ok:#15803d;--no:#b91c1c;--q:#b45309;--dec:#7c3aed}
@media (prefers-color-scheme: dark){:root{--bg:#16181d;--fg:#e6e8eb;--mut:#9aa1ab;--line:#2b2f36;--card:#1d2026;--acc:#6ea8ff;--hl:#3b3420;--hl2:#5a4a1a;--ok:#4ade80;--no:#f87171;--q:#f0b35a;--dec:#b69cff}}
*{box-sizing:border-box} html,body{height:100%} body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.55 -apple-system,"PingFang TC","Noto Sans TC",system-ui,sans-serif;display:flex;flex-direction:column}
header{padding:10px 16px;border-bottom:1px solid var(--line);display:flex;flex-wrap:wrap;gap:8px 16px;align-entries:center}
h1{font-size:18px;margin:0} .mut{color:var(--mut);font-size:13px} a{color:var(--acc)} code{font:13px ui-monospace,Menlo,monospace}
.tabs button{border:1px solid var(--line);background:var(--card);color:var(--fg);padding:3px 10px;border-radius:6px;cursor:pointer;font:inherit;font-size:13px}
.tabs button.on{border-color:var(--acc);color:var(--acc)}
.sel{font:13px ui-monospace,Menlo,monospace;background:var(--card);border:1px solid var(--line);padding:3px 8px;border-radius:6px;user-select:all}
#save{font-size:13px} #save.err{color:var(--no)}
main{flex:1;display:flex;flex-direction:column;min-height:0}
#top{overflow:auto;padding:8px 16px 16px;flex:0 0 50%} #bar{flex:0 0 6px;background:var(--line);cursor:row-resize} #bottom{flex:1;min-height:0;display:flex}
.rsdc{display:none} .rsdc.on{display:block} .files{display:none;flex:1;min-height:0} .files.on{display:flex}
.check{margin-top:14px} .check h3{font-size:15px;margin:0 0 2px} .notes{color:var(--mut);font-size:13px;margin-bottom:6px}
.card{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--line);border-radius:6px;padding:8px 12px;margin:8px 0}
.card[data-state=apply]{border-left-color:var(--ok)} .card[data-state=skip]{border-left-color:var(--mut);opacity:.75} .card[data-state="?"]{border-left-color:var(--q)} .card[data-state=opt]{border-left-color:var(--ok)}
.ch{font-size:15px} .id{margin-right:4px} .kind,.sev{font-size:12px;color:var(--mut);border:1px solid var(--line);border-radius:4px;padding:0 5px;margin-left:4px} .kind.dec{color:var(--dec);border-color:var(--dec)} .sev.issue{color:var(--no);border-color:var(--no)}
.lab{font-size:12px;color:var(--mut);margin-top:6px;text-transform:uppercase;letter-spacing:.04em}
blockquote{margin:2px 0 4px;padding:2px 10px;border-left:3px solid var(--line);font:13px/1.5 ui-monospace,Menlo,monospace;white-space:pre-wrap}
.opts{margin:2px 0;padding-left:18px} .bl{margin:2px 0;padding-left:20px} .bl .bl{margin:0} .opt.best{font-weight:500} .opt.best::after{content:" ★";color:var(--dec)} .cost{color:var(--mut);font-size:13px} .best-line{font-size:13px;margin-top:2px}
.choice{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px;align-entries:center}
.cb{border:1px solid var(--line);background:transparent;color:var(--fg);border-radius:5px;padding:2px 10px;cursor:pointer;font:inherit;font-size:13px}
.cb.on{background:var(--acc);border-color:var(--acc);color:#fff}
.cb.def::after{content:'（預設）'}
.comment{flex:1;min-width:160px;border:1px solid var(--line);background:transparent;color:var(--fg);border-radius:5px;padding:2px 8px;font:inherit;font-size:13px}
.end{margin-top:18px} .end h3{font-size:15px;margin:0}
.col{flex:1;min-width:0;display:flex;flex-direction:column;border-right:1px solid var(--line)} .cap{font-size:12px;color:var(--mut);padding:3px 10px;border-bottom:1px solid var(--line)}
.scroll{overflow:auto;flex:1;font:13px/1.5 ui-monospace,Menlo,"PingFang TC",monospace}
.ln{display:flex} .no{flex:0 0 3.2em;text-align:right;padding-right:8px;color:var(--mut);user-select:none} .tx{white-space:pre-wrap;word-break:break-word;flex:1;padding-right:8px}
.ln.hl{background:var(--hl)} .ln.hl2{background:var(--hl2)} .pair{font-size:.92em}
@media (max-width:900px){#bottom{flex-direction:column} .col{min-height:50vh;border-right:0}}
'''

SCRIPT = r'''
(function(){
  const run = document.body.dataset.run, served = location.protocol.startsWith('http');
  let state = JSON.parse(document.getElementById('init').textContent);
  const cards = Array.from(document.querySelectorAll('.card'));
  const save = document.getElementById('save');
  function tab(n){
    document.querySelectorAll('[data-tab]').forEach(e => e.classList.toggle('on', e.dataset.tab === String(n)));
  }
  document.querySelectorAll('.tabs button').forEach(b => b.onclick = () => tab(b.dataset.tab));
  function expand(spec){
    const lines = [];
    spec.split(',').forEach(p => { const [a, b] = p.split('-').map(Number); for (let i = a; i <= (b || a); i++) lines.push(i); });
    return lines;
  }
  function show(n, f, spec, other){
    tab(n);
    document.querySelectorAll('.ln.hl,.ln.hl2').forEach(e => e.classList.remove('hl', 'hl2'));
    ['en', 'tw'].forEach(g => {
      const lines = expand(g === f ? spec : (other || spec));
      const box = document.getElementById(`r${n}-${g}`);
      if (!box) return;
      lines.forEach(i => { const e = document.getElementById(`r${n}-${g}-${i}`); if (e) e.classList.add(g === f ? 'hl2' : 'hl'); });
      const first = document.getElementById(`r${n}-${g}-${lines[0]}`);
      if (first) box.scrollTop = first.offsetTop - box.offsetTop - box.clientHeight / 3;
    });
  }
  document.addEventListener('click', e => {
    const a = e.target.closest('a.ref');
    if (!a) return;
    e.preventDefault();
    show(a.dataset.r, a.dataset.f, a.dataset.l, a.dataset.o);
  });
  function paint(){
    cards.forEach(c => {
      const s = state[c.dataset.key] || {};
      const eff = s.c || c.dataset.def || '';
      c.querySelectorAll('.cb').forEach(b => { b.classList.toggle('on', b.dataset.c === eff); b.classList.toggle('def', !s.c && b.dataset.c === eff); });
      const comment = c.querySelector('.comment');
      if (document.activeElement !== comment) comment.value = s.comment || '';
      c.dataset.state = !eff ? '' : (eff === 'apply' || eff === 'skip' || eff === '?') ? eff : 'opt';
    });
    const multi = document.querySelectorAll('.tabs button').length > 1;
    const sel = [], counts = {done: 0, def: 0, q: 0, open: 0};
    cards.forEach(c => {
      const s = state[c.dataset.key] || {};
      const eff = s.c || c.dataset.def || '';
      if (!s.c && eff) counts.def++; else if (!s.c) counts.open++; else if (s.c === '?') counts.q++; else counts.done++;
      if (eff && eff !== 'skip' && eff !== '?') sel.push((multi ? `#${c.dataset.n} ` : '') + c.dataset.id + (eff === 'apply' ? '' : `(${eff})`));
    });
    document.getElementById('sel').textContent = sel.join(', ') || '（還沒有要套用的項目）';
    document.getElementById('cnt').textContent = `已決定 ${counts.done}・預設套用 ${counts.def}・待解釋 ${counts.q}・待定 ${counts.open}`;
  }
  let timer = null;
  function push(){
    if (!served) { save.textContent = '以檔案開啟：選擇不會儲存，請在對話輸入編號'; save.className = 'err'; return; }
    clearTimeout(timer);
    timer = setTimeout(() => {
      fetch(`/${encodeURIComponent(run)}/status`, {method: 'PUT', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({entries: state})})
        .then(r => r.json().then(j => ({ok: r.ok, j})))
        .then(({ok, j}) => { save.textContent = ok ? `已儲存 ${j.updated}` : `沒有儲存：${j.error}`; save.className = ok ? '' : 'err'; })
        .catch(e => { save.textContent = `沒有儲存：${e}`; save.className = 'err'; });
    }, 250);
  }
  cards.forEach(c => {
    const k = c.dataset.key;
    c.querySelectorAll('.cb').forEach(b => b.onclick = () => {
      const s = state[k] || {c: '', comment: ''};
      s.c = s.c === b.dataset.c ? '' : b.dataset.c;
      if (!s.c && !s.comment) delete state[k]; else state[k] = s;
      paint(); push();
    });
    c.querySelector('.comment').oninput = e => {
      const s = state[k] || {c: '', comment: ''};
      s.comment = e.target.value;
      if (!s.c && !s.comment) delete state[k]; else state[k] = s;
      paint(); push();
    };
  });
  const bar = document.getElementById('bar'), top = document.getElementById('top');
  bar.onmousedown = e => {
    e.preventDefault();
    const move = m => { top.style.flexBasis = Math.max(80, m.clientY - top.getBoundingClientRect().top) + 'px'; };
    const up = () => { document.removeEventListener('mousemove', move); document.removeEventListener('mouseup', up); };
    document.addEventListener('mousemove', move); document.addEventListener('mouseup', up);
  };
  tab(document.querySelector('.tabs button').dataset.tab);
  paint();
  if (served) {
    save.textContent = '連上審核伺服器：每次選擇都會儲存';
    fetch(`/${encodeURIComponent(run)}/status`).then(r => r.json()).then(j => {
      if (j && j.entries && Object.keys(j.entries).length) { state = j.entries; paint(); }
    }).catch(() => {});
  } else { save.textContent = '以檔案開啟：選擇不會儲存，請在對話輸入編號'; save.className = 'err'; }
})();
'''


def build(directory: Path, title: str | None) -> int:
    data = read_entries(directory)
    fails, files = validate(data)
    if fails:
        for f in fails:
            print(f'[FAIL] {f}')
        print(f'{len(fails)} defect(s) in {directory / ENTRIES}: no page written')
        return 1
    keys = {}
    FILES.clear()
    FILES.update(files)
    tabs, tops, bottoms, n_entries, n_refs = [], [], [], 0, 0
    for r in data['rsdcs']:
        n = r['n']
        en_name = Path(r['rsdc']).name
        names = {'en': en_name, 'tw': Path(r['twin']).name if r.get('twin') else ''}
        tabs.append(f'<button type="button" data-tab="{n}">#{n} {html.escape(en_name)}</button>')
        body = [f'<div class="rsdc" data-tab="{n}"><div class="mut">#{n} <b>{html.escape(r["rsdc"])}</b>'
                f'{" ・twin " + html.escape(names["tw"]) if names["tw"] else " ・沒有 twin"}'
                f' ・template {html.escape(str(r.get("template", "")))} ・{r["verdict"]} {html.escape(str(r.get("totals", "")))}</div>']
        for c in r['checks']:
            fixes = [i for i in c.get('entries', []) if not is_decision(i)]
            decs = [i for i in c.get('entries', []) if is_decision(i)]
            body.append(f'<section class="check"><h3>{c["verdict"]} {c["check"]} {html.escape(str(c.get("name", "")))}</h3>'
                        f'<div class="notes">{inline(str(c.get("notes", "")), n, names)}</div>')
            for label, group in (('直接修正', fixes), ('需要你決定', decs)):
                if not group:
                    continue
                body.append(f'<div class="lab">{label}</div>')
                for entry in group:
                    keys[entry_key(n, entry)] = choices_of(entry)
                    n_entries += 1
                    n_refs += sum(len(REF_RE.findall(t)) for t in texts_of(entry)) + len(entry.get('original', []))
                    body.append(card(n, entry, files, names))
            body.append('</section>')
        body.append('</div>')
        tops.append(''.join(body))
        panes = pane(n, 'en', files[n]['en'], en_name)
        if 'tw' in files[n]:  # the twin on the left, the RSDC on the right
            panes = pane(n, 'tw', files[n]['tw'], names['tw']) + panes
        bottoms.append(f'<div class="files" data-tab="{n}">{panes}</div>')
    first = data['rsdcs'][0]
    first_names = {'en': Path(first['rsdc']).name, 'tw': Path(first['twin']).name if first.get('twin') else ''}
    end = []
    if data.get('root_cause'):
        end.append(f'<h3>Root cause</h3><div>{inline(str(data["root_cause"]), first["n"], first_names)}</div>')
    defects = data.get('checker_defects') or []
    if defects:
        end.append('<h3>Checker defects</h3><ul>' + ''.join(f'<li>{inline(str(d), first["n"], first_names)}</li>' for d in defects) + '</ul>')
    statuses = read_statuses(directory, keys)
    run = data.get('run') or directory.name
    page_title = title or f'check-rsdc {run} 審核'
    init_json = json.dumps(statuses, ensure_ascii=False).replace('</', '<\\/')
    tab_bar = f'<div class="tabs">{"".join(tabs)}</div>' if len(tabs) > 1 else f'<div class="tabs" hidden>{"".join(tabs)}</div>'
    page = f'''<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{html.escape(page_title)}</title><style>{STYLE}</style></head>
<body data-run="{html.escape(run)}"><header><h1>{html.escape(page_title)}</h1>{tab_bar}
<span class="mut">要套用：</span><span class="sel" id="sel"></span><span class="mut" id="cnt"></span><span class="mut" id="save"></span></header>
<main><div id="top">{"".join(tops)}<div class="end">{"".join(end)}</div>
<p class="mut">選好之後，在對話回「套用」：Step 5 讀這一頁存下的選擇。在對話直接輸入編號也可以，以輸入的為準。</p></div>
<div id="bar" title="拖曳調整上下高度"></div><div id="bottom">{"".join(bottoms)}</div></main>
<script type="application/json" id="init">{init_json}</script>
<script>{SCRIPT}</script></body></html>
'''
    (directory / PAGE).write_text(page, encoding='utf-8', newline='\n')
    print(f'review page  {directory / PAGE}')
    print(f'rsdcs        {len(data["rsdcs"])}')
    print(f'entries      {n_entries}')
    print(f'line refs    {n_refs}')
    print(f'choices      {len(statuses)} from {STATUS}' if statuses else f'choices      none yet ({STATUS} not there)')
    return 0


def selections(directory: Path) -> int:
    data = read_entries(directory)
    multi = len(data['rsdcs']) > 1
    try:
        saved = json.loads((directory / STATUS).read_text(encoding='utf-8')).get('entries') or {}
        updated = json.loads((directory / STATUS).read_text(encoding='utf-8')).get('updated', '')
    except (OSError, ValueError):
        saved, updated = {}, ''
    print(f'status file  {directory / STATUS}' + (f' (updated {updated})' if updated else ' (not there)'))
    picks, explain, pending, defaulted = [], [], 0, 0
    for r in data['rsdcs']:
        n = r['n']
        print(f'#{n} {r["rsdc"]}')
        for c in r['checks']:
            for entry in c.get('entries', []):
                s = saved.get(entry_key(n, entry)) or {}
                choice, comment = s.get('c', ''), s.get('comment', '')
                label = (f'#{n} ' if multi else '') + entry['id']
                if not choice and not is_decision(entry):
                    defaulted += 1
                    picks.append(label)
                elif not choice:
                    pending += 1
                elif choice == '?':
                    explain.append(label)
                elif choice != 'skip':
                    picks.append(label + ('' if choice == 'apply' else f'({choice})'))
                if choice or comment or not is_decision(entry):
                    shown = choice or ('pending' if is_decision(entry) else 'apply (default)')
                    print(f'  {entry["id"]:<6} {shown:<6} {comment}')
    print(f'selection    {", ".join(picks) or "none"}')
    print(f'to explain   {", ".join(explain) or "none"}')
    print(f'by default   {defaulted}')
    print(f'pending      {pending}')
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description='Build the review page of check-rsdc, or read its selections.')
    sub = ap.add_subparsers(dest='cmd', required=True)
    b = sub.add_parser('build', help='write review.html from entries.json')
    b.add_argument('--dir', required=True, help='the Checkpoint Dir of the run')
    b.add_argument('--title', help='the page title (default: check-rsdc <run> 審核)')
    b.add_argument('--workspace', help='the root of the workspace the skill runs in')
    s = sub.add_parser('selections', help='print the choices that review-status.json holds')
    s.add_argument('--dir', required=True, help='the Checkpoint Dir of the run')
    s.add_argument('--workspace', help='the root of the workspace the skill runs in')
    args = ap.parse_args()
    directory = run_dir(args.dir, args.workspace)
    if args.cmd == 'build':
        return build(directory, args.title)
    return selections(directory)


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(main())
