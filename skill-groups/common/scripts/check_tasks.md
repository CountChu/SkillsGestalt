# Task Check Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-27`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-27`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: bold, check box, date stamp, dependency, icon, list marker, log, rendering, rule doc, rule script, scheme, snapshot, subtable, target, topic, tree line, URI.

These rules tell how `check_tasks.py` examines the task files and the summary of a workspace.
`check_tasks.py` is the rule script of these rules, and this file is its rule doc.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_check_tasks.py`: it examines the script against the examples of this file.
`task-rules.md` tells how to write the task files and the summary.

The summary is the file that `--summary` gives, for example `dashboard/task-summary.md`.
The task files are the files `Task N.md` and `Task N.M.md` in the directory that `--tasks-dir` gives.
A wikilink finds its file in the vault that `--vault` gives.
With `--index`, the script reads the task files and the summary from the index of git, as rule 10 of `hooks/hooks.md` tells.

Each rule gives a number, the rule, its cause, its exceptions, its result and examples.
The script writes one line for each rule, with `[PASS]`, `[WARN]` or `[FAIL]`, the number of the rule and the rule in short.
Rule 2 has three such lines.
Below a `[FAIL]` or a `[WARN]` line, it writes one line for each problem that it found.
In the messages of this file, `…` is the rule in short.

Only rule 18 can give a WARN.
A WARN does not change the result, and a FAIL makes the result FAIL, with the exit code `1`.
The exit code is `2` when the command is not correct, or when the script cannot read a file.
It is also `2` when the summary has no table 3.

Some rules have an exception for the earlier layout of a task file, with eight chapters.
At this time, only `Task 62.md` and `Task 136.md` have that layout.

## 1. Each Number Has a File or Is on the 空號 Line

- **Rule**: The directory of the task files contains only the files `Task N.md` and `Task N.M.md`, and the summary.
  Each number from 1 to the largest number has a file, or is on the `空號：` line of the summary, but not the two.
  This rule also applies to the numbers of the sub tasks of each task.
  Each number on the `空號：` line occurs one time.
  Each sub task has the file of its task.
- **Cause**: If a number has no file and is not on the line, the workspace does not show where its task is.
  A number that has a file and is on the line tells two different facts.
- **Exceptions**: The script does not examine a file with a name that starts with `.`.
- **Result**: FAIL.
- **Correct**: The files are `Task 1.md` and `Task 3.md`, and the line is `空號：2。`, with the sentence of rule 24 below it.
- **Incorrect**: The files are `Task 1.md` and `Task 3.md`, and the summary has no `空號：` line.
  A different incorrect example: the directory also has `Task 1-tw.md`, but a task file has no TW twin.
- **The message**: `[FAIL] rule 1: …`, and below it, `tasks with no file, not on the 空號 line: 2`.

## 2. The Rows of Table 3 Agree with the Files

- **Rule**: Table 3 of the summary has one row for each task file.
  - Each row has five cells, and starts with a link `[[Task N]]`.
  - The rows are in the sequence of the numbers, the newest task first.
    The sub tasks of a task are directly below it, in the sequence of their numbers.
  - Each sub task has a tree line before its link.
    The last sub task of a task has `└─`, and the other sub tasks have `├─`.
    A task has no tree line.
- **Cause**: An agent reads the summary, and not the files.
  If a row does not agree with its file, the agent gets incorrect data.
- **Exceptions**: None.
- **Result**: FAIL.
  The script writes three lines for this rule: one for the cells, one for the sequence, and one for the tree lines.
- **Correct**: The rows are `[[Task 2]]`, `└─ [[Task 2.1]]` and `[[Task 1]]`.
- **Incorrect**: The rows are `[[Task 1]]`, `[[Task 2]]` and `└─ [[Task 2.1]]`.
- **The message**: `[FAIL] rule 2: one row per file, …`, and below it, `rows:  1, 2, 2.1` and `files: 2, 2.1, 1`.

## 3. Each Row Links to Its Own File

- **Rule**: The link of each row is `[[Task N]]`, and the file `Task N.md` is in the directory.
- **Cause**: A link to a different file sends the agent to an incorrect task.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: The row of `Task 2.md` starts with `[[Task 2]]`.
- **Incorrect**: Rule 2 finds a row with a different link or with no file before this rule.
  Thus, this rule finds no problem at this time.
- **The message**: `[FAIL] rule 3: …`, and below it, `Task 2: links to [[Task 3]]`.

## 4. Each File Starts with Its Heading

- **Rule**: The first line of each task file is `# Task N - <title>`.
  N is the number in the name of the file, and the title has no `|`.
