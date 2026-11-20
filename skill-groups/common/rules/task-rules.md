# Task Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-10-18`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-15`  `d7c1ecdbb1c5`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: answer, blob, bold, bug, build, chapter, character, chore, column, command, commit, content, day, directory, document, feature, file, format, hash, heading, hunk, icon, indent, index, legend, line, link, list, list marker, lowercase, note, paragraph, path, prefix, pull request, question, rendering, repository, root, section, sentence, server, session, shell, skill, stage, status, subject, subtable, summary, table, template, term, test case, text, title, topic, tree line, twin, URI, URL, user, vault, wikilink, word, work item, workspace.

These rules tell how to write the tasks of a workspace, and how to keep their summary table.
A task is work that continues after one session, and that becomes complete.
Work that you must do again each time that a condition occurs is a chore, not a task.
[chore-rules.md](chore-rules.md) tells how to write a chore.

## Files

- **Each workspace keeps its tasks in the directory `tasks/` at its root, in one file for each task.**
  The name of the file is `Task N.md`: the word `Task`, a space, and the number of the task.
  In the file, write the current state of the task and the files that the task changes.
  Then a session that did not start the task can continue it.
- **The summary table is in `dashboard/task-summary.md` at the root of the workspace, not in `tasks/`.**
  It has an opening paragraph and four sections, with table 1, table 2, table 3 and the legend of the status icons.
  Read table 1 and table 2 first.
  Then open only the task that you need.
- **A workspace can keep its tasks in a different directory, for example in its vault.**
  Then set `tasksDir` in `config.yaml`.
- **A workspace can also keep the summary table in a different file.**
  Then set `taskSummary` in `config.yaml`.
  The summary table can be in a directory that is not the directory of the tasks.
  You can set one of the two values, or the two values.
  If the root of the vault of the tasks is not the root of the workspace, also set `vaultDir`.
  `AGENTS.md` gives the paths and the command of the check with these values.
- **A workspace keeps only its own tasks.**
  A task records the work on the files of its own workspace.
  A workspace can refer to the tasks of a workspace if it uses the skill group of that workspace.
  A workspace does not refer to the tasks of a workspace that uses its skill group.
- **Write each task file in Traditional Chinese (繁體中文).**
  Keep in English each term that [tw-keep-english.md](../references/tw-keep-english.md) gives, as a TW twin does.
  A task file has no TW twin.
  The names of the chapters and the words of the Status item are in Chinese, and `check_tasks.py` reads them as they are.
- **`check_tasks.py` gives a warning for each Flagged rendering of that list in a task file.**
  The warning does not change the result of the check.
  If a task file is about renderings, put the line `<!-- keep-english: off -->` below its heading, and the check ignores the file.
  If one line is about a rendering, put `<!-- keep-english: ok -->` on that line, after its list marker.

## Links

- **Use a wikilink for a link to a task or to a different note, for example `[[Task 2]]`.**
- **Use a Markdown link for a link to a program, a skill, a rule or a document in the repository.**
  Give the path from the directory of the task file.
  These files frequently have the same name, as `SKILL.md` and `README.md` do, and a wikilink can go to an incorrect file.
- **Use a Markdown link with the full URL for a commit, a pull request, a build or a work item.**
  These items are on a server, for example Azure DevOps.
  A test case, a bug and a feature are also work items.
  Thus, each number of an item on the server has a link.
- **The text of the link is the short hash or the number.**
  An example is `[a798480e68](https://<server>/<repository>/commit/<full hash>)`.
  The URL contains the full hash of the commit.
  A commit can be only in a local repository.
  Then write its short hash without a link, and write that it is not on the server.
- **To refer to a task of a different workspace, write `Task N @ <workspace>` as text, for example `Task 62 @ SkillsGestalt`.**
  Do not write a link to it.
  A wikilink finds a file only in the vault of its workspace.
  A Markdown link to a different repository breaks if the two repositories are not adjacent.
- **In the summary table, do not write a link with a different text, as `[[Task N|text]]`.**
  The table uses `|` to divide its columns.

