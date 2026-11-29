# Task 158.4 - check_tasks.py 加檢查

**Status**：
- 完成——`check_tasks.py` 有 29 條、`check_chores.py` 有 20 條規則與 rule doc，`new_task.py` 開新 task，hook 的規則 10、11 在每個改到 task 或 chore 的 commit 執行它們；task-rules.md 只省了約 9%，再縮交給 [[Task 158.12]]。

**Goal**：
- 在 `check_tasks.py` 加檢查，例如新 task 的號碼要大於 origin/main 的最大號、keep-English 從 warning 改成 FAIL、topic 項目的 ✅、表格的編號。
  - 每條規則的 md 縮成一行指向檢查；檢查擋下錯時，錯誤訊息寫出違反哪一條、在哪一行、怎麼改。

**Raised**：
- 2026-11-27，[[Task 158]] 盤點規則並排出優先順序之後，使用者選了這一項。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 158.6]] - git hook：commit 的開頭、只 commit 自己的 hunk 與 pre-commit 檢查 | 它的 `place_task.py` 移到本 task；它已做好 `hooks.md` 與 `hooks.py`，本 task 在那裡加一條規則，跑 `check_tasks.py`。 |

## 1. 背景

- 這一項的規則與評估來自 [rule-inventory.md](../dashboard/rule-inventory.md) 的表 10；[[Task 158]] 的結論寫了怎麼排序。
- 共 24 條規則，找得到的犯錯共 7 次；最後一列是從 [[Task 158.6]] 移過來的，犯過 1 次，所以表 1 有 25 列：

**表 1：要處理的規則**

