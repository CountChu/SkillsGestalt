# Git Hook Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-27`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-27`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: AI assistant, branch, category, change tree, dependency, hook, index, line ending, line endings, rule doc, rule script, snapshot, staged, tree, chinese, parity check.

These rules tell the checks that the git hooks of this directory do before git makes a commit.
The `commit-msg` hook and the `pre-commit` hook are the rule scripts of these rules, and this file is their rule doc.
Read this file only when you change a rule or a hook.
After you change a rule or a hook, run `test_hooks.py`.
It examines the hooks and `commit_own.py` against the examples of this file and of `commit_own.md`.

`gen_config.py` sets `core.hooksPath` of git to this directory.
Thus, each clone of each agency uses these hooks, and a change to a hook goes to each agency.

The `pre-commit` hook operates before git gets the commit message.
The `commit-msg` hook operates after the commit message is complete, thus only it can read the message.
git does not operate the hooks for `git commit-tree`, which `publish_snapshot.py` uses, or for the commits that `git rebase` puts again on a branch.

Each rule gives a number, the rule, its cause, its exceptions, its result and examples.
When a hook finds a problem, it gives the number of the rule, the line, and how to correct it.
A result is WARN or FAIL.
A WARN does not stop the commit, and a FAIL stops it.
`git commit --no-verify` does not operate the hooks.
Use it only when the user tells you to use it.

## The commit-msg Hook

### 1. The Subject Starts with the Name of a Task, a Chore or a Spike

- **Rule**: The first line of the commit message starts with one of these:
  - `task N: ` for a task, or `task N.M: ` for a sub task.
    The file `Task N.md` or `Task N.M.md` of `tasksDir` is in the index.
  - `chore <name>: ` for a run of a chore.
    The file `chores/<name>.md` is in the index.
  - `spike {yymmdd}.{N}: ` for a spike.
    The file of its day in `spikesDir` is in the index, and it has the heading `## {yymmdd}.{N} - `.
    The commit has only the files of `spikesDir`.
  - When a commit is for more than one task, give only the primary task.
- **Cause**: The name of the task gives the cause of the commit.
  A person can then find the task file of each commit.
- **Exceptions**:
  - A Forge does the chores of a different agency, for example the follow-gestalt chore of SkillsGestalt.
    Its `chores/` does not have the files of these chores.
    For such a chore, the `agencies` of `config.yaml` gives the root of each agency, and these three conditions are necessary:
    - One agency, and only one, has `chores/<name>.md`.
    - That file does not have a `**Private**：` line.
    - The chore summary in the index has a row that gives `<name>` as text.
  - The `tasksDir` of `config.yaml` gives the directory of the tasks.
    When `tasksDir` is in the repository, the task file is in the index.
    When `tasksDir` is not in the repository, for example the vault of a Forge, the task file is not in git.
    Then the hook examines only that the file `<tasksDir>/Task N.md` exists.
  - The work in `mods/` and other work that is not in a task also gets a task.
- **Result**: FAIL.
- **Correct**: `task 158.6: Step 2, the rule doc of the hooks`, `spike 261129.1: diff_md 的增量模式`, and `chore follow-gestalt: the entries of 2026-11-28` in a Forge whose `agencies` gives SkillsGestalt.
  Also `task 35: suts.yaml after the lab IP change` in a Forge whose `tasksDir` is in its vault, and the vault has `Task 35.md`.
- **Incorrect**: `mods: task-band shows the full title`, `task 165, task 163: back in table 2`, and `chore no-such-chore: a test`.
  Also `task 99999: x` in a Forge whose `tasksDir` is in its vault, and the vault does not have `Task 99999.md`.
- **The message**:
  - `[FAIL] rule 1: commit message L1 - the subject does not start with "task N: ", "task N.M: ", "chore <name>: " or "spike yymmdd.N: ": start it with the primary task`.
  - `[FAIL] rule 1: commit message L1 - tasks/Task 99999.md is not in the index: give a task or a chore that has a file`.
  - `[FAIL] rule 1: commit message L1 - C:/Vault/tasks/Task 99999.md does not exist: give a task or a chore that has a file`.
  - `[FAIL] rule 1: commit message L1 - spikes/261129.md in the index has no heading "## 261129.2 - ": give the number of the spike that the commit records`.
  - `[FAIL] rule 1: commit message L1 - a spike commit has only the files of spikes/, and this one also has tasks/Task 5.md: commit a change of the repository with "task N: "`.
  - `[FAIL] rule 1: commit message L1 - chores/no-such-chore.md is not in the index, and no agency of config.yaml has it: give a task or a chore that has a file`.
  - `[FAIL] rule 1: commit message L1 - chores/zz-agency.md is a chore of the agency Other, and dashboard/chore-summary.md has no row zz-agency: add its row, as chore-rules.md tells`.
  - `[FAIL] rule 1: commit message L1 - chores/zz-agency.md of the agency Other is private: only Other does it`.

