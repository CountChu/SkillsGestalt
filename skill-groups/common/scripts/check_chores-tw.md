# Chore Check Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-27`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-27`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：chapter、heading、icon、legend、rendering、rule doc、rule script、run record、scheme、vault、wikilink。

這些規則說明 `check_chores.py` 怎麼檢查一個 workspace 的 chore 檔、摘要與 run record。
`check_chores.py` 是這些規則的 rule script，本檔是它的 rule doc。
只在改規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `test_check_chores.py`：它照本檔的例子檢查 script。
`chore-rules.md` 說明怎麼寫 chore 檔與摘要。

摘要是 `--summary` 給的檔，例如 `dashboard/chore-summary.md`。
它的 `## 執行紀錄` 一節是 run record。
chore 檔是 `--chores-dir` 給的目錄裡的 `<name>.md`。
摘要的一列也可以用文字寫出別的 agency 的 chore。
`config.yaml` 的 `agencies` 說明到哪裡找這種 chore 的檔。
加了 `--index`，script 從 git 的 index 讀 chore 檔與摘要，如 `hooks/hooks.md` 的規則 11 所說。

每條規則寫出編號、規則、原因、例外、結果與例子。
script 對每條規則寫一行，有 `[PASS]` 或 `[FAIL]`、規則的編號，以及簡短的規則。
在 `[FAIL]` 那一行的下面，它對找到的每個問題各寫一行。
本檔的訊息裡，`…` 是簡短的規則。

每個結果都是 FAIL，exit code 是 `1`。
指令不對，或 script 讀不到某個檔時，exit code 是 `2`。
摘要沒有 chore 的表時，也是 `2`。

## 1. The Directory Contains Only Chore Files

- **規則**：chore 檔的目錄只有 `<name>.md` 與摘要。
  名稱只有小寫字母、數字與連字號，以字母開頭。
- **原因**：chore 的名稱也是它的 wikilink 與它的 commit 開頭裡的名稱。
- **例外**：script 不檢查名稱以 `.` 開頭的檔。
  目錄不存在時，就是沒有檔。
- **結果**：FAIL。
- **對**：`alpha.md`。
- **錯**：`my_chore.md`，有 `_`。
- **訊息**：`[FAIL] rule 1: …`，下面是 `not a <name>.md file: my_chore.md`。

## 2. Each Row Has Six Cells

- **規則**：表格的每列有六格。
  第一格是本 workspace 的 chore 的 `[[<name>]]`，或別的 agency 的 chore 的文字 `<name>`。
- **原因**：規則 3 到 18 讀每一列的格子。
- **例外**：無。
- **結果**：FAIL。
- **對**：`| [[alpha]] | 2026-11-01 | 第一個 chore | 每週一 | 2026-11-03 | 🔁 |`。
- **錯**：`| [[alpha]] | 2026-11-01 | 第一個 chore | 每週一 | 🔁 |`。
- **訊息**：`[FAIL] rule 2: …`，下面是 `row 1: [[alpha]] | 2026-11-01 | 第一個 chore | 每週一 | 🔁`。

## 3. Each Chore File Has One Row

- **規則**：每個 chore 檔有一列 `[[<name>]]`，這種列也都有檔。
  文字的列不寫本 workspace 的檔的名稱。
- **原因**：agent 讀摘要，找出它要做的 chore。
- **例外**：無。
- **結果**：FAIL。
- **對**：檔 `alpha.md` 與列 `[[alpha]]`。
- **錯**：檔 `beta.md`，沒有它的列。
- **訊息**：`[FAIL] rule 3: …`，下面是 `no row for the file beta.md`。

## 4. A Row of Text Gives a Chore of an Agency

- **規則**：每個文字的列，寫的是 `config.yaml` 某個 agency 的 `chores/` 目錄裡有的 chore 檔名稱。
- **原因**：workspace 要讀得到別的 agency 的 chore 檔，才能做那個 chore。
- **例外**：無。
- **結果**：FAIL。
- **對**：列 `beta`，agency `Other` 有 `chores/beta.md`。
- **錯**：列 `gamma`，沒有 agency 有 `chores/gamma.md`。
- **訊息**：`[FAIL] rule 4: …`，下面是 `gamma: no agency of <config> has chores/gamma.md`。