## Numbers

- **Give a new task the number after the largest number that the workspace used.**
  This number can be on the `空號：` line of the summary table.
- **Do not use a number again.**
  If a task moved to a different workspace, no file in this workspace has its number, and that is not an error.
  If you use the number again, the commits that start with its prefix refer to two tasks.
- **When a task or a sub task moves to a different workspace, add its number to the `空號：` line.**
  The line is below the legend of the summary table, for example `空號：18.1、18.3、28。`.
  Write each number one time, and put `、` between the numbers.
  Also write one sentence that tells that a task on the line moved to a different workspace, and that no task uses its number again.
  If all numbers have a file, do not write the line.
- **`check_tasks.py` makes sure that each number from 1 to the largest number has a file or is on the line.**
  A number that has a file is not on the line.

## Sub Tasks

- **A task can have sub tasks, each in a file `Task N.M.md`.**
  The heading of a sub task is `# Task N.M - 標題`, and its wikilink is `[[Task N.M]]`.
  In each task, M starts at 1, and the rules of the numbers apply to it too.
- **Only the number shows that a sub task is a part of its task.**
  Do not add a line for it.
  The Depends on item of a task does not give its sub tasks.
- **A sub task has the same format as a task**: make it from Task-tmp.md too.
- **Write the content of a sub task only in the sub task.**
  Also write its subsequent records only there.
  The task keeps only the list of its sub tasks, and the rules and decisions for all of them.
  Each item of the list is one line: the link, the status icon and the title, for example `- [[Task 32.1]] ✅ DFD`.
- **When the status of a sub task changes, change its Status item and its icon in the summary table.**
  Also change its icon in the list of its task.

## The Summary Table

- **The summary file has three tables.**
  Table 1 gives only the tasks that have 🔄: the tasks that you started and did not complete.
  Table 2 gives the tasks that have ⬜ or 🔄, in its subtables: the tasks that you did not complete.
  Thus, a task that has 🔄 is in table 1 and in table 2.
  Table 3 gives all the tasks.
  The tables are in the sequence of their numbers.
- **The summary file has four `##` sections, in this sequence: `## 1. 正在進行的`, `## 2. 尚未完成的`, `## 3. 所有 Task` and `## 4. 圖例`.**
  `1. 正在進行的` contains table 1.
  `2. 尚未完成的` contains the subtables of table 2.
  `3. 所有 Task` contains table 3.
  `4. 圖例` contains the legend of the status icons and the `空號：` line.
  Put the legend directly below the heading of `4. 圖例`.
- **Before table 1 and table 3, write the number and the name of the table in a bold line.**
  The names are `**表 1：正在進行的 task**` and `**表 3：所有 task**`.
  `check_tasks.py` finds table 1 with its line, thus do not change it.
  Table 2 has no bold line of its own: each subtable of table 2 has its own bold line.
- **Table 1 and each subtable of table 2 have the columns `Task`, `Title`, `Status` and `Depends on`.**
  Table 3 has the columns `Task`, `Raised`, `Title`, `Status` and `Depends on`.
- **A row of table 1 or of table 2 is a row of table 3 without the column `Raised`.**
  Keep the rows in the sequence of table 3.
- **Above a sub task, put the row of its task, in the same table.**
  Do this also if that task has a different status.
  In each table, the last sub task of each task has the tree line `└─`, and the other sub tasks have `├─`.
  If no task has 🔄, keep the bold line and the first two rows of table 1.
  If table 2 has no task, it has no table.
- **Table 2 puts the tasks into groups, with one subtable for each group.**
  Before a subtable, write its number and its title in a bold line: `**表 2.N：<title>**`.
  Give the subtables the numbers 2.1, 2.2, 2.3 and more, and put them in this sequence.
  A sub task is in the subtable of its task.
  Each subtable has one or more rows.
- **When you add a row to table 2, examine all the subtables again.**
  You can add, merge or divide a subtable, or change its title.
  Then give the subtables the numbers from 2.1 again, and move the rows to their subtables.