- **Cause**: The summary and the Related tables copy the title from this line.
  A `|` in the title divides a cell of a table into two cells.
- **Exceptions**: The script permits empty lines before the heading.
- **Result**: FAIL.
- **Correct**: `Task 2.md` starts with `# Task 2 - 第二個`.
- **Incorrect**: `Task 2.md` starts with `# Task 3 - 第二個`.
- **The message**: `[FAIL] rule 4: …`, and below it, `Task 2.md opens with: # Task 3 - 第二個`.

## 5. Each Row Has the Title of Its File

- **Rule**: The Title cell of each row is the title in the heading of its file.
- **Cause**: An agent finds a task by its title in the summary.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: The heading is `# Task 2 - 第二個`, and the Title cell is `第二個`.
- **Incorrect**: The heading is `# Task 2 - 第二個`, and the Title cell is `第 2 個`.
- **The message**: `[FAIL] rule 5: …`, and below it, `Task 2: row "第 2 個", heading "第二個"`.

## 6. Each File Has a Status Item and a Raised Item

- **Rule**: Each task file has the Status item and the Raised item of its head.
  - The Status list has one item, which starts with a word of the status and `——`.
  - The Raised item starts with a date `yyyy-mm-dd`.
- **Cause**: Rules 7, 8, 15 and 21 read these two items.
- **Exceptions**: A file of the earlier layout writes each value on the line of its bold name, for example `**Status**：完成——…`.
- **Result**: FAIL.
- **Correct**: `**Status**：`, and below it, the one item `- 進行中——Step 1 完成。`.
- **Incorrect**: `**Status**：`, and below it, the two items `- 進行中——Step 1 完成。` and `- 下一步是 Step 2。`.
- **The message**: `[FAIL] rule 6: …`, and below it, `Task 2: the Status list has 2 items, not one`.

## 7. Each Row Has the Raised Date of Its File

- **Rule**: The Raised cell of each row of table 3 is the date of the Raised item of its file.
- **Cause**: The summary must agree with the files.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: The Raised item is `- 2026-11-02，原因。`, and the Raised cell is `2026-11-02`.
- **Incorrect**: The Raised item is `- 2026-11-02，原因。`, and the Raised cell is `2026-11-03`.
- **The message**: `[FAIL] rule 7: …`, and below it, `Task 2: row 2026-11-03, file 2026-11-02`.

## 8. Each Row Has the Icon of Its Status

- **Rule**: The Status cell of each row is the icon of the word of the Status item.
  The words and the icons are 尚未開始 ⬜, 進行中 🔄, 等待中 ⏸, 完成 ✅ and 取消 ⊘.
- **Cause**: Table 1 and table 2 use the icons to find the tasks that are not complete.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: The Status item starts with `進行中——`, and the Status cell is `🔄`.
- **Incorrect**: The Status item starts with `進行中——`, and the Status cell is `⬜`.
- **The message**: `[FAIL] rule 8: …`, and below it, `Task 2: row ⬜, Status "進行中"`.

## 9. The Legend Follows Table 3

- **Rule**: The first line after table 3 that is not empty starts with `Status：⬜ 尚未開始`.
  When that line is the heading `## 4. 圖例`, the line after the heading starts with the legend.
  The legend gives each icon and its word: `⬜ 尚未開始`, `🔄 進行中`, `⏸ 等待中`, `✅ 完成` and `⊘ 取消`.
- **Cause**: The legend tells what each icon is.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `## 4. 圖例`, and below it, `Status：⬜ 尚未開始　🔄 進行中　⏸ 等待中　✅ 完成　⊘ 取消。`.
- **Incorrect**: `## 4. 圖例`, and below it, `空號：2。` before the legend.
- **The message**: `[FAIL] rule 9: …`, and below it, `found: 空號：2。`.
  For a legend with no `⏸ 等待中`, the line is `the legend has no "⏸ 等待中": add it`.

## 10. Each Link Finds a File

