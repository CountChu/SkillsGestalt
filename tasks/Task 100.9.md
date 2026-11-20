# Task 100.9 - write-note 系列不寫暫存檔，MUST FOLLOW 卻提到 scratch files

**Status**：
- 完成——三個 skill 的 MUST FOLLOW 拿掉「and the scratch files」，和 add-tags 一致。

**Goal**：
- 決定 write-note、write-note-new-files、write-note-tags 的 MUST FOLLOW 要不要拿掉「and the scratch files」，並照決定改這三個 skill。

**Raised**：
- 2026-11-06，[[Task 100.7]] 時發現 write-note 一系列的 MUST FOLLOW 寫著遵守 run-data-rules 的 scratch files，但它們不寫暫存檔。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 100]] - 決定 skill 執行中的資料該寫進 checkpoints 還是 temp | 本 task 的上層。 |
| [[Task 100.6]] - 其餘 9 個 skill 補上 process record | 替這三個 skill 加上 run record 時寫了這一句。 |
| [[Task 100.7]] - 各 skill 的 CONFIGURATION 分成兩類，MD report 的 Checkpoint 欄改名為 Run record | 發現這個問題。 |

## 1. 背景

- write-note、write-note-new-files、write-note-tags 的 MUST FOLLOW 都寫著：
  > Obey run-data-rules.md for the Run Number, the run record and the scratch files of a run.
- 這三個 skill 都沒有 script，也不在 `temp\` 寫任何東西。
- 其他不寫暫存檔的 skill，例如 add-tags，這一句只寫「the Run Number and the run record」。

## 2. 結論

- 使用者選 A：三個 skill 拿掉「and the scratch files」，和 add-tags 一致，一個 skill 一個 commit。
  - MUST FOLLOW 那一句改成「for the Run Number and the run record of a run.」：write-note `f874161`、write-note-new-files `d62b3ef`、write-note-tags `0565f30`。
- `git grep -n 'scratch files of a run'` 在這三個 skill 沒有輸出；其他的句子都不改。
- 來源：Status、「收集的資料」的「已決定」與「改好之後」；commit 是以 `task 100.9:` 開頭的 4 個，從 `f874161` 到 `1dd8ef2`（只在本地的 tag `archive/m1-261110-pull`；tag `archive/m1-261110-1` 另有一份相同的 commit）。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 已決定

- 使用者選 A：拿掉「and the scratch files」。

#### 改好之後

- write-note `f874161`、write-note-new-files `d62b3ef`、write-note-tags `0565f30`：MUST FOLLOW 那一句改成「for the Run Number and the run record of a run.」。
- `git grep -n 'scratch files of a run'` 在這三個 skill 沒有輸出。

#### 當時的狀況

- 多寫的「scratch files」讓讀者以為這個 skill 會寫暫存檔；check-skill 也可能判定這一句與 step 不合。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 請使用者從下面的選項決定。
  - **A（建議）**：三個 skill 拿掉「and the scratch files」，和 add-tags 一致；只改這一句。
  - **B**：保留，以後加了 script 就會用到。
- ✅ Step 2 - 照決定改，一個 skill 一個 commit。

## 5. 驗證

- `git grep -n 'scratch files of a run' -- skill-groups/common/skills/write-note*` 照決定的結果：A 沒有輸出，B 照舊。

## 6. 知識

—

## 7. 日誌

### 2026-11-06

#### 當天摘要

- 提出
  - 提出。
- 拿掉 scratch files
  - 做完：使用者選 A，三個 skill 拿掉「and the scratch files」。

#### 當天成果

- 狀態：完成——三個 skill 的 MUST FOLLOW 拿掉「and the scratch files」，和 add-tags 一致。
