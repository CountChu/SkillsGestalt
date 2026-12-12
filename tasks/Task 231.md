# Task 231 - check_tasks 的 rule 28 允許子表「表 N.M」

**Status**：
- 完成——check_tasks.py 的 rule 28 接受一組子表 `表 N.1`、`表 N.2`……放在表 N 的位置；一個 Forge 與 SkillsGestalt 的 check_tasks 都 PASS

**Goal**：
- task 檔可以把一張表拆成幾張子表，編號寫成 `表 N.1`、`表 N.2`……，後面的表仍是表 N+1。
  - 其他檔用「表 N」指這組子表時，不必改號碼。

**Raised**：
- 2026-12-11，那個 Forge 的 Task 49 的表 2 要依 sub task 拆成表 2.1–2.6，commit 前 check_tasks 的 rule 28 判定子表的號碼不對

**Depends on**：
- —

**Related**：
- —

## 1. 背景

- check_tasks.py 的 rule 28 檢查 task 檔的每張表格前面有 `**表 N：<name>**`，N 從 1 開始連續編號。
- 它的 `TABLE_NAME_RE` 只認整數的 N，所以 `**表 2.1：…**` 判成沒有粗體行。

### 白話說明

- task 檔的表格要照順序編號。
- 這次讓一張表可以拆成幾張子表，例如表 2.1、表 2.2，下一張表仍是表 3。
- 一句話：檢查表格號碼的規則現在接受子表。

## 2. 結論

- `TABLE_NAME_RE` 改成 `表 N` 或 `表 N.M`。
- 一張表之後可以接表 N+1 或表 N+1.1；子表表 N.M 之後也可以接表 N.M+1。
- 表 N 與表 N.M 不能同時有：子表放在表 N 的位置。
- 沒有加 CHANGES.md 的 entry：只是放寬規則，舊的 task 檔不必改，Forge 不必做任何事。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ rule 28 的 regex 與編號的檢查。

### 收集的資料

- `TABLE_NAME_RE` 原本是 `^\*\*表 (\d+)：\S.*\*\*$`，檢查用一個整數 `want` 記下一個號碼。

### 要問使用者的問題

- ✅ 表 2.1 過不了 rule 28 時，改用表 2–7 重編，還是改 rule 28。
- ✅ commit 用哪個 task。

### 使用者的回答

- 2026-12-11：改 SkillsGestalt 的 rule 28，允許「表 N.M」子表。
- 2026-12-11：在 SkillsGestalt 開新 task，用它 commit，寫 `No Forge change`。

## 4. 要做的

- ✅ Step 1 - check_tasks.py 的 `TABLE_NAME_RE` 加可選的 `.M`，rule 28 記下上一張表的 (N, M)，下一張可以是表 N+1、表 N+1.1，或 M 不是 0 時的表 N.M+1。
- ✅ Step 2 - check_tasks.md 與 check_tasks-tw.md 的 rule 28 加子表的說明、例子與新的訊息。
- ✅ Step 3 - test_check_tasks.py 的 rule 28 改成新的訊息，並加子表對與錯的兩個例子。
- ✅ Step 4 - 驗證（見「5. 驗證」）。

## 5. 驗證

- 那個 Forge 的 Task 49 用表 2.1–2.6，check_tasks PASS（33 passed）：✅
- 在 Task 49 的複本把表 2.3 改成表 2.4、表 3 改成表 2.7，rule 28 報 `表 2.4, where 表 3 or 表 3.1 or 表 2.3 comes next` 等 3 行：✅
- SkillsGestalt 的 check_tasks PASS：✅
- test_check_tasks.py 66 個例子都 PASS：✅

## 6. 知識

### 適合寫成新 topic

- —

### 適合併進現有 topic

- —

### 不算知識

- 子表的編號方式：規則本身在 check_tasks.md 的 rule 28。

## 7. 日誌

### 2026-12-11

#### 當天摘要

- 修正
  - 那個 Forge 的 Task 49 的表 2 拆成表 2.1–2.6，check_tasks 的 rule 28 不接受子表的號碼。
  - 照使用者的回答改 rule 28 的 regex 與編號檢查，並改 check_tasks.md 與它的 twin。
- 驗證
  - Task 49 PASS；號碼錯的複本報出 3 行。

#### 當天成果

- 狀態：完成——check_tasks.py 的 rule 28 接受一組子表 `表 N.1`、`表 N.2`……放在表 N 的位置；一個 Forge 與 SkillsGestalt 的 check_tasks 都 PASS
- commit：開 task 與修改 rule 28 的同一個 commit。