- **When you add a task, add its row at the top of table 3, because the newest task is first.**
  If its status is ⬜, also add its row to its subtable of table 2.
  If its status is 🔄, also add its row to table 1 and to table 2.
- **When you change a row of table 3, change the same row in table 1 and in table 2.**
  When the status of a task changes, put its row in each table of its new status.
  Remove its row from the other tables.
  If its new status is 完成 or 取消, remove its row from table 1.
  In table 2, move its row after the other rows of its subtable.
  If a table has a sub task of that task, keep the row of the task in that table.
- **Table 2 keeps a completed or canceled task for two days.**
  These days are the day of the last day section in its `7. 日誌`, and the next day.
  In the subtable of its topic, put its row after the rows of the tasks that are not complete.
  If that subtable is not there, make it again.
  A sub task of a task that is not complete stays directly below that task.
- **Each time that you change the summary file, remove the row of each completed or canceled task after its two days.**
  `check_tasks.py` gives a warning for such a row.
- **Put the rows of the sub tasks directly below the row of their task, in the sequence of their numbers.**
  Before the link of a sub task, put a tree line.
  For the last sub task, write `└─ [[Task N.M]]`.
  For each other sub task, write `├─ [[Task N.M]]`.
  When you add a sub task, change the `└─` of the row that was the last one to `├─`.
  In the Depends on column, do not put a tree line before a link.
- **The Depends on column gives the links of the Depends on item, each with the current icon of its task**, for example `[[Task 1]] ✅`.
- **When the status of a task changes, change its Status item and its icon in the table.**
  Also change its icon in the Depends on column of each row that has a link to it.
- **The status icons are ⬜ for 尚未開始, 🔄 for 進行中, ✅ for 完成, and ⊘ for 取消.**
  The legend below the table gives them.
- **Use 取消 when you stop a task and do not complete it.**
  In the Status item, give the cause, for example `取消——改由 [[Task 7]] 處理`.
  Keep the file of the task and its row in the table.
  Examine each task that has a link to it in its Depends on item.
  If you cannot do that task now, change its Depends on item.

## The Task File

### Template

- **Make each task file from [Task-tmp.md](../templates/Task-tmp.md).**
  Replace each `{NAME}` of the template with its value.
  The template gives the head of the file, the seven `##` chapters and their `###` sections, in their sequence.

### Head

- **The head of the file has five items, in this sequence: Status, Goal, Raised, Depends on and Related.**
  Write each item as a bold line, for example `**Status**：`.
  Below it, put a list, or for Related, a table.
  Put an empty line after each list and after the table.
- **The Status list has only one item: the status and the state of the work, in one line.**
  An example is `- 進行中——「規劃」已收集資料，還沒問使用者`.
  The state of the work tells how much of the work you did.
  When the task is complete, it gives a short result, and when you stop the task, the cause.
  Put the other information in `2. 結論`, in `3. 規劃`, in `4. 要做的` and in `7. 日誌`.
- **The Goal list gives the results that the task must have when it is complete.**
  Write one item for each result.
  If a result has parts, write each part as a sub item below the item of that result.
  The `{GOAL_PART}` line of the template shows a sub item.
  Do not put a sub item below a sub item.
  If a result has no parts, remove the `{GOAL_PART}` line below its item.
- **The Raised list has one item: the date and the cause of the task.**
  An example is `- 2026-11-18，…`.
- **In the Depends on list, write only the tasks that must be complete before this task.**
  Before they are complete, you cannot do this task, or you must do its work again.
  Write one item for each task, with only its link.
  If no task must be complete first, write the item `- —`.
  The list gives only the tasks of the same workspace.
- **In the Related table, write the tasks that have only a relation to this task.**
  The table has the columns `Task` and `Reason`, and one row for each task.
  In `Task`, write `[[Task N]] - <title>`, with the title that table 3 of the summary gives.
  In `Reason`, write the relation.
  Also write there a task of a different workspace that must be complete first, as `Task N @ <workspace> - <title>`.
  If no task has a relation to this task, write the item `- —`, and no table.

### Chapters

