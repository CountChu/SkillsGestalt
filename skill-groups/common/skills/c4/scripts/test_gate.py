#!/usr/bin/env python3
"""Test gate.py against the correct and incorrect examples of gate.md.

Each case runs gate.py with the arguments of its example, and compares the exit status and the first
line that the script gives with the case.

  python3 test_gate.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes no file.
Exit status: 0 every case passed; 1 a case failed.
"""
import subprocess, sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'gate.py'
CASES = [
    ('rule 1 correct: macOS', ['--platform', 'darwin'], 0, '[PASS] rule 1: the platform is darwin'),
    ('rule 1 correct: Linux', ['--platform', 'linux'], 0, '[PASS] rule 1: the platform is linux'),
    ('rule 1 incorrect: Windows', ['--platform', 'win32'], 2,
     '[FAIL] rule 1: the platform is win32 - the c4 skill runs on macOS and Linux only: run it on a Mac or on Linux'),
]

failed = 0
for name, args, code, first in CASES:
    r = subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True)
    lines = r.stdout.splitlines()
    ok = r.returncode == code and lines[:1] == [first]
    print(f'[{"PASS" if ok else "FAIL"}] {name}')
    if not ok:
        failed += 1
        print(f'    exit {r.returncode}, expected {code}')
        for ln in lines + r.stderr.splitlines():
            print(f'    {ln}')
print(f'{len(CASES) - failed} of {len(CASES)} cases passed')
sys.exit(1 if failed else 0)
