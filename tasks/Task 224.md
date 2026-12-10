# Task 224 - AppDock 的 app 按鈕在新分頁開，同一個 app 重用同一個分頁

**Status**：
- 完成——AppDock 的 app 按鈕在該 app 自己的分頁開，同一個 app 重用同一個分頁；程式、RSDC pair 與 Wireframe pair 都已改。

**Goal**：
- AppDock 的 app 按鈕點一下就在新分頁開，AppDock 的頁留著；同一個 app 再點，回到它已開的分頁。
  - 使用者試過滿意之後，寫進 AppDock 的 RSDC pair 與 Wireframe pair。

**Raised**：
- 2026-12-06，使用者要 AppDock 點一下 app 就開新的分頁

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 215]] - AppDock 首頁有兩種模式：dock 表格與展開所有 dock 的 app | 它加了 All apps 模式的 app 按鈕，也用 imp-app 的 update 與 doc。 |
| [[Task 177]] - AppDock：把 imp-home 的 seed 做成所有 Forge 共用的 home app | 它建立了 AppDock。 |

## 1. 背景

- 使用者的原文：「AppDock點一下就開新的視窗」。
- AppDock 的連結都沒有 `target`，點一下會在同一個分頁開，AppDock 的頁就不見了。
- app 按鈕在兩個地方：dock 頁（`app.js` 的 `renderDockPage`）與首頁的 All apps 模式（`appButton`）。
- AppDock 由 imp-app 管理，lifecycle record 的 phase 是 `doc`，所以改程式用 imp-app 的 **update**，文件留給之後的 **doc**。

### 白話說明

現在點 AppDock 的 app 按鈕，app 會蓋掉 AppDock 的頁，要按上一頁才回得來。
這個 task 讓 app 開在新分頁，同一個 app 再點一次會回到它已開的分頁，不會越開越多。
一句話：讓 AppDock 的 app 按鈕在新分頁開，而且每個 app 只佔一個分頁。

## 2. 結論

- AppDock 的 dock 頁與首頁 All apps 模式的 app 按鈕，點一下就在新分頁開，按鈕頁留著；port 連結與模式切換照舊。
- 同一個 app 再點，回到它已開的分頁：`target` 是 app 的名稱，mount 是 `app {port}{href}`，link 是 `app {href}`，所以兩個頁面共用同一個分頁。
- 代價：再點同一個 app 時，瀏覽器在它的分頁重新打開網址，app 回到第一頁；使用者沒選的做法是每個 app 開獨立視窗，以及每次都開新分頁（`_blank`）。
- Step 1 的 update 4 在 commit a58e611d，Step 2 的 doc 4 在 commit 9776db69；C4 model 沒有變。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ app 按鈕在程式的哪裡產生，以及有哪些其他連結。

### 收集的資料

- app 按鈕：dock 頁由 `renderDockPage` 產生，首頁 All apps 模式由 `appButton` 產生；沒打開的 dock 的按鈕沒有連結。
- 其他連結：dock 的 port 連結（Docks 表格與 All apps 的每一區）、模式切換 `Docks` 與 `All apps`。

### 要問使用者的問題

- ✅ 開新分頁還是新視窗、哪些連結、同一個 app 點兩次怎麼辦、用什麼流程改。
- ✅ 開不開 task、文件什麼時候改、加不加測試、怎麼 commit。

### 使用者的回答

- 點 app 在新分頁開，不是獨立的新視窗。
- 只有 app 按鈕；port 連結與模式切換照舊。
- 同一個 app 重用同一個分頁：`target` 用這個 app 的名字，不用 `_blank`。
- 用 imp-app 的 update；使用者在 8780 試過滿意，再用 doc 改 RSDC pair 與 Wireframe pair。
- 開本 task；加 node case；每個 step 一個 commit。

## 4. 要做的

