# Chore Check Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-27`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-27`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: chapter, heading, icon, legend, rendering, rule doc, rule script, run record, scheme, vault, wikilink.

These rules tell how `check_chores.py` examines the chore files, the summary and the run records of a workspace.
`check_chores.py` is the rule script of these rules, and this file is its rule doc.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_check_chores.py`: it examines the script against the examples of this file.
`chore-rules.md` tells how to write the chore files and the summary.

The summary is the file that `--summary` gives, for example `dashboard/chore-summary.md`.
Its section `## 執行紀錄` contains the run records.
The chore files are the files `<name>.md` in the directory that `--chores-dir` gives.
A row of the summary can also give, as text, a chore of a different agency.
The `agencies` of `config.yaml` tell where to find the file of such a chore.
With `--index`, the script reads the chore files and the summary from the index of git, as rule 11 of `hooks/hooks.md` tells.

Each rule gives a number, the rule, its cause, its exceptions, its result and examples.
The script writes one line for each rule, with `[PASS]` or `[FAIL]`, the number of the rule and the rule in short.
Below a `[FAIL]` line, it writes one line for each problem that it found.
In the messages of this file, `…` is the rule in short.

Each result is FAIL, with the exit code `1`.
The exit code is `2` when the command is not correct, or when the script cannot read a file.
It is also `2` when the summary has no chore table.

## 1. The Directory Contains Only Chore Files

- **Rule**: The directory of the chore files contains only the files `<name>.md`, and the summary.
  A name has lowercase letters, digits and hyphens, and starts with a letter.
- **Cause**: The name of a chore is also the name in its wikilink and in the prefix of its commits.
- **Exceptions**: The script does not examine a file with a name that starts with `.`.
  When the directory is not there, it has no files.
- **Result**: FAIL.
- **Correct**: `alpha.md`.
- **Incorrect**: `my_chore.md`, which has `_`.
- **The message**: `[FAIL] rule 1: …`, and below it, `not a <name>.md file: my_chore.md`.

## 2. Each Row Has Six Cells

- **Rule**: Each row of the table has six cells.
  The first cell is `[[<name>]]` for a chore of this workspace, or `<name>` as text for a chore of a different agency.
- **Cause**: Rules 3 to 18 read the cells of each row.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `| [[alpha]] | 2026-11-01 | 第一個 chore | 每週一 | 2026-11-03 | 🔁 |`.
- **Incorrect**: `| [[alpha]] | 2026-11-01 | 第一個 chore | 每週一 | 🔁 |`.
- **The message**: `[FAIL] rule 2: …`, and below it, `row 1: [[alpha]] | 2026-11-01 | 第一個 chore | 每週一 | 🔁`.

## 3. Each Chore File Has One Row

- **Rule**: Each chore file has one row `[[<name>]]`, and each such row has a file.
  A row of text does not give the name of a file of this workspace.
- **Cause**: An agent reads the summary to find the chores that it must do.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: The file `alpha.md` and the row `[[alpha]]`.
- **Incorrect**: The file `beta.md`, and no row for it.
- **The message**: `[FAIL] rule 3: …`, and below it, `no row for the file beta.md`.

## 4. A Row of Text Gives a Chore of an Agency

- **Rule**: Each row of text gives the name of a chore file that one agency of `config.yaml` has, in its `chores/` directory.
- **Cause**: A workspace can do a chore of a different agency only when it can read that chore file.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: The row `beta`, and the agency `Other` has `chores/beta.md`.
- **Incorrect**: The row `gamma`, and no agency has `chores/gamma.md`.
- **The message**: `[FAIL] rule 4: …`, and below it, `gamma: no agency of <config> has chores/gamma.md`.

## 5. The Rows Are in the Sequence of Their Dates

- **Rule**: The rows are in the sequence of their Started dates, the newest first.
  When two rows have the same date, they are in the sequence of their names.
- **Cause**: An agent finds the newest chores at the top.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `beta`, which started on 2026-11-05, and after it, `alpha`, which started on 2026-11-01.
- **Incorrect**: `alpha`, and after it, `beta`.
- **The message**: `[FAIL] rule 5: …`, and below it, `rows:     alpha, beta` and `expected: beta, alpha`.

## 6. Each Chore File Starts with Its Heading

- **Rule**: The first line of each chore file is `# <name> - <title>`.
  `<name>` is the name of the file, and the title has no `|`.
- **Cause**: The summary copies the title from this line.
  A `|` in the title divides a cell of the table into two cells.
- **Exceptions**: The script permits empty lines before the heading.
- **Result**: FAIL.
- **Correct**: `alpha.md` starts with `# alpha - 第一個 chore`.
- **Incorrect**: `alpha.md` starts with `# beta - 第一個 chore`.
- **The message**: `[FAIL] rule 6: …`, and below it, `alpha.md opens with: # beta - 第一個 chore`.

## 7. Each Row Has the Title of Its File

