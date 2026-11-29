# Task 158.10 - md-style 的檢查

**Status**：
- 完成——`check_md_style.py` 查 md-style 的 7 條，hook 的規則 14 在每個 commit 跑它，repo 的 Markdown 都已合格；AGENTS-tmp.md 與 reformat-md 指向檢查，CHANGES.md 告訴 Forge。

**Goal**：
- 寫 `check_md_style.py`：在副本上跑 `reformat_md.py` 再比對，找出不合 md-style 的檔。
  - 每條規則的 md 縮成一行指向檢查；檢查擋下錯時，錯誤訊息寫出違反哪一條、在哪一行、怎麼改。

**Raised**：
- 2026-11-27，[[Task 158]] 盤點規則並排出優先順序之後，使用者選了這一項。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 158.13]] - 整理 rule script 與 rule doc 的呼叫時機 | 它決定 `AGENTS-tmp.md` 的「follow md-style.md」那一句怎麼改，那是本 task 表 1 的第一列。 |
| [[Task 158.15]] - hook 擋下沒有 chinese run record 的 twin 變更 | 它在 hook 加了規則 13，本 task 的新規則接在它之後編號。 |

## 1. 背景

- 這一項的規則與評估來自 [rule-inventory.md](../dashboard/rule-inventory.md) 的表 10；[[Task 158]] 的結論寫了怎麼排序。
- 共 9 條規則，找得到的犯錯共 2 次：

**表 1：要處理的規則**

| 規則在哪裡 | 規則 | 怎麼做 | 犯過幾次 |
| --- | --- | --- | --- |
| `AGENTS-tmp.md` L85 | 寫或改 Markdown 要照 `md-style.md` | git pre-commit hook 對 staged 的 .md 跑 check_reformat.py，不合 md-style 就擋 | 0 |
| `md-style.md` L11 | unordered list 用 `-`，不用 `*` | 寫 check_md_style.py（或在 check_reformat.py 加一項）用 clean mode 在副本上跑 reformat_md.py，差異非空就 FAIL，並掛 pre-commit hook。 | 0 |
| `md-style.md` L12–15 | heading 文字不加 `**`；編號寫 `1. name`，不寫 `1\. name` | 併入同一個 check_md_style.py：raw mode transform 3 在副本上有差異就 FAIL。 | 0 |
| `md-style.md` L16–19 | directory tree、ASCII 圖等預排格式的區塊放 fenced code block；會被當 tag 或 heading 的 `\#` 保留跳脫 | 併入同一個 check_md_style.py：transform 5、6 在副本上有差異就 warning。 | 0 |
| `md-style.md` L20–22 | 移除 NotebookLM／Gemini 匯出的 citation marker | 併入同一個 check_md_style.py：transform 9 找到 citation marker 就 FAIL。 | 0 |
| `md-style.md` L23–26 | 數學寫成 Obsidian math `$…$`／`$$…$$`，display math 單獨一行；改掉 chat export 的跳脫 LaTeX | 併入同一個 check_md_style.py：transform 7 在副本上有差異就 FAIL。 | 0 |
| `md-style.md` L27–38 | prose 一行一句（句尾的定義、例外、heading 與表格等不動、list item 續行縮排）；`skill-groups/external/` 除外 | pre-commit hook 對 staged 的 .md（skill-groups/external/ 除外）跑 `reformat_md.py --mode clean` 於副本，有差異就擋。 | 2 |
| `reformat-md/SKILL.md` L64–65 | pair 的兩個檔案一起 reformat，用英文檔的 mode | reformat_md.py 加參數一次處理 pair，twin 用英文檔的 mode | 0 |
| `reformat-md/SKILL.md` L68–69 | 不為了讓驗證通過而去改 `#v1` 檔；script 弄丟的文字當成 script 的缺陷回報 | reformat_md.py 的驗證比對文字遺失並把它當 script 缺陷回報；md 留一行 | 0 |

- 「怎麼做」是 [[Task 158]] Step 3 的評估，動手前要再確認。

## 2. 結論

- `common/scripts/check_md_style.py` 查 md-style 的 7 條：一行一句等 clean mode 的 reformat、`*` 清單、heading、citation marker、跳脫、directory tree 與 twin 的句子一對一；規則寫在 `md-style.md` 的「Checks of check_md_style.py」一節。
- hook 的 pre-commit 規則 14 在每個改到 Markdown 的 commit 跑它；repo 的 443 份 Markdown 都已合格。
- 一路修了三個相關的問題：`reformat_md.py` 接錯欄位行、`check_tasks.py` 不接受續行、hook 規則 13 擋下只重記檔頭的 twin。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 表 1 每條規則的原文，以及現有的 script 已經查了什麼。
- ✅ 改了之後會影響哪些 skill、rule doc、twin 與 Forge。

