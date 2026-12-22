# Task Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-10-18`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: bold, bug, build, feature, hook, icon, indent, knowledge, pull request, rendering, stale, subtable, test case, topic, tree line, URI, URL, work item.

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
  The names of the chapters and the words of the Status item are in Chinese, and `check_tasks.py` reads them as they are.
  Rules 1 and 17 of [check_tasks.md](../scripts/check_tasks.md) give the terms that it examines.
  They also tell how to stop the check for a file or a line about a rendering.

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
- **In the summary table, do not write a link with a different text, as `[[Task N|text]]`, because `|` divides the columns.**
  Rule 2 of check_tasks.md stops a row that does not have five cells.

## Numbers

- **Make each new task and each new sub task with [new_task.py](../scripts/new_task.py).**
  Thus, no clone and no session uses a number again.
  [new_task.md](../scripts/new_task.md) gives how it gets the number, and rule 23 of [check_tasks.md](../scripts/check_tasks.md) stops a number that a different clone used.
- **When a task or a sub task moves to a different workspace, add its number to the `空號：` line.**
  Below the line, write one sentence that gives the cause.
  Rules 1 and 24 of check_tasks.md give the format of the line.

## Sub Tasks

- **A task can have sub tasks, each in a file `Task N.M.md`.**
  Rules 1 and 4 of check_tasks.md give the names and the headings.
- **Only the number shows that a sub task is a part of its task.**
  Do not add a line for it.
  The Depends on item of a task does not give its sub tasks.
- **A sub task has the same format as a task**: make it with `new_task.py --parent N`.
- **Write the content of a sub task only in the sub task.**
  Also write its subsequent records only there.
  The task keeps only the list of its sub tasks, and the rules and decisions for all of them.
  Each item of the list is one line: the link, the status icon and the title, for example `- [[Task 32.1]] ✅ DFD`.
- **When the status of a sub task changes, change its Status item and its icon in the summary table.**
  Also change its icon in the list of its task.

## The Summary Table

- **The summary file has three tables.**
  Table 1 gives the tasks that have 🔄, table 2 the tasks that have ⬜, 🔄 or ⏸, and table 3 all the tasks.
  Table 1 does not give a task that has ⏸, because nobody does work on it now.
  Rules 2, 8, 9, 12, 14, 18 and 20 of [check_tasks.md](../scripts/check_tasks.md) give the sections, the columns and the bold lines.
  They also give the sequence of the rows, the icons and the tree line of each sub task.
- **The status icons are ⬜ for 尚未開始, 🔄 for 進行中, ⏸ for 等待中, ✅ for 完成, and ⊘ for 取消.**
- **Table 2 puts the tasks into groups, with one subtable for each group.**
  A sub task is in the subtable of its task.
- **When you add a row to table 2, examine all the subtables again.**
  You can add, merge or divide a subtable, or change its title.
  Then give the subtables the numbers from 2.1 again, and move the rows to their subtables.
- **When you add a task, add its row to table 3 and to each table of its status.**
  When you add a sub task, also change the `└─` of the row that was the last one to `├─`.
- **When you change a row of table 3, change the same row in table 1 and in table 2.**
  When the status of a task changes, change its Status item and its icon in each table.
  Also change its icon in each Depends on cell that has a link to it.
  Then put its row in each table of its new status, and remove it from the other tables.
- **Table 2 keeps a completed or canceled task for two days: the day of the last day section in its `7. 日誌`, and the next day.**
  In the subtable of its topic, put its row after the rows of the tasks that are not complete.
  If that subtable is not there, make it again.
  A sub task of a task that is not complete stays directly below that task.
- **Each time that you change the summary file, remove the row of each completed or canceled task after its two days.**
  `check_tasks.py` gives a warning for such a row.
- **Use 取消 when you stop a task and do not complete it.**
  In the Status item, give the cause, for example `取消——改由 [[Task 7]] 處理`.
  Keep the file of the task and its row in the table.
  Examine each task that has a link to it in its Depends on item.
  If you cannot do that task now, change its Depends on item.
- **Use 等待中 when you can do no work on the task until a different person or thing does an action.**
  For example, the task waits for an answer from a person, for hardware, or for a version of a different software.
  If you can do work on the task, its status is 進行中, not 等待中.
  In the Status item, write `等待中——等 <who>：<what>`, for example `等待中——等 PM：新版韌體何時支援這個功能`.
  Rule 26 of check_tasks.md examines this format.
  When the wait stops, change the status to 進行中.
- **The status of a task agrees with its sub tasks that are not complete.**
  If one of these sub tasks is 進行中, the task is 進行中.
  If all of these sub tasks are 等待中, and you can do no work on the task, the task is 等待中.
  Then its Status item gives each person or thing that the sub tasks wait for.
  The script does not examine this rule.

## The Task File

### Template

- **Make each task file with `new_task.py`, which fills [Task-tmp.md](../templates/Task-tmp.md).**
  Then replace each `{NAME}` that stays with its value: rule 25 of [check_tasks.md](../scripts/check_tasks.md) finds each one.
  Rule 16 of check_tasks.md gives the seven `##` chapters of the template.
  Write `—` in a chapter that has no content.

