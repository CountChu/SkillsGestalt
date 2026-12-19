# Task 251 - git 不追蹤 Structurizr local 寫的 workspace.json

**Status**：
- 完成——`.gitignore` 加上 `**/c4/workspace.json`，git 不再追蹤 4 個 workspace.json，檔留在磁碟上；CHANGES.md 加一項給 Forge。

**Goal**：
- Structurizr local 在 C4 Dir 寫的 `workspace.json` 都不放進 git，和 `.structurizr/` 一樣。
  - 已經在 git 裡的 4 個移出 git，檔留在磁碟上。

**Raised**：
- 2026-12-19，pull-gestalt 前清工作目錄，發現 C4 Dir 的 workspace.json 有的在 git、有的不在

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 126]] - 建立 c4 skill：讀 RSDC 畫出 C4 model，用 Structurizr 看圖 | 它的 CHANGES.md 條目說 `workspace.json` 是使用者調的版面，可以 commit；本 task 改了這個決定。 |
| [[Task 247]] - 封存 compile-skill 與 gen-rsdc-skill，取消 Task 72 | 本 task 之前，8fbd07e0 以它的名義 commit 了封存 skill 的兩個 workspace.json，本 task 又把它們移出 git。 |

## 1. 背景

- c4 skill 的產出是 `workspace.dsl` 與 `views/*.mmd`；RSDC 以 `embed_views.py` 嵌入的是 `views/*.mmd`。
- Structurizr local 開圖時，在 C4 Dir 寫 `workspace.json` 與 `.structurizr/`；`workspace.json` 多出的只有使用者在畫面上拖過的版面，c4 skill 不讀它。
- `.gitignore` 已經忽略 `.structurizr/`，但 `workspace.json` 有 4 個在 git 裡（apps/AppDock、apps/DodoCtl、封存的 compile-skill 與 imp-home），2 個不在（asd-ste、experiment/TaskBoard1621）。

### 白話說明

Structurizr 開圖時會在 C4 目錄留下一個記版面的檔，以前有的 commit、有的沒有。
它能從 `workspace.dsl` 重新產生，RSDC 也不用它，所以統一不放進 git。
一句話：C4 目錄的 `workspace.json` 一律交給 `.gitignore`。

## 2. 結論

- `.gitignore` 以 `**/c4/workspace.json` 忽略每個 C4 Dir 的 `workspace.json`；`.obsidian/workspace.json` 仍由它自己的那一行忽略。
- 4 個已追蹤的 `workspace.json` 移出 git，檔留在磁碟上；`views/*.mmd` 仍在 git 裡。
- 使用者在 Structurizr local 拖過的版面不再備份，這是使用者接受的代價。
- c4 skill 不改：忽略是 repo 的設定，不是 skill 的規則。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 哪些 `workspace.json` 在 git 裡，c4 skill 與 embed_views.py 讀不讀它。

### 收集的資料

- c4 的 Step 5 以 `structurizr export -format mermaid` 從 DSL 匯出 view，不看 `workspace.json`；`open_viewer.py` 說 Structurizr local 把手動版面存進它。
- CHANGES.md 的舊條目說它可以 commit，`.structurizr/` 放進 `.gitignore`。
- InvestFeed 與 InvestForge 的 `.gitignore` 只忽略 `.structurizr/`。

### 要問使用者的問題

- ✅ 是否改掉「可以 commit」的舊決定；規則怎麼寫；已追蹤的怎麼辦；註解放哪裡。
- ✅ c4 的文件要不要跟著改；CHANGES.md 要不要加一項；commit 的前綴；分幾個 commit。

### 使用者的回答

- 要改，版面不備份；規則寫 `**/c4/workspace.json`；已追蹤的 `git rm --cached`。
- 註解和 `.structurizr/` 合成一個；c4 不改；CHANGES.md 加一項，寫成 Forge 可以做的事；開本 task，一個 commit。

## 4. 要做的

- ✅ Step 1 - `.gitignore` 加規則，4 個 workspace.json 移出 git，CHANGES.md 加一項。

## 5. 驗證

- ✅ `git check-ignore -v` 對 asd-ste 與 TaskBoard1621 的 `workspace.json` 指到新規則，對 `.obsidian/workspace.json` 仍指到原來那一行。
- ✅ 移出 git 的 4 個檔仍在磁碟上，`git status` 不再列出任何 `workspace.json`。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- `.gitignore` 的規則與移出 git 的檔：都在 commit 裡。

## 7. 日誌

### 2026-12-19

#### 當天摘要

- 建立並完成
  - pull-gestalt 前清工作目錄時，發現 C4 Dir 的 `workspace.json` 有的在 git、有的不在。
  - 問了兩輪 8 題，都選建議：改掉「可以 commit」的舊決定，`.gitignore` 加 `**/c4/workspace.json`，4 個已追蹤的移出 git。
  - 號碼用 251，所以下次 pull-gestalt 拿進快照時，m1 的 Task 233 到 235 改成 252 到 254。

#### 當天成果

- 狀態：完成——`.gitignore` 加上 `**/c4/workspace.json`，git 不再追蹤 4 個 workspace.json，檔留在磁碟上；CHANGES.md 加一項給 Forge。
