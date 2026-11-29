# Task 164 - 用 setup_forge.py 建立 Forge

**Status**：
- 完成——`setup_forge.py`、`templates/forge/`、改過的 forge-setup.md 與中文版、CHANGES.md 都已 commit；LineForge 用它補成 Forge。

**Goal**：
- 一支 `setup_forge.py <Forge 的根目錄>`，做 forge-setup.md 裡固定的那幾步：
  - 建目錄、`git init`、複製 `config-forge-tmp.yaml`（forge-setup.md 的第 1、2 步）。
  - 建 `.obsidian/`，整個 Forge 是一個 Obsidian vault，設定和 LineForge 一樣；SkillsGestalt 放一份 `.obsidian` 的 template，含設定檔與 GitHub Theme，不再從 InvestForge 複製。
  - 建 `.vscode/settings.json` 與 `<Forge>.code-workspace`，和 LineForge 一樣。
  - 建 `.venv`、裝套件、跑 `gen_config.py`（第 3、5 步）。
  - 寫 `tasks/Task 1.md` 與兩張摘要表的空殼（第 6、7 步）。
  - 已經存在的檔一律不覆蓋，列出跳過的；所以舊 workspace 轉成 Forge 也能用。
- forge-setup.md 與它的 twin 改成先跑 script，再做 script 做不到的那幾步：寫 `AGENTS.shared.md`、搬舊 workspace 的規則、合併重複的 chore、commit。
- CHANGES.md 加一筆，讓各 Forge 在 follow-gestalt 時補上。
- 第一個用它的是 LineForge：把它補成正式的 Forge。

**Raised**：
- 2026-11-21，[[Task 160]] 為 LineForge 從 InvestForge 複製了 `.obsidian` 與 GitHub Theme；使用者要每次建立 Forge 時都這樣做。
  - 同一天，討論之後不建 chore 也不建 skill：建立 Forge 對每個 Forge 只做一次，不是 chore；次數少，大多是固定的動作，適合寫成 script。
    範圍擴大成用 script 建立 Forge。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 160]] - 設計每天整理 LINE 聊天記錄的流程 | 它為 LineForge 建了 `.obsidian`、VS Code 的設定與 `.venv`，設定照它；LineForge 也是第一個用 script 補成 Forge 的。 |
| [[Task 158]] - 盤點規則，評估改成 deterministic check 與省 token | 同樣的思路：把 AI 照文件做的固定動作改成程式。 |

## 1. 背景

- InvestForge 的根目錄有 `.obsidian/`，整個 InvestForge 是一個 vault。
- LineForge 的 `.obsidian/` 從 InvestForge 複製這些：
  - `appearance.json`：`cssTheme` 是 GitHub Theme，`showRibbon` 是 true。
  - `app.json`：`readableLineLength` 是 false，`showLineNumber` 是 true。
  - `core-plugins.json`：核心外掛的開關。
  - `community-plugins.json` 與 `plugins/unhide/`：社群外掛 unhide，在 Obsidian 裡顯示隱藏檔，但不顯示 `.git` 與 `.venv`。
  - `themes/GitHub Theme/`：`theme.css` 與 `manifest.json`。
- `workspace.json` 記的是視窗的狀態，不複製；Obsidian 第一次打開時自己建。
- 建 Forge 的做法在 `skill-groups/common/references/forge-setup.md`，不是 chore：
  - 「Make a Forge」一節有 8 步：建 git repo、寫 `config.shared.yaml` 與 `config.local.yaml`、建 `.venv`、寫 `AGENTS.shared.md`、跑 `gen_config.py`、寫 Task 1 與 task-summary、寫 chore-summary、commit。
  - 「Change an Older Workspace」一節寫舊 workspace 怎麼轉成 Forge。
  - 兩節都沒有 `.obsidian`，也沒有 VS Code 的設定。
- LineForge 的 VS Code 設定：`LineForge.code-workspace` 打開 Forge 與 SkillsGestalt，`.vscode/settings.json` 讓 Python 用 `.venv`。
- LineForge 現在只有目錄、手寫的 `config.yaml`、`.obsidian`、VS Code 的設定與 `.venv`，沒有 git、`config.shared.yaml`、`AGENTS.md` 與 `tasks/`。

## 2. 結論