### 2. The Commit Message Has No Co-Authored-By Line

- **Rule**: No line of the commit message starts with `Co-Authored-By:`.
  The hook does not see a difference between `A` and `a`.
- **Cause**: The commits of this agency do not name an AI assistant in the commit message.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: A commit message with only the subject and the text below it.
- **Incorrect**: A commit message with the line `Co-Authored-By: Claude <noreply@anthropic.com>`.
- **The message**: `[FAIL] rule 2: commit message L5 - "Co-Authored-By:" is not permitted: remove the line`.

### 3. A Change to common Has an Entry in CHANGES.md, or a No Forge Change Line

- **Rule**: When a commit changes a file in `skill-groups/common/`, it also changes `skill-groups/common/CHANGES.md`.
  If the change does not make work for a Forge, write this line in the commit message: `No Forge change: <cause>`.
- **Cause**: Each Forge uses the `common` skill group.
  A change to it can make work for a Forge, or a `FAIL` in a check of a Forge.
  `CHANGES.md` tells each Forge about such a change.
- **Exceptions**: None.
- **Result**: WARN, because only a person can tell if a change makes work for a Forge.
- **Correct**: A commit that changes `skill-groups/common/rules/task-rules.md` and has the line `No Forge change: the change corrects one word`.
- **Incorrect**: A commit that changes `skill-groups/common/rules/task-rules.md` and not `CHANGES.md`, with no `No Forge change:` line.
- **The message**: `[WARN] rule 3: skill-groups/common/ changed, CHANGES.md did not: add an entry, or add "No Forge change: <cause>" to the commit message`.

### 4. The Change Trees of the Skills Hold

- **Rule**: The hook operates `check_change_tree.py` with the commit message.
- **Cause**: When a file of a skill changes, the files of its change tree must change with it.
- **Exceptions**: The rule doc of `check_change_tree.py` gives its exceptions.
  By its rule 6, the script reads the files from the index, and it examines only the change trees of the skills that the commit changes.
- **Result**: The result that `check_change_tree.py` gives.
- **The message**: The message that `check_change_tree.py` gives.

### 13. A Changed Twin Has a Run of the chinese Skill

- **Rule**: For each staged `-tw.md` file, a completed run of the chinese skill names its source file.
  The run is not before the last commit of the twin.
  The source file is the path of the twin without `-tw`, and the run record of the run gives the prompt.
- **Cause**: The chinese skill translates only the text that changed, and its parity check examines each twin.
  A twin that a person or a script changes without the skill does not get this check.
- **Exceptions**: A line `No chinese run: <path of the twin> - <cause>` in the commit message lets that twin go through.
  Use it when a one-time script changed many twins, and `check_parity.py` examined each of them.
  The rule does not examine a twin that the commit removes.
  It also does not examine a twin when the change is only lines of its header quote: `depends_on.py record` writes these lines.
  The run records are in `database/skill-runs/chinese/`, which git ignores: the rule reads the run records of this computer.
  The rule does not examine a twin in a directory of `archiveDirs` of `config.yaml`, as rules 14 and 15 tell.
- **Result**: FAIL.
- **Correct**: `SKILL-tw.md` changes, and the run `261128.4` of chinese names `SKILL.md` in its prompt.
- **Correct**: `.github/dedi-arc/skills/old/SKILL-tw.md` changes with no run of chinese, and `archiveDirs` gives `.github/dedi-arc`.
- **Incorrect**: `SKILL-tw.md` changes, and no run of chinese after its last commit names `SKILL.md`.
- **The message**: `[FAIL] rule 13: skills/demo/SKILL-tw.md - no completed run of the chinese skill after its last commit names skills/demo/SKILL.md: run /chinese skills/demo/SKILL.md, or add "No chinese run: skills/demo/SKILL-tw.md - <cause>" to the commit message`.

