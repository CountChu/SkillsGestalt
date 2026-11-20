# Task 100.10 - set-tag-status 與 check-wiki-doc 在 CONFIGURATION 多列的輸出

**Status**：
- 完成——使用者決定保留這 3 行，檔案不改。

**Goal**：
- 決定 [[Task 100.7]] 在 set-tag-status 與 check-wiki-doc 的 CONFIGURATION 多列的 3 行輸出要保留還是拿掉，並照決定改。

**Raised**：
- 2026-11-06，[[Task 100.7]] 要 subagent 只重新分組，但它在兩個 skill 補上了原本沒列的輸出。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 100]] - 決定 skill 執行中的資料該寫進 checkpoints 還是 temp | 本 task 的上層。 |
| [[Task 100.7]] - 各 skill 的 CONFIGURATION 分成兩類，MD report 的 Checkpoint 欄改名為 Run record | 多列的輸出是在這個 task 加的。 |

## 1. 背景

- [[Task 100.7]] 的說明只要求把 CONFIGURATION 原有的行分成兩組。
- 改 set-tag-status 與 check-wiki-doc 的 subagent 補上了它們寫出、但原本沒列的東西。

## 2. 結論

- 使用者選 A：保留 set-tag-status 的 Tags file，以及 check-wiki-doc 的 HTML 依賴圖與架構文件兩行，因為 CONFIGURATION 列出 skill 寫出的每一項。
- 兩個 SKILL.md 都不改；這 3 行在 [[Task 100.7]] 的 commit 裡（set-tag-status `225df9b`、check-wiki-doc `bba7ad9`）。
- 來源：Status、「收集的資料」的「已決定」與「當時的狀況」；commit 是以 `task 100.10:` 開頭的 1 個，`f8021db`（只在本地的 tag `archive/m1-261110-pull`；tag `archive/m1-261110-1` 另有一份相同的 commit）。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 已決定

- 使用者選 A：保留 set-tag-status 的 Tags file，以及 check-wiki-doc 的 HTML 依賴圖與架構文件兩行；CONFIGURATION 列出 skill 寫出的每一項。
- 兩個 SKILL.md 不改；這 3 行在 [[Task 100.7]] 的 commit 裡（set-tag-status `225df9b`、check-wiki-doc `bba7ad9`）。

#### 當時的狀況

- **set-tag-status**：多了 **Tags file** `database\tags.yaml`；這個 skill 的主要工作就是改其中一個 tag 的 status。
- **check-wiki-doc**：多了兩行：
  - **HTML 依賴圖**：架構文件旁邊的 `{架構文件名}-文件依賴圖.html`；
  - **架構文件與待查文件**：step 4 寫回結果與檔頭紀錄，step 5 經使用者同意後修改它們。
- 這幾項確實是它們寫出的東西，但超出了「只重新分組」的範圍。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 請使用者從下面的選項決定。
  - **A（建議）**：保留；template 的意思是 CONFIGURATION 列出 skill 寫出的每一項。
  - **B**：拿掉這 3 行，回到只重新分組。
- ✅ Step 2 - 照決定改，一個 skill 一個 commit。

## 5. 驗證

- 兩個 SKILL.md 的 CONFIGURATION 照決定的結果。

## 6. 知識

—

## 7. 日誌

### 2026-11-06

#### 當天摘要

- 提出
  - 提出。
- 決定保留
  - 做完：使用者選 A，保留這 3 行，檔案不改。

#### 當天成果

- 狀態：完成——使用者決定保留這 3 行，檔案不改。