- ✅ Step 1 - 以 imp-app 的 update 改 `app.js` 與 `tests/app.test.js`，在拋棄式副本上證明，然後 commit。
  - imp-app run 261201.2 的 update 4：`app.js` 多了 `appTarget`，dock 頁與 All apps 的每個 app 按鈕有 `target`，mount 是 `app {port}{href}`，link 是 `app {href}`；沒打開的 dock 的按鈕沒有連結，也沒有 `target`。
  - `tests/app.test.js` 多 1 個 node case，30 個都 PASS（17 個 Python、13 個 node）；新 case 在 HEAD 的 `app.js` FAIL。
  - 在拋棄式副本 `AppDock-copy-6`（port 54099）上，HTTP 看到 port 連結與模式切換沒有 `target`；瀏覽器點 Hello A 兩次仍是 2 個分頁，從 dock 頁再點 Hello A 也回到同一個分頁。
  - History.md 加第 9 項，lifecycle record 的 phase 變成 `update`。
  - 重啟 8780 的 AppDock 被權限擋下，由使用者重啟。
- ✅ Step 2 - 使用者用 start 試用之後，以 imp-app 的 doc 寫進 RSDC pair 與 Wireframe pair，然後 commit。
  - 使用者重啟 8780 的 AppDock 並試過，要求做 doc。
  - imp-app run 261201.2 的 doc 4：RSDC 的 header note 加 technical word tab；2.8 加兩項（每個 app 的分頁、每個 app 一個分頁）並改問題 3，3.4、3.6、4.1 各改一處，4.5 加一列。
  - Wireframe 改 Scanned 行、第 1 節的兩種按鈕與第 3 節的 Mounted app opened；在拋棄式副本 `AppDock-copy-7`（port 54416）上掃描。
  - `check_rsdc.py --c4` 51 個 PASS（改了句長、段長，並把 target 放進 code span）；`--tw --keep` PASS，1 個 WARN 是原本就有的 decision。
  - c4 run 261206.1 由 subagent 跑：C4 model 沒有變。
  - twin 由 chinese run 261206.1 與 261206.2 改，0 個 parity failure；新行的 user 照周圍保留英文。
  - History.md 加第 10 項，code hashes 記在 a58e611d，phase 回到 `doc`。

## 5. 驗證

- ✅ node case 檢查 app 按鈕有 `target`，同一個 app 在 dock 頁與 All apps 的 `target` 相同，port 連結與模式切換沒有 `target`；AppDock 全部 unit test 通過。
  - 新 case 在改之前的 `app.js` FAIL；doc 4 在 a58e611d 的程式上跑，30 個都 PASS（17 個 Python、13 個 node）。
- ✅ 使用者在 8780 點 app 按鈕，app 開在新分頁，再點回到同一個分頁。
  - 使用者重啟 8780 的 AppDock 並試過，說「已重啟，試過了，做 Step 2」。
- ✅ `check_tasks.py` 通過。

## 6. 知識

### 適合寫成新 topic

- 用固定名稱的 `target` 讓同一個連結重用同一個瀏覽器分頁；從不同頁面打開同一個目標時，要給同一個名稱，否則會開出兩個分頁。

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-06

#### 當天摘要

- 開 task
  - 使用者要 AppDock 點一下 app 就開新的分頁；兩輪 8 個問題，除了「同一個 app 重用同一個分頁」，都選了建議的選項。
- Step 1
  - imp-app 的 update 4 完成，unit test 30 個都 PASS，副本上的瀏覽器證明同一個 app 只佔一個分頁。
  - 要重啟 8780 的 AppDock 時，auto mode 擋下 `kill`，改由使用者重啟。
- Step 2
  - 使用者重啟並試過，imp-app 的 doc 4 完成，C4 model 沒有變，兩份 twin 都 0 個 parity failure。
- 結案
  - 使用者在兩輪 7 個問題都選了建議的選項：結論條列、驗證照已有結果打勾、知識列一個候選、保留白話說明。

#### 當天成果

- 狀態：完成——AppDock 的 app 按鈕在該 app 自己的分頁開，同一個 app 重用同一個分頁；程式、RSDC pair 與 Wireframe pair 都已改。
- commit dbb0e889（開 task）、a58e611d（Step 1）與 9776db69（Step 2）。
