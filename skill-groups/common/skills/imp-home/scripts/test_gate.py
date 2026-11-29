#!/usr/bin/env python3
"""Test gate.py against the correct and incorrect examples of gate.md.

Each case makes a small workspace in a new temporary directory: a config.yaml, a seed with server/
and references/, and the targets and runs of the case. It runs gate.py in that workspace, and
compares the exit status and one line of the output with the case. It removes the directory after
the case.

  python3 test_gate.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import json, os, shutil, subprocess, sys, tempfile, time
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'gate.py'
DOCS = ('docs/Home-RSDC.md', 'docs/Home-RSDC-tw.md', 'docs/Wireframe.md', 'docs/Wireframe-tw.md')


def target(d, name, history, hub='bios-home', port=8791, code=True, docs=True, docs_at=None):
    t = d / name
    t.mkdir(parents=True)
    if history is not None:
        phase = next((h for h in reversed(history) if h in ('setup', 'gen', 'update')), None)
        (t / '.imp-home.json').write_text(json.dumps({'hub': hub, 'phase': phase,
            'history': [{'command': h, 'at': '2020-01-01 10:00:00'} for h in history]}), encoding='utf-8')
    (t / 'app.config.json').write_text(json.dumps({'port': port}), encoding='utf-8')
    if code:
        (t / 'public').mkdir()
        (t / 'server.js').write_text('//\n', encoding='utf-8')
        (t / 'public/app.css').write_text('/**/\n', encoding='utf-8')
    if docs:
        for f in DOCS:
            (t / f).parent.mkdir(exist_ok=True)
            (t / f).write_text('#\n', encoding='utf-8')
            if docs_at:
                os.utime(t / f, (docs_at, docs_at))
    return t


def run(setup, args):
    d = Path(tempfile.mkdtemp()).resolve()
    try:
        (d / 'config.yaml').write_text('skillGroups:\n  common: skill-groups/common\n', encoding='utf-8')
        seed = d / 'seed'
        for f in ('server/server.js', 'references/Home-RSDC.md'):
            (seed / f).parent.mkdir(parents=True, exist_ok=True)
            (seed / f).write_text(f'{f}\n', encoding='utf-8')
        extra = setup(d) or []
        r = subprocess.run([sys.executable, str(SCRIPT), '--workspace', str(d), '--seed', str(seed), *args, *extra],
                           capture_output=True, text=True)
        return r.returncode, r.stdout.splitlines()
    finally:
        shutil.rmtree(d)


def step0(d, run_no, text):
    p = d / 'checkpoints/imp-home' / run_no / 'step_0.yaml'
    p.parent.mkdir(parents=True)
    p.write_text(text, encoding='utf-8')
    return p


def seed_changed(d):
    r = subprocess.run([sys.executable, str(SCRIPT), '--target', 'x', '--command', 'setup', '--workspace', str(d),
                        '--seed', str(d / 'seed')], capture_output=True, text=True)
    fp = next(ln for ln in r.stdout.splitlines() if ln.startswith('[PASS] rule 3:')).split()[-1]
    p = step0(d, '261128.1', f'target: t\ncommand: gen\nseedFingerprint: {fp}\n')
    (d / 'seed/server/server.js').write_text('changed\n', encoding='utf-8')
    return ['--compare', str(p)]


def seed_same(d):
    r = subprocess.run([sys.executable, str(SCRIPT), '--target', 'x', '--command', 'setup', '--workspace', str(d),
                        '--seed', str(d / 'seed')], capture_output=True, text=True)
    fp = next(ln for ln in r.stdout.splitlines() if ln.startswith('[PASS] rule 3:')).split()[-1]
    return ['--compare', str(step0(d, '261128.1', f'seedFingerprint: {fp}\n'))]


T = ['--target', 't']
CASES = [
    ('rule 1 correct: setup on a new target', lambda d: None, T + ['--command', 'setup'], 0,
     '[PASS] rule 1: t - setup is allowed in the phase none'),
    ('rule 1 incorrect: setup again', lambda d: target(d, 't', ['setup']) and None, T + ['--command', 'setup'], 2,
     '[FAIL] rule 1: t - setup runs once per target, and this target is in the phase setup: run gen'),
    ('rule 1 incorrect: gen with no record', lambda d: None, T + ['--command', 'gen'], 2,
     '[FAIL] rule 1: t - the target has no lifecycle record: run setup first'),
    ('rule 1 incorrect: gen after the first update', lambda d: target(d, 't', ['setup', 'gen', 'update']) and None,
     T + ['--command', 'gen'], 2,
     '[FAIL] rule 1: t - gen is refused after the first update: the target is past the point of no return, run update'),
    ('rule 1 incorrect: update before gen', lambda d: target(d, 't', ['setup'], code=False, docs=False) and None,
     T + ['--command', 'update'], 2, '[FAIL] rule 1: t - update needs the target code and the target documents: run gen first'),
    ('rule 1 correct: test after gen', lambda d: target(d, 't', ['setup', 'gen']) and None, T + ['--command', 'test'], 0,
     '[PASS] rule 1: t - test is allowed in the phase gen'),
    ('rule 2 correct: the documents are newer than the gen', lambda d: target(d, 't', ['setup', 'gen']) and None,
     T + ['--command', 'update'], 0, '[PASS] rule 2: t - the target documents are not older than the last gen'),
    ('rule 2 incorrect: a gen after the last change to the documents',
     lambda d: target(d, 't', ['setup', 'gen'], docs_at=time.mktime((2019, 12, 31, 9, 0, 0, 0, 0, -1))) and None,
     T + ['--command', 'update'], 0,
     '[WARN] rule 2: t - a gen ran after the last change to the target documents: re-read them before you change anything'),
    ('rule 3 correct: the seed did not change', seed_same, [], 0, '[PASS] rule 3: the seed is as Step 0 recorded it'),
    ('rule 3 incorrect: the seed changed', seed_changed, [], 2, '[FAIL] rule 3: the seed changed during the run'),
    ('rule 4 correct: one target', lambda d: target(d, 't', ['setup', 'gen']) and None, T + ['--command', 'test'], 0,
     '[PASS] rule 4: t - no other target has its seed entry or its port'),
    ('rule 4 incorrect: two targets of one seed entry',
     lambda d: (target(d, 't', ['setup', 'gen']), target(d, 'u', ['setup'], port=8800)) and None, T + ['--command', 'test'], 0,
     '[WARN] rule 4: t (hub bios-home, port 8791) - other targets have the same seed entry or port: u (hub bios-home, port 8800): '
     'two hubs cannot both bind one port, so tell the user'),
    ('rule 5 correct: run step N of the same command',
     lambda d: (target(d, 't', ['setup', 'gen']), step0(d, '261128.2', 'target: t\ncommand: gen\n')) and None,
     T + ['--command', 'gen', '--run-step', '2'], 0, '[PASS] rule 5: run step 2 continues run 261128.2'),
    ('rule 5 incorrect: run step N of a different command',
     lambda d: (target(d, 't', ['setup', 'gen']), step0(d, '261128.2', 'target: t\ncommand: gen\n')) and None,
     T + ['--command', 'test', '--run-step', '4'], 2,
     '[FAIL] rule 5: run step 4 - the last run, 261128.2, has the target t and the command gen: '
     'give the same target and command, or run step 0'),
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
