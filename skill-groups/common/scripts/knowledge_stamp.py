#!/usr/bin/env python3
"""Tell when the knowledge of a task was last examined, and if the task changed after that.

The first line of the chapter 知識 of an examined task is its stamp, as the chapter `6. 知識` of task-rules.md tells:

  - 更新：2026-12-22 00:20，內容 `d1f4ea9e7cd6`

The 12 digits are the fingerprint of the chapters 1 to 5 of the task. When these chapters change, the knowledge is
stale. A change of only spaces, table lines, status icons or HTML comments does not count, and the head of the task
(Status), the chapter 知識 and the log are not a part of the fingerprint.

  python knowledge_stamp.py stamp "tasks/Task 7.md"   write the stamp of now into the task, in place of an old one
  python knowledge_stamp.py state "tasks/Task 7.md"   print current, stale or never, and the time of the stamp
  python knowledge_stamp.py due                       list the tasks to examine: the complete tasks that have no stamp,
                                                      and each task that is stale; run it from the root of the workspace

The skill write-knowledge writes the stamp, and gen_task_knowledge.py shows it. Exit status: 0 done; 1 the task has no
chapter 知識 or a path is not there; 2 the command is malformed.
"""
import argparse
import hashlib
import re
import sys
from datetime import datetime
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, 'reconfigure'):
        _stream.reconfigure(encoding='utf-8')

CHAPTER = re.compile(r'^## (\d+)\. ([^\n]*)\n(.*?)(?=^## |\Z)', re.S | re.M)
STAMP = re.compile(r'^- 更新：(\d{4}-\d{2}-\d{2} \d{2}:\d{2})，內容 `([0-9a-f]{12})`$')
ICONS = re.compile('[⬜🔄⏸✅⊘➡\ufe0f]')
CURRENT, STALE, NEVER = 'current', 'stale', 'never'


def fingerprint(text):
    """The fingerprint of the chapters 1 to 5, without the changes that do not count."""
    parts = [f'{m.group(1)} {m.group(2)}\n{m.group(3)}' for m in CHAPTER.finditer(text) if 1 <= int(m.group(1)) <= 5]
    body = re.sub(r'<!--.*?-->', '', '\n'.join(parts), flags=re.S)
    body = re.sub(r'^\s*\|(?:\s*:?-+:?\s*\|)+\s*$', '', body, flags=re.M)     # the line below a table header
    return hashlib.sha256(re.sub(r'\s+', '', ICONS.sub('', body)).encode('utf-8')).hexdigest()[:12]


def knowledge(text):
    return next((m for m in CHAPTER.finditer(text) if m.group(2).strip() == '知識'), None)


def read_stamp(text):
    """The (time, fingerprint) of the stamp, or None: only the first line of the chapter that has text can be it."""
    chapter = knowledge(text)
    first = next((line for line in chapter.group(3).splitlines() if line.strip()), '') if chapter else ''
    m = STAMP.match(first.rstrip())
    return (m.group(1), m.group(2)) if m else None


def state(text):
    """(current | stale | never, the time of the stamp or '')."""
    stamp = read_stamp(text)
    if not stamp:
        return NEVER, ''
    return (CURRENT if stamp[1] == fingerprint(text) else STALE), stamp[0]


def stamped(text, now):
    """The text of the task with the stamp of now; None when it has no chapter 知識."""
    chapter = knowledge(text)
    if not chapter:
        return None
    body = chapter.group(3).lstrip('\n')
    first, _, rest = body.partition('\n')
    if STAMP.match(first.rstrip()):
        body = rest.lstrip('\n')
    line = f'- 更新：{now}，內容 `{fingerprint(text)}`'
    return text[:chapter.start(3)] + f'\n{line}\n\n{body}' + text[chapter.end(3):]


def main(argv=None):
    ap = argparse.ArgumentParser(description='The stamp of the knowledge of a task.')
    sub = ap.add_subparsers(dest='command', required=True)
    for name in ('stamp', 'state'):
        sub.add_parser(name).add_argument('task', type=Path)
    due = sub.add_parser('due')
    due.add_argument('--tasks-dir', type=Path, default=Path('tasks'))
    due.add_argument('--summary', type=Path, default=Path('dashboard/task-summary.md'))
    args = ap.parse_args(argv)
    if args.command == 'due':
        from gen_task_knowledge import TASK_FILE, summary_rows, task_key
        if not (args.tasks_dir.is_dir() and args.summary.is_file()):
            print(f'[FAIL] {args.tasks_dir.as_posix()} or {args.summary.as_posix()} is not there: run the script from '
                  'the root of the workspace, or give --tasks-dir and --summary', file=sys.stderr)
            return 1
        known, count = summary_rows(args.summary), {STALE: 0, NEVER: 0}
        for path in sorted((p for p in args.tasks_dir.glob('Task *.md') if TASK_FILE.match(p.name)), key=task_key):
            text = path.read_text(encoding='utf-8-sig')
            title, icon = known.get(path.stem, ('', ''))
            kind, time = state(text)
            if kind == STALE or (kind == NEVER and icon == '✅'):
                count[kind] += 1
                print(f'{kind}\t{path.stem}\t{len(text.splitlines())} lines\t{time or "—"}\t{title}')
        print(f'{count[STALE]} stale, {count[NEVER]} complete and never examined')
        return 0
    if not args.task.is_file():
        print(f'[FAIL] {args.task.as_posix()} is not there', file=sys.stderr)
        return 1
    with args.task.open(encoding='utf-8', newline='') as f:
        raw = f.read()
    text = raw.replace('\r\n', '\n')
    if args.command == 'state':
        print(' '.join(state(text)).strip())
        return 0
    result = stamped(text, datetime.now().strftime('%Y-%m-%d %H:%M'))
    if result is None:
        print(f'[FAIL] {args.task.as_posix()} has no chapter 知識', file=sys.stderr)
        return 1
    args.task.write_text(result, encoding='utf-8', newline='\r\n' if '\r\n' in raw else '\n')
    print(f'{args.task.as_posix()}: {read_stamp(result)[0]}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
