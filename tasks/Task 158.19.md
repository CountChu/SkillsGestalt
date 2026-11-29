# Task 158.19 - check_change_tree.py 認得帶括號說明的根

**Status**：
- 完成——`check_change_tree.py` 認得帶括號說明的根，asd-ste 與 compile-skill 的 8 行 ⇄ 現在會查。

**Goal**：
- `check_change_tree.py` 認得在路徑後面加了括號說明的根，例如 `compile-skill/references/SKILL-Compile.md (the compile SOP)`，並檢查它下面的 ⇄ 與 ─▶。
  - `check_change_tree.md` 與中文版、`test_check_change_tree.py` 跟著改；hook 的規則 16 會跑這個 test。

**Raised**：
- 2026-11-29，[[Task 158]] 的 Step 6 核對時看到，asd-ste 與 compile-skill 的 README 的相依樹有帶括號說明的根，script 認不出來，它下面的 ⇄ 都沒查；使用者選了另開 sub task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 158]] - 盤點規則，評估改成 deterministic check 與省 token | 它的 Step 6 找到這個缺口，記在盤點表的第 12 節。 |
| [[Task 158.1]] - check_change_tree.py 比對 README 的相依樹 | 它寫了 `check_change_tree.py`；括號說明的處理 `NOTE` 只用在 ⇄ 那一行。 |

## 1. 背景

- `check_change_tree.py` L34 的 `ROOT_PATH` 只認純路徑；L36 的 `NOTE` 去掉路徑後的括號說明，但只用在 ⇄ 那一行，根那一行沒用。
- 所以 `asd-ste/README.md` L448 的 `asd-ste/references/ste-custom.md (the project-approved words and the project rules)` 與 `compile-skill/README.md` L227 的 `compile-skill/references/SKILL-Compile.md (the compile SOP)` 被當成文字的根，它們下面的 ⇄ 都沒查。
- 盤點表的這兩列因此維持 2（部分）。

## 2. 結論

- 19 份 README 有 7 個根在路徑後面帶括號說明，都在 asd-ste 與 compile-skill；`check_change_tree.py` 以前把它們當成文字的根，它們底下的 8 行 ⇄ 都沒查。
- 改的是 script：認根之前先套用 `NOTE`，與 ⇄ 那一行一樣；規則 4 加一句，test 加兩個案例。
- 7 個路徑都在 repository 裡，規則 3 沒有新的 FAIL；4 個有 ⇄ 的根，改到它而沒改它的 ⇄ 時報 WARN。
- 盤點表：compile-skill 那一列改成 2；asd-ste 那一列還有「outputs already written」這個文字的根，仍是 2（部分），只改現有的檢查。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 19 份 README 裡有幾個根帶括號說明，改了之後會多出哪些 WARN。

### 收集的資料

- 19 份 README 的相依樹共 89 個根：41 個是路徑，41 個是文字，7 個是路徑加括號說明，表 1。
- 7 個帶說明的根底下共 8 行 ⇄，現在都沒查；其中 3 個根（us-spelling.json、convert_spec.py、depends_on.py）底下沒有 ⇄。
- 在 scratchpad 的副本讓根先套用 `NOTE`，再對每個有 ⇄ 的根的檔試跑：4 個根都被認出來，共 10 個 WARN，沒有 FAIL；現在的 script 對同樣的檔都是 PASS。
- 7 個路徑都在 repository 裡，所以規則 3 不會多出 FAIL。
- `check_change_tree.md` 的規則 2 寫了 ⇄ 那一行的括號是 note，規則 4 寫了哪一行是根，但沒寫根的括號。

**表 1：帶括號說明的根**

| README | 行 | 根 | ⇄ 行數 | 試跑的 WARN |
| --- | --- | --- | --- | --- |
| asd-ste | L448 | `asd-ste/references/ste-custom.md` | 2 | twin、`check_ste.py` |
| asd-ste | L459 | `asd-ste/references/ReviewPage-RSDC.md` | 3 | twin、`make_review.py`、`review_server.js`、`references/c4/` |
| asd-ste | L474 | `common/references/us-spelling.json` | 0 | — |
| asd-ste | L479 | `asd-ste/scripts/convert_spec.py` | 0 | — |
| asd-ste | L484 | `common/scripts/depends_on.py` | 0 | — |
| compile-skill | L227 | `compile-skill/references/SKILL-Compile.md` | 1 | twin |
| compile-skill | L233 | `compile-skill/references/SkillCompiler-RSDC.md` | 2 | twin、`scan_source.py`、`check_compiled.py` |

