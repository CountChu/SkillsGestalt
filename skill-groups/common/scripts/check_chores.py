#!/usr/bin/env python3
"""Check that a workspace's chore files, their summary table and their run records agree: the rule script of
check_chores.md beside it.

Each rule, with its cause, exceptions and examples, is in check_chores.md; each line of the output names its
rule by its number there. chore-rules.md tells how to write the chore files and the summary, and gives this
command; the root AGENTS.md gives it with the paths of the workspace:

  python check_chores.py --summary dashboard/chore-summary.md --chores-dir chores --vault .

  --summary     the summary: the table, the legend and "## 執行紀錄", the runs
  --chores-dir  the folder of the <name>.md files (default: the folder of the summary); a missing one is empty
  --config      the config.yaml whose agencies and skillGroups to read (default: the one beside the folder of
                the summary, else the one in the current folder)
  --vault       the root of the vault where a wikilink finds its file (required, so no folder is guessed)
  --index       read the chore files and the summary from the index of git, as the next commit has them; the
                git hooks give it (rule 11 of hooks/hooks.md)

Each rule prints one line, [PASS] or [FAIL] with "rule N:", and below a FAIL one line for each problem; the
run ends with a verdict. Rule 19 uses renderings() of check_tasks.py beside it, so a chore file and a task
file keep the terms of the keep-English list by the same rule.
Exit status: 0 no rule failed; 1 a rule failed; 2 the command is malformed, a file cannot be read, or the
summary holds no chore table.
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from datetime import date
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_tasks import SOURCE, renderings, templates_here  # noqa: E402

CHORE_TEMPLATES = ('templates/forge/chore-summary-tmp.md', 'templates/forge/chores/install-forge-tmp.md',
                   'templates/forge/chores/publish-forge-tmp.md', 'templates/forge/chores/pull-forge-tmp.md')

for _stream in (sys.stdout, sys.stderr):  # a Windows console or pipe can be cp1252: print Chinese text and icons
    if hasattr(_stream, 'reconfigure'):
        _stream.reconfigure(encoding='utf-8')

HEADER = '| Chore | Started | Title | 何時要做 | 上次執行 | Status |'
NAME = r'[a-z][a-z0-9-]*'
FILE_RE = re.compile(rf'^({NAME})\.md$')
HEADING_RE = re.compile(rf'^# ({NAME}) - (.+?)\s*$')
OWN_RE = re.compile(rf'^\[\[({NAME})\]\]$')
TEXT_RE = re.compile(rf'^({NAME})$')
STATUS_RE = re.compile(r'^\*\*Status\*\*：(.+?)——')
STARTED_RE = re.compile(r'^\*\*Started\*\*：(\d{4}-\d{2}-\d{2})')
WHEN_RE = re.compile(r'^\*\*When\*\*：(.+?)\s*$')
PRIVATE_RE = re.compile(r'^\*\*Private\*\*：')
RUNNER = r'(?:python3?|py|node|deno|bash|sh|zsh|pwsh|powershell|ruby|perl)'
RUN_FILE_RE = re.compile(rf'(?:^|[\s;&|(]){RUNNER}\s+(?:-\S+\s+)*([^\s`;&|)]+\.(?:py|js|mjs|cjs|ts|sh|ps1|rb|pl))')
RUN_PATH_RE = re.compile(r'(?:^|[;&|(]\s*)(\.{1,2}/[^\s`;&|)]+|\{skillGroups\.\w+\}/[^\s`;&|)]+)')
GROUP_PATH_RE = re.compile(r'^\{skillGroups\.(\w+)\}/')
DATE_RE = re.compile(r'^\d{4}-\d{2}-\d{2}$')
# A wikilink in a table cell escapes its alias bar as \|, so the target stops at a backslash too.
WIKI_RE = re.compile(r'!?\[\[([^\]|#\\]+)(?:#[^\]|]*)?(?:\\?\|[^\]]*)?\]\]')
MD_LINK_RE = re.compile(r'\]\(([^)\s]+)\)')
RUNS = '## 執行紀錄'
RUN_CHORE_RE = re.compile(r'^### (.+?)\s*$')
RUN_DAY_RE = re.compile(r'^#### (.+?)\s*$')
NONE = '—'
ICONS = {'使用中': '🔁', '暫停': '⏸️', '停用': '⏹️'}
LEGEND = 'Status：🔁 使用中'
CHAPTERS = ['1. 目的', '2. 何時要做', '3. 怎麼做', '4. 驗證', '5. 與其他 task、chore 的關係']


class Report:
    def __init__(self) -> None:
        self.failed = 0
        self.passed = 0

    def check(self, rule: int, ok: bool, what: str, details: list[str] | None = None) -> None:
        """One line for a rule of check_chores.md, by its number, and a line for each problem below a FAIL."""
        if ok:
            self.passed += 1
            print(f'[PASS] rule {rule}: {what}')
            return
        self.failed += 1
        print(f'[FAIL] rule {rule}: {what}')
        for d in details or []:
            print(f'         {d}')


def cells(row: str) -> list[str]:
    return [c.strip() for c in row.strip().strip('|').split('|')]


def read_summary(path: Path) -> tuple[list[str], list[list[str]], int]:
    """The summary's lines, the table's rows, and the line after them."""
    lines = SOURCE.text(path).split('\n')
    try:
        top = next(i for i, l in enumerate(lines) if l.strip().replace(' ', '') == HEADER.replace(' ', ''))
    except StopIteration:
        print(f'{path}: no chore table - a line "{HEADER}"', file=sys.stderr)
        sys.exit(2)
    rows, i = [], top + 2
    while i < len(lines) and lines[i].strip().startswith('|'):
        rows.append(cells(lines[i]))
        i += 1
    return lines, rows, i


def read_block(config: Path, block: str) -> dict[str, str]:
    """The entries of a block of config.yaml, such as agencies or skillGroups: each "name: value" under
    "<block>:". Read by hand, as the rest of this script needs no YAML: one level, a # comment allowed."""
    if not config.is_file():
        return {}
    found: dict[str, str] = {}
    inside = False
    for line in config.read_text(encoding='utf-8-sig').split('\n'):
        bare = re.sub(r'\s+#.*$', '', line).rstrip()
        if not bare or bare.lstrip().startswith('#'):
            continue
        if not bare.startswith((' ', '\t')):
            inside = bare == f'{block}:'
            continue
        if inside and ':' in bare:
            key, value = (x.strip().strip('"\'') for x in bare.split(':', 1))
            if key and value:
                found[key] = value
    return found


