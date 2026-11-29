# Task 158.17 - 縮短 md：script 已做的規則只留一行

**Status**：
- 完成——表 12 的 34 列只留一行並指向它的檢查，原因搬進 rule doc 的 Cause 或刪掉；5 列不改，其中 3 列其實沒有 script 查。

**Goal**：
- 盤點表 [rule-inventory.md](../dashboard/rule-inventory.md) 表 12 的 39 列：規則已由 script 或 hook 檢查，md 只留一行，指向那支 script 的 rule doc 與規則編號。
  - 規則的原因與例外，md 裡沒有 rule doc 有的，移到 rule doc；twin 同一個 run 改。

**Raised**：
- 2026-11-29，[[Task 158]] 的 Step 6 核對盤點表，找到 39 列規則已由 script 檢查，md 還留著全文，見盤點表的表 12；使用者選了另開 sub task 縮。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 158]] - 盤點規則，評估改成 deterministic check 與省 token | 它的 Step 6 找出這 39 列；Step 7 改 `AGENTS-tmp.md` 的說法，可能改到同幾份檔。 |
| [[Task 158.18]] - commit 前不 commit 就跑 hook 的檢查 | 它要改 AGENTS 怎麼寫「commit 前跑檢查」，本 task 也會改 `AGENTS-tmp.md`，兩邊要對齊。 |
| [[Task 158.19]] - check_change_tree.py 認得帶括號說明的根 | 它只改 `check_change_tree.py`，與本 task 改的 md 不重疊。 |
| [[Task 158.12]] - 縮短 task-rules.md：程式已擋的規則只留在 rule doc | 做過同樣的縮短：task-rules.md、run-data-rules.md 與四份 SKILL pair；它保留了「教 agent 怎麼寫」的段落，本 task 照它的分法。 |

## 1. 背景

- [[Task 158]] 的 Step 6 由 10 個 subagent 核對 [[Task 158.1]] 到 [[Task 158.10]] 的列，讀現在的檔判斷 md 是否只剩一行。
- 39 列在 18 份檔：AGENTS-tmp.md、AGENTS.shared.md、task-rules.md、chore-rules.md、run-data-rules.md、skill-writing.md、memory 的一份 feedback，asd-ste、check-md-deps、check-rsdc、chinese、clean-checkpoints、gen-rsdc-app、gen-rsdc-skill、gen-skill、imp-app、imp-home 的 SKILL.md，以及 imp-home 的 README.md。
- [[Task 158]] 的 Step 7（`c14d2643`、`7a34b265`）之後改過 `AGENTS-tmp.md`、task-rules.md、chore-rules.md 與 18 個 SKILL.md：只改了怎麼指向 hook 與 step saver，表 12 的長說明都還在，39 列仍成立。
  - 表 12「現在還留著的」一欄的行號是 `e5db0387` 的；SKILL.md 的列多半在 MUST FOLLOW 拆開的那一行之後，往後移了 1 行，收集資料時要重新找位置。
- 不在表 12 的 md 有它的原因：sub task 決定不做、相依樹是 script 要讀的資料、md-style.md 本身是 rule doc、gen-imp-app 已封存。

## 2. 結論

- 表 12 的 39 列，34 列在 md 只留規則一行，下一行指向查它的 hook 規則或 rule doc 的規則；「教 agent 怎麼寫」的段落照 [[Task 158.12]] 留著，只加指向。
- 原因段：rule doc 已有的刪掉；沒有的搬進 Cause，共 9 處（`hooks.md` 規則 8，`check_rsdc.md` 規則 1、3、7、15，`lint_skill.md` 規則 7，兩份 `gate.md` 規則 1）。
- 5 列不改：task-rules.md 的 Check 一節與 imp-home README 的手動檢查照使用者的決定留著；gen-skill 的 STE 標記與 imp-app 的兩列，subagent 查到其實沒有 script 查，表 12 算錯了，盤點表的表 12 加一欄寫出結果。
- 改了 18 份英文檔與 17 份中文版，分三個 commit；檢查本身沒有改。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 表 12 每一列現在的位置與全文，哪些句子是規則、哪些是原因，rule doc 有沒有那個原因。

### 收集的資料

- 表 12 的 39 列照舊成立：[[Task 158]] 的 Step 7 只改了指向 hook 與 step saver 的方式。
- 39 列分成四類，表 1：
  - 一行、沒有指向檢查：只要加一行指向。
  - 「教 agent 怎麼寫」的段落：[[Task 158.12]] 留著，因為 agent 寫的時候就要知道。
  - 規則下面的原因段，例如 imp-app 與 imp-home 的「What that costs」。
  - 保留的：task-rules.md 的 Check 一節是要跑的指令，imp-home README 的端對端手動檢查是還沒有 script 的檢查。
- 每一列現在的全文與 rule doc 有沒有那個原因，由 Step 2 的 subagent 讀出來。

**表 1：表 12 的 39 列分在哪些檔**

