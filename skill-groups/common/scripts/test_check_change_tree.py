#!/usr/bin/env python3
"""Test check_change_tree.py against the correct and incorrect examples of check_change_tree.md.

Each case makes a small workspace in a new temporary directory: a config.yaml, a skill c4 whose
README.md has the change tree of the case, and the files that the tree gives. It runs
check_change_tree.py with --files and, for rule 5, --message, and compares the lines that the
script gives with the lines that the case expects. The cases of rule 6 make a git repository of
the workspace, stage a change, and run the script with no --files, as the commit-msg hook does.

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


def run(tree, files, message=None, fenced=True, extra=None, config=CONFIG):
    d = Path(tempfile.mkdtemp())
    for p in FILES:
        (d / p).parent.mkdir(parents=True, exist_ok=True)
        (d / p).write_text('x\n', encoding='utf-8')
    (d / 'skill-groups/common/skills/c4/README.md').write_text(readme(tree, fenced), encoding='utf-8')
    for p, t in (extra or {}).items():
        (d / p).parent.mkdir(parents=True, exist_ok=True)
        (d / p).write_text(t, encoding='utf-8')
    (d / 'config.yaml').write_text(config, encoding='utf-8')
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
    (4, 'exception: a skill group with no path, such as an empty external:', PAIR, ['c4/SKILL.md', 'c4/SKILL-tw.md'], None,
     ['verdict: PASS - 1 change tree(s), 0 failure(s), 0 warning(s)'], 0, {'config': CONFIG + '  external:\n'}),
    (5, 'correct', PAIR, ['c4/SKILL.md'],
     'task 1: x\n\nNo change: c4/SKILL-tw.md - the change in SKILL.md is the correction of one letter in an English word\n',
     ['verdict: PASS - 1 change tree(s), 0 failure(s), 0 warning(s)'], 0, {}),
    (5, 'incorrect: no cause', PAIR, ['c4/SKILL.md'], 'task 1: x\n\nNo change: c4/SKILL-tw.md\n',
     ['[FAIL] rule 5: commit message L3 - "No change: c4/SKILL-tw.md" has no cause: add " - <cause>"', WARN1], 1, {}),
    (5, 'incorrect: not a file of rule 1', PAIR, ['c4/SKILL.md', 'c4/SKILL-tw.md'], 'task 1: x\n\nNo change: c4/SKILL-tw.md - one word\n',
     ['[FAIL] rule 5: commit message L3 - c4/SKILL-tw.md is not a file that rule 1 gives for this commit: remove the line'], 1, {}),
    (6, 'exception: the tree of a skill that the commit does not change', 'c4/SKILL.md\n└─⇄ the model file', ['wip/SKILL.md'], None,
     ['verdict: PASS - 1 change tree(s), 0 failure(s), 0 warning(s)'], 0, {}),
]

W = 'skill-groups/common/skills/wip'
WIP_OK = readme('wip/SKILL.md\n└─⇄ wip/SKILL-tw.md')
WIP_BAD = readme('wip/SKILL.md\n└─⇄ wip/README-tw.md')


def git(d, *a):
    subprocess.run(['git', '-C', str(d), *a], capture_output=True, check=True)


def run_staged(tree, change):
    """Rule 6: a git repository of the workspace, with the files of run() and a skill wip, committed.
    change(d) writes and stages in it; then the script reads the staged files, with no --files."""
    d = Path(tempfile.mkdtemp())
    for p in FILES + [f'{W}/SKILL.md', f'{W}/SKILL-tw.md']:
        (d / p).parent.mkdir(parents=True, exist_ok=True)
        (d / p).write_text('x\n', encoding='utf-8')
    (d / 'skill-groups/common/skills/c4/README.md').write_text(readme(tree), encoding='utf-8')
    (d / 'config.yaml').write_text(CONFIG, encoding='utf-8')
    git(d, 'init', '-q')
    git(d, 'add', '-A')
    git(d, '-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-q', '-m', 'base')
    change(d)
    r = subprocess.run([PY, str(SCRIPT), '--root', str(d)], capture_output=True, text=True, encoding='utf-8')
    shutil.rmtree(d, ignore_errors=True)
    return r.returncode, r.stdout + r.stderr


def wr(d, path, text, stage=False):
    (d / path).parent.mkdir(parents=True, exist_ok=True)
    (d / path).write_text(text, encoding='utf-8')
    if stage:
        git(d, 'add', path)


C4 = 'skill-groups/common/skills/c4'
RSDC = 'skill-groups/common/scripts/check_rsdc.py'
staged_cases = [
    ('correct: a README of a different skill that is not staged, and not complete', PAIR,
     lambda d: (wr(d, f'{W}/README.md', WIP_BAD), wr(d, f'{C4}/SKILL.md', 'y\n', True), wr(d, f'{C4}/SKILL-tw.md', 'y\n', True)),
     ['verdict: PASS - 1 change tree(s), 0 failure(s), 0 warning(s)'], 0),
    ('correct: the working tree changes a committed README, and the index does not', PAIR,
     lambda d: (wr(d, f'{W}/README.md', WIP_OK, True), git(d, '-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-q', '-m', 'wip'),
                wr(d, f'{W}/README.md', WIP_BAD), wr(d, f'{C4}/SKILL.md', 'y\n', True), wr(d, f'{C4}/SKILL-tw.md', 'y\n', True)),
     ['verdict: PASS - 2 change tree(s), 0 failure(s), 0 warning(s)'], 0),
    ('incorrect: a staged README gives a file that is only in the working tree', PAIR,
     lambda d: (wr(d, f'{W}/README-tw.md', 'x\n'), wr(d, f'{W}/README.md', WIP_BAD, True)),
     ['[FAIL] rule 3: wip/README.md L7 - wip/README-tw.md is not in the repository: write its new path, or remove the line'], 1),
    ('incorrect: the commit removes a file that the tree of a different skill gives', 'c4/SKILL.md\n└─⇄ common/scripts/check_rsdc.py',
     lambda d: git(d, 'rm', '-q', RSDC),
     ['[FAIL] rule 3: c4/README.md L7 - common/scripts/check_rsdc.py is not in the repository: write its new path, or remove the line'], 1),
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
for name, tree, change, want, exit_code in staged_cases:
    code, out = run_staged(tree, change)
    lines = out.split('\n')
    ok = code == exit_code and all(any(l.startswith(w) for l in lines) for w in want)
    print(f'{"[PASS]" if ok else "[FAIL]"} rule 6 {name}')
    if not ok:
        bad += 1
        print('\n'.join('     ' + l for l in lines if l))
cases += staged_cases
print(f'{len(cases) - bad} of {len(cases)} cases passed')
sys.exit(1 if bad else 0)