| 規則在哪裡 | 規則 | 怎麼做 | 犯過幾次 |
| --- | --- | --- | --- |
| `AGENTS.shared.md` L9–14 | 測試 app 放 `experiment/<name>`，每個 skill 只留最新的一個 | 寫一支 check_experiment.py（或加進 check_tasks.py）：experiment/ 下每個 skill 只能有一個 app，多的報 FAIL | 0 |
| `memory: task-todo-planning-step.md` | 新 task 從 `Task-tmp.md` 做：head 的順序、7 個 chapters、3. 規劃 的 4 個 section、日誌由舊到新且只記 Goal 的工作 | check_tasks.py 已檢查大部分；memory 縮成一行指向 task-rules.md 與 Task-tmp.md | 1 |
| `task-rules.md` L36–39 | task 檔用繁體中文寫，`tw-keep-english.md` 的詞留英文，沒有 twin | 在 check_tasks.py 把第 17 項從 warning 改成 FAIL，並加一項：task 檔旁有 `-tw.md` 就 FAIL、正文 CJK 比例太低就 warning。 | 2 |
| `task-rules.md` L47–50、L60–63 | task 與 note 用 wikilink，repo 內檔案用 Markdown link（相對路徑）；別的 workspace 的 task 寫成 `Task N @ <workspace>` 文字 | 在 check_tasks.py 第 10 項加一項：指向 tasks/ 或 notes 的 Markdown link、指向 repo 檔案的 wikilink、指向不存在 Task N 的 wikilink 都 FAIL。 | 0 |
| `task-rules.md` L51–59 | commit、PR、build、work item 用完整 URL 的 Markdown link，文字是短 hash 或號碼；只在本地的 commit 寫短 hash 不加 link | 在 check_tasks.py 加一項：commit／PR 的 link 文字必須是 7–8 碼 hash 或號碼，URL 要完整；裸 hash 用 `git branch -r --contains` 查是否已推上去，推上去的要有 link。 | 0 |
| `task-rules.md` L64–65 | summary 表裡不寫 `[[Task N\\|text]]` | 已由 check_tasks.py 第 2、3 項擋下，md 縮成一行指向該檢查。 | 0 |
| `task-rules.md` L69–80 | 新 task 號碼取最大號加 1，號碼不重用；搬走的號碼寫進 `空號：` 行（`、` 分隔、加一句說明） | 在 check_tasks.py 加一項：新號碼必須大於 origin/main 與本地 summary 的最大號（讀 `git ls-tree origin/main tasks/`），空號行每個號碼要有說明句。 | 3 |
| `task-rules.md` L91–96 | sub task 內容只寫在 sub task；母 task 只留一行一項的清單（link、icon、標題），狀態變時同步 icon | 在 check_tasks.py 加一項：母 task 的 sub task 清單每項只一行（link、icon、標題），icon 要和 sub task 的 Status 一致。 | 0 |
| `task-rules.md` L100–117 | summary 有三個表、四個 `##` section（順序固定）、表 1／表 3 的粗體名稱行與欄位 | 已由 check_tasks.py 第 2、18、20 項查，md 縮成一行加 summary template，由新的 task-summary-tmp.md 示範格式。 | 0 |
| `task-rules.md` L118–124、L149–154 | 表 1、表 2 的 row 是表 3 的 row 去掉 Raised，同順序；sub task 在母 task 下、用 `├─`／`└─` tree line | 已由 check_tasks.py 第 2、18 項查；在第 18 項補查 tree line 的 `├─`／`└─` 與母 task 的位置，md 縮成一行。 | 0 |
| `task-rules.md` L160–164 | 取消時 Status 寫原因，保留檔案與 row，檢查依賴它的 task | 在 check_tasks.py 加一項：Status 為 ⊘ 時狀態行必須有「——<原因>」，並列出 Depends on 指向它的 task 為 warning；其餘留在 md。 | 0 |
| `task-rules.md` L170–172 | task 檔從 Task-tmp.md 做，替換每個 `{NAME}` | 寫 new_task.py：從 Task-tmp.md 產生 task 檔並替換 `{NAME}`，並在 check_tasks.py 加一項擋殘留的 `{...}`。 | 0 |
| `task-rules.md` L176–179 | head 有五項 Status、Goal、Raised、Depends on、Related，依序、粗體行、下接 list 或表、後空一行 | 在 check_tasks.py 第 6 項旁加一項：head 五項依序、每項是單獨的粗體行、下接 list 或表、後空一行。 | 0 |
| `task-rules.md` L180–184 | Status list 只有一項：狀態加工作進度一行 | 已由 check_tasks.py 第 6 項查一項與狀態字；在同一項加查「——」後有進度文字，md 縮成一行。 | 0 |
| `task-rules.md` L185–190 | Goal 每個結果一項，部分寫成子項，不可有第三層 | 在 check_tasks.py 加一項：Goal 至少一項、子項不超過一層（縮排深度 ≤ 1）。 | 0 |
| `task-rules.md` L191–197 | Raised 一項「日期，原因」；Depends on 只列必須先完成的同 workspace task，只寫 link 或 `- —` | 已由 check_tasks.py 第 6、7、11、13 項查；在第 13 項加擋 Depends on 指向別的 workspace，「哪些算前提」留在 md 一句。 | 0 |
| `task-rules.md` L207–209 | 七個 `##` chapter 依序、名稱照 template，沒內容寫 `—`，不能刪 | 在 check_tasks.py 第 16 項加查空 chapter 必須寫 `—`，md 縮成一行。 | 0 |
| `task-rules.md` L273–275 | 新 topic 的標題不可有 `#`、`^`、`[`、`]`、`\\|` | 在 check_tasks.py 加一項：topic 檔名與 link 標題含 `#^[]\|` 就 FAIL（write-topic Step 0 已擋新 title）。 | 0 |
| `task-rules.md` L276–285 | 寫進 topic 的項目加 ✅ 與 link：同 vault 用 wikilink，不同 vault 用 obsidian URI（空格 `%20`）；vault 的定義 | 已由 check_tasks.py 第 10 項查 link；在同一項加查 topic 項目開頭有 ✅，並由 obsidian_link.py 產生 link，md 縮成一行。 | 1 |
| `task-rules.md` L303–309 | 當天成果先寫 `- 狀態：`（照當天最後一個改 task 檔的 commit），再寫結果與表；只在本地的 commit 說一次 | 在 check_tasks.py 第 21 項加比對：`- 狀態：` 的內容要等於當天最後一個改此檔的 commit 時的 Status 行（讀 git log）。 | 0 |
| `task-rules.md` L312–314 | 日期只寫在日誌的 day section heading，不寫在規劃或 topic heading | 在 check_tasks.py 加一項：3. 規劃 與 `####` topic heading 中出現 yyyy-mm-dd 就 FAIL。 | 0 |
| `task-rules.md` L318–323 | 比較、分組、數量用表格；表格不縮排、全檔從 1 編號、前面有 `**表 N：名稱**` 粗體行 | 在 check_tasks.py 加一項：表格前一行必須是 `**表 N：…**`、N 從 1 連號、表格不縮排；何時用表留在 md 一句。 | 0 |
| `task-rules.md` L348–363 | 每次改動後從 root 跑 `check_tasks.py`（要給 `--vault`） | git pre-commit hook：staged 檔含 tasks/ 或 dashboard/task-summary.md 時自動跑 check_tasks.py --vault .，FAIL 就擋下。 | 0 |
| `chore-rules.md` L34–37 | chore 檔用繁體中文寫，keep-English 的詞留英文，沒有 twin | 在 check_chores.py 加一項，照 check_tasks.py 第 17 項查 keep-English 的譯法，並擋 chores/ 裡的 `-tw.md`。 | 0 |
| `memory: workspace-tasks-md.md`（新 task 檔的部分） | 新 task 檔用 `cp -n` 放上去，並先查最大號碼 | 寫 place_task.py：查最大號碼（含 origin/main）、`cp -n`、cmp；從 [[Task 158.6]] 移過來，可與表 1 的 new_task.py 併成一支 | 1 |

