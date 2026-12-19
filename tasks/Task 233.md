# Task 233 - task 的「不算知識」也每件事一個 `####` section

**Status**：
- 完成——task-rules.md 的「`6. 知識`」與 check_tasks.py 的 rule 31 加上「不算知識」；一個 Forge 的 21 個 task 照新格式改好，它與 SkillsGestalt 的 check_tasks 都 PASS

**Goal**：
- task 的「6. 知識」三個 `###` 都用 `####` section：「不算知識」也每件事一個 `#### <Title>`。
  - 同一件事的項目放在同一個 section，照原樣，不必分成 topic 的那些組。
  - check_tasks.py 的 rule 31 也檢查「不算知識」。

**Raised**：
- 2026-12-17，一個 Forge 把 13 個 task 的知識整理成 `####` section、在 dashboard 列出每個 task 的知識之後，使用者要「不算知識」也用 sub section

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 227]] - 更新 task 的「知識」格式：依 topic 分 section、sub item、steps 與 code block | 它定了另兩個 `###` 的 `####` section 與 rule 31；本 task 把同一個格式用到「不算知識」 |

## 1. 背景

- Task 227 讓「適合寫成新 topic」與「適合併進現有 topic」每個 topic 一個 `####` section，rule 31 檢查尚未完成的 task。
- 「不算知識」仍是一串項目，讀的人找不到一件事從哪裡開始，dashboard 也只能寫項數。

### 白話說明

- task 的「知識」有三段，前兩段已經每個主題一個小標題。
- 這次第三段「不算知識」也一樣，每件事一個小標題。
- 一句話：「不算知識」也分成小標題，檢查也跟著加上。

## 2. 結論

- task-rules.md 加一條：「不算知識」每件事一個 `#### <Title>`，項目照原樣，不必分組；三個 `###` 的項目都要在 `####` 裡。
- check_tasks.py 的 `TOPIC_SECTIONS` 加上「不算知識」，rule 31 的訊息改成 `put each topic or matter in a section of its own`。
- CHANGES.md 加一筆：Forge 尚未完成的 task 有「不算知識」的項目時，rule 31 會 FAIL，要搬成 `####` section。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ rule 31 的程式、說明與例子。
- ✅ SkillsGestalt 與那個 Forge 的 task 在新的 rule 31 下會不會 FAIL。

### 收集的資料

- rule 31 用 `TOPIC_SECTIONS` 決定檢查哪些 `###`；加上「不算知識」就好，訊息的字也要改。
- SkillsGestalt 的 task 在新的 rule 31 下 PASS；那個 Forge 的 21 個 task 先照新格式改好，也 PASS。
- 本 task 原本編成 232，但 `origin/main` 已有另一台發佈的 [[Task 232]]，rule 23 不准用 232。

### 要問使用者的問題

- ✅ 規則寫在哪裡、改哪些 task、一個 section 放哪些項目、要不要分組、check_tasks 要不要檢查、怎麼 commit。

### 使用者的回答

- 2026-12-17：
  - 規則寫在 SkillsGestalt 的 task-rules.md；在 SkillsGestalt 開 task，照它的規則 commit。
  - 同一件事的項目合成一個 section，項目原樣搬進去，不分組。
  - check_tasks.py 與 check_tasks.md 的 rule 31 也檢查「不算知識」。
  - 編號撞到 `origin/main` 的 Task 232：先做 [[pull-gestalt]]，再用 233。

## 4. 要做的

- ✅ Step 1 - task-rules.md 的「`6. 知識`」加「不算知識」每件事一個 `####` 的規則，並把「項目都在 `####` 裡」那條擴大到三個 `###`。
- ✅ Step 2 - check_tasks.py 的 rule 31 加上「不算知識」；check_tasks.md 的 rule 31 跟著改。
- ✅ Step 3 - test_check_tasks.py 改訊息，加「不算知識」對與錯兩個例子。
- ✅ Step 4 - 中文版 task-rules-tw.md 與 check_tasks-tw.md 用 chinese skill 跟著改。
- ✅ Step 5 - CHANGES.md 加一筆。

## 5. 驗證

- test_check_tasks.py 68 個例子都 PASS：✅
- SkillsGestalt 的 check_tasks PASS：✅
- 那個 Forge 改好 21 個 task 之後，check_tasks PASS：✅

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

#### 規則的位置

- 「不算知識」的格式寫在 task-rules.md 的「`6. 知識`」，檢查在 check_tasks.md 的 rule 31。

## 7. 日誌

### 2026-12-17

#### 當天摘要

- 修改
  - 照使用者的回答，task-rules.md 與 check_tasks 的 rule 31 加上「不算知識」，test_check_tasks.py 加兩個例子。
  - 中文版用 chinese skill 跟著改；CHANGES.md 加一筆。
- 撞號
  - `origin/main` 已有 Task 232，照使用者的回答先做 [[pull-gestalt]]，再把本 task 編成 233。
  - pull 之後，`dashboard/task-summary.md` 與 `CHANGES.md` 兩邊都留，本 task 的列與條目在上面。
- 驗證
  - 68 個例子都 PASS；SkillsGestalt 與那個 Forge 的 check_tasks 都 PASS。

#### 當天成果

- 狀態：完成——task-rules.md 的「`6. 知識`」與 check_tasks.py 的 rule 31 加上「不算知識」；一個 Forge 的 21 個 task 照新格式改好，它與 SkillsGestalt 的 check_tasks 都 PASS
- commit：開 task 與修改規則的同一個 commit。
