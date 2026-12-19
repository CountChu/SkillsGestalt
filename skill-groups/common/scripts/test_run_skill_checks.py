#!/usr/bin/env python3
"""Test run_skill_checks.py against the correct and incorrect examples of run_skill_checks.md.

Each case makes a small workspace in a new temporary directory: a git repository with a
config.yaml and a skill demo, whose README.md has a header quote, a change tree and, for rule 5, a
checks block. The case changes the skill as its example tells, runs run_skill_checks.py, and
compares the lines that the script gives with the lines that the case expects.
It needs git on the PATH, and it uses check_parity.py, depends_on.py, run_tests.py and
check_change_tree.py of this skill group.

Run it after a change to run_skill_checks.py or run_skill_checks.md:

  python3 test_run_skill_checks.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / 'run_skill_checks.py'
PY = sys.executable
G = ['-c', 'user.name=t', '-c', 'user.email=t@t']
SKILL = 'skill-groups/common/skills/demo'
SKILL_MD = '# Demo\n\n## Step 1 - Do It\n\nDo the work.\n'
SKILL_TW = '# Demo\n\n## Step 1 - Do It\n\n做這件事。\n'


def readme(checks=''):
    return ('# Demo\n\n> [[SKILL]]\n\n# When the Skill Is Changed\n\n'
            '```text\ndemo/SKILL.md\n└─⇄ demo/SKILL-tw.md\n```\n\n' + checks)


def git(d, *a):
    return subprocess.run(['git', '-C', str(d), *G, *a], capture_output=True, check=True)


def setup(checks='', groups=''):
    d = Path(tempfile.mkdtemp()).resolve()
    subprocess.run(['git', 'init', '-q', '-b', 'main', str(d)], check=True)
    (d / 'config.yaml').write_text('skillGroups:\n  common: skill-groups/common\n' + groups, encoding='utf-8')
    s = d / SKILL
    s.mkdir(parents=True)
    (s / 'SKILL.md').write_text(SKILL_MD, encoding='utf-8')
    (s / 'SKILL-tw.md').write_text(SKILL_TW, encoding='utf-8')
    (s / 'README.md').write_text(readme(checks), encoding='utf-8')
    subprocess.run([PY, str(HERE / 'depends_on.py'), 'record', str(s / 'README.md')], cwd=d, check=True, capture_output=True)
    (s / 'README-tw.md').write_text((s / 'README.md').read_text(encoding='utf-8'), encoding='utf-8')
    git(d, 'add', '.'); git(d, 'commit', '-qm', 'a', '--no-verify')
    return d, s


def run(d, *args):
    r = subprocess.run([PY, str(SCRIPT), *args, '--root', str(d)], cwd=d, capture_output=True, text=True, encoding='utf-8')
    return r.returncode, r.stdout + r.stderr


results = []


def case(name, ok, out, d):
    results.append((name, ok, out))
    shutil.rmtree(d)


d, s = setup()
code, out = run(d, 'demo')
case('correct: a skill with no change gives PASS for rules 2 and 3, and [INFO] for rule 6',
     code == 0 and '[PASS] rule 2: check_parity.py skill-groups/common/skills/demo/SKILL.md with SKILL-tw.md' in out
     and '[PASS] rule 3: depends_on.py check skill-groups/common/skills/demo/README.md' in out
     and '[INFO] rule 6: skill-groups/common/skills/demo - no changed file, so check_change_tree.py does not run' in out
     and 'rule 4' not in out and 'rule 5' not in out and '[PASS] rule 7: lint_skill.py skill-groups/common/skills/demo' in out
     and out.rstrip().endswith('verdict: PASS - 1 skill(s), 4 check(s), 0 failure(s), 0 warning(s)'), out, d)

d, s = setup()
code, out = run(d, 'dem')
case('rule 1 incorrect: a name that is not a skill',
     code == 1 and '[FAIL] rule 1: dem - no skill group of skillGroups has this skill: give the name of a skill, or the path of its directory' in out, out, d)

d, s = setup(groups='  external:\n  dedi: .claude\n')
(d / '.claude/skills').mkdir(parents=True)
shutil.move(s, d / '.claude/skills/demo')
code, out = run(d, 'demo')
case('rule 1 correct: a skill group with no path, such as an empty external:, is skipped',
     code == 0 and 'verdict: PASS' in out and '[PASS] rule 2: check_parity.py .claude/skills/demo/SKILL.md with SKILL-tw.md' in out, out, d)

d, s = setup()
code, out = run(d, str(s))
case('rule 1 correct: the path of the directory of a skill', code == 0 and '[PASS] rule 2' in out, out, d)

d, s = setup()
(s / 'SKILL.md').write_text(SKILL_MD + '\n## Step 2 - Do More\n\nMore.\n', encoding='utf-8')
code, out = run(d, 'demo', '--files', f'{SKILL}/SKILL.md', f'{SKILL}/SKILL-tw.md')
case('rule 2 incorrect: a step added to SKILL.md, and not to SKILL-tw.md',
     code == 1 and '[FAIL] rule 2: skill-groups/common/skills/demo/SKILL-tw.md - check_parity.py gives exit 1: correct the twin through the chinese skill' in out, out, d)

d, s = setup()
tw_path = s / 'SKILL-tw.md'
tw_path.write_text(tw_path.read_text(encoding='utf-8').rstrip('\n') + '\n\n做完,再看一次。\n', encoding='utf-8')
(s / 'SKILL.md').write_text((s / 'SKILL.md').read_text(encoding='utf-8').rstrip('\n') + '\n\nDone, look again.\n', encoding='utf-8')
code, out = run(d, 'demo', '--files', f'{SKILL}/SKILL.md', f'{SKILL}/SKILL-tw.md')
case('rule 2: a twin that passes with a warning gives WARN, and the warning',
     code == 0 and '[WARN] rule 2: skill-groups/common/skills/demo/SKILL-tw.md - check_parity.py gives 1 warning(s)' in out
     and 'a half-width mark against a Chinese character' in out, out, d)

d, s = setup()
(s / 'Notes-tw.md').write_text('# 筆記\n', encoding='utf-8')
code, out = run(d, 'demo', '--files', f'{SKILL}/Notes-tw.md')
case('rule 2 incorrect: a twin with no English file',
     code == 1 and '[FAIL] rule 2: skill-groups/common/skills/demo/Notes-tw.md - there is no Notes.md beside it: give the twin an English file, or remove it' in out, out, d)

d, s = setup()
(s / 'SKILL.md').write_text(SKILL_MD.replace('Do the work.', 'Do all the work.'), encoding='utf-8')
code, out = run(d, 'demo', '--files', f'{SKILL}/SKILL.md', f'{SKILL}/SKILL-tw.md')
case('rule 3 incorrect: SKILL.md changed after the README.md recorded it',
     code == 0 and '[WARN] rule 3: skill-groups/common/skills/demo/README.md - 1 dependency(ies) changed or have no record: '
     'read each change, and then record it with depends_on.py record' in out and '[CHANGED]' in out, out, d)

d, s = setup()
(s / 'README.md').write_text(readme().replace('> [[SKILL]]', '> [[SKILL]]  `yesterday`'), encoding='utf-8')
code, out = run(d, 'demo', '--files', f'{SKILL}/README.md')
case('rule 3 incorrect: a header quote with an error', code == 1 and '[FAIL] rule 3: skill-groups/common/skills/demo/README.md - depends_on.py check gives exit 2: correct the header quote' in out, out, d)

d, s = setup()
q = s / 'README.md'
q.write_text(readme().replace('> [[SKILL]]', '> [SKILL.md]({skillGroups.common}/skills/demo/SKILL.md)'), encoding='utf-8')
subprocess.run([PY, str(HERE / 'depends_on.py'), 'record', str(q), '--config', str(d / 'config.yaml')], cwd=d, check=True, capture_output=True)
(s / 'README-tw.md').write_text(q.read_text(encoding='utf-8'), encoding='utf-8')
code, out = run(d, 'demo', '--files', f'{SKILL}/README.md', f'{SKILL}/README-tw.md')
case('rule 3 correct: a header quote that names a value of config.yaml, as in a skill of a Forge',
     code == 0 and 'verdict: PASS' in out and '[PASS] rule 3: depends_on.py check skill-groups/common/skills/demo/README.md' in out, out, d)

d, s = setup()
(s / 'scripts').mkdir()
(s / 'scripts/test_ok.py').write_text('print("1 of 1 cases passed")\n', encoding='utf-8')
code, out = run(d, 'demo', '--files', f'{SKILL}/scripts/test_ok.py')
case('rule 4 correct: a test script that passes', code == 0 and '[PASS] rule 4: run_tests.py skill-groups/common/skills/demo, 1 test script(s)' in out, out, d)

d, s = setup()
(s / 'scripts').mkdir()
(s / 'scripts/test_bad.py').write_text('import sys\nprint("[FAIL] rule 1 incorrect")\nsys.exit(1)\n', encoding='utf-8')
code, out = run(d, 'demo', '--files', f'{SKILL}/scripts/test_bad.py')
case('rule 4 incorrect: a test script that fails',
     code == 1 and '[FAIL] rule 4: skill-groups/common/skills/demo - run_tests.py gives exit 1: run it alone, and read its [FAIL] lines' in out
     and '[FAIL] rule 1 incorrect' in out, out, d)

GOOD = '{python} -c "import sys; sys.exit(0)"'
BAD = '{python} -c "import sys; sys.exit(2)"'
d, s = setup('```checks\n# a comment\n' + GOOD + '\n```\n')
code, out = run(d, 'demo')
case('rule 5 correct: a command of the checks block that ends with exit 0, and a comment', code == 0 and f'[PASS] rule 5: {GOOD}' in out
     and 'a comment' not in out, out, d)

d, s = setup('```checks\n' + BAD + '\n```\n')
code, out = run(d, 'demo')
case('rule 5 incorrect: a command that gives exit 2',
     code == 1 and f'[FAIL] rule 5: skill-groups/common/skills/demo/README.md:13 - the command gives exit 2: {BAD}' in out, out, d)

d, s = setup('```checks\n' + GOOD + '\n```\n\n```checks\n' + GOOD + '\n```\n')
code, out = run(d, 'demo')
case('rule 5 incorrect: two checks blocks',
     code == 1 and '[FAIL] rule 5: skill-groups/common/skills/demo/README.md - line 16: a second checks block: put each command in the block at line 12' in out, out, d)

d, s = setup('```checks\n' + GOOD + '\n')
code, out = run(d, 'demo')
case('rule 5 incorrect: a checks block with no last line',
     code == 1 and '[FAIL] rule 5: skill-groups/common/skills/demo/README.md - line 12: the checks block has no closing ```' in out, out, d)

d, s = setup()
(s / 'SKILL.md').write_text(SKILL_MD.replace('Do the work.', 'Do all the work.'), encoding='utf-8')
code, out = run(d, 'demo')
case('rule 6 incorrect: git status gives SKILL.md, and not SKILL-tw.md',
     code == 0 and '[WARN] rule 6: skill-groups/common/skills/demo - check_change_tree.py gives a WARN for 1 changed file(s): '
     'change each file that it names, or tell why not in the commit message' in out
     and 'demo/SKILL-tw.md did not' in out, out, d)

d, s = setup()
(s / 'SKILL.md').write_text(SKILL_MD.replace('Do the work.', 'Do all the work.'), encoding='utf-8')
(s / 'SKILL-tw.md').write_text(SKILL_TW.replace('做這件事。', '做完這件事。'), encoding='utf-8')
code, out = run(d, 'demo')
case('rule 6 correct: SKILL.md and SKILL-tw.md changed together', code == 0 and '[PASS] rule 6: check_change_tree.py with 2 changed file(s)' in out, out, d)

d, s = setup()
(s / 'SKILL.md').write_text(SKILL_MD.replace('Do the work.', 'Do all the work.'), encoding='utf-8')
code, out = run(d, 'demo', '--files', f'{SKILL}/SKILL.md', f'{SKILL}/SKILL-tw.md')
case('rule 6 exception: --files takes the place of git status', code == 0 and '[PASS] rule 6: check_change_tree.py with 2 changed file(s)' in out, out, d)

d, s = setup()
(s / 'SKILL.md').write_text(SKILL_MD.replace('Do the work.', 'Do all the work.'), encoding='utf-8')
code, out = run(d, 'demo', '--skip', '3,6')
case('--skip 3,6: no line for rules 3 and 6', code == 0 and '[PASS] rule 2' in out and 'rule 3' not in out and 'rule 6' not in out, out, d)

d, s = setup()
code, out = run(d, 'demo', '--skip', '8')
case('--skip 8: a rule that the script does not have gives exit 2', code == 2 and '--skip 8: give the numbers of rules 2 to 7' in out, out, d)

d, s = setup()
(s / 'SKILL.md').write_text(SKILL_MD + '\n## Step 2 - Do More\n\nMore.\n', encoding='utf-8')
code, out = run(d, 'demo', '--index', '--skip', '3,6')
case('--index: a change that is not staged is not examined', code == 0 and '[PASS] rule 2' in out, out, d)

d, s = setup()
(s / 'SKILL.md').write_text(SKILL_MD + '\n## Step 2 - Do More\n\nMore.\n', encoding='utf-8')
git(d, 'add', f'{SKILL}/SKILL.md')
(s / 'SKILL.md').write_text(SKILL_MD, encoding='utf-8')
code, out = run(d, 'demo', '--index')
case('--index: a staged change is examined, and rule 6 gives the staged files',
     code == 1 and '[FAIL] rule 2: skill-groups/common/skills/demo/SKILL-tw.md - check_parity.py gives exit 1' in out
     and 'for 1 changed file(s)' in out and not list(Path(tempfile.gettempdir()).glob('run_skill_checks-*')), out, d)

d, s = setup()
(s / 'SKILL.md').write_text(SKILL_MD.replace('Do the work.', 'Use AskUserQuestion to ask for the file.'), encoding='utf-8')
(s / 'SKILL-tw.md').write_text(SKILL_TW.replace('做這件事。', '用 AskUserQuestion 問檔案。'), encoding='utf-8')
code, out = run(d, 'demo', '--skip', '3,6')
case('rule 7 incorrect: a FAIL of lint_skill.py, with the name of its rule doc',
     code == 1 and '[FAIL] rule 7: lint_skill.md rule 11: skill-groups/common/skills/demo/SKILL.md:5 - AskUserQuestion is a tool of one agent' in out, out, d)

d, s = setup()
(s / 'SKILL.md').write_text(SKILL_MD.replace('Do the work.', 'Do the work, and give it to Step 2.') + '\n## Step 2 - Do More\n\nMore.\n', encoding='utf-8')
(s / 'SKILL-tw.md').write_text(SKILL_TW + '\n## Step 2 - Do More\n\n更多。\n', encoding='utf-8')
code, out = run(d, 'demo', '--skip', '3,6')
case('rule 7 exception: the WARN lines of lint_skill.py become one line',
     code == 0 and '[WARN] rule 7: skill-groups/common/skills/demo - lint_skill.py gives 1 WARN: run it alone, and read them' in out
     and 'lint_skill.md rule 9' not in out, out, d)

d, s = setup()
(s / 'SKILL.md').write_text(SKILL_MD.replace('Do the work.', 'Use AskUserQuestion to ask for the file.'), encoding='utf-8')
code, out = run(d, 'demo', '--skip', '3,6,7')
case('--skip 7: no line for rule 7', 'rule 7' not in out, out, d)

bad = 0
for name, ok, out in results:
    print(f'{"[PASS]" if ok else "[FAIL]"} {name}')
    if not ok:
        bad += 1
        print('     ' + out.replace('\n', '\n     '))
print(f'{len(results) - bad} of {len(results)} cases passed')
sys.exit(1 if bad else 0)