- 「怎麼做」是 [[Task 158]] Step 3 的評估，動手前要再確認。

## 2. 結論

- 表 1 的 25 列做了 15 列，決定在表 3；做出的檢查、它們的 rule doc 與例子在表 6。
  - `check_tasks.py`：規則 17 的 keep-English 改成 FAIL，加了規則 23 到 29，每行輸出印 `rule N`；`--index` 從 git 的 index 讀檔。
  - `check_chores.py`：寫了 rule doc，加了規則 19 的 keep-English 與規則 20 的 `-tw.md`。
  - `new_task.py`：先 fetch origin，取最大號加 1，從 `Task-tmp.md` 做出檔，不蓋過別的檔；本 task 用它開了 [[Task 158.12]]。
  - hook：`hooks.md` 的規則 10、11 在 commit 改到 task 或 chore 時，對 index 執行這兩支 script，FAIL 就擋下。
- 修好現有的檔：65 個 task 檔，拿掉 119 個 date stamp 與 3 個標題的日期，26 張表格補上名稱行，14 個檔重編表號；5 個 chore 檔的譯法改回英文。
- task-rules.md 與 chore-rules.md 改成指向 rule doc，token 只省了約 9%，見表 5；使用者決定另開 [[Task 158.12]]，評估把程式已擋的規則只留在 rule doc。
- 留下的問題：
  - `check_tasks.md` 的規則 3 不會 FAIL，因為規則 2 先擋下錯的列；使用者決定留著。
  - 4 個 harness 只在 scratchpad，改成 test script 的做法記進 [[Task 158.5]]。
- 詳情見 `7. 日誌` 的各 Step。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 表 1 每條規則的原文，以及現有的 script 已經查了什麼。
- ✅ 改了之後會影響哪些 skill、rule doc、twin 與 Forge。
- ✅ 照表 1 的做法加檢查之後，repo 現有的 task 檔有多少會被擋下。

### 收集的資料

- 表 1 的 `task-rules.md` L36–39 那一列，要把 `check_tasks.py` 第 17 項的 keep-English 從 warning 改成 FAIL：
  - [[Task 158.11]] 之前有 84 個 warning，改成 FAIL 會讓每次 commit 都被擋下。
  - [[Task 158.11]] 之後只剩 1 個：[[Task 163]] 的「範本」；修掉這一個，就能改成 FAIL，不擋到別的 task。
- 本 task 開出之後，task-rules.md 改了兩處：
  - L283 的 `wikiDir` → `llmWikiDir`（[[Task 165.2]]），表 1 不用改。
  - [[Task 158.6]] 的 Step 5 把 Commits 一節縮短，後面的 Check 一節往前移：表 1 的 `L348–363` 現在是 `L335–352`；其他列的行號沒變。
- 現有的檢查：
  - `check_tasks.py` 在程式的註解裡把檢查編成第 1 到 21 項，跑出來是 23 行 PASS／WARN，每行不印編號。
  - 它沒有 rule doc；task-rules.md 只在 Check 一節用一段話說它查了什麼。
  - `check_chores.py` 沒有 keep-English 的檢查；`chores/` 裡沒有 `-tw.md`。
