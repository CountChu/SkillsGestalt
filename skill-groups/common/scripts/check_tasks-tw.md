# Task Check Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-27`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-27`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：bold、check box、date stamp、dependency、icon、list marker、log、rendering、rule doc、rule script、scheme、snapshot、subtable、target、topic、tree line、URI。

這些規則說明 `check_tasks.py` 怎麼檢查一個 workspace 的 task 檔與摘要。
`check_tasks.py` 是這些規則的 rule script，本檔是它的 rule doc。
只在改規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `test_check_tasks.py`：它照本檔的例子檢查 script。
`task-rules.md` 說明怎麼寫 task 檔與摘要。

摘要是 `--summary` 給的檔，例如 `dashboard/task-summary.md`。
task 檔是 `--tasks-dir` 給的目錄裡的 `Task N.md` 與 `Task N.M.md`。
wikilink 在 `--vault` 給的 vault 裡找它的檔。
加了 `--index`，script 從 git 的 index 讀 task 檔與摘要，如 `hooks/hooks.md` 的規則 10 所說。

每條規則寫出編號、規則、原因、例外、結果與例子。
script 對每條規則寫一行，有 `[PASS]`、`[WARN]` 或 `[FAIL]`、規則的編號，以及簡短的規則。
規則 2 有三行這樣的行。
在 `[FAIL]` 或 `[WARN]` 那一行的下面，它對找到的每個問題各寫一行。
本檔的訊息裡，`…` 是簡短的規則。

只有規則 18 會報 WARN。
WARN 不改變結果；FAIL 讓結果變成 FAIL，exit code 是 `1`。
指令不對，或 script 讀不到某個檔時，exit code 是 `2`。
摘要沒有表 3 時，也是 `2`。

有些規則對 task 檔的舊格式（有八個 chapter）有例外。
目前只有 `Task 62.md` 與 `Task 136.md` 是舊格式。

## 1. Each Number Has a File or Is on the 空號 Line

- **規則**：task 檔的目錄只有 `Task N.md`、`Task N.M.md` 與摘要。
  從 1 到最大號的每個號碼都有檔，或在摘要的 `空號：` 行，但不能兩者都是。
  每個 task 的 sub task 號碼也照這條規則。
  `空號：` 行上的每個號碼只出現一次。
  每個 sub task 都有它的 task 的檔。
- **原因**：號碼沒有檔又不在那一行時，workspace 看不出它的 task 在哪裡。
  號碼有檔又在那一行時，說了兩件不同的事。
- **例外**：script 不檢查名稱以 `.` 開頭的檔。
- **結果**：FAIL。
- **對**：檔是 `Task 1.md` 與 `Task 3.md`，那一行是 `空號：2。`，下面有規則 24 的那一句。
- **錯**：檔是 `Task 1.md` 與 `Task 3.md`，摘要沒有 `空號：` 行。
  另一個錯的例子：目錄裡還有 `Task 1-tw.md`，但 task 檔沒有 TW twin。
- **訊息**：`[FAIL] rule 1: …`，下面是 `tasks with no file, not on the 空號 line: 2`。

## 2. The Rows of Table 3 Agree with the Files

- **規則**：摘要的表 3 對每個 task 檔有一列。
  - 每列有五格，開頭是 link `[[Task N]]`。
  - 列照號碼的順序，最新的 task 在前。
    一個 task 的 sub task 緊接在它下面，照號碼的順序。
  - 每個 sub task 的 link 前面有 tree line。
    一個 task 的最後一個 sub task 用 `└─`，其他的 sub task 用 `├─`。
    task 沒有 tree line。
- **原因**：agent 讀摘要，不讀檔。
  某一列與它的檔不一致時，agent 拿到的資料就不對。
- **例外**：無。
- **結果**：FAIL。
  script 為這條規則寫三行：一行查格子，一行查順序，一行查 tree line。