- **Rule**: Each link in a task file finds a file that exists.
  - A wikilink finds its file by its name in the vault of `--vault`.
    In a git repository, the vault has only the files that git tracks or does not ignore.
  - A relative Markdown link finds its file from the directory of the task files.
  - An `obsidian://open` link finds its vault in the list of vaults of Obsidian, and its file in that vault.
    The link has no space: write each space as `%20`.
- **Cause**: In Obsidian, a click on a wikilink that finds no file makes an empty note.
  A broken link also tells that a file moved or got a different name.
- **Exceptions**:
  - The script does not examine a link in a fenced block or in inline code.
  - It does not examine a Markdown link that starts with a scheme, `#` or `/`, or that contains `<` or `{`.
  - A snapshot of publish-gestalt does not include some paths, for example `skill-groups/archived/`.
    When the workspace does not have such a path, as a clone of the public repository does not, the script does not examine a relative Markdown link into it.
  - `--obsidian-config` gives a different list of vaults.
- **Result**: FAIL.
- **Correct**: `[[Task 1]]`, and the file `Task 1.md` is in the vault.
- **Incorrect**: `[[Task 9]]`, and no file `Task 9.md` is in the vault.
- **The message**: `[FAIL] rule 10: …`, and below it, `Task 2: [[Task 9]]`.

## 11. Each File Has a Correct Depends On Item

- **Rule**: Each task file has the Depends on item of its head.
  It gives only links `[[Task N]]`, one in each item, or the one item `- —`.
- **Cause**: Rules 12, 13 and 14 read the links of this item.
  Text that is not a link is not a dependency that the script can examine.
- **Exceptions**: A file of the earlier layout writes the links on the line of the bold name, with `、` between them.
- **Result**: FAIL.
- **Correct**: `**Depends on**：`, and below it, `- [[Task 1]]`.
- **Incorrect**: `**Depends on**：`, and below it, `- [[Task 1]] 先做完`.
- **The message**: `[FAIL] rule 11: …`, and below it, `Task 2: [[Task 1]] 先做完`.

## 12. The Depends On Cell Agrees with the File

- **Rule**: The Depends on cell of each row gives the tasks of the Depends on item of its file, in the same sequence.
  Each link in the cell has the icon of its task after it, for example `[[Task 1]] ✅`, and `、` is between the links.
  A task with no dependency has `—` in the cell.
- **Cause**: The summary must agree with the files.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: The file gives `[[Task 1]]`, and the cell is `[[Task 1]] ✅`.
- **Incorrect**: The file gives `[[Task 1]]`, and the cell is `—`.
- **The message**: `[FAIL] rule 12: …`, and below it, `Task 2: row —, file ['1']`.

## 13. Each Dependency Can Be Done

- **Rule**: Each task in a Depends on item has a file.
  No task depends on itself, and no chain of dependencies goes back to its first task.
- **Cause**: A task that waits for itself, or for a task that waits for it, cannot start.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: Task 2 depends on Task 1, and Task 1 depends on no task.
- **Incorrect**: Task 2 depends on Task 1, and Task 1 depends on Task 2.
- **The message**: `[FAIL] rule 13: …`, and below it, `a loop: Task 2 -> Task 1 -> Task 2`.

## 14. The Icon in a Depends On Cell Is Current

- **Rule**: The icon after each link in a Depends on cell is the icon of the row of that task now.
- **Cause**: An agent reads from this icon if it can start the task.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: The row of Task 1 has `✅`, and the cell of Task 2 is `[[Task 1]] ✅`.
- **Incorrect**: The row of Task 1 has `✅`, and the cell of Task 2 is `[[Task 1]] 🔄`.
- **The message**: `[FAIL] rule 14: …`, and below it, `Task 2: shows Task 1 as 🔄, which is now ✅`.

## 15. The Day Sections Are in Sequence

- **Rule**: Each task file has one or more day sections `### yyyy-mm-dd`, each with a correct date.
  It has one section for each day, the oldest day first.
  The oldest day is the date of the Raised item.
- **Cause**: A different session reads the log in the sequence of time.
- **Exceptions**: In a file of the earlier layout, the newest day is first.
  The script does not examine a fenced block.
