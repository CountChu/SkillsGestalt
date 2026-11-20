# Task 142 - task-summary 分成進行中、尚未開始與所有 task 三張表

**Status**：
- 完成——摘要表分成三張表：表 1 正在進行的 task，表 2 尚未完成的 task（⬜ 與 🔄），表 3 所有 task；`check_tasks.py` 的第 18 項比對表 1、表 2 與表 3，task-rules.md 與中文版說明三張表。

**Goal**：
- 摘要表分成三張表：表 1 正在進行的 task，表 2 尚未完成的 task，表 3 所有 task；每張表前面有粗體的表名行。
- `check_tasks.py` 以表名行找到表 1 與表 2，和表 3 算出來的列逐格比對，不一致就 FAIL。
- task-rules.md 與中文版說明三張表，CHANGES.md 的那一筆寫成三張表的版本。

**Raised**：
- 2026-11-18，[[Task 69]] 與 [[Task 70]] 結案之後，使用者要在摘要表的最上面看到尚未完成的 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 69]] - 盤點 task 檔裡其他 keep-English 譯法，決定 check_tasks.py 要不要掃描 | `check_tasks.py` 的第 17 項是它加的，本 task 的檢查接在它後面，編為第 18 項。 |

## 1. 背景

[dashboard/task-summary.md](../dashboard/task-summary.md) 只有一張表，列出所有 task，新的在前。
完成的 task 越來越多，要找尚未開始與進行中的 task，就要讀過整張表。
使用者要一張表 1，只列尚未完成的 task，欄位有 title、status 與 Depends on；原來的表改稱表 2。
同一天，使用者重啟本 task，把表 1 再分成兩張：表 1 正在進行的 task，表 2 尚未開始的 task；原來的表改稱表 3。
[check_tasks.py](../skill-groups/common/scripts/check_tasks.py) 以表頭 `| Task | Raised | Title | Status | Depends on |` 找表格，加了第二張表之後不能讀錯；common 裡的 [clean_checkpoints.py](../skill-groups/common/skills/clean-checkpoints/scripts/clean_checkpoints.py) 也讀這個檔。

## 2. 結論

- 摘要表有三張表：表 1 正在進行的 task（🔄），表 2 尚未完成的 task（⬜ 與 🔄），表 3 所有 task；正在進行的 task 在表 1 與表 2 都有一列；每張表前面都有粗體的表名行。
- 表 1 與表 2 的欄是 Task、Title、Status、Depends on，每一列都等於表 3 那一列去掉 Raised；sub task 上面放它的 task 那一列，不論那個 task 的狀態，所以 Task 132 與 Task 62 在兩張表都有一列。
- `check_tasks.py` 的第 18 項以表名行找到表 1 與表 2，確認三張表的順序，並逐格比對表 3 算出來的列；少一張就 FAIL。
- [task-rules.md](../skill-groups/common/rules/task-rules.md) 與中文版的 The Summary Table 一節說明三張表；[CHANGES.md](../skill-groups/common/CHANGES.md) 當天的那一筆改寫成三張表的版本。
- 第一次的決定見表 1，重啟時的決定見表 2，改了哪些檔見「收集的資料」。

**表 1：使用者的決定**

| # | 問題 | 決定 |
| --- | --- | --- |
| 1 | 表 1 怎麼維護 | 手動維護，`check_tasks.py` 比對，不一致就 FAIL |
| 2 | 欄位 | Task、Title、Status、Depends on，沒有 Raised，所以表頭和表 2 不同 |
| 3 | 排序 | 跟表 2 同序：新的在前，sub task 接在它的 task 下面 |
| 4 | sub task | 只列未完成的 sub task，樹線在表 1 內重算 |
| 5 | Forge 還沒有表 1 | 表 1 是必要的，沒有就 FAIL；CHANGES.md 告訴 Forge 加上 |
| 6 | sub task 未完成、它的 task 已完成或取消 | 那個 task 也列進表 1，作為分組 |
| 7 | 表名行 | 兩張表前面都有粗體的表名行，check 不要求 |
| 8 | 比對的範圍 | Title、Status 與 Depends on 都和表 2 同一列完全一樣，只有樹線重算 |

**表 2：重啟時使用者的決定**

| # | 問題 | 決定 |
| --- | --- | --- |
| 1 | 表 1 與表 2 的欄 | 都是 Task、Title、Status、Depends on |
| 2 | sub task 與它的 task 狀態不同 | 各按自己的狀態分表，上層 task 的列放在上面作分組，樹線在每張表內重算 |
| 3 | 第 18 項 | 一項比對表 1 與表 2，細節分列 |
| 4 | 怎麼找表 1 與表 2 | 依表名行，表名行變成必要 |
| 5 | 表名行 | 照使用者的原話：「表 1：正在進行的 task」、「表 2：尚未開始的 task」、「表 3：所有 task」 |
| 6 | 沒有 task 的表 | 保留表名行與表頭，沒有列 |
| 7 | CHANGES.md | 改寫當天的那一筆，Forge 還沒跟上 |
| 8 | 重啟怎麼記 | 同一個 task 改回進行中、改標題，完成後再結案 |
| 9 | 表 2 的名稱（之後再改） | 改成「表 2：尚未完成的 task」，仍只列 ⬜；⬜ 的狀態名「尚未開始」、表 1 與表 3 的名稱都不變；記在本 task，不重開 |
| 10 | 表 2 列哪些 task（再之後） | ⬜ 與 🔄，跟表 3 同序；表 1 留著；sub task 上面照舊放它的 task；開頭的段落改成「表 2 列出尚未完成的 task（⬜ 與 🔄）」；記在本 task，不重開；CHANGES.md 改那一筆 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 決定

