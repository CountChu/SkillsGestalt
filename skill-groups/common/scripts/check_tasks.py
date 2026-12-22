#!/usr/bin/env python3
"""Check that a workspace's task files and their summary agree: the rule script of check_tasks.md beside it.

Each rule, with its cause, exceptions and examples, is in check_tasks.md; each line of the output names its
rule by its number there. task-rules.md tells how to write the task files and the summary, and gives this
command; the root AGENTS.md gives it with the paths of the workspace:

  python check_tasks.py --summary dashboard/task-summary.md --tasks-dir tasks --vault .

  --summary          the summary: tables 1, 2 and 3, the legend and the 空號 line
  --tasks-dir        the folder of the Task N.md and Task N.M.md files (default: the folder of the summary)
  --vault            the root of the vault where a wikilink finds its file (required, so no folder is guessed)
  --obsidian-config  Obsidian's vault list for obsidian://open links (default: the obsidian.json in Obsidian's
                     settings folder)
  --index            read the task files and the summary from the index of git, as the next commit has them;
                     the git hooks give it (rule 10 of hooks/hooks.md); link targets are still in the working tree

Each rule prints one line, [PASS], [WARN] or [FAIL] with "rule N:", and below a WARN or a FAIL one line for
each problem; the run ends with a verdict. A WARN (rule 18) never makes the verdict FAIL.
Exit status: 0 no rule failed; 1 a rule failed; 2 the command is malformed, a file cannot be read, or the
summary holds no table 3.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import unquote

for _stream in (sys.stdout, sys.stderr):  # a Windows console or pipe can be cp1252: print Chinese text and icons
    if hasattr(_stream, 'reconfigure'):
        _stream.reconfigure(encoding='utf-8')

HEADER = '| Task | Raised | Title | Status | Depends on |'
OPEN_HEADER = '| Task | Title | Status | Depends on |'
TABLE1 = '**表 1：正在進行的 task**'
OLD_TABLE2 = '**表 2：尚未完成的 task**'
SECTIONS = ('## 1. 正在進行的', '## 2. 尚未完成的', '## 3. 所有 Task', '## 4. 圖例')
CLASS_RE = re.compile(r'^\*\*表 2\.(\d+)：(\S.*?)\*\*$')
OLD_CLASS_RE = re.compile(r'^\*\*Class \d+ - ')
ID = r'\d+(?:\.\d+)?'
FILE_RE = re.compile(rf'^Task ({ID})\.md$')
HEADING_RE = re.compile(rf'^# Task ({ID}) - (.+?)\s*$')
LINK_RE = re.compile(rf'^((?:├─|└─) )?\[\[Task ({ID})\]\]$')
STATUS_VAL_RE = re.compile(r'^(.+?)——')
RAISED_VAL_RE = re.compile(r'^(\d{4}-\d{2}-\d{2})')


BOX_RE = re.compile(r'^\s*(?:[-*+]|\d+[.)])\s+\[[ xX]\](?:\s|$)')


def head_value(lines: list[str], label: str, many: bool = False) -> str | None:
    """The value of a head item: the text after "**<label>**：" on its line, or, when the line ends there,
    its "- " sub items below it - the first one, or all of them joined with 、 when many is set.
    None when the file has no such item."""
    pre = f'**{label}**：'
    for k, l in enumerate(lines):
        if l.startswith(pre):
            rest = l[len(pre):].strip()
            if rest:
                return rest
            items = []
            for m in lines[k + 1:]:
                if m.startswith('- '):
                    items.append(m[2:].strip())
                elif not (m.startswith('  ') and items):
                    break
            return ('、'.join(items) if many else items[0]) if items else ''
    return None


def head_match(lines: list[str], label: str, pat: re.Pattern) -> str | None:
    v = head_value(lines, label)
    m = pat.match(v) if v else None
    return m.group(1) if m else None
FILE_DEP_RE = re.compile(rf'\[\[Task ({ID})\]\]')
ROW_DEP_RE = re.compile(rf'^\[\[Task ({ID})\]\] (⬜|🔄|⏸|✅|⊘)$')
# A wikilink in a table cell escapes its alias bar as \|, so the target stops at a backslash too.
WIKI_RE = re.compile(r'!?\[\[([^\]|#\\]+)(?:#[^\]|]*)?(?:\\?\|[^\]]*)?\]\]')
DAY_RE = re.compile(r'^### (\d{4}-\d{2}-\d{2})\s*$')
LOG_RE = re.compile(r'^## \d+\. 日誌\s*$')
NONE = '—'
RELATED = '**Related**：'
RELATED_HEADER = '| Task | Reason |'
MD_LINK_RE = re.compile(r'\]\(([^)\s]+)\)')
OBSIDIAN_RE = re.compile(r'\]\((obsidian://(?:[^()\n]|\([^()\n]*\))*)\)')
ICONS = {'尚未開始': '⬜', '進行中': '🔄', '等待中': '⏸', '完成': '✅', '取消': '⊘'}
OPEN = ('尚未開始', '進行中', '等待中')   # the statuses of a task that is not complete
WAIT_RE = re.compile(r'^等 ?[^：\s][^：]*：\s*\S')   # 等待中——等 <who>：<what> (rule 26)
PLAIN = '白話說明'   # the last section of 1. 背景 in a task that is not complete (rule 30)
KNOWLEDGE_STAMP_RE = re.compile(r'^- 更新：\d{4}-\d{2}-\d{2} \d{2}:\d{2}，內容 `[0-9a-f]{12}`$')   # the line that knowledge_stamp.py writes (rule 31)
TOPIC_SECTIONS = ('適合寫成新 topic', '適合併進現有 topic', '不算知識')   # the sections of 6. 知識 with a "####" for each topic or matter (rule 31)
LEGEND = 'Status：⬜ 尚未開始'
LEGEND_ITEMS = [f'{icon} {word}' for word, icon in ICONS.items()]   # each one is in the legend (rule 9)
GAP_PREFIX = '空號：'
GAP_ITEM_RE = re.compile(r'^[1-9]\d*(?:\.[1-9]\d*)?$')


def parts(i: str) -> tuple[int, int]:
    """A task's number and, for a sub task, its number within the task (0 for a task itself)."""
    a, _, b = i.partition('.')
    return int(a), int(b or 0)


def table_order(ids) -> list[str]:
    """Tasks newest first, each followed by its own sub tasks in ascending order."""
    return sorted(ids, key=lambda i: (-parts(i)[0], parts(i)[1]))


class Report:
    def __init__(self) -> None:
        self.failed = 0
        self.passed = 0

    def check(self, rule: int, ok: bool, what: str, details: list[str] | None = None) -> None:
        """One line for a rule of check_tasks.md, by its number, and a line for each problem below a FAIL."""
        if ok:
            self.passed += 1
            print(f'[PASS] rule {rule}: {what}')
            return
        self.failed += 1
        print(f'[FAIL] rule {rule}: {what}')
        for d in details or []:
            print(f'         {d}')


