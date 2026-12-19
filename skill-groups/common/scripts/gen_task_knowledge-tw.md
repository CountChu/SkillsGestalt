# Task Knowledge Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-12-19`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-19`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：knowledge、rule doc、rule script、topic、wiki。

這些規則說明 `gen_task_knowledge.py` 怎麼把每個 task 的知識寫成一張表。
`gen_task_knowledge.py` 是這些規則的 rule script，本檔是它的 rule doc。
只在改規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `test_gen_task_knowledge.py`：它照本檔的例子檢查 script。
`task-rules.md` 定出 task 的 `知識` 這一章的格式，script 讀的就是那個格式。

chore `write-task-knowledge` 把 task 的知識放進 wiki。
它用這張表找出還不在 wiki 裡的知識。
script 把表寫到 `dashboard/task-knowledge.md`，不改任何 task。

每條規則寫出編號、規則、原因、例外、結果與例子。

## 1. The Script Operates at the Root of the Workspace

- **規則**：目錄 `tasks` 與檔案 `dashboard/task-summary.md` 在目前的目錄裡。
- **原因**：使用這支 script 的 workspace 不只一個，每個 workspace 有自己的 task。
  所以 script 不能從自己的位置找到 task。
- **例外**：`--tasks-dir`、`--summary` 與 `--out` 給別的路徑。
- **結果**：FAIL：script 不寫任何檔。
- **對**：你從一個 Forge 的根目錄執行 script，它讀那個 Forge 的 task。
- **錯**：你從 `dashboard/` 執行 script。
- **訊息**：`[FAIL] rule 1: tasks is not there: run the script from the root of the workspace, or give --tasks-dir and --summary`。

## 2. Each Task with Knowledge Has One Row

- **規則**：`知識` 的 section 裡有項目或 `####` 標題的 task，每個在表裡有一列。
  task 的標題來自摘要的表 3。
  task 號碼最大的在最前面，子 task 在父 task 下面，也是號碼最大的在前。
- **原因**：最新的 task 的知識，通常還不在 wiki 裡。
- **例外**：三個 section 都只有 `—` 的 task 沒有列。
- **結果**：script 印出列數。
- **對**：順序是 Task 10、Task 2、Task 2.2、Task 2.1。
- **錯**：Task 2 在 Task 10 前面。

## 3. A Cell Gives the Titles of Its Section

- **規則**：三欄各列出自己那個 section 的 `####` 標題，每個標題是連到 task 裡那個 `####` 的連結。
- **原因**：每個 `####` section 是一個 topic，chore 一次把一個 topic 放進 wiki。
- **例外**：section 可能有項目而沒有 `####`，因為那個 task 是在有這個格式之前做的。
  這時格子寫出項目的數目，連結連到那個 `###` section。
- **結果**：格子裡每個標題一行；section 沒有知識時是 `—`。
- **對**：`[[Task 2#甲\|甲]]`。
- **對**：`[[Task 1#適合寫成新 topic\|2 項]]`，用在有兩個項目、沒有 `####` 的 section。
- **錯**：有兩個項目、沒有 `####` 的 section 寫成 `—`。

## 4. A Title That Is in the Wiki Has ✅

- **規則**：section 的第一項以 `- ✅` 開頭時，標題有 ✅。
  標題的下一行寫出 `→`、topic 的連結，以及項目有寫時的 topic 的 `§N`。
- **原因**：chore 不可以再寫一次同樣的知識，而連結指出知識在哪裡。
- **例外**：項目沒有 Markdown 連結時，格子只寫 ✅ 與標題。
- **結果**：標題有 ✅，chore 略過它。
- **對**：`✅ [[Task 2#乙\|乙]]<br>&emsp;→ [Topic B](obsidian://open?vault=W&file=b.md) §3`。
- **錯**：section 的第二項以 `- ✅` 開頭，標題卻有 ✅。