### 要問使用者的問題

- ✅ 改 script 讓根也去掉括號說明，或改 README 讓根不帶說明。
- ✅ rule doc 怎麼寫。
- ✅ 修好之後多出的 WARN 要不要。
- ✅ test 加哪些案例。
- ✅ 底下沒有 ⇄ 的 3 個根要不要另外處理。
- ✅ 要不要加 CHANGES.md。

### 使用者的回答

- 改 script：根也先去掉括號說明，與 ⇄ 那一行一樣用 `NOTE`。
- rule doc：規則 4 加一句，根的路徑後面的括號也是 note，加一個 Correct 例子；中文版跟著改。
- 多出的 WARN 要：README 寫了這些檔要一起改，以前沒查到是缺口。
- test 加兩個案例：帶說明的根只改一邊時給 WARN，兩邊一起改時 PASS。
- 底下沒有 ⇄ 的 3 個根不另外處理；驗證時跑一次，確認規則 3 沒有新的 FAIL。
- CHANGES.md 加一筆：Forge 的 README 若有帶說明的根，也會開始收到 WARN，路徑不在的根會 FAIL。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」。
- ✅ Step 2 - 改 `check_change_tree.py`、`check_change_tree.md` 與中文版、`test_check_change_tree.py`。
  - script：`parse_tree` 認根之前先套用 `NOTE`。
  - rule doc：規則 4 加一句與一個 Correct 例子，中文版經 chinese skill 改。
  - test：加兩個案例。
  - 檢查：`test_check_change_tree.py` 全過（hook 的規則 16 在 commit 時也跑它），`check_ste.py --ste` 給 PASS，`check_parity.py` 與 `diff_md.py --verify` 0 failure；用 `commit_own.py` commit；結果寫進「7. 日誌」。
- ✅ Step 3 - 驗證並結案。
  - 做「5. 驗證」；CHANGES.md 加一筆；盤點表表 9 的 asd-ste 與 compile-skill 兩列改成 2；[[Task 158]] 的清單與摘要表跟著改。

## 5. 驗證

- asd-ste 與 compile-skill 的根被認出來，改了它的 ⇄ 的一邊時 `check_change_tree.py` 給 WARN；`test_check_change_tree.py` 全過。
  - 結果：通過；Step 1 的副本試跑對 4 個根給 10 個 WARN，改好的 script 對兩個新案例一個 PASS、一個 WARN；`test_check_change_tree.py` 18 個全過。
- 跑一次 `check_change_tree.py`，19 份 README 的相依樹沒有規則 3 的新 FAIL。
  - 結果：通過；19 個相依樹 0 failure、0 warning。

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

- 開 task
  - [[Task 158]] 的 Step 6 核對時看到缺口，使用者選了另開 sub task。
- Step 1：收集資料，問完 6 題
  - 19 份 README 有 7 個帶括號說明的根（表 1）；副本試跑多 10 個 WARN、沒有 FAIL；使用者選了改 script。
- Step 2：改 script、rule doc 與 test
  - `parse_tree` 認根之前先套用 `NOTE`；規則 4 加一句；test 加兩個案例。
- Step 3：驗證並結案
  - 兩項驗證都通過；盤點表兩列與 CHANGES.md 跟著改；[[Task 158]] 的清單與摘要表標成完成。

#### 當天成果

- 狀態：完成——`check_change_tree.py` 認得帶括號說明的根，asd-ste 與 compile-skill 的 8 行 ⇄ 現在會查。
- commit：`6a2942f3`（Step 1）、`bab51277`（Step 2），以及本次結案；都以 `commit_own.py` commit。
- 中文版：chinese run 261129.104 改 `check_change_tree-tw.md`，`check_parity.py` 與 `diff_md.py --verify` 0 failure。