- **Result**: FAIL.
- **Correct**: `### 2026-11-02`, and after it, `### 2026-11-03`.
- **Incorrect**: `### 2026-11-03`, and after it, `### 2026-11-02`.
- **The message**: `[FAIL] rule 15: …`, and below it, `Task 2: not one per day, oldest first: 2026-11-03, 2026-11-02`.

## 16. The Chapters Are in Sequence

- **Rule**: Each task file has the seven `##` chapters of `Task-tmp.md`, and no other `##` heading: `1. 背景`, `2. 結論`, `3. 規劃`, `4. 要做的`, `5. 驗證`, `6. 知識` and `7. 日誌`.
  The day sections are in the last chapter.
- **Cause**: A different session finds each part of a task in its chapter.
- **Exceptions**: A file of the earlier layout has its eight chapters: `1. 背景`, `2. 結論`, `3. 過程`, `4. 要做的`, `5. 驗證`, `6. 與其他 task 的關係`, `7. 知識` and `8. 日誌`.
- **Result**: FAIL.
- **Correct**: The seven chapters, in their sequence.
- **Incorrect**: `## 6. 知識` is before `## 5. 驗證`.
- **The message**: `[FAIL] rule 16: …`, and below it, `Task 2: "##" chapters ['1. 背景', '2. 結論', '3. 規劃', '4. 要做的', '6. 知識', '5. 驗證', '7. 日誌'], expected ['1. 背景', '2. 結論', '3. 規劃', '4. 要做的', '5. 驗證', '6. 知識', '7. 日誌'] (Task-tmp.md) or the earlier ['1. 背景', '2. 結論', '3. 過程', '4. 要做的', '5. 驗證', '6. 與其他 task 的關係', '7. 知識', '8. 日誌']`.

## 17. A Task File Keeps the Terms of the Keep-English List

- **Rule**: A task file keeps in English each term of `references/tw-keep-english.md`, as a TW twin does.
  The script finds each Flagged rendering of that list in the title, in the text and in the tables.
  When the `common` skill group is in the workspace, the rule also examines its task templates: `templates/Task-tmp.md`, `templates/forge/Task-1-tmp.md` and `templates/forge/task-summary-tmp.md`.
- **Cause**: The same term must have the same words in all the files.
  A template gives its words to each task that a person makes from it.
- **Exceptions**:
  - The script does not examine the log, a fenced block, a heading other than the title, inline code or the target of a link.
  - It does not examine a line that is about a rendering.
    Such a line quotes the rendering in `「」`, contains `譯法`, `譯成`, `譯為`, `翻成` or `Flagged`, or has `譯` near the rendering.
  - When the line `<!-- keep-english: off -->` is below the heading, the script does not examine the file.
  - When a line has the text `<!-- keep-english: ok -->` after its list marker, the script does not examine that line.
- **Result**: FAIL.
- **Correct**: `- 從 Task-tmp.md 這份 template 做出檔案。`.
- **Incorrect**: `- 從 Task-tmp.md 這份範本做出檔案。`.
- **The message**: `[FAIL] rule 17: …`, and below it, `Task 2: L20 範本→template`.

## 18. Table 1 and Table 2 Agree with Table 3

- **Rule**: Table 1, table 2 and table 3 are in this sequence.
  - Table 1 is after its bold line `**表 1：正在進行的 task**`, and gives the rows of table 3 that have 🔄.
    It does not give a row that has ⏸.
  - Table 2 is a set of subtables, each after its bold line `**表 2.N：<title>**`, with the numbers 2.1, 2.2 and more.
    It gives the rows of table 3 that have ⬜, 🔄 or ⏸.
    Each subtable has one or more rows.
  - A row of table 1 or of table 2 is the row of table 3 without the Raised cell.
    The rows are in the sequence of table 3, and table 2 puts them by subtable first.
  - Above a sub task, the table has the row of its task, and a sub task is in the subtable of its task.
    Each table counts the tree lines again.
- **Cause**: An agent reads table 1 and table 2 first, and does not read the full table 3.
- **Exceptions**:
  - A subtable can keep a completed or canceled task after its other rows.
    When the last day section of such a task is older than yesterday, the script gives a WARN, not a FAIL.
  - A summary that has no table 1, or that has the earlier table 2, fails only this rule.
- **Result**: FAIL.
  The WARN line is `[WARN] rule 18: N task(s) in table 2 were done or canceled before yesterday: remove their rows`.
