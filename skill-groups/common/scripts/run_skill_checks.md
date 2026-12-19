# Skill Check Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: change tree, checks block, comment, header quote, hook, forward reference, gate, rule doc, rule script, staged, test script, twin, working tree.

These rules tell how `run_skill_checks.py` does the checks of a skill that a program can do.
`run_skill_checks.py` is the rule script of these rules, and this file is its rule doc.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_run_skill_checks.py`: it examines the script against the examples of this file.

The README.md of each skill gives the checks to do after a change.
Some of these checks are the same for each skill, and some are commands for only one skill.
Give the script the name of a skill, or the path of its directory:

```
python run_skill_checks.py imp-app check-md-deps
```

The script does rules 2 to 7 for each skill, in their sequence.
`--skip 3,6` tells the script not to do rules 3 and 6.
With `--index`, the script examines the files that the commit contains, and not the working tree.
It copies the staged files and `config.yaml` into a new temporary directory, does the checks there, and then removes the directory.
Rule 12 of `hooks.md` uses `--index --skip 3,6`.
The checks that are not for a program, for example `/check-skill`, stay in the README.md.

Each rule gives a number, the rule, its cause, its exceptions, its result and examples.
For each check, the script gives one line: `[PASS]` with the check, or a message.
After a `[FAIL]`, it gives the last lines of the check.
The last line gives the verdict.
A WARN does not change the exit status, and a FAIL makes it 1.

## 1. The Skill Is in a Skill Group

- **Rule**: Each name that you give is the name of a skill, or the path of the directory of a skill.
  The skill is in a skill group of `skillGroups` in `config.yaml`.
  The directory of the skill has a `README.md`.
- **Cause**: The script finds the checks of the skill in its `README.md`.
- **Exceptions**: The script skips a skill group of `skillGroups` that has no path, such as an empty `external:`.
- **Result**: FAIL.
  The script continues with the next skill.
- **Correct**: `python run_skill_checks.py imp-app`.
- **Incorrect**: `python run_skill_checks.py imp-hom`, and the name is not correct.
- **The message**: `[FAIL] rule 1: imp-hom - no skill group of skillGroups has this skill: give the name of a skill, or the path of its directory`.

## 2. Each Twin Passes check_parity.py

- **Rule**: For each file `X-tw.md` in the directory of the skill, `X.md` is adjacent to it, and `check_parity.py --en X.md --tw X-tw.md --keep` gives the exit status 0.
  `--keep` gives the list `skill-groups/common/references/tw-keep-english.md`.
- **Cause**: The name of a file tells that it is a twin.
  Thus, the README.md does not give a list of the twins, and the script finds each twin.
- **Exceptions**: The script does not examine a file in `__pycache__` or in `node_modules`.
- **Result**: FAIL.
  When `check_parity.py` gives the exit status 0 and a `[WARN]` line, the result is WARN, with the number of warnings and the first warning.
- **Correct**: `SKILL-tw.md` has the same lines, headings and code as `SKILL.md`.
- **Incorrect**: You add a step to `SKILL.md`, and not to `SKILL-tw.md`.
- **The message**: `[FAIL] rule 2: skill-groups/common/skills/imp-app/SKILL-tw.md - check_parity.py gives exit 1: correct the twin through the chinese skill`.

## 3. The Header Quote of the README Has No Change

- **Rule**: `depends_on.py check --config config.yaml` on the `README.md` of the skill gives the exit status 0.
  Then the check gives UNCHANGED for each file of its header quote.
- **Cause**: When a file of the header quote changes, the skill can be incorrect.
  With `--config`, a header quote can name a value of `config.yaml`, as `{skillGroups.common}` in a skill of a Forge.
  You must read the change before you record the file again.
- **Exceptions**: None.
- **Result**: WARN when a file changed or has no record.
  FAIL when the header quote has an error, and `depends_on.py check` gives the exit status 2.
  Rule 8 of `hooks.md` also examines the header quote at a commit.
- **Correct**: Each line that `depends_on.py check` gives starts with `[UNCHANGED]`.
- **Incorrect**: `skill-writing.md` changed after the README.md recorded it.
- **The message**: `[WARN] rule 3: skill-groups/common/skills/imp-app/README.md - 1 dependency(ies) changed or have no record: read each change, and then record it with depends_on.py record`.

## 4. The Test Scripts of the Skill Pass

- **Rule**: When the directory of the skill has a `test_*.py` file or a `test_*.js` file, `run_tests.py` on that directory gives the exit status 0.
- **Cause**: A test script examines a script of the skill.
  `run_tests.md` gives the rules of `run_tests.py`.
- **Exceptions**: A skill that has no test script has no line for this rule.
- **Result**: FAIL when `run_tests.py` gives a FAIL.
  WARN when it gives a WARN.
- **Correct**: `test_setup_target.py` gives `11 of 11 cases passed`.
- **Incorrect**: You change a message of `setup_target.py`, and not its test script.
- **The message**: `[FAIL] rule 4: skill-groups/common/skills/imp-app - run_tests.py gives exit 1: run it alone, and read its [FAIL] lines`.

## 5. Each Command of the Checks Block Ends with Exit Status 0

- **Rule**: The `README.md` of a skill can have one checks block: a code block that starts with the line ` ```checks `.
  Each line of the block is one command, and the script runs it from the root of the workspace.
  `{python}` in a command is the Python of the script, and `{skill}` is the directory of the skill.
  A line that starts with `#` is a comment.
  Each command gives the exit status 0.
