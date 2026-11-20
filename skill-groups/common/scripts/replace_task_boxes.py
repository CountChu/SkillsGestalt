#!/usr/bin/env python3
"""Replace the check boxes that start the list items of task files with the icons of task-rules.md.

Obsidian shows a list item that starts with [ ] or [x] as a check box, and a completed one with a line
through it. task-rules.md (Task 154) asks for the icons of the summary table instead, and check_tasks.py
fails a task file that still has such an item:

  - [x] Step 1 - ...    becomes    - ✅ Step 1 - ...
  - [ ] Step 2 - ...    becomes    - ⬜ Step 2 - ...

Only a box right after the list marker of an item changes, with its indent and its marker kept: a "-", "*"
or "+" item, or a numbered one. A fenced block is not read, and [ ] or [x] in inline code or later in the
line stays as it is. Each line keeps its line ending, and nothing else in the file changes.

A box that was never ticked becomes ⬜, but in a task that is 完成 or 取消 such an item may be one that
nobody will do: then it is ⊘, with the reason after it. The script cannot tell which, so at the end it lists
each ⬜ of such a task - the one it wrote, and one already there - for a person to decide.

Usage:
  replace_task_boxes.py --tasks-dir tasks                   replace in every Task *.md of the folder
  replace_task_boxes.py --tasks-dir tasks "Task 85.md" ...  replace in these files of the folder only
  replace_task_boxes.py --tasks-dir tasks --dry-run         say what would change, write nothing

Exit status: 0 done; 2 the folder or a named file does not exist.
"""
import argparse
import re
import sys
from pathlib import Path

BOX_RE = re.compile(r'^(\s*(?:[-*+]|\d+[.)])\s+)\[([ xX])\](?=\s|$)')
STATUS_RE = re.compile(r'(尚未開始|進行中|完成|取消)——')
ICON = {' ': '⬜', 'x': '✅', 'X': '✅'}


def status(lines: list[str]) -> str:
    """The status of a task file: the first status word of its Status item, on the Status line or below it."""
    for i, l in enumerate(lines[:12]):
        if l.startswith('**Status**'):
            for s in lines[i:i + 3]:
                m = STATUS_RE.search(s)
                if m:
                    return m.group(1)
    return ''


def replace(text: str) -> tuple[str, int, int, list[tuple[int, str]]]:
    """The new text, the number of ✅ and of ⬜ it wrote, and each line that starts with ⬜ after it."""
    out, ticked, open_, left, fenced = [], 0, 0, [], False
    for i, line in enumerate(text.splitlines(keepends=True), 1):
        if line.lstrip().startswith(('```', '~~~')):
            fenced = not fenced
        elif not fenced:
            m = BOX_RE.match(line)
            if m:
                icon = ICON[m.group(2)]
                line = m.group(1) + icon + line[m.end():]
                if icon == '✅':
                    ticked += 1
                else:
                    open_ += 1
            body = line.rstrip('\r\n')
            if re.match(r'^\s*(?:[-*+]|\d+[.)])\s+⬜', body):
                left.append((i, body.strip()))
        out.append(line)
    return ''.join(out), ticked, open_, left


def main() -> None:
    ap = argparse.ArgumentParser(description='Replace the check boxes of task files with ⬜ and ✅.')
    ap.add_argument('--tasks-dir', required=True, help='the folder of the task files')
    ap.add_argument('--dry-run', action='store_true', help='say what would change, write nothing')
    ap.add_argument('files', nargs='*', help='file names in the folder; all its Task *.md when none is given')
    a = ap.parse_args()

    folder = Path(a.tasks_dir)
    if not folder.is_dir():
        print(f'no folder {folder}', file=sys.stderr)
        sys.exit(2)
    paths = [folder / f for f in a.files] if a.files else sorted(folder.glob('Task *.md'))
    missing = [str(p) for p in paths if not p.is_file()]
    if missing:
        print('no such file: ' + ', '.join(missing), file=sys.stderr)
        sys.exit(2)

    changed, total_ticked, total_open, to_decide = 0, 0, 0, []
    for p in paths:
        raw = p.read_bytes().decode('utf-8')
        new, ticked, open_, left = replace(raw)
        if new != raw:
            changed += 1
            total_ticked += ticked
            total_open += open_
            print(f'{p.name}: {ticked} ✅, {open_} ⬜')
            if not a.dry_run:
                p.write_bytes(new.encode('utf-8'))
        st = status(new.splitlines())
        if st in ('完成', '取消'):
            to_decide += [(p.name, st, i, t) for i, t in left]

    verb = 'would change' if a.dry_run else 'changed'
    print(f'\n{verb} {changed} file(s): {total_ticked} ✅, {total_open} ⬜')
    if to_decide:
        print(f'\n{len(to_decide)} ⬜ item(s) in tasks that are 完成 or 取消 - ⊘ with a reason, or ⬜, is for a person to decide:')
        for name, st, i, t in to_decide:
            print(f'  {name} ({st}) line {i}: {t[:100]}')


if __name__ == '__main__':
    main()
