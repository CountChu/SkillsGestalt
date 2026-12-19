# Task 238 - review page：「直接修正」的 entry 預設為套用

**Status**：
- 完成——check-skill 與 check-rsdc 的 review page 上，沒有選擇的直接修正預設為套用，頁面標「（預設）」

**Goal**：
- check-skill 與 check-rsdc 的 review page 上，沒有選擇的「直接修正」預設為套用，只有「需要你決定」的 entry 要選。
  - 頁面標出「（預設）」，`make_review.py selections` 也把它列進選取行。

**Raised**：
- 2026-12-13，使用者在 [[Task 236]] 逐一點選 check-skill 的 review page，希望「直接修正」不用點就是套用，只有「需要你決定」的要選

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 236]] - 處理 recheck-skills 第一次執行的 finding：build-bundle、asd-ste、reformat-md | 使用者在它的 review page 上逐一點選時提出本 task；它的 asd-ste 與 reformat-md 頁面用新的做法重建。 |

## 1. 背景

- check-skill 與 check-rsdc 的 `make_review.py` 把每個 entry 分成「直接修正」（direct fix，只有 `apply`、`skip`、`?`）與「需要你決定」（decision entry，要選一個 option）。
- 原本沒有選擇的 entry 都是待定，`selections` 不把它列進選取行；所以使用者要對每個「直接修正」都點一次「套用」。
- 選擇存在 review-status.json，寫入者只有 review_server.js。

### 白話說明

check-skill 的報告頁面上，每個問題都要點一個按鈕，告訴 agent 要不要修。
其中「直接修正」的問題只有一種修法，大多數都會修，一個一個點很費事。
本 task 讓這種問題不用點就當作要修，頁面標「（預設）」；不想修的再點「略過」。
一句話：直接修正的問題預設就是套用。

## 2. 結論

- check-skill 與 check-rsdc 的 review page 上，沒有選擇的「直接修正」預設為套用：按鈕標「（預設）」，計數多一項「預設套用」，`selections` 把它列進選取行；「需要你決定」的 entry 仍要選。
- 不想修的直接修正要點「略過」，否則套用的 step 會修它；兩個 SKILL.md 與中文版都說明了。
- check-rsdc 沒有現成的報告可以實測，只檢查了 JS 語法；下一次 `/check-rsdc` 時看頁面是否正常。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 哪些 review page 有「直接修正」：只有 check-skill 與 check-rsdc 的 `make_review.py`。

### 收集的資料

- 寫在「背景」。

### 要問使用者的問題

- ✅ 範圍、做法、頁面怎麼顯示、舊頁面要不要重建、記在哪個 task、是否每步 commit、Step 6 要不要說明。

### 使用者的回答

- 2026-12-13 的 7 題：
  - 範圍：check-skill 與 check-rsdc。
  - 做法：頁面與 `selections` 都把沒有選擇的直接修正當成套用；review-status.json 不寫預設值。
  - 顯示：和使用者自己點的區分，按鈕標「（預設）」，計數多一項「預設套用」。
  - 重建 [[Task 236]] 還沒選完的 asd-ste（261213.93）與 reformat-md（261213.94）的頁面。
  - 另開本 task；每步 commit，不再問；兩個 skill 的 Step 6 與 glossary 都說明預設。

## 4. 要做的

- ✅ Step 1 - check-skill：`make_review.py` 的頁面與 `selections`，SKILL.md 的 **choice** 與 Step 6，中文版；重建 261213.93 與 261213.94 的頁面；commit。
- ✅ Step 2 - check-rsdc：同上，SKILL.md 的 **choice** 與 Step 5；commit。
- ✅ Step 3 - CHANGES.md 加一筆；寫結論，結案。

## 5. 驗證

- 重建的頁面上，直接修正的「套用」亮起並標「（預設）」，計數有「預設套用」；`selections` 把它們列進選取行；兩個 skill 的 `run_skill_checks.py` 沒有 `[FAIL]`。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-13

#### 當天摘要

- 開 task 與實作
  - 使用者在 [[Task 236]] 點選 review page 時，要「直接修正」預設為套用；問了 7 題。
  - 兩個 `make_review.py` 的頁面與 `selections` 把沒有選擇的直接修正當成套用，按鈕標「（預設）」。
  - 重建 261213.93 與 261213.94 的頁面：261213.94 顯示「預設套用 10・待定 3」；261213.93 已存的選擇保留。
  - check-rsdc 沒有現成的報告，兩邊頁面的 JS 以 `node --check` 檢查語法。
  - 中文版照 chinese run 261213.31 與 261213.32 改；CHANGES.md 加一筆。

#### 當天成果

- 狀態：完成——check-skill 與 check-rsdc 的 review page 上，沒有選擇的直接修正預設為套用，頁面標「（預設）」
- commit：`c149b8d9`（Step 1）、`5d2c14e3`（Step 2）。