- **Cause**: Some checks are only for one skill, for example `check_rsdc.py` on its design document.
  When the command is in the block, the script runs it, and you do not type it.
- **Exceptions**: A skill that has no checks block has no line for this rule.
- **Result**: FAIL when a command gives a different exit status, or does not end in the time that `--timeout` gives.
  Also FAIL when the README.md has two checks blocks, or a block that has no last line ` ``` `.
- **Correct**: `{python} skill-groups/common/scripts/check_rsdc.py --rsdc {skill}/references/ReviewPage-RSDC.md` gives the exit status 0.
- **Incorrect**: The command gives the path of a file that is not there, and the exit status 2.
- **The message**: `[FAIL] rule 5: skill-groups/common/skills/asd-ste/README.md:290 - the command gives exit 2: {python} skill-groups/common/scripts/check_rsdc.py --rsdc {skill}/references/Review-RSDC.md`.

## 6. The Change Tree Has No Missing File

- **Rule**: `check_change_tree.py --files` with the changed files gives no FAIL and no WARN.
  The changed files are the files that you give with `--files`.
  Without `--files`, they are the files that `git status` gives in the directory of the skill.
  With `--index`, they are the staged files in the directory of the skill.
- **Cause**: When you change a file of the change tree, you must also change the files that go with it.
  The check tells you at the time of the change, before the hook of a commit stops it.
- **Exceptions**:
  - When the skill has no changed file, the script gives `[INFO]`, and it does not run `check_change_tree.py`.
  - `git status` also gives the changes of a different session.
    Thus, give `--files` when a different session changes the same skill.
- **Result**: WARN when `check_change_tree.py` gives a WARN.
  FAIL when it gives a FAIL.
- **Correct**: You change `setup_target.py` and the line of the Dataflow of the README.md that runs it.
- **Incorrect**: You change `SKILL.md` of a skill that has a twin, and not `SKILL-tw.md`.
- **The message**: `[WARN] rule 6: skill-groups/common/skills/imp-app - check_change_tree.py gives a WARN for 1 changed file(s): change each file that it names, or tell why not in the commit message`.

## 7. The Lint Rules of check-skill Pass

- **Rule**: `lint_skill.py` of the check-skill skill gives no FAIL for the skill.
  `lint_skill.md` gives the rules of `lint_skill.py`.
- **Cause**: `lint_skill.py` examines the rules of a skill that a program can examine, for example a step that commits with no gate.
  When the script runs it, a commit that changes a skill also runs it, through rule 12 of `hooks.md`.
- **Exceptions**: `lint_skill.py` can give many WARN lines, for example for each forward reference.
  Thus, the script gives one WARN line with their number, and you run only `lint_skill.py` to read them.
- **Result**: FAIL for each FAIL of `lint_skill.py`.
  WARN when `lint_skill.py` gives a WARN.
- **Correct**: `lint_skill.py imp-app` gives `[PASS]` for each rule.
- **Incorrect**: A step of the skill names `AskUserQuestion`, a tool of one agent.
- **The messages**:
  - `[FAIL] rule 7: lint_skill.md rule 11: skill-groups/common/skills/imp-app/SKILL.md:80 - AskUserQuestion is a tool of one agent: write the action, for example "ask the user"`.
  - `[WARN] rule 7: skill-groups/common/skills/imp-app - lint_skill.py gives 2 WARN: run it alone, and read them`.
