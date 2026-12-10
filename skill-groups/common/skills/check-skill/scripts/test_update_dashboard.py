#!/usr/bin/env python3
"""Test update_dashboard.py in a new temporary workspace.

Each case runs update_dashboard.py one or more times on a dashboard in a temporary directory, and
compares a row of the dashboard, or what the script printed, with the case.

  python3 test_update_dashboard.py

Every case prints one line, [PASS] or [FAIL], each failure followed by what the script gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / 'update_dashboard.py'
PY = sys.executable


def run(d, *args):
    r = subprocess.run([PY, str(SCRIPT), '--dashboard', 'dashboard/skills.md', '--workspace', str(d), *args],
                       capture_output=True, text=True, encoding='utf-8')
    return r.returncode, r.stdout + r.stderr


def result(d, skill, stamp, *results):
    return run(d, '--skill', skill, '--group', 'common', '--run', stamp, *[f'--result={x}' for x in results])


def row(d, skill):
    path = d / 'dashboard/skills.md'
    if not path.exists():
        return None
    return next((ln for ln in path.read_text(encoding='utf-8').splitlines() if ln.startswith(f'| {skill} |')), None)


FULL = ('1:0:0', '2:0:0', '3:0:0', '4:5:1', '5:0:0', '6:0:0')
CASES = [
    ('a narrowed check keeps the full result, adds its note and keeps the Checked date',
     [('c4', '261203-10', FULL), ('c4', '261204-10', ('4:0:0:4.8',))],
     'c4', ['| c4 | 2026-12-03 |', '❌ 5 · 1 (4.8: ✅ 0 · 0 2026-12-04)', '| ❌ 5 · 1 |']),
    ('the note is read back, and a later narrowed check replaces it',
     [('c4', '261203-10', FULL), ('c4', '261204-10', ('4:0:0:4.8',)), ('c4', '261205-10', ('4:1:0:4.2+4.8',))],
     'c4', ['❌ 5 · 1 (4.2+4.8: ❌ 1 · 0 2026-12-05)', '| c4 | 2026-12-03 |']),
    ('a later full check drops the note',
     [('c4', '261203-10', FULL), ('c4', '261204-10', ('4:0:0:4.8',)), ('c4', '261205-10', FULL)],
     'c4', ['| c4 | 2026-12-05 |', '| ❌ 5 · 1 |'], ['4.8']),
    ('a full cell older than its row keeps its date before the note',
     [('c4', '261203-10', FULL), ('c4', '261204-10', ('1:0:0',)), ('c4', '261205-10', ('4:0:0:4.8',))],
     'c4', ['| c4 | 2026-12-04 |', '❌ 5 · 1 (2026-12-03; 4.8: ✅ 0 · 0 2026-12-05)']),
    ('a narrowed check goes into a cell with no full result',
     [('c4', '261203-10', FULL[:3]), ('c4', '261204-10', ('4:0:0:4.8',))],
     'c4', ['✅ 0 · 0 (4.8 only, 2026-12-04)', '| c4 | 2026-12-03 |']),
    ('a run of only narrowed checks adds no row',
     [('c4', '261203-10', FULL), ('playwright-cli', '261204-10', ('4:0:0:4.8',))],
     'playwright-cli', None),
]


def main() -> int:
    failed = 0
    for name, runs, skill, needles, *absent in CASES:
        d = Path(tempfile.mkdtemp(prefix='update-dashboard-'))
        try:
            (d / 'config.yaml').write_text('skillGroups:\n  common: skill-groups/common\n', encoding='utf-8')
            printed, problems = '', []
            for who, stamp, results in runs:
                code, out = result(d, who, stamp, *results)
                printed += out
                if code:
                    problems.append(f'exit {code} for {who} {stamp}')
            got = row(d, skill)
            if needles is None:
                if got is not None:
                    problems.append(f'a row was added: {got}')
                if 'no row added' not in printed:
                    problems.append('no "no row added" line')
            else:
                problems += [f'no {n!r}' for n in needles if got is None or n not in got]
                problems += [f'still {n!r}' for n in (absent[0] if absent else []) if got and n in got]
            if problems:
                failed += 1
                print(f'[FAIL] {name}')
                for p in problems:
                    print(f'       {p}')
                print(f'       row: {got}')
                print('       ' + printed.strip().replace('\n', '\n       '))
            else:
                print(f'[PASS] {name}')
        finally:
            shutil.rmtree(d, ignore_errors=True)
    print(f'{len(CASES) - failed} passed, {failed} failed')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