### 15. A Changed File Outside the Skills Changes with Its Twin

- **Rule**: This rule examines the Markdown files that are not in the directory of a skill.
  - A staged file `X.md` that has a twin `X-tw.md` in the index has its twin staged too.
  - For a staged twin, `check_parity.py --keep` on the twin and its English file gives the exit status 0.
- **Cause**: Rule 12 examines only the twins in the directories of the skills.
  The twins in `rules/`, `references/`, `templates/`, `scripts/` and `experiment/` had no check at a commit.
- **Exceptions**:
  - A line `No twin change: <path of the twin> - <cause>` in the commit message lets that English file go through.
    Use it for a small change, for example a new line at the end of the file.
  - The rule does not examine a twin when the change is only lines of its header quote.
  - The rule does not examine the files in a directory of `archiveDirs` of `config.yaml`.
    A Forge gives there the directory of its archived skills, for example `.github/dedi-arc`.
    The skills there do not operate, and their files do not get the new rules again.
    A path of `archiveDirs` starts at the root of the workspace.
- **Result**: WARN for an English file without its twin, because a small change can need no change of the twin.
  FAIL for a twin when `check_parity.py` gives the exit status 1.
- **Correct**: `rules/task-rules.md` and `rules/task-rules-tw.md` change in one commit, and `check_parity.py` gives the exit status 0.
- **Correct**: `.github/dedi-arc/skills/old/README-tw.md` changes, `check_parity.py` gives the exit status 1, and `archiveDirs` gives `.github/dedi-arc`.
- **Incorrect**: `rules/task-rules.md` changes, and `rules/task-rules-tw.md` does not.
- **Incorrect**: `.github/dedi-arc/skills/old/README-tw.md` changes, `check_parity.py` gives the exit status 1, and `archiveDirs` does not give `.github/dedi-arc`.
- **The message**: `[WARN] rule 15: skill-groups/common/rules/task-rules.md changed, and skill-groups/common/rules/task-rules-tw.md did not: put the change into the twin through the chinese skill, or add "No twin change: skill-groups/common/rules/task-rules-tw.md - <cause>" to the commit message`.

## The pre-commit Hook

### 5. The Commit Is on the Work Branch

- **Rule**: The branch of the commit is the `workBranch` of the `config.yaml` at the root of the workspace.
  It is not `main`.
- **Cause**: Each clone of an agency has its own work branch.
  The local `main` contains only the snapshots that go to GitHub, and `publish_snapshot.py` makes them.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: A commit on `m1`, when `workBranch` is `m1`.
- **Incorrect**: A commit on `main`, or on a branch that is not the `workBranch`.
- **The message**: `[FAIL] rule 5: the branch is main, not m1: do "git switch m1", then commit again`.

### 6. AGENTS.md Is Not Stale

- **Rule**: When a commit changes `config.shared.yaml`, `AGENTS.shared.md` or `AGENTS-tmp.md`, `gen_config.py --check` gives no difference.
- **Cause**: `gen_config.py` makes `AGENTS.md` from these files.
  If you do not operate it, `AGENTS.md` gives incorrect rules to each agent.
- **Exceptions**: A commit that adds or removes a skill does not change `AGENTS.md`, because an agent finds a skill with `locate.py`.
- **Result**: FAIL.
- **Correct**: A commit that changes `AGENTS-tmp.md` and has the new `AGENTS.md` that `gen_config.py` made.
- **Incorrect**: A commit that changes `AGENTS-tmp.md`, and `AGENTS.md` does not have the change.
- **The message**: `[FAIL] rule 6: AGENTS.md is stale: do "python skill-groups/common/scripts/gen_config.py", then add AGENTS.md`.

### 7. A Staged File Has No Invisible Character

- **Rule**: A staged text file has no character of the Unicode category Cf, Zl or Zp, and no space character that is not ASCII.
  To use such a character in a script, write `\u` and its number, for example `\ufeff`.
- **Cause**: A person cannot see these characters.
  They can change the result of a script or of a check, and a person cannot find the cause.
- **Exceptions**: `U+3000 IDEOGRAPHIC SPACE` is a space that you can see in Chinese text.
- **Result**: FAIL.
- **Correct**: `BOM = '\ufeff'` in a Python script.
- **Incorrect**: `BOM = '<U+FEFF>'`, with the character between the quotes, and not `\ufeff`.
- **The message**: `[FAIL] rule 7: skill-groups/common/scripts/renumber_rsdc.py L54 col 8 - U+FEFF ZERO WIDTH NO-BREAK SPACE: write \ufeff, or remove it`.

