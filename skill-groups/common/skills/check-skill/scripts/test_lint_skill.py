#!/usr/bin/env python3
"""Test lint_skill.py against the correct and incorrect examples of lint_skill.md.

Each case makes a small workspace in a new temporary directory: a config.yaml and a skill demo,
with a SKILL.md, a README.md and a script that pass each rule. The case changes one file as its
example tells, runs lint_skill.py, and compares the lines that the script gives with the lines that
the case expects.

Run it after a change to lint_skill.py, lint_skill.md or scan_skill.py, whose functions it uses:

  python3 test_lint_skill.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'lint_skill.py'
PY = sys.executable
S = 'skill-groups/common/skills/demo'

SKILL = '''---
name: demo
description: A skill of the lint test.
---

# demo

# CONFIGURATION

- **Working Dir** — the Checkpoint Dir, `checkpoints\\demo\\{yymmdd}.{N}\\`.

# Workflow

## Step 0 - Warmup

- Read the prompt.
- Save `step_0.yaml`.

## Step 1 - Do It

- Read the output of Step 0.
- Write `out.txt` into the Working Dir.
- Update the run record with the step saver, `save_step.py`.
'''
README = '''# demo

## Files Each Step Uses

```
Step 0 - Warmup
  writes  the step file: step_0.yaml

Step 1 - Do It
  writes  out.txt
```
'''
SCRIPT_OK = '''import shutil, tempfile
from pathlib import Path


def root():
    for d in [Path.cwd(), *Path.cwd().parents]:
        if (d / 'config.yaml').is_file():
            return d


def work(temp):
    path = tempfile.mkdtemp(prefix='demo-', dir=temp)
    try:
        return path
    finally:
        shutil.rmtree(path)
'''


def setup():
    d = Path(tempfile.mkdtemp()).resolve()
    (d / 'config.yaml').write_text('skillGroups:\n  common: skill-groups/common\n', encoding='utf-8')
    s = d / S
    (s / 'scripts').mkdir(parents=True)
    (s / 'SKILL.md').write_text(SKILL, encoding='utf-8')
    (s / 'README.md').write_text(README, encoding='utf-8')
    (s / 'scripts/run.py').write_text(SCRIPT_OK, encoding='utf-8')
    return d, s


def run(d, *args):
    r = subprocess.run([PY, str(SCRIPT), *args, '--root', str(d)], cwd=d, capture_output=True, text=True, encoding='utf-8')
    return r.returncode, r.stdout + r.stderr


def edit(path, old, new):
    t = path.read_text(encoding='utf-8')
    assert old in t, old
    path.write_text(t.replace(old, new, 1), encoding='utf-8')


results = []


def case(name, change, code_want, text, absent=None):
    d, s = setup()
    if change:
        change(s)
    code, out = run(d, 'demo')
    ok = code == code_want and text in out and (absent is None or absent not in out)
    results.append((name, ok, out))
    shutil.rmtree(d)


case('correct: the fixture passes each rule', None, 0, 'verdict: PASS - 1 skill(s), 0 failure(s), 0 warning(s)', absent='[FAIL]')

d, s = setup()
code, out = run(d, 'dem')
results.append(('rule 1 incorrect: a name that is not a skill', code == 1 and
                '[FAIL] rule 1: dem - no skill group of skillGroups has this skill: give the name of a skill, or the path of its directory' in out, out))
code, out = run(d, str(s))
results.append(('rule 1 correct: the path of the directory of a skill', code == 0 and '[PASS] rule 1: demo' in out, out))
(d / 'config.yaml').write_text('skillGroups:\n  common: skill-groups/common\n  external: skill-groups/external\n', encoding='utf-8')
(d / 'skill-groups/external/skills/other').mkdir(parents=True)
(d / 'skill-groups/external/skills/other/SKILL.md').write_text('# other\n', encoding='utf-8')
code, out = run(d, '--all')
results.append(('rule 1: --all examines each skill of the skill groups, but not external', code == 0 and '1 skill(s)' in out and 'other' not in out, out))
code, out = run(d, 'other')
results.append(('rule 1: a named skill of external is examined', code == 1 and 'rule 8: skill-groups/external/skills/other - the skill has no README.md' in out, out))
shutil.rmtree(d)

case('rule 2 incorrect: two Working Dirs',
     lambda s: edit(s / 'SKILL.md', '`checkpoints\\demo\\{yymmdd}.{N}\\`.\n', '`checkpoints\\demo\\{yymmdd}.{N}\\`.\n- **Temp Dir** — `temp\\demo\\`.\n'),
     1, f'[FAIL] rule 2: {S}/SKILL.md:11 - CONFIGURATION declares 2 Working Dirs: keep one, and name the other directory a different term')
case('rule 2 correct: no Working Dir', lambda s: edit(s / 'SKILL.md', '- **Working Dir** — the Checkpoint Dir, `checkpoints\\demo\\{yymmdd}.{N}\\`.\n', ''),
     0, '[PASS] rule 2: demo')

case('rule 3 incorrect: mkdtemp without dir=', lambda s: edit(s / 'scripts/run.py',
     "    path = tempfile.mkdtemp(prefix='demo-', dir=temp)\n    try:\n        return path\n    finally:\n        shutil.rmtree(path)\n",
     "    return tempfile.mkdtemp(prefix='demo-')\n"),
     1, f'[FAIL] rule 3: {S}/scripts/run.py:12 - a directory in the system temporary directory: write into the Working Dir of the run, '
        'or into temp/<script>-<name>/ of the workspace')
case('rule 3 exception: a test script', lambda s: (s / 'scripts/test_run.py').write_text('import tempfile\nd = tempfile.mkdtemp()\n', encoding='utf-8'),
     0, '[PASS] rule 3: demo')
case('rule 3 exception: a comment', lambda s: edit(s / 'scripts/run.py', 'def work(temp):', '# never tempfile.gettempdir()\ndef work(temp):'),
     0, '[PASS] rule 3: demo')

case('rule 3 exception: an isolated directory that the function removes', lambda s: edit(s / 'scripts/run.py', 'def work(temp):',
     'def isolated():\n    path = tempfile.mkdtemp()\n    try:\n        yield path\n    finally:\n        shutil.rmtree(path)\n\n\ndef work(temp):'),
     0, '[PASS] rule 3: demo')
case('rule 4 exception: a test script', lambda s: (s / 'scripts/test_run.py').write_text("x = 'Path(__file__).resolve().parents config.yaml'\n", encoding='utf-8'),
     0, '[PASS] rule 4: demo')
case('rule 4 incorrect: the root from __file__', lambda s: edit(s / 'scripts/run.py', '[Path.cwd(), *Path.cwd().parents]', 'Path(__file__).resolve().parents'),
     1, f'[FAIL] rule 4: {S}/scripts/run.py:6 - the script finds the workspace root from its own file: '
        'go up from the current directory to the config.yaml that has skillGroups')
case('rule 4 exception: __file__ for a file of the skill', lambda s: edit(s / 'scripts/run.py', 'def work(temp):', "HERE = Path(__file__).parent / 'x.txt'\ndef work(temp):"),
     0, '[PASS] rule 4: demo')

case('rule 5 incorrect: no finally', lambda s: edit(s / 'scripts/run.py', '    try:\n        return path\n    finally:\n        shutil.rmtree(path)\n', '    return path\n'),
     1, f'[FAIL] rule 5: {S}/scripts/run.py:12 - the script makes a temporary directory and does not remove it: '
        'remove it in a finally block, or with atexit.register')
case('rule 5 correct: atexit', lambda s: edit(s / 'scripts/run.py', '    try:\n        return path\n    finally:\n        shutil.rmtree(path)\n',
                                                 '    import atexit\n    atexit.register(shutil.rmtree, path)\n    return path\n'),
     0, '[PASS] rule 5: demo')

case('rule 6 incorrect: a literal report path', lambda s: edit(s / 'SKILL.md', '- Read the prompt.', '- Write the report to report/demo/x.md.'),
     1, f'[FAIL] rule 6: {S}/SKILL.md:16 - a literal report path report/demo: write {{reportDir}}, which "Step 0" resolves')
case('rule 6 exception: a code block', lambda s: edit(s / 'SKILL.md', '- Read the prompt.', '- Read the prompt.\n\n```\nreport/demo/x.md\n```\n'),
     0, '[PASS] rule 6: demo')

case('rule 7 incorrect: a scratchpad', lambda s: edit(s / 'SKILL.md', '- Read the prompt.', '- Write the draft into your scratchpad.'),
     1, f'[FAIL] rule 7: {S}/SKILL.md:16 - the scratchpad of an agent: write into the Working Dir of the run')

case('rule 8 incorrect: SKILL-tw.md with no README-tw.md', lambda s: (s / 'SKILL-tw.md').write_text('# demo\n', encoding='utf-8'),
     1, f'[FAIL] rule 8: {S} - SKILL-tw.md has no README-tw.md beside it: write the twin of README.md through the chinese skill')
case('rule 8 incorrect: no README.md', lambda s: (s / 'README.md').unlink(),
     1, f'[FAIL] rule 8: {S} - the skill has no README.md: write one from README-tmp.md')
case('rule 8 incorrect: SKILL.md links to README.md', lambda s: edit(s / 'SKILL.md', '- Read the prompt.', '- Read [README.md](README.md).'),
     1, f'[FAIL] rule 8: {S}/SKILL.md:16 - SKILL.md links to README.md: remove the link, because a run must not read README.md')
case('rule 8 correct: the twin pair', lambda s: ((s / 'SKILL-tw.md').write_text('# demo\n', encoding='utf-8'),
                                                  (s / 'README-tw.md').write_text('# demo\n', encoding='utf-8')),
     0, '[PASS] rule 8: demo')

case('rule 9 incorrect: Step 0 names Step 1', lambda s: edit(s / 'SKILL.md', '- Read the prompt.', '- Read the output of Step 1.'),
     0, f'[WARN] rule 9: {S}/SKILL.md:16 - Step 0 names "Step 1", a later step: when it uses an output of that step, move the work; '
        'when it only tells the flow, keep it; a step of a different skill or document goes between quotation marks, as "Step 5"')
case('rule 9 exception: a step of a different skill in quotation marks',
     lambda s: edit(s / 'SKILL.md', '- Read the prompt.', '- Export the views as "Step 1" of **c4/SKILL.md** tells.'),
     0, '[PASS] rule 9: demo')
case('rule 9 exception: a step number that this skill does not have',
     lambda s: edit(s / 'SKILL.md', '- Read the prompt.', '- Export the views as Step 5 of **c4/SKILL.md** tells.'),
     0, '[PASS] rule 9: demo')

case('rule 10 incorrect: import anthropic', lambda s: edit(s / 'scripts/run.py', 'import shutil, tempfile', 'import anthropic\nimport shutil, tempfile'),
     1, f'[FAIL] rule 10: {S}/scripts/run.py:1 - the script imports anthropic: a program of a skill does not call an LLM; give that work to a step of the agent')
case('rule 10 exception: a docstring', lambda s: edit(s / 'scripts/run.py', 'import shutil, tempfile', '"""\nimport openai\n"""\nimport shutil, tempfile'),
     0, '[PASS] rule 10: demo')

case('rule 11 incorrect: AskUserQuestion', lambda s: edit(s / 'SKILL.md', '- Read the prompt.', '- Use AskUserQuestion to ask for the file.'),
     1, f'[FAIL] rule 11: {S}/SKILL.md:16 - AskUserQuestion is a tool of one agent: write the action, for example "ask the user"')

GATE = '- Ask the user whether to commit the file.\n- On a yes:\n  - `git commit -m "x" -- out.txt`.\n- On a no, commit nothing.\n'
case('rule 12 incorrect: a commit with no gate', lambda s: edit(s / 'SKILL.md', '- Write `out.txt` into the Working Dir.\n',
                                                                 '- Write `out.txt` into the Working Dir.\n- Commit it with `git commit -m "x" -- out.txt`.\n'),
     1, f'[FAIL] rule 12: {S}/SKILL.md:23 - Step 1 commits with no gate before it: add "- Ask the user whether to commit, ..." '
        'and "- On a yes:" above the commit, and "- On a no, commit nothing."')
case('rule 12 correct: a gate above the commit', lambda s: edit(s / 'SKILL.md', '- Write `out.txt` into the Working Dir.\n',
                                                                 '- Write `out.txt` into the Working Dir.\n' + GATE + '- Never `git commit -a`.\n'),
     0, '[PASS] rule 12: demo')

case('rule 12 exception: a line with never above the gate', lambda s: edit(s / 'SKILL.md', '- Write `out.txt` into the Working Dir.\n',
                                                 '- Write `out.txt` into the Working Dir.\n- Never `git commit --amend`.\n' + GATE),
     0, '[PASS] rule 12: demo')

case('rule 13 incorrect: a file that the tree does not give', lambda s: edit(s / 'README.md', '  writes  out.txt\n', '  writes  the result\n'),
     0, f'[WARN] rule 13: {S}/SKILL.md:22 - Step 1 writes out.txt, and the Files Each Step Uses of README.md does not give it for that step: '
        'add it to the tree, or correct the step')
case('rule 13 exception: {K} in the step and K in the tree', lambda s: (
     edit(s / 'SKILL.md', '- Write `out.txt` into the Working Dir.', '- Write `out-{K}.txt` into the Working Dir.'),
     edit(s / 'README.md', '  writes  out.txt\n', '  writes  out-K.txt\n')),
     0, '[PASS] rule 13: demo')
case('rule 13 exception: no tree', lambda s: (s / 'README.md').write_text('# demo\n', encoding='utf-8'),
     0, '[PASS] rule 13: demo')

MUST = '# MUST FOLLOW\n\n- The step saver gets the Run Number and writes the run record, as [save_step.md](x) tells.\n'
SAVER = '- Get the Run Number and update the run record with the step saver, `save_step.py`.\n'
MUST = MUST + SAVER
case('rule 14 correct: only the Obey line', lambda s: edit(s / 'SKILL.md', '# Workflow\n', MUST + '\n# Workflow\n'), 0, '[PASS] rule 14: demo')
case('rule 14 incorrect: a restatement after the Obey line',
     lambda s: edit(s / 'SKILL.md', '# Workflow\n', MUST + '- A run that stops before Step 1 ends writes `result: stopped` and `stopped_at`.\n\n# Workflow\n'),
     1, f'[FAIL] rule 14: {S}/SKILL.md:16 - MUST FOLLOW restates save_step.md (`result: stopped`): remove it, because the line of the step saver gives it')
case('rule 14 incorrect: a copy of the time of each step',
     lambda s: edit(s / 'SKILL.md', '# Workflow\n', MUST + '- Read `time.begin` from the clock.\n\n# Workflow\n'),
     1, f'[FAIL] rule 14: {S}/SKILL.md:16 - MUST FOLLOW restates save_step.md (`time.begin`): remove it, because the line of the step saver gives it')
case('rule 15 correct: a step runs the step saver', lambda s: None, 0, '[PASS] rule 15: demo')
case('rule 15 exception: a SKILL.md with no Workflow', lambda s: edit(s / 'SKILL.md', '# Workflow\n', '# Steps\n'), 0, '[PASS] rule 15: demo')
case('rule 15 incorrect: no step of the Workflow runs the step saver',
     lambda s: (edit(s / 'SKILL.md', '- Update the run record with the step saver, `save_step.py`.\n', ''),
                edit(s / 'SKILL.md', '# Workflow\n', MUST + '\n# Workflow\n')),
     1, f'[FAIL] rule 15: {S}/SKILL.md - no step of the Workflow runs the step saver, save_step.py: get the Run Number with it in "Step 0", and update the run record with it in each step')
case('rule 14 exception: a step that writes the words', lambda s: (edit(s / 'SKILL.md', '# Workflow\n', MUST + '\n# Workflow\n'),
                                                                   edit(s / 'SKILL.md', '- Read the prompt.', '- On a no, write `result: stopped`.')),
     0, '[PASS] rule 14: demo')

W16 = "the script writes a text file with no newline=: give newline='\\n', or Windows writes CRLF"
case('rule 16 incorrect: write_text with no newline=', lambda s: edit(s / 'scripts/run.py', '        shutil.rmtree(path)\n',
     "        shutil.rmtree(path)\n\n\ndef save(p):\n    p.write_text('x', encoding='utf-8')\n"),
     0, f'[WARN] rule 16: {S}/scripts/run.py:20 - {W16}')
case('rule 16 incorrect: open in mode a, on two lines', lambda s: edit(s / 'scripts/run.py', '        shutil.rmtree(path)\n',
     "        shutil.rmtree(path)\n\n\ndef log(p):\n    with open(p, 'a',\n              encoding='utf-8') as f:\n        f.write('x')\n"),
     0, f'[WARN] rule 16: {S}/scripts/run.py:20 - {W16}')
case('rule 16 correct: newline=', lambda s: edit(s / 'scripts/run.py', '        shutil.rmtree(path)\n',
     "        shutil.rmtree(path)\n\n\ndef save(p):\n    p.write_text('x', encoding='utf-8', newline='\\n')\n"),
     0, '[PASS] rule 16: demo')
case('rule 16 exception: a binary mode, a method of the script and a test script', lambda s: (
     edit(s / 'scripts/run.py', '        shutil.rmtree(path)\n',
          "        shutil.rmtree(path)\n\n\nclass Out:\n    def save(self, p):\n        self.write_text(p, 'x')\n"
          "        with open(p, 'wb') as f:\n            f.write(b'x')\n"),
     (s / 'scripts/test_run.py').write_text("from pathlib import Path\nPath('a').write_text('x')\n", encoding='utf-8')),
     0, '[PASS] rule 16: demo')

F17 = 'put a value that has ": " or " #" between quotation marks, and close each quotation mark'
case('rule 17 incorrect: an unquoted description with ": "',
     lambda s: edit(s / 'SKILL.md', 'description: A skill of the lint test.', 'description: It reads the workspace: It makes a bundle.'),
     1, f'[FAIL] rule 17: {S}/SKILL.md:3 - the frontmatter is not YAML (mapping values are not allowed here): {F17}')
case('rule 17 incorrect: a quotation mark that is not closed',
     lambda s: edit(s / 'SKILL.md', 'description: A skill of the lint test.', 'description: "A skill of the lint test.'),
     1, f'[FAIL] rule 17: {S}/SKILL.md:3 - the frontmatter is not YAML (while scanning a quoted scalar: found unexpected end of stream): {F17}')
case('rule 17 incorrect: a frontmatter that is not a mapping',
     lambda s: edit(s / 'SKILL.md', 'name: demo\ndescription: A skill of the lint test.', 'A skill of the lint test.'),
     1, f'[FAIL] rule 17: {S}/SKILL.md:2 - the frontmatter is not a YAML mapping: write it as keys, for example name: and description:')
case('rule 17 incorrect: a frontmatter with no --- at its end',
     lambda s: edit(s / 'SKILL.md', 'description: A skill of the lint test.\n---\n', 'description: A skill of the lint test.\n'),
     1, f'[FAIL] rule 17: {S}/SKILL.md:1 - the frontmatter has no --- at its end: add a line --- after its last key')
case('rule 17 correct: the value between quotation marks',
     lambda s: edit(s / 'SKILL.md', 'description: A skill of the lint test.', 'description: "It reads the workspace: It makes a bundle."'),
     0, '[PASS] rule 17: demo')
case('rule 17 exception: no frontmatter', lambda s: edit(s / 'SKILL.md', '---\nname: demo\ndescription: A skill of the lint test.\n---\n\n', ''),
     0, '[PASS] rule 17: demo')

W18 = 'the two adjacent lines are the same: remove one of them, or correct one'
case('rule 18 incorrect: two adjacent lines in SKILL.md',
     lambda s: edit(s / 'SKILL.md', '- Read the prompt.\n', '- Read the prompt.\n- Read the prompt.\n'),
     0, f'[WARN] rule 18: {S}/SKILL.md:16 and 17 - {W18}')
case('rule 18 incorrect: two adjacent lines in README.md',
     lambda s: edit(s / 'README.md', '# demo\n', '# demo\n\nIt makes a file.\nIt makes a file.\n'),
     0, f'[WARN] rule 18: {S}/README.md:3 and 4 - {W18}')
case('rule 18 exception: a code block, a table separator, a rule and a blank quotation line',
     lambda s: edit(s / 'SKILL.md', '- Read the prompt.\n',
                    '- Read the prompt.\n\n```\nx\nx\n```\n\n| a | b |\n| --- | --- |\n| --- | --- |\n\n---\n---\n\n> a\n>\n>\n> b\n\n'),
     0, '[PASS] rule 18: demo')

bad = 0
for name, ok, out in results:
    print(f'{"[PASS]" if ok else "[FAIL]"} {name}')
    if not ok:
        bad += 1
        print('     ' + out.replace('\n', '\n     '))
print(f'{len(results) - bad} of {len(results)} cases passed')
sys.exit(1 if bad else 0)
