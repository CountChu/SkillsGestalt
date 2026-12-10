# Task 228 - 修 write-topic 的 test_gate.py：Windows 上路徑的斜線對不上

**Status**：
- 完成——test_gate.py 在 Windows 上 4 / 4 通過，write-topic 的 README 重記了 task-rules.md；其他 skill 在 Windows 上 FAIL 的 6 支測試另開 [[Task 229]]。

**Goal**：
- write-topic 的 `test_gate.py` 在 Windows 上 4 / 4 通過。
  - 改測試，不改 `gate.py` 的輸出。
  - write-topic 的 README 重記 task-rules.md。
  - 用 `run_tests.py` 跑 common 的每個 skill，同類的失敗寫進本 task，另開 task 修。

**Raised**：
- 2026-12-10，Task 227 改了 write-topic 的 README，hook 的規則 12 跑 test_gate.py，它的 rule 2 correct 在 Windows 上 FAIL，commit 被擋下

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 227]] - 更新 task 的「知識」格式：依 topic 分 section、sub item、steps 與 code block | 它要重記 write-topic 的 README，被這個測試擋下 |
| [[Task 229]] - common 的 6 支 skill 測試在 Windows 上 FAIL | 本 task 的 Step 3 找到的其他失敗 |

## 1. 背景

- `test_gate.py` 的 case「rule 2 correct: a title with spaces」在 Windows 上 FAIL，在 HEAD 就是這樣。
- 原因：`gate.py` 印出的路徑用正斜線，例如 `C:/Users/.../wiki/write-topic/Agent Feature in Teams.md`。
  - 測試以 `str(d / 'wiki')` 把路徑換成 `<wiki>`，在 Windows 上它用反斜線，所以沒有換到。
  - 比對的那一行仍是完整的路徑，不等於 case 要的 `<wiki>/write-topic/Agent Feature in Teams.md`。
  - exit status 是 0，和 case 相同，所以訊息是 `exit 0, expected 0`，看不出原因。
- 在 macOS 與 Linux，兩種寫法相同，所以這個 case 通過。
- 影響：改到 write-topic 的 commit，hook 的規則 12 跑它的測試，commit 被擋下。

### 白話說明

write-topic 有一支小測試，檢查它印出的檔案路徑對不對。
測試先把暫存目錄的路徑換成一個代號，再比對。
在 Windows 上，程式印的路徑用「/」，測試用來找的路徑卻用「\」，所以沒換到，比對就失敗了。
這不是 write-topic 本身的錯，是測試只想到 Mac 的寫法。
一句話：讓測試在 Windows 上也認得用「/」寫的路徑，write-topic 的 commit 就不會再被擋下。

## 2. 結論

- `test_gate.py` 把 `(d / 'wiki').as_posix()` 也換成 `<wiki>`，在 Windows 上 4 / 4 通過；`gate.py` 不改（Step 1）。
- write-topic 的 README 重記 task-rules.md；另外 3 筆 stale 的依賴仍在，`run_skill_checks.py write-topic` 只給它們 WARN（Step 2、Step 4）。
- common 的其他 skill 在 Windows 上有 6 支測試 FAIL，原因都和平台有關，但不是同一個斜線的問題；另開 [[Task 229]]（Step 3）。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 失敗的原因：路徑的斜線（`1. 背景`）。
- ✅ common 裡其他 skill 的測試，在 Windows 上有沒有同類的失敗。

### 收集的資料

- `run_tests.py skill-groups/common/skills`：20 支測試，6 支 FAIL；它們的原因寫在 [[Task 229]] 的表 1，沒有一支是 `str()` 與 `as_posix()` 的斜線問題。

### 要問使用者的問題

- ✅ 改測試，還是改 `gate.py`。
- ✅ 要不要順便重記 README 對 task-rules.md 的依賴。
- ✅ 範圍：只修 write-topic，還是其他 skill 的同類失敗也修。
- ✅ 開了 task 就修，還是只開 task。
- ✅ commit 分幾次。

### 使用者的回答

- 改測試：同時換掉正斜線與反斜線兩種寫法，`gate.py` 不改。
- 重記 task-rules.md 這一筆；另外 3 筆 stale 的（md-style、skill-writing、run-data-rules）不在本 task。
- 只修 write-topic；其他 skill 的同類失敗寫進本 task，另開 task 修。
- 開了就修。
- commit 兩次：開 task 一次，修正與標完成一次；都寫 `No Forge change`。

## 4. 要做的

- ✅ Step 1 - `test_gate.py` 把 `(d / 'wiki').as_posix()` 也換成 `<wiki>`。
- ✅ Step 2 - write-topic 的 README 以 `depends_on.py record --target` 重記 task-rules.md。
- ✅ Step 3 - 用 `run_tests.py` 跑 common 的每個 skill，列出同類的失敗：6 支 FAIL，另開 [[Task 229]]。
- ✅ Step 4 - 跑 `run_skill_checks.py write-topic`，再 commit。

## 5. 驗證

- `test_gate.py` 4 / 4 通過。
- `run_skill_checks.py write-topic` 沒有 FAIL。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-10

#### 當天摘要

- 開 task
  - 使用者要開 task 修 test_gate.py；先跑它找出原因：Windows 上路徑的斜線，再問了 5 個問題。
- 修正
  - `test_gate.py` 也換掉正斜線的路徑，4 / 4 通過；write-topic 的 README 重記 task-rules.md。
  - `run_tests.py` 找到其他 6 支在 Windows 上 FAIL 的測試，另開 [[Task 229]]。
  - `run_skill_checks.py write-topic`：0 個 FAIL，1 個 WARN（3 筆 stale 的依賴）。

#### 當天成果

- 狀態：完成——test_gate.py 在 Windows 上 4 / 4 通過，write-topic 的 README 重記了 task-rules.md；其他 skill 在 Windows 上 FAIL 的 6 支測試另開 [[Task 229]]。
- commit：`7e0b1ac`（開 task），以及修正與標完成的 commit。