- **Correct**: Task 2 has 🔄, and table 1 has its row.
- **Incorrect**: Task 2 has 🔄, and table 1 has no row.
- **The message**: `[FAIL] rule 18: …`, and below it, `table 1 has 0 rows, table 3 gives 1`.

## 19. The Related Table Is Correct

- **Rule**: In a file of the layout of `Task-tmp.md`, the Related item is `- —` or a table with the columns `Task` and `Reason`.
  Each Task cell is `[[Task N]] - <title>`, with the title that table 3 gives.
  For a task of a different workspace, the cell is `Task N @ <workspace> - <title>`.
- **Cause**: The title tells the relation without a click on the link.
  A title that table 3 does not give is not current.
- **Exceptions**: The script does not examine a Related item that has its text on the line of its bold name.
- **Result**: FAIL.
- **Correct**: `| [[Task 1]] - 第一個 | 它先做好資料。 |`.
- **Incorrect**: `| [[Task 1]] - 第 1 個 | 它先做好資料。 |`.
- **The message**: `[FAIL] rule 19: …`, and below it, `Task 2: Related gives Task 1 the title "第 1 個", table 3 "第一個"`.

## 20. The Summary Has Four Sections

- **Rule**: The summary has only these `##` headings, in this sequence: `## 1. 正在進行的`, `## 2. 尚未完成的`, `## 3. 所有 Task` and `## 4. 圖例`.
  - The first section contains table 1.
  - The second section contains the subtables of table 2.
  - The third section contains table 3.
  - The fourth section starts with the legend, and the `空號：` line follows it.
- **Cause**: An agent finds each table in its section.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: The four headings, in their sequence.
- **Incorrect**: The heading `## 3. 所有的 Task`.
- **The message**: `[FAIL] rule 20: …`, and below it, `the "##" headings are "## 1. 正在進行的", "## 2. 尚未完成的", "## 3. 所有的 Task", "## 4. 圖例", not "## 1. 正在進行的", "## 2. 尚未完成的", "## 3. 所有 Task", "## 4. 圖例"`.

## 21. Each Completed Day Has Only Its Summary and Its Results

- **Rule**: In a file of the layout of `Task-tmp.md`, each day section before the last one has only the topics `#### 當天摘要` and `#### 當天成果`.
  - `#### 當天摘要` has one or more items, each with one to five sub items.
    The next sentence of an item or of a sub item can be on a line of its own, as `md-style.md` asks.
  - `#### 當天成果` starts with the item `- 狀態：<status>`.
  - When the status is 完成 or 取消, the last day section also has only these two topics.
- **Cause**: A different session reads a short record of each day, and not all the steps of that day.
- **Exceptions**: The last day section of a task that is not complete can have other topics.
- **Result**: FAIL.
- **Correct**: The section of the day before the last one has `#### 當天摘要` and `#### 當天成果`.
- **Incorrect**: The section of the day before the last one has the topic `#### 提出`.
- **The message**: `[FAIL] rule 21: …`, and below it, `Task 2: 2026-11-02 has the topics 提出, not only 當天摘要 and 當天成果`.

## 22. No List Item Starts with a Check Box

- **Rule**: No list item of a task file starts with `[ ]` or `[x]`.
  Start an item with ⬜, 🔄, ⏸, ✅ or ⊘.
- **Cause**: Obsidian shows such an item as a check box, and it shows a completed item with a line through it.
- **Exceptions**: The script does not examine a fenced block.
  It permits `[ ]` or `[x]` in inline code, or after the start of an item.
- **Result**: FAIL.
- **Correct**: `- ⬜ Step 2 - 寫 rule doc。`.
- **Incorrect**: `- [ ] Step 2 - 寫 rule doc。`.
- **The message**: `[FAIL] rule 22: …`, and below it, `Task 2: line 32 starts its list item with a check box: - [ ] Step 2 - 寫 rule doc。`.

## 23. A New Task Has a Number above the Largest Number

- **Rule**: A task file that is not at HEAD is a new task.
  Its number is larger than the largest number of a task at HEAD and on `origin/main`.
- **Cause**: Each clone of an agency adds tasks, and a snapshot puts them on `origin/main`.
  If two clones give the same number to two tasks, the commits of the two tasks have the same prefix.