### 8. The Header Quote of a Staged File Is Not Changed

- **Rule**: For each staged Markdown file with a header quote, `depends_on.py check` gives `UNCHANGED` for each dependency.
- **Cause**: Only `depends_on.py record` writes the date and the fingerprint of a header quote.
  A fingerprint that is not correct can show that a person wrote it, or that a dependency changed after the record.
  A fingerprint that a person writes tells that a check passed, but possibly no check occurred.
- **Exceptions**: None.
- **Result**: WARN, because the hook cannot tell which of the two occurred.
- **Correct**: A staged file, and its dependencies did not change after `depends_on.py record` recorded them.
- **Incorrect**: A staged file with a fingerprint that a person wrote.
- **The message**: `[WARN] rule 8: skill-groups/common/references/glossary.md - [[ste-custom]] is CHANGED: read the change, then do "depends_on.py record"`.

### 9. The Line Endings of a Staged File Do Not Change

- **Rule**: A staged file that is in HEAD keeps the line endings of HEAD: CRLF stays CRLF, and LF stays LF.
- **Cause**: A script that reads a file as text and writes it again can change CRLF to LF.
  Then git shows each line of the file as changed.
- **Exceptions**: A commit that changes the line endings on purpose.
- **Result**: WARN.
- **Correct**: A file with CRLF at HEAD that has CRLF in the index.
- **Incorrect**: A file with CRLF at HEAD that has LF in the index.
- **The message**: `[WARN] rule 9: skill-groups/common/scripts/check_tasks.py - the line endings change from CRLF to LF: stage it again from the bytes of HEAD`.

### 10. The Task Files and Their Summary Agree

- **Rule**: When a commit changes a task file or the task summary, the hook operates `check_tasks.py --index`.
  The paths are `tasksDir` and `taskSummary` of `config.yaml`, or `tasks` and `dashboard/task-summary.md`.
- **Cause**: `task-rules.md` tells you to operate `check_tasks.py` after each change, but no check made sure that you did.
  With `--index`, the script reads the task files and the summary that the commit contains.
  Thus, a change that a different session did not stage does not stop your commit.
- **Exceptions**: When a path of `config.yaml` is not in the repository, the hook does not examine this rule.
  A problem in a file that you did not change also stops the commit, because the tasks must always agree.
- **Result**: The result that `check_tasks.py` gives.
- **Correct**: A commit that adds a table with the line `**表 1：資料**` before it.
- **Incorrect**: A commit that adds a table with no bold line before it.
- **The message**: The message that `check_tasks.py` gives, with the name of its rule doc, for example `[FAIL] check_tasks.md rule 28: …`, and below it, `Task 2: line 20 - no "**表 1：<name>**" line before the table`.

### 11. The Chore Files and Their Summary Agree

- **Rule**: When a commit changes a file in `chores/` or the chore summary, the hook operates `check_chores.py --index`.
  The path of the summary is `choreSummary` of `config.yaml`, or `dashboard/chore-summary.md`.
- **Cause**: The cause of rule 10, for the chores.
- **Exceptions**: When the path of the summary is not in the repository, the hook does not examine this rule.
  A problem in a file that you did not change also stops the commit.
- **Result**: The result that `check_chores.py` gives.
- **Correct**: A commit that changes a chore file, and its row of the summary gives the same title.
- **Incorrect**: A commit that changes the title of a chore file, and not its row of the summary.
- **The message**: The message that `check_chores.py` gives, with the name of its rule doc, for example `[FAIL] check_chores.md rule 7: …`, and below it, `alpha: row "第一個 chore", heading "第 1 個 chore"`.

### 12. The Checks of Each Changed Skill Pass

- **Rule**: When a commit changes a file of a skill, the hook operates `run_skill_checks.py --index --skip 3,6` for that skill.
  The skill is in a skill group of `skillGroups` in `config.yaml`, and the skill group is in the repository.
- **Cause**: The README.md of each skill gives the checks to do after a change, but no check made sure that you did them.
  With `--index`, the script examines the files that the commit contains.
  Thus, a change that a different session did not stage does not stop your commit.
  Rules 3 and 6 of `run_skill_checks.md` are not in this rule, because rules 8 and 4 do the same checks.
