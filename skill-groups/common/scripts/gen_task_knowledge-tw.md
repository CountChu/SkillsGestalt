# Task Knowledge Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-12-19`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-19`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：knowledge、rule doc、rule script、stale、topic、wiki。

這些規則說明 `gen_task_knowledge.py` 怎麼把每個 task 的知識寫成一張表。
`gen_task_knowledge.py` 是這些規則的 rule script，本檔是它的 rule doc。
只在改規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `test_gen_task_knowledge.py`：它照本檔的例子檢查 script。
`task-rules.md` 定出 task 的 `知識` 這一章的格式，script 讀的就是那個格式。

chore `knowledge-to-wiki` 把 task 的知識放進 wiki。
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

## 2. Each Task Has One Row

- **規則**：每個 task 檔在表裡有一列，沒有知識的 task 也有。
  task 的標題與狀態來自摘要的表 3。
  task 號碼最大的在最前面，子 task 在父 task 下面，也是號碼最大的在前。
- **原因**：這張表看得出哪些 task 沒有知識，狀態看得出這樣的 task 是不是已經完成。
  最新的 task 的知識，通常還不在 wiki 裡。
- **例外**：沒有。
- **結果**：script 印出列數與有知識的 task 數。
- **對**：`| [[Task 3]] | <title> | ⬜ | — | — | — | — |`，用在三個 section 都只有 `—` 的 task。
- **對**：順序是 Task 10、Task 2、Task 2.2、Task 2.1。
- **錯**：Task 2 在 Task 10 前面。

## 3. A Cell Gives the Titles of Its Section

- **規則**：知識的三欄各列出自己那個 section 的 `####` 標題，每個標題是連到 task 裡那個 `####` 的連結。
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

## 5. A Long Title Has More Than One Line

- **規則**：task 的標題比 40 寬時，script 在裡面放 `<br>`，每一行都不比 40 寬。
  一個中文字的寬度是 2，一個 ASCII 字元的寬度是 1。
  script 把 `<br>` 放在標點之後，例如 `：` 或 `，`。
  一行在寬度 20 之後沒有標點時，`<br>` 在空格處。
  那裡也沒有空格時，`<br>` 在兩個字之間。
  可以的話，每一行的寬度都有 12 以上。
- **原因**：標題太長會讓它那一欄很寬，知識的三欄就不夠寬。
- **例外**：script 不拆開英文字、檔名、inline code 或 wikilink，它比 40 寬時也不拆。
  知識三欄裡的標題是連結，不放 `<br>`。
- **結果**：Title 那一欄不會太寬，標題的文字不變。
- **對**：`封存 compile-skill 與 gen-rsdc-skill，<br>取消 Task 72`。
- **錯**：`2<br>個缺口` 與 `Step<br>6`：數字要和它的字留在同一行。

## 6. The Column 知識更新 Shows If the Knowledge Is Stale

- **規則**：這一欄寫出知識那一章第一行的日期，那一行由 `knowledge_stamp.py` 寫；時與分不寫，只留在 task 裡。
  在那一行的時間之後，task 的第 1 到 5 章沒有改，日期前面是 ✅；改過，前面是 ⚠️。
  那一章沒有這一行時，這一欄是 `—`。
- **原因**：知識的三欄看不出有沒有人或 skill 檢視過這個 task，也看不出 task 在那之後有沒有改。
- **例外**：只改空格、表格的線、狀態圖示或註解，不算改。
  改 task 的狀態、知識或日誌，也不算。
- **結果**：⚠️ 與 `—` 指出 skill `write-knowledge` 該檢視的 task。
- **對**：`✅ 2026-12-22`，用在沒有改過的 task。
- **對**：`⚠️ 2026-12-22`，在 `2. 結論` 的文字改了之後。
- **錯**：只改了日誌，卻是 `⚠️ 2026-12-22`。
