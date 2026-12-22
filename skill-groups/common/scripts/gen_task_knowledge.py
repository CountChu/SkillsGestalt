#!/usr/bin/env python3
"""Write the knowledge of each task in one table, dashboard/task-knowledge.md: the rule script of
gen_task_knowledge.md beside it.

Each rule, with its cause, exceptions and examples, is in gen_task_knowledge.md.
The chore knowledge-to-wiki runs this script from the root of the workspace:

  python gen_task_knowledge.py

  --tasks-dir  the folder of the task files (default: tasks)
  --summary    the summary of the tasks, for the titles and the statuses (default: dashboard/task-summary.md)
  --out        the file to write (default: dashboard/task-knowledge.md)

Exit 0 the file is written, 1 a rule stopped the script, 2 the arguments are wrong.
"""
import argparse
import re
import sys
import unicodedata
from pathlib import Path

from knowledge_stamp import CURRENT, NEVER, state

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, 'reconfigure'):
        _stream.reconfigure(encoding='utf-8')

TASK_FILE = re.compile(r'^Task \d+(\.\d+)*\.md$')
KNOWLEDGE = re.compile(r'^## \d+\. 知識\n(.*?)(?=^## |\Z)', re.S | re.M)
NEW, MERGE, NOT = '適合寫成新 topic', '適合併進現有 topic', '不算知識'


def task_key(path):
    """Sort from the largest task number down; a task comes before its sub tasks, which also go down."""
    main, *sub = [int(n) for n in re.findall(r'\d+', path.stem)]
    return (-main, len(sub), [-n for n in sub])


def summary_rows(summary):
    """Read the title and the status icon of each task from table 3 of the summary."""
    result = {}
    for line in summary.read_text(encoding='utf-8-sig').splitlines():
        m = re.match(r'^\|[^|]*\[\[(Task [\d.]+)\]\]\s*\|\s*\d{4}-\d{2}-\d{2}\s*\|\s*((?:\\\||[^|])*?)\s*\|\s*([^|]*?)\s*\|', line)
        if m:
            result[m.group(1)] = (m.group(2), m.group(3))
    return result


TITLE_WIDTH = 40    # a CJK character is 2 wide, an ASCII character 1
MIN_LINE = 12       # no line of a wrapped title is shorter, when a different break is possible
# The parts of a title that stay in one piece: `code`, [[a link]], an ASCII word or file name, one CJK character
PIECE = re.compile(r'`[^`]*`|\[\[.*?\]\]|[\x21-\x7e]+|\s+|.')
CLOSING, OPENING = '，。、：；！？）」』〉》…', '（「『〈《'


def width(text):
    return sum(2 if unicodedata.east_asian_width(c) in 'WF' else 1 for c in text)


def wrap(title):
    """Put <br> in a title that is wider than TITLE_WIDTH: after a mark, or else at a space, or else between two pieces."""
    pieces, lines = PIECE.findall(title), []
    while width(''.join(pieces).strip()) > TITLE_WIDTH:
        breaks = []     # (class, position): 3 a mark, 2 a space, 1 two pieces, 0 a short line; 2 and 3 only in the second half
        for i in range(1, len(pieces)):
            line, rest = ''.join(pieces[:i]).strip(), ''.join(pieces[i:]).strip()
            if width(line) > TITLE_WIDTH and breaks:
                break
            if not line or not rest or rest[0] in CLOSING or line[-1] in OPENING or re.search(r'(^|\s)\d+$', line):
                continue
            if re.search(r'[A-Za-z]$', line) and re.match(r'\d', rest):    # Step 6, Task 72
                continue
            kind = 3 if line[-1] in '，。、：；' else 2 if (pieces[i - 1] + pieces[i]).strip() != pieces[i - 1] + pieces[i] else 1
            if min(width(line), width(rest)) < MIN_LINE:
                kind = 0
            elif width(line) < TITLE_WIDTH // 2:
                kind = 1
            breaks.append((kind, i))
        if not breaks:
            break
        at = max(breaks)[1]
        lines.append(''.join(pieces[:at]).strip())
        pieces = pieces[at:]
    return '<br>'.join([*lines, ''.join(pieces).strip()])


def section(body, name):
    """Return the text of one "###" section of the knowledge, or None."""
    m = re.search(r'^### ' + re.escape(name) + r'\n(.*?)(?=^### |\Z)', body, re.S | re.M)
    return m.group(1) if m else None


def link(task, heading, text):
    """Link to a heading of a task file; Obsidian makes # | ^ : of a heading into spaces."""
    anchor = ' '.join(re.sub(r'[#|^:]|\[\[|\]\]', ' ', heading).split())
    return f'[[{task}#{anchor}\\|{text}]]'


TOPIC_LINK = re.compile(r'\[([^\]]+)\]\(([^)\s]+)\)(?:[^§\[\n]{0,4}(§\d+))?')


