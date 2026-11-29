#!/usr/bin/env python3
"""Run each test script of the skill groups, test_*.py and test_*.js: the rule script of run_tests.md.

Each rule this script applies, with its cause, exceptions and examples, is in run_tests.md beside
it; a message names the rule by its number there.

  python run_tests.py                  each test_*.py and test_*.js of the skill groups in this workspace
  python run_tests.py PATH ...         only those test scripts, or the test scripts in those directories

  --timeout SECONDS   the time that one test script can take, default 600
  --root DIR          the workspace, default the git top level of the current directory

A test_*.py runs with this Python, and a test_*.js with node, which must be on the PATH.
Each test script prints one line, [PASS] or [FAIL], with its path and its time; a test that fails
is followed by its last lines. The last line gives the verdict.
Exit 0 when no FAIL was found, 1 when one was, 2 when the script cannot run.
"""
import argparse
import shutil
import subprocess
import sys
import time
from pathlib import Path

try:
    import yaml
except ImportError:
    print(f'{sys.executable} has no PyYAML: pip install pyyaml', file=sys.stderr)
    sys.exit(2)

TAIL = 15     # the number of lines that a failed test shows
PATTERNS = ('test_*.py', 'test_*.js')
SKIP = {'__pycache__', 'node_modules'}


def git(root, *args):
    r = subprocess.run(['git', '-C', str(root), *args], capture_output=True, text=True, encoding='utf-8')
    return r.stdout if r.returncode == 0 else None


def find(root, config, paths):
    """The test scripts (rule 1): each test_*.py and test_*.js in the skill groups of skillGroups that are
    in the workspace, or in the paths that are given."""
    def scan(d):
        return sorted(x for pat in PATTERNS for x in d.rglob(pat) if not SKIP & set(x.parts))
    if paths:
        found = []
        for p in paths:
            p = (Path.cwd() / p).resolve()
            found += scan(p) if p.is_dir() else [p]
        return found
    found = []
    for rel in (config.get('skillGroups') or {}).values():
        g = (root / rel).resolve()
        if g.is_dir() and g.is_relative_to(root):
            found += scan(g)
    return found


def status(root):
    """The paths that git gives as changed or new, for rule 4."""
    out = git(root, 'status', '--porcelain', '-z', '--untracked-files=all')
    return None if out is None else {e[3:] for e in out.split('\0') if e}


def main(argv=None):
    ap = argparse.ArgumentParser(description='Run each test script of the skill groups (run_tests.md).')
    ap.add_argument('paths', nargs='*')
    ap.add_argument('--timeout', type=float, default=600)
    ap.add_argument('--root', type=Path)
    a = ap.parse_args(argv)
    top = a.root or git(Path.cwd(), 'rev-parse', '--show-toplevel')
    if not top:
        print('run_tests.py: not in a git work tree: give --root', file=sys.stderr)
        return 2
    root = Path(str(top).strip()).resolve()
    try:
        config = yaml.safe_load((root / 'config.yaml').read_text(encoding='utf-8')) or {}
    except (OSError, yaml.YAMLError) as e:
        print(f'run_tests.py: {e}', file=sys.stderr)
        return 2

    tests = find(root, config, a.paths)
    fails = warns = 0
    if not tests:
        print('[FAIL] rule 1: no test_*.py or test_*.js in the skill groups: give the path of a test script, or add one')
        fails += 1
    for t in tests:
        rel = t.relative_to(root).as_posix() if t.is_relative_to(root) else str(t)
        if not t.is_file():
            print(f'[FAIL] rule 1: {rel} - there is no such file: give the path of a test script')
            fails += 1
            continue
        if t.suffix == '.js':
            node = shutil.which('node')
            if node is None:
                print(f'[FAIL] rule 1: {rel} - node is not on the PATH: install Node, or run the test on a computer that has it')
                fails += 1
                continue
            cmd = [node, str(t)]
        else:
            cmd = [sys.executable, str(t)]
        before = status(root)
        start = time.monotonic()
        try:
            r = subprocess.run(cmd, cwd=t.parent, capture_output=True, text=True,
                               encoding='utf-8', errors='replace', timeout=a.timeout)
            code, out = r.returncode, (r.stdout or '') + (r.stderr or '')
        except subprocess.TimeoutExpired as e:
            code, out = None, (e.stdout or b'').decode('utf-8', 'replace') if isinstance(e.stdout, bytes) else (e.stdout or '')
        took = time.monotonic() - start
        if code is None:
            print(f'[FAIL] rule 3: {rel} - it did not end in {a.timeout:g} s: find the case that stops, or give a larger --timeout')
            fails += 1
        elif code != 0:
            print(f'[FAIL] rule 2: {rel} - exit {code} in {took:.1f} s: run it alone, and read its [FAIL] lines')
            fails += 1
        else:
            print(f'[PASS] {rel} ({took:.1f} s)')
        if code != 0:
            for line in out.rstrip().split('\n')[-TAIL:]:
                print('    ' + line)
        after = status(root)
        if before is not None and after is not None:
            for p in sorted(after - before):
                print(f'[WARN] rule 4: {rel} - {p} changed while the test ran: make the test write only in a temporary directory, '
                      'or, if a different session changed it, do not change the test')
                warns += 1

    verdict = 'FAIL' if fails else 'WARN' if warns else 'PASS'
    print(f'verdict: {verdict} - {len(tests)} test script(s), {fails} failure(s), {warns} warning(s)')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
