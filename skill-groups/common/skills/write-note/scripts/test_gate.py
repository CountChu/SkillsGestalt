#!/usr/bin/env python3
"""Test gate.py against the correct and incorrect examples of gate.md.

Each case makes a small workspace in a new temporary directory: a config.yaml, an LLM wiki, and
the notes of the case, with their paths from the root of the workspace. The case runs gate.py in
that workspace, and compares the exit status and the lines of the rule of the case with the case.
It removes the directory after the case.

  python3 test_gate.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'gate.py'


def run(config, notes, args):
    d = Path(tempfile.mkdtemp()).resolve()
    try:
        (d / 'config.yaml').write_text('skillGroups:\n  common: skill-groups/common\n' + config, encoding='utf-8')
        for n in notes:
            (d / n).parent.mkdir(parents=True, exist_ok=True)
            (d / n).write_text('# note\n', encoding='utf-8')
        (d / 'wiki').mkdir(exist_ok=True)
        r = subprocess.run([sys.executable, str(SCRIPT), '--workspace', str(d), *args], capture_output=True, text=True)
        out = r.stdout.replace(str(d / 'wiki'), '<wiki>').replace(str(d), '<ws>').replace(d.as_posix(), '<ws>')
        return r.returncode, out.splitlines()
    finally:
        shutil.rmtree(d)


WIKI = 'llmWikiDir: wiki\n'
NOTE_DIR = WIKI + 'noteDir: report/write-note\n'
SEP = '\\' if sys.platform == 'win32' else '/'
CASES = [
    ('rule 1 correct: llmWikiDir is there', WIKI, [], [], 0,
     f'[PASS] rule 1: llmWikiDir is <wiki>; the notes directory is <wiki>{SEP}write-note'),
    ('rule 1 correct: noteDir gives the notes directory', NOTE_DIR, [], [], 0,
     f'[PASS] rule 1: llmWikiDir is <wiki>; the notes directory is <ws>{SEP}report{SEP}write-note'),
    ('rule 1 incorrect: no llmWikiDir', '', [], [], 2,
     '[FAIL] rule 1: config.yaml has no llmWikiDir - the skill writes into the shared LLM wiki: '
     'set llmWikiDir in config.local.yaml to that vault, and run gen_config.py'),
    ('rule 2 correct: the note is in write-note', WIKI, ['wiki/write-note/pr-fix_0709.md'], ['--notes', 'pr-fix_0709'], 0,
     '[PASS] rule 2: pr-fix_0709 is write-note/pr-fix_0709.md'),
    ('rule 2 correct: the note is in a different directory', WIKI, ['wiki/reports/pr-fix_0709.md'], ['--notes', 'pr-fix_0709'], 0,
     '[PASS] rule 2: pr-fix_0709 is reports/pr-fix_0709.md'),
    ('rule 2 correct: the note is in the noteDir, out of the wiki', NOTE_DIR,
     ['report/write-note/pr-fix_0709.md', 'wiki/reports/pr-fix_0709.md'], ['--notes', 'pr-fix_0709'], 0,
     '[PASS] rule 2: pr-fix_0709 is <ws>/report/write-note/pr-fix_0709.md'),
    ('rule 2 correct: with noteDir, the note is in the wiki', NOTE_DIR, ['wiki/reports/pr-fix_0709.md'], ['--notes', 'pr-fix_0709'], 0,
     '[PASS] rule 2: pr-fix_0709 is reports/pr-fix_0709.md'),
    ('rule 2 incorrect: no such note', WIKI, [], ['--notes', 'pr-fix_0709'], 2,
     '[FAIL] rule 2: pr-fix_0709 - no file pr-fix_0709.md is in the LLM wiki: give the name of a note that is there'),
    ('rule 2 incorrect: two notes have the name', WIKI, ['wiki/a/pr-fix_0709.md', 'wiki/b/pr-fix_0709.md'], ['--notes', 'pr-fix_0709'], 2,
     '[FAIL] rule 2: pr-fix_0709 - 2 files have this name: a/pr-fix_0709.md, b/pr-fix_0709.md: give the path of one of them'),
    ('rule 3 correct: no tags: line', WIKI, [], [], 0, '[PASS] rule 3: the prompt has no tags: line'),
    ('rule 3 incorrect: a tags: line', WIKI, [], ['--tags'], 0,
     '[WARN] rule 3: the prompt has a tags: line - the skill does not support tags, and it does not write them: the run continues'),
]

failed = 0
for name, config, notes, args, code, line in CASES:
    rc, lines = run(config, notes, args)
    ok = rc == code and line in lines
    print(f'[{"PASS" if ok else "FAIL"}] {name}')
    if not ok:
        failed += 1
        print(f'    exit {rc}, expected {code}')
        for ln in lines:
            print(f'    {ln}')
print(f'{len(CASES) - failed} of {len(CASES)} cases passed')
sys.exit(1 if failed else 0)
