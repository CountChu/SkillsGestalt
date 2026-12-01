# Task 196 - 在 Windows 驗證 script 寫出 LF

**Status**：
- 完成——在 Windows 的 `countdell`，`save_step.py` 與 `list_lines.py` 寫出的 3 個檔都沒有 `\r`；工作區沒有 `i/lf` 而 `w/crlf` 的檔。

**Goal**：
- 在 Windows 的 clone（`countdell` 或 `devbox`）確認，Task 187 改過的 script 寫出的文字檔是 LF。
  - 跑 `save_step.py` 與 reduce-md 的 `list_lines.py`，它們寫到 git 之外的檔，不改 repository。
  - 確認那台的工作區沒有 `i/lf` 而 `w/crlf` 的檔。

**Raised**：
- 2026-12-01，Task 187 的 Step 4 讓 27 個 script 寫檔時給 newline='\n'，但只在 Mac 驗證過

**Depends on**：
- [[Task 187]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 187]] - 統一 workspace 的換行：存檔與 script 寫檔都用 LF | 它讓 script 寫檔時給 `newline='\n'`，只在 Mac 驗證過；本 task 在 Windows 驗證。 |
| [[Task 105]] - clone-gestalt 加上 core.autocrlf=false | 它在 DevBox 遇到 CRLF 的檔；DevBox 是可以驗證的一台。 |

## 1. 背景

- [[Task 187]] 的 Step 4 在 27 個 script 的 39 處寫檔加上 `newline='\n'`，lint 的規則 16 檢查 skill 的 script。
- Mac 本來就寫 LF，所以在 Mac 上看不出差別；沒有 `newline=` 的 Python 在 Windows 上寫出 CRLF。
- 使用者選擇讓 Task 187 先結案，Windows 的驗證另開本 task。

### 白話說明

Python 寫文字檔時，預設用這台電腦的換行：Mac 是 LF，Windows 是 CRLF（兩個字元）。
Task 187 讓 script（自動處理檔案的小程式）寫檔時一律指定 LF，但只在 Mac 上試過，而 Mac 本來就寫 LF。
這個 task 要在 Windows 的電腦上跑兩個 script，看寫出的檔真的是 LF。
一句話：在 Windows 上跑兩個 script，確認 Task 187 的改動真的讓它們寫出 LF。

## 2. 結論

- Windows 上，[[Task 187]] 改過的 script 寫出 LF：`save_step.py` 寫的 run record 與 step file、`list_lines.py` 寫的 `lines.json`，都沒有 `\r`。
- 對照：同一台的 Python 用 `Path.write_text` 而不給 `newline=` 時，寫出 CRLF，所以這個檢查看得出差別。
- `git ls-files --eol` 列出 698 個檔，沒有 `i/lf` 而 `w/crlf` 的檔。
  只有 2 個檔是 `w/crlf`：`apps/AppDock/start.cmd` 與 `experiment/UnitConv173/start.cmd`，它們是 `i/crlf` 而且 `attr/-text`，照 `.gitattributes` 保留 CRLF。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 哪一台 Windows 的 clone 已經拿到 Task 187 的快照。

### 收集的資料

- `countdell` 在 2026-12-01 做 [[pull-gestalt]]，拿進 `0b35f9f`，其中有 [[Task 187]] 的改動。

### 要問使用者的問題

- ✅ 由使用者在那台手動做，還是由那台的 session 做。

### 使用者的回答

- 使用者在 `countdell` 的 session 說「做 Task 196」，所以由這台的 session 做。

## 4. 要做的

- ✅ Step 1 - 在 Windows 的 clone 做 pull-gestalt，拿到 Task 187 的改動。
- ✅ Step 2 - 跑 `save_step.py --new-run` 寫一筆 run record，與 `list_lines.py` 寫 `lines.json` 到一個 Working Dir；以 `python -c` 讀兩個檔的 bytes，確認沒有 `\r`。
- ✅ Step 3 - `git ls-files --eol` 沒有 `i/lf` 而 `w/crlf` 的檔；把結果寫進結論。

## 5. 驗證

- 兩個 script 在 Windows 寫出的檔沒有 `\r`。
- 那台的 `git ls-files --eol` 沒有 `i/lf` 而 `w/crlf` 的檔。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-01

#### 當天摘要

- 開 task
  - [[Task 187]] 結案時，使用者選擇另開本 task，在 Windows 驗證 script 寫出 LF。
- 在 `countdell` 驗證
  - 在 scratchpad 做一個只有 `config.yaml` 的臨時 workspace，用 `--root` 跑 `save_step.py --new-run`、`save_step.py --step 1` 與 `list_lines.py`，不寫進 repository。
  - 3 個檔的 `\r` 都是 0；不給 `newline=` 的對照檔有 2 個 `\r`。
  - `git ls-files --eol` 沒有 `i/lf` 而 `w/crlf` 的檔，只有 2 個 `.cmd` 是 CRLF，照 `.gitattributes`。

#### 當天成果

- 狀態：完成——在 Windows 的 `countdell`，`save_step.py` 與 `list_lines.py` 寫出的 3 個檔都沒有 `\r`；工作區沒有 `i/lf` 而 `w/crlf` 的檔。