- **Exceptions**:
  - The script does not examine the sub tasks: their numbers start at 1 in each task.
  - The script reads the `origin/main` of the local repository, and does not fetch it.
  - When the directory is not in a git repository, the script does not examine this rule.
    When the repository has no `origin/main`, it examines only HEAD.
- **Result**: FAIL.
- **Correct**: HEAD has Task 1 and Task 2, `origin/main` also has Task 3, and the new task is Task 4.
- **Incorrect**: HEAD has Task 1 and Task 2, `origin/main` also has Task 3, and the new task is Task 3.
- **The message**: `[FAIL] rule 23: …`, and below it, `Task 3: a new task, and the largest number at HEAD or on origin/main is 3: give it the number 4 or more`.

## 24. A Sentence Follows the 空號 Line

- **Rule**: The line after the `空號：` line is a sentence that tells why the numbers have no file.
  It is not empty, and it is not a heading, a table or a different `空號：` line.
- **Cause**: A reader who sees a number with no file must know that the task moved to a different workspace.
- **Exceptions**: A summary with no `空號：` line has no such sentence.
  The script does not examine the words of the sentence.
- **Result**: FAIL.
- **Correct**: `空號：2。`, and below it, `空號是移出本 workspace 的 task 留下的號碼，不再使用。`.
- **Incorrect**: `空號：2。` is the last line of the summary.
- **The message**: `[FAIL] rule 24: …`, and below it, `the 空號 line is not followed by a sentence: write that the tasks moved to a different workspace`.

## 25. No Placeholder of Task-tmp.md Stays

- **Rule**: A task file has no placeholder of `Task-tmp.md`, for example `{GOAL_PART}` or `{YYYY-MM-DD}`.
  The script reads each text in braces of `templates/Task-tmp.md` of the `common` skill group as a placeholder.
- **Cause**: A placeholder that stays tells that a part of the template has no value.
- **Exceptions**: The script does not examine a heading, a fenced block or inline code.
  A text in braces that `Task-tmp.md` does not use is not a placeholder.
- **Result**: FAIL.
- **Correct**: `- 一個結果。` below `**Goal**：`.
- **Incorrect**: `- {GOAL}` below `**Goal**：`.
- **The message**: `[FAIL] rule 25: …`, and below it, `Task 2: line 7 - {GOAL}: replace it with its value`.

## 26. The Status Item Gives the State of the Work

- **Rule**: After the word of the status and `——`, the Status item gives the state of the work.
  For the status 等待中, the state of the work is `等 <who>：<what>`: the person or the thing that the task waits for, and the action that it waits for.
- **Cause**: The state of the work tells a different session where to continue.
  A task that waits must tell whom to ask, and what to ask.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `- 進行中——Step 1 完成。`.
- **Incorrect**: `- 進行中——`.
- **The message**: `[FAIL] rule 26: …`, and below it, `Task 2: the Status item is "進行中——": write the state of the work after ——`.
  For `- 等待中——PM 還沒回。`, the line is `Task 2: the Status item is "等待中——PM 還沒回。": write "等待中——等 <who>：<what>"`.

## 27. A Date Is Only in the Heading of a Day Section

- **Rule**: In a file of the layout of `Task-tmp.md`:
  - `3. 規劃` has no date stamp.
    A date stamp is a date in parentheses, alone or with a word of one to six characters, for example `（2026-11-02）` or `（2026-11-02 查）`.
  - A heading of level 3 or more has no date, but for the heading of a day section.
- **Cause**: The log tells the day of each piece of work.
  A date stamp in `3. 規劃` gives the same fact again, and the two can disagree.
- **Exceptions**: A date in a sentence is data, not a date stamp, for example `2026-11-13 之後沒有 commit`.
  The script does not examine a fenced block or inline code.
- **Result**: FAIL.
- **Correct**: `- 已有 3 個 commit。` in `3. 規劃`.
- **Incorrect**: `- 已有 3 個 commit（2026-11-02）。` in `3. 規劃`.
- **The message**: `[FAIL] rule 27: …`, and below it, `Task 2: line 28 - "（2026-11-02）": remove it, the log gives the date`.
  For a heading, the line is `Task 2: line 46 - a date in a heading: remove it, the day section gives the date`.

## 28. Each Table Has Its Number and Its Name

