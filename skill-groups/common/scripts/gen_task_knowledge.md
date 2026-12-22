# Task Knowledge Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-12-19`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-19`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: knowledge, rule doc, rule script, stale, topic, wiki.

These rules tell how `gen_task_knowledge.py` writes the knowledge of each task in one table.
`gen_task_knowledge.py` is the rule script of these rules, and this file is its rule doc.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_gen_task_knowledge.py`: it examines the script against the examples of this file.
`task-rules.md` gives the format of the chapter `知識` of a task, and the script reads that format.

The chore `knowledge-to-wiki` puts the knowledge of the tasks into the wiki.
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

## 2. Each Task Has One Row

- **Rule**: The table has one row for each task file, also when the task has no knowledge.
  The title and the status of the task come from table 3 of the summary.
  The largest task number is first, and the sub tasks of a task are below it, also with the largest number first.
- **Cause**: The table shows which tasks have no knowledge, and the status shows if such a task is complete.
  The newest tasks have the knowledge that is usually not in the wiki.
- **Exceptions**: None.
- **Result**: The script prints the number of the rows and the number of the tasks with knowledge.
- **Correct**: `| [[Task 3]] | <title> | ⬜ | — | — | — | — |`, for a task that has only `—` in the three sections.
- **Correct**: Task 10, Task 2, Task 2.2 and Task 2.1 are in this sequence.
- **Incorrect**: Task 2 is before Task 10.

## 3. A Cell Gives the Titles of Its Section

- **Rule**: Each of the three knowledge columns gives the `####` titles of its section, and each title is a link to its `####` in the task.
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

## 5. A Long Title Has More Than One Line

- **Rule**: When the title of a task is wider than 40, the script puts `<br>` in it, and no line is wider than 40.
  A Chinese character has a width of 2, and an ASCII character has a width of 1.
  The script puts the `<br>` after a mark, for example `：` or `，`.
  If the line has no mark after its first 20, the `<br>` is at a space.
  If it also has no space there, the `<br>` is between two characters.
  If possible, each line has a width of 12 or more.
- **Cause**: A long title makes its column wide, and then the knowledge columns are not sufficiently wide.
- **Exceptions**: The script does not divide an English word, a file name, inline code or a wikilink, also when it is wider than 40.
  The titles in the knowledge columns are links, and they have no `<br>`.
- **Result**: The Title column is not too wide, and the text of the title does not change.
- **Correct**: `封存 compile-skill 與 gen-rsdc-skill，<br>取消 Task 72`.
- **Incorrect**: `2<br>個缺口` and `Step<br>6`: a number stays on one line with its word.

## 6. The Column 知識更新 Shows If the Knowledge Is Stale

- **Rule**: The column gives the date in the first line of the knowledge chapter, which `knowledge_stamp.py` writes; it does not give the hour and the minute, which stay in the task.
  Before the date, it gives ✅ when the chapters 1 to 5 of the task did not change after the time in that line, and ⚠️ when they changed.
  When the chapter has no such line, the column gives `—`.
- **Cause**: The three knowledge columns do not show if a person or a skill examined the task, or if the task changed after that.
- **Exceptions**: A change of only the spaces, the table lines, the status icons or the comments does not count.
  A change of the status of the task, of the knowledge or of the log also does not count.
- **Result**: ⚠️ and `—` show the tasks that the skill `write-knowledge` must examine.
- **Correct**: `✅ 2026-12-22`, for a task that did not change.
- **Correct**: `⚠️ 2026-12-22`, after a change of the text of `2. 結論`.
- **Incorrect**: `⚠️ 2026-12-22`, after a change of only the log.
