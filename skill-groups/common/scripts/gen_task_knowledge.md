# Task Knowledge Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-12-19`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-19`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: knowledge, rule doc, rule script, topic, wiki.

These rules tell how `gen_task_knowledge.py` writes the knowledge of each task in one table.
`gen_task_knowledge.py` is the rule script of these rules, and this file is its rule doc.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_gen_task_knowledge.py`: it examines the script against the examples of this file.
`task-rules.md` gives the format of the chapter `知識` of a task, and the script reads that format.

The chore `write-task-knowledge` puts the knowledge of the tasks into the wiki.
It uses the table to find the knowledge that is not in the wiki.
The script writes the table to `dashboard/task-knowledge.md`, and it changes no task.

Each rule gives a number, the rule, its cause, its exceptions, its result and examples.

## 1. The Script Operates at the Root of the Workspace

- **Rule**: The directory `tasks` and the file `dashboard/task-summary.md` are in the current directory.
- **Cause**: More than one workspace uses the script, and each workspace has its own tasks.
  Thus, the script cannot find the tasks from its own location.
- **Exceptions**: `--tasks-dir`, `--summary` and `--out` give other paths.
- **Result**: FAIL: the script writes no file.
- **Correct**: You run the script from the root of a Forge, and it reads the tasks of that Forge.
- **Incorrect**: You run the script from `dashboard/`.
- **The message**: `[FAIL] rule 1: tasks is not there: run the script from the root of the workspace, or give --tasks-dir and --summary`.

## 2. Each Task with Knowledge Has One Row

- **Rule**: The table has one row for each task that has an item or a `####` title in a section of its `知識`.
  The title of the task comes from table 3 of the summary.
  The largest task number is first, and the sub tasks of a task are below it, also with the largest number first.
- **Cause**: The newest tasks have the knowledge that is usually not in the wiki.
- **Exceptions**: A task that has only `—` in the three sections has no row.
- **Result**: The script prints the number of the rows.
- **Correct**: Task 10, Task 2, Task 2.2 and Task 2.1 are in this sequence.
- **Incorrect**: Task 2 is before Task 10.

## 3. A Cell Gives the Titles of Its Section

- **Rule**: Each of the three columns gives the `####` titles of its section, and each title is a link to its `####` in the task.
- **Cause**: Each `####` section is one topic, and the chore puts one topic into the wiki at a time.
- **Exceptions**: A section can have items and no `####`, because the task was made before that format.
  Then the cell gives the number of the items, with a link to the `###` section.
- **Result**: The cell has one line for each title, or `—` when the section has no knowledge.
- **Correct**: `[[Task 2#甲\|甲]]`.
- **Correct**: `[[Task 1#適合寫成新 topic\|2 項]]`, for a section with two items and no `####`.
- **Incorrect**: `—` for a section with two items and no `####`.

## 4. A Title That Is in the Wiki Has ✅

- **Rule**: A title has ✅ when the first item of its section starts with `- ✅`.
  The line below the title gives `→`, the link to the topic and, if the item gives it, the `§N` of the topic.
- **Cause**: The chore must not write the same knowledge again, and the link shows where the knowledge is.
- **Exceptions**: If the item has no Markdown link, the cell gives only ✅ and the title.
- **Result**: The title has ✅, and the chore ignores it.
- **Correct**: `✅ [[Task 2#乙\|乙]]<br>&emsp;→ [Topic B](obsidian://open?vault=W&file=b.md) §3`.
- **Incorrect**: The second item of the section starts with `- ✅`, and the title has ✅.
