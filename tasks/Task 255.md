# Task 255 - task-knowledge 的表 1 列出所有 task，並加 Status 欄

**Status**：
- 完成——表 1 列出每個 task，多一欄 Status；沒有知識的 task 三欄都是 —；長的標題在 Title 欄換行

**Goal**：
- `dashboard/task-knowledge.md` 的表 1 列出所有的 task，沒有知識的 task 也有一列。
  - 多一欄 Status，用來分辨還沒做的 task 與做完而沒有知識的 task。
  - 長的標題在 Title 欄換行，這一欄才不會太寬。

**Raised**：
- 2026-12-21，使用者要 task-knowledge 的表 1 列出所有的 task，包含知識為空的 task

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 235]] - 把 chore write-task-knowledge 從一個 Forge 搬來，給每個 Forge 用 | 它寫了 `gen_task_knowledge.py`；本 task 改它的規則 2 |

## 1. 背景

- `gen_task_knowledge.py` 只列「6. 知識」裡有項目的 task，三欄都空的 task 不列。
- 337 個 task 裡有 89 個列在表裡，看不出其他 248 個是沒有知識，還是漏掉了。

### 白話說明

知識清單以前只列有知識的 task，沒列到的 task 不知道是真的沒有，還是被漏掉。
現在每個 task 都有一列，也看得到它做完了沒有。
一句話：知識清單改成列出全部的 task。

## 2. 結論

- 規則 2 改成每個 task 檔一列，沒有例外；沒有知識的 task，知識的三欄都是 `—`。
- 標題與 Status 都來自 `task-summary.md` 的表 3；Status 是產生表時的狀態，之後狀態改了要重跑。
- 比 40 寬（一個中文字算 2）的標題由 script 放 `<br>`：先在標點之後，再在空格處，最後才在兩個字之間；這是規則 5。
- 每個 Forge 都一樣，script 不加參數。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 有多少 task 沒列出來，有沒有 task 檔缺「知識」這一章。

### 收集的資料

- 337 個 task 檔都有「知識」這一章，其中 89 個有項目。
- 338 個標題的寬度中位數是 49，最寬是 109；有 246 個比 40 寬。
- repo 裡的 `task-knowledge.md` 只有 75 列，因為 pull 進新的 task 之後沒有重跑。

### 要問使用者的問題

- ✅ 空的 task 怎麼排、格子寫什麼、要不要 Status 欄、是不是每個 Forge 都改。
- ✅ 記在哪個 task、印出的數字、怎麼 commit。
- ✅ 標題用什麼方式換行、每行多寬、在哪裡斷、知識的三欄要不要換行、記在哪個 task。

### 使用者的回答

- 同一張表照編號排；三欄都寫 `—`；加 Status 欄；全部都改，不加選項。
- 開新的 task；印出總數與有知識的數；一個 commit。
- 標題由 script 放 `<br>`；每行寬 40；先標點，再字詞邊界；只改 Title 欄；記在本 task。

## 4. 要做的

- ✅ Step 1 - 改 `gen_task_knowledge.py`、它的測試、rule doc 與中文版，加 CHANGES.md 的條目，重新產生 `dashboard/task-knowledge.md`。
- ✅ Step 2 - `gen_task_knowledge.py` 在長的標題裡放 `<br>`，加規則 5 與它的測試。

## 5. 驗證

- ✅ `test_gen_task_knowledge.py` 的 17 個 case 都 PASS，包括三欄都空、沒有「知識」這一章、標題裡有 `|` 的 task。
- ✅ `dashboard/task-knowledge.md` 有 338 列，和 task 檔的數目一樣。
- ✅ 338 個標題換行後，每一行都不比 40 寬，拿掉 `<br>` 與空格後和原本的文字一樣。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-21

#### 當天摘要

- 建立並完成
  - 使用者要表 1 列出所有的 task；問了兩輪 7 題，只有 Status 欄沒有選建議的「不加」。
  - 改了 script、測試、rule doc 與中文版，重新產生表。
- 標題換行
  - 使用者覺得 Title 太長，問能不能換行；問了兩輪 5 題，都選建議。
  - 第一版會把 `2 個`、`Step 6` 拆開，標點也不比空格優先；都改掉了。
- 整理摘要表
  - 照 task-rules.md 從 `task-summary.md` 的表 2 拿掉超過兩天的完成與取消的 task；沒有列的子表也拿掉。

#### 當天成果

- 狀態：完成——表 1 列出每個 task，多一欄 Status；沒有知識的 task 三欄都是 —；長的標題在 Title 欄換行
- 表 1 有 338 列，其中 89 個 task 有知識。