- **Rule**: The Title cell of each row is the title in the heading of its chore file.
- **Cause**: An agent finds a chore by its title in the summary.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: The heading is `# alpha - 第一個 chore`, and the Title cell is `第一個 chore`.
- **Incorrect**: The heading is `# alpha - 第一個 chore`, and the Title cell is `第 1 個 chore`.
- **The message**: `[FAIL] rule 7: …`, and below it, `alpha: row "第 1 個 chore", heading "第一個 chore"`.

## 8. Each Chore File Has Its Three Lines

- **Rule**: Each chore file of this workspace has the lines `**Status**：`, `**Started**：` and `**When**：`.
  The Status line has a word of the status and `——`, and the Started line starts with a date `yyyy-mm-dd`.
- **Cause**: Rules 9, 10 and 11 read these lines.
- **Exceptions**: The script does not examine the three lines of a chore of a different agency.
- **Result**: FAIL.
- **Correct**: `**When**：每週一`.
- **Incorrect**: The file has no `**When**：` line.
- **The message**: `[FAIL] rule 8: …`, and below it, `alpha: no When line`.

## 9. Each Row Has the Started Date of Its File

- **Rule**: The Started cell of each row is a date.
  For a chore of this workspace, it is the date of the Started line of its file.
- **Cause**: The summary must agree with the files.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: The Started line is `**Started**：2026-11-01，原因。`, and the Started cell is `2026-11-01`.
- **Incorrect**: The Started line is `**Started**：2026-11-01，原因。`, and the Started cell is `2026-10-31`.
- **The message**: `[FAIL] rule 9: …`, and below it, `alpha: row 2026-10-31, file 2026-11-01`.

## 10. Each Row Has the When Line of Its File

- **Rule**: The 何時要做 cell of each row is the text of the When line of its chore file.
- **Cause**: An agent reads this cell to know when a chore is due.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: The When line is `**When**：每週一`, and the cell is `每週一`.
- **Incorrect**: The When line is `**When**：每週一`, and the cell is `每週二`.
- **The message**: `[FAIL] rule 10: …`, and below it, `alpha: row "每週二", When "每週一"`.

## 11. Each Row Has the Icon of Its Status

- **Rule**: The Status cell of each row is 🔁, ⏸️ or ⏹️.
  For a chore of this workspace, it is the icon of the word of the Status line: 使用中 🔁, 暫停 ⏸️ and 停用 ⏹️.
- **Cause**: An agent does only the chores that have 🔁.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: The Status line starts with `**Status**：使用中——`, and the cell is `🔁`.
- **Incorrect**: The Status line starts with `**Status**：使用中——`, and the cell is `⏸️`.
- **The message**: `[FAIL] rule 11: …`, and below it, `alpha: row ⏸️, Status "使用中"`.

## 12. The Legend Follows the Table

- **Rule**: The first line after the table that is not empty starts with `Status：🔁 使用中`.
- **Cause**: The legend tells what each icon is.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `Status：🔁 使用中　⏸️ 暫停　⏹️ 停用。` below the table.
- **Incorrect**: `## 執行紀錄` directly below the table.
- **The message**: `[FAIL] rule 12: …`, and below it, `found: ## 執行紀錄`.

## 13. Each Link Finds a File

- **Rule**: Each link in a chore file of this workspace finds a file that exists.
  - A wikilink finds its file by its name in the vault of `--vault`.
    In a git repository, the vault has only the files that git tracks or does not ignore.
  - A relative Markdown link finds its file from the directory of the chore files.
- **Cause**: In Obsidian, a click on a wikilink that finds no file makes an empty note.
- **Exceptions**: The script does not examine a link in a fenced block or in inline code.
  It does not examine a Markdown link that starts with a scheme, `#` or `/`, or that contains `<` or `{`.
- **Result**: FAIL.
- **Correct**: `[[alpha]]`, and the file `alpha.md` is in the vault.
- **Incorrect**: `[[nothing]]`, and no file `nothing.md` is in the vault.
- **The message**: `[FAIL] rule 13: …`, and below it, `alpha: [[nothing]]`.

## 14. The Chapters Are in Sequence

- **Rule**: Each chore file of this workspace has the five `##` chapters, and no other `##` heading: `1. 目的`, `2. 何時要做`, `3. 怎麼做`, `4. 驗證` and `5. 與其他 task、chore 的關係`.
- **Cause**: A different session finds each part of a chore in its chapter.
- **Exceptions**: The script does not examine a fenced block.
- **Result**: FAIL.
- **Correct**: The five chapters, in their sequence.
- **Incorrect**: `## 4. 驗證` is before `## 3. 怎麼做`.
- **The message**: `[FAIL] rule 14: …`, and below it, `alpha: "##" chapters ['1. 目的', '2. 何時要做', '4. 驗證', '3. 怎麼做', '5. 與其他 task、chore 的關係'], expected ['1. 目的', '2. 何時要做', '3. 怎麼做', '4. 驗證', '5. 與其他 task、chore 的關係']`.

