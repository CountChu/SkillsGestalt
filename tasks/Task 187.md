# Task 187 - 統一 workspace 的換行：存檔與 script 寫檔都用 LF

**Status**：
- 完成——git 裡的文字檔都是 LF，只有批次檔與 external 照原樣；27 個 script 寫檔給 `newline='\n'`，lint 的規則 16 檢查 skill 的 script；Forge 由 `setup_forge.py` 拿到同樣的 `.gitattributes`；Windows 的驗證另開 [[Task 196]]。

**Goal**：
- 讓 workspace 的文字檔在 git 裡與工作區都用 LF，Windows 的批次檔例外。
  - 加一份 `.gitattributes`，讓 git 存檔時統一換行；`.cmd`、`.bat`、`.ps1` 與 `skill-groups/external/` 的檔在 git 裡與工作區都照原樣。
  - 在用的 CRLF 檔與 archived 的 CRLF 檔改成 LF，以前 task 刻意保留 CRLF 的檔也一樣。
  - script 寫檔時一律寫 LF，在 Windows 上也一樣；測試 script 不改。
  - Forge 也有同樣的 `.gitattributes`。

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
這個 task 已經完成：repository 加了 `.gitattributes`（告訴 git 存檔時用哪種換行的設定檔），18 個檔改成 LF，內容不變。
27 個 script 寫檔時都指定 LF，檢查 skill 的程式也會提醒漏掉的地方；Forge 建立時也拿到同樣的設定檔。
只有 Windows 的批次檔與外來的 skill 照原樣；在 Windows 電腦上的實際驗證，另開 Task 196 去做。
一句話：repository 與 Forge 的換行都統一成 LF 了，只剩在 Windows 上實際驗證一次。

## 2. 結論

- 做了什麼：
  - 根目錄有 `.gitattributes`：`* text=auto eol=lf`，`.cmd`、`.bat`、`.ps1` 與 `skill-groups/external/**` 是 `-text`；18 個檔從 CRLF 改成 LF，內容不變。
  - hook 拿掉規則 9，9 留空號。
  - 27 個 script 的 39 處寫檔給 `newline='\n'`；`skill-writing.md` 有這條規則，lint_skill.py 的規則 16 對 skill 的 script 給 WARN。
  - Forge 由 `templates/forge/gitattributes-tmp` 與 `setup_forge.py` 拿到同樣的 `.gitattributes`；`CHANGES.md` 告訴既有的 Forge 怎麼補與轉換。
  - install-gestalt 與 install-forge 的 template 說明 `core.autocrlf=false` 為什麼留著，驗證多一項 `git check-attr`。
- 怎麼驗證的：
  - `git ls-files --eol` 只剩 3 個 CRLF 檔，都是 `-text`；沒有 `i/lf` 而 `w/crlf` 的檔。
  - 64 個不是測試的 script 沒有缺 `newline=` 的寫檔；lint 的規則 16 對每個 skill 都是 PASS。
  - common 的 20 個 skill，`run_skill_checks.py` 都沒有 FAIL；改到的 script 的測試、`test_hooks.py`、`test_lint_skill.py` 與 `test_setup_forge.py` 都通過，新的 case 有突變測試。
- 沒做的：
  - 沒有在 Windows 上驗證 script 寫出 LF；使用者選擇現在結案，另開 [[Task 196]]。
  - 既有的 Forge 還沒加 `.gitattributes`，由各 Forge 照 `CHANGES.md` 的條目，在 follow-gestalt 做。
  - hook 的規則 12 對沒有 `README.md` 的外來 skill 給 FAIL；本 task 讓 external 照原樣避開它，沒有改規則。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 每個 clone 是哪種作業系統，Windows 的 clone 現在工作區裡有沒有 CRLF 的檔。
- ✅ 56 個寫檔的 Python script 各寫什麼檔，有沒有共用的寫檔函式可以一起改。
- ✅ 加 `.gitattributes` 之後，`git add --renormalize .` 會改哪些檔，會不會碰到 archived、external 與 PDF。
- ✅ 哪些 script 與 hook 檢查或依賴換行，例如 `commit_own.py`、`depends_on.py`、`check_rsdc.py`、`reformat_md.py`。

### 收集的資料

- 三個 clone：`m1` 在 Mac，`countdell` 與 `devbox` 在 Windows。
  - `devbox` 的 Git 在全系統設 `core.autocrlf=true`，這個 clone 自己設 `false`（[[Task 105]]）。
  - `countdell` 在 2026-11-13 沒有設 `core.autocrlf`，`git ls-files --eol` 是 `i/lf w/lf`。
  - 兩台 Windows 的工作區從 `m1` 看不到，要在那兩台跑 `git ls-files --eol`；`m1` 沒有 `i/lf` 而 `w/crlf` 的檔。