## 5. The Rows Are in the Sequence of Their Dates

- **規則**：列照 Started 日期的順序，最新的在前。
  兩列的日期相同時，照名稱的順序。
- **原因**：agent 在最上面找到最新的 chore。
- **例外**：無。
- **結果**：FAIL。
- **對**：2026-11-05 開始的 `beta`，後面是 2026-11-01 開始的 `alpha`。
- **錯**：`alpha`，後面是 `beta`。
- **訊息**：`[FAIL] rule 5: …`，下面是 `rows:     alpha, beta` 與 `expected: beta, alpha`。

## 6. Each Chore File Starts with Its Heading

- **規則**：每個 chore 檔的第一行是 `# <name> - <title>`。
  `<name>` 是檔名，標題裡沒有 `|`。
- **原因**：摘要從這一行抄標題。
  標題裡的 `|` 會把表格的一格分成兩格。
- **例外**：script 允許標題前有空行。
- **結果**：FAIL。
- **對**：`alpha.md` 的開頭是 `# alpha - 第一個 chore`。
- **錯**：`alpha.md` 的開頭是 `# beta - 第一個 chore`。
- **訊息**：`[FAIL] rule 6: …`，下面是 `alpha.md opens with: # beta - 第一個 chore`。

## 7. Each Row Has the Title of Its File

- **規則**：每列的 Title 格是它的 chore 檔的標題。
- **原因**：agent 在摘要裡用標題找 chore。
- **例外**：無。
- **結果**：FAIL。
- **對**：標題是 `# alpha - 第一個 chore`，Title 格是 `第一個 chore`。
- **錯**：標題是 `# alpha - 第一個 chore`，Title 格是 `第 1 個 chore`。
- **訊息**：`[FAIL] rule 7: …`，下面是 `alpha: row "第 1 個 chore", heading "第一個 chore"`。

## 8. Each Chore File Has Its Three Lines

- **規則**：本 workspace 的每個 chore 檔有 `**Status**：`、`**Started**：` 與 `**When**：` 三行。
  Status 行有狀態的字與 `——`，Started 行以日期 `yyyy-mm-dd` 開頭。
- **原因**：規則 9、10 與 11 讀這三行。
- **例外**：script 不檢查別的 agency 的 chore 的這三行。
- **結果**：FAIL。
- **對**：`**When**：每週一`。
- **錯**：檔裡沒有 `**When**：` 行。
- **訊息**：`[FAIL] rule 8: …`，下面是 `alpha: no When line`。

## 9. Each Row Has the Started Date of Its File

- **規則**：每列的 Started 格是日期。
  本 workspace 的 chore，是它的檔的 Started 行的日期。
- **原因**：摘要要與檔一致。
- **例外**：無。
- **結果**：FAIL。
- **對**：Started 行是 `**Started**：2026-11-01，原因。`，Started 格是 `2026-11-01`。
- **錯**：Started 行是 `**Started**：2026-11-01，原因。`，Started 格是 `2026-10-31`。
- **訊息**：`[FAIL] rule 9: …`，下面是 `alpha: row 2026-10-31, file 2026-11-01`。

## 10. Each Row Has the When Line of Its File

- **規則**：每列的何時要做格，是它的 chore 檔 When 行的文字。
- **原因**：agent 讀這一格，知道 chore 何時要做。
- **例外**：無。
- **結果**：FAIL。
- **對**：When 行是 `**When**：每週一`，格是 `每週一`。
- **錯**：When 行是 `**When**：每週一`，格是 `每週二`。
- **訊息**：`[FAIL] rule 10: …`，下面是 `alpha: row "每週二", When "每週一"`。

## 11. Each Row Has the Icon of Its Status

- **規則**：每列的 Status 格是 🔁、⏸️ 或 ⏹️。
  本 workspace 的 chore，是 Status 行那個字的 icon：使用中 🔁、暫停 ⏸️、停用 ⏹️。