- **Rule**: In a file of the layout of `Task-tmp.md`, each table starts at the left margin.
  The line before it, which is not empty, is `**表 N：<name>**`.
  N starts at 1 in the file, and each table has the next number.
  A group of sub tables can be in the place of one table: `**表 N.1：<name>**`, `**表 N.2：<name>**`, and the next numbers.
  The table after the group is 表 N+1.
- **Cause**: A different part of the file refers to a table by its number.
  An indented table is not a table in some Markdown viewers.
- **Exceptions**: The Related table of the head has no number, because its bold line is its name.
  The script does not examine a fenced block.
- **Result**: FAIL.
- **Correct**: `**表 1：資料**`, and below it, the table.
  Also `**表 2.1：Task 49.1**` and `**表 2.2：Task 49.2**` after 表 1, and then `**表 3：標記**`.
- **Incorrect**: The table with no bold line before it.
- **The message**: `[FAIL] rule 28: …`, and below it, `Task 2: line 20 - no "**表 1：<name>**" line before the table`.
  The other lines are `表 3, where 表 2 or 表 2.1 comes next` and `the table is indented: start it at the left margin`.

## 29. An Item of 6. 知識 with ✅ Has the Link to Its Topic

- **Rule**: In `6. 知識`, an item that starts with ✅ has a link to the topic that you wrote it into.
- **Cause**: The ✅ tells that the item is in a topic, and the link tells which topic.
- **Exceptions**: The script does not examine an item that has no ✅, because its link can go to a note that is not a topic.
- **Result**: FAIL.
- **Correct**: `- ✅ 用 git hook 檢查 commit：[[Git Hooks]]`.
- **Incorrect**: `- ✅ 用 git hook 檢查 commit`.
- **The message**: `[FAIL] rule 29: …`, and below it, `Task 2: line 40 - ✅ with no link: add the link to the topic`.

## 30. An Open Task Ends 1. 背景 with Its Plain Explanation

- **Rule**: A task with the status 尚未開始, 進行中 or 等待中 ends `1. 背景` with the section `### 白話說明`.
  The section has text, and its last line starts with `一句話：`.
  The script does not see the difference between `一句話：`, `- 一句話：` and `**一句話**：`.
- **Cause**: A reader who does not know the field can then read what the task is about and the state of its work, as task-rules.md tells.
- **Exceptions**: The script does not examine a task with the status 完成 or 取消, because the rule started after many of these tasks were complete.
- **Result**: FAIL.
- **Correct**: `### 白話說明` at the end of `1. 背景`, and its last line is `一句話：先問清楚用途與費用，再決定要不要試。`.
- **Incorrect**: `1. 背景` ends with its text, and has no `### 白話說明`.
- **The message**: `[FAIL] rule 30: …`, and below it, `Task 2: 1. 背景 does not end with "### 白話說明": add it, as Task-tmp.md shows`.

## 31. Each Topic of 6. 知識 Is in a Section of Its Own

- **Rule**: In a task with the status 尚未開始, 進行中 or 等待中, each item of `適合寫成新 topic`, `適合併進現有 topic` and `不算知識` is in a section `#### <Title>`.
  No item is in `6. 知識` before its three `###` sections, but its first line can be the line that `knowledge_stamp.py` writes.
  A line with only `—` is not an item.
- **Cause**: task-rules.md gives one `####` section for each topic since 2026-12-10, and for each matter of `不算知識` since 2026-12-17, thus a reader finds each one by its heading.
  Before, a topic was an item `- 題名：<Title>` with many long sub items.
- **Exceptions**: The script does not examine a task with the status 完成 or 取消, or a file of the earlier layout.
  The script writes one message for each section, at the first item that is not in a `####` section.
- **Result**: FAIL.
- **Correct**: `### 適合寫成新 topic`, then `#### HPM 與 FRU`, then the item `- 定義：`.
- **Correct**: ``- 更新：2026-12-22 00:20，內容 `d1f4ea9e7cd6` ``, as the first line of `6. 知識`.
- **Incorrect**: `### 適合寫成新 topic`, then the item `- 題名：HPM 與 FRU。`.
- **The message**: `[FAIL] rule 31: …`, and below it, `Task 2: line 40 - an item of 適合寫成新 topic before its first "#### <Title>" section: put each topic or matter in a section of its own, as task-rules.md tells`.