- 寫檔的 Python 檔有 57 個，30 個不是測試，27 個是測試；Spike 261130.1 的 56 個是另一種數法。
  - 30 個裡只有 `update_dashboard.py`、`code_hashes.py` 與 `lifecycle.py` 給了 `newline='\n'`，要改的是 27 個。
  - 沒有共用的寫檔函式，每個 script 自己呼叫 `write_text()` 或 `open(..., 'w')`。
  - `.venv` 是 Python 3.10，`write_text()` 可以給 `newline=`。
  - imp-home 的 `setup_target.py` 刻意以 CRLF 寫出 `start.cmd`，不改。
- 在暫存的 clone 試加 `.gitattributes`，再跑 `git add --renormalize .`，表 1 是兩種寫法的結果。
  - 兩種都只改換行：`git diff --cached --ignore-cr-at-eol` 只有 `.gitattributes` 一個檔。
  - PDF 被認成二進位，沒有改；repository 裡沒有圖片或壓縮檔。
- 讀檔時把 CRLF 當 LF 的有 10 個，例如 `depends_on.py`、`gen_config.py`、`check_ste.py`，改成 LF 不影響它們，`depends_on.py check` 也不會因此報 CHANGED。
- 刻意保留 CRLF 的有 4 處，表 2 是它們。

**表 1：試加 `.gitattributes` 後改變的檔**

| 寫法 | 在用的檔 | archived | external | 批次檔 |
| --- | --- | --- | --- | --- |
| `* text=auto eol=lf`，批次檔 `eol=crlf` | 5 | 15 | 1 | git 裡 LF，工作區 CRLF |
| `* text=auto eol=lf`，批次檔 `-text` | 4 | 14 | 1 | git 裡與工作區都 CRLF，不改 |

**表 2：刻意保留 CRLF 的程式**

| 程式 | 做什麼 | 改成 LF 之後 |
| --- | --- | --- |
| hook 的規則 9 | 檔案從 CRLF 變成 LF 時給 WARN | 轉換的那次 commit 收到 WARN；之後只有批次檔是 CRLF |
| `commit_own.py --edits` | HEAD 是 CRLF 時，以 CRLF 寫回 | 對 LF 的檔不起作用 |
| `reformat_md.py` | 原檔是 CRLF 時，以 CRLF 寫回 | 對 LF 的檔不起作用 |
| `check_rsdc.py` 的規則 6 | 英文版與 twin 換行不同時給 WARN | 兩邊都是 LF，不會報 |

### 要問使用者的問題

- ✅ archived 與 external 裡的 CRLF 檔要不要一起改。
- ✅ `.cmd`、`.bat` 與 `.ps1` 要留 CRLF 嗎。
- ✅ script 寫 LF 要怎麼做：每個 script 給 `newline='\n'`，還是共用一個寫檔函式。
- ✅ 測試 script 要不要一起改。
- ✅ 要不要加一條 hook 規則，擋下 commit 進來的 CRLF 檔。
- ✅ 有了 `.gitattributes`，install-gestalt 的 `core.autocrlf=false` 還要不要留。
- ✅ 刻意保留 CRLF 的程式碼要不要拿掉。
- ✅ Forge 要不要也有 `.gitattributes`。

### 使用者的回答

- archived 與 external 的 CRLF 檔一起改成 LF。
  - Step 3 改了這一項：external 照原樣，見 2026-12-01 的 Step 3。
- `.cmd`、`.bat` 與 `.ps1` 在 git 裡與工作區都留 CRLF：`.gitattributes` 對它們寫 `-text`。
- 每個寫檔的呼叫加 `newline='\n'`，不做共用的函式；之後新寫的 script 由 `skill-writing.md` 的一條規則提醒。
- 測試 script 不改，它們只寫暫存的檔。
- 不加新的 hook 規則，拿掉規則 9：有了 `.gitattributes`，CRLF 進不了 git，轉換那次 commit 的 WARN 是刻意改換行的例外。
- install-gestalt 的 `core.autocrlf=false` 留著，第 3 步補一句原因。
- `commit_own.py`、`reformat_md.py` 與 `check_rsdc.py` 保留 CRLF 的程式碼不動，它們也處理 repository 外的檔。
- Forge 也加：`templates/forge/` 加一份 `.gitattributes` 的 template，`setup_forge.py` 照它寫，`CHANGES.md` 請既有的 Forge 加上並 renormalize。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」，再寫之後的 step。
- ✅ Step 2 - 拿掉 hook 的規則 9：`hooks.py`、`hooks.md` 與 twin、`test_hooks.py`，`CHANGES.md` 加一筆。
- ✅ Step 3 - 根目錄加 `.gitattributes`（`* text=auto eol=lf`，`*.cmd`、`*.bat`、`*.ps1` 與 `skill-groups/external/**` 是 `-text`），18 個檔改成 LF，單獨 commit。
- ✅ Step 4 - 27 個寫檔的 script 加 `newline='\n'`，跑它們的測試；`skill-writing.md` 與 twin 加一條規則：script 寫文字檔時給 `newline='\n'`。
- ✅ Step 5 - Forge：`templates/forge/` 加 `.gitattributes` 的 template，`setup_forge.py` 照 `.gitignore` 的做法寫進 Forge，加測試；`CHANGES.md` 請既有的 Forge 加上並跑 `git add --renormalize .`。
- ✅ Step 6 - install-gestalt 的第 3 步補一句：有了 `.gitattributes`，`core.autocrlf=false` 仍保護還沒拿到它的舊快照。
- ✅ Step 7 - 驗證，包括在一台 Windows 的 clone 跑改過的 script。