- **原因**：agent 只做是 🔁 的 chore。
- **例外**：無。
- **結果**：FAIL。
- **對**：Status 行的開頭是 `**Status**：使用中——`，格是 `🔁`。
- **錯**：Status 行的開頭是 `**Status**：使用中——`，格是 `⏸️`。
- **訊息**：`[FAIL] rule 11: …`，下面是 `alpha: row ⏸️, Status "使用中"`。

## 12. The Legend Follows the Table

- **規則**：表格之後第一個不是空的行，開頭是 `Status：🔁 使用中`。
- **原因**：圖例說明每個 icon 是什麼。
- **例外**：無。
- **結果**：FAIL。
- **對**：表格下面是 `Status：🔁 使用中　⏸️ 暫停　⏹️ 停用。`。
- **錯**：表格下面直接是 `## 執行紀錄`。
- **訊息**：`[FAIL] rule 12: …`，下面是 `found: ## 執行紀錄`。

## 13. Each Link Finds a File

- **規則**：本 workspace 的 chore 檔裡的每個 link，都找得到存在的檔。
  - wikilink 用名稱在 `--vault` 的 vault 裡找它的檔。
    在 git repository 裡，vault 只有 git 追蹤或沒有忽略的檔。
  - 相對路徑的 Markdown link 從 chore 檔的目錄找它的檔。
- **原因**：在 Obsidian 裡，點一個找不到檔的 wikilink，會做出一個空的 note。
- **例外**：script 不檢查 fenced block 或 inline code 裡的 link。
  它不檢查以 scheme、`#` 或 `/` 開頭，或含有 `<` 或 `{` 的 Markdown link。
- **結果**：FAIL。
- **對**：`[[alpha]]`，vault 裡有 `alpha.md`。
- **錯**：`[[nothing]]`，vault 裡沒有 `nothing.md`。
- **訊息**：`[FAIL] rule 13: …`，下面是 `alpha: [[nothing]]`。

## 14. The Chapters Are in Sequence

- **規則**：本 workspace 的每個 chore 檔有五個 `##` chapter，沒有其他的 `##` 標題：`1. 目的`、`2. 何時要做`、`3. 怎麼做`、`4. 驗證` 與 `5. 與其他 task、chore 的關係`。
- **原因**：別的 session 在每個 chapter 找 chore 的那一部分。
- **例外**：script 不檢查 fenced block。
- **結果**：FAIL。
- **對**：五個 chapter，照它們的順序。
- **錯**：`## 4. 驗證` 在 `## 3. 怎麼做` 之前。
- **訊息**：`[FAIL] rule 14: …`，下面是 `alpha: "##" chapters ['1. 目的', '2. 何時要做', '4. 驗證', '3. 怎麼做', '5. 與其他 task、chore 的關係'], expected ['1. 目的', '2. 何時要做', '3. 怎麼做', '4. 驗證', '5. 與其他 task、chore 的關係']`。

## 15. The Run Records Are in Sequence

- **規則**：摘要的 `## 執行紀錄` 一節，對你做過的每個 chore 有一節 `### <name>`。
  - 每個 `### <name>` 寫的是表格的一列，只出現一次，照表格的順序。
  - 它下面每一天的 run 是一節 `#### yyyy-mm-dd`，日期是對的日期。
    每天一節，最新的一天在前，沒有一天早於 Started 日期。
  - `## 執行紀錄` 一節之後沒有 `##` 標題。
- **原因**：agent 讀一個 chore 最新的 run，知道它是不是該做了。
- **例外**：沒做過的 chore 沒有這一節。
- **結果**：FAIL。
- **對**：`#### 2026-11-03`，後面是 `#### 2026-11-02`。
- **錯**：`#### 2026-11-02`，後面是 `#### 2026-11-03`。
- **訊息**：`[FAIL] rule 15: …`，下面是 `alpha: not one per day, newest first: 2026-11-02, 2026-11-03`。

## 16. Each Row Has Its Newest Run