- 建立 Forge 不做成 chore 或 skill，而是 `setup_forge.py`：它做 forge-setup.md 裡固定的 step，`AGENTS.shared.md` 與 commit 仍由人或 AI 做。
- Forge 的根目錄是 Obsidian vault，`.obsidian` 進 git（不含 `workspace.json`）；VS Code 的檔不進 git。
- script 不覆蓋已有的檔，所以舊 workspace 與已有的 Forge 也能用它補齊，用 `--check` 先看缺什麼。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 其他 vault 的 `.obsidian` 與 LineForge 的差別：SkillsGestalt、InvestForge 與 iCloud 裡的各個 LlmWiki。
- ✅ GitHub Theme 與 unhide 的授權，確認可以把它們的檔放進 SkillsGestalt 的 repo 並發佈。
- ✅ template 放在 `skill-groups/common/templates/` 的哪裡，以及它的檔名要不要照 `-tmp` 的規則。
- ✅ 既有的 script 裡有沒有可以放這個功能的，例如 `gen_config.py`。
- ✅ forge-setup.md 每一步的檢查，哪些可以由 script 做完之後自己檢查。
- ✅ LineForge 手寫的 `config.yaml` 要怎麼併進 `config.shared.yaml` 與 `config.local.yaml`。

### 收集的資料

**表 1：各 vault 的 `.obsidian`**

| Vault | 與 LineForge 一開始複製的設定相比 | 進 git 嗎 |
| --- | --- | --- |
| InvestForge | `app.json`、`appearance.json`、`core-plugins.json`、`community-plugins.json` 都一樣；外掛 unhide | 不進：`.gitignore` 有 `.obsidian/` |
| SkillsGestalt | 同上，`app.json` 只差 key 的順序；外掛 unhide | 不進：`.gitignore` 有 `.obsidian/`；`.vscode/` 與 `*.code-workspace` 也不進 |
| LineForge（現在） | `app.json` 後來改成 `readableLineLength: true`，加了 `attachmentFolderPath: wiki/attachments` | 進：`.gitignore` 只排除 `.obsidian/workspace.json` |
| iCloud 的 SkillsLlmWiki、InvLlmWiki、AccLlmWiki | 主題、外掛都不同；後兩個用 recently-added-files | 各自的 vault，不是 Forge |

**表 2：主題與外掛的授權**

| 項目 | 版本 | 作者 | 授權 | 大小 |
| --- | --- | --- | --- | --- |
| GitHub Theme | 1.1.7 | krios2146 | MIT | 44 KB |
| unhide | 3.1.0 | polyipseity | AGPL-3.0 | 572 KB（`main.js` 是打包後的檔） |

- MIT 只要附上授權文字，就可以放進 repo 並發佈。
- AGPL-3.0 也允許散布，但要附上授權全文，並讓人拿得到原始碼；不改它的話，附上授權與原始碼的連結就可以。

**其他**

- template 的位置：`skill-groups/common/templates/` 現在只有單一的 `-tmp` 檔；`.obsidian` 是一個資料夾，放成 `templates/forge/` 之類的子資料夾比較合適。
  SkillsGestalt 的 `.gitignore` 排除 `.obsidian/`，所以 template 裡的資料夾不能叫 `.obsidian`。
- forge-setup.md 的 Task 1、task-summary 與 chore-summary 三段文字現在寫在文件裡；script 要寫它們，就要搬成 template 檔，文件改成連過去，才不會有兩份。
- 既有的 script 沒有適合放這個功能的：`gen_config.py` 只產生 `config.yaml`、`AGENTS.md` 與 `CLAUDE.md`，`setup_forge.py` 可以在最後呼叫它。
- script 能自己做完的檢查：第 1 步的 `git status`、第 2 步的三個值、第 3 步的 `import yaml, pypdf`、第 5 步的 `gen_config.py --check`、第 6、7 步的 `check_tasks.py` 與 `check_chores.py`；第 4 步的 `AGENTS.shared.md` 與第 8 步的 commit 要人或 AI 做。
- LineForge 的現況：
  - 另一個 session 已經 `git init`，在 `m1` 上有 4 個 commit；`.obsidian/` 進了 git；仍在改 LineWiki 與 `wiki/kept/`。
  - 沒有 `config.shared.yaml`、`config.local.yaml`、`AGENTS.md`、`.claude/settings.json`、`tasks/` 與 `dashboard/`。
  - 手寫的 `config.yaml` 有 LineWiki 的值：`backupFile`、`workDir`、`wikiDir`、`keptDir`、`attachmentsDir`、`groups`、`host`、`port`。
  - 它的 `wikiDir` 是 `wiki`，指筆記的資料夾；Forge 的 `wikiDir` 是 skill 寫報告的 vault，兩者意思不同。

