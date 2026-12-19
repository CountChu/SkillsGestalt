# Task 253 - 兩份 RSDC template 跟上 data-types.md 的「前一次執行的紀錄」例外

**Status**：
- 完成——兩份 RSDC template 與中文版加上「前一次執行的紀錄」例外，重記 `[[data-types]]` 的指紋，template 檢查都 PASS；還記著舊指紋的 7 份文件交給 [[Task 245]]。

**Goal**：
- gen-rsdc-app 與 gen-rsdc-skill 的 RSDC template 跟上 `data-types.md`，template 檢查 PASS。
  - template 說明「前一次執行寫下的紀錄」怎麼寫進讀寫表。

**Raised**：
- 2026-12-13，[[Task 252]] Step 3 以 imp-app 跑 `reverse` 時，gen-rsdc-app 的 template 檢查因 `data-types.md` 12-10 的改動而停下；使用者選另開本 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 252]] - 用 imp-app 取代 imp-dodo-ctl：DodoCtl 交給 imp-app，舊 skill 封存 | 它的 Step 3 跑 `reverse` 時，因本 task 的問題停下；本 task 修好後，它重跑成功。 |
| [[Task 132.5]] - 舊格式的 RSDC 改成新格式 | 它上次重記這兩份 template 的 `[[data-types]]` 指紋。 |
| [[Task 245]] - 6 份 RSDC 與標準文件跟上 data-types.md 並重記指紋 | 本 task 結案時，把還記著舊指紋的 7 份文件交給它。 |

## 1. 背景

- 2026-12-10 的 commit 9c79b037 在 `data-types.md` 加了一個例外：一次執行只讀取前一次執行寫下的紀錄時，這份紀錄對它是 external input；說明資料流的文件要寫出前一次執行的寫入者，以及這次執行怎麼找到它。
- `RSDC-App-tmp.md`（gen-rsdc-app）與 `RSDC-Skill-System-tmp.md`（gen-rsdc-skill）和中文版都還記著 `[[data-types]]` 的舊指紋 `8517344bb56a`，`check_rsdc.py --template` 的 rule 5 因此 FAIL。
- gen-rsdc-app 的 Step 0 先跑這個檢查，所以 [[Task 252]] Step 3 的 `reverse` 在寫任何文件之前就停下。

### 白話說明

寫設計文件用的兩份 template 依賴一份說明資料種類的文件；那份文件 12-10 多了一條規則，template 沒有跟著改，所以檢查不讓 template 被使用。
DodoCtl 的前置檢查正好會讀前一次執行留下的紀錄，所以這條規則對它很重要。
一句話：讓兩份 template 跟上新的資料種類規則，檢查才會放行。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ `data-types.md` 在 9c79b037 改了什麼，兩份 template 哪裡該跟著改。
- ✅ 還有哪些文件記著 `[[data-types]]` 或這兩份 template 的舊指紋。

### 收集的資料

—

### 要問使用者的問題

- ✅ template 要改內容，還是只重記指紋；記在哪個 task；要不要寫 CHANGES.md；既有的 RSDC 要不要一起處理。

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 兩份英文 template 在 2.2 與 **Written by** 的說明各加一句；中文版由 chinese skill（run 261213.8 與 261213.9）跟著改，parity 0 failure。
- ✅ Step 2 - 四份檔以 `depends_on.py record --target "[[data-types]]"` 重記指紋；兩份 template 的 `check_rsdc.py --template` 都是 PASS，8 passed。
- ✅ Step 3 - CHANGES.md 寫一則。

## 5. 驗證

- 兩份 template 的 `check_rsdc.py --standard RSDC-Standard.md --template <template>` 都 PASS。
  - 結果：兩份都是 `PASS - 8 passed, 0 failed, 0 warnings`。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- template 跟著 `data-types.md` 改，是一般的維護。

## 7. 日誌

### 2026-12-13

#### 當天摘要

- 開 task 與改 template
  - [[Task 252]] Step 3 跑 `reverse` 時，gen-rsdc-app 的 template 檢查 rule 5 FAIL；使用者選另開本 task。
  - 問了兩輪 6 題，都選建議；兩份 template 與中文版各加兩句，重記指紋，template 檢查 PASS。
  - 還記著舊 `[[data-types]]` 的 7 份文件只列出，不改。
- STE 字數修正
  - [[Task 252]] 的 `reverse` 回報新加的 **Written by** 那句有 24 個字，超過 STE 的 20 字上限。
  - 拆成兩句，中文版由 chinese skill（run 261213.14 與 261213.15）跟著改，template 檢查仍 PASS；DodoCtl-RSDC 重記 `[[RSDC-App-tmp]]`。

#### 當天成果

- 狀態：進行中——兩份 RSDC template 與中文版加上「前一次執行的紀錄」例外，重記 `[[data-types]]` 的指紋，template 檢查都 PASS；剩結案。
- 兩份 template 的 `check_rsdc.py --template` 都是 `PASS - 8 passed, 0 failed, 0 warnings`。
- 還記著舊 `[[data-types]]` 的文件：AppDock、TaskBoard1621、Home、ReviewPage 與 SkillCompiler 的 RSDC，以及 RSDC-Standard.md 與 DFD.md。
- commit：1e77540e、175d71b4。

### 2026-12-14

#### 當天摘要

- 結案
  - 問了兩輪 6 題，都選建議。
  - Related 的 [[Task 252]] 改成過去式；「不算知識」寫一句。
  - 還記著舊指紋的 7 份文件另開 [[Task 245]]，範圍是看內容、重記指紋與檢查。

#### 當天成果

- 狀態：完成——兩份 RSDC template 與中文版加上「前一次執行的紀錄」例外，重記 `[[data-types]]` 的指紋，template 檢查都 PASS；還記著舊指紋的 7 份文件交給 [[Task 245]]。
- commit：結案的 commit，與 [[Task 245]] 同一個。

### 2026-12-15

#### 當天摘要

- 改標題
  - [[Task 247]] 封存 compile-skill，[[Task 245]] 拿掉 SkillCompiler-RSDC，標題從 7 份變成 6 份；Related 跟著改，其他字句沒有改。

#### 當天成果

- 狀態：完成——兩份 RSDC template 與中文版加上「前一次執行的紀錄」例外，重記 `[[data-types]]` 的指紋，template 檢查都 PASS；還記著舊指紋的 7 份文件交給 [[Task 245]]。

### 2026-12-19

#### 當天摘要

- 改號
  - [[pull-gestalt]] 拿進 `countdell` 的快照 `3d13a25`，它也開了 [[Task 234]]（write-topic 接受 source: Task N，Source 寫成「Task N @ Forge 名稱」），號碼和本 task 撞號。
  - 本 task 從 Task 234 改成 Task 253：檔名、標題、摘要表、CHANGES.md 與其他檔的連結都改了；commit 訊息的 `task 234:` 不改。
  - 改號前 `m1` 的歷史在 `archive/m1-261219-pull`，上面的 commit hash 在那裡找得到。

#### 當天成果

- 狀態：完成，只改了號碼。