- **規則**：每列的上次執行格，是它的 chore 的 run record 裡最新的一天；chore 沒有 run 時是 `—`。
- **原因**：agent 讀這一格，知道 chore 是不是該做了。
- **例外**：無。
- **結果**：FAIL。
- **對**：最新的 run 是 `#### 2026-11-03`，格是 `2026-11-03`。
- **錯**：最新的 run 是 `#### 2026-11-03`，格是 `2026-11-02`。
- **訊息**：`[FAIL] rule 16: …`，下面是 `alpha: row 2026-11-02, newest run 2026-11-03`。

## 17. A Chore Runs Only the Programs of a Skill Group

- **規則**：本 workspace 的 chore 檔裡，每個執行檔案的指令，路徑都寫成 `{skillGroups.X}/...`。
  X 是 `config.yaml` 的一個 skill group。
  runner（例如 `python`、`node` 或 `bash`）在路徑前面時，指令執行一個檔。
  路徑是指令的開頭時，指令也執行一個檔。
- **原因**：chore 沒有自己的程式。
  別的 agency 也做同一個 chore，它的 skill group 可能在別的目錄。
  所以，以 `skill-groups/common/` 開頭的路徑，在別的 agency 不能執行。
- **例外**：script 只檢查 inline code 與 fenced block。
  它不檢查沒有路徑的指令，例如 `git` 或 `gh`。
- **結果**：FAIL。
- **對**：`python {skillGroups.common}/scripts/check_chores.py`。
- **錯**：`python skill-groups/common/scripts/check_chores.py`。
- **訊息**：`[FAIL] rule 17: …`，下面是 `alpha: skill-groups/common/scripts/check_chores.py - write it as {skillGroups.X}/..., in a skill group`。

## 18. A Row of Text Does Not Give a Private Chore

- **規則**：文字的列不寫檔裡有 `**Private**：` 行的 chore。
- **原因**：private chore 只有它自己的 agency 做。
- **例外**：無。
- **結果**：FAIL。
- **對**：列 `beta`，`beta` 的檔沒有 `**Private**：` 行。
- **錯**：列 `beta`，`beta` 的檔有 `**Private**：` 行。
- **訊息**：`[FAIL] rule 18: …`，下面是 `beta: <path> is private - only its own agency does it`。

## 19. A Chore File Keeps the Terms of the Keep-English List

- **規則**：chore 檔像 TW twin 一樣，把 `references/tw-keep-english.md` 的每個 term 留成英文。
  script 在標題、文字與表格裡，找出那份清單的每個 Flagged rendering。
  它用的是與 `check_tasks.md` 規則 17 相同的函式。
  `common` skill group 在 workspace 裡時，這條規則也檢查它的 chore template：`templates/forge/chore-summary-tmp.md` 與 `templates/forge/chores/` 的三個檔。
- **原因**：同一個 term 在所有的檔裡要用同樣的字。
  template 會把它的字給 `setup_forge.py` 做出來的每一個 Forge。
- **例外**：
  - script 不檢查 fenced block、標題以外的 heading、inline code 或 link 的 target。
  - 它不檢查講 rendering 的那一行。
    這種行用 `「」` 引出 rendering，含有 `譯法`、`譯成`、`譯為`、`翻成` 或 `Flagged`，或 `譯` 靠近 rendering。
  - 標題下面有 `<!-- keep-english: off -->` 這一行時，script 不檢查這個檔。
  - 某一行在 list marker 之後有 `<!-- keep-english: ok -->` 時，script 不檢查那一行。
- **結果**：FAIL。
- **對**：`5. 只 commit 本 agency 自己的檔。`。
- **錯**：`5. 只提交本 agency 自己的檔。`。
- **訊息**：`[FAIL] rule 19: …`，下面是 `alpha: L13 提交→commit`。

## 20. No Chore File Is a TW Twin

- **規則**：沒有 chore 檔的名稱以 `-tw.md` 結尾。
- **原因**：chore 檔用繁體中文寫，沒有 TW twin。
  規則 1 允許這種名稱，因為它只有小寫字母與連字號。
- **例外**：無。
- **結果**：FAIL。
- **對**：只有 `alpha.md`。
- **錯**：`alpha.md` 與 `alpha-tw.md`。
- **訊息**：`[FAIL] rule 20: …`，下面是 `alpha-tw.md: a chore file has no TW twin - remove it, and write the chore file in Traditional Chinese`。