- **對**：列是 `[[Task 2]]`、`└─ [[Task 2.1]]` 與 `[[Task 1]]`。
- **錯**：列是 `[[Task 1]]`、`[[Task 2]]` 與 `└─ [[Task 2.1]]`。
- **訊息**：`[FAIL] rule 2: one row per file, …`，下面是 `rows:  1, 2, 2.1` 與 `files: 2, 2.1, 1`。

## 3. Each Row Links to Its Own File

- **規則**：每列的 link 是 `[[Task N]]`，且目錄裡有 `Task N.md`。
- **原因**：指向別的檔的 link，會讓 agent 去到錯的 task。
- **例外**：無。
- **結果**：FAIL。
- **對**：`Task 2.md` 那一列的開頭是 `[[Task 2]]`。
- **錯**：link 不同或沒有檔的列，規則 2 會先找到。
  所以這條規則目前找不到問題。
- **訊息**：`[FAIL] rule 3: …`，下面是 `Task 2: links to [[Task 3]]`。

## 4. Each File Starts with Its Heading

- **規則**：每個 task 檔的第一行是 `# Task N - <title>`。
  N 是檔名裡的號碼，標題裡沒有 `|`。
- **原因**：摘要與 Related 表從這一行抄標題。
  標題裡的 `|` 會把表格的一格分成兩格。
- **例外**：script 允許標題前有空行。
- **結果**：FAIL。
- **對**：`Task 2.md` 的開頭是 `# Task 2 - 第二個`。
- **錯**：`Task 2.md` 的開頭是 `# Task 3 - 第二個`。
- **訊息**：`[FAIL] rule 4: …`，下面是 `Task 2.md opens with: # Task 3 - 第二個`。

## 5. Each Row Has the Title of Its File

- **規則**：每列的 Title 格是它的檔的標題。
- **原因**：agent 在摘要裡用標題找 task。
- **例外**：無。
- **結果**：FAIL。
- **對**：標題是 `# Task 2 - 第二個`，Title 格是 `第二個`。
- **錯**：標題是 `# Task 2 - 第二個`，Title 格是 `第 2 個`。
- **訊息**：`[FAIL] rule 5: …`，下面是 `Task 2: row "第 2 個", heading "第二個"`。

## 6. Each File Has a Status Item and a Raised Item

- **規則**：每個 task 檔的 head 有 Status 項與 Raised 項。
  - Status 清單只有一項，開頭是狀態的字與 `——`。
  - Raised 項的開頭是日期 `yyyy-mm-dd`。
- **原因**：規則 7、8、15 與 21 讀這兩項。
- **例外**：舊格式的檔把每個值寫在粗體名稱那一行，例如 `**Status**：完成——…`。
- **結果**：FAIL。
- **對**：`**Status**：`，下面只有一項 `- 進行中——Step 1 完成。`。
- **錯**：`**Status**：`，下面有兩項 `- 進行中——Step 1 完成。` 與 `- 下一步是 Step 2。`。
- **訊息**：`[FAIL] rule 6: …`，下面是 `Task 2: the Status list has 2 items, not one`。

## 7. Each Row Has the Raised Date of Its File

- **規則**：表 3 每列的 Raised 格，是它的檔的 Raised 項的日期。
- **原因**：摘要要與檔一致。
- **例外**：無。
- **結果**：FAIL。
- **對**：Raised 項是 `- 2026-11-02，原因。`，Raised 格是 `2026-11-02`。
- **錯**：Raised 項是 `- 2026-11-02，原因。`，Raised 格是 `2026-11-03`。
- **訊息**：`[FAIL] rule 7: …`，下面是 `Task 2: row 2026-11-03, file 2026-11-02`。

## 8. Each Row Has the Icon of Its Status

- **規則**：每列的 Status 格，是 Status 項那個字的 icon。
  字與 icon 是：尚未開始 ⬜、進行中 🔄、等待中 ⏸、完成 ✅、取消 ⊘。
- **原因**：表 1 與表 2 用 icon 找出還沒完成的 task。
- **例外**：無。
- **結果**：FAIL。
- **對**：Status 項的開頭是 `進行中——`，Status 格是 `🔄`。
- **錯**：Status 項的開頭是 `進行中——`，Status 格是 `⬜`。
- **訊息**：`[FAIL] rule 8: …`，下面是 `Task 2: row ⬜, Status "進行中"`。