- 會影響的檔：
  - `check_tasks.py` 與 `check_chores.py` 在 `common`，Forge 也跑：加 FAIL 的檢查要寫 CHANGES.md 的 entry。
  - 引用 `check_tasks.py` 的有 task-rules.md 與 twin、`hooks.md` 與 twin、`forge-setup.md` 與 twin、`AGENTS-tmp.md`、Forge 的兩個 chore template，以及 4 個 chore。
  - 縮短 task-rules.md 時，twin 要用 chinese skill 一起改。
- 照表 1 的做法掃了 248 個 task 檔，其中 246 個是 Task-tmp.md 的格式，結果在表 2。

**表 2：照表 1 的做法，現有的 task 檔會被擋下多少**

| 檢查 | 處數 | 檔數 | Raised 在 Task-tmp.md 之後的檔 |
| --- | --- | --- | --- |
| `3. 規劃` 裡有日期 | 341 | 102 | 10：150、158、158.1、158.6、161.6、167、168、172、173、174 |
| 表格前沒有 `**表 N：…**` | 26 | 21 | 5：160、161.6、170、171、172 |
| 表格的編號不連號，或不從 1 開始 | 32 | 14 | 5：145、146、150、160、161 |
| 表格有縮排 | 1 | 1 | 1：161.6 |
| 母 task 清單的 icon 與 sub task 的 Status 不同 | 1 | 1 | 0：[[Task 41]] 的 [[Task 41.1]] 是 ⬜，Status 是完成 |
| keep-English 的譯法（第 17 項） | 1 | 1 | 1：[[Task 163]] 的「範本」 |
| 殘留的 `{NAME}`、取消沒寫原因、Goal 子項超過一層、空 chapter 沒寫 `—`、指向 tasks 的 Markdown link、指向 repo 檔的 wikilink、指向不存在的 Task 的 wikilink | 0 | 0 | 0 |

- `3. 規劃` 裡的日期多半是資料的一部分，例如「某日之後沒有 commit 含 `Co-Authored-By`」，不是標出寫的日子；擋下所有日期，連這種也會擋。
- commit 的 link：
  - m1 的 commit 不會上 GitHub：`main` 的快照用 `commit-tree` 做，是新的 commit，所以 m1 的 hash 在 GitHub 上找不到。
  - task 檔裡只有 1 個檔有 commit 的 link，指向 `main` 的快照；像 hash 的字有 1,047 個，都是本地的 commit，照規則不加 link。
- 號碼：
  - origin/main 的 `tasks/` 最大號是 156，本地是 174；另一個 clone 發佈之前，它新開的號碼在 origin/main 看不到，所以這個檢查只擋得到已發佈的號碼。
  - `空號：` 行已經有一句說明。
- `experiment/` 只有 `UnitConv173`，是 imp-app 的測試 app（[[Task 174]]），每個 skill 只有一個。

### 要問使用者的問題

- ✅ 表 1 的每一條要不要做、怎麼做；擋下用 FAIL 還是 WARN：分兩輪問了 8 題，見「使用者的回答」與表 3。
- ✅ hook 怎麼接：[[Task 158.6]] 已完成，本 task 在 `hooks.md` 加一條規則，見「使用者的回答」的第 5 題。

### 使用者的回答

- rule doc 與 rule script 保持一致：每條規則一個編號，script 印出的編號與 rule doc 的標題一一對上；每條規則的對錯例子寫進 rule doc，跑 rule script 驗證（[[Task 158]]）。
- 第 1 題，rule doc：替 `check_tasks.py` 寫 `check_tasks.md` 與 twin，涵蓋現有的 21 項與新加的檢查；輸出印 `rule N`。
- 第 2 題，範圍：做犯過錯的列與已有檢查、只要縮短 md 的列，加上 hook；其他列不做，見表 3。
- 第 3 題，`3. 規劃` 的日期：規則改成只禁「標日子」，例如句尾或括號裡的 `（yyyy-mm-dd）`；資料裡的日期可以寫。
- 第 4 題，表格：報 FAIL，這次先修好現有的檔。
- 第 5 題，hook：staged 檔有 `tasks/` 或 `dashboard/task-summary.md` 時跑，跑的是 index 裡的版本，FAIL 就擋。
- 第 6 題，新 task：`new_task.py` 與 `place_task.py` 併成一支 `new_task.py`；在摘要表加列仍由 agent 做。
- 第 7 題，commit link：不做，留在 md。
- 第 8 題，keep-English：修 [[Task 163]]，`check_tasks.py` 第 17 項改成 FAIL；`check_chores.py` 也加這一項；`tasks/` 與 `chores/` 裡的 `-tw.md` 報 FAIL。
- Step 2 開始前又問了 6 題：
  - 規則照程式說明的 22 項編號，第 2 項的 3 行都印 `rule 2`。
  - 程式開頭的說明縮短，指向 `check_tasks.md`。
  - 輸出只加 `rule N`，下面的細節行不變。
  - 舊的 8 個 chapter 格式寫成例外，不動 [[Task 62]] 與 [[Task 136]]。
  - 對錯例子用 scratchpad 的 harness 驗證；永久的 test script 留給 [[Task 158.5]]。
  - task-rules.md 的 Check 一節等 Step 8 一起縮短。

