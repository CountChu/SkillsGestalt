#!/usr/bin/env python3
"""Add the section of a new spike to the file of its day, with a number that no clone used: the rule script of
new_spike.md beside it.

Each rule, with its cause, exceptions and examples, is in new_spike.md; a stop names the rule by its number there.
spike-rules.md tells each agent to start a spike with this script, from the root of the workspace:

  python new_spike.py --title "<title>" [--no-fetch] [--dry-run]

  --title       the title of the spike, on one line
  --spikes-dir  the folder of the spike files (default: spikes)
  --date        the day, yymmdd (default: today); a test gives it
  --no-fetch    do not fetch origin first: use only when the fetch cannot operate, and you know the risk
  --dry-run     print the number and the path, and write nothing

It fetches origin, takes the largest {N} of the day in spikes/{yymmdd}.md and in that file on origin/main, adds 1,
and appends to the file, which it makes when it is not there, the heading ## {yymmdd}.{N} - <title> of the section.
The agent writes the spike below it.
Exit 0 the section is added (or --dry-run), 1 a rule stopped it, 2 the arguments are wrong.
"""
import argparse
import os
import re
import subprocess
import sys
import time
from datetime import date
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, 'reconfigure'):
        _stream.reconfigure(encoding='utf-8')

DAY_RE = re.compile(r'^\d{6}$')
LOCK_WAIT = float(os.environ.get('NEW_SPIKE_LOCK_WAIT', 10))  # seconds to wait for the lock; a test gives less


class Stop(Exception):
    """A rule of new_spike.md stops the script: the number of the rule, and what to do."""

    def __init__(self, rule, text):
        super().__init__(f'[FAIL] rule {rule}: {text}')


def heading_re(day):
    return re.compile(rf'^## {day}\.(\d+) - ', re.M)


def numbers(text, day):
    return {int(n) for n in heading_re(day).findall(text or '')}


def at_origin(folder, name):
    """The text of the file of the day on origin/main, or '' when origin/main has none."""
    r = subprocess.run(['git', '-C', str(folder), 'show', f'origin/main:./{name}'], capture_output=True)
    return r.stdout.decode('utf-8', 'replace') if r.returncode == 0 else ''


def section(day, n, title):
    return f'## {day}.{n} - {title}\n'


def main(argv=None):
    ap = argparse.ArgumentParser(description='Add the section of a new spike to the file of its day (new_spike.md).')
    ap.add_argument('--title', required=True)
    ap.add_argument('--spikes-dir', type=Path, default=Path('spikes'))
    ap.add_argument('--date', default=date.today().strftime('%y%m%d'))
    ap.add_argument('--no-fetch', action='store_true')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args(argv)
    lock = None
    try:
        # rule 1: the title goes into the heading of the section
        title = a.title.strip()
        if not title or '\n' in title:
            raise Stop(1, f'the title "{a.title}" is empty or has a line break: write a title on one line')
        if not DAY_RE.match(a.date):
            raise OSError(f'--date {a.date} is not yymmdd')
        a.spikes_dir.mkdir(exist_ok=True)

        # rule 2: fetch origin, so that origin/main has the spikes that the other clones published
        if not a.no_fetch:
            r = subprocess.run(['git', '-C', str(a.spikes_dir), 'fetch', '-q', 'origin'], capture_output=True)
            if r.returncode:
                raise Stop(2, f'git fetch origin did not complete - {r.stderr.decode("utf-8", "replace").strip()}: '
                              'try again, or give --no-fetch if you know that no other clone added a spike today')

        name = f'{a.date}.md'
        path = a.spikes_dir / name
        origin = numbers(at_origin(a.spikes_dir, name), a.date)

        # rule 4: one session at a time adds a section to the file of the day
        lock = a.spikes_dir / f'.{a.date}.lock'
        if not a.dry_run:
            end = time.monotonic() + LOCK_WAIT
            while True:
                try:
                    os.close(os.open(lock, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644))
                    break
                except FileExistsError:
                    if time.monotonic() > end:
                        lock = None
                        raise Stop(4, f'{a.spikes_dir / ("." + a.date + ".lock")} is there for more than '
                                      f'{LOCK_WAIT} s: a different session adds a spike - run the script again, '
                                      'or remove the lock file when no session runs') from None
                    time.sleep(0.05)

        # rule 3: the number after the largest of the file of the day and of that file on origin/main
        text = path.read_text(encoding='utf-8') if path.is_file() else ''
        n = max(numbers(text, a.date) | origin, default=0) + 1
        if a.dry_run:
            print(f'new_spike.py: --dry-run, nothing written - spike {a.date}.{n} in {path}')
            return 0
        body = section(a.date, n, title)
        if not text:
            new = f'# {a.date}\n\n{body}'
        else:
            new = text.rstrip('\n') + '\n\n' + body
        path.write_text(new, encoding='utf-8', newline='\n')
        if path.read_text(encoding='utf-8').count(f'## {a.date}.{n} - ') != 1:
            raise Stop(4, f'{path} does not hold the section {a.date}.{n} once: examine it')
        print(f'spike {a.date}.{n}: {path}')
        print('new_spike.py: try it, then write the spike below its heading, as spike-rules.md tells')
        return 0
    except Stop as e:
        print(f'{e}\nnew_spike.py: no section is added', file=sys.stderr)
        return 1
    except OSError as e:
        print(f'new_spike.py: {e}', file=sys.stderr)
        return 2
    finally:
        if lock is not None and not a.dry_run and lock.exists():
            lock.unlink()


if __name__ == '__main__':
    sys.exit(main())
