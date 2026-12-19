#!/usr/bin/env python3
"""Write the knowledge of each task in one table, dashboard/task-knowledge.md: the rule script of
gen_task_knowledge.md beside it.

Each rule, with its cause, exceptions and examples, is in gen_task_knowledge.md.
The chore write-task-knowledge runs this script from the root of the workspace:

  python gen_task_knowledge.py

  --tasks-dir  the folder of the task files (default: tasks)
  --summary    the summary of the tasks, for the titles (default: dashboard/task-summary.md)
  --out        the file to write (default: dashboard/task-knowledge.md)

Exit 0 the file is written, 1 a rule stopped the script, 2 the arguments are wrong.
"""
import argparse
import re
import sys
from pathlib import Path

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


def titles(summary):
    """Read the title of each task from table 3 of the summary."""
    result = {}
    for line in summary.read_text(encoding='utf-8-sig').splitlines():
        m = re.match(r'^\|[^|]*\[\[(Task [\d.]+)\]\]\s*\|\s*\d{4}-\d{2}-\d{2}\s*\|\s*(.*?)\s*\|', line)
        if m:
            result[m.group(1)] = m.group(2)
    return result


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

    names = titles(args.summary)
    rows = []
    for path in sorted((p for p in args.tasks_dir.glob('Task *.md') if TASK_FILE.match(p.name)), key=task_key):
        m = KNOWLEDGE.search(path.read_text(encoding='utf-8-sig'))
        if not m:
            continue
        cells = [entries(m.group(1), name, path.stem) for name in (NEW, MERGE, NOT)]
        if any(cells):
            rows.append(f'| [[{path.stem}]] | {names.get(path.stem, "")} | ' + ' | '.join(map(cell, cells)) + ' |')
    lines = [
        '# Task Knowledge',
        '',
        '每個 task 的 `知識` 裡有哪些 topic。',
        '三欄都列出 `####` 的標題，已經寫進或併進 wiki 的前面有 ✅；還沒分 `####` 的寫項數。',
        '有 ✅ 的標題下一行寫 `→` 與它的 topic，併進的寫出是 topic 的哪一節（`§N`）。',
        '點標題跳到 task 裡的那個 `####`，點項數跳到 task 的那個 `###`。',
        '三欄都是空的 task 不列。',
        '依 task 編號從大排到小；子 task 排在父 task 下面，也從大排到小。',
        '改了 task 的 `知識` 後，在 workspace 的根目錄跑 `python {skillGroups.common}/scripts/gen_task_knowledge.py` 重新產生本表，不要手工改。',
        '',
        '**表 1：每個 task 的知識**',
        '',
        f'| Task | Title | {NEW} | {MERGE} | {NOT} |',
        '| --- | --- | --- | --- | --- |',
        *rows,
        '',
    ]
    args.out.write_text('\n'.join(lines), encoding='utf-8', newline='\n')
    print(f'{args.out.as_posix()}: {len(rows)} tasks')
    return 0


if __name__ == '__main__':
    sys.exit(main())
