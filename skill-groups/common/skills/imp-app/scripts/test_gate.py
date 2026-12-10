#!/usr/bin/env python3
"""Test gate.py against the correct and incorrect examples of gate.md.

Each case makes a small workspace in a new temporary directory: a config.yaml, a skill config with
two targets, and the app dir of the case. It runs gate.py in that workspace, and compares the exit
status and one line of the output with the case. It removes the directory after the case.

  python3 test_gate.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / 'gate.py'


def app(d, history=None, code=True, docs=False, hashes=False, moved=False):
    a = d / 'app'
    a.mkdir()
    if code:
        (a / 'server.js').write_text('//\n', encoding='utf-8')
    if docs:
        (a / 'docs').mkdir()
        (a / 'docs/App-RSDC.md').write_text('#\n', encoding='utf-8')
    if history is not None:
        phase = next((h for h in reversed(history) if h in ('vibe', 'reverse', 'update', 'doc')), None)
        (a / '.imp-app.json').write_text(json.dumps({'phase': phase, 'history': [{'command': h} for h in history]}),
                                         encoding='utf-8')
    if hashes:
        subprocess.run([sys.executable, str(HERE / 'code_hashes.py'), '--app-dir', str(a), '--record',
                        '--workspace', str(d)], capture_output=True, text=True, check=True)
    if moved:
        (a / 'server.js').write_text('// changed\n', encoding='utf-8')


def run(setup, args):
    d = Path(tempfile.mkdtemp()).resolve()
    try:
        (d / 'config.yaml').write_text('skillGroups:\n  common: skill-groups/common\n', encoding='utf-8')
        (d / 'skill.yaml').write_text('targets:\n  - name: lab-pc\n    appDir: D:/apps/x\n  - name: home-pc\n    appDir: /opt/x\n',
                                      encoding='utf-8')
        setup(d)
        r = subprocess.run([sys.executable, str(SCRIPT), '--app-dir', 'app', '--workspace', str(d),
                            '--skill-config', str(d / 'skill.yaml'), *args], capture_output=True, text=True)
        return r.returncode, r.stdout.splitlines()
    finally:
        shutil.rmtree(d)


CASES = [
    ('rule 1 correct: vibe on an empty app dir', lambda d: app(d, code=False), ['--command', 'vibe'], 0,
     '[PASS] rule 1: app - vibe is allowed in the phase none'),
    ('rule 1 incorrect: test with no app', lambda d: app(d, code=False), ['--command', 'test'], 2,
     '[FAIL] rule 1: app - there is no app yet: only vibe can run on an app dir with no code'),
    ('rule 1 incorrect: vibe after reverse', lambda d: app(d, ['vibe', 'reverse'], docs=True), ['--command', 'vibe'], 2,
     '[FAIL] rule 1: app - vibe is refused in the phase reverse: the app is documented now, run update'),
    ('rule 1 incorrect: reverse after update', lambda d: app(d, ['vibe', 'reverse', 'update'], docs=True), ['--command', 'reverse', '--platform', 'darwin'], 2,
     '[FAIL] rule 1: app - reverse is refused after an update or a doc'),
    ('rule 1 incorrect: update before reverse', lambda d: app(d, ['vibe']), ['--command', 'update'], 2,
     '[FAIL] rule 1: app - update needs the app documents: run reverse first'),
    ('rule 1 incorrect: doc with no hashes and no requirements', lambda d: app(d, ['vibe', 'reverse'], docs=True), ['--command', 'doc', '--platform', 'darwin'], 2,
     '[FAIL] rule 1: app - doc has no code hashes and no requirements: the first update records the hashes'),
    ('rule 1 correct: doc with requirements', lambda d: app(d, ['vibe', 'reverse'], docs=True), ['--command', 'doc', '--requirements', '--platform', 'darwin'], 0,
     '[PASS] rule 1: app - doc is allowed in the phase reverse'),
    ('rule 1 correct: an adopted app dir', lambda d: app(d), ['--command', 'test'], 0,
     '[WARN] rule 1: app - the app dir holds code but no lifecycle record: it is adopted, in the phase vibe'),
    ('rule 2 correct: the documents are up to date', lambda d: app(d, ['vibe', 'reverse', 'update'], docs=True, hashes=True),
     ['--command', 'test'], 0, '[PASS] rule 2: app - the documents are up to date with the code'),
    ('rule 2 incorrect: the code moved', lambda d: app(d, ['vibe', 'reverse', 'update'], docs=True, hashes=True, moved=True),
     ['--command', 'test'], 0, '[WARN] rule 2: app - the code moved since the documents last caught up with it: changed server.js'),
    ('rule 3 correct: deploy to a target of the list', lambda d: app(d, ['vibe']), ['--command', 'deploy', '--target', 'lab-pc'], 0,
     '[PASS] rule 3: deploy to lab-pc'),
    ('rule 3 correct: deploy to all', lambda d: app(d, ['vibe']), ['--command', 'deploy', '--target', 'all'], 0,
     '[PASS] rule 3: deploy to all'),
    ('rule 3 incorrect: deploy with no target', lambda d: app(d, ['vibe']), ['--command', 'deploy'], 2,
     '[FAIL] rule 3: deploy names no target - give the name of a target, or all: lab-pc, home-pc'),
    ('rule 3 incorrect: a name that the list does not have', lambda d: app(d, ['vibe']), ['--command', 'deploy', '--target', 'C:/apps/x'], 2,
     '[FAIL] rule 3: C:/apps/x - the targets list has no such name: give one of lab-pc, home-pc'),
    ('rule 4 correct: doc on macOS', lambda d: app(d, ['vibe', 'reverse'], docs=True), ['--command', 'doc', '--requirements', '--platform', 'darwin'], 0,
     '[PASS] rule 4: doc can run on darwin'),
    ('rule 4 incorrect: reverse on Windows', lambda d: app(d, ['vibe']), ['--command', 'reverse', '--platform', 'win32'], 2,
     '[FAIL] rule 4: the platform is win32 - reverse has the c4 skill draw the C4 model, which runs on macOS and Linux only: run it on a Mac or on Linux'),
]

failed = 0
for name, setup, args, code, line in CASES:
    rc, lines = run(setup, args)
    ok = rc == code and any(ln.startswith(line) for ln in lines)
    print(f'[{"PASS" if ok else "FAIL"}] {name}')
    if not ok:
        failed += 1
        print(f'    exit {rc}, expected {code}')
        for ln in lines:
            print(f'    {ln}')
print(f'{len(CASES) - failed} of {len(CASES)} cases passed')
sys.exit(1 if failed else 0)