- **The seven `##` chapters have the numbers 1 to 7 and the names of the template, in this sequence.**
  If a chapter has no content, write `—` in it.
  Do not remove the chapter.

### `1. 背景`

- **In `1. 背景`, give the cause of the task and the state before the work.**
  Give the files and the numbers that the task is about.
  Then a session that did not start the task can continue it.
  Do not write the result or the work here: write them in `2. 結論`, in `3. 規劃` and in `7. 日誌`.

### `2. 結論`

- **In `2. 結論`, give the result of the task in short items.**
  Tell which work the task did, and the result of each part.
  Tell the changes that the task made, and the problems that stay.
  For more information, give the topic of `7. 日誌` that has it.
  When `7. 日誌` changes, make `2. 結論` agree with it.
  If the task has no result at this time, write `—`.
- **In `2. 結論`, use a table for each part that a table can show.**
  For example, give the runs, the changes and the problems in tables.

### `3. 規劃`

- **In `3. 規劃`, prepare the work before you do it.**
  First, collect sufficient data.
  Then, write questions to the user until the work is clear.
  Use the four `###` sections of the template.
  They give the data to collect, the data that you collected, the questions and the answers.
  Write `4. 要做的` after you have all the answers.
- **Start each item of the data to collect and of the questions with an icon, as a step of `4. 要做的` does.**
  An item is ✅ when you collected its data or the user answered it.
  It is ⊘ when you do not collect it or do not ask it, and the reason follows it.

### `4. 要做的`

- **In `4. 要做的`, write each item as `- ⬜ Step N - <work>`, with the steps in their sequence.**
  When you start a step and do not complete it, change ⬜ to 🔄.
  When a step is complete, change the icon to ✅.
  When the user cancels a step, change the icon to ⊘, and write the reason after the step.
- **In a task file, do not write `[ ]` or `[x]` at the start of a list item.**
  Obsidian shows such an item as a check box, and it shows a completed item with a line through it.
  Use ⬜, 🔄, ✅ and ⊘: they are the icons of the summary table.
  `check_tasks.py` fails a task file that has such an item.
- **Each step must be clear before you do it.**
  A clear step gives the files to change, the changes, and the checks to do after them.
  It also gives where to record its results.
  If a step is not clear, go back to `3. 規劃`.
  Write questions to the user until each step is clear.

### `5. 驗證`

- **In `5. 驗證`, tell how to make sure that the task is complete.**
  Give the checks to do and the result that each check must show.
  When you do a check, write its result after it.
  If a check does not give its result, the task is not complete.

### `6. 知識`

- **In `6. 知識`, write the information from this task that you can write into a topic of `write-topic`.**
  Use the three `###` sections of the format.
  In `適合寫成新 topic`, give the title, the content and the source of a new topic.
  In `適合併進現有 topic`, give the topic and the information to add to it.
  In `不算知識`, give the facts that are only for this work, for example the path of one file.
  Also give there a problem of a tool, which a different task must repair.
- **Do not put `#`, `^`, `[`, `]` or `|` in the title of a new topic.**
  The title is the name of the topic file.
  In Obsidian, a link cannot find a file that has one of these characters in its name.
- **When you write an item of `6. 知識` into a topic, put ✅ before it and a link to the topic.**
  If the topic is in the vault of the task file, use a wikilink, for example `[[<Title>]]`.
  If the topic is in a different vault, use a Markdown link to an Obsidian URI, for example `[<Title>](obsidian://open?vault=<vault>&file=<path>)`.
  `<vault>` is the name of the vault directory, and `<path>` is the path of the topic file from that directory.
  Write each space in the URI as `%20`.
  If you did not examine the task for this information, write only `—` in the chapter.
- **The vault of a file is the nearest directory above the file that contains a `.obsidian` directory.**
  For a topic of `write-topic`, the vault is the directory that `wikiDir` in `config.yaml` gives.
  In Obsidian and in `check_tasks.py`, a wikilink finds a file only in the vault of the task file.
  If Obsidian cannot find the file, a click on the wikilink makes an empty note in that vault.

### `7. 日誌`