**表 3：表 1 每一列的決定**

| 表 1 的列 | 決定 |
| --- | --- |
| `AGENTS.shared.md` L9–14，測試 app | 不做：每個 skill 只有一個 app，沒犯過 |
| memory `task-todo-planning-step.md` | 做：memory 縮成一行，指向 task-rules.md 與 Task-tmp.md；它還寫著舊的 `- [ ] Step N` |
| `task-rules.md` L36–39，繁體中文與 keep-English | 做：第 17 項改成 FAIL，`-tw.md` 報 FAIL；不做 CJK 比例的 warning |
| `task-rules.md` L47–50、L60–63，wikilink 與 Markdown link | 不做 |
| `task-rules.md` L51–59，commit 的 link | 不做，留在 md（第 7 題） |
| `task-rules.md` L64–65，`[[Task N\|text]]` | 做：md 縮短，指向 rule doc |
| `task-rules.md` L69–80，號碼 | 做：`new_task.py` 取號碼；新的 task 檔號碼要大於 origin/main 與本地的最大號；空號行要有說明句 |
| `task-rules.md` L91–96，母 task 的清單 | 不做；掃到的 [[Task 41]] 一處由 Step 4 修 |
| `task-rules.md` L100–117，摘要的表與 section | 做：md 縮短，指向 rule doc；不另做 summary template |
| `task-rules.md` L118–124、L149–154，摘要的列與 tree line | 做：md 縮短，指向 rule doc |
| `task-rules.md` L160–164，取消 | 不做 |
| `task-rules.md` L170–172，Task-tmp.md | 做：`new_task.py` 替換 `{NAME}`；殘留的 `{NAME}` 報 FAIL |
| `task-rules.md` L176–179，head 的五項 | 不做 |
| `task-rules.md` L180–184，Status 一項 | 做：加查「——」後有進度文字，md 縮短 |
| `task-rules.md` L185–190，Goal 的子項 | 不做 |
| `task-rules.md` L191–197，Raised 與 Depends on | 做：md 縮短，指向 rule doc |
| `task-rules.md` L207–209，空 chapter | 不做 |
| `task-rules.md` L273–275，topic 標題的字元 | 不做 |
| `task-rules.md` L276–285，topic 項目的 ✅ | 做：寫進 topic 的項目要有 ✅；link 由 `obsidian_link.py` 產生 |
| `task-rules.md` L303–309，當天成果的狀態 | 不做 |
| `task-rules.md` L312–314，日期 | 做：只禁標日子（第 3 題） |
| `task-rules.md` L318–323，表格 | 做：FAIL，先修現有的檔（第 4 題） |
| `task-rules.md` L335–352，跑 `check_tasks.py` | 做：hook（第 5 題），Check 一節縮短 |
| `chore-rules.md` L34–37，chore 的 keep-English | 做（第 8 題） |
| memory `workspace-tasks-md.md`，`cp -n` | 做：`new_task.py`（第 6 題），memory 改成用它 |

- Step 3 開始前又問了 7 題：
  - 規則 3 留著。
  - 標日子只算括號裡只有日期、或日期加一到六個字的寫法，所有的檔都報 FAIL，Step 4 拿掉現有的。
  - topic 的 ✅ 只查有 ✅ 的項目要有 link。
  - 號碼讀本地的 `origin/main`，不做 fetch。
  - keep-English 仍不查日誌。
  - placeholder 只算 `Task-tmp.md` 用的。
  - 空號行的下一行要有字，不查句子的內容。
