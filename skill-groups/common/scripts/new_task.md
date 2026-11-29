# New Task Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-27`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-27`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: fetch, placeholder, rule doc, rule script.

These rules tell how `new_task.py` makes the file of a new task or of a new sub task.
`new_task.py` is the rule script of these rules, and this file is its rule doc.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_new_task.py`: it examines the script against the examples of this file.
`task-rules.md` tells you to make each new task with `new_task.py`.

Each clone of an agency adds tasks, and other sessions add tasks to the same working tree.
Thus, the number of a new task must be a number that no clone and no session used.
The script fills the number, the title, the status 尚未開始, the dates and, with `--why`, the cause into `Task-tmp.md`.
You fill the other placeholders, and rule 25 of `check_tasks.md` finds each placeholder that stays.
You also add the rows of the task to the summary.

Each rule gives a number, the rule, its cause, its exceptions, its result and examples.
When the script stops, it gives the number of the rule and how to continue.
Each result is FAIL: the script makes no file.

## 1. The Title Has No |

- **Rule**: The title that `--title` gives is not empty, and it has no `|` and no line break.
- **Cause**: The title goes into the heading of the file and into a cell of the summary.
  A `|` divides a cell of a table into two cells.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `--title "new_task.py 做出新 task 的檔"`.
- **Incorrect**: `--title "做檔 | 取號"`.
- **The message**: `[FAIL] rule 1: the title "做檔 | 取號" is empty or has "|": write a title with no "|"`.

## 2. The Script Fetches origin First

- **Rule**: Before the script finds the number, it fetches `origin`.
- **Cause**: A different clone can publish a task in a snapshot on `origin/main`.
  Without the fetch, the local `origin/main` does not have that number, and the new task can get it again.
- **Exceptions**: `--no-fetch` stops the fetch.
  Use it only when the fetch cannot operate, and when you know that no other clone added a task.
- **Result**: FAIL when the fetch does not complete.
- **Correct**: The fetch completes, and the script continues.
- **Incorrect**: The computer has no network, and you do not give `--no-fetch`.
- **The message**: `[FAIL] rule 2: git fetch origin did not complete - <the message of git>: try again, or give --no-fetch if you know that no other clone added a task`.

## 3. The Number Comes after the Largest Number

- **Rule**: The number of a new task is the largest number of a task plus 1.
  The script finds the numbers in the directory of the task files, on `origin/main` and on the `空號：` line of the summary.
  With `--parent N`, the new task is a sub task of Task N, and its number is N.M.
  M is the largest number of a sub task of Task N plus 1, from the same three places.
- **Cause**: `task-rules.md` tells you not to use a number again.
  A number on `origin/main` or on the `空號：` line has no file in this directory, but a task has it.
- **Exceptions**: None.
- **Result**: FAIL when Task N of `--parent N` has no file in the directory.
- **Correct**: The directory has Task 1 to Task 3, `origin/main` also has Task 4, the line is `空號：5。`, and the new task is Task 6.
- **Incorrect**: `--parent 9`, and the directory has no `Task 9.md`.
- **The message**: `[FAIL] rule 3: Task 9 has no file in tasks: give the number of a task that is there`.

## 4. The Script Does Not Write over a File

- **Rule**: The script makes the file only when no file has its path, as `cp -n` does.
  Then it reads the file again and compares it with the text that it wrote.
- **Cause**: A different session can make a task with the same number after the script finds the number.
  If the script writes over that file, the work of the other session goes away.
- **Exceptions**: `--dry-run` writes no file, and gives only the number and the path.
- **Result**: FAIL.
  Do the script again: it finds the next number.
- **Correct**: No file has the path `tasks/Task 6.md`, and the script makes it.
- **Incorrect**: A different session made `tasks/Task 6.md` after the script found the number 6.
- **The message**: `[FAIL] rule 4: tasks/Task 6.md is there already: a different session made it - run the script again`.