- **In `7. 日誌`, write the work, the changes and the facts that you find, in the sequence of time.**
  Write one section `### yyyy-mm-dd` for each day.
  The first day section in the file always has the date of the Raised item.
  Put each subsequent day after it.
  In the section of a day, write one section `#### <topic>` for each topic, in the sequence of the work.
  If you change the task again on the same day, add to the section of that day.
- **When a day is complete, write its section again, with only the topics `#### 當天摘要` and `#### 當天成果`.**
  Do not do this for the section of the current day.
  Before you write the section of a new day, examine the day sections before it.
  Do this for each of them that has other topics.
  When the status of the task changes to 完成 or 取消, do it for the last day section too.
- **In `#### 當天摘要`, write one item for each topic of that day, with the name of the topic.**
  Below each item, write one to five sub items that give the work of that topic.
  Then remove the topics of that day.
- **In `#### 當天成果`, write the results at the end of that day, and not the steps before them.**
  First, write the item `- 狀態：<status>`, with the Status item at the end of that day.
  Copy this status from the last commit of that day that changed the task file.
  If no commit of that day changed the file, write the status that the section of that day shows.
  Then write the results: the changes, the decisions, the commits and the problems that stay.
  Put the tables of that day here, with their numbers.
- **In `#### 當天成果`, if the commits are only in the local repository, write this one time.**
- **In `7. 日誌`, write only the work for the Goal of the task.**
  Write other work in the task of that work, or in a new task.
- **Write a date only in the heading of a day section of `7. 日誌`.**
  Do not write a date in `3. 規劃`, or in the heading of a topic or of its sections.
  The status item of `#### 當天成果` is a copy, thus it can contain a date.

### Tables and Style

- **Use a table when the content compares items, puts items into groups, or gives quantities.**
  Put the table after the list that it is part of, and do not indent it.
  Do not write the information of the table in the list again.
  Give each table a number, from 1 in the file.
  Write its number and its name in a bold line before the table, for example `**表 1：字的分類**`.
  The Related table of the head has no number, because its bold line is its name.
- **Follow [md-style.md](md-style.md).**

## Commits

- **Start the subject of a commit for the work of a task with `task N: ` in lowercase, and then a summary.**
  For a sub task, start it with `task N.M: `.
  If the commit is for more than one task, give the primary task.
- **Commit only the hunks that you changed.**
  Other sessions can change the same files at the same time.
  Before you commit, look at `git status` and at HEAD.
  If a different session also changes a file that you changed, wait for its commit.
  Or, stage a blob that is the file at HEAD with only your lines added: `git hash-object -w`, then `git update-index --cacheinfo`.
- **For `dashboard/task-summary.md` and for the file of a task that has sub tasks, always stage such a blob.**
  Do not `git add` the full file.
  A different session can add a row to the file between your check and your `git add`.
  Then your commit contains a row that a different session added.
- **Put the check of HEAD and the steps after it in one shell command, with `&&` between the steps.**
  These steps are the commands that stage a blob, `git add` and `git commit`.
  A check on a line of its own does not stop the commands on the subsequent lines.
- **Before you do `git commit`, make sure that the index contains only your paths.**
  A different session can stage its files, and then your commit contains them.

## Check

After each change, run this command from the root of the workspace:

```bash
python {skillGroups.common}/scripts/check_tasks.py --summary dashboard/task-summary.md --tasks-dir tasks --vault .
```

- `{skillGroups.common}` is the root of the skill group `common` of the workspace.
  The `AGENTS.md` at the root of the workspace gives the command with this path.
- `--vault` is necessary: it gives the root of the vault, where a wikilink finds its file.
  The command does not find the vault, because it can search too many directories.
- The command compares table 3 with each task file.
  It compares the numbers, the sequence, the links, the titles and the Raised dates.
  It also compares the status icons, the Depends on items, the day sections and the chapter numbers.
  It also makes sure that each row of table 1 and of table 2 agrees with table 3.
  If they do not agree, it stops with the exit code `1`.
- The command writes its output in UTF-8, also on a Windows console.
