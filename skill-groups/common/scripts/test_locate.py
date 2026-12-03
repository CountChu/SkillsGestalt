#!/usr/bin/env python3
"""Test locate.py against the correct and incorrect examples of locate.md.

The cases make two workspaces in a new temporary directory: an agency with two skill groups and its
chores, and a Forge whose agencies give that agency. Each case runs locate.py and compares the exit
status and the output.

Run it after a change to locate.py or locate.md:

  python3 test_locate.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directory it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'locate.py'
ROW = '| {n} | 2026-11-29 | a chore | — | — | 🔁 |'
HEADER = '| Chore | Started | Title | 何時要做 | 上次執行 | Status |\n| --- | --- | --- | --- | --- | --- |\n'

top = Path(tempfile.mkdtemp()).resolve()
agency, forge = top / 'Agency', top / 'Forge'


def write(p, text=''):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding='utf-8')


write(agency / 'config.yaml', 'skillGroups:\n  common: groups/common\n  extra: groups/extra\n')
for g, n in (('common', 'alpha'), ('extra', 'alpha'), ('extra', 'beta'), ('common', 'both')):
    write(agency / 'groups' / g / 'skills' / n / 'SKILL.md', f'# {n}\n')
(agency / 'groups' / 'common' / 'skills' / 'empty').mkdir(parents=True)
write(agency / 'chores' / 'gamma.md', '# gamma\n')
write(agency / 'chores' / 'both.md', '# both\n')
write(agency / 'chores' / 'shared.md', '# shared\n')
write(agency / 'chores' / 'secret.md', '# secret\n\n**Private**：only Agency does it.\n')
write(agency / 'chores' / 'unlisted.md', '# unlisted\n')
write(forge / 'config.yaml', f'skillGroups:\n  common: {agency / "groups" / "common"}\nagencies:\n  Agency: {agency}\n')
write(forge / 'chores' / 'local.md', '# local\n')
write(agency / 'chores' / 'twice.md', '# twice\n')
write(forge / 'chores' / 'twice.md', '# twice\n')
write(forge / 'dashboard' / 'chore-summary.md', HEADER + '| [[local]] | 2026-11-29 | a chore | — | — | 🔁 |\n'
      + ROW.format(n='shared') + '\n' + ROW.format(n='secret') + '\n' + ROW.format(n='twice') + '\n')

results = []


def run(root, *args, cwd=None):
    r = subprocess.run([sys.executable, str(SCRIPT), *args, *(['--root', str(root)] if root else [])],
                       cwd=cwd or top, capture_output=True, text=True, encoding='utf-8')
    return r.returncode, r.stdout + r.stderr


def case(name, got, code, lines):
    rc, out = got
    results.append((name, rc == code and all(l in out for l in lines), out))


case('rule 3 correct: a skill of a skill group', run(agency, 'beta'), 0, ['skill extra groups/extra/skills/beta/SKILL.md'])
case('rule 6 incorrect: the same name in two skill groups stops the script, with both skills', run(agency, 'alpha'), 2,
     ['[FAIL] rule 6: alpha is the name of more than one skill or chore: skill common groups/common/skills/alpha/SKILL.md, '
      'skill extra groups/extra/skills/alpha/SKILL.md: give each one a name of its own'])
case('rule 3 incorrect: a directory with no SKILL.md is not a skill', run(agency, 'empty'), 1, ['[FAIL] rule 7: empty is not a skill'])
case('rule 4 correct: a chore of this workspace', run(agency, 'gamma'), 0, ['chore this chores/gamma.md'])
case('rule 5 correct: a chore of an agency, with its row in the summary', run(forge, 'shared'), 0,
     [f'chore Agency {(agency / "chores" / "shared.md").as_posix()}'])
case('rule 5 incorrect: a chore of an agency with no row in the summary', run(forge, 'unlisted'), 1, ['[FAIL] rule 7: unlisted'])
case('rule 5 incorrect: a private chore of an agency', run(forge, 'secret'), 1, ['[FAIL] rule 7: secret'])
case('rule 4 correct: a chore of the Forge itself', run(forge, 'local'), 0, ['chore this chores/local.md'])
case('rule 3 correct: a skill of a skill group outside the workspace gives the full path', run(forge, 'alpha'), 0,
     [f'skill common {(agency / "groups" / "common" / "skills" / "alpha" / "SKILL.md").as_posix()}'])
case('rule 6 incorrect: a name that is a skill and a chore stops the script, with both', run(agency, 'both'), 2,
     ['[FAIL] rule 6: both is the name of more than one skill or chore: skill common groups/common/skills/both/SKILL.md, '
      'chore this chores/both.md'])
case('rule 6 incorrect: a chore of this workspace and a chore of an agency with the same name stop the script', run(forge, 'twice'), 2,
     ['[FAIL] rule 6: twice is the name of more than one skill or chore: chore this chores/twice.md, chore Agency'])
case('rule 6 correct: a name of one skill gives one line and no other', run(agency, 'beta'), 0,
     ['skill extra groups/extra/skills/beta/SKILL.md\n'])
case('rule 7 incorrect: a name that is no skill and no chore', run(agency, 'none'), 1,
     ['[FAIL] rule 7: none is not a skill of a skill group of skillGroups, and not a chore of this workspace or of an agency '
      'that this workspace does: tell the user, and stop'])
case('rule 1 incorrect: a path in place of a name', run(agency, 'groups/common/skills/alpha'), 2,
     ['[FAIL] rule 1: "groups/common/skills/alpha" is not a name'])
case('rule 2 incorrect: no config.yaml in the directory or above it', run(None, 'alpha', cwd=top), 2,
     ['[FAIL] rule 2: no config.yaml with skillGroups'])
case('rule 2 correct: the workspace is found from a directory inside it', run(None, 'beta', cwd=agency / 'chores'), 0,
     ['skill extra groups/extra/skills/beta/SKILL.md'])
code, out = run(agency, 'beta', '--json')
try:
    data = json.loads(out)
except ValueError:
    data = {}
results.append(('--json gives one object with the match and no also list',
                 code == 0 and data.get('kind') == 'skill' and data.get('group') == 'extra' and 'also' not in data, out))

shutil.rmtree(top, ignore_errors=True)
bad = 0
for name, ok, out in results:
    print(f'{"[PASS]" if ok else "[FAIL]"} {name}')
    if not ok:
        bad += 1
        print('\n'.join('     ' + l for l in out.strip().split('\n')[:6]))
print(f'{len(results) - bad} of {len(results)} cases passed')
sys.exit(1 if bad else 0)
