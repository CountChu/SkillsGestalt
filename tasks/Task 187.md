# Task 187 - 統一 workspace 的換行：存檔與 script 寫檔都用 LF

**Status**：
- 尚未開始——Spike 261130.1 查完現況，還沒收集資料、也還沒問使用者。

**Goal**：
- 讓 workspace 的文字檔在 git 裡與工作區都用 LF，Windows 的批次檔例外。
  - 加一份 `.gitattributes`，讓 git 存檔時統一換行。
  - 5 個在用的 CRLF 檔改成 LF，以前 task 刻意保留 CRLF 的檔也一樣。
  - script 寫檔時一律寫 LF，在 Windows 上也一樣。

**Raised**：
- 2026-11-30，Spike 261130.1 找到沒有 .gitattributes、5 個在用的檔是 CRLF，56 個 Python script 寫檔沒給 newline=，在 Windows 上寫出 CRLF

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 105]] - clone-gestalt 加上 core.autocrlf=false | 它讓 Windows 的 clone 不把檔轉成 CRLF；有了 `.gitattributes`，這個設定要不要留，本 task 決定。 |
| [[Task 165.2]] - 加 reportDir，MD report 與 Skills Dashboard 放進 workspace | 它把 `update_dashboard.py` 改回 CRLF；本 task 要把它改成 LF。 |
| [[Task 98]] - 修正 imp-home seed 的三個缺陷 | 它保留 imp-home seed 的 `server.js` 的 CRLF；本 task 要把它改成 LF。 |

## 1. 背景

- [Spike 261130.1](../spikes/261130.md) 查了 workspace 的換行：
  - 根目錄沒有 `.gitattributes`，`core.autocrlf` 與 `core.eol` 都沒設，git 照檔案原樣存。
  - git 裡 700 個文字檔是 LF，21 個是 CRLF；CRLF 的 16 個在 `skill-groups/archived/` 與 `skill-groups/external/`。
  - 在用的 5 個 CRLF 檔：`experiment/UnitConv173/start.cmd`、`ask-note/scripts/search_notes.py`、`check-skill/scripts/update_dashboard.py`、`imp-home/server/public/app.css` 與 `imp-home/server/server.js`。
  - 95 個 Python script 裡，49 個用 `write_text()`、7 個用 `open(..., 'w')`，都沒給 `newline=`，在 Windows 上寫出 CRLF；只有 3 個刻意寫 LF。
  - Markdown 沒有 hard break，已經照 GitHub 推薦的寫法。
- 沒有一個 task 統一過換行；相關的 task 各繞過 CRLF 的一個問題：clone 時設 `core.autocrlf=false`，script 讀檔時把 CRLF 當 LF，改 CRLF 的檔時保留 CRLF。

### 白話說明

文字檔每一行的結尾有一個看不見的「換行」記號，Windows 慣用 CRLF（兩個字元），其他系統用 LF（一個字元）。
這個 repository（用 git 管理版本的共用資料夾）裡兩種混著用，有些 script（自動處理檔案的小程式）在 Windows 上又會寫出 CRLF，造成不必要的差異與麻煩。
這個 task 要把文字檔統一成 LF，只有 Windows 的批次檔例外，並讓 script 寫檔時也一律寫 LF。
目前還沒開始動手，只有一次調查列出了現況：哪些檔是 CRLF、哪些 script 沒指定換行。
下一步是收集更多資料，例如加上 `.gitattributes`（告訴 git 存檔時用哪種換行的設定檔）會影響哪些檔，再請使用者決定幾個做法。
一句話：先把資料收齊、問清楚使用者，再把整個 repository 的換行統一成 LF。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⬜ 每個 clone 是哪種作業系統，Windows 的 clone 現在工作區裡有沒有 CRLF 的檔。
- ⬜ 56 個寫檔的 Python script 各寫什麼檔，有沒有共用的寫檔函式可以一起改。
- ⬜ 加 `.gitattributes` 之後，`git add --renormalize .` 會改哪些檔，會不會碰到 archived、external 與 PDF。
- ⬜ 哪些 script 與 hook 檢查或依賴換行，例如 `commit_own.py`、`depends_on.py`、`check_rsdc.py`、`reformat_md.py`。

### 收集的資料

—

### 要問使用者的問題

- ⬜ archived 與 external 裡的 CRLF 檔要不要一起改。
- ⬜ `.cmd`、`.bat` 與 `.ps1` 要留 CRLF 嗎。
- ⬜ script 寫 LF 要怎麼做：每個 script 給 `newline='\n'`，還是共用一個寫檔函式。
- ⬜ 要不要加一條 hook 規則，擋下 commit 進來的 CRLF 檔。
- ⬜ 有了 `.gitattributes`，install-gestalt 的 `core.autocrlf=false` 還要不要留。

### 使用者的回答

—

## 4. 要做的

- ⬜ Step 1 - 收集資料，問完「要問使用者的問題」，再寫之後的 step。

## 5. 驗證

- `git ls-files --eol` 裡，在用的文字檔都是 `i/lf`，例外只有使用者決定留 CRLF 的檔。
- 在 Windows 上跑改過的 script，寫出的檔是 LF。
- 每個改到的 skill，`run_skill_checks.py` 0 failure。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-30

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 開 task

- 使用者看了 Spike 261130.1 的結果，要開一個 task 統一換行。