- `tasks/` 裡的 `-tw.md` 已由規則 1 擋下，因為目錄只能有 `Task N.md` 與 `Task N.M.md`；rule doc 的規則 1 加了這個錯的例子，不另加規則。
- Step 3 之後，repo 照新的規則會擋下 65 個檔，見表 4；Step 4 修好之前不要單獨 commit Step 3 的程式，否則 repo 停在 FAIL。

**表 4：Step 3 之後 repo 會被擋下的地方**

| 規則 | 處數 | 檔數 | 內容 |
| --- | --- | --- | --- |
| 17 keep-English | 1 | 1 | [[Task 163]] 的「範本」 |
| 27 日期 | 122 | 40 | `3. 規劃` 的 119 個 date stamp，以及 [[Task 62.2]]、[[Task 62.6]]、[[Task 88.3]] 標題裡的 3 個日期 |
| 28 表格 | 59 | 33 | 26 張表格前沒有名稱行，32 處編號不連號，1 張表格縮排 |
| 23、24、25、26、29 | 0 | 0 | — |
- Step 4 開始前又問了 6 題：
  - 26 張沒有名稱行的表格，由 agent 讀內容取名，做完列給使用者看。
  - 重新編號時，同一個檔裡引用的表號都跟著改，日誌也改。
  - 改到的 task 照 [[Task 158.11]] 的前例記日誌。
  - 別的 session 還沒 commit 的檔先跳過；這次沒有這種檔。
  - Step 3 的程式與 Step 4 的檔放在同一個 commit。
  - 標日子連同括號裡的字整個拿掉。
- Step 5 開始前又問了 6 題：
  - 替 `check_chores.py` 寫完整的 `check_chores.md`，18 條加新的 2 條。
  - chore keep-english 加 `<!-- keep-english: off -->`。
  - 其他 chore 改成英文的譯法只記在本 task，因為 chore 沒有日誌。
  - keep-English 的程式從 `check_tasks.py` import 同一個 `renderings()`。
  - chore 檔不查執行紀錄；但 chore 的執行紀錄在摘要裡，不在 chore 檔裡，所以這一題對 chore 檔沒有影響。
  - 規則照程式說明的 1 到 18 編號，新的兩條是 19 與 20。
- Step 6 開始前又問了 6 題：
  - `new_task.py` 的規則另寫 `new_task.md` 與 twin，放在 script 旁邊。
  - script 填號碼、標題、狀態尚未開始、日期，`--why` 給了就填 Raised 的原因；其他的 placeholder 留給 agent。
  - `git fetch` 失敗就停下，可以用 `--no-fetch` 繼續。
  - 規則 25 只認全是大寫字母與底線的寫法，擋不到 `{YYYY-MM-DD}` 與 `{尚未開始|進行中|完成|取消}`，順便修。
  - Related 表的 placeholder 列留著，由 agent 填或改成 `- —`。
  - sub task 用 `--parent N` 開。
- Step 7 開始前又問了 6 題：
  - hook 也對 `chores/` 與 chore 摘要執行 `check_chores.py`。
  - 兩支 script 加 `--index`，從 git 的 index 讀檔，連結的目標仍在 working tree 找；不用暫存目錄與 symlink，因為 Windows 的 symlink 要權限。
  - staged 有 task 或 chore 的檔時才執行，路徑照 `config.yaml`。
  - index 裡別人留下的錯也擋下。
  - 新的規則是 pre-commit 的 10 與 11，訊息寫成 `check_tasks.md rule N`。
  - `--index` 在沒有 git 的地方報錯停下。
- Step 8 開始前又問了 6 題：
  - 縮短的那一條末尾寫「check_tasks.md 的規則 N」。
  - 每條留一句粗體的規則，加上指向；程式查的格式細節拿掉。
  - 摘要表一節只縮格式，搬列、改 icon、兩天後拿掉這些動作留著。
  - chore-rules.md 只縮 Check 一節。
  - memory 的 task-todo-planning-step 縮成指向，只留舊格式的轉換筆記。
  - CHANGES.md 加一句，說 Forge 要重記。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」。