### 收集的資料

- [check_change_tree.md](../skill-groups/common/scripts/check_change_tree.md) 是第一份照 [[Task 158]] 的格式寫的 rule doc（[[Task 158.1]]）：每條規則有編號、原因、例外、結果、對錯例子與 script 的訊息。
  - `md-style.md` 本身就是 rule doc；照 [[Task 158]] 的決定，原本的檔就改成這個格式，不另寫一份給 `check_md_style.py`。
- md-style 的檢查只看 staged 的檔，不讀 commit message，所以接在 `pre-commit` hook；`check_change_tree.py` 要讀 message，才接在 `commit-msg` hook。
- 現有的 script：
  - `reformat_md.py FILE [--twin TWIN] [--mode raw|clean]` 就地改檔，10 個 transform 的編號與 `md-style.md` 的「Transforms applied by reformat_md.py」相同；`--twin` 已經讓一對檔用同一個 mode，所以表 1 的 reformat-md「pair 一起 reformat」那一列已經由 script 做到，只剩 md 縮短。
  - `check_reformat.py --mode M ORIGINAL REFORMATTED [--twin ...]` 已經把遺失或多出的文字列出並 FAIL，表 1 的「不改 `#v1` 檔」那一列的檢查也已經有，只剩 md 縮短。
  - 沒有任何 hook 或 checker 在 commit 時跑這兩支 script。
- 在 repo 的副本上以 clean mode 跑 `reformat_md.py`（`skill-groups/external/` 與 `archived/` 除外）：443 份 Markdown 有 91 份會改。
  - 77 份是 task 檔，其他是 3 份 chore、3 份 dashboard、3 份 report、2 對 RSDC、CHANGES.md 等。
  - 改的幾乎都是 transform 10：一行有兩句以上，例如 CHANGES.md 一個項目的兩句、task 檔裡「。（改由…）」這種句尾的括號。

### 要問使用者的問題

- ✅ 表 1 的每一條要不要做、怎麼做；擋下用 FAIL 還是 WARN。
- ✅ hook 怎麼接：表 1 有幾列寫「掛 pre-commit hook」。
  [[Task 158.6]] 已完成，[[Task 158.4]] 也照這個做法接了規則 10 與 11。
  建議：照規則 10、11，在 `hooks.md` 加 pre-commit 的規則 14（規則 12 與 13 已由 [[Task 158.5]] 與 [[Task 158.15]] 用掉），`hooks.py` 在 staged 有 Markdown 檔時執行 `check_md_style.py`，並讓它也有 `--index`，只讀 commit 裡的版本。

### 使用者的回答

- rule doc 與 rule script 保持一致：每條規則一個編號，script 印出的編號與 rule doc 的標題一一對上；每條規則的對錯例子寫進 rule doc，跑 rule script 驗證（[[Task 158]]）。
- 表 1 的 9 列都做；reformat-md 的兩列 script 已經做到，只把 md 縮成指向 script 的一行。
- hook 的 pre-commit 規則 14 跑 `check_md_style.py`；transform 5 與 6（跳脫與預排格式的區塊）給 WARN，其他給 FAIL。
- repo 裡現有的 91 份不合的檔，本 task 以 `reformat_md.py` 的 clean mode 一次改好，連同 twin，用 `check_reformat.py` 驗過再 commit；之後 hook 查整份檔。
- 查 repo 裡每一份 Markdown，`skill-groups/external/` 與 `skill-groups/archived/` 除外。
- `check_md_style.py` 一律用 clean mode；raw mode 的 transform（清單符號、heading、citation 等）改成只找不改的檢查。
- twin 和它的英文檔一起查：以 `--twin` 在副本上一起 reformat，並以 `check_reformat.py` 查它們仍對齊。

## 4. 要做的

