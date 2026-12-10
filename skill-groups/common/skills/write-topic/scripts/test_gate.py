#!/usr/bin/env python3
"""Test gate.py against the correct and incorrect examples of gate.md.

Each case makes a small workspace in a new temporary directory: a config.yaml and an LLM wiki.
The case runs gate.py in that workspace, and compares the exit status and the line of the rule of
the case with the case. It removes the directory after the case.

  python3 test_gate.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'gate.py'


def run(config, args):
    d = Path(tempfile.mkdtemp()).resolve()
    try:
        (d / 'config.yaml').write_text('skillGroups:\n  common: skill-groups/common\n' + config, encoding='utf-8')
        (d / 'wiki').mkdir()
        r = subprocess.run([sys.executable, str(SCRIPT), '--workspace', str(d), *args], capture_output=True, text=True)
        # gate.py writes a path with forward slashes; on Windows str() of the path has backslashes (Task 228)
        out = r.stdout.replace(str(d / 'wiki'), '<wiki>').replace((d / 'wiki').as_posix(), '<wiki>')
        return r.returncode, out.splitlines()
    finally:
        shutil.rmtree(d)


WIKI = 'llmWikiDir: wiki\n'
CASES = [
    ('rule 1 correct: llmWikiDir is there', WIKI, ['--title', 'TSG'], 0, '[PASS] rule 1: llmWikiDir is <wiki>'),
    ('rule 1 incorrect: no llmWikiDir', '', ['--title', 'TSG'], 2,
     '[FAIL] rule 1: config.yaml has no llmWikiDir - the skill writes into the shared LLM wiki: '
     'set llmWikiDir in config.local.yaml to that vault, and run gen_config.py'),
    ('rule 2 correct: a title with spaces', WIKI, ['--title', 'Agent Feature in Teams'], 0,
     '[PASS] rule 2: Agent Feature in Teams - the topic file is <wiki>/write-topic/Agent Feature in Teams.md'),
    ('rule 2 incorrect: forbidden title characters', WIKI, ['--title', 'Release #3 [draft]'], 2,
     '[FAIL] rule 2: Release #3 [draft] - the title has the forbidden title character(s) # [ ]: '
     'ask the user for a different title, for example "Release 3 draft"'),
]

failed = 0
for name, config, args, code, line in CASES:
    rc, lines = run(config, args)
    ok = rc == code and line in lines
    print(f'[{"PASS" if ok else "FAIL"}] {name}')
    if not ok:
        failed += 1
        print(f'    exit {rc}, expected {code}')
        for ln in lines:
            print(f'    {ln}')
print(f'{len(CASES) - failed} of {len(CASES)} cases passed')
sys.exit(1 if failed else 0)