### 要問使用者的問題

- ✅ script 要不要有 `--check`，只列出缺什麼、不建任何東西。
- ✅ template 要跟 InvestForge 或 LineForge 的哪一份保持一致，之後誰改了設定要怎麼同步。

### 使用者的回答

- 標題：「建立 Forge 時一併建立 .obsidian」。
- 要做的：SkillsGestalt 放一份 template、寫一個複製的 script、CHANGES.md 加一筆。
- 設定和 LineForge 一樣：`app.json`、`appearance.json`、`core-plugins.json`、unhide、GitHub Theme；不含 `workspace.json`。
- 摘要表放在新的子表「Forge 的建置」。
- 先只建立 task，之後再進行。
- 擴大範圍時又問了 5 個問題：
  - 標題改成「用 setup_forge.py 建立 Forge」。
  - script 做：建目錄、`git init`、複製 config 的 template；`.obsidian`、`.vscode` 與 `.code-workspace`；`.venv`、套件與 `gen_config.py`；Task 1 與兩張摘要表的空殼。
    `AGENTS.shared.md` 與 commit 仍由人或 AI 做。
  - 檔已經存在時一律不覆蓋，列出跳過的。
  - 第一個用它的是 LineForge。
  - forge-setup.md 與 twin 改成先跑 script，再做剩下的；保留每一步的檢查，標出哪些由 script 做；STE 與 twin 一起改。
- 收集資料之後又問了 8 個問題：
  - GitHub Theme（MIT）與 unhide（AGPL-3.0）都放進 template，各附授權全文與原始碼的來源，不改它們。
  - Forge 的 `.obsidian/` 進 git，只排除 `workspace.json`。
  - `.vscode/settings.json` 與 `<Forge>.code-workspace` 不進 git。
  - Task 1、task-summary 與 chore-summary 三段文字搬成 template 檔，forge-setup.md 改成連過去。
  - `app.json` 用 InvestForge 的：`readableLineLength` 是 false，`showLineNumber` 是 true。
  - script 有 `--check`：什麼都不建，只列出缺什麼、哪些檢查沒過。
  - script 的值用參數給，有預設值：`--work-branch` 預設是 SkillsGestalt 的 `workBranch`，`--wiki-dir` 預設是 Forge 的根目錄；`gestaltRoot` 由 script 的位置推出。
  - LineForge：LineWiki 的值搬進 `config.shared.yaml`，加上 `config-forge-tmp.yaml` 的值；Forge 的 `wikiDir` 是 LineForge 的根目錄，LineWiki 的 `wikiDir` 改名成 `notesDir`，`kernel.py` 跟著改。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完使用者的問題，再把這裡寫成具體的做法。
- ✅ Step 2 - 在 `skill-groups/common/templates/forge/` 放 template：
  - `obsidian/`：設定檔、`themes/GitHub Theme/` 與 `plugins/unhide/`，各附 LICENSE 與來源。
  - Task 1、task-summary、chore-summary、`.gitignore` 的行、`.claude/settings.json`、`.vscode/settings.json` 與 `.code-workspace`。
- ✅ Step 3 - 寫 `skill-groups/common/scripts/setup_forge.py`，有 `--check`、`--work-branch`、`--wiki-dir`；已存在的檔不覆蓋，列出跳過的；最後跑各步的檢查。
- ✅ Step 4 - 在 scratchpad 的空資料夾試：第一次建好、檢查都過；第二次什麼都不改。
- ✅ Step 5 - forge-setup.md 改成先跑 script，三段文字改成連到 template；STE 檢查、twin 用 chinese skill 改、parity 檢查。
- ✅ Step 6 - CHANGES.md 加一筆。
- ✅ Step 7 - LineForge：確認改 LineWiki 的另一個 session 停下來之後，跑 script，併 `config.yaml`，`wikiDir` 改名 `notesDir`，在 LineForge 的 repo commit。

## 5. 驗證