def cells(row: str) -> list[str]:
    """The cells of a table row, the padding some rows carry removed."""
    return [c.strip() for c in row.strip().strip('|').split('|')]


class Source:
    """Where the files are read: the working tree, or, with --index, the index of git, which holds what the next
    commit holds. The git hooks give --index, so a change that a different session did not stage does not count.
    check_chores.py uses it too."""

    def __init__(self, index: bool = False) -> None:
        self.index = index
        self.blobs: dict[str, bytes] = {}   # the files of a folder that names() read from the index, by path
        self.roots: dict[str, Path] = {}

    def _git(self, where: Path, *args: str) -> bytes:
        r = subprocess.run(['git', '-C', str(where), *args], capture_output=True)
        if r.returncode:
            raise OSError(f'git {" ".join(args)}: {r.stderr.decode("utf-8", "replace").strip()}')
        return r.stdout

    def _root(self, where: Path) -> Path:
        while not where.is_dir():
            where = where.parent
        key = str(where.resolve())
        if key not in self.roots:
            self.roots[key] = Path(self._git(where, 'rev-parse', '--show-toplevel').decode('utf-8').strip())
        return self.roots[key]

    def text(self, path: Path) -> str:
        if not self.index:
            return path.read_text(encoding='utf-8-sig')
        root = self._root(path.parent)
        rel = path.resolve().relative_to(root.resolve()).as_posix()
        if rel in self.blobs:
            return self.blobs[rel].decode('utf-8-sig')
        return self._git(root, 'cat-file', 'blob', f':{rel}').decode('utf-8-sig')

    def names(self, folder: Path) -> list[str] | None:
        """The names of the files directly in the folder, or None when it is not there."""
        if not self.index:
            return sorted(p.name for p in folder.iterdir()) if folder.is_dir() else None
        root = self._root(folder)
        rel = folder.resolve().relative_to(root.resolve()).as_posix()
        out = self._git(root, 'ls-files', '-s', '-z', '--', '.' if rel == '.' else rel).decode('utf-8')
        entries = [e.split('\t', 1) for e in out.split('\0') if '\t' in e]
        here = [(meta.split()[1], p) for meta, p in entries if Path(p).parent.as_posix() == rel]
        if here:  # read all their blobs with one git process, not one for each file
            r = subprocess.run(['git', '-C', str(root), 'cat-file', '--batch'], capture_output=True,
                               input=''.join(f'{sha}\n' for sha, _ in here).encode())
            data, pos = r.stdout, 0
            for _, p in here:
                end = data.index(b'\n', pos)
                size = int(data[pos:end].split()[2])
                self.blobs[p] = data[end + 1:end + 1 + size]
                pos = end + 1 + size + 1
        names = sorted({Path(p).name for _, p in here})
        return names if names or folder.is_dir() else None


SOURCE = Source()


def read_summary(path: Path) -> tuple[list[str], list[list[str]], int]:
    """The summary's lines, the table's rows, and the line after them."""
    lines = SOURCE.text(path).split('\n')
    try:
        top = next(i for i, l in enumerate(lines) if same_header(l, HEADER))
    except StopIteration:
        print(f'{path}: no task table - a line "{HEADER}"', file=sys.stderr)
        sys.exit(2)
    rows, i = [], top + 2
    while i < len(lines) and lines[i].strip().startswith('|'):
        rows.append(cells(lines[i]))
        i += 1
    return lines, rows, i


def same_header(line: str, header: str) -> bool:
    return line.strip().replace(' ', '') == header.replace(' ', '')


def read_open_table(lines: list[str], name: str) -> tuple[int | None, list[list[str]] | str]:
    """Where the table under a name line starts, and its rows; or None and what is wrong."""
    at = next((i for i, l in enumerate(lines) if l.strip() == name), None)
    if at is None:
        return None, f'no name line "{name}"'
    i = at + 1
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i >= len(lines) or not same_header(lines[i], OPEN_HEADER):
        return None, f'no "{OPEN_HEADER}" below "{name}"'
    rows, i = [], i + 2
    while i < len(lines) and lines[i].strip().startswith('|'):
        rows.append(cells(lines[i]))
        i += 1
    return at, rows


def class_tables(lines: list[str]) -> list[tuple[int, int, list[list[str]] | str]]:
    """Table 2: each subtable, as the line of its "**表 2.N：<title>**" name, its number N, and its rows,
    or what is wrong with it."""
    out = []
    for i, l in enumerate(lines):
        if m := CLASS_RE.match(l.strip()):
            at, got = read_open_table(lines, l.strip())
            out.append((i, int(m.group(1)), got))
    return out


def open_rows(rows: list[list[str]], linked: list, icons: tuple[str, ...], extra: set | None = None) -> list[list[str]]:
    """Table 1 or table 2 as table 3's rows make it: each row with one of the icons, and each row of extra, the task row
    above each sub task of it, in table 3's order, with the tree lines counted again among the sub tasks that the table lists."""
    by_id = {lk[0]: r for r, lk in zip(rows, linked) if lk}
    keep = {i for i, r in by_id.items() if r[3] in icons} | ((extra or set()) & set(by_id))
    keep |= {str(parts(i)[0]) for i in keep if parts(i)[1] and str(parts(i)[0]) in by_id}
    ids = [lk[0] for lk in linked if lk and lk[0] in keep]
    last = {}
    for i in ids:
        if parts(i)[1]:
            last[parts(i)[0]] = i
    out = []
    for i in ids:
        line = '' if not parts(i)[1] else ('└─ ' if last[parts(i)[0]] == i else '├─ ')
        r = by_id[i]
        out.append([f'{line}[[Task {i}]]', r[2], r[3], r[4]])
    return out


def read_gaps(lines: list[str], after: int) -> tuple[list[str], list[str]]:
    """The numbers the 空號 line below the table lists, and what is wrong with the line."""
    found = [l.strip() for l in lines[after:] if l.strip().startswith(GAP_PREFIX)]
    if not found:
        return [], []
    problems = [] if len(found) == 1 else [f'{len(found)} 空號 lines, where one belongs']
    gaps: list[str] = []
    for x in (x.strip() for x in found[0][len(GAP_PREFIX):].rstrip('。').split('、')):
        if not GAP_ITEM_RE.match(x):
            problems.append(f'not a task number on the 空號 line: "{x}"')
        elif x in gaps:
            problems.append(f'on the 空號 line twice: {x}')
        else:
            gaps.append(x)
    return gaps, problems


