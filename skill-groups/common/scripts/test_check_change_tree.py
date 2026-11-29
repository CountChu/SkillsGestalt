#!/usr/bin/env python3
"""Test check_change_tree.py against the correct and incorrect examples of check_change_tree.md.

Each case makes a small workspace in a new temporary directory: a config.yaml, a skill c4 whose
README.md has the change tree of the case, and the files that the tree gives. It runs
check_change_tree.py with --files and, for rule 5, --message, and compares the lines that the
script gives with the lines that the case expects.

Run it after a change to check_change_tree.py or check_change_tree.md:

  python3 test_check_change_tree.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'check_change_tree.py'
PY = sys.executable

FILES = [
    'skill-groups/common/skills/c4/SKILL.md',
    'skill-groups/common/skills/c4/SKILL-tw.md',
    'skill-groups/common/skills/c4/README-tw.md',
    'skill-groups/common/skills/c4/scripts/review_server.js',
    'skill-groups/common/scripts/check_rsdc.py',
]
CONFIG = 'skillGroups:\n  common: skill-groups/common\n'


def readme(tree, fenced=True):
    """The README.md of c4: its first branch line is L7."""
    body = f'```text\n{tree}\n```' if fenced else tree
    return f'# c4\n\n# When the Skill Is Changed\n\n{body}\n'


def run(tree, files, message=None, fenced=True, extra=None):
    d = Path(tempfile.mkdtemp())
    for p in FILES:
        (d / p).parent.mkdir(parents=True, exist_ok=True)
        (d / p).write_text('x\n', encoding='utf-8')
    (d / 'skill-groups/common/skills/c4/README.md').write_text(readme(tree, fenced), encoding='utf-8')
    for p, t in (extra or {}).items():
        (d / p).parent.mkdir(parents=True, exist_ok=True)
        (d / p).write_text(t, encoding='utf-8')
    (d / 'config.yaml').write_text(CONFIG, encoding='utf-8')
    args = [PY, str(SCRIPT), '--root', str(d), '--files', *['skill-groups/common/skills/' + f for f in files]]
    if message is not None:
        (d / 'MSG').write_text(message, encoding='utf-8')
        args += ['--message', str(d / 'MSG')]
    r = subprocess.run(args, capture_output=True, text=True, encoding='utf-8')
    shutil.rmtree(d)
    return r.returncode, r.stdout + r.stderr


PAIR = 'c4/SKILL.md\n└─⇄ c4/SKILL-tw.md'
WARN1 = ('[WARN] rule 1: c4/README.md L7 - c4/SKILL.md changed, c4/SKILL-tw.md did not: change it, '
         'or add "No change: c4/SKILL-tw.md - <cause>" to the commit message')
BROKEN = {'skill-groups/archived/skills/old/README.md': readme('old/SKILL.md\n└─⇄ the model file')}

cases = [
    # rule, name, tree, changed files, message, expected lines, exit code, keyword arguments
    (1, 'correct', PAIR, ['c4/SKILL.md', 'c4/SKILL-tw.md'], None, ['verdict: PASS - 1 change tree(s), 0 failure(s), 0 warning(s)'], 0, {}),
    (1, 'incorrect', PAIR, ['c4/SKILL.md'], None, [WARN1, 'verdict: WARN - 1 change tree(s), 0 failure(s), 1 warning(s)'], 0, {}),
    (1, 'exception: a ─▶ line', 'c4/SKILL.md\n└─▶ c4/SKILL-tw.md', ['c4/SKILL.md'], None, ['verdict: PASS'], 0, {}),
    (1, 'exception: a text root', 'outputs already written\n└─⇄ c4/SKILL-tw.md', ['c4/SKILL.md'], None, ['verdict: PASS'], 0, {}),
    (1, 'exception: a ⇄ line below a ⇄ line', 'c4/SKILL.md\n└─⇄ c4/SKILL-tw.md\n   └─⇄ c4/README-tw.md', ['c4/SKILL-tw.md'],
     None, ['[WARN] rule 1: c4/README.md L8 - c4/SKILL-tw.md changed, c4/README-tw.md did not'], 0, {}),
    (2, 'correct', 'c4/SKILL.md\n└─⇄ c4/README.md and README-tw.md', ['c4/SKILL.md', 'c4/README.md', 'c4/README-tw.md'], None,
     ['verdict: PASS'], 0, {}),
    (2, 'correct: a note in parentheses', 'c4/SKILL.md\n└─⇄ c4/scripts/review_server.js (Node.js)', ['c4/SKILL.md', 'c4/scripts/review_server.js'],
     None, ['verdict: PASS'], 0, {}),
    (2, 'incorrect', 'c4/SKILL.md\n└─⇄ the model file', ['c4/SKILL.md'], None,
     ['[FAIL] rule 2: c4/README.md L7 - "the model file" is not a path: write the path, or make the line a note with no arrow'], 1, {}),
    (3, 'correct', 'c4/SKILL.md\n└─⇄ common/scripts/check_rsdc.py', ['c4/SKILL.md'], None,
     ['[WARN] rule 1: c4/README.md L7 - c4/SKILL.md changed, common/scripts/check_rsdc.py did not'], 0, {}),
    (3, 'incorrect', 'c4/SKILL.md\n└─⇄ common/skills/del-tags/SKILL.md', ['c4/SKILL.md'], None,
     ['[FAIL] rule 3: c4/README.md L7 - common/skills/del-tags/SKILL.md is not in the repository: write its new path, or remove the line'], 1, {}),
    (3, 'exception: a skill group that is not in skillGroups', PAIR, ['c4/SKILL.md', 'c4/SKILL-tw.md'], None,
     ['verdict: PASS - 1 change tree(s)'], 0, {'extra': BROKEN}),
    (4, 'correct', PAIR, ['c4/SKILL.md', 'c4/SKILL-tw.md'], None, ['verdict: PASS - 1 change tree(s)'], 0, {}),
    (4, 'correct: a root with a note in parentheses', 'c4/SKILL.md (the instructions)\n└─⇄ c4/SKILL-tw.md', ['c4/SKILL.md', 'c4/SKILL-tw.md'],
     None, ['verdict: PASS - 1 change tree(s), 0 failure(s), 0 warning(s)'], 0, {}),
    (4, 'incorrect: a root with a note, and only one side changed', 'c4/SKILL.md (the instructions)\n└─⇄ c4/SKILL-tw.md', ['c4/SKILL.md'],
     None, [WARN1], 0, {}),
    (4, 'incorrect: no fenced block', PAIR, ['c4/SKILL.md'], None, ['verdict: PASS - 0 change tree(s)'], 0, {'fenced': False}),
    (5, 'correct', PAIR, ['c4/SKILL.md'],
     'task 1: x\n\nNo change: c4/SKILL-tw.md - the change in SKILL.md is the correction of one letter in an English word\n',
     ['verdict: PASS - 1 change tree(s), 0 failure(s), 0 warning(s)'], 0, {}),
    (5, 'incorrect: no cause', PAIR, ['c4/SKILL.md'], 'task 1: x\n\nNo change: c4/SKILL-tw.md\n',
     ['[FAIL] rule 5: commit message L3 - "No change: c4/SKILL-tw.md" has no cause: add " - <cause>"', WARN1], 1, {}),
    (5, 'incorrect: not a file of rule 1', PAIR, ['c4/SKILL.md', 'c4/SKILL-tw.md'], 'task 1: x\n\nNo change: c4/SKILL-tw.md - one word\n',
     ['[FAIL] rule 5: commit message L3 - c4/SKILL-tw.md is not a file that rule 1 gives for this commit: remove the line'], 1, {}),
]

bad = 0
for rule, name, tree, files, message, want, exit_code, kw in cases:
    code, out = run(tree, files, message, **kw)
    lines = out.split('\n')
    ok = code == exit_code and all(any(l.startswith(w) for l in lines) for w in want)
    print(f'{"[PASS]" if ok else "[FAIL]"} rule {rule} {name}')
    if not ok:
        bad += 1
        print('\n'.join('     ' + l for l in lines if l))
print(f'{len(cases) - bad} of {len(cases)} cases passed')
sys.exit(1 if bad else 0)
