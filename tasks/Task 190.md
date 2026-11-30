# Task 190 - task 的第五種狀態：⏸ 等待中，用在只等別人的 task

**Status**：
- 完成——task-rules.md、check_tasks.py 與 check_tasks.md 加了「等待中 ⏸」；`test_check_tasks.py` 60 / 60、`test_clean_checkpoints.py` 17 / 17 通過；CHANGES.md 寫了 Forge 要改圖例。

**Goal**：
- task 有第五種狀態「等待中」，圖示 ⏸，用在只等別人的 task。
  - task-rules.md 與中文版寫明何時用、Status 怎麼寫、摘要表放哪裡、父 task 與 sub task 怎麼互相影響。
  - `check_tasks.py` 接受 ⏸，並檢查等待中的 Status 寫法與圖例。
  - template、test 與 CHANGES.md 跟著改。

**Raised**：
- 2026-11-30，一個 Forge 有 4 個 task 從 2026-11-17 起只在等一位同事回覆新版韌體何時支援一個功能，卻只能標 🔄，摘要表看不出它們在等人

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 188]] - 每個 task 都要有白話說明：把一個 Forge 的規則改成所有 agency 共用 | 規則 30 的白話說明也適用於等待中的 task |

## 1. 背景

- 那個 Forge 的這 4 個 task 是那位同事的 4 個 draft PR，都和同一個韌體功能有關。
- 程式都改好了，但測試機的韌體還不支援這個功能，所以不能測。
- 那位同事在 2026-11-17 說他再去問，之後沒有回覆；這些 task 從那天起停著，只能標 🔄。
- 在這之前，task 只有四種狀態：⬜ 尚未開始、🔄 進行中、✅ 完成、⊘ 取消；摘要表的表 1 列出全部 🔄，看不出哪些其實在等人。

### 白話說明

task 是記在檔案裡、跨好幾次對話才做完的工作，每個 task 有一個狀態，摘要表用圖示顯示。
原本只有四種狀態，一個做到一半、只能等別人回覆的 task，只能標成「進行中」，和真的有人在做的 task 混在一起。
這個 task 加了第五種狀態「等待中」（⏸），並規定要寫明在等誰、等什麼；檢查程式（`check_tasks.py`）也認得它。
一句話：task 多了「等待中 ⏸」，只等別人時用它，並寫明等誰、等什麼。

## 2. 結論

- 新狀態「等待中」，圖示 ⏸；Status 寫成 `等待中——等 <who>：<what>`。
- 只在這個 task 自己沒有能做的事時用；還有能做的事就是進行中。
- 摘要表：表 1 不列 ⏸，表 2 列 ⬜、🔄 與 ⏸。
- 父 task：有一個未完成的 sub task 是進行中時是進行中；未完成的 sub task 全是等待中、自己也沒有能做的事時才是等待中；script 不檢查。
- `check_tasks.py` 改了規則 8、9、18、22 的說明、26 與 30；clean-checkpoints 把 ⏸ 當成 open task。
- Forge 要把圖例加上 `⏸ 等待中`，否則規則 9 FAIL；見 CHANGES.md 的 2026-11-30。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 寫死四種狀態的地方。

### 收集的資料

**表 1：寫死四種狀態的地方**

| 檔 | 地方 |
| --- | --- |
| `rules/task-rules.md` 與中文版 | 圖示一條、三張表、`4. 要做的` 的圖示、白話說明 |
| `scripts/check_tasks.py` | `ROW_DEP_RE`、`ICONS`、規則 8、9、18、22、26、30 |
| `scripts/check_tasks.md` 與中文版 | 規則 8、9、18、22、26、30 |
| `scripts/test_check_tasks.py` | 圖例與 case |
| `templates/Task-tmp.md`、`scripts/new_task.py` | `{尚未開始\|進行中\|完成\|取消}` |
| `templates/forge/task-summary-tmp.md` | 圖例 |
| `skills/clean-checkpoints` | `OPEN_ICONS`、SKILL.md 的 Open task |
| `dashboard/task-summary.md` | 開頭的說明與圖例 |

### 要問使用者的問題

- ✅ 圖示用 ⏸ 還是 ⏳？
- ✅ Status 怎麼寫？
- ✅ 摘要表放哪裡？
- ✅ 和進行中的界線，以及父 task 與 sub task 怎麼互相影響？

### 使用者的回答

- 圖示用 ⏸。
- Status 寫成 `等待中——等 X：Y`，`——` 後面一定要寫在等誰、等什麼。
- 不進表 1，進表 2。
- 自己沒有能做的事才用等待中；父 task 跟最活躍的 sub task，只寫在 task-rules.md，script 不檢查。

## 4. 要做的

- ✅ Step 1 - `check_tasks.py` 加「等待中 ⏸」，改規則 8、9、18、22、26、30。
- ✅ Step 2 - `test_check_tasks.py` 加 9 個 case。
- ✅ Step 3 - `task-rules.md`、`check_tasks.md` 與兩個中文版（chinese 的 run 261130.5、261130.6）。
- ✅ Step 4 - `Task-tmp.md`、`new_task.py`、`templates/forge/task-summary-tmp.md`。
- ✅ Step 5 - clean-checkpoints 把 ⏸ 當成 open task，test 加一個 case。
- ✅ Step 6 - `CHANGES.md` 與 SkillsGestalt 的摘要表。

## 5. 驗證

- `test_check_tasks.py`：60 / 60 通過，含圖例沒有 ⏸、⏸ 不在表 2、⏸ 在表 1、等待中沒有 `等 <who>：<what>`、等待中沒有白話說明。
- `test_clean_checkpoints.py`：17 / 17 通過；改程式之前，新的 case 先 FAIL。
- `check_tasks.py` 對 SkillsGestalt 的摘要表通過。
- 中文版經 `check_parity.py` 與 `diff_md.py --verify`：0 failure。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-30

#### 當天摘要

- 加「等待中 ⏸」
  - 那個 Forge 的 session 開了這個 task，起因是那 4 個 task 只在等那位同事。
  - 問了使用者圖示、Status 寫法、摘要表與父子 task 的規則。
  - 改了規則、script、test、template、clean-checkpoints 與 CHANGES.md。

#### 當天成果

- 狀態：完成——task-rules.md、check_tasks.py 與 check_tasks.md 加了「等待中 ⏸」；`test_check_tasks.py` 60 / 60、`test_clean_checkpoints.py` 17 / 17 通過；CHANGES.md 寫了 Forge 要改圖例。
