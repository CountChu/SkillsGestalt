#!/usr/bin/env python3
"""Check that a workspace's task list agrees with itself: its summary table and its task files.

The workspace keeps work that outlives one session as one file per task, in the same folder as the
summary (an Obsidian vault folder; links between them are wikilinks):

  task-summary.md      the opening paragraph, table 1 of the tasks in progress, table 2 of the tasks not done (its
                       subtables 2.1, 2.2, ...), table 3 of all the tasks, the legend of its icons, and the 空號
                       line; the sections "## 1. 正在進行的" (table 1), "## 2. 尚未完成的" (table 2), "## 3. 所有
                       Task" (table 3) and "## 4. 圖例" (the legend and the 空號 line) hold them
  Task N.md            one task: its heading, its Status line, its Raised line, and what it says
  Task N.M.md          a sub task of Task N, numbered from 1 within it, in the same form as a task

A number is used once. A task or a sub task that moves to another workspace leaves its number behind as a
gap, and no later task takes it: the summary lists the gaps on one line below the table, each number once,
divided by 、 - a line it leaves out while there are none:

  空號：18.1、18.3、28。

A task file opens with its heading and its head (a file made from Task-tmp.md writes each item of the head as
its bold line alone, with "- " sub items below it: the first one gives the Status and the Raised values, and
each one of Depends on gives one link, or —):

  # Task N - <title>

  **Status**：<尚未開始|進行中|完成|取消>——<the detail>
  **Raised**：<YYYY-MM-DD>，<why it was raised>
  **Depends on**：<[[Task M]]、[[Task K]]，or —>

Then the numbered chapters, in this order: "## 1. 背景", "## 2. 結論", "## 3. 過程", "## 4. 要做的",
"## 5. 驗證", "## 6. 與其他 task 的關係", "## 7. 知識", "## 8. 日誌" ("###" inside them is free; a chapter with nothing to say holds "—").
A file made from templates/Task-tmp.md, as task-rules.md now asks (Task 143), instead plans before the work,
keeps its process in the log, and has a "**Goal**：" line below its Status line and a "**Related**：" list of
its relations to other tasks below its Depends on line, so that its chapters are "## 1. 背景", "## 2. 結論", "## 3. 規劃", "## 4. 要做的", "## 5. 驗證", "## 6. 知識", "## 7. 日誌"; its log is in the order of time, oldest day first, with a "#### <topic>" section
for each topic of a day. The files of the earlier eight chapters stay valid until they are converted.
The log holds one "### YYYY-MM-DD" section per day, each recording what changed that day, newest first;
the oldest is the day the task was raised.

A task depends on another when it cannot be done before that one is done, or would be done for nothing.
The task file is where that is written; the table repeats it, each link followed by the icon its task has now:
  | [[Task N]] | ... | ... | ⬜ | [[Task M]] ✅、[[Task K]] 🔄 |

and the summary repeats each task in a row of its table, newest first, each task's sub tasks right below
it in ascending order (N.1, N.2, ...), with a legend for its icons beneath. A sub task's Task cell opens with
a tree line before its link: "└─ " for the last sub task of its task, "├─ " for the others.

  | Task | Raised | Title | Status | Depends on |
  |---|---|---|---|---|
  | [[Task N]] | <YYYY-MM-DD> | <title> | <⬜|🔄|✅|⊘> | <links, or —> |

That is table 3. Above it, table 1 lists only the tasks in progress - each row of table 3 whose icon is 🔄 -
and table 2 all the tasks not yet done, each row whose icon is ⬜ or 🔄, so that a reader finds them without
reading past the finished ones; a task in progress is in both. Table 1 opens with its bold name line, which is
how it is found. Table 2 is its subtables, which put the tasks not yet done into groups, each under its bold
line "**表 2.N：<title>**", numbered from 2.1 and each with a row. Neither has a Raised column, and so a
header that an older copy of this script does not take for table 3:

  **表 1：正在進行的 task**

  | Task | Title | Status | Depends on |
  |---|---|---|---|
  | [[Task N]] | <title> | 🔄 | <links, or —> |

  **表 2.1：<title>**

  | Task | Title | Status | Depends on |
  |---|---|---|---|
  | [[Task N]] | <title> | <⬜|🔄> | <links, or —> |

Their rows are table 3's rows of their icons, in table 3's order - table 2's first by subtable, a sub task in the
subtable of its task - each with the same Title, Status and Depends on cells. A sub task keeps its task's row above it as a group, whatever that task's icon: a task done with a
sub task in progress has a row in both tables. The tree lines are counted again within each table:
"└─ " for the last sub task of its task that the table lists. Table 1 with no task keeps its header alone;
table 2 with no task has no subtable. A table 2 that is one table under "**表 2：尚未完成的 task**", or
subtables under "**Class N - <title>**" lines, as an older summary has it, fails.

The table is read instead of the files, so a row that disagrees with its file misleads exactly where
it is relied on; and several sessions edit these files at once, so nothing else notices when one of
them leaves them apart. What a program can compare, this script compares:

  1. files       the folder holds only Task N.md and Task N.M.md files (and the summary): each number from 1
                 to the largest, and each sub task's from 1 to the largest of its task, has a file or is on
                 the 空號 line, never both; the line lists well-formed numbers, each once; each sub task has its task
  2. rows        one row per file, newest first, each task's sub tasks right below it in ascending order,
                 each sub task's link after its tree line ("├─ ", or "└─ " for the last), a task's with none
  3. links       each row links to [[Task N]], its own file, and the file is there
  4. headings    each file opens with "# Task N - <title>", N the one in its name, and no "|" in the title
  5. titles      each row's Title is its file's title
  6. lines       each file has its Status line and its Raised line, a date on the latter
  7. dates       each row's Raised is its file's
  8. icons       each row's icon is its Status line's word: 尚未開始 ⬜, 進行中 🔄, 完成 ✅, 取消 ⊘
  9. legend      the legend of the icons follows the table
  10. references each wikilink, relative Markdown link and obsidian://open link in a task file lands on a file that exists - a
                 wikilink by file name anywhere in the vault that --vault gives (a required option, so no folder is guessed);
                 in a git repository, among the vault's files that git tracks or does not ignore, so a scan skips what
                 .gitignore keeps out (a virtual environment, a data cache), and a link into an ignored folder does not count;
                 an obsidian://open?vault=<vault>&file=<path> link - how a task links a topic in another vault - by its path
                 in the vault that Obsidian's vault list knows as <vault> (--obsidian-config, else the obsidian.json in
                 Obsidian's settings folder), and with each space written as %20
  11. depends     each file has a Depends on line of links to tasks, or —, and nothing else
  12. columns     each row's Depends on cell lists the tasks its file lists, in the same order
  13. targets     each task depended on exists, none depends on itself, and no chain of dependencies loops back
  14. icons       the icon after each link in a Depends on cell is the icon that task's own row has now
  15. day sections each file has "### YYYY-MM-DD" sections, one per day, a real date each, newest first
                 (oldest first in a file made from Task-tmp.md, which has the chapter 3. 規劃), and the oldest is the day on its
                 Raised line
  16. chapters   each file has the numbered "##" chapters, in order, or those of Task-tmp.md, and its day sections are inside the last one (日誌)
  17. renderings a warning, never a failure: a task file keeps in English each term of the keep-English list
                 (references/tw-keep-english.md), as a TW twin does, so each Flagged rendering of the list in its title,
                 its prose or its tables is listed - not in the log (日誌), a fenced block, a heading other than the
                 title, inline code or a link target, and not on a line that talks about a rendering: one that quotes
                 a rendering alone in 「」, holds 譯法, 譯成, 譯為, 翻成 or Flagged, or has 譯 close to the rendering.
                 A file that discusses renderings opts out with the line <!-- keep-english: off --> right below its
                 heading; one line opts out with <!-- keep-english: ok --> on it, after its list marker or its indent,
                 so that the line still ends a sentence. Comments do not show in Obsidian.
  18. open tables table 1, table 2 and table 3 come in this order - table 1 after its name line, table 2 as one
                 subtable for each group, each after its "**表 2.N：<title>**" line, numbered from 2.1, none empty - and
                 their rows are what table 3's rows make of them, cell for cell: table 1 its 🔄 rows, table 2 its ⬜
                 and 🔄 rows by subtable, each with the task row above each of its sub tasks and in the same subtable, in
                 order, the tree lines counted again; a subtable can end with rows of tasks done or cancelled (✅, ⊘),
                 after its other rows and in table 3's order, a sub task of an open task below that task; such a row
                 whose task's last day section is older than yesterday is a warning, never a failure
  19. related    in a file made from Task-tmp.md, the "**Related**：" item holds "- —" or a table with the columns
                 Task and Reason, each Task cell "[[Task N]] - <title>" with the Title of table 3,
                 or "Task N @ <workspace> - <title>" for a task of a different workspace
  20. sections   the summary has the "##" headings "## 1. 正在進行的", "## 2. 尚未完成的", "## 3. 所有 Task" and
                 "## 4. 圖例", and no others, in this order: table 1 in the first, the subtables of table 2 in the
                 second, table 3 in the third, and the legend, then the 空號 line, in the fourth, the legend right
                 below its heading (check 9 reads it there)
  21. day summaries in a file made from Task-tmp.md, each day section but the last has only the topics
                 "#### 當天摘要" - one item for each topic of the day, each with one to five sub items - and
                 "#### 當天成果", which opens with a "- 狀態：" item; the last one too when the task is 完成 or 取消
  22. boxes      no list item of a task file starts with [ ] or [x], which Obsidian shows as a check box, and a
                 completed one with a line through it: an item starts with ⬜, 🔄, ✅ or ⊘ instead (Task 154);
                 a fenced block is not read, and [ ] or [x] in inline code or later in the line is not a box

What it cannot judge - what a task says, how far its background was looked into, whether it is done -
stays with whoever edits the files.

Every check prints one line, [PASS] or [FAIL], each failure followed by what it found, and the run
ends with a verdict. The renderings print [WARN] with one line for each file instead, and the verdict
counts them, but they never make it FAIL. A summary without table 1, or with the old table 2, fails check 18 only.

Exit status: 0 no check failed; 1 a check failed; 2 the command is malformed, a file cannot be read,
or the summary holds no table 3.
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
ROW_DEP_RE = re.compile(rf'^\[\[Task ({ID})\]\] (⬜|🔄|✅|⊘)$')
WIKI_RE = re.compile(r'!?\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]')
DAY_RE = re.compile(r'^### (\d{4}-\d{2}-\d{2})\s*$')
LOG_RE = re.compile(r'^## \d+\. 日誌\s*$')
NONE = '—'
RELATED = '**Related**：'
RELATED_HEADER = '| Task | Reason |'
MD_LINK_RE = re.compile(r'\]\(([^)\s]+)\)')
OBSIDIAN_RE = re.compile(r'\]\((obsidian://(?:[^()\n]|\([^()\n]*\))*)\)')
ICONS = {'尚未開始': '⬜', '進行中': '🔄', '完成': '✅', '取消': '⊘'}
LEGEND = 'Status：⬜ 尚未開始'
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

    def check(self, ok: bool, what: str, details: list[str] | None = None) -> None:
        if ok:
            self.passed += 1
            print(f'[PASS] {what}')
            return
        self.failed += 1
        print(f'[FAIL] {what}')
        for d in details or []:
            print(f'         {d}')


def cells(row: str) -> list[str]:
    """The cells of a table row, the padding some rows carry removed."""
    return [c.strip() for c in row.strip().strip('|').split('|')]


def read_summary(path: Path) -> tuple[list[str], list[list[str]], int]:
    """The summary's lines, the table's rows, and the line after them."""
    lines = path.read_text(encoding='utf-8-sig').split('\n')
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


def renderings(files: dict[str, list[str]], order: list[str]) -> int:
    """Print the Flagged renderings of the keep-English list in the task files; return how many."""
    if not KEEP_LIST.is_file() or not SCAN_MD.is_dir():
        return 0
    sys.path.insert(0, str(SCAN_MD))
    try:
        from scan_md import fence_spans, keep_english, prose_lines
    except ImportError:
        return 0
    flag = {r: t for t, rs in keep_english(KEEP_LIST) for r in rs if re.search(r'[一-鿿]', r)}
    if not flag:
        return 0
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
            found.append(f'Task {n}: {", ".join(hits[:5])}{more}')
    if found:
        print(f'[WARN] {total} rendering(s) that the keep-English list flags, in {len(found)} task file(s)')
        for f in found:
            print(f'         {f}')
    else:
        print('[PASS] no task file writes a rendering that the keep-English list flags')
    return total


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--summary', required=True, type=Path, help='the task-summary.md to check')
    ap.add_argument('--tasks-dir', type=Path, help='the folder of the Task N.md files (default: the summary own folder)')
    ap.add_argument('--vault', type=Path, required=True, help='the folder wikilinks resolve in: the root of the Obsidian vault, . when the workspace root is the vault')
    ap.add_argument('--obsidian-config', type=Path,
                    help="Obsidian's vault list, which obsidian://open links resolve in (default: the obsidian.json in Obsidian's settings folder)")
    a = ap.parse_args()
    if not a.vault.is_dir():
        print(f'--vault {a.vault}: not a folder', file=sys.stderr)
        sys.exit(2)
    folder = a.tasks_dir or a.summary.parent
    try:
        lines, rows, after = read_summary(a.summary)
        names = sorted(p.name for p in folder.iterdir() if p.name != a.summary.name and not p.name.startswith('.')) if folder.is_dir() else None
        if names is None:
            raise OSError(f'{folder} is not a folder')
        files: dict[str, list[str]] = {}
        for name in names:
            if m := FILE_RE.match(name):
                files[m.group(1)] = (folder / name).read_text(encoding='utf-8-sig').split('\n')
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
    rep.check(not stray and not numbering,
              'the folder holds only Task N.md and Task N.M.md files (and the summary); each number up to the largest has a file or is on the 空號 line, not both; each sub task has its task',
              [f'not a Task N.md file: {n}' for n in stray] + numbering)

    # 2. rows, matched to files by the number their link names
    linked = []
    for r in rows:
        m = LINK_RE.match(r[0]) if r else None
        linked.append((m.group(2), f'[[Task {m.group(2)}]]', m.group(1) or '') if m and len(r) == 5 else None)
    bad_rows = [f'row {k + 1}: {" | ".join(r)[:80]}' for k, (r, lk) in enumerate(zip(rows, linked)) if lk is None]
    rep.check(not bad_rows, 'every row has five cells and opens with a [[Task N]] link, a sub task\'s after its tree line', bad_rows)
    row_order = [lk[0] for lk in linked if lk]
    rep.check(row_order == order, "one row per file, newest first, each task's sub tasks right below it in ascending order",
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
    rep.check(not lines_off, 'each sub task row has its tree line, "└─" for the last of its task and "├─" before it; a task row has none', lines_off)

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

    rep.check(not links, 'each row links to [[Task N]], its own file, and the file is there', links)
    rep.check(not heads, 'each file opens with "# Task N - <title>", N the one in its name, and no "|" in the title', heads)
    rep.check(not titles, "each row's Title is its file's title", titles)
    rep.check(not missing, 'each file has a Status line and a Raised line with a date, and a Status list has one item', missing)
    rep.check(not dates, "each row's Raised is its file's", dates)
    rep.check(not icons, "each row's icon is its Status line's word: 尚未開始 ⬜, 進行中 🔄, 完成 ✅, 取消 ⊘", icons)

    # 9. legend, below the heading of its section when the summary has its sections
    rest = [l for l in lines[after:] if l.strip()]
    tail = rest[1] if rest[:1] == [SECTIONS[3]] and len(rest) > 1 else (rest[0] if rest else '')
    rep.check(tail.startswith(LEGEND), 'the legend of the icons follows the table', [f'found: {tail[:60]}'])

    # 10. references
    broken = []
    root = a.vault
    known = known_names(root)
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
            if not (folder / unquote(tg.split('#')[0])).exists():
                broken.append(f'Task {n}: {tg[:70]}')
        for u in uris:
            if problem := obsidian_problem(u, vaults):
                broken.append(f'Task {n}: {u[:70]} - {problem}')
    rep.check(not broken, 'each wikilink, relative link and obsidian://open link in a task file lands on a file that exists', broken)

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

    rep.check(not malformed, 'each file has a Depends on line of links to tasks, or —, and nothing else', malformed)
    rep.check(not cols, "each row's Depends on cell lists the tasks its file lists, in the same order", cols)
    rep.check(not targets, 'each task depended on exists, none depends on itself, and no chain of dependencies loops back', targets)
    rep.check(not stale, "the icon after each link in a Depends on cell is that task's own icon now", stale)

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
    rep.check(not days, 'each file has one "### YYYY-MM-DD" section per day, newest first (oldest first in the layout of Task-tmp.md), the oldest being its Raised day', days)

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
    rep.check(not secs, 'each file has the numbered "##" chapters in order: ' + ', '.join(PLANNED) + ' (Task-tmp.md), or the earlier ' + ', '.join(FIXED) + '; day sections are inside the last', secs)

    # 17. renderings the keep-English list flags: a warning only
    warned = renderings(files, order)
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
    compare(2, got2, sorted(open_rows(rows, linked, ('⬜', '🔄'), done), key=key))
    since = (date.today() - timedelta(days=1)).isoformat()
    stale = []
    for i in sorted(done, key=parts):
        days = [m.group(1) for l in files.get(i, []) if (m := DAY_RE.match(l))]
        if days and max(days) < since:
            stale.append(f'Task {i}: last day {max(days)}')
    if stale:
        print(f'[WARN] {len(stale)} task(s) in table 2 were done or cancelled before yesterday: remove their rows')
        for x in stale:
            print(f'         {x}')
        late_rows[0] = len(stale)
    rep.check(not off, "table 1 (🔄) and table 2 (⬜, 🔄) come above table 3 - table 1 after its name line, table 2 as a set "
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
    rep.check(not rel, 'each Related table has the columns Task and Reason, and each Task cell is [[Task N]] - <the title table 3 gives>', rel)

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
    rep.check(not sec, 'the summary has the "##" sections ' + ', '.join(f'"{h}"' for h in SECTIONS) + ', in order: '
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
                else:
                    bad = True
            if bad or not items or any(not 1 <= c <= 5 for c in items):
                sums.append(f'Task {n}: the 當天摘要 of {d} is not items with one to five sub items each')
            if not result or not result[0].startswith('- 狀態：') or not result[0][len('- 狀態：'):].strip():
                sums.append(f'Task {n}: the 當天成果 of {d} does not open with a "- 狀態：" item')
    rep.check(not sums, 'in a file made from Task-tmp.md, each day section but the last has only "#### 當天摘要", its items with one to five '
              'sub items each, and "#### 當天成果", opening with its "- 狀態：" item; the last one too when the task is 完成 or 取消', sums)

    boxes = []
    for n in order:
        fenced = False
        for i, l in enumerate(files[n], 1):
            if l.lstrip().startswith(('```', '~~~')):
                fenced = not fenced
                continue
            if not fenced and BOX_RE.match(l):
                boxes.append(f'Task {n}: line {i} starts its list item with a check box: {l.strip()[:60]}')
    rep.check(not boxes, 'no list item of a task file starts with [ ] or [x]: it starts with ⬜, 🔄, ✅ or ⊘', boxes)

    print(f'\nverdict: {"PASS" if not rep.failed else "FAIL"} - {rep.passed} passed, {rep.failed} failed'
          + (f', {warned + late_rows[0]} warning(s)' if warned + late_rows[0] else ''))
    sys.exit(1 if rep.failed else 0)


if __name__ == '__main__':
    main()
