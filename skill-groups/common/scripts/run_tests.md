# Test Run Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-27`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-27`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: hook, rule doc, rule script, test script, working tree.

These rules tell how `run_tests.py` runs the test scripts of the skill groups.
`run_tests.py` is the rule script of these rules, and this file is its rule doc.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_run_tests.py`: it examines the script against the examples of this file.

A test script examines a script against the correct and incorrect examples of its rule doc, or against its own examples.
The test script is in the same directory as the script that it examines, and its name is `test_` and the name of that script.
For example, `test_check_tasks.py` examines `check_tasks.py` against `check_tasks.md`.
Run `run_tests.py` after you change a script that has a test script, or its rule doc.

Each rule gives a number, the rule, its cause, its exceptions, its result and examples.
For each test script, the script gives one line: `[PASS]` with the path and the time, or a message.
After a `[FAIL]`, it gives the last lines of the test script.
The last line gives the verdict.
A WARN does not change the exit status, and a FAIL makes it 1.

## 1. The Script Finds Each Test Script

- **Rule**: The script runs each `test_*.py` file and each `test_*.js` file in each skill group of `skillGroups` in `config.yaml`.
  It runs a `test_*.py` file with its own Python, and a `test_*.js` file with `node`.
  A path that you give tells the script to run only that test script, or only the test scripts in that directory.
- **Cause**: When a new test script is in a skill group, the script runs it, and you do not change a list.
- **Exceptions**:
  - A skill group that is not in the workspace, for example the `common` of a Forge, is not in the run.
    The workspace of that skill group runs its test scripts.
  - The script does not run a test in `experiment/`, because `experiment/` is not a skill group.
- **Result**: FAIL when the script finds no test script, or when a path that you give is not a file or a directory.
  Also FAIL when `node` is not on the PATH for a `test_*.js` file.
- **Correct**: `python run_tests.py skill-groups/common/scripts/test_check_tasks.py`.
- **Incorrect**: `python run_tests.py skill-groups/common/scripts/test_check_task.py`, and the name of the file is not correct.
- **The messages**:
  - `[FAIL] rule 1: skill-groups/common/scripts/test_check_task.py - there is no such file: give the path of a test script`.
  - `[FAIL] rule 1: skill-groups/common/skills/imp-home/scripts/test_hub.js - node is not on the PATH: install Node, or run the test on a computer that has it`.

## 2. Each Test Script Ends with Exit Status 0

- **Rule**: The exit status of each test script is 0.
- **Cause**: Each test script gives the exit status 1 when an example gives an incorrect result.
  The script must not read the text of each test script, because each test script gives its text in a different format.
- **Exceptions**: A test script that cannot apply to the workspace gives `[SKIP]` and the exit status 0.
  For example, `test_hooks.py` does this in a Forge.
- **Result**: FAIL.
- **Correct**: `test_check_tasks.py` gives `43 of 43 cases passed` and the exit status 0.
- **Incorrect**: You change a message in `check_tasks.py`, and not in `check_tasks.md`.
  `test_check_tasks.py` gives `[FAIL] rule 23 incorrect` and the exit status 1.
- **The message**: `[FAIL] rule 2: skill-groups/common/scripts/test_check_tasks.py - exit 1 in 5.4 s: run it alone, and read its [FAIL] lines`.

## 3. Each Test Script Ends in the Time Limit

- **Rule**: Each test script ends in the time that `--timeout` gives.
  The default is 600 seconds.
- **Cause**: A test script that does not end stops the run, and a commit waits for the run.
  Rule 12 of the hooks operates it through rule 4 of `run_skill_checks.py`.
- **Exceptions**: None.
- **Result**: FAIL.
  The script stops the test script and continues with the next one.
- **Correct**: `test_hooks.py` makes a clone of the workspace and ends in approximately 30 seconds.
- **Incorrect**: An example of a test script waits for an input that does not come.
- **The message**: `[FAIL] rule 3: skill-groups/common/hooks/test_hooks.py - it did not end in 600 s: find the case that stops, or give a larger --timeout`.

## 4. A Test Script Does Not Change the Working Tree

- **Rule**: A test script writes only in a temporary directory that it makes.
  The script compares the paths that `git status` gives before and after each test script.
  A path that is new in the second list is a change of the test script.
- **Cause**: The working tree contains the work of the user and of other sessions.
  If a test script changes a file, that change can go into a commit.
- **Exceptions**: A different session can change a file while the test script runs.
  Thus, the result is WARN, and you must find which one changed the file.
- **Result**: WARN.
- **Correct**: `test_new_task.py` makes its git repositories in a temporary directory, and removes the directory at the end.
- **Incorrect**: A test script makes `tasks/Task 6.md` in the working tree.
- **The message**: `[WARN] rule 4: skill-groups/common/scripts/test_new_task.py - tasks/Task 6.md changed while the test ran: make the test write only in a temporary directory, or, if a different session changed it, do not change the test`.