## 15. The Run Records Are in Sequence

- **Rule**: The section `## 執行紀錄` of the summary has one section `### <name>` for each chore that you did.
  - Each `### <name>` gives a row of the table, one time, in the sequence of the table.
  - Below it, each day of a run is a section `#### yyyy-mm-dd`, with a correct date.
    There is one section for each day, the newest day first, and no day is before the Started date.
  - No `##` heading follows the section `## 執行紀錄`.
- **Cause**: An agent reads the newest run of a chore to know if the chore is due.
- **Exceptions**: A chore that you did not do has no section.
- **Result**: FAIL.
- **Correct**: `#### 2026-11-03`, and after it, `#### 2026-11-02`.
- **Incorrect**: `#### 2026-11-02`, and after it, `#### 2026-11-03`.
- **The message**: `[FAIL] rule 15: …`, and below it, `alpha: not one per day, newest first: 2026-11-02, 2026-11-03`.

## 16. Each Row Has Its Newest Run

- **Rule**: The 上次執行 cell of each row is the newest day of the run records of its chore, or `—` when the chore has no run.
- **Cause**: An agent reads this cell to know if the chore is due.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: The newest run is `#### 2026-11-03`, and the cell is `2026-11-03`.
- **Incorrect**: The newest run is `#### 2026-11-03`, and the cell is `2026-11-02`.
- **The message**: `[FAIL] rule 16: …`, and below it, `alpha: row 2026-11-02, newest run 2026-11-03`.

## 17. A Chore Runs Only the Programs of a Skill Group

- **Rule**: Each command of a chore file of this workspace that runs a file gives the path as `{skillGroups.X}/...`.
  X is a skill group of `config.yaml`.
  A command runs a file when a runner, for example `python`, `node` or `bash`, comes before the path.
  It also runs a file when the path is the start of the command.
- **Cause**: A chore has no program of its own.
  A different agency does the same chore, and its skill group can be in a different directory.
  Thus, a path that starts with `skill-groups/common/` does not operate in a different agency.
- **Exceptions**: The script examines only inline code and fenced blocks.
  It does not examine a command that has no path, for example `git` or `gh`.
- **Result**: FAIL.
- **Correct**: `python {skillGroups.common}/scripts/check_chores.py`.
- **Incorrect**: `python skill-groups/common/scripts/check_chores.py`.
- **The message**: `[FAIL] rule 17: …`, and below it, `alpha: skill-groups/common/scripts/check_chores.py - write it as {skillGroups.X}/..., in a skill group`.

## 18. A Row of Text Does Not Give a Private Chore

- **Rule**: No row of text gives a chore that has a `**Private**：` line in its file.
- **Cause**: Only the agency of a private chore does it.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: The row `beta`, and the file of `beta` has no `**Private**：` line.
- **Incorrect**: The row `beta`, and the file of `beta` has a `**Private**：` line.
- **The message**: `[FAIL] rule 18: …`, and below it, `beta: <path> is private - only its own agency does it`.

## 19. A Chore File Keeps the Terms of the Keep-English List

- **Rule**: A chore file keeps in English each term of `references/tw-keep-english.md`, as a TW twin does.
  The script finds each Flagged rendering of that list in the title, in the text and in the tables.
  It uses the same function as rule 17 of `check_tasks.md`.
  When the `common` skill group is in the workspace, the rule also examines its chore templates: `templates/forge/chore-summary-tmp.md` and the three files of `templates/forge/chores/`.
- **Cause**: The same term must have the same words in all the files.
  A template gives its words to each Forge that `setup_forge.py` makes.
- **Exceptions**:
  - The script does not examine a fenced block, a heading other than the title, inline code or the target of a link.
  - It does not examine a line that is about a rendering.
    Such a line quotes the rendering in `「」`, contains `譯法`, `譯成`, `譯為`, `翻成` or `Flagged`, or has `譯` near the rendering.
  - When the line `<!-- keep-english: off -->` is below the heading, the script does not examine the file.
  - When a line has the text `<!-- keep-english: ok -->` after its list marker, the script does not examine that line.
- **Result**: FAIL.
- **Correct**: `5. 只 commit 本 agency 自己的檔。`.
- **Incorrect**: `5. 只提交本 agency 自己的檔。`.
- **The message**: `[FAIL] rule 19: …`, and below it, `alpha: L13 提交→commit`.

## 20. No Chore File Is a TW Twin

- **Rule**: No chore file has a name that ends with `-tw.md`.
- **Cause**: A chore file is in Traditional Chinese, and it has no TW twin.
  Rule 1 permits such a name, because it has only lowercase letters and hyphens.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: Only `alpha.md`.
- **Incorrect**: `alpha.md` and `alpha-tw.md`.
- **The message**: `[FAIL] rule 20: …`, and below it, `alpha-tw.md: a chore file has no TW twin - remove it, and write the chore file in Traditional Chinese`.