## 9. The Legend Follows Table 3

- **規則**：表 3 之後第一個不是空的行，開頭是 `Status：⬜ 尚未開始`。
  那一行是標題 `## 4. 圖例` 時，標題的下一行以圖例開頭。
  圖例寫出每個 icon 與它的字：`⬜ 尚未開始`、`🔄 進行中`、`⏸ 等待中`、`✅ 完成` 與 `⊘ 取消`。
- **原因**：圖例說明每個 icon 是什麼。
- **例外**：無。
- **結果**：FAIL。
- **對**：`## 4. 圖例`，下面是 `Status：⬜ 尚未開始　🔄 進行中　⏸ 等待中　✅ 完成　⊘ 取消。`。
- **錯**：`## 4. 圖例`，下面在圖例之前先有 `空號：2。`。
- **訊息**：`[FAIL] rule 9: …`，下面是 `found: 空號：2。`。
  圖例沒有 `⏸ 等待中` 時，那一行是 `the legend has no "⏸ 等待中": add it`。

## 10. Each Link Finds a File

- **規則**：task 檔裡的每個 link 都找得到存在的檔。
  - wikilink 用名稱在 `--vault` 的 vault 裡找它的檔。
    在 git repository 裡，vault 只有 git 追蹤或沒有忽略的檔。
  - 相對路徑的 Markdown link 從 task 檔的目錄找它的檔。
  - `obsidian://open` link 在 Obsidian 的 vault 清單裡找它的 vault，再在那個 vault 裡找它的檔。
    link 裡沒有空格：每個空格寫成 `%20`。
- **原因**：在 Obsidian 裡，點一個找不到檔的 wikilink，會做出一個空的 note。
  壞掉的 link 也表示有檔搬走了或改了名稱。
- **例外**：
  - script 不檢查 fenced block 或 inline code 裡的 link。
  - 它不檢查以 scheme、`#` 或 `/` 開頭，或含有 `<` 或 `{` 的 Markdown link。
  - publish-gestalt 的 snapshot 不包含某些 path，例如 `skill-groups/archived/`。
    workspace 沒有這樣的 path 時（公開 repository 的 clone 就沒有），script 不檢查連進這個 path 的相對路徑 Markdown link。
  - `--obsidian-config` 給另一份 vault 清單。
- **結果**：FAIL。
- **對**：`[[Task 1]]`，vault 裡有 `Task 1.md`。
- **錯**：`[[Task 9]]`，vault 裡沒有 `Task 9.md`。
- **訊息**：`[FAIL] rule 10: …`，下面是 `Task 2: [[Task 9]]`。

## 11. Each File Has a Correct Depends On Item

- **規則**：每個 task 檔的 head 有 Depends on 項。
  它只給 link `[[Task N]]`，每項一個，或只有一項 `- —`。
- **原因**：規則 12、13 與 14 讀這一項的 link。
  不是 link 的文字，不是 script 能檢查的 dependency。
- **例外**：舊格式的檔把 link 寫在粗體名稱那一行，中間用 `、` 分開。
- **結果**：FAIL。
- **對**：`**Depends on**：`，下面是 `- [[Task 1]]`。
- **錯**：`**Depends on**：`，下面是 `- [[Task 1]] 先做完`。
- **訊息**：`[FAIL] rule 11: …`，下面是 `Task 2: [[Task 1]] 先做完`。

## 12. The Depends On Cell Agrees with the File

- **規則**：每列的 Depends on 格，照同樣的順序給出它的檔的 Depends on 項裡的 task。
  格裡每個 link 後面有它的 task 的 icon，例如 `[[Task 1]] ✅`，link 之間用 `、`。
  沒有 dependency 的 task，格裡寫 `—`。
- **原因**：摘要要與檔一致。
- **例外**：無。
- **結果**：FAIL。
- **對**：檔給 `[[Task 1]]`，格是 `[[Task 1]] ✅`。
- **錯**：檔給 `[[Task 1]]`，格是 `—`。
- **訊息**：`[FAIL] rule 12: …`，下面是 `Task 2: row —, file ['1']`。

