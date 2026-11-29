#!/usr/bin/env python3
"""Test gate.py against the correct and incorrect examples of gate.md.

Each case makes a small common skill group in a new temporary directory, with the five guarded
files. It runs gate.py --record, saves its output as the fingerprints of a step_0.yaml, changes a
file as its example tells, runs gate.py --compare, and compares the exit status and the lines with
the case. It removes the directory after the case.

  python3 test_gate.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'gate.py'
FILES = ['references/RSDC-Standard.md', 'skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md',
         'skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp-tw.md', 'skills/compile-skill/scripts/scan_source.py',
         'scripts/check_rsdc.py']


def run(change, drop=None):
    d = Path(tempfile.mkdtemp()).resolve()
    try:
        for f in FILES:
            (d / f).parent.mkdir(parents=True, exist_ok=True)
            (d / f).write_text(f'{f}\n', encoding='utf-8')
        r = subprocess.run([sys.executable, str(SCRIPT), '--record', '--common', str(d)], capture_output=True, text=True)
        prints = json.loads(r.stdout)
        if drop:
            prints.pop(drop)
        (d / 'step_0.yaml').write_text('runNumber: 261128.1\nfingerprints:\n'
                                       + ''.join(f'  {k}: {v}\n' for k, v in prints.items()), encoding='utf-8')
        if change:
            (d / change).write_text('changed\n', encoding='utf-8')
        r = subprocess.run([sys.executable, str(SCRIPT), '--compare', str(d / 'step_0.yaml'), '--common', str(d)],
                           capture_output=True, text=True)
        return r.returncode, r.stdout.splitlines()
    finally:
        shutil.rmtree(d)


CASES = [
    ('rule 1 correct: no guarded file changed', None, None, 0, 'verdict: PASS - 5 file(s), 0 failure(s)'),
    ('rule 1 incorrect: the RSDC Checker changed', 'scripts/check_rsdc.py', None, 2,
     '[FAIL] rule 1: scripts/check_rsdc.py changed during the run'),
    ('rule 1 incorrect: no fingerprint of the RSDC standard', None, 'references/RSDC-Standard.md', 2,
     '[FAIL] rule 1: references/RSDC-Standard.md - step_0.yaml has no fingerprint of the RSDC standard: run Step 0 again'),
]

failed = 0
for name, change, drop, code, line in CASES:
    rc, lines = run(change, drop)
    ok = rc == code and any(ln.startswith(line) for ln in lines)
    print(f'[{"PASS" if ok else "FAIL"}] {name}')
    if not ok:
        failed += 1
        print(f'    exit {rc}, expected {code}')
        for ln in lines:
            print(f'    {ln}')
print(f'{len(CASES) - failed} of {len(CASES)} cases passed')
sys.exit(1 if failed else 0)