### Head

- **The head of the file has five items, in this sequence: Status, Goal, Raised, Depends on and Related.**
  Write each item as a bold line, for example `**Status**：`.
  Below it, put a list, or for Related, a table.
  Put an empty line after each list and after the table.
- **The Status list has only one item: the status and the state of the work, in one line.**
  An example is `- 進行中——「規劃」已收集資料，還沒問使用者`.
  When the task is complete, the state of the work gives a short result, and when you stop the task, the cause.
  Put the other information in `2. 結論`, in `3. 規劃`, in `4. 要做的` and in `7. 日誌`.
  Rules 6 and 26 of check_tasks.md examine the Status item.
- **The Goal list gives the results that the task must have when it is complete.**
  Write one item for each result.
  If a result has parts, write each part as a sub item below the item of that result.
  The `{GOAL_PART}` line of the template shows a sub item.
  Do not put a sub item below a sub item.
  If a result has no parts, remove the `{GOAL_PART}` line below its item.
- **The Raised list has one item: the date and the cause of the task.**
  An example is `- 2026-11-18，…`.
  Rules 6 and 7 of check_tasks.md examine the date.
- **In the Depends on list, write only the tasks that must be complete before this task.**
  Before they are complete, you cannot do this task, or you must do its work again.
  Write one item for each task, with only its link, or the item `- —`, as rule 11 of check_tasks.md tells.
  The list gives only the tasks of the same workspace.
- **In the Related table, write the tasks that have only a relation to this task.**
  The table has the columns `Task` and `Reason`, and one row for each task.
  In `Task`, write `[[Task N]] - <title>`, with the title that table 3 of the summary gives.
  In `Reason`, write the relation.
  Also write there a task of a different workspace that must be complete first, as `Task N @ <workspace> - <title>`.
  If no task has a relation to this task, write the item `- —`, and no table.

### `1. 背景`

- **In `1. 背景`, give the cause of the task and the state before the work.**
  Give the files and the numbers that the task is about.
  Then a session that did not start the task can continue it.
  Do not write the result or the work here: write them in `2. 結論`, in `3. 規劃` and in `7. 日誌`.
- **End `1. 背景` with the section `### 白話說明`, for a reader who does not know the field.**
  In plain words, tell what the task is about, what the state of the work is, and what is next.
  Explain each term the first time that it occurs, for example `BMC（主機板上管開關機、監控的小電腦）`.
  The last line starts with `一句話：` and gives the summary in one sentence.
  Write the section when you make the task, and change it each time that `2. 結論` changes.
  Rule 30 of check_tasks.md finds a task with the status 尚未開始, 進行中 or 等待中 that does not have the section.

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
- **Start each item of the data to collect and of the questions with an icon.**
  Use the icons of a step of `4. 要做的`.
  An item is ✅ when you collected its data or the user answered it.
  It is ⊘ when you do not collect it or do not ask it, and the reason follows it.

### `4. 要做的`

- **In `4. 要做的`, write each item as `- ⬜ Step N - <work>`, with the steps in their sequence.**
  When you start a step and do not complete it, change ⬜ to 🔄.
  When a step waits, change the icon to ⏸, and write after the step what it waits for.
  When a step is complete, change the icon to ✅.
  When the user cancels a step, change the icon to ⊘, and write the reason after the step.
  Use these icons, not `[ ]` or `[x]`, as rule 22 of check_tasks.md tells.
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
  In `不算知識`, give the facts that are only for this work, for example the path of one file.
  Also give there a problem of a tool, which a different task must repair.
- **In `適合寫成新 topic`, write one section `#### <Title>` for each new topic.**
  The heading is the title of the topic.
  Do not write the title in an item, as `- 題名：<Title>` did before.
- **In `適合併進現有 topic`, write one section `#### <Title>` for each topic that exists.**
  Its first item is `- 併進 [[<Title>]]`, and the information to add to the topic follows it.
- **In `不算知識`, write one section `#### <Title>` for each matter.**
  Put the items about one matter in one section, as they are: they do not need the groups of a topic.
- **In each of the three `###` sections, put each item in a `####` section.**
  An item before the first `####` section of `適合寫成新 topic` or `適合併進現有 topic` is the format before 2026-12-10, and of `不算知識` the format before 2026-12-17.
  Rule 31 of check_tasks.md examines this in each task that is not 完成 or 取消.
- **In the section of a topic, put the items in groups by subject.**
  Each group is an item with a short name and a colon, for example `- 定義：`, and its sub items.
  When a sentence has parts that `；` joins, write each part as a sub item.
  The last group is `- 來源：`, with one sub item for each source.
- **Write a procedure as numbered steps, not as a table.**
  Before the steps, write a bold line, for example `**在 FW502 燒 HPM FRU 的 steps**`.
  Write each step as `N. <動作>：<在哪裡>。`.
  Put the commands of a step in a code block below it, with the indent of its sub items.
  Below the code block, write the result as the sub item `結果：`, and a warning as the sub item `注意：`.