## 13. Each Dependency Can Be Done

- **規則**：Depends on 項裡的每個 task 都有檔。
  沒有 task 依賴自己，也沒有一串 dependency 繞回它的第一個 task。
- **原因**：等自己的 task，或等一個在等它的 task，永遠不能開始。
- **例外**：無。
- **結果**：FAIL。
- **對**：Task 2 依賴 Task 1，Task 1 不依賴任何 task。
- **錯**：Task 2 依賴 Task 1，Task 1 依賴 Task 2。
- **訊息**：`[FAIL] rule 13: …`，下面是 `a loop: Task 2 -> Task 1 -> Task 2`。

## 14. The Icon in a Depends On Cell Is Current

- **規則**：Depends on 格裡每個 link 後面的 icon，是那個 task 現在那一列的 icon。
- **原因**：agent 從這個 icon 看出能不能開始這個 task。
- **例外**：無。
- **結果**：FAIL。
- **對**：Task 1 那一列是 `✅`，Task 2 的格是 `[[Task 1]] ✅`。
- **錯**：Task 1 那一列是 `✅`，Task 2 的格是 `[[Task 1]] 🔄`。
- **訊息**：`[FAIL] rule 14: …`，下面是 `Task 2: shows Task 1 as 🔄, which is now ✅`。

## 15. The Day Sections Are in Sequence

- **規則**：每個 task 檔有一個以上的 day section `### yyyy-mm-dd`，每個的日期都是對的日期。
  每天一個 section，最舊的一天在前。
  最舊的一天是 Raised 項的日期。
- **原因**：別的 session 照時間的順序讀 log。
- **例外**：舊格式的檔，最新的一天在前。
  script 不檢查 fenced block。
- **結果**：FAIL。
- **對**：`### 2026-11-02`，後面是 `### 2026-11-03`。
- **錯**：`### 2026-11-03`，後面是 `### 2026-11-02`。
- **訊息**：`[FAIL] rule 15: …`，下面是 `Task 2: not one per day, oldest first: 2026-11-03, 2026-11-02`。

## 16. The Chapters Are in Sequence

- **規則**：每個 task 檔有 `Task-tmp.md` 的七個 `##` chapter，沒有其他的 `##` 標題：`1. 背景`、`2. 結論`、`3. 規劃`、`4. 要做的`、`5. 驗證`、`6. 知識` 與 `7. 日誌`。
  day section 在最後一個 chapter 裡。
- **原因**：別的 session 在每個 chapter 找 task 的那一部分。
- **例外**：舊格式的檔有它的八個 chapter：`1. 背景`、`2. 結論`、`3. 過程`、`4. 要做的`、`5. 驗證`、`6. 與其他 task 的關係`、`7. 知識` 與 `8. 日誌`。
- **結果**：FAIL。
- **對**：七個 chapter，照它們的順序。
- **錯**：`## 6. 知識` 在 `## 5. 驗證` 之前。
- **訊息**：`[FAIL] rule 16: …`，下面是 `Task 2: "##" chapters ['1. 背景', '2. 結論', '3. 規劃', '4. 要做的', '6. 知識', '5. 驗證', '7. 日誌'], expected ['1. 背景', '2. 結論', '3. 規劃', '4. 要做的', '5. 驗證', '6. 知識', '7. 日誌'] (Task-tmp.md) or the earlier ['1. 背景', '2. 結論', '3. 過程', '4. 要做的', '5. 驗證', '6. 與其他 task 的關係', '7. 知識', '8. 日誌']`。

## 17. A Task File Keeps the Terms of the Keep-English List

- **規則**：task 檔像 TW twin 一樣，把 `references/tw-keep-english.md` 的每個 term 留成英文。
  script 在標題、文字與表格裡，找出那份清單的每個 Flagged rendering。
  `common` skill group 在 workspace 裡時，這條規則也檢查它的 task template：`templates/Task-tmp.md`、`templates/forge/Task-1-tmp.md` 與 `templates/forge/task-summary-tmp.md`。
