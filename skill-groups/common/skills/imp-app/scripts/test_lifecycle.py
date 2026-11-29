#!/usr/bin/env python3
"""Test lifecycle.py against the correct and incorrect examples of lifecycle.md.

Each case makes a small workspace in a new temporary directory: a config.yaml and the app dir of
the case. It runs lifecycle.py in that workspace, and compares the exit status, one line of the
output and the lifecycle record with the case. It removes the directory after the case.

  python3 test_lifecycle.py

Every case prints one line, [PASS] or [FAIL], each failure followed by what the script gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'lifecycle.py'


def workspace(record=None):
    d = Path(tempfile.mkdtemp()).resolve()
    (d / 'config.yaml').write_text('skillGroups:\n  common: skill-groups/common\n', encoding='utf-8')
    (d / 'app').mkdir()
    if record is not None:
        (d / 'app/.imp-app.json').write_text(json.dumps(record), encoding='utf-8')
    return d


def call(d, command, *extra, run='261129.1', note='did it'):
    args = [sys.executable, str(SCRIPT), '--app-dir', 'app', '--command', command, '--run', run, '--note', note,
            '--workspace', str(d), *extra]
    r = subprocess.run(args, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def record(d):
    return json.loads((d / 'app/.imp-app.json').read_text(encoding='utf-8'))


def case_vibe_then_update(d):
    c1, o1 = call(d, 'vibe')
    c2, o2 = call(d, 'vibe', run='261129.2')
    c3, o3 = call(d, 'update', run='261129.2')
    rec = record(d)
    ok = (c1 == c2 == c3 == 0 and rec['phase'] == 'update'
          and [h['command'] for h in rec['history']] == ['vibe', 'vibe', 'update']
          and rec['history'][1]['run'] == '261129.2' and all('at' in h and h['note'] == 'did it' for h in rec['history']))
    return ok, o1 + o2 + o3 + json.dumps(rec)


def case_deploy_keeps(d):
    c, o = call(d, 'deploy', '--target', 'lab-pc')
    rec = record(d)
    ok = (c == 0 and rec['phase'] == 'doc' and rec['codeHashes'] == {'server.js': 'ab'}
          and rec['history'][-1]['target'] == 'lab-pc')
    return ok, o + json.dumps(rec)


def case_adopted(d):
    c, o = call(d, 'adopted', '--phase', 'reverse')
    rec = record(d)
    return c == 0 and rec['phase'] == 'reverse' and rec['history'][0]['command'] == 'adopted', o + json.dumps(rec)


def expect_fail(rule, line, setup, record=None):
    def run_case(d):
        before = (d / 'app/.imp-app.json').read_text(encoding='utf-8') if record is not None else None
        code, out = setup(d)
        after = (d / 'app/.imp-app.json').read_text(encoding='utf-8') if record is not None else None
        same = before == after and (record is not None or not (d / 'app/.imp-app.json').exists())
        return code == 2 and f'[FAIL] rule {rule}: ' in out and line in out and same, out
    return run_case, record


DOC = {'phase': 'doc', 'history': [{'command': 'doc'}], 'codeHashes': {'server.js': 'ab'}}
CASES = [
    ('rule 1 correct: vibe, vibe again and update add three entries', case_vibe_then_update, None),
    ('rule 1 incorrect: test writes no entry', *expect_fail(1, 'test - test and start change no code file',
        lambda d: call(d, 'test'), DOC)),
    ('rule 2 correct: adopted starts the record with its phase', case_adopted, None),
    ('rule 2 incorrect: update with no lifecycle record', *expect_fail(2, 'no lifecycle record: only a first vibe',
        lambda d: call(d, 'update'))),
    ('rule 3 incorrect: a run that is not a Run Number', *expect_fail(3, '--run 261129 - a Run Number',
        lambda d: call(d, 'doc', run='261129'), DOC)),
    ('rule 4 correct: a deploy keeps the phase and the code hashes', case_deploy_keeps, DOC),
    ('rule 4 incorrect: a deploy without its target', *expect_fail(4, 'a deploy names its --target',
        lambda d: call(d, 'deploy'), DOC)),
]

failed = 0
for name, fn, rec in CASES:
    d = workspace(rec)
    try:
        ok, detail = fn(d)
    except Exception as e:   # a case that breaks is a failed case
        ok, detail = False, repr(e)
    finally:
        shutil.rmtree(d)
    print(f'[{"PASS" if ok else "FAIL"}] {name}')
    if not ok:
        failed += 1
        for ln in str(detail).splitlines():
            print(f'    {ln}')
print(f'{len(CASES) - failed} of {len(CASES)} cases passed')
sys.exit(1 if failed else 0)