- **When you know the shell of a code block, give its language, for example `sh` or `powershell`.**
  Do not give a language for a command line that has no language, for example the CLI of a device.
- **Do not put spaces at the end of a line in a code block.**
  Rule 14 of the hooks stops a commit that has them, also in a code block.
  When the spaces are necessary, write below the block which lines have them.
- **Usually, give the facts in a table, and the explanations in text.**
- **Do not put `#`, `^`, `[`, `]` or `|` in the title of a new topic.**
  The title is the name of the topic file.
  In Obsidian, a link cannot find a file that has one of these characters in its name.
- **When you write a topic of `6. 知識` into `write-topic`, make the first item of its section show it.**
  For a new topic, the first item is `- ✅ 已寫進 [[<Title>]]`.
  For a topic that exists, change `- 併進 [[<Title>]]` to `- ✅ 已併進 [[<Title>]]`.
  If you did not examine the task for this information, write only `—` in the chapter.
- **After you examine the full task for knowledge, run `knowledge_stamp.py stamp` with the path of its file.**
  Also do this when you find no knowledge.
  The script writes the first line of the chapter, for example ``- 更新：2026-12-22 00:20，內容 `d1f4ea9e7cd6` ``.
  Do not write or change this line manually.
  A chapter without this line shows that nobody examined the full task.
- **When the text of the chapters 1 to 5 changes after that time, the knowledge is stale.**
  The line contains the fingerprint of these chapters, and `gen_task_knowledge.py` compares it with their text.
  A change of only the status icons, the spaces or the log does not make the knowledge stale.
  Examine a stale task again.
- **In that first item, link to the topic with a wikilink or an Obsidian URI.**
  If the topic is in the vault of the task file, use a wikilink, for example `[[<Title>]]`.
  If the topic is in a different vault, use a Markdown link to an Obsidian URI, for example `[<Title>](obsidian://open?vault=<vault>&file=<path>)`.
  `<vault>` is the name of the vault directory, and `<path>` is the path of the topic file from that directory.
  Write each space in the URI as `%20`, and rules 10 and 29 of check_tasks.md examine these links.
- **The vault of a file is the nearest directory above the file that contains a `.obsidian` directory.**
  For a topic of `write-topic`, the vault is the directory that `llmWikiDir` in `config.yaml` gives.
  In Obsidian and in `check_tasks.py`, a wikilink finds a file only in the vault of the task file.

### `7. 日誌`

- **In `7. 日誌`, write the work, the changes and the facts that you find, in the sequence of time.**
  Write one section `### yyyy-mm-dd` for each day.
  The first day section in the file always has the date of the Raised item.
  Put each subsequent day after it.
  In the section of a day, write one section `#### <topic>` for each topic, in the sequence of the work.
  If you change the task again on the same day, add to the section of that day.
- **When a day is complete, write its section again, with only the topics `#### 當天摘要` and `#### 當天成果`.**
  Do not do this for the section of the current day.
  When the status of the task changes to 完成 or 取消, do it for the last day section too.
  Rule 21 of check_tasks.md gives the format of the two topics.
- **In `#### 當天成果`, write the results at the end of that day, and not the steps before them.**
  Copy the status of the item `- 狀態：<status>` from the last commit of that day that changed the task file.
  If no commit of that day changed the file, write the status that the section of that day shows.
  Then write the results: the changes, the decisions, the commits and the problems that stay.
  Put the tables of that day here, with their numbers.
- **In `#### 當天成果`, if the commits are only in the local repository, write this one time.**
- **In `7. 日誌`, write only the work for the Goal of the task.**
  Write other work in the task of that work, or in a new task.
- **Write a date only in the heading of a day section of `7. 日誌`, as rule 27 of check_tasks.md tells.**

### Tables and Style

- **Use a table when the content compares items, puts items into groups, or gives quantities.**
  Put the table after the list that it is part of.
  Do not write the information of the table in the list again.
  Rule 28 of check_tasks.md gives the bold line with the number and the name of the table.
- **Follow [md-style.md](md-style.md).**

## Commits

- **Commit with [commit_own.py](../scripts/commit_own.py).**
  It commits only your changes, also when other sessions change the same files at the same time.
  [commit_own.md](../scripts/commit_own.md) gives its rules.
- **The `pre-commit` and `commit-msg` git hooks examine each commit, for example the `task N: ` at the start of its subject.**
  They run `hooks.py`.
  When a hook stops a commit, its message tells how to correct it.

## Check

The `pre-commit` hook operates `check_tasks.py` on each commit that changes a task file or the summary, as rule 10 of the hooks tells.
[check_tasks.md](../scripts/check_tasks.md) gives the rules of `check_tasks.py`, and the message of each problem tells how to correct it.
To examine the files before a commit, run this command from the root of the workspace.
`AGENTS.md` gives the command with the paths of the workspace.

```bash
python {skillGroups.common}/scripts/check_tasks.py --summary dashboard/task-summary.md --tasks-dir tasks --vault .
```
