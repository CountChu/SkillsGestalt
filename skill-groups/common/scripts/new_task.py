#!/usr/bin/env python3
"""Make the file of a new task or sub task from Task-tmp.md, with a number that no clone used: the rule script of
new_task.md beside it.

Each rule, with its cause, exceptions and examples, is in new_task.md; a stop names the rule by its number there.
task-rules.md tells each agent to make a new task with this script, from the root of the workspace:

  python new_task.py --title "<title>" [--why "<cause>"] [--parent N] [--no-fetch] [--dry-run]

  --title      the title of the task, with no "|"
  --why        the cause of the task, for the Raised item (default: the placeholder stays, for the agent)
  --parent N   make a sub task of Task N, numbered N.M
  --tasks-dir  the folder of the task files (default: tasks)
  --summary    the summary, for its 空號 line (default: dashboard/task-summary.md)
  --no-fetch   do not fetch origin first: use only when the fetch cannot operate, and you know the risk
  --dry-run    print the number and the path, and write nothing

It fetches origin, takes the largest number of the folder, of origin/main and of the 空號 line, adds 1, fills
the number, the title, the status 尚未開始, the dates and the cause into Task-tmp.md, and makes the file only if
no file has its path, as cp -n does. The agent then fills the other placeholders, which rule 25 of
check_tasks.md finds, and adds the rows of the task to the summary.
Exit 0 the file is made (or --dry-run), 1 a rule stopped it, 2 the arguments are wrong.
"""
import argparse
import os
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, 'reconfigure'):
        _stream.reconfigure(encoding='utf-8')

TEMPLATE = Path(__file__).resolve().parents[1] / 'templates' / 'Task-tmp.md'
FILE_RE = re.compile(r'^Task (\d+)(?:\.(\d+))?\.md$')
GAP_PREFIX = '空號：'


class Stop(Exception):
    """A rule of new_task.md stops the script: the number of the rule, and what to do."""

    def __init__(self, rule, text):
        super().__init__(f'[FAIL] rule {rule}: {text}')


def numbers(names):
    """(task, sub task or 0) of each Task N.md and Task N.M.md name."""
    out = set()
    for n in names:
        if m := FILE_RE.match(Path(n.strip('"')).name):
            out.add((int(m.group(1)), int(m.group(2) or 0)))
    return out


def at_ref(folder, ref):
    r = subprocess.run(['git', '-C', str(folder), 'ls-tree', '--name-only', ref, '--', '.'], capture_output=True)
    return numbers(r.stdout.decode('utf-8', 'replace').splitlines()) if r.returncode == 0 else set()


def gaps(summary):
    if not summary.is_file():
        return set()
    out = set()
    for line in summary.read_text(encoding='utf-8-sig').split('\n'):
        if line.strip().startswith(GAP_PREFIX):
            for x in line.strip()[len(GAP_PREFIX):].rstrip('。').split('、'):
                if m := re.fullmatch(r'(\d+)(?:\.(\d+))?', x.strip()):
                    out.add((int(m.group(1)), int(m.group(2) or 0)))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description='Make the file of a new task from Task-tmp.md (new_task.md).')
    ap.add_argument('--title', required=True)
    ap.add_argument('--why')
    ap.add_argument('--parent', type=int)
    ap.add_argument('--tasks-dir', type=Path, default=Path('tasks'))
    ap.add_argument('--summary', type=Path, default=Path('dashboard/task-summary.md'))
    ap.add_argument('--no-fetch', action='store_true')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args(argv)
    try:
        # rule 1: the title can go into the heading and into a cell of the summary
        title = a.title.strip()
        if not title or '|' in title or '\n' in title:
            raise Stop(1, f'the title "{a.title}" is empty or has "|": write a title with no "|"')
        if not a.tasks_dir.is_dir():
            raise OSError(f'{a.tasks_dir} is not a folder: run the script from the root of the workspace')
        if not TEMPLATE.is_file():
            raise OSError(f'{TEMPLATE} is not there')

        # rule 2: fetch origin, so that origin/main has the numbers that the other clones published
        if not a.no_fetch:
            r = subprocess.run(['git', '-C', str(a.tasks_dir), 'fetch', '-q', 'origin'], capture_output=True)
            if r.returncode:
                raise Stop(2, f'git fetch origin did not complete - {r.stderr.decode("utf-8", "replace").strip()}: '
                              'try again, or give --no-fetch if you know that no other clone added a task')

        # rule 3: the number after the largest of the folder, of origin/main and of the 空號 line
        used = numbers(p.name for p in a.tasks_dir.iterdir()) | at_ref(a.tasks_dir, 'origin/main') | gaps(a.summary)
        if a.parent is None:
            n = max((t for t, m in used), default=0) + 1
            name = f'{n}'
        else:
            if not (a.tasks_dir / f'Task {a.parent}.md').is_file():
                raise Stop(3, f'Task {a.parent} has no file in {a.tasks_dir}: give the number of a task that is there')
            m = max((m for t, m in used if t == a.parent), default=0) + 1
            name = f'{a.parent}.{m}'
        path = a.tasks_dir / f'Task {name}.md'

        today = date.today().isoformat()
        text = TEMPLATE.read_text(encoding='utf-8')
        text = text.replace('{N}', name).replace('{TITLE}', title).replace('{YYYY-MM-DD}', today)
        text = text.replace('{尚未開始|進行中|等待中|完成|取消}', '尚未開始')
        if a.why:
            text = text.replace('{WHY_RAISED}', a.why.strip())
        if a.dry_run:
            print(f'new_task.py: --dry-run, nothing written - Task {name} at {path.as_posix()}')
            return 0

        # rule 4: make the file only if no file has its path, as cp -n does, and read it back
        data = text.encode('utf-8')
        try:
            fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
        except FileExistsError:
            raise Stop(4, f'{path.as_posix()} is there already: a different session made it - run the script again') from None
        with os.fdopen(fd, 'wb') as f:
            f.write(data)
        if path.read_bytes() != data:
            raise Stop(4, f'{path.as_posix()} does not hold the text that the script wrote: examine it')
        print(f'Task {name}: {path.as_posix()}')
        print('new_task.py: fill the other placeholders, which rule 25 of check_tasks.md finds, '
              'and add the rows of the task to the summary')
        return 0
    except Stop as e:
        print(f'{e}\nnew_task.py: no file is made', file=sys.stderr)
        return 1
    except OSError as e:
        print(f'new_task.py: {e}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