- **Exceptions**:
  - A skill group that is not in the repository, for example the `common` of a Forge, is not in this rule.
  - A skill group with no value, for example an empty `external`, is not in this rule.
  - This rule examines only the twins in the directories of the skills.
    The twins in `rules/`, `references/` and `templates/` are not in this rule: rule 15 examines them.
- **Result**: The result that `run_skill_checks.py` gives.
  A FAIL of a twin, of a test script, of a command of the checks block or of `lint_skill.py` stops the commit.
- **Correct**: A commit that adds a step to `SKILL.md` and to `SKILL-tw.md`.
- **Incorrect**: A commit that adds a step to `SKILL.md`, and not to `SKILL-tw.md`.
- **The message**: The message that `run_skill_checks.py` gives, with the name of its rule doc, for example `[FAIL] run_skill_checks.md rule 2: skill-groups/common/skills/imp-home/SKILL-tw.md - check_parity.py gives exit 1: correct the twin through the chinese skill`.

### 14. The Staged Markdown Files Follow md-style.md

- **Rule**: When a commit adds or changes a Markdown file, the hook operates `check_md_style.py --index`.
  The script examines the staged version of each Markdown file, and the section "Checks of check_md_style.py" of `md-style.md` gives its rules.
- **Cause**: A file that a person or an agent writes can have two sentences on a line, or a different fault of the style.
- **Exceptions**: The files in `skill-groups/external/` and `skill-groups/archived/` are not in this rule.
  The files in a directory of `archiveDirs` of `config.yaml` are also not in this rule.
  The hook gives each of these directories to `check_md_style.py` with `--skip`.
- **Result**: The result that `check_md_style.py` gives.
  A FAIL stops the commit, and a WARN does not.
- **Correct**: A commit of a Markdown file with one sentence on each line.
- **Correct**: A commit of `.github/dedi-arc/skills/old/README.md` with two sentences on one line, and `archiveDirs` gives `.github/dedi-arc`.
- **Incorrect**: A commit of a Markdown file with two sentences on one line.
- **The message**: The message that `check_md_style.py` gives, with the name of its rule doc, for example `[FAIL] md-style.md rule 1: a.md - reformat_md.py --mode clean changes the lines 3: ...`.

### 16. The Hook Operates the Test of a Changed Script of common

- **Rule**: When a commit changes a file of `common/scripts/` or `common/hooks/`, the hook operates the test of that file, and the test gives PASS.
  For `X.py`, `X.md` or `X-tw.md` in `scripts/`, the test is `scripts/test_X.py`, and when a test changed, the hook operates that test.
  For a file in `hooks/`, and for `commit_own.py`, `commit_own.md` and its twin, the test is `hooks/test_hooks.py`.
- **Cause**: A rule doc tells the person who changes a rule or a script to operate its test, but no hook, skill or chore did it.
  Rule 12 operates the tests of a changed skill, and this rule operates the tests of the scripts that are not in a skill.
- **Exceptions**: A file that has no test, for example `depends_on.py`.
  The tests that this rule operates do not operate this rule again.
  When `test_hooks.py` gave PASS on the same HEAD and with the same files in `hooks/` and `scripts/`, the hook does not operate it again.
  Each time that `test_hooks.py` gives PASS, it writes its key in the file `test_hooks.pass` in the git directory.
  The key is HEAD and the content of each file in `hooks/` and `scripts/` of the working tree.
- **Result**: FAIL when a test gives FAIL.
  The test examines the files that you changed, not the staged files, and `test_hooks.py` operates for approximately 4 minutes.
  Thus, operate `test_hooks.py` before the commit: then the commit does not operate it again.
- **Correct**: A commit that changes `scripts/save_step.py`, and `test_save_step.py` gives PASS.
- **Correct**: A commit that changes `hooks/hooks.py` after `test_hooks.py` gave PASS with this `hooks.py`.
  The hook writes `[SKIP] rule 16: test_hooks.py passed on this HEAD with these hooks/ and scripts/`.
- **Incorrect**: A commit that changes `scripts/new_task.py`, and `test_new_task.py` gives FAIL.
- **The message**: `[FAIL] rule 16: skill-groups/common/scripts/test_new_task.py fails: [FAIL] rule 1 correct - correct the script or its test, and commit again`.