- ✅ Step 1 - 收集資料，問使用者 6 個問題，寫出要做的。
- ✅ Step 2 - `common/scripts/check_md_style.py`：在副本上以 clean mode 跑 `reformat_md.py`（有 twin 時用 `--twin`），有差異就 FAIL；另外找出 `*` 清單、heading 的 `**` 與 `1\.`、citation marker（FAIL）與跳脫、預排格式的區塊（WARN）；`--index` 讀 commit 裡的版本；`md-style.md` 與中文版加一節，每條規則有編號、原因、例外、對錯例子與訊息；`test_check_md_style.py`。
- ✅ Step 3 - hook 的 pre-commit 規則 14：staged 有 Markdown 時跑 `check_md_style.py --index`；`hooks.md` 與中文版、`test_hooks.py`。
- ✅ Step 4 - repo 現有的 91 份檔以 clean mode reformat，連同 twin，`check_reformat.py` 驗過；別的 session 正在改的檔留到它們 commit 之後。
- ✅ Step 5 - md 縮短：`AGENTS-tmp.md` 的「follow md-style.md」與 reformat-md 的兩列縮成指向檢查的一行；README 照各自的 When the Skill Is Changed 改。
- ✅ Step 6 - 驗證、CHANGES.md 一筆給 Forge、結案。

## 5. 驗證

- 每條做了的規則：寫錯的例子被擋下，錯誤訊息寫出修法；寫對的例子通過。
- repo 現有的檔都通過新的檢查，或列出要修的檔。

**表 2：驗證結果**

| 檢查 | 結果 |
| --- | --- |
| `test_check_md_style.py` | 12 個 case 都通過 |
| `check_md_style.py --all` | 443 份 Markdown，0 failure、0 warning |
| `test_hooks.py` | 46 個有 44 個通過；2 個 rule 12 的 case 因 [[Task 158.8]] 改了 `check_parity.py` 而失敗，與規則 14 無關 |
| `test_reformat.py` 與 `test_check_tasks.py` | 15 與 43 個 case 都通過 |
| 89 份 reformat 的檔 | 每份都以 `check_reformat.py` 驗過；`check_tasks.py` 與 `check_chores.py` 是 PASS |
| `md-style.md` 與 `hooks.md` | `check_ste.py --ste` 是 PASS，`check_parity.py` 是 0 failure |

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-27

#### 當天摘要

- 提出
  - [[Task 158]] 的 Step 5 把優先順序的前 15 項合併成 10 個 sub task，這是其中一個；背景的表 1 列出 9 條規則與 Step 3 的評估。
- 收到 [[Task 158.1]] 的 check_change_tree.py
  - 「收集的資料」記下 rule doc 的寫法範例，`md-style.md` 本身改成這個格式；加一題 hook 由誰接。
- hook 的做法改了
  - [[Task 158.4]] 已照 `hooks.md` 的規則 10、11 接上 `check_tasks.py` 與 `check_chores.py`，hook 那一題建議本 task 照同樣的做法。

#### 當天成果

- 狀態：尚未開始——[[Task 158]] 的 Step 5 開出，還沒開始收集資料。
- 表 1 有 9 條規則；「要問使用者的問題」有 2 題。
- commit：`a945c6f8`、`076b718f`、`ea322e0f` 與 `d4d71c48`，由 [[Task 158]] 與各 sub task 寫進本檔，只在本機的 repository。

### 2026-11-29

#### 當天摘要

- 跟上現況與 Step 1
  - 表 1 的行號、hook 題的規則編號與 Related 跟上現況；443 份 Markdown 有 91 份不合；使用者回答 6 個問題，要做的有 6 個 step。
- Step 2：check_md_style.py
  - 7 條規則寫進 `md-style.md`；規則 4 只查原樣貼上的檔、規則 7 不查有 frontmatter 的檔，排除誤報。
  - 重記 README 時被規則 13 擋下，[[Task 158.15]] 改成不查只改檔頭的 twin。
- Step 4 與 Step 3：reformat 現有的檔與 hook 的規則 14
  - 89 份檔以 clean mode reformat 並驗過；`reformat_md.py` 不再接錯欄位行，`check_tasks.py` 接受續行。
  - pre-commit 的規則 14 跑 `check_md_style.py --index`；`check_md_style.py` 不比檔尾空行。
- Step 5 與 Step 6：md 縮短與結案
  - AGENTS-tmp.md 與 reformat-md 指向檢查；CHANGES.md 加一筆；驗證見表 2。

#### 當天成果

- 狀態：完成——`check_md_style.py` 查 md-style 的 7 條，hook 的規則 14 在每個 commit 跑它，repo 的 Markdown 都已合格；AGENTS-tmp.md 與 reformat-md 指向檢查，CHANGES.md 告訴 Forge。
- 驗證的結果見「5. 驗證」的表 2。
- commit：`6f09adcb`、`f5e25542`、`14c2de5e`、`4e7b3095`、`61b7b60c`、`3c37a66e` 與結案的 commit，只在本機的 repository。
- 留下的：[[Task 158.8]] 改了 `check_parity.py` 之後，`test_hooks.py` 的 2 個 rule 12 的 case 要跟著改。