- **原因**：同一個 term 在所有的檔裡要用同樣的字。
  template 會把它的字給每一個從它做出來的 task。
- **例外**：
  - script 不檢查 log、fenced block、標題以外的 heading、inline code 或 link 的 target。
  - 它不檢查講 rendering 的那一行。
    這種行用 `「」` 引出 rendering，含有 `譯法`、`譯成`、`譯為`、`翻成` 或 `Flagged`，或 `譯` 靠近 rendering。
  - 標題下面有 `<!-- keep-english: off -->` 這一行時，script 不檢查這個檔。
  - 某一行在 list marker 之後有 `<!-- keep-english: ok -->` 時，script 不檢查那一行。
- **結果**：FAIL。
- **對**：`- 從 Task-tmp.md 這份 template 做出檔案。`。
- **錯**：`- 從 Task-tmp.md 這份範本做出檔案。`。
- **訊息**：`[FAIL] rule 17: …`，下面是 `Task 2: L20 範本→template`。

## 18. Table 1 and Table 2 Agree with Table 3

- **規則**：表 1、表 2 與表 3 照這個順序。
  - 表 1 在它的粗體行 `**表 1：正在進行的 task**` 之後，列出表 3 裡是 🔄 的列。
    它不列是 ⏸ 的列。
  - 表 2 是一組 subtable，每個在它的粗體行 `**表 2.N：<title>**` 之後，編號是 2.1、2.2 等。
    它列出表 3 裡是 ⬜、🔄 或 ⏸ 的列。
    每個 subtable 有一列以上。
  - 表 1 或表 2 的一列，是表 3 那一列去掉 Raised 格。
    列照表 3 的順序，表 2 先按 subtable 分。
  - sub task 的上面有它的 task 那一列，sub task 在它的 task 的 subtable 裡。
    每張表重新算 tree line。
- **原因**：agent 先讀表 1 與表 2，不讀整張表 3。
- **例外**：
  - subtable 可以在其他列之後，留下完成或取消的 task。
    這種 task 的最後一個 day section 比昨天還早時，script 報 WARN，不報 FAIL。
  - 沒有表 1，或還是舊的表 2 的摘要，只在這條規則 FAIL。
- **結果**：FAIL。
  WARN 那一行是 `[WARN] rule 18: N task(s) in table 2 were done or canceled before yesterday: remove their rows`。
- **對**：Task 2 是 🔄，表 1 有它那一列。
- **錯**：Task 2 是 🔄，表 1 沒有它那一列。
- **訊息**：`[FAIL] rule 18: …`，下面是 `table 1 has 0 rows, table 3 gives 1`。

## 19. The Related Table Is Correct

- **規則**：`Task-tmp.md` 格式的檔，Related 項是 `- —`，或有 `Task` 與 `Reason` 兩欄的表。
  每個 Task 格是 `[[Task N]] - <title>`，標題是表 3 給的標題。
  別的 workspace 的 task，格是 `Task N @ <workspace> - <title>`。
- **原因**：不用點 link，標題就說出關係。
  表 3 沒有的標題，已經不是現在的標題。
- **例外**：Related 項的文字寫在粗體名稱那一行時，script 不檢查它。
- **結果**：FAIL。
- **對**：`| [[Task 1]] - 第一個 | 它先做好資料。 |`。
- **錯**：`| [[Task 1]] - 第 1 個 | 它先做好資料。 |`。
- **訊息**：`[FAIL] rule 19: …`，下面是 `Task 2: Related gives Task 1 the title "第 1 個", table 3 "第一個"`。

## 20. The Summary Has Four Sections

- **規則**：摘要只有這些 `##` 標題，照這個順序：`## 1. 正在進行的`、`## 2. 尚未完成的`、`## 3. 所有 Task` 與 `## 4. 圖例`。
  - 第一節有表 1。
  - 第二節有表 2 的 subtable。
  - 第三節有表 3。
  - 第四節以圖例開頭，`空號：` 行在它後面。