- ✅ Step 2 - 寫 `check_tasks.md` 與 twin，涵蓋現有的 21 項：見日誌；程式說明編到 22 項，rule doc 照它寫成 22 條。
  - 格式照 `check_change_tree.md`：每條規則有編號、規則、原因、例外、結果、對錯例子與訊息；STE，`depends_on.py record` 寫檔頭。
  - `check_tasks.py` 每行輸出印 `rule N`，與 rule doc 的編號一一對上；檢查的內容不變。
  - 檢查：`check_ste.py`、`check_parity.py`；在 scratchpad 的副本跑 rule doc 的每個對錯例子；repo 仍是 PASS。
- ✅ Step 3 - 在 `check_tasks.py` 與 `check_tasks.md` 加新的規則：見日誌與表 4。
  - 新的規則從 23 開始編號；規則 3 不會失敗，問使用者要不要拿掉它。
  - keep-English 改成 FAIL；`tasks/` 裡的 `-tw.md` 報 FAIL。
  - 新的 task 檔（HEAD 沒有的）號碼要大於 origin/main 與本地的最大號；空號行要有說明句。
  - 殘留的 `{NAME}`；Status 的「——」後要有進度文字。
  - `3. 規劃` 與 topic 標題裡的標日子。
  - 表格前有 `**表 N：…**`、從 1 連號、不縮排。
  - 寫進 topic 的 `6. 知識` 項目要有 ✅。
  - 檢查同 Step 2；先在副本跑，列出 repo 會報的檔。
- ✅ Step 4 - 修好現有的檔：見日誌；[[Task 163]] 的「範本」、表 2 的表格與標日子、[[Task 41]] 的 icon；每個改到的 task 在日誌加一項，link 到本 task。
  檢查：`check_tasks.py` PASS。
- ✅ Step 5 - `check_chores.py` 加 keep-English 的 FAIL 與 `-tw.md` 的 FAIL；chore-rules.md 與 twin 改那一句。
  檢查：`check_chores.py` PASS。
  見日誌。
- ✅ Step 6 - 寫 `new_task.py`：先 `git fetch`，取本地、origin/main 與空號的最大號加 1，從 Task-tmp.md 做出檔案、替換 `{NAME}`，用 `cp -n` 放上去並 `cmp`；在 `check_tasks.md` 或它自己的 rule doc 寫出規則。
  檢查：在副本開一個 task，PASS。
  見日誌。
- ✅ Step 7 - hook：`hooks.md` 與 twin 加一條規則，`hooks.py` 在 staged 檔有 `tasks/` 或 `dashboard/task-summary.md` 時，把 index 的版本放到暫存目錄跑 `check_tasks.py`，FAIL 就擋。
  檢查：在 clone 跑對錯例子。
  見日誌。
- ✅ Step 8 - 縮短文字：task-rules.md 與 twin 照表 3 縮短，指向 `check_tasks.md` 與 `new_task.py`；兩個 memory 照表 3 改；CHANGES.md 加 entry，告訴 Forge 新的 FAIL 與 `new_task.py`。
  檢查：`check_ste.py`、`check_parity.py`、`check_change_tree.py`。
  見日誌與表 5。
- ✅ Step 9 - 驗證：照「5. 驗證」，並比較 task-rules.md 縮短前後的 token 數。
  見「5. 驗證」與表 5。

## 5. 驗證

- 每條做了的規則：寫錯的例子被擋下，錯誤訊息寫出修法；寫對的例子通過。
  - 結果：用最後的程式重跑 4 個 harness，`check_tasks.py` 43 個、`check_chores.py` 24 個、`new_task.py` 7 個、hook 6 個例子，結果都與 rule doc 相同。
- repo 現有的檔都通過新的檢查，或列出要修的檔。
  - 結果：`check_tasks.py` 31 項與 `check_chores.py` 20 項都是 PASS，讀 working tree 與加 `--index` 都一樣；要修的檔在 Step 4 與 Step 5 修好了。

## 6. 知識

### 適合寫成新 topic

- 標題：用 git 的 index 檢查要 commit 的版本
  - 內容：多個 session 共用一個 working tree 時，pre-commit hook 只該檢查 commit 會放進去的版本。
    檢查的 script 從 index 讀檔，`git ls-files -s` 取得每個檔的 blob，再用一個 `git cat-file --batch` 讀完全部；連結的目標仍在 working tree 找。
    每個檔各開一個 git process 時，248 個檔要約 11 秒，一個 batch 約 1.5 秒。
  - 來源：本 task 的 Step 7，`check_tasks.py` 的 `Source`。