- 在 scratchpad 的空資料夾跑 script，forge-setup.md 每一步的檢查都過；`gen_config.py`、`check_tasks.py` 與 `check_chores.py` 都是 PASS。
- 再跑一次，什麼都不改，只列出跳過的檔。
- `.obsidian/` 和 LineForge 的比較，除了 `workspace.json` 都一樣；Obsidian 打開那個資料夾，佈景主題是 GitHub Theme，unhide 可以啟用。
- 在 LineForge 跑，它原有的檔都沒有被覆蓋，補成正式的 Forge。
- forge-setup.md 的 STE 檢查與 twin 的 parity 檢查都過。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-21

#### 當天摘要

- 建立 task：
  - 使用者要每次建立 Forge 時都建 `.obsidian`，設定和 LineForge 一樣；問了 5 個問題。
- 擴大成用 script 建立 Forge：
  - 建立 Forge 的做法在 forge-setup.md，沒有 chore；討論之後不建 chore 也不建 skill，改寫成 script。
  - 又問了 5 個問題，標題、Goal、背景、規劃與驗證跟著改。
- 收集資料：
  - 比較了各 vault 的 `.obsidian`，查了 GitHub Theme（MIT）與 unhide（AGPL-3.0）的授權，讀了 forge-setup.md、`config-forge-tmp.yaml` 與 `gen_config.py`。
  - LineForge 已由另一個 session 建了 git，`.obsidian/` 進了 git。

#### 當天成果

- 狀態：進行中——資料收集完，等使用者回答問題。
- Task 164，標題「用 setup_forge.py 建立 Forge」，在摘要表的新子表 2.9「Forge 的建置」。
- 「收集的資料」有表 1（各 vault 的 `.obsidian`）與表 2（主題與外掛的授權）。

### 2026-11-22

#### 當天摘要

- 問使用者的問題：
  - 問了 8 個問題：主題與外掛都放進 template 並附授權、`.obsidian` 進 git、VS Code 的檔不進 git、三段文字搬成 template、`app.json` 用 InvestForge 的、有 `--check`、值用參數給、LineForge 的 config 怎麼併。
- template 與 script：
  - `templates/forge/` 放 `.obsidian`（GitHub Theme 與 Unhide 各附 LICENSE）、Task 1、兩張摘要表、`.gitignore` 的行、Claude 與 VS Code 的設定，與說明來源的 `README.md`。
  - `setup_forge.py` 做第 1 到 8 步、不覆蓋已有的檔，最後跑 11 項檢查；舊 workspace 有自己的 `config.yaml` 時不寫 config。
  - 在 scratchpad 試：新的 Forge 11 項都 PASS，再跑一次什麼都不改。
- forge-setup.md 與 CHANGES.md：
  - 「Make a Forge」改成先跑 script，多了第 8 步 Obsidian 與 VS Code，commit 改成第 9 步；STE 是 PASS。
  - 中文版照 chinese run 261122.1 只翻改過的行，parity 與 `--verify` 都是 0 failure；CHANGES.md 加一筆。
- LineForge：
  - `config.yaml` 改成 `config.shared.yaml` 並加上 Forge 的值，LineWiki 的 `wikiDir` 改名 `notesDir`，`kernel.py` 讀得懂產生的 `config.yaml`。
  - 試的時候發現 script 連註解裡的 `{WORK_BRANCH}` 也換掉，改成只換不是註解的行。
  - `setup_forge.py` 只補缺的，11 項都 PASS；LineForge 的 repo commit `b9432d3` 與 `c8db9e5`。

#### 當天成果

- 狀態：完成——`setup_forge.py`、`templates/forge/`、改過的 forge-setup.md 與中文版、CHANGES.md 都已 commit；LineForge 用它補成 Forge。
- 新檔：`skill-groups/common/scripts/setup_forge.py`、`skill-groups/common/templates/forge/`。
- 改過：`forge-setup.md`、`forge-setup-tw.md`、`CHANGES.md`。
- LineForge 是 Forge：有 `AGENTS.md`、`config.shared.yaml`、`tasks/` 與 `dashboard/`，它的 Task 1 已完成。

### 2026-11-27

#### 當天摘要

- Related 的標題
  - [[Task 158]] 改了標題，Related 的那一列跟著改。

#### 當天成果

- 狀態：完成——`setup_forge.py`、`templates/forge/`、改過的 forge-setup.md 與中文版、CHANGES.md 都已 commit；LineForge 用它補成 Forge。
- Related 的 Task 158 是新標題。