def known_names(root: Path) -> set[str]:
    """The names of the files a wikilink can land on: in a git repository, the vault's files that git tracks or does
    not ignore, and that are there; elsewhere, every file under the vault."""
    try:
        out = subprocess.run(['git', '-C', str(root), 'ls-files', '--cached', '--others', '--exclude-standard', '-z'],
                             capture_output=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return {p.name for p in root.rglob('*') if p.is_file()}
    return {Path(p).name for p in out.decode('utf-8', 'replace').split('\0') if p and (root / p).is_file()}


def left_out(root: Path) -> list[str]:
    """The paths that a snapshot of publish-gestalt leaves out (EXCLUDED of publish_snapshot.py, or the "publish:" section
    of config.yaml) and that the workspace does not have: a clone of the public repository has none of them."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import publish_snapshot
    if (root / publish_snapshot.CONFIG).is_file():
        publish_snapshot.configure(root / publish_snapshot.CONFIG)
    return [p for p in publish_snapshot.EXCLUDED if not (root / p).exists()]


def links_outside_code(lines: list[str]) -> tuple[list[str], list[str], list[str]]:
    """The Markdown link targets, the wikilink names and the obsidian:// link targets of a file, leaving out fenced
    blocks and inline code. An obsidian:// target is taken whole, a space in it too, so that the space can be reported."""
    found, wikis, uris, fenced = [], [], [], False
    for l in lines:
        if l.lstrip().startswith(('```', '~~~')):
            fenced = not fenced
            continue
        if fenced:
            continue
        for part in re.split(r'(`[^`]*`)', l)[::2]:
            found += MD_LINK_RE.findall(part)
            wikis += [w.strip() for w in WIKI_RE.findall(part)]
            uris += OBSIDIAN_RE.findall(part)
    return found, wikis, uris


def obsidian_config() -> Path:
    """Obsidian's vault list on this system: the obsidian.json in Obsidian's settings folder."""
    if sys.platform == 'darwin':
        return Path.home() / 'Library' / 'Application Support' / 'obsidian' / 'obsidian.json'
    if os.name == 'nt':
        return Path(os.environ.get('APPDATA') or Path.home() / 'AppData' / 'Roaming') / 'obsidian' / 'obsidian.json'
    return Path(os.environ.get('XDG_CONFIG_HOME') or Path.home() / '.config') / 'obsidian' / 'obsidian.json'


def obsidian_vaults(config: Path) -> dict[str, list[Path]] | str:
    """The folders of the vaults Obsidian knows, under each vault's name (its folder's name) and its id, as an
    obsidian://open link may give either; or why the vault list cannot be read."""
    try:
        vaults: dict[str, list[Path]] = {}
        for vid, v in json.loads(config.read_text(encoding='utf-8'))['vaults'].items():
            folder = Path(v['path'])
            for key in {vid, folder.name}:
                vaults.setdefault(key, []).append(folder)
        return vaults
    except OSError as e:
        return f"Obsidian's vault list cannot be read: {config} - {e.strerror or e}"
    except (ValueError, KeyError, TypeError, AttributeError) as e:
        return f"Obsidian's vault list cannot be read: {config} - {type(e).__name__} {e}"


def obsidian_problem(target: str, vaults) -> str | None:
    """What keeps an obsidian://open link from opening the file it names, or None when nothing does. vaults is a
    callable that gives obsidian_vaults()'s result, read once for all the links. A value keeps a + as it is, as
    Obsidian does: only %XX is decoded. A link of another action, such as obsidian://search, is not checked."""
    if re.search(r'\s', target):
        return 'a space in the link, where %20 belongs'
    action, _, query = target[len('obsidian://'):].partition('?')
    params = dict(p.partition('=')[::2] for p in query.split('#')[0].split('&') if p)
    if action.strip('/') != 'open' or 'vault' not in params:
        return None
    known = vaults()
    if isinstance(known, str):
        return known
    name = unquote(params['vault'])
    if name not in known:
        return f'no vault "{name}" in Obsidian\'s vault list'
    if 'file' not in params:
        return None
    path = unquote(params['file'])
    if any((d / path).is_file() or (d / f'{path}.md').is_file() for d in known[name]):
        return None
    return f'no file "{path}" in the vault "{name}"'


KEEP_LIST = Path(__file__).resolve().parents[1] / 'references' / 'tw-keep-english.md'
SCAN_MD = Path(__file__).resolve().parents[1] / 'skills' / 'chinese' / 'scripts'
OFF_MARK = '<!-- keep-english: off -->'
OK_MARK = '<!-- keep-english: ok -->'
QUOTE_RE = re.compile(r'「([^」]*)」')
ABOUT_RE = re.compile(r'譯法|譯成|譯為|翻成|Flagged')


def renderings(files: dict[str, list[str]], order: list[str], label: str = 'Task {}') -> list[str]:
    """The Flagged renderings of the keep-English list in the files: one line for each file that has one, named by
    label; check_chores.py calls it too, with the chore files."""
    if not KEEP_LIST.is_file() or not SCAN_MD.is_dir():
        return []
    sys.path.insert(0, str(SCAN_MD))
    try:
        from scan_md import fence_spans, keep_english, prose_lines
    except ImportError:
        return []
    flag = {r: t for t, rs in keep_english(KEEP_LIST) for r in rs if re.search(r'[一-鿿]', r)}
    if not flag:
        return []
    words = '|'.join(map(re.escape, sorted(flag, key=len, reverse=True)))
    pat = re.compile(words)
    near = re.compile(f'({words}).{{0,6}}譯|譯.{{0,6}}({words})')
    found, total = [], 0
    for n in order:
        lines = files[n]
        if OFF_MARK in lines[:4]:
            continue
        log = next((k for k, l in enumerate(lines, 1) if LOG_RE.match(l)), len(lines) + 1)
        texts = [(1, lines[0])] if lines else []
        texts += [(k, t) for k, t in prose_lines(lines, fence_spans(lines)[1]) if k < log]
        hits = []
        for k, t in texts:
            if OK_MARK in lines[k - 1] or ABOUT_RE.search(t) or near.search(t):
                continue
            if any(q in flag for q in QUOTE_RE.findall(t)):
                continue
            hits += [f'L{k} {m.group(0)}→{flag[m.group(0)]}' for m in pat.finditer(t)]
        if hits:
            total += len(hits)
            more = f', … {len(hits) - 5} more' if len(hits) > 5 else ''
            found.append(f'{label.format(n)}: {", ".join(hits[:5])}{more}')
    return found


TEMPLATE = Path(__file__).resolve().parents[1] / 'templates' / 'Task-tmp.md'
TASK_TEMPLATES = ('templates/Task-tmp.md', 'templates/forge/Task-1-tmp.md', 'templates/forge/task-summary-tmp.md')


def templates_here(names: tuple[str, ...], root: Path) -> dict[str, list[str]]:
    """The lines of each template of the common skill group that names gives, by its path from the common skill
    group, when that group is in the workspace at root; none when it is not, as in a Forge."""
    common = Path(__file__).resolve().parents[1]
    if not common.is_relative_to(root.resolve()):
        return {}
    return {n: (common / n).read_text(encoding='utf-8-sig').split('\n') for n in names if (common / n).is_file()}
DATE_RE = re.compile(r'\d{4}-\d{2}-\d{2}')
STAMP_RE = re.compile(r'[（(]\d{4}-\d{2}-\d{2}(?:\s?[^\s，,、；;）)]{1,6})?[）)]')
TABLE_NAME_RE = re.compile(r'^\*\*表 (\d+)(?:\.(\d+))?：\S.*\*\*$')  # 表 N, or the sub table 表 N.M


def prose(lines: list[str], keep_headings: bool = False, keep_links: bool = False):
    """(line number, text) of each line outside a fenced block, with its inline code removed, and its link
    targets too unless keep_links; a heading only with keep_headings."""
    fenced = False
    for i, l in enumerate(lines, 1):
        if l.lstrip().startswith(('```', '~~~')):
            fenced = not fenced
            continue
        if fenced or (l.startswith('#') and not keep_headings):
            continue
        t = re.sub(r'`[^`]*`', '', l)
        if not keep_links:
            t = re.sub(r'\]\([^)]*\)', ']', t)
        yield i, t


def git_numbers(folder: Path, ref: str) -> set[int] | None:
    """The numbers of the tasks (not the sub tasks) in the folder at a git ref, or None without git or the ref."""
    try:
        r = subprocess.run(['git', '-C', str(folder), 'ls-tree', '--name-only', ref, '--', '.'], capture_output=True)
    except OSError:
        return None
    if r.returncode:
        return None
    out = set()
    for p in r.stdout.decode('utf-8', 'replace').splitlines():
        if (m := FILE_RE.match(Path(p.strip('"')).name)) and parts(m.group(1))[1] == 0:
            out.add(parts(m.group(1))[0])
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--summary', required=True, type=Path, help='the task-summary.md to check')
    ap.add_argument('--tasks-dir', type=Path, help='the folder of the Task N.md files (default: the summary own folder)')
    ap.add_argument('--vault', type=Path, required=True, help='the folder wikilinks resolve in: the root of the Obsidian vault, . when the workspace root is the vault')
    ap.add_argument('--obsidian-config', type=Path,
                    help="Obsidian's vault list, which obsidian://open links resolve in (default: the obsidian.json in Obsidian's settings folder)")
    ap.add_argument('--index', action='store_true', help='read the task files and the summary from the index of git, as the next commit has them')
    a = ap.parse_args()
    SOURCE.index = a.index
    if not a.vault.is_dir():
        print(f'--vault {a.vault}: not a folder', file=sys.stderr)
        sys.exit(2)
    folder = a.tasks_dir or a.summary.parent
    try:
        lines, rows, after = read_summary(a.summary)
        names = SOURCE.names(folder)
        if names is None:
            raise OSError(f'{folder} is not a folder')
        names = [n for n in names if n != a.summary.name and not n.startswith('.')]
        files: dict[str, list[str]] = {}
        for name in names:
            if m := FILE_RE.match(name):
                files[m.group(1)] = SOURCE.text(folder / name).split('\n')
    except (OSError, UnicodeDecodeError) as e:
        print(f'{a.summary}: cannot be read - {e}', file=sys.stderr)
        sys.exit(2)

    rep = Report()
    order = table_order(files)
    print(f'{a.summary}: {len(files)} task files in {folder}, {len(rows)} table rows')

    # 1. files, and the gaps the 空號 line lists
    stray = [n for n in names if not FILE_RE.match(n)]
    gaps, numbering = read_gaps(lines, after)
    numbering += [f'Task {g} is on the 空號 line and has a file' for g in gaps if g in files]
    tops = {parts(i)[0] for i in files if parts(i)[1] == 0}
    top_gaps = {parts(g)[0] for g in gaps if parts(g)[1] == 0}
    lost = [t for t in range(1, max(tops | top_gaps, default=0) + 1) if t not in tops | top_gaps]
    if lost:
        numbering.append(f'tasks with no file, not on the 空號 line: {", ".join(map(str, lost))}')
    for t in sorted({parts(i)[0] for i in [*files, *gaps] if parts(i)[1]}):
        subs = {parts(i)[1] for i in files if parts(i)[0] == t and parts(i)[1]}
        sub_gaps = {parts(g)[1] for g in gaps if parts(g)[0] == t and parts(g)[1]}
        if subs and t not in tops:
            numbering.append(f'sub tasks of Task {t}, which has no file')
        elif sub_gaps and t not in tops | top_gaps:
            numbering.append(f'sub tasks of Task {t} on the 空號 line, a task with no file and not on the line')
        lost = [m for m in range(1, max(subs | sub_gaps) + 1) if m not in subs | sub_gaps]
        if lost:
            numbering.append(f'sub tasks of Task {t} with no file, not on the 空號 line: ' + ', '.join(f'{t}.{m}' for m in lost))
    rep.check(1, not stray and not numbering,
              'the folder holds only Task N.md and Task N.M.md files (and the summary); each number up to the largest has a file or is on the 空號 line, not both; each sub task has its task',
              [f'not a Task N.md file: {n}' for n in stray] + numbering)

    # 2. rows, matched to files by the number their link names
    linked = []
    for r in rows:
        m = LINK_RE.match(r[0]) if r else None
        linked.append((m.group(2), f'[[Task {m.group(2)}]]', m.group(1) or '') if m and len(r) == 5 else None)
    bad_rows = [f'row {k + 1}: {" | ".join(r)[:80]}' for k, (r, lk) in enumerate(zip(rows, linked)) if lk is None]
    rep.check(2, not bad_rows, 'every row has five cells and opens with a [[Task N]] link, a sub task\'s after its tree line', bad_rows)
    row_order = [lk[0] for lk in linked if lk]
    rep.check(2, row_order == order, "one row per file, newest first, each task's sub tasks right below it in ascending order",
              [f'rows:  {", ".join(map(str, row_order))}', f'files: {", ".join(map(str, order))}'])

    last_sub = {}
    for i in files:
        t, m = parts(i)
        if m:
            last_sub[t] = max(last_sub.get(t, 0), m)
    lines_off = []
    for lk in linked:
        if not lk:
            continue
        t, m = parts(lk[0])
        want = '' if not m else ('└─ ' if m == last_sub.get(t) else '├─ ')
        if lk[2] != want:
            lines_off.append(f'Task {lk[0]}: "{lk[2].strip() or "no line"}" where "{want.strip() or "no line"}" belongs')
    rep.check(2, not lines_off, 'each sub task row has its tree line, "└─" for the last of its task and "├─" before it; a task row has none', lines_off)

    by_number = {lk[0]: (r, lk[1]) for r, lk in zip(rows, linked) if lk}
    links, heads, titles, missing, dates, icons = [], [], [], [], [], []
    for n in order:
        body = files[n]
        first = next((l for l in body if l.strip()), '')
        hm = HEADING_RE.match(first)
        if not hm or hm.group(1) != n or '|' in hm.group(2):
            heads.append(f'Task {n}.md opens with: {first[:70]}')
        title = hm.group(2) if hm else None
        status = head_match(body, 'Status', STATUS_VAL_RE)
        raised = head_match(body, 'Raised', RAISED_VAL_RE)
        k = next((i for i, l in enumerate(body) if l.strip() == '**Status**：'), None)
        if k is not None:
            more = 0
            for l in body[k + 2:]:
                if not l.startswith('- '):
                    break
                more += 1
            if more:
                missing.append(f'Task {n}: the Status list has {more + 1} items, not one')
        if status is None or raised is None:
            missing.append(f'Task {n}: ' + ', '.join(w for w, v in (('no Status line', status), ('no Raised line with a date', raised)) if v is None))
        if n not in by_number:
            continue
        r, target = by_number[n]
        if target != f'[[Task {n}]]':
            links.append(f'Task {n}: links to {target[:60]}')
        if title is not None and r[2] != title:
            titles.append(f'Task {n}: row "{r[2][:40]}", heading "{title[:40]}"')
        if raised is not None and r[1] != raised:
            dates.append(f'Task {n}: row {r[1]}, file {raised}')
        if status is not None and ICONS.get(status) != r[3]:
            icons.append(f'Task {n}: row {r[3]}, Status "{status}"' + ('' if status in ICONS else ' - not one of ' + '/'.join(ICONS)))

    rep.check(3, not links, 'each row links to [[Task N]], its own file, and the file is there', links)
    rep.check(4, not heads, 'each file opens with "# Task N - <title>", N the one in its name, and no "|" in the title', heads)
    rep.check(5, not titles, "each row's Title is its file's title", titles)
    rep.check(6, not missing, 'each file has a Status line and a Raised line with a date, and a Status list has one item', missing)
    rep.check(7, not dates, "each row's Raised is its file's", dates)
    rep.check(8, not icons, "each row's icon is its Status line's word: 尚未開始 ⬜, 進行中 🔄, 等待中 ⏸, 完成 ✅, 取消 ⊘", icons)

    # 9. legend, below the heading of its section when the summary has its sections
    rest = [l for l in lines[after:] if l.strip()]
    tail = rest[1] if rest[:1] == [SECTIONS[3]] and len(rest) > 1 else (rest[0] if rest else '')
    if not tail.startswith(LEGEND):
        legend = [f'found: {tail[:60]}']
    else:
        legend = [f'the legend has no "{x}": add it' for x in LEGEND_ITEMS if x not in tail]
    rep.check(9, not legend, 'the legend of the icons follows the table, and gives each icon: ' + '　'.join(LEGEND_ITEMS), legend)

    # 10. references
    broken = []
    root = a.vault
    known = known_names(root)
    absent = left_out(root)
    vault_list: list = []

    def vaults():
        if not vault_list:
            vault_list.append(obsidian_vaults(a.obsidian_config or obsidian_config()))
        return vault_list[0]

    for n in order:
        md_links, wikis, uris = links_outside_code(files[n])
        for w in wikis:
            if w.split('/')[-1] not in known and w.split('/')[-1] + '.md' not in known:
                broken.append(f'Task {n}: [[{w[:70]}]]')
        for tg in md_links:
            if re.match(r'[A-Za-z][A-Za-z0-9+.-]*:|#|/', tg) or '<' in tg or '{' in tg:
                continue
            target = (folder / unquote(tg.split('#')[0])).resolve()
            if not target.exists():
                inside = target.relative_to(root.resolve()).as_posix() if target.is_relative_to(root.resolve()) else ''
                if not any(inside == p or inside.startswith(p + '/') for p in absent):
                    broken.append(f'Task {n}: {tg[:70]}')
        for u in uris:
            if problem := obsidian_problem(u, vaults):
                broken.append(f'Task {n}: {u[:70]} - {problem}')
    rep.check(10, not broken, 'each wikilink, relative link and obsidian://open link in a task file lands on a file that exists', broken)

    # 11-14. dependencies: what the files say, what the rows repeat, where they point, how current the icons are
    in_file: dict[str, list[str] | None] = {}
    malformed, cols, targets, stale = [], [], [], []
    for n in order:
        val = head_value(files[n], 'Depends on', many=True)
        if val is None:
            malformed.append(f'Task {n}: no Depends on line')
            in_file[n] = None
        elif val == NONE:
            in_file[n] = []
        else:
            found = FILE_DEP_RE.findall(val)
            rest = FILE_DEP_RE.sub('', val).replace('、', '').strip()
            if not found or rest:
                malformed.append(f'Task {n}: {val[:70]}')
                in_file[n] = None
            else:
                in_file[n] = list(found)
    for n in order:
        if n not in by_number:
            continue
        cell = by_number[n][0][4]
        row_deps: list[str] = []
        shown: list[str] = []
        if cell != NONE:
            ms = [ROW_DEP_RE.match(x.strip()) for x in cell.split('、')]
            if not all(ms):
                cols.append(f'Task {n}: the cell reads "{cell[:70]}"')
                continue
            row_deps = [m.group(1) for m in ms]
            shown = [m.group(2) for m in ms]
        if in_file[n] is not None and in_file[n] != row_deps:
            cols.append(f'Task {n}: row {row_deps or NONE}, file {in_file[n] or NONE}')
        for d, icon in zip(row_deps, shown):
            now = by_number[d][0][3] if d in by_number else None
            if now is not None and icon != now:
                stale.append(f'Task {n}: shows Task {d} as {icon}, which is now {now}')
    for n, deps in in_file.items():
        for d in deps or []:
            if d == n:
                targets.append(f'Task {n}: depends on itself')
            elif d not in files:
                targets.append(f'Task {n}: Task {d} has no file')
    graph = {n: [d for d in deps or [] if d in files and d != n] for n, deps in in_file.items()}
    state: dict[str, int] = {}

    def visit(n: str, path: list[str]) -> None:
        state[n] = 1
        for d in graph.get(n, []):
            if state.get(d) == 1:
                targets.append('a loop: ' + ' -> '.join(f'Task {x}' for x in path[path.index(d):] + [d]))
            elif d not in state:
                visit(d, path + [d])
        state[n] = 2

    for n in order:
        if n not in state:
            visit(n, [n])

    rep.check(11, not malformed, 'each file has a Depends on line of links to tasks, or —, and nothing else', malformed)
    rep.check(12, not cols, "each row's Depends on cell lists the tasks its file lists, in the same order", cols)
    rep.check(13, not targets, 'each task depended on exists, none depends on itself, and no chain of dependencies loops back', targets)
    rep.check(14, not stale, "the icon after each link in a Depends on cell is that task's own icon now", stale)

    # 15. day sections
    days = []
    for n in order:
        found, fenced = [], False
        for l in files[n]:
            if l.lstrip().startswith(('```', '~~~')):
                fenced = not fenced
            elif not fenced and (m := DAY_RE.match(l)):
                found.append(m.group(1))
        raised = head_match(files[n], 'Raised', RAISED_VAL_RE)
        timed = '## 3. 規劃' in files[n]
        real = True
        for d in found:
            try:
                date.fromisoformat(d)
            except ValueError:
                real = False
                days.append(f'Task {n}: {d} is not a real date')
        if not found:
            days.append(f'Task {n}: no "### YYYY-MM-DD" section')
        elif real:
            if found != sorted(set(found), reverse=not timed):
                days.append(f'Task {n}: not one per day, {"oldest" if timed else "newest"} first: {", ".join(found)}')
            elif raised is not None and min(found) != raised:
                days.append(f'Task {n}: oldest section {min(found)}, Raised {raised}')
    rep.check(15, not days, 'each file has one "### YYYY-MM-DD" section per day, newest first (oldest first in the layout of Task-tmp.md), the oldest being its Raised day', days)

    # 16. numbered chapters
    FIXED = ['1. 背景', '2. 結論', '3. 過程', '4. 要做的', '5. 驗證', '6. 與其他 task 的關係', '7. 知識', '8. 日誌']
    PLANNED = ['1. 背景', '2. 結論', '3. 規劃', '4. 要做的', '5. 驗證', '6. 知識', '7. 日誌']
    secs = []
    for n in order:
        heads2, first_day, fenced = [], None, False
        for k, l in enumerate(files[n]):
            if l.lstrip().startswith(('```', '~~~')):
                fenced = not fenced
            elif not fenced and l.startswith('## '):
                heads2.append((k, l[3:].strip()))
            elif not fenced and first_day is None and DAY_RE.match(l):
                first_day = k
        names2 = [h for _, h in heads2]
        if names2 not in (FIXED, PLANNED):
            secs.append(f'Task {n}: "##" chapters {names2}, expected {PLANNED} (Task-tmp.md) or the earlier {FIXED}')
        elif first_day is not None and first_day < heads2[-1][0]:
            secs.append(f'Task {n}: a day section comes before "## {names2[-1]}"')
    rep.check(16, not secs, 'each file has the numbered "##" chapters in order: ' + ', '.join(PLANNED) + ' (Task-tmp.md), or the earlier ' + ', '.join(FIXED) + '; day sections are inside the last', secs)

    # 17. renderings the keep-English list flags
    tmpl = templates_here(TASK_TEMPLATES, a.vault)
    flagged = renderings(files, order) + renderings(tmpl, sorted(tmpl), '{}')
    rep.check(17, not flagged,
              'no task file and no task template writes a rendering that the keep-English list flags: keep the term in English', flagged)
    late_rows = [0]

    # 18. table 1 and table 2, the tasks in progress and not yet done: what table 3 makes of them
    top3 = next((i for i, l in enumerate(lines) if same_header(l, HEADER)), len(lines))
    off = []

    def compare(k, got, want):
        diff = []
        for j in range(max(len(want), len(got))):
            g = ' | '.join(got[j]) if j < len(got) else '(none)'
            e = ' | '.join(want[j]) if j < len(want) else '(none)'
            if g != e:
                diff.append(f'table {k} row {j + 1}: "{g[:70]}", where table 3 gives "{e[:70]}"')
        if diff:
            off.extend([f'table {k} has {len(got)} rows, table 3 gives {len(want)}'] + diff[:10])

    at1, got1 = read_open_table(lines, TABLE1)
    if at1 is None:
        off.append(f'table 1: {got1}')
    else:
        if not at1 < top3:
            off.append('table 1 is not in its place: table 1, table 2, then table 3')
        compare(1, got1, open_rows(rows, linked, ('🔄',)))
    if any(l.strip() == OLD_TABLE2 for l in lines):
        off.append(f'table 2 is one table under "{OLD_TABLE2}": write it as subtables, each under its "**表 2.N：<title>**" line')
    if any(OLD_CLASS_RE.match(l.strip()) for l in lines):
        off.append('table 2 has "**Class N - <title>**" lines: write each as "**表 2.N：<title>**"')
    tables, got2, cls = class_tables(lines), [], {}
    nums = [n for _, n, _ in tables]
    if nums != list(range(1, len(nums) + 1)):
        off.append('the subtables of table 2 are not numbered 2.1, 2.2, 2.3, ... in order: ' + ', '.join(f'2.{n}' for n in nums))
    for i, n, got in tables:
        if isinstance(got, str):
            off.append(f'table 2.{n}: {got}')
            continue
        if not (at1 or -1) < i < top3:
            off.append(f'table 2.{n} is not in its place: below table 1 and above table 3')
        if not got:
            off.append(f'table 2.{n} has no row')
        for r in got:
            if lk := LINK_RE.match(r[0]):
                task = str(parts(lk.group(2))[0])
                if cls.setdefault(task, n) != n:
                    off.append(f'Task {lk.group(2)} is in table 2.{n}, and its task is in table 2.{cls[task]}')
        got2 += got

    # a task done or cancelled today or yesterday can stay in table 2, after the open tasks of its subtable
    icon_of = {lk[0]: r[3] for r, lk in zip(rows, linked) if lk}
    done = {lk.group(2) for r in got2 if (lk := LINK_RE.match(r[0])) and icon_of.get(lk.group(2)) in ('✅', '⊘')}

    def key(r):
        lk = LINK_RE.match(r[0])
        if not lk:
            return (0, False)
        root = str(parts(lk.group(2))[0])
        return (cls.get(root, 0), icon_of.get(root) in ('✅', '⊘'))
    compare(2, got2, sorted(open_rows(rows, linked, ('⬜', '🔄', '⏸'), done), key=key))
    since = (date.today() - timedelta(days=1)).isoformat()
    stale = []
    for i in sorted(done, key=parts):
        days = [m.group(1) for l in files.get(i, []) if (m := DAY_RE.match(l))]
        if days and max(days) < since:
            stale.append(f'Task {i}: last day {max(days)}')
    if stale:
        print(f'[WARN] rule 18: {len(stale)} task(s) in table 2 were done or canceled before yesterday: remove their rows')
        for x in stale:
            print(f'         {x}')
        late_rows[0] = len(stale)
    rep.check(18, not off, "table 1 (🔄) and table 2 (⬜, 🔄, ⏸) come above table 3 - table 1 after its name line, table 2 as a set "
              'of subtables, each after its "**表 2.N：<title>**" line, numbered from 2.1 - and list table 3\'s rows of their icons, '
              'the task above each sub task, by subtable and then in order, cell for cell, the tree lines counted again', off)

    # 19. the Related table of a file made from Task-tmp.md
    rel = []
    for n in order:
        body = files[n]
        k = next((i for i, l in enumerate(body) if l.startswith(RELATED)), None)
        if k is None or body[k][len(RELATED):].strip():
            continue
        j = next((i for i in range(k + 1, len(body)) if body[i].strip()), None)
        first = body[j] if j is not None else ''
        if first.strip() == '- ' + NONE:
            continue
        if not same_header(first, RELATED_HEADER):
            rel.append(f'Task {n}: Related holds "{first[:50]}", not "- —" or the header {RELATED_HEADER}')
            continue
        for l in body[j + 2:]:
            if not l.startswith('|'):
                break
            c = cells(l)
            if len(c) == 2 and re.fullmatch(r'Task \S+ @ \S+ - \S.*', c[0]):
                continue
            m = re.fullmatch(rf'\[\[Task ({ID})\]\] - (.+)', c[0]) if len(c) == 2 else None
            if not m:
                rel.append(f'Task {n}: Related row "{l[:60]}" is not | [[Task N]] - <title> | <reason> |')
            elif m.group(1) not in by_number:
                rel.append(f'Task {n}: Related names Task {m.group(1)}, which table 3 does not have')
            elif by_number[m.group(1)][0][2] != m.group(2).strip():
                rel.append(f'Task {n}: Related gives Task {m.group(1)} the title "{m.group(2)[:40]}", table 3 "{by_number[m.group(1)][0][2][:40]}"')
    rep.check(19, not rel, 'each Related table has the columns Task and Reason, and each Task cell is [[Task N]] - <the title table 3 gives>', rel)

    # 20. the sections of the summary: the four of SECTIONS
    heads2 = [(i, l.strip()) for i, l in enumerate(lines) if l.startswith('## ')]
    sec = []
    if tuple(h for _, h in heads2) != SECTIONS:
        sec.append('the "##" headings are ' + (', '.join(f'"{h}"' for _, h in heads2) or 'none') + ', not ' + ', '.join(f'"{h}"' for h in SECTIONS))
    else:
        at = [i for i, _ in heads2]
        j = next((i for i, l in enumerate(lines) if l.strip() == TABLE1), None)
        if j is not None and not at[0] < j < at[1]:
            sec.append(f'table 1 is not in "{SECTIONS[0]}"')
        for i, n, _ in class_tables(lines):
            if not at[1] < i < at[2]:
                sec.append(f'table 2.{n} is not in "{SECTIONS[1]}"')
        if not at[2] < top3 < at[3]:
            sec.append(f'table 3 is not in "{SECTIONS[2]}"')
        nxt = next((l for l in lines[at[3] + 1:] if l.strip()), '')
        if not nxt.startswith(LEGEND):
            sec.append(f'"{SECTIONS[3]}" does not open with the legend: {nxt[:60]}')
    rep.check(20, not sec, 'the summary has the "##" sections ' + ', '.join(f'"{h}"' for h in SECTIONS) + ', in order: '
              'table 1 in the first, the subtables of table 2 in the second, table 3 in the third, the legend and the 空號 line in the fourth', sec)

    # 21. the summary of each day that is over, in a file made from Task-tmp.md
    sums = []
    for n in order:
        body = files[n]
        if '## 3. 規劃' not in body:
            continue
        start = next((i for i, l in enumerate(body) if l.strip() == '## 7. 日誌'), None)
        if start is None:
            continue
        secs, fenced = [], False
        for i in range(start + 1, len(body)):
            l = body[i]
            if l.lstrip().startswith(('```', '~~~')):
                fenced = not fenced
            elif not fenced and (m := DAY_RE.match(l)):
                secs.append([m.group(1), []])
            elif secs and not fenced:
                secs[-1][1].append(l)
        status = head_match(body, 'Status', STATUS_VAL_RE) or ''
        done = status in ('完成', '取消')
        for k, (d, sec) in enumerate(secs):
            if k == len(secs) - 1 and not done:
                break
            topics = [(i, l.strip()) for i, l in enumerate(sec) if l.startswith('#### ')]
            if [t for _, t in topics] != ['#### 當天摘要', '#### 當天成果']:
                sums.append(f'Task {n}: {d} has the topics ' + (', '.join(t[5:] for _, t in topics) or 'none') + ', not only 當天摘要 and 當天成果')
                continue
            summary = sec[topics[0][0] + 1:topics[1][0]]
            result = [l for l in sec[topics[1][0] + 1:] if l.strip()]
            items, bad = [], False
            for l in summary:
                if not l.strip():
                    continue
                if l.startswith('- '):
                    items.append(0)
                elif l.startswith('  - ') and items:
                    items[-1] += 1
                elif l.startswith('  ') and not l.lstrip().startswith('-') and items:
                    pass   # the next sentence of an item, on a line of its own, as md-style.md asks
                else:
                    bad = True
            if bad or not items or any(not 1 <= c <= 5 for c in items):
                sums.append(f'Task {n}: the 當天摘要 of {d} is not items with one to five sub items each')
            if not result or not result[0].startswith('- 狀態：') or not result[0][len('- 狀態：'):].strip():
                sums.append(f'Task {n}: the 當天成果 of {d} does not open with a "- 狀態：" item')
    rep.check(21, not sums, 'in a file made from Task-tmp.md, each day section but the last has only "#### 當天摘要", its items with one to five '
              'sub items each, and "#### 當天成果", opening with its "- 狀態：" item; the last one too when the task is 完成 or 取消', sums)

    # 22. check boxes
    boxes = []
    for n in order:
        fenced = False
        for i, l in enumerate(files[n], 1):
            if l.lstrip().startswith(('```', '~~~')):
                fenced = not fenced
                continue
            if not fenced and BOX_RE.match(l):
                boxes.append(f'Task {n}: line {i} starts its list item with a check box: {l.strip()[:60]}')
    rep.check(22, not boxes, 'no list item of a task file starts with [ ] or [x]: it starts with ⬜, 🔄, ⏸, ✅ or ⊘', boxes)

    planned = [n for n in order if '## 3. 規劃' in files[n]]

    # 23. the number of a new task: above the largest number at HEAD and on origin/main
    high = []
    at_head, at_main = git_numbers(folder, 'HEAD'), git_numbers(folder, 'origin/main')
    if at_head is not None:
        top = max(at_head | (at_main or set()), default=0)
        for n in sorted({parts(i)[0] for i in files if parts(i)[1] == 0} - at_head):
            if n <= top:
                high.append(f'Task {n}: a new task, and the largest number at HEAD or on origin/main is {top}: '
                            f'give it the number {top + 1} or more')
    rep.check(23, not high, 'each new task has a number above the largest number at HEAD and on origin/main', high)

    # 24. a sentence below the 空號 line
    gap_at = next((i for i in range(after, len(lines)) if lines[i].strip().startswith(GAP_PREFIX)), None)
    no_why = []
    if gap_at is not None:
        nxt = next((l.strip() for l in lines[gap_at + 1:] if l.strip()), '')
        if not nxt or nxt.startswith(('#', '|', GAP_PREFIX)):
            no_why.append(f'the 空號 line is not followed by a sentence: write that the tasks moved to a different workspace')
    rep.check(24, not no_why, 'a sentence below the 空號 line tells why the numbers have no file', no_why)

    # 25. the placeholders of Task-tmp.md
    marks = sorted(set(re.findall(r'\{[^{}\n]+\}', TEMPLATE.read_text(encoding='utf-8')))) if TEMPLATE.is_file() else []
    left = []
    for n in order:
        for i, t in prose(files[n]):
            left += [f'Task {n}: line {i} - {m}: replace it with its value' for m in marks if m in t]
    rep.check(25, not left, 'no task file keeps a placeholder of Task-tmp.md', left)

    # 26. the state of the work after the status word
    bare = []
    for n in order:
        v = head_value(files[n], 'Status')
        if v and re.match(r'^[^—]+——\s*$', v):
            bare.append(f'Task {n}: the Status item is "{v}": write the state of the work after ——')
        elif v and v.startswith('等待中——') and not WAIT_RE.match(v[len('等待中——'):]):
            bare.append(f'Task {n}: the Status item is "{v[:50]}": write "等待中——等 <who>：<what>"')
    rep.check(26, not bare, 'each Status item gives the state of the work after ——; 等待中 gives "等 <who>：<what>"', bare)

    # 27. no date stamp in 3. 規劃, and no date in the heading of a topic
    stamps = []
    for n in planned:
        chapter = ''
        for i, t in prose(files[n], keep_headings=True):
            if t.startswith('## '):
                chapter = t[3:].strip()
            if re.match(r'#{3,} ', t) and not DAY_RE.match(t) and DATE_RE.search(t):
                stamps.append(f'Task {n}: line {i} - a date in a heading: remove it, the day section gives the date')
            elif chapter == '3. 規劃':
                stamps += [f'Task {n}: line {i} - "{m.group(0)}": remove it, the log gives the date' for m in STAMP_RE.finditer(t)]
    rep.check(27, not stamps, 'no date stamp in 3. 規劃, and no date in a heading other than a day section', stamps)

    # 28. tables: not indented, each after its "**表 N：<name>**" line, numbered from 1;
    # sub tables 表 N.1, 表 N.2, ... take the place of 表 N
    tabs = []
    for n in planned:
        last, prev, fenced, body = (0, 0), '', False, files[n]
        for i, l in enumerate(body, 1):
            if l.lstrip().startswith(('```', '~~~')):
                fenced = not fenced
            if fenced or not l.lstrip().startswith('|') or (i > 1 and body[i - 2].lstrip().startswith('|')):
                if l.strip() and not fenced:
                    prev = l.strip()
                continue
            if l != l.lstrip():
                tabs.append(f'Task {n}: line {i} - the table is indented: start it at the left margin')
            if prev == RELATED:
                continue
            m = TABLE_NAME_RE.match(prev)
            nexts = [f'{last[0] + 1}', f'{last[0] + 1}.1'] + ([f'{last[0]}.{last[1] + 1}'] if last[1] else [])
            if not m:
                tabs.append(f'Task {n}: line {i} - no "**表 {last[0] + 1}：<name>**" line before the table')
                continue
            got = m.group(1) + (f'.{m.group(2)}' if m.group(2) else '')
            if got not in nexts:
                tabs.append(f'Task {n}: line {i} - 表 {got}, where 表 {" or 表 ".join(nexts)} comes next')
            last = (int(m.group(1)), int(m.group(2) or 0))
    rep.check(28, not tabs, 'each table of a task file starts at the left margin, after its "**表 N：<name>**" line, numbered from 1', tabs)

    # 29. an item of 6. 知識 with ✅ gives the link to its topic
    unlinked = []
    for n in planned:
        chapter = ''
        for i, t in prose(files[n], keep_headings=True, keep_links=True):
            if t.startswith('## '):
                chapter = t[3:].strip()
            elif chapter == '6. 知識' and re.match(r'\s*- ✅', t) and not re.search(r'\[\[[^\]]+\]\]|\]\([^)]+\)', t):
                unlinked.append(f'Task {n}: line {i} - ✅ with no link: add the link to the topic')
    rep.check(29, not unlinked, 'each item of 6. 知識 that has ✅ gives the link to its topic', unlinked)

    # 30. an open task ends 1. 背景 with ### 白話說明, whose last line starts with 一句話：
    plain = []
    for n in order:
        if head_match(files[n], 'Status', STATUS_VAL_RE) not in OPEN:
            continue
        body = files[n]
        start = next((i for i, l in enumerate(body) if l.strip() == '## 1. 背景'), None)
        if start is None:
            continue
        end = next((i for i in range(start + 1, len(body)) if body[i].startswith('## ')), len(body))
        subs = [i for i in range(start + 1, end) if body[i].startswith('### ')]
        if not subs or body[subs[-1]].strip() != f'### {PLAIN}':
            plain.append(f'Task {n}: 1. 背景 does not end with "### {PLAIN}": add it, as Task-tmp.md shows')
            continue
        text = [(i, l.strip()) for i, l in enumerate(body[subs[-1] + 1:end], subs[-1] + 2) if l.strip()]
        if not text:
            plain.append(f'Task {n}: line {subs[-1] + 1} - "### {PLAIN}" is empty: write the explanation')
        elif not re.sub(r'^(?:- |\*\*)+', '', text[-1][1]).startswith('一句話'):
            plain.append(f'Task {n}: line {text[-1][0]} - the last line of "### {PLAIN}" does not start with 一句話：: add the summary in one sentence')
    rep.check(30, not plain, f'each task that is 尚未開始, 進行中 or 等待中 ends 1. 背景 with "### {PLAIN}", whose last line starts with 一句話：', plain)

    # 31. in an open task, each item of 適合寫成新 topic, 適合併進現有 topic and 不算知識 is in a "#### <Title>" section,
    #     and no item is before the three "###" sections, except the stamp of knowledge_stamp.py on the first line
    loose = []
    for n in planned:
        if head_match(files[n], 'Status', STATUS_VAL_RE) not in OPEN:
            continue
        body = files[n]
        start = next((i for i, l in enumerate(body) if l.strip() == '## 6. 知識'), None)
        if start is None:
            continue
        end = next((i for i in range(start + 1, len(body)) if body[i].startswith('## ')), len(body))
        section, seen = '', False
        first = next((i for i in range(start + 1, end) if body[i].strip()), end)
        for i in range(start + 1, end):
            l = body[i]
            if i == first and KNOWLEDGE_STAMP_RE.match(l.rstrip()):
                continue
            if l.startswith('### '):
                section, seen = l[4:].strip(), False
            elif l.startswith('#### '):
                seen = True
            elif (section in TOPIC_SECTIONS or not section) and not seen and l.strip() not in ('', '—') \
                    and not l.lstrip().startswith('<!--'):
                where = f'of {section} before its first "#### <Title>" section' if section else 'before the three "###" sections'
                loose.append(f'Task {n}: line {i + 1} - an item {where}: '
                             'put each topic or matter in a section of its own, as task-rules.md tells')
                seen = True   # one message for each section
    rep.check(31, not loose, 'in each task that is 尚未開始, 進行中 or 等待中, each item of 適合寫成新 topic, '
              '適合併進現有 topic and 不算知識 is in a "#### <Title>" section', loose)

    print(f'\nverdict: {"PASS" if not rep.failed else "FAIL"} - {rep.passed} passed, {rep.failed} failed'
          + (f', {late_rows[0]} warning(s)' if late_rows[0] else ''))
    sys.exit(1 if rep.failed else 0)


if __name__ == '__main__':
    main()