### 適合併進現有 topic

—

### 不算知識

- macOS 的檔名不分大小寫，harness 寫 `Alpha.md` 會蓋過 `alpha.md`，規則 1 的錯例子改用 `my_chore.md`。
- 在 Dropbox 裡量時間，偶爾多出幾秒的延遲，要多量幾次。
- chinese 的 run record 號碼可能被別的 session 先用掉，寫之前要再查一次最大號。

## 7. 日誌

### 2026-11-27

#### 當天摘要

- 提出
  - [[Task 158]] 的 Step 5 開出本 task，背景的表 1 列出 24 條規則與 Step 3 的評估。
- keep-English 的 warning 與 hook
  - [[Task 158.11]] 之後 keep-English 只剩 1 個 warning，規則 17 可以改成 FAIL。
- 從 [[Task 158.6]] 移來 place_task.py
  - 表 1 加 `place_task.py` 一列，後來與 `new_task.py` 併成一支。
- [[Task 158.6]] 完成後的更新
  - Related 與 hook 的那一題改成本 task 自己在 `hooks.md` 加規則。
- Step 1：收集資料與問問題
  - 掃了 248 個 task 檔，結果在表 2；問了 8 題，表 3 寫出表 1 每一列的決定。
- Step 2：check_tasks.md
  - `check_tasks.md` 與 twin 寫出現有的 22 條規則，輸出印 `rule N`，26 個例子通過。
- Step 3：規則 23 到 29
  - 加了 7 條規則，規則 17 改成 FAIL；42 個例子通過，repo 會被擋下的檔在表 4。
- Step 4：修好現有的檔
  - 65 個 task 檔修好：119 個 date stamp、3 個標題的日期、26 個表名、14 個檔重編表號；每個檔的日誌各加一項。
- Step 5：check_chores.md
  - `check_chores.md` 與 twin 寫出 20 條規則，加了規則 19 與 20；5 個 chore 檔修好，task-rules.md 與 chore-rules.md 寫明這兩種 FAIL。
- Step 6：new_task.py
  - `new_task.py` 與 `new_task.md` 寫好，7 個例子通過；規則 25 改成認 `Task-tmp.md` 的每個 placeholder。
- Step 7：hook 的規則 10 與 11
  - 兩支 script 加 `--index`，hook 的規則 10、11 對 index 執行它們，6 個 commit 的例子通過。
- Step 8：縮短 task-rules.md 與 chore-rules.md
  - 兩份 rule doc 與 twin 改成指向 `check_tasks.md`、`check_chores.md` 與 `new_task.py`，大小在表 5。
- Step 9：驗證與結案
  - 4 個 harness 與 repo 的檢查用最後的程式都通過；問了 6 題，用 `new_task.py` 開 [[Task 158.12]]，更新 [[Task 158.10]] 的 hook 題與 [[Task 158.5]] 的收集的資料。

#### 當天成果

- 狀態：完成——`check_tasks.py` 有 29 條、`check_chores.py` 有 20 條規則與 rule doc，`new_task.py` 開新 task，hook 的規則 10、11 在每個改到 task 或 chore 的 commit 執行它們；task-rules.md 只省了約 9%，再縮交給 [[Task 158.12]]。
- commit 是 40679aa2、3f0b5397、2ccf6a1b、15d776a1、2e80e415、592ff680、8b98b0d8、158a0812，都只在本地的 m1。
- 做出的檢查在表 6，縮短的大小在表 5；留下的問題寫在 `2. 結論`。

**表 5：縮短前後的大小**

| 檔 | 行數 | 英文字數 | token（約） |
| --- | --- | --- | --- |
| task-rules.md | 352 → 317 | 4,068 → 3,666 | 6,145 → 5,621 |
| chore-rules.md | 170 → 163 | 1,709 → 1,636 | 2,797 → 2,700 |

**表 6：本 task 做出的檢查**

| 檔 | 規則 | 驗證的例子 |
| --- | --- | --- |
| `check_tasks.py`、`check_tasks.md` | 29 條：新加 23 到 29，規則 17 改成 FAIL | 43 |
| `check_chores.py`、`check_chores.md` | 20 條：新加 19 與 20 | 24 |
| `new_task.py`、`new_task.md` | 4 條 | 7 |
| `hooks.py`、`hooks.md` | pre-commit 的規則 10 與 11 | 6 |