def topic_of(first):
    """The topic that a "- ✅" item names, on a new indented line: "<br>&emsp;→ [text](url)", with " §N" after it; empty when it has no link."""
    m = TOPIC_LINK.search(first)
    if not m:
        return ''
    text = m.group(1).replace('|', '\\|')
    return f'<br>&emsp;→ [{text}]({m.group(2)})' + (f' {m.group(3)}' if m.group(3) else '')


def topics(text, task):
    """List the "####" titles of a section as links; a written topic gets ✅ and the name of its topic."""
    if text is None:
        return []
    result = []
    for m in re.finditer(r'^#### ([^\n]+)\n(.*?)(?=^#### |\Z)', text, re.S | re.M):
        first = next((line for line in m.group(2).splitlines() if line.startswith('- ')), '')
        done = first.startswith('- ✅')
        title = m.group(1).strip()
        result.append(('✅ ' if done else '') + link(task, title, title.replace('|', '\\|'))
                      + (topic_of(first) if done else ''))
    return result


def count_items(text):
    """Count the top-level items of a section, without a lone "—"."""
    if text is None:
        return 0
    return sum(1 for line in text.splitlines() if line.startswith('- ') and line.strip() != '- —')


def updated(text):
    """The cell of the column 知識更新: ✅ and the date when the knowledge is current, ⚠️ and the date when it is stale, or —."""
    kind, time = state(text)
    return '—' if kind == NEVER else f'{"✅" if kind == CURRENT else "⚠️"} {time.split()[0]}'


def cell(items):
    return '<br>'.join(items) if items else '—'


def entries(body, name, task):
    """The "####" titles of a section, or the count of its items when it has no "####"."""
    text = section(body, name)
    result = topics(text, task)
    count = count_items(text)
    if not result and count:
        result = [link(task, name, f'{count} 項')]
    return result


def main(argv=None):
    ap = argparse.ArgumentParser(description='Write the knowledge of each task in one table (gen_task_knowledge.md).')
    ap.add_argument('--tasks-dir', type=Path, default=Path('tasks'))
    ap.add_argument('--summary', type=Path, default=Path('dashboard/task-summary.md'))
    ap.add_argument('--out', type=Path, default=Path('dashboard/task-knowledge.md'))
    args = ap.parse_args(argv)
    for path, there in ((args.tasks_dir, args.tasks_dir.is_dir()), (args.summary, args.summary.is_file())):
        if not there:
            print(f'[FAIL] rule 1: {path.as_posix()} is not there: run the script from the root of the workspace, '
                  'or give --tasks-dir and --summary', file=sys.stderr)
            return 1

    known = summary_rows(args.summary)
    rows, full = [], 0
    for path in sorted((p for p in args.tasks_dir.glob('Task *.md') if TASK_FILE.match(p.name)), key=task_key):
        text = path.read_text(encoding='utf-8-sig')
        m = KNOWLEDGE.search(text)
        cells = [entries(m.group(1) if m else '', name, path.stem) for name in (NEW, MERGE, NOT)]
        full += any(cells)
        title, status = known.get(path.stem, ('', ''))
        rows.append(f'| [[{path.stem}]] | {wrap(title)} | {status} | {updated(text)} | ' + ' | '.join(map(cell, cells)) + ' |')
    lines = [
        '# Task Knowledge',
        '',
        '每個 task 的 `知識` 裡有哪些 topic。',
        '知識的三欄都列出 `####` 的標題，已經寫進或併進 wiki 的前面有 ✅；還沒分 `####` 的寫項數。',
        '有 ✅ 的標題下一行寫 `→` 與它的 topic，併進的寫出是 topic 的哪一節（`§N`）。',
        '點標題跳到 task 裡的那個 `####`，點項數跳到 task 的那個 `###`。',
        '每個 task 都有一列；沒有知識的 task，知識的三欄都是 —。',
        '長的 Title 分成幾行。',
        'Status 是產生本表時的狀態，圖示的意思見 `task-summary.md` 的圖例。',
        '知識更新是上次讀完整個 task 挑知識的日期：✅ 是之後 task 沒改，⚠️ 是第 1–5 章改過，知識已經 stale，— 是從沒檢查過；— 與 ⚠️ 的用 skill `write-knowledge` 挑一次。',
        '依 task 編號從大排到小；子 task 排在父 task 下面，也從大排到小。',
        '改了 task 的 `知識`、標題或狀態後，在 workspace 的根目錄跑 `python {skillGroups.common}/scripts/gen_task_knowledge.py` 重新產生本表，不要手工改。',
        '',
        '**表 1：每個 task 的知識**',
        '',
        f'| Task | Title | Status | 知識更新 | {NEW} | {MERGE} | {NOT} |',
        '| --- | --- | --- | --- | --- | --- | --- |',
        *rows,
        '',
    ]
    args.out.write_text('\n'.join(lines), encoding='utf-8', newline='\n')
    print(f'{args.out.as_posix()}: {len(rows)} tasks, {full} with knowledge')
    return 0


if __name__ == '__main__':
    sys.exit(main())
