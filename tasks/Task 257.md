# Task 257 - write-knowledge 每次都用 explain-findings 做 review page 讓使用者選候選

**Status**：
- 完成——review page 已用在一個 Forge 的 Task 58，使用者選的候選已寫進「知識」

**Goal**：
- `write-knowledge` 每次都把候選做成 review page，使用者在頁面上選，並能對照 task 的原文。

**Raised**：
- 2026-12-22，使用者問 `write-knowledge` 能不能建立 review page，並選了「每次都做頁面」

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 256]] - 建立 write-knowledge skill：讀 task 挑出知識，並顯示知識是不是 stale | 本 task 改它建立的 skill |

## 1. 背景

- [[Task 256]] 的設計是在對話裡列出候選，再問要留哪幾個。
- skill `explain-findings` 已經能把問題做成 HTML 頁面，附上原文與選項，並讀回使用者的回答，所以不用寫新的程式。

### 白話說明

`write-knowledge` 會從 task 挑出值得留下的知識，再讓使用者決定要留哪些。
以前它在對話裡列一張表；現在它做一個網頁，每個候選旁邊有原文，點一下就能選。
使用者選好之後說一聲，它就把選到的內容寫進 task。
一句話：把「挑選知識」從對話搬到網頁上做。

## 2. 結論

- `write-knowledge` 有候選時，以 `explain-findings` 做 review page；使用者存下選擇並說「選好了」，同一次執行接著寫。
- 沒有新的程式；沒有候選時不做頁面。
- 使用者說「選好了」但頁面沒有存時，`explain-findings` 用每題建議的選項；server 沒有回應，或回答的檔不能讀時，仍然先問。
- 用那個 Forge 的 Task 58 驗證：頁面有 7 題，使用者都選建議；1 個候選寫進「知識」，5 項沒有列的都沒有寫。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ `explain-findings` 的 command、選項與回答的格式。

### 收集的資料

- `explain-findings` 的 `page` 做頁面，`answers` 讀回答；沒有 Node.js 時，頁面不能存，使用者在對話裡回答。

### 要問使用者的問題

- ✅ 選項、沒有列的內容、沒有候選時、接續的方式、commit 與驗證。

### 使用者的回答

**表 1：已決定的設計**

| 項目 | 決定 |
| --- | --- |
| 何時做頁面 | 有候選就做；沒有候選時不做，在對話裡說明並記下檢查時間 |
| 候選的選項 | 照建議的位置寫、換位置、不留；標題與內容寫在留言欄 |
| 沒有列的內容 | 也在頁面，可選「維持不列」或「改成候選」 |
| 接續 | 使用者說「選好了」，同一次執行接著寫 |
| commit | 是頁面的最後一個問題，預設是 commit |
| 驗證 | 用那個 Forge 的 Task 58 做第一個頁面 |

## 4. 要做的

- ✅ Step 1 - 改 `write-knowledge` 的 `SKILL.md` 與 `README.md`，並在 `CHANGES.md` 加條目。
- ✅ Step 2 - 對那個 Forge 的 Task 58 做 review page，使用者選好之後寫進「知識」。

## 5. 驗證

- `run_skill_checks.py write-knowledge` 沒有 FAIL。
- Task 58 的頁面打得開、存得下選擇；使用者選的寫進「知識」，沒選的都沒有寫。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-22

#### 當天摘要

- Step 1，改 skill：
  - 使用者選了「每次都做頁面」，並回答了表 1 的問題。
  - `write-knowledge` 的 Step 3 改成執行 `explain-findings`。
- Step 2，第一個頁面：
  - 對那個 Forge 的 Task 58 做了 7 題的頁面，使用者存下選擇後，結果寫進那個 task。
  - 沒有列的內容也要寫 `explain`，否則 `render_findings.py` 不產生頁面。
- 完成後的改動：
  - 使用者兩次說「選好了」，頁面都沒有存；每個改動都會立刻存，所以沒有存表示都照建議。
  - 使用者要 `explain-findings` 的每一種頁面都這樣做，包括要不要 commit 那一題。

#### 當天成果

- 狀態：完成——review page 已用在一個 Forge 的 Task 58，使用者選的候選已寫進「知識」
- `run_skill_checks.py write-knowledge` 沒有 FAIL。