- **原因**：agent 在每一節找它的表。
- **例外**：無。
- **結果**：FAIL。
- **對**：四個標題，照它們的順序。
- **錯**：標題 `## 3. 所有的 Task`。
- **訊息**：`[FAIL] rule 20: …`，下面是 `the "##" headings are "## 1. 正在進行的", "## 2. 尚未完成的", "## 3. 所有的 Task", "## 4. 圖例", not "## 1. 正在進行的", "## 2. 尚未完成的", "## 3. 所有 Task", "## 4. 圖例"`。

## 21. Each Completed Day Has Only Its Summary and Its Results

- **規則**：`Task-tmp.md` 格式的檔，最後一個之前的每個 day section 只有 `#### 當天摘要` 與 `#### 當天成果` 兩個 topic。
  - `#### 當天摘要` 有一項以上，每項有一到五個子項。
    一個項目或子項目的下一句可以自成一行，照 `md-style.md`。
  - `#### 當天成果` 以 `- 狀態：<status>` 這一項開頭。
  - 狀態是完成或取消時，最後一個 day section 也只有這兩個 topic。
- **原因**：別的 session 讀每一天簡短的 record，不讀那一天的所有 step。
- **例外**：還沒完成的 task，最後一個 day section 可以有別的 topic。
- **結果**：FAIL。
- **對**：最後一天的前一天，section 有 `#### 當天摘要` 與 `#### 當天成果`。
- **錯**：最後一天的前一天，section 有 topic `#### 提出`。
- **訊息**：`[FAIL] rule 21: …`，下面是 `Task 2: 2026-11-02 has the topics 提出, not only 當天摘要 and 當天成果`。

## 22. No List Item Starts with a Check Box

- **規則**：task 檔的 list item 不以 `[ ]` 或 `[x]` 開頭。
  用 ⬜、🔄、⏸、✅ 或 ⊘ 開頭。
- **原因**：Obsidian 把這種項目顯示成 check box，完成的項目還會畫上一條刪除線。
- **例外**：script 不檢查 fenced block。
  它允許 inline code 裡，或項目開頭之後的 `[ ]` 或 `[x]`。
- **結果**：FAIL。
- **對**：`- ⬜ Step 2 - 寫 rule doc。`。
- **錯**：`- [ ] Step 2 - 寫 rule doc。`。
- **訊息**：`[FAIL] rule 22: …`，下面是 `Task 2: line 32 starts its list item with a check box: - [ ] Step 2 - 寫 rule doc。`。

## 23. A New Task Has a Number above the Largest Number

- **規則**：HEAD 裡沒有的 task 檔是新的 task。
  它的號碼大於 HEAD 與 `origin/main` 裡 task 的最大號。
- **原因**：agency 的每個 clone 都會加 task，snapshot 把它們放上 `origin/main`。
  兩個 clone 給兩個 task 同一個號碼時，兩個 task 的 commit 開頭會一樣。
- **例外**：
  - script 不檢查 sub task：它們的號碼在每個 task 裡從 1 開始。
  - script 讀本地 repository 的 `origin/main`，不做 fetch。
  - 目錄不在 git repository 裡時，script 不檢查這條規則。
    repository 沒有 `origin/main` 時，只檢查 HEAD。
- **結果**：FAIL。
- **對**：HEAD 有 Task 1 與 Task 2，`origin/main` 還有 Task 3，新的 task 是 Task 4。
- **錯**：HEAD 有 Task 1 與 Task 2，`origin/main` 還有 Task 3，新的 task 是 Task 3。
- **訊息**：`[FAIL] rule 23: …`，下面是 `Task 3: a new task, and the largest number at HEAD or on origin/main is 3: give it the number 4 or more`。

## 24. A Sentence Follows the 空號 Line

- **規則**：`空號：` 行的下一行，是說明這些號碼為什麼沒有檔的一句話。
  它不是空行，也不是標題、表格或另一行 `空號：`。
- **原因**：看到號碼沒有檔的人，要知道那個 task 移到了別的 workspace。
- **例外**：沒有 `空號：` 行的摘要，就沒有這一句。
  script 不檢查這一句的內容。