def commands(body: list[str]) -> list[str]:
    """The code a chore file shows - each inline-code span, and each line of a fenced block."""
    out, fenced = [], False
    for l in body:
        if l.lstrip().startswith(('```', '~~~')):
            fenced = not fenced
            continue
        out += [l] if fenced else re.findall(r'`([^`]+)`', l)
    return out


def run_paths(code: str) -> list[str]:
    """The files a line of code runs: the path after an interpreter, or a path run as it is."""
    return RUN_FILE_RE.findall(code) + [p for p in RUN_PATH_RE.findall(code.strip()) if p not in RUN_FILE_RE.findall(code)]


def read_runs(lines: list[str]) -> tuple[list[tuple[str, list[str]]], list[str]]:
    """Each "### <name>" under "## 執行紀錄", in order, with its "#### <day>" headings; and what is malformed."""
    try:
        start = lines.index(RUNS)
    except ValueError:
        return [], []
    runs: list[tuple[str, list[str]]] = []
    problems: list[str] = []
    for l in lines[start + 1:]:
        if l.startswith('## '):
            problems.append(f'a "##" heading after "{RUNS}": {l[:50]}')
            break
        if m := RUN_DAY_RE.match(l):
            if runs:
                runs[-1][1].append(m.group(1))
            else:
                problems.append(f'a day before any "### <name>": {m.group(1)}')
        elif m := RUN_CHORE_RE.match(l):
            runs.append((m.group(1), []))
    return runs, problems


