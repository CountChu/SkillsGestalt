#!/usr/bin/env python3
"""The gate of the c4 skill: Step 0 runs it before the run does any work.

gate.md is the rule doc of this script: it gives each rule, its cause, its exceptions and its examples.
The script writes no file, and it does not need a Run Number:

  python gate.py
  python gate.py --platform win32

--platform replaces the platform of this computer, sys.platform; test_gate.py uses it.

Each rule gives one line, [PASS], [WARN] or [FAIL], and the last line gives the verdict.
Exit status: 0 no FAIL; 2 a FAIL, and the run stops.
"""
import argparse
import sys

SUPPORTED = ('darwin', 'linux')


def main() -> int:
    ap = argparse.ArgumentParser(description='The gate of the c4 skill.')
    ap.add_argument('--platform', default=sys.platform, help='the platform, as sys.platform gives it')
    a = ap.parse_args()
    fails = 0
    if a.platform.startswith(SUPPORTED):
        print(f'[PASS] rule 1: the platform is {a.platform}')
    else:
        print(f'[FAIL] rule 1: the platform is {a.platform} - the c4 skill runs on macOS and Linux only: '
              'run it on a Mac or on Linux')
        fails += 1
    print(f'verdict: {"FAIL" if fails else "PASS"} - 1 rule(s), {fails} failure(s)')
    return 2 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
