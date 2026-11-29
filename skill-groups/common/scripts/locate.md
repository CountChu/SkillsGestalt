# Locate Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-29`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-29`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: agency, chore, digit, hook, hyphen, letter, lowercase, private, rule doc, rule script, skill group.

These rules tell how `locate.py` finds the `SKILL.md` of a skill, or the file of a chore, from its name.
`locate.py` is the rule script of these rules, and this file is its rule doc.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_locate.py`: it examines the script against the examples of this file.
`AGENTS.md` tells you to run `locate.py` when a request gives the name of a skill or of a chore.

The script prints one line: `skill <group> <path>` or `chore <agency> <path>`.
For a chore of this workspace, `<agency>` is `this`.
When the name agrees with more than one file, each other file is on a line that starts with `also`.
A path in the workspace starts at its root, and a different path is a full path.
With `--json`, the script prints one JSON object and not these lines.
The script writes no file.

Each rule gives a number, the rule, its cause, its exceptions, its result and examples.
When the script stops, it gives the number of the rule and how to continue.
The exit status is 0 when the script finds the name, and 1 when it does not find the name.
It is 2 for a problem of the command or of `config.yaml`.

## 1. The Name Is a Name, Not a Path

- **Rule**: The name has only lowercase letters, digits and hyphens, and it starts with a letter or a digit.
- **Cause**: The name of a skill is the name of its directory, and the name of a chore is the name of its file without `.md`.
  A path can go to a file that is not a skill or a chore.
- **Exceptions**: None.
- **Result**: FAIL, with the exit status 2.
- **Correct**: `python locate.py chinese`.
- **Incorrect**: `python locate.py skills/chinese`.
- **The message**: `[FAIL] rule 1: "skills/chinese" is not a name: give the name of a skill or a chore, with lowercase letters, digits and hyphens, not a path`.

## 2. The Workspace Has a config.yaml with skillGroups

- **Rule**: The script finds the root of the workspace: the nearest directory, from the current directory up, that has a `config.yaml` with `skillGroups`.
  When you give `--root`, the script does not do this search.
- **Cause**: `skillGroups` gives the directories of the skills, and the root gives `chores/`.
- **Exceptions**: None.
- **Result**: FAIL, with the exit status 2.
- **Correct**: You run the script in `tasks/` of the workspace, and the root has `config.yaml`.
- **Incorrect**: You run the script in a directory that is not in a workspace.
- **The message**: `[FAIL] rule 2: no config.yaml with skillGroups in /tmp or in a directory above it: run the script in a workspace, or give --root`.

## 3. A Skill Is in the First Skill Group That Has It

- **Rule**: The script examines the skill groups in the sequence of `skillGroups`.
  The first skill group that has `skills/<name>/SKILL.md` has the skill.
- **Cause**: `AGENTS.md` tells you to do the skill of the first skill group that has the name.
  A directory with no `SKILL.md` is not a skill.
- **Exceptions**: A skill of a different skill group with the same name is on an `also` line.
- **Result**: The `skill` line.
- **Correct**: `skill common skill-groups/common/skills/chinese/SKILL.md`.
- **Incorrect**: `skills/empty/` has no `SKILL.md`, and the script gives it as a skill.
- **The message**: None, because the rule gives a result and not a problem.

## 4. A Chore of This Workspace Is in chores/

- **Rule**: `chores/<name>.md` at the root of the workspace is a chore of this workspace.
- **Cause**: `chore-rules.md` keeps the chores of a workspace in `chores/` at its root.
- **Exceptions**: None.
- **Result**: The `chore this` line.
- **Correct**: `chore this chores/keep-english.md`.
- **Incorrect**: The script gives the file of a different agency, and this workspace has `chores/<name>.md`.
- **The message**: None, because the rule gives a result and not a problem.

## 5. A Chore of an Agency Is One That This Workspace Does

- **Rule**: When this workspace has no `chores/<name>.md`, the script examines each agency of `agencies` in `config.yaml`.
  A chore of an agency agrees with these three conditions:
  - The agency has `chores/<name>.md`.
  - That file does not have a `**Private**：` line.
  - The chore summary of this workspace has a row that gives `<name>` as text.
- **Cause**: A Forge does some chores of SkillsGestalt, and its summary gives each of them as a row of text.
  A private chore is only for its agency.
  Rule 1 of the hooks uses the same conditions for a commit of such a chore.
- **Exceptions**: `choreSummary` of `config.yaml` gives the chore summary, or it is `dashboard/chore-summary.md`.
- **Result**: The `chore <agency>` line.
- **Correct**: In a Forge, `chore SkillsGestalt <path of SkillsGestalt>/chores/follow-gestalt.md`.
- **Incorrect**: In a Forge, the script gives `publish-gestalt`, which is private to SkillsGestalt.
- **The message**: None, because the rule gives a result and not a problem.

## 6. A Skill Comes Before a Chore

- **Rule**: When the name is a skill and a chore, the first line is the skill, and the chore is on an `also` line.
- **Cause**: `AGENTS.md` tells you that a request that gives the name of a skill is not a chore.
- **Exceptions**: None.
- **Result**: The `skill` line, and then the `also chore` line.
- **Correct**: `skill common skill-groups/common/skills/clean-checkpoints/SKILL.md` and `also chore this chores/clean-checkpoints.md`.
- **Incorrect**: The first line is `chore this chores/clean-checkpoints.md`.
- **The message**: None, because the rule gives a result and not a problem.

## 7. A Name That Is No Skill and No Chore Stops the Script

- **Rule**: When no rule from 3 to 5 finds the name, the script stops.
- **Cause**: The request does not give a skill or a chore, and you must tell the user.
- **Exceptions**: None.
- **Result**: FAIL, with the exit status 1.
- **Correct**: `python locate.py chinese` gives the `skill` line.
- **Incorrect**: `python locate.py no-such` gives no line on the standard output.
- **The message**: `[FAIL] rule 7: no-such is not a skill of a skill group of skillGroups, and not a chore of this workspace or of an agency that this workspace does: tell the user, and stop`.