- **結果**：FAIL。
- **對**：`空號：2。`，下面是 `空號是移出本 workspace 的 task 留下的號碼，不再使用。`。
- **錯**：`空號：2。` 是摘要的最後一行。
- **訊息**：`[FAIL] rule 24: …`，下面是 `the 空號 line is not followed by a sentence: write that the tasks moved to a different workspace`。

## 25. No Placeholder of Task-tmp.md Stays

- **規則**：task 檔裡沒有 `Task-tmp.md` 的 placeholder，例如 `{GOAL_PART}` 或 `{YYYY-MM-DD}`。
  script 把 `common` skill group 的 `templates/Task-tmp.md` 裡每個大括號的文字都當成 placeholder。
- **原因**：留下的 placeholder 表示 template 有一部分沒有填值。
- **例外**：script 不檢查標題、fenced block 或 inline code。
  `Task-tmp.md` 沒有用到的大括號文字，不是 placeholder。
- **結果**：FAIL。
- **對**：`**Goal**：` 下面是 `- 一個結果。`。
- **錯**：`**Goal**：` 下面是 `- {GOAL}`。
- **訊息**：`[FAIL] rule 25: …`，下面是 `Task 2: line 7 - {GOAL}: replace it with its value`。

## 26. The Status Item Gives the State of the Work

- **規則**：在狀態的字與 `——` 之後，Status 項寫出工作的進度。
  狀態是等待中時，工作的進度是 `等 <who>：<what>`：task 在等的人或東西，以及在等的動作。
- **原因**：工作的進度告訴別的 session 從哪裡接著做。
  在等的 task 要說出該問誰、問什麼。
- **例外**：無。
- **結果**：FAIL。
- **對**：`- 進行中——Step 1 完成。`。
- **錯**：`- 進行中——`。
- **訊息**：`[FAIL] rule 26: …`，下面是 `Task 2: the Status item is "進行中——": write the state of the work after ——`。
  對 `- 等待中——PM 還沒回。`，那一行是 `Task 2: the Status item is "等待中——PM 還沒回。": write "等待中——等 <who>：<what>"`。

## 27. A Date Is Only in the Heading of a Day Section

- **規則**：`Task-tmp.md` 格式的檔：
  - `3. 規劃` 裡沒有 date stamp。
    date stamp 是括號裡的日期，只有日期，或加上一到六個字，例如 `（2026-11-02）` 或 `（2026-11-02 查）`。
  - 第 3 層以下的標題沒有日期，day section 的標題除外。
- **原因**：log 寫出每件工作是哪一天做的。
  `3. 規劃` 裡的 date stamp 把同一件事再寫一次，兩處可能不一致。
- **例外**：句子裡的日期是資料，不是 date stamp，例如 `2026-11-13 之後沒有 commit`。
  script 不檢查 fenced block 或 inline code。
- **結果**：FAIL。
- **對**：`3. 規劃` 裡的 `- 已有 3 個 commit。`。
- **錯**：`3. 規劃` 裡的 `- 已有 3 個 commit（2026-11-02）。`。
- **訊息**：`[FAIL] rule 27: …`，下面是 `Task 2: line 28 - "（2026-11-02）": remove it, the log gives the date`。
  標題的那一行是 `Task 2: line 46 - a date in a heading: remove it, the day section gives the date`。

## 28. Each Table Has Its Number and Its Name

- **規則**：`Task-tmp.md` 格式的檔，每張表格都從左邊界開始。
  它前面不是空的那一行，是 `**表 N：<name>**`。
  N 在檔裡從 1 開始，每張表格用下一個號碼。
  一組子表可以放在一張表格的位置：`**表 N.1：<name>**`、`**表 N.2：<name>**`，以及之後的號碼。
  這組子表之後的表格是表 N+1。
- **原因**：檔的其他地方用號碼指一張表格。
  縮排的表格，在有些 Markdown 檢視器裡不是表格。
- **例外**：head 的 Related 表沒有號碼，因為它的粗體行就是它的名稱。
  script 不檢查 fenced block。
