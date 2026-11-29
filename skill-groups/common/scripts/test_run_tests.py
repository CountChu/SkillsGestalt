#!/usr/bin/env python3
"""Test run_tests.py against the correct and incorrect examples of run_tests.md.

Each case makes a small workspace in a new temporary directory: a git repository with a
config.yaml and a skill group that has the test scripts of the case. Each test script is a few
lines that pass, fail, wait or write a file. The case runs run_tests.py and compares the lines that
it gives with the lines that the case expects. It needs git on the PATH; the case for a test_*.js
file also needs node, and it gives [SKIP] without it.

Run it after a change to run_tests.py or run_tests.md:

  python3 test_run_tests.py

Every case prints one line, [PASS], [FAIL] or [SKIP], each failure followed by the lines the script gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import os, shutil, subprocess, sys, tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'run_tests.py'
PY = sys.executable
G = ['-c', 'user.name=t', '-c', 'user.email=t@t']
GROUP = 'grp'
PASS = 'print("1 of 1 cases passed")\n'


def setup(tests):
    d = Path(tempfile.mkdtemp()).resolve()
    subprocess.run(['git', 'init', '-q', '-b', 'main', str(d)], check=True)
    (d / 'config.yaml').write_text(f'skillGroups:\n  g: {GROUP}\n  far: ../far-away\n', encoding='utf-8')
    (d / GROUP).mkdir()
    (d / GROUP / 'README.md').write_text('# grp\n', encoding='utf-8')
    for rel, text in tests.items():
        (d / GROUP / rel).parent.mkdir(parents=True, exist_ok=True)
        (d / GROUP / rel).write_text(text, encoding='utf-8')
    subprocess.run(['git', '-C', str(d), *G, 'add', '.'], check=True)
    subprocess.run(['git', '-C', str(d), *G, 'commit', '-qm', 'a', '--no-verify'], check=True)
    return d


def run(d, *args, env=None):
    r = subprocess.run([PY, str(SCRIPT), *args, '--root', str(d)], cwd=d, capture_output=True, text=True,
                       encoding='utf-8', env=env)
    return r.returncode, r.stdout + r.stderr


results = []


def case(name, ok, out, d):
    results.append((name, ok, out))
    shutil.rmtree(d)


d = setup({'a/test_one.py': PASS, 'b/test_two.py': PASS, 'a/__pycache__/test_old.py': 'raise SystemExit(1)\n'})
code, out = run(d)
case('rule 1 correct: each test_*.py of the skill group, not in __pycache__',
     code == 0 and '[PASS] grp/a/test_one.py (' in out and '[PASS] grp/b/test_two.py (' in out and 'test_old' not in out
     and out.rstrip().endswith('verdict: PASS - 2 test script(s), 0 failure(s), 0 warning(s)'), out, d)

d = setup({'a/test_one.py': PASS, 'b/test_two.py': PASS})
code, out = run(d, str(d / GROUP / 'b'))
case('rule 1 correct: a directory that you give', code == 0 and '[PASS] grp/b/test_two.py' in out and 'test_one' not in out, out, d)

d = setup({})
code, out = run(d)
case('rule 1 incorrect: no test script',
     code == 1 and '[FAIL] rule 1: no test_*.py or test_*.js in the skill groups: give the path of a test script, or add one' in out, out, d)

d = setup({'a/test_check_tasks.py': PASS})
code, out = run(d, str(d / GROUP / 'a/test_check_task.py'))
case('rule 1 incorrect: the name of the file is not correct',
     code == 1 and '[FAIL] rule 1: grp/a/test_check_task.py - there is no such file: give the path of a test script' in out, out, d)

node = shutil.which('node')
d = setup({'a/test_hub.js': 'console.log("1 passed, 0 failed");\n'})
if node:
    code, out = run(d)
    case('rule 1 correct: a test_*.js runs with node', code == 0 and '[PASS] grp/a/test_hub.js (' in out, out, d)
else:
    results.append(('rule 1 correct: a test_*.js runs with node', None, 'node is not on the PATH'))
    shutil.rmtree(d)

d = setup({'a/test_hub.js': 'console.log("1 passed, 0 failed");\n'})
git_dir = os.path.dirname(shutil.which('git'))
code, out = run(d, env={**os.environ, 'PATH': git_dir if not (Path(git_dir) / 'node').exists() else ''})
case('rule 1 incorrect: node is not on the PATH',
     code == 1 and '[FAIL] rule 1: grp/a/test_hub.js - node is not on the PATH: install Node, or run the test on a computer that has it' in out, out, d)

d = setup({'a/test_bad.py': 'import sys\nprint("[FAIL] rule 23 incorrect")\nsys.exit(1)\n'})
code, out = run(d)
case('rule 2 incorrect: a test script that gives exit 1, with its last lines',
     code == 1 and '[FAIL] rule 2: grp/a/test_bad.py - exit 1 in ' in out and ' s: run it alone, and read its [FAIL] lines' in out
     and '    [FAIL] rule 23 incorrect' in out, out, d)

d = setup({'a/test_skip.py': 'print("[SKIP] not for this workspace")\n'})
code, out = run(d)
case('rule 2 exception: [SKIP] and exit 0 is a PASS', code == 0 and '[PASS] grp/a/test_skip.py' in out, out, d)

d = setup({'a/test_wait.py': 'import time\ntime.sleep(30)\n', 'b/test_two.py': PASS})
code, out = run(d, '--timeout', '1')
case('rule 3 incorrect: a test script that does not end, and the next one runs',
     code == 1 and '[FAIL] rule 3: grp/a/test_wait.py - it did not end in 1 s: find the case that stops, or give a larger --timeout' in out
     and '[PASS] grp/b/test_two.py' in out, out, d)

d = setup({'a/test_writes.py': 'from pathlib import Path\nPath(__file__).with_name("made.txt").write_text("x")\n'})
code, out = run(d)
case('rule 4 incorrect: a test script that writes in the working tree',
     code == 0 and '[WARN] rule 4: grp/a/test_writes.py - grp/a/made.txt changed while the test ran: make the test write only in a '
     'temporary directory, or, if a different session changed it, do not change the test' in out
     and 'verdict: WARN - 1 test script(s), 0 failure(s), 1 warning(s)' in out, out, d)

bad = 0
for name, ok, out in results:
    print(f'{"[SKIP]" if ok is None else "[PASS]" if ok else "[FAIL]"} {name}')
    if ok is False:
        bad += 1
        print('     ' + out.replace('\n', '\n     '))
print(f'{sum(1 for r in results if r[1])} of {len(results)} cases passed')
sys.exit(1 if bad else 0)
