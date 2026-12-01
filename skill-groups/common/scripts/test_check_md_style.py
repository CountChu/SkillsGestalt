#!/usr/bin/env python3
"""Test check_md_style.py against the correct and incorrect examples of md-style.md.

Each case writes its Markdown files into a new temporary directory, runs check_md_style.py on them there,
and compares the exit status and the lines with the case. It removes the directory after the case.

  python3 test_check_md_style.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'check_md_style.py'
RAW = '# Notes\n\n**Bold heading line**\n\nA paste of an export.\n'


def run(files, args=None):
    d = Path(tempfile.mkdtemp()).resolve()
    try:
        for name, text in files.items():
            (d / name).parent.mkdir(parents=True, exist_ok=True)
            (d / name).write_text(text, encoding='utf-8')
        r = subprocess.run([sys.executable, str(SCRIPT), *(args or list(files))], cwd=d, capture_output=True, text=True)
        return r.returncode, r.stdout.splitlines()
    finally:
        shutil.rmtree(d)


CASES = [
    ('rule 1 correct: one sentence on each line', {'a.md': '# A\n\nOne sentence.\nTwo sentences.\n'}, 0, 'verdict: PASS'),
    ('rule 1 incorrect: two sentences on a line', {'a.md': '# A\n\nOne sentence. Two sentences.\n'}, 1,
     '[FAIL] rule 1: a.md - reformat_md.py --mode clean changes the lines 3'),
    ('rule 2 incorrect: a * bullet', {'a.md': '# A\n\n* item\n'}, 1,
     '[FAIL] rule 2: a.md:3 - an unordered list item starts with *: write - in its place'),
    ('rule 2 correct: a * in a fenced block', {'a.md': '# A\n\n```\n* item\n```\n'}, 0, 'verdict: PASS'),
    ('rule 3 incorrect: ** around a heading', {'a.md': '# A\n\n## **Part**\n'}, 1,
     '[FAIL] rule 3: a.md:3 - a heading has ** around its text or an escaped number'),
    ('rule 3 incorrect: an escaped number in a heading', {'a.md': '# A\n\n## 1\\. Part\n'}, 1,
     '[FAIL] rule 3: a.md:3 - a heading has ** around its text or an escaped number'),
    ('rule 4 correct: a number at the end of a clause of a written file', {'a.md': '# A\n\nRun step 3\n'}, 0, 'verdict: PASS'),
    ('rule 5 incorrect: an escape that is not necessary', {'a.md': '# A\n\nA \\- B.\n'}, 0,
     '[WARN] rule 5: a.md:3 - a backslash escapes a character that needs no escape'),
    ('rule 5 correct: an escape in inline code', {'a.md': '# A\n\nWrite `\\-` here.\n'}, 0, 'verdict: PASS'),
    ('rule 6 incorrect: a directory tree outside a fenced block', {'a.md': '# A\n\nsrc/\n├── a.py\n'}, 0,
     '[WARN] rule 6: a.md:3 - a directory tree or a different preformatted block is not in a fenced code block'),
    ('rule 7 correct: a twin line for line', {'a.md': '# A\n\nOne.\nTwo.\n', 'a-tw.md': '# A\n\n一。\n二。\n'}, 0, 'verdict: PASS'),
    ('rule 7 incorrect: a twin that merged two sentences', {'a.md': '# A\n\nOne.\nTwo.\n', 'a-tw.md': '# A\n\n一、二。\n'}, 1,
     '[FAIL] rule 7: a.md and a-tw.md - the twin does not keep the sentences of its English file one for one'),
    ('--skip correct: a file in an archive directory is not examined',
     {'arc/old/a.md': '# A\n\nOne sentence. Two sentences.\n', 'b.md': '# B\n\nOne.\n'}, 0,
     'verdict: PASS - 1 file(s)', ['arc/old/a.md', 'b.md', '--skip', 'arc/']),
    ('--skip incorrect: a file outside the archive directory is examined',
     {'arc/a.md': '# A\n\nOne.\n', 'b.md': '# B\n\nOne sentence. Two sentences.\n'}, 1,
     '[FAIL] rule 1: b.md - reformat_md.py --mode clean changes the lines 3', ['arc/a.md', 'b.md', '--skip', 'arc']),
]

failed = 0
for name, files, code, line, *args in CASES:
    rc, lines = run(files, *args)
    ok = rc == code and any(ln.startswith(line) for ln in lines)
    print(f'[{"PASS" if ok else "FAIL"}] {name}')
    if not ok:
        failed += 1
        print(f'    exit {rc}, expected {code}')
        for ln in lines:
            print(f'    {ln}')
print(f'{len(CASES) - failed} of {len(CASES)} cases passed')
sys.exit(1 if failed else 0)