## 5. 驗證

- `git ls-files --eol` 裡，文字檔都是 `i/lf`，例外只有 `.cmd`、`.bat`、`.ps1` 與 `skill-groups/external/` 的檔。
- 在 Windows 上跑改過的 script，寫出的檔是 LF：沒有做，另開 [[Task 196]]。
- 每個改到的 skill，`run_skill_checks.py` 0 failure。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

- `commit_own.py` 以 `git hash-object --stdin` 存 blob，不套用 `.gitattributes`，所以 `git add --renormalize` 的效果要先在工作區轉換檔案，再 commit；可以併進說明 commit_own.py 的 topic。
- hook 的規則 12 只要 skill 的目錄裡有檔改動，就對那個 skill 跑 `run_skill_checks.py`；沒有 `README.md` 的外來 skill 會因此 FAIL，可以併進說明 hook 規則的 topic。

### 不算知識

- 沒有 `newline=` 時，Python 寫出這台電腦的換行，這是 Python 的一般知識。

## 7. 日誌

### 2026-11-30

#### 當天摘要

- 開 task
  - 使用者看了 Spike 261130.1 的結果，要開一個 task 統一換行。
  - 先以 Task 186 開出（`07cf9a73`）；別的 clone 已用了 185，原本的 Task 185 改成 186，本 task 改號成 187（`6c5be076`）。
- 白話說明
  - [[Task 188]] 在 `1. 背景` 最後加上 `### 白話說明`，由 `countdell` 的快照 `287419e` 帶進來。

#### 當天成果

- 狀態：尚未開始——Spike 261130.1 查完現況，還沒收集資料、也還沒問使用者。
- task 有了 Goal、4 項要收集的資料與 5 個要問使用者的問題；摘要表的表 2.4 與表 3 有它。
- 兩個 commit 已發佈在快照 `f8cab8e`。

### 2026-12-01

#### 當天摘要

- Step 1 收集資料與問題
  - 查了三個 clone、57 個寫檔的 Python 檔與依賴換行的程式，在暫存的 clone 試加 `.gitattributes` 兩次，結果在「收集的資料」的表 1 與表 2。
  - 使用者分兩輪答了 8 題，寫成 Step 2 到 Step 7。
- Step 2 拿掉 hook 的規則 9
  - `hooks.py`、`hooks.md` 與中文版、`test_hooks.py` 拿掉規則 9，9 留空號；`test_hooks.py` 的 63 個 case 都通過，中文版走 chinese run 261201.5。
  - `CHANGES.md` 的條目被另一個 session 的 `b23adb4a` 一起 commit。
- Step 3 加 `.gitattributes`
  - `commit_own.py` 不套用 `.gitattributes`，所以在工作區把 CRLF 換成 LF 再 commit，每個 blob 都和 git 套用它時相同。
  - 第一次 commit 被 hook 的規則 12 擋下，因為外來的 playwright-cli 沒有 `README.md`；使用者選擇 external 照原樣，改成 18 個檔。
  - Task 98、165.2 與 105 的日誌各加一天。
- Step 4 script 寫檔給 `newline='\n'`
  - 以 `ast` 找出 27 個 script 的 39 處並改好，20 個測試都通過。
  - lint_skill.py 加規則 16，`skill-writing.md` 加一條，中文版走 chinese run 261201.6 與 261201.7。
- Step 5 到 Step 7
  - `setup_forge.py` 以 `gitattributes-tmp` 給 Forge 同樣的 `.gitattributes`，加 `test_setup_forge.py`；forge-setup.md 的中文版走 chinese run 261201.8。
  - install-gestalt 與 install-forge 的 template 補一句，說明 `core.autocrlf=false` 為什麼留著。
  - 在 Mac 驗證都通過；使用者選擇現在結案，Windows 的驗證另開 [[Task 196]]。

#### 當天成果

- 狀態：完成——git 裡的文字檔都是 LF，只有批次檔與 external 照原樣；27 個 script 寫檔給 `newline='\n'`，lint 的規則 16 檢查 skill 的 script；Forge 由 `setup_forge.py` 拿到同樣的 `.gitattributes`；Windows 的驗證另開 [[Task 196]]。
- commit：`4e5cd12f`（Step 1）、`c44aa70d`（Step 2）、`49b7ed58`（Step 3）、`766f6a5a`（Step 4）、`abc27731`（Step 5）、`4ad86f03`（Step 6），以及結案的 commit。
- 這些 commit 只在本機的 `m1`，還沒發佈。
- `CHANGES.md` 在 2026-12-01 有三筆：拿掉規則 9、script 寫檔給 `newline='\n'`、Forge 的 `.gitattributes`。
