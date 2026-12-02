# Own Commit Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-27`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-27`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: blob, branch, byte, bytes, hook, index, line ending, line endings, rule doc, rule script, snapshot, snapshots, staged, working tree.

These rules tell how to commit only your changes when other sessions change the same working tree.
`commit_own.py` is the rule script of these rules, and this file is its rule doc.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_hooks.py` in the `hooks` directory.
It examines the script against the examples of this file.
`task-rules.md` and `chore-rules.md` tell you to commit with `commit_own.py`.

Other sessions can change the same files at the same time.
They can also stage their files, or make a commit, while you prepare your commit.
`commit_own.py` stages a blob for each of your files and commits it with `git commit`, thus the git hooks of `hooks/hooks.md` examine the commit.

Each rule gives a number, the rule, its cause, its exceptions, its result and examples.
When the script stops, it gives the number of the rule and how to continue.
Each result is FAIL: the script makes no commit, and the index does not keep your paths.

## 1. The Index Is Empty Before the Commit

- **Rule**: Before the script stages your files, the index has no staged file.
- **Cause**: A different session can stage its files.
  Then a commit contains them with your files.
- **Exceptions**: None.
- **Result**: FAIL.
  Wait for the commit of the other session, then do the script again.
- **Correct**: The index is empty, and the script stages only your files.
- **Incorrect**: A different session staged `dashboard/skills.md`, and your commit contains it.
- **The message**: `[FAIL] rule 1: the index is not empty - a different session staged dashboard/skills.md: wait for its commit, then try again`.

## 2. The Commit Is on the Work Branch

- **Rule**: The branch of the commit is the `workBranch` of the `config.yaml` at the root of the workspace.
- **Cause**: Each clone of an agency has its own work branch, and the local `main` contains only snapshots.
  Rule 5 of `hooks/hooks.md` also stops such a commit, but this script stops before it stages a file.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: A commit on `m1`, when `workBranch` is `m1`.
- **Incorrect**: A commit on `main`.
- **The message**: `[FAIL] rule 2: the branch is main, not m1: do "git switch m1"`.

## 3. Give Each of Your Files with --file or with --edits

- **Rule**: Give each file with `--file` or with `--edits`:
  - `--file PATH` when the file in the working tree has only your changes.
    For example, a new file, a file that only you change, or a file that you removed.
  - `--edits FILE` when other sessions can also change the file.
    The JSON file gives your changes, as pairs of a text at HEAD and the text that replaces it.
    The script makes the blob from the file at HEAD with only these changes.
  - Always use `--edits` for `dashboard/task-summary.md`, for `dashboard/chore-summary.md`, and for the file of a task that has sub tasks.
  - In a repository that has no commit, each file is new: give each file with `--file`.
- **Cause**: A different session can add a row to such a file before you commit.
  With `--file`, your commit contains that row.
  The script makes each blob from the bytes of the file, thus the line endings stay as they are.
- **Exceptions**: None.
- **Result**: FAIL when you give the same path with `--file` and with `--edits`.
  Also FAIL when a `--file` path is not in the working tree and not at HEAD.
  Also FAIL when you give `--edits` in a repository that has no commit.
- **Correct**: `--edits` for `dashboard/task-summary.md`, with only the row of your task.
- **Incorrect**: `--file dashboard/task-summary.md`, when a different session changed a row of it.
- **The message**: `[FAIL] rule 3: dashboard/task-summary.md: give a path with --file or with --edits, not with the two`, or `[FAIL] rule 3: a.txt: the repository has no commit yet, thus each path is new: give it with --file, not with --edits`.

## 4. Each Edit Is Found Once, and Is in the Working Tree

- **Rule**: The first text of each pair occurs one time in the file at HEAD.
  The second text of each pair is in the file in the working tree.
- **Cause**: If the first text occurs more than one time, the script cannot tell which part to change.
  If the second text is not in the working tree, you did not make the change, or the text of the pair is not correct.
- **Exceptions**: None.
- **Result**: FAIL.
  Give more of the text around the change, or make the change first.
- **Correct**: `["| [[Task 158.6]] | ... | ⬜ | — |", "| [[Task 158.6]] | ... | 🔄 | — |"]`, which occurs one time.
- **Incorrect**: `["⬜", "🔄"]`, which occurs many times.
- **The message**: `[FAIL] rule 4: dashboard/task-summary.md: edit 1: its first text is 12 times in the file at HEAD, not once: give more of the text around it`.

## 5. The Commit Comes Directly after the Check of HEAD

- **Rule**: The script records HEAD before it stages the blobs.
  It does the commit only when HEAD did not change, and when the index holds only your paths.
  In a repository that has no commit, there is no HEAD: the script does the commit only when there is still no HEAD.
  When HEAD changed, when the index holds a different path, or when `git commit` does not complete, the script removes your paths from the index.
- **Cause**: A different session can make a commit between your check and your commit.
  Then your blobs do not start from the HEAD that you examined.
  A command that you do on a different line does not stop the commands after it.
  A different session can also stage a file after the check of rule 1, and `git commit` commits all the index.
- **Exceptions**: None.
- **Result**: FAIL.
  Do the script again.
- **Correct**: The script stages the blobs and commits them, and HEAD did not change.
- **Incorrect**: A different session made a commit after the check, and your commit removes its change.
- **The message**: `[FAIL] rule 5: HEAD moved while the blobs were staged: try again`, or `[FAIL] rule 5: a different session staged zz-other.txt while the blobs were staged: wait for its commit, then try again`.