- 開始改之前，分兩輪問了使用者 8 個問題，每一題都選建議的做法，見表 1。
- 表 1 的表頭不能和表 2 一樣：Forge 裡舊版的 `check_tasks.py` 會把第一個符合的表頭當成唯一的表。
  沒有 Raised 欄，表頭就自然不同。
- `clean_checkpoints.py` 讀每一個 `|` 開頭的列，看第 4 格有沒有 ⬜ 或 🔄；表 1 的第 4 格是 Depends on，但表 1 的每一列在表 2 也有，所以它找到的 task 不變。

#### 修改

- `check_tasks.py`：新的 `OPEN_HEADER`、`read_open_table` 與 `open_rows`，第 18 項比對表 1；docstring 說明兩張表與第 18 項。
- 摘要表：開頭的段落提到兩張表，表 1 由 `open_rows` 從表 2 算出，再加上本 task 的列。
- task-rules.md 與中文版、CHANGES.md 跟著改。

#### 重啟：三張表

- 使用者重啟本 task，要摘要表有三張表；分兩輪問了使用者 8 個問題，每一題都選建議的做法，見表 2。
- 表 1 與表 2 的表頭相同，所以 `check_tasks.py` 改成以表名行找它們：`OPEN_TABLES` 列出兩張表的圖示與表名，`read_open_table` 讀表名行下面的表，`open_rows` 以一個圖示從表 3 算出一張表。
- 摘要表由表 3 算出表 1 與表 2，開頭的段落提到三張表。
- task-rules.md 的 The Summary Table 一節改寫成三張表；check_ste 先報 3 個太長的句子與一個 8 句的段落，改短並把表名拆成自己的一條之後 PASS。
- 中文版以 chinese run 261118.41 更新：twin 先回到 HEAD，diff_md 給 INCREMENTAL，4 個 hunk 共 26 行，parity 與 `--verify` 都是 0 failure。
- clean-checkpoints 的 README 重記 task-rules.md；CHANGES.md 改寫當天的那一筆。

#### 表 2 改名

- 結案之後，使用者把表 2 的名稱改成「表 2：尚未完成的 task」；分兩輪問了 6 個問題，決定見表 2 第 9 列。
- 改的只有表名行 `**表 2：尚未完成的 task**`：摘要表、`check_tasks.py` 的 `OPEN_TABLES` 與 docstring、task-rules.md 與中文版、CHANGES.md；說明表 2 只列 ⬜ 的句子不變。

#### 表 2 也列 🔄

- 使用者問表 2 為什麼沒有列正在進行的 task：改名時只改了名稱，內容仍是 ⬜；使用者決定表 2 也列 🔄，又分兩輪問了 6 個問題，決定見表 2 第 10 列。
- `check_tasks.py` 的 `OPEN_TABLES` 改成每張表一組圖示，表 2 是 ⬜ 與 🔄，`open_rows` 收下一組圖示；docstring 跟著改。
- 摘要表的表 2 由表 3 重新算出，從 16 列變成 20 列；開頭的段落改成「表 2 列出尚未完成的 task（⬜ 與 🔄）」。
- task-rules.md 與中文版、CHANGES.md 跟著改。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

—

## 5. 驗證

- 加表 1 之前，新的 `check_tasks.py` 只有第 18 項 FAIL：沒有表 1。
- 加表 1 之後，`check_tasks.py` PASS。
- 重啟後，新的第 18 項在摘要表還是兩張表時 FAIL：找不到兩張表的表名行；改成三張表之後 PASS。
- 拿掉表 2 的一列、改掉表 1 的表名行的副本，第 18 項分別報出缺表名行與列數、逐列的差異。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 摘要表加第二張表時，表頭要和主表不同，舊版的檢查程式才不會讀錯。

## 7. 日誌

### 2026-11-18

#### 當天摘要

- 提出
  - 提出本 task，問了使用者 8 個問題，加上表 1 與 `check_tasks.py` 的第 18 項，改了 task-rules.md、中文版與 CHANGES.md。
- 重啟
  - 使用者重啟本 task，要把摘要表改成三張表；Status 改回進行中，標題改成三張表，摘要表兩張表的列跟著改。
- 改成三張表並結案
  - 摘要表改成三張表，改了 `check_tasks.py`、task-rules.md 與中文版（chinese run 261118.41）、clean-checkpoints 的 README 與 CHANGES.md，本 task 結案。
- 表 2 改列 ⬜ 與 🔄
  - 表 2 的表名改成「尚未完成的 task」，內容仍只列 ⬜。
  - 表 2 改成列 ⬜ 與 🔄，正在進行的 task 在表 1 與表 2 都有一列。

#### 當天成果

- 狀態：完成——摘要表分成三張表：表 1 正在進行的 task，表 2 尚未完成的 task（⬜ 與 🔄），表 3 所有 task；`check_tasks.py` 的第 18 項比對表 1、表 2 與表 3，task-rules.md 與中文版說明三張表。