def known_names(root: Path) -> set[str]:
    """The names of the files a wikilink can land on: in a git repository, the vault's files that git tracks or does
    not ignore, and that are there; elsewhere, every file under the vault."""
    try:
        out = subprocess.run(['git', '-C', str(root), 'ls-files', '--cached', '--others', '--exclude-standard', '-z'],
                             capture_output=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return {p.name for p in root.rglob('*') if p.is_file()}
    return {Path(p).name for p in out.decode('utf-8', 'replace').split('\0') if p and (root / p).is_file()}


def links_outside_code(lines: list[str]) -> tuple[list[str], list[str]]:
    """The Markdown link targets and the wikilink names of a file, leaving out fenced blocks and inline code."""
    found, wikis, fenced = [], [], False
    for l in lines:
        if l.lstrip().startswith(('```', '~~~')):
            fenced = not fenced
            continue
        if fenced:
            continue
        for part in re.split(r'(`[^`]*`)', l)[::2]:
            found += MD_LINK_RE.findall(part)
            wikis += [w.strip() for w in WIKI_RE.findall(part)]
    return found, wikis


def chapters(body: list[str]) -> list[str]:
    """The "##" chapters of a file, outside fenced blocks."""
    heads, fenced = [], False
    for l in body:
        if l.lstrip().startswith(('```', '~~~')):
            fenced = not fenced
        elif not fenced and l.startswith('## '):
            heads.append(l[3:].strip())
    return heads


def fields(body: list[str]) -> tuple[re.Match | None, str | None, str | None, str | None]:
    first = next((l for l in body if l.strip()), '')
    return (HEADING_RE.match(first),
            next((m.group(1) for l in body if (m := STATUS_RE.match(l))), None),
            next((m.group(1) for l in body if (m := STARTED_RE.match(l))), None),
            next((m.group(1) for l in body if (m := WHEN_RE.match(l))), None))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--summary', required=True, type=Path, help='the chore-summary.md to check')
    ap.add_argument('--chores-dir', type=Path, help='the folder of the <name>.md files (default: the summary own folder)')
    ap.add_argument('--config', type=Path, help='the config.yaml whose agencies to look in (default: the one beside the folder of the summary, else the one in the current folder)')
    ap.add_argument('--vault', type=Path, required=True, help='the folder wikilinks resolve in: the root of the Obsidian vault, . when the workspace root is the vault')
    ap.add_argument('--index', action='store_true', help='read the chore files and the summary from the index of git, as the next commit has them')
    a = ap.parse_args()
    SOURCE.index = a.index
    if not a.vault.is_dir():
        print(f'--vault {a.vault}: not a folder', file=sys.stderr)
        sys.exit(2)
    folder = a.chores_dir or a.summary.parent
    config = a.config or a.summary.resolve().parent.parent / 'config.yaml'
    if not a.config and not config.is_file() and Path('config.yaml').is_file():
        config = Path('config.yaml')  # a summary outside the workspace, such as in the vault: run from the root
    try:
        lines, rows, after = read_summary(a.summary)
        if folder.exists() and not folder.is_dir():
            raise OSError(f'{folder} is not a folder')
        names = [n for n in (SOURCE.names(folder) or []) if n != a.summary.name and not n.startswith('.')]
        files = {m.group(1): SOURCE.text(folder / n).split('\n') for n in names if (m := FILE_RE.match(n))}
        agencies = {k: Path(os.path.expanduser(v)) for k, v in read_block(config, 'agencies').items()}
        groups = read_block(config, 'skillGroups')
    except (OSError, UnicodeDecodeError) as e:
        print(f'{a.summary}: cannot be read - {e}', file=sys.stderr)
        sys.exit(2)

    rep = Report()
    where = f'in {folder}' if folder.exists() else f'- {folder} does not exist, so it holds none'
    print(f'{a.summary}: {len(files)} chore files {where}, {len(rows)} table rows, {len(agencies)} agencies in {config}')

    # 1. files
    stray = [n for n in names if not FILE_RE.match(n)]
    rep.check(1, not stray, 'the folder holds only <name>.md files (and the summary), each name lowercase letters, digits and hyphens, starting with a letter',
              [f'not a <name>.md file: {n}' for n in stray])

    # 2. rows: (name, own?) for each well-formed row
    parsed: list[tuple[str, bool] | None] = []
    for r in rows:
        own, text = (OWN_RE.match(r[0]), TEXT_RE.match(r[0])) if r else (None, None)
        parsed.append((own.group(1), True) if own and len(r) == 6 else (text.group(1), False) if text and len(r) == 6 else None)
    bad = [f'row {k + 1}: {" | ".join(r)[:80]}' for k, (r, p) in enumerate(zip(rows, parsed)) if p is None]
    rep.check(2, not bad, 'every row has six cells and opens with [[<name>]], or with <name> as text for a chore of another agency', bad)
    good = [(r, p[0], p[1]) for r, p in zip(rows, parsed) if p is not None]

    # 3. own rows against the files
    own_rows = [n for _, n, own in good if own]
    problems = [f'no row for the file {n}.md' for n in files if n not in own_rows]
    problems += [f'[[{n}]] has no file in {folder}' for n in own_rows if n not in files]
    problems += [f'{n} is named as text, but it is a file of this workspace: write [[{n}]]' for _, n, own in good if not own and n in files]
    problems += [f'{n} has more than one row' for n in sorted({n for _, n, _ in good if [x for _, x, _ in good].count(n) > 1})]
    rep.check(3, not problems, "one [[<name>]] row per chore file, and no row of text names one", problems)

    # 4. chores of other agencies
    other_files: dict[str, list[str]] = {}
    problems, private = [], []
    for _, n, own in good:
        if own or n in files:
            continue
        hits = [root / 'chores' / f'{n}.md' for root in agencies.values() if (root / 'chores' / f'{n}.md').is_file()]
        if not hits:
            problems.append(f'{n}: no agency of {config} has chores/{n}.md' + ('' if agencies else ' - it sets no agencies'))
        elif len(hits) > 1:
            problems.append(f'{n}: more than one agency has it: {", ".join(map(str, hits))}')
        else:
            other_files[n] = hits[0].read_text(encoding='utf-8-sig').split('\n')
            if any(PRIVATE_RE.match(l) for l in other_files[n]):
                private.append(f'{n}: {hits[0]} is private - only its own agency does it')
    rep.check(4, not problems, "each row of text names a chore file that one agency of config.yaml has", problems)

    # 5. order
    keyed = [(r[1], n) for r, n, _ in good]
    want = sorted(keyed, key=lambda x: (x[0], [-ord(c) for c in x[1]]), reverse=True)
    rep.check(5, keyed == want, 'the rows are newest Started first, a tie by name',
              [f'rows:     {", ".join(n for _, n in keyed)}', f'expected: {", ".join(n for _, n in want)}'])

    heads, titles, missing, started, whens, icons, refs, secs, programs = ([] for _ in range(9))
    root = a.vault
    known = known_names(root)
    for r, n, own in good:
        body = files.get(n) if own or n in files else other_files.get(n)
        if not DATE_RE.match(r[1]):
            started.append(f'{n}: Started "{r[1]}" is not a date')
        if r[5] not in ICONS.values():
            icons.append(f'{n}: row {r[5]} - not one of {" ".join(ICONS.values())}')
        if body is None:
            continue
        hm, status, start, when = fields(body)
        if not hm or hm.group(1) != n or '|' in hm.group(2):
            heads.append(f'{n}.md opens with: {next((l for l in body if l.strip()), "")[:70]}')
        if hm and r[2] != hm.group(2):
            titles.append(f'{n}: row "{r[2][:40]}", heading "{hm.group(2)[:40]}"')
        if when is not None and r[3] != when:
            whens.append(f'{n}: row "{r[3][:40]}", When "{when[:40]}"')
        if n not in files:
            continue
        gone = [w for w, v in (('no Status line', status), ('no Started line with a date', start), ('no When line', when)) if v is None]
        if gone:
            missing.append(f'{n}: ' + ', '.join(gone))
        if start is not None and r[1] != start:
            started.append(f'{n}: row {r[1]}, file {start}')
        if status is not None and ICONS.get(status) != r[5]:
            icons.append(f'{n}: row {r[5]}, Status "{status}"' + ('' if status in ICONS else ' - not one of ' + '/'.join(ICONS)))
        if chapters(body) != CHAPTERS:
            secs.append(f'{n}: "##" chapters {chapters(body)}, expected {CHAPTERS}')
        for code in commands(body):
            for path in run_paths(code):
                g = GROUP_PATH_RE.match(path)
                if not g:
                    programs.append(f'{n}: {path} - write it as {{skillGroups.X}}/..., in a skill group')
                elif g.group(1) not in groups:
                    programs.append(f'{n}: {path} - config.yaml sets no skillGroups.{g.group(1)}')
        md_links, wikis = links_outside_code(body)
        for w in wikis:
            if w.split('/')[-1] not in known and w.split('/')[-1] + '.md' not in known:
                refs.append(f'{n}: [[{w[:70]}]]')
        for tg in md_links:
            if re.match(r'[A-Za-z][A-Za-z0-9+.-]*:|#|/', tg) or '<' in tg or '{' in tg:
                continue
            if not (folder / unquote(tg.split('#')[0])).exists():
                refs.append(f'{n}: {tg[:70]}')

    rep.check(6, not heads, 'each chore file opens with "# <name> - <title>", <name> its file name, and no "|" in the title', heads)
    rep.check(7, not titles, "each row's Title is its chore file's title", titles)
    rep.check(8, not missing, 'each chore file of this workspace has a Status line, a Started line with a date, and a When line', missing)
    rep.check(9, not started, "each row's Started is a date, and its file's for a chore of this workspace", started)
    rep.check(10, not whens, "each row's 何時要做 is its chore file's When line", whens)
    rep.check(11, not icons, "each row's icon is 🔁, ⏸️ or ⏹️, and its Status line's word for a chore of this workspace", icons)

    # 12. legend
    tail = next((l for l in lines[after:] if l.strip()), '')
    rep.check(12, tail.startswith(LEGEND), 'the legend of the icons follows the table', [f'found: {tail[:60]}'])

    rep.check(13, not refs, 'each wikilink and relative link in a chore file of this workspace lands on a file that exists', refs)
    rep.check(14, not secs, 'each chore file of this workspace has the numbered "##" chapters in order: ' + ', '.join(CHAPTERS), secs)

    # 15-16. run records
    runs, problems = read_runs(lines)
    row_names = [n for _, n, _ in good]
    started_of = {n: r[1] for r, n, _ in good}
    run_names = [n for n, _ in runs]
    problems += [f'### {n} names no row of the table' for n in run_names if n not in row_names]
    problems += [f'### {n} is there more than once' for n in sorted({n for n in run_names if run_names.count(n) > 1})]
    in_table = [n for n in run_names if n in row_names]
    if in_table != sorted(in_table, key=row_names.index):
        problems.append(f'not in the order of the table: {", ".join(in_table)}')
    newest: dict[str, str] = {}
    for n, days in runs:
        bad_days = [d for d in days if not DATE_RE.match(d)]
        for d in days:
            if DATE_RE.match(d):
                try:
                    date.fromisoformat(d)
                except ValueError:
                    bad_days.append(d)
        if bad_days:
            problems.append(f'{n}: not a real date: {", ".join(bad_days)}')
            continue
        if days != sorted(set(days), reverse=True):
            problems.append(f'{n}: not one per day, newest first: {", ".join(days)}')
        elif days and n in started_of and DATE_RE.match(started_of[n]) and days[-1] < started_of[n]:
            problems.append(f'{n}: run {days[-1]} comes before Started {started_of[n]}')
        if days:
            newest[n] = days[0]
    rep.check(15, not problems, f'"{RUNS}" has one "### <name>" per chore that was done, in the order of the table; its days are real, one per day, newest first, none before Started', problems)
    lasts = [f'{n}: row {r[4]}, newest run {newest.get(n, NONE)}' for r, n, _ in good if r[4] != newest.get(n, NONE)]
    rep.check(16, not lasts, "each row's 上次執行 is its newest run day, or — when it has none", lasts)

    rep.check(17, not programs, 'each command of a chore file of this workspace that runs a file names it as {skillGroups.X}/..., X a skill group of config.yaml', programs)
    rep.check(18, not private, 'no row of text names a private chore of another agency', private)

    # 19. the renderings that the keep-English list flags, as check_tasks.py finds them
    tmpl = templates_here(CHORE_TEMPLATES, a.vault)
    flagged = renderings(files, sorted(files), '{}') + renderings(tmpl, sorted(tmpl), '{}')
    rep.check(19, not flagged,
              'no chore file and no chore template writes a rendering that the keep-English list flags: keep the term in English', flagged)

    # 20. no TW twin
    twins = [f'{n}.md: a chore file has no TW twin - remove it, and write the chore file in Traditional Chinese'
             for n in files if n.endswith('-tw')]
    rep.check(20, not twins, 'no chore file is a TW twin', twins)

    print(f'\nverdict: {"PASS" if not rep.failed else "FAIL"} - {rep.passed} passed, {rep.failed} failed')
    sys.exit(1 if rep.failed else 0)


if __name__ == '__main__':
    main()