| 組 | 檔 | 列數 |
| --- | --- | --- |
| 甲 | AGENTS-tmp.md、AGENTS.shared.md、task-rules.md、chore-rules.md、run-data-rules.md、skill-writing.md、memory 的 write-tool-decodes-unicode-escapes.md | 17 |
| 乙 | asd-ste、check-md-deps、check-rsdc、chinese、clean-checkpoints、gen-rsdc-app、gen-skill 的 SKILL.md | 11 |
| 丙 | gen-rsdc-skill、imp-app、imp-home 的 SKILL.md，與 imp-home 的 README.md | 11 |

### 要問使用者的問題

- ✅ 「教 agent 怎麼寫」的段落要不要也縮。
- ✅ 規則下面的原因段怎麼處理。
- ✅ memory 那一列要不要改。
- ✅ task-rules.md 的 Check 一節與 imp-home README 的手動檢查要不要動。
- ✅ 已是一行、只是沒指向檢查的列怎麼指。
- ✅ 39 列怎麼做。
- ✅ commit 怎麼分。

### 使用者的回答

- 「教 agent 怎麼寫」的段落照 [[Task 158.12]] 留著，只加一行指向檢查，重複的原因拿掉。
- 原因段：rule doc 那條規則的 Cause 沒有就搬進去，有就刪；md 只留規則一行與指向。
- memory 那一列改：掃描那一半改成指向 hook 的規則 7，chr(92) 的作法留一句。
- task-rules.md 的 Check 一節與 imp-home README 的手動檢查都不動，標 ⊘ 並寫原因。
- 已是一行的列，下一行加「X 的規則 N 查它」，形式與 Step 7 的 AGENTS-tmp 一致。
- 3 個 subagent 各讀一組（表 1），提出每列的新文字與要搬的 Cause；我看過、套用、改 twin。
- 三組各一個 commit，結案的 commit 帶 CHANGES.md。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」。
- ✅ Step 2 - 3 個 subagent 各讀表 1 的一組，提出每列的新文字。
  - 每列交回：檔與現在的行號、要換的原文、新文字、要搬進 rule doc 的 Cause（哪份、哪條、加什麼），或 ⊘ 與原因；subagent 不改檔。
  - 結果寫進 scratchpad 的 JSON，摘要寫進「7. 日誌」。
- ✅ Step 3 - 甲組：AGENTS-tmp、AGENTS.shared、四份 rules 與 memory。
  - 套用新文字，搬 Cause，twin 經 chinese skill 改；`gen_config.py` 重寫 AGENTS.md。
  - 檢查：`check_ste.py --ste` 不比改之前多 FAIL，`check_parity.py` 與 `diff_md.py --verify` 0 failure；commit；結果寫進「7. 日誌」。
- ✅ Step 4 - 乙組：7 個 skill 的 SKILL pair。
  - 同 Step 3；檢查加 `run_skill_checks.py` 0 failure。
- ✅ Step 5 - 丙組：gen-rsdc-skill、imp-app、imp-home。
  - 同 Step 4。
- ✅ Step 6 - 驗證並結案。
  - 做「5. 驗證」；盤點表表 12 的列標成已縮；CHANGES.md 加一筆；[[Task 158]] 的清單與摘要表跟著改。

## 5. 驗證

- 表 12 的每一列在 md 只剩一行指向 script；改過的檔通過 `check_ste.py` 或 `check_md_style.py`，twin 通過 `check_parity.py`。
  - 結果：通過；34 列只剩一行並指向檢查，5 列照表 12 的最後一欄不改；39 份改過的 md 的 `check_md_style.py` 給 PASS，STE 檔的 FAIL 不比改之前多，17 份中文版的 `check_parity.py` 0 failure，改過的 skill 的 `run_skill_checks.py` 0 failure。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-29

#### 當天摘要

- 開 task 與照現況更新
  - [[Task 158]] 的 Step 6 找出表 12 的 39 列；Step 7 之後行號移了，39 列仍成立。
- Step 1 與 Step 2：問完 7 題，3 個 subagent 提出每列的新文字
  - 34 列要改、5 列不改；乙組與丙組都要加的 `check_rsdc.md` 規則 1 的原因只留一句。
- Step 3 到 Step 5：甲、乙、丙三組各一個 commit
  - 每列加一行指向檢查，原因搬進 rule doc 的 Cause 或刪掉，中文版經 chinese skill 改。
- Step 6：驗證並結案
  - 盤點表表 12 加一欄寫出結果；CHANGES.md 加一筆；[[Task 158]] 的清單與摘要表標成完成。

#### 當天成果

- 狀態：完成——表 12 的 34 列只留一行並指向它的檢查，原因搬進 rule doc 的 Cause 或刪掉；5 列不改，其中 3 列其實沒有 script 查。
- commit：`a7f8dabc`、`76b235b1`（Step 1）、`aec168a4`（Step 2）、`6e347ba2`（Step 3）、`583f4cb6`（Step 4）、`16603e39`（Step 5），以及本次結案。
- 中文版：chinese run 261129.80 到 261129.87、261129.89 到 261129.92、261129.95 到 261129.100，`check_parity.py` 與 `diff_md.py --verify` 0 failure。