- **結果**：FAIL。
- **對**：`**表 1：資料**`，下面是表格。
  也可以在表 1 之後用 `**表 2.1：Task 49.1**` 與 `**表 2.2：Task 49.2**`，再接 `**表 3：標記**`。
- **錯**：表格前面沒有粗體行。
- **訊息**：`[FAIL] rule 28: …`，下面是 `Task 2: line 20 - no "**表 1：<name>**" line before the table`。
  其他的行是 `表 3, where 表 2 or 表 2.1 comes next` 與 `the table is indented: start it at the left margin`。

## 29. An Item of 6. 知識 with ✅ Has the Link to Its Topic

- **規則**：在 `6. 知識` 裡，以 ✅ 開頭的項目有一個 link，指向你寫進去的 topic。
- **原因**：✅ 表示這一項已經寫進 topic，link 說出是哪一個 topic。
- **例外**：script 不檢查沒有 ✅ 的項目，因為它的 link 可能指向不是 topic 的 note。
- **結果**：FAIL。
- **對**：`- ✅ 用 git hook 檢查 commit：[[Git Hooks]]`。
- **錯**：`- ✅ 用 git hook 檢查 commit`。
- **訊息**：`[FAIL] rule 29: …`，下面是 `Task 2: line 40 - ✅ with no link: add the link to the topic`。

## 30. An Open Task Ends 1. 背景 with Its Plain Explanation

- **規則**：狀態是尚未開始、進行中或等待中的 task，`1. 背景` 的最後一節是 `### 白話說明`。
  這一節有文字，最後一行以 `一句話：` 開頭。
  script 不分 `一句話：`、`- 一句話：` 與 `**一句話**：`。
- **原因**：這樣，不懂這個領域的讀者也看得懂 task 在做什麼、做到哪裡，如 task-rules.md 所說。
- **例外**：script 不檢查狀態是完成或取消的 task，因為很多這樣的 task 在這條規則之前就完成了。
- **結果**：FAIL。
- **對**：`1. 背景` 的最後是 `### 白話說明`，最後一行是 `一句話：先問清楚用途與費用，再決定要不要試。`。
- **錯**：`1. 背景` 以它的文字結束，沒有 `### 白話說明`。
- **訊息**：`[FAIL] rule 30: …`，下面是 `Task 2: 1. 背景 does not end with "### 白話說明": add it, as Task-tmp.md shows`。

## 31. Each Topic of 6. 知識 Is in a Section of Its Own

- **規則**：狀態是尚未開始、進行中或等待中的 task，`適合寫成新 topic`、`適合併進現有 topic` 與 `不算知識` 的每個項目都在一個 `#### <Title>` section 裡。
  `6. 知識` 在它的三個 `###` section 之前沒有項目，但它的第一行可以是 `knowledge_stamp.py` 寫的那一行。
  只有 `—` 的一行不算項目。
- **原因**：從 2026-12-10 起，task-rules.md 規定每個 topic 一個 `####` section，從 2026-12-17 起，`不算知識` 的每件事也一個，讀者看標題就找得到每一個。
  以前一個 topic 是一個項目 `- 題名：<Title>`，底下有很多長的 sub item。
- **例外**：script 不檢查狀態是完成或取消的 task，也不檢查舊版格式的檔。
  script 每個 section 只寫一則訊息，在第一個不在 `####` section 裡的項目。
- **結果**：FAIL。
- **對**：`### 適合寫成新 topic`，接著 `#### HPM 與 FRU`，再接項目 `- 定義：`。
- **對**：``- 更新：2026-12-22 00:20，內容 `d1f4ea9e7cd6` ``，寫在 `6. 知識` 的第一行。
- **錯**：`### 適合寫成新 topic`，接著項目 `- 題名：HPM 與 FRU。`。
- **訊息**：`[FAIL] rule 31: …`，下面是 `Task 2: line 40 - an item of 適合寫成新 topic before its first "#### <Title>" section: put each topic or matter in a section of its own, as task-rules.md tells`。
