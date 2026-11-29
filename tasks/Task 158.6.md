# Task 158.6 - git hook：commit 的開頭、只 commit 自己的 hunk 與 pre-commit 檢查

**Status**：
- 完成——2026-11-27 git hook 裝上，`commit_own.py` 與兩份 rule doc 寫好，rule doc 的 26 個例子都通過；Forge 照 `CHANGES.md` 自己裝。

**Goal**：
- 用 git 的 commit-msg 與 pre-commit hook 擋 commit 的錯：沒有 `task N: ` 或 `chore <name>: ` 開頭、含 `Co-Authored-By`、在 `main` 上 commit、index 有別人的檔；寫 `commit_own.py` 做 blob staging。
  - commit-msg hook 也呼叫 [[Task 158.1]] 的 `check_change_tree.py`，檢查 README 的相依樹上一起要改的檔。
  - 每條規則的 md 縮成一行指向檢查；檢查擋下錯時，錯誤訊息寫出違反哪一條、在哪一行、怎麼改。

**Raised**：
- 2026-11-27，[[Task 158]] 盤點規則並排出優先順序之後，使用者選了這一項。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 158.1]] - check_change_tree.py 比對 README 的相依樹 | 它寫好的 `check_change_tree.py` 要由本 task 的 hook 呼叫。 |

## 1. 背景

- 這一項的規則與評估來自 [rule-inventory.md](../dashboard/rule-inventory.md) 的表 10；[[Task 158]] 的結論寫了怎麼排序。
- 共 18 條規則，找得到的犯錯共 16 次：

**表 1：要處理的規則**

| 規則在哪裡 | 規則 | 怎麼做 | 犯過幾次 |
| --- | --- | --- | --- |
| `AGENTS-tmp.md` L22 | 加或刪 skill 之後跑 `gen_config.py`，讓 Skills 表跟著更新 | git pre-commit hook：有 skills/*/SKILL.md 加入或刪除時跑 gen_config.py --check，表 stale 就擋 commit | 2 |
| `AGENTS-tmp.md` L98–101 | 在 `config.yaml` 的 `workBranch` 上工作 | git pre-commit hook：目前分支不是 config.yaml 的 workBranch 就擋 commit | 0 |
| `AGENTS-tmp.md` L103–104 | commit message 不放 `Co-Authored-By` | git commit-msg hook 擋含 Co-Authored-By 的訊息（Claude Code 以外的 agent 也擋得到） | 1 |
| `AGENTS.shared.md` L3–7 | 會影響 Forge 的 `common` 改動，要在 `CHANGES.md` 加一筆 | 在 publish_snapshot.py（或 pre-commit hook）加一項：common/ 有改動而 CHANGES.md 沒新條目就警告 | 0 |
| `AGENTS.shared.md` L21–22 | 不在本地 `main` 上 commit | git pre-commit hook：分支是 main 且不是 publish_snapshot.py 設的環境變數時擋 commit | 0 |
| `memory: blob-staging-keeps-line-endings.md` | 用 Python 組 blob 時用 bytes 保留 CRLF／LF；staging 後看 `git diff --cached --stat` | 把 blob staging 寫成共用 stage_blob.py（以 bytes 組 HEAD 加自己的列），並加 .gitattributes 或 pre-commit hook 擋整檔行尾變更 | 1 |
| `memory: no-co-authored-by.md` | commit message 不放 `Co-Authored-By` | 刪掉這份 memory，由 commit-msg hook 擋（見 a8） | 1 |
| `memory: task-commit-prefix.md` | commit 用 `task N: `／`task N.M: `／`chore N: ` 當 prefix | git commit-msg hook 擋不以 task N: ／task N.M: ／chore …: 等 prefix 開頭的訊息，memory 刪掉 | 1 |
| `memory: workspace-tasks-md.md` | 新 task 檔用 `cp -n` 放上去並先查最大號碼；index 有別的 session 的檔就等；比對 HEAD 加上自己的列組成的 blob | 寫 place_task.py（查最大號碼、cp -n、cmp）與 stage_blob.py，memory 縮成一行；`place_task.py` 移到 [[Task 158.4]]，本 task 只做 stage_blob 的部分（併進 `commit_own.py`） | 1 |
| `memory: write-tool-decodes-unicode-escapes.md` | 程式裡的 `\uXXXX` 用 Bash 加 Python 寫；寫完掃 Cf／Zl／Zp 字元 | 寫 scan_invisible.py（掃 Cf／Zl／Zp 與非 ASCII Zs），由 git pre-commit hook 對 staged 檔跑 | 1 |
| `task-rules.md` L328–330 | commit subject 用小寫 `task N: ` 或 `task N.M: ` 開頭 | git commit-msg hook 擋：staged 檔含 tasks/、dashboard/、rules 時 subject 必須以 `task N: `／`task N.M: `／`chore <name>: ` 開頭（N 要有 task 檔）。 | 4 |
| `task-rules.md` L331–345 | 只 commit 自己的 hunk；summary 與有 sub task 的 task 檔一律 stage HEAD 加自己行的 blob；HEAD 檢查與後續 step 用 `&&` 串成一個指令；commit 前確認 index 只有自己的 path | 寫 commit_own.py：檢查 index 為空、以 bytes 建 HEAD 加自己行的 blob、比對工作區只差別人的 row、再 commit；git pre-commit hook 擋 index 含未宣告的 path。 | 4 |
| `chore-rules.md` L143–145 | chore 執行的 commit 用 `chore <name>: `；建立或修改 chore 的 commit 用 `task N: ` | git commit-msg hook（同 b29）擋：chore 檔或 chore-summary 的 commit 必須以 `chore <name>: ` 或 `task N: ` 開頭。 | 0 |
| `chore-rules.md` L146–159 | 只 commit 自己的 hunk；`chore-summary.md` 一律 stage blob；`&&` 串 HEAD 檢查；commit 前確認 index | 與 b30 共用同一個 commit_own.py 與 pre-commit hook，chore-rules.md 只留一行指向 task-rules.md。 | 0 |
| `asd-ste/SKILL.md` L155–158 | 使用者核准 draft 之前，source file 是唯讀的；有缺陷只回報，只有 Step 7 用核准的 draft 取代它 | asd-ste 的 draft.py 在 Step 7 以外拒絕寫 source file；git pre-commit hook 擋未核准 draft 時 source file 的變更 | 0 |
| `asd-ste/SKILL.md` L168–169 | header quote 的日期與 fingerprint 不手寫，只能由 `depends_on.py record` 寫 | depends_on.py check 已抓不一致的 fingerprint；加進 pre-commit hook 讓手寫的 header quote 無法 commit | 0 |
| `chinese/SKILL.md` L82–87 | 只在 user 同意後 commit，只 commit 本 run 的檔案，不 push、不開 branch、不 amend；source 檔唯讀，發現缺陷只回報 | git pre-commit hook 擋 chinese run 之外的檔與 push／amend；同意與否留在 md 一行 | 0 |
| `gen-rsdc-app/SKILL.md` L125–129 | 每份文件成對，同一個 run 一起改；twin 由 chinese skill 寫，不手寫 | pair 只改一邊由 `check_change_tree.py` 的規則 1 檢查，不另寫；照 [[Task 158.1]] 的決定報 WARN，不擋 commit；twin 由 chinese 寫留在 md 一行 | 0 |

- 「怎麼做」是 [[Task 158]] Step 3 的評估，動手前要再確認。

## 2. 結論

- `skill-groups/common/hooks/` 的 `commit-msg` 與 `pre-commit` 在每個 commit 執行 [hooks.md](../skill-groups/common/hooks/hooks.md) 的 9 條規則；`gen_config.py` 設定 `core.hooksPath`，每個 clone 與 Forge 跑一次就裝好。
  - 擋下（FAIL）：開頭不是 task 或 chore、含 `Co-Authored-By`、不在 workBranch、`AGENTS.md` stale、看不見的字元，以及 `check_change_tree.py` 的 FAIL。
  - 只提醒（WARN）：改了 `common/` 沒寫 `CHANGES.md` 也沒寫 `No Forge change:`、header quote CHANGED、行尾改了，以及 `check_change_tree.py` 的 WARN。
- [commit_own.py](../skill-groups/common/scripts/commit_own.py) 只 commit 自己的改動，規則在 [commit_own.md](../skill-groups/common/scripts/commit_own.md)；[scan_invisible.py](../skill-groups/common/scripts/scan_invisible.py) 找看不見的字元。
- task-rules.md、chore-rules.md 與 `AGENTS-tmp.md` 的 commit 規則縮成一行指向它們；memory 刪 3 份、縮 2 份；`CHANGES.md` 告訴 Forge 怎麼裝。
- 驗證：
  - 在 clone 裡跑兩份 rule doc 的 26 個對錯例子，都得到 rule doc 寫的結果與訊息，見表 2。
  - 拿 m1 最近 300 個 commit 重跑：規則 1 會擋 31 個，其中 23 個是 `main` 的快照（`commit-tree` 做的，hook 不跑），8 個是工作 commit（6 個 `mods:`、1 個兩個 task、1 個 `AGENTS-tmp.md:`）；規則 2 的 11 個都是快照；沒有 commit 的 task 檔不存在。
    改到 `common/` 的 100 個 commit，58 個會出規則 3 的 WARN，之後由 `No Forge change:` 減少。
  - 裝上之後 m1 的 9 個 commit 都經過 hook，包括 [[Task 174]] 的 5 個。
- 沒有做的：表 1 的 asd-ste 與 chinese 兩列留在 md；`place_task.py` 移到 [[Task 158.4]]；先不加 Claude Code 的 hook。

**表 2：rule doc 的例子**

| rule doc | 規則 | 對的例子 | 錯的例子 |
| --- | --- | --- | --- |
| hooks.md | 1 開頭 | commit | 擋下：`mods:`、兩個 task、沒有 task 檔 |
| hooks.md | 2 Co-Authored-By | commit | 擋下 |
| hooks.md | 3 CHANGES.md | commit，沒有 WARN | commit，WARN |
| hooks.md | 5 workBranch | — | 擋下 |
| hooks.md | 6 AGENTS.md | commit | 擋下 |
| hooks.md | 7 看不見的字元 | commit | 擋下 |
| hooks.md | 8 header quote | commit，沒有 WARN | commit，WARN |
| hooks.md | 9 行尾 | commit，沒有 WARN | commit，WARN |
| commit_own.md | 1 index 是空的 | — | 停下 |
| commit_own.md | 2 workBranch | — | 停下 |
| commit_own.md | 3 `--file` 或 `--edits` | commit，別的 session 的列不在裡面 | 停下 |
| commit_own.md | 4 原文一次、新文在 working tree | — | 停下：出現多次、還沒改 |
| commit_own.md | 5 HEAD 檢查 | — | 停下：HEAD 變了、hook 擋下；index 都是空的 |

- 規則 4 是 `check_change_tree.py`，它的例子在 [[Task 158.1]] 驗過；對的例子寫「—」的，是其他例子的 commit 都滿足了它。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 表 1 每條規則的原文，以及現有的 script 已經查了什麼。
- ✅ 改了之後會影響哪些 skill、rule doc、twin 與 Forge。

### 收集的資料

- 表 1 的行號都還對：本 task 開出之後，task-rules.md、asd-ste、chinese 與 gen-rsdc-app 的 `SKILL.md` 有改過，但那幾列的原文沒變。
- 現有的 script 已經查了什麼：
  - `gen_config.py --check` 比對 `config.yaml`、`AGENTS.md` 與 `CLAUDE.md` 是不是最新的；它不碰 hook，`core.hooksPath` 還沒設。
  - `gen_agents_md.py` 在 `config.yaml` 沒有 `workBranch`，或 `workBranches` 沒列它時停下；commit 時沒有檢查目前的分支。
  - `publish_snapshot.py` 用 `git commit-tree` 與 `git update-ref` 寫 `main`，不經過 `git commit`，所以 hook 不會跑；表 1 的 `AGENTS.shared.md` L21–22 那一列不需要環境變數略過。
  - [[pull-gestalt]] 用 `git rebase --onto` 把 work branch 接到新的 `main`；rebase 重放的 commit 不跑 `pre-commit` 與 `commit-msg`。
  - `depends_on.py check` 會找出 fingerprint 不對的 header quote，但分不出是手寫的，還是依賴的檔後來改了。
- m1 最近 300 個 commit 的開頭：
  - 293 個是 `task N: `、`task N.M: ` 或 `chore <name>: `。
  - 6 個是 `mods: `（2026-11-25，`mods/` 的 task-band 等），1 個是 `task 165, task 163: `；照 task-rules.md 的寫法，hook 會擋下這 7 個。
  - 2026-11-13 之後沒有 commit 含 `Co-Authored-By`；更早有幾個 `main` 的快照含它。
- 看不見的字元，repo 裡現在有：
  - 10 個 `U+3000 IDEOGRAPHIC SPACE`，在兩張摘要表與它們的 Forge template 的圖例行裡，是故意的；rule doc 把它列成例外。
  - 1 個 `U+FEFF`，寫在 `renumber_rsdc.py` L54 的字串裡；Step 3 改成 escape。
- m1 最近 59 個改到 `common/` 的 commit，有 39 個沒改 `CHANGES.md`，多半不影響 Forge；照原本的寫法，3 次有 2 次會出 WARN。
- 會受影響的檔：
  - `AGENTS-tmp.md`（重新產生 `AGENTS.md`）、`AGENTS.shared.md`。
  - `task-rules.md`、`chore-rules.md` 與兩份 twin。
  - asd-ste、chinese、gen-rsdc-app 的 `SKILL.md` 與 twin。
  - memory 的 5 份：`blob-staging-keeps-line-endings`、`no-co-authored-by`、`task-commit-prefix`、`workspace-tasks-md`、`write-tool-decodes-unicode-escapes`。
  - Forge：由 `gen_config.py` 設 `core.hooksPath`，加 `CHANGES.md` 的 entry。
- [[Task 158.1]] 寫好的 [check_change_tree.py](../skill-groups/common/scripts/check_change_tree.py) 要接在 `commit-msg` hook，不是 `pre-commit` hook：它的規則 5 讀 commit message，`pre-commit` 跑的時候還沒有 message。
  - 呼叫：`check_change_tree.py --message "$1"`，`$1` 是 git 給 `commit-msg` hook 的 message 檔；改的檔取自 staged 的檔。
  - 結束碼：有 FAIL 是 1，hook 就擋下 commit；只有 WARN 是 0。
  - 規則與訊息在它旁邊的 rule doc [check_change_tree.md](../skill-groups/common/scripts/check_change_tree.md)。
  - 拿最近 60 個 commit 跑：45 個沒有 WARN；一次改很多份 `SKILL.md` 的 commit 有 9 到 20 個。
- 為什麼用 git hook：
  - 時機：表 1 的錯都在 commit 那一刻犯，hook 在那一刻跑，錯還沒進 git 歷史就擋下。
  - 對象：Claude Code、別的 agent 與手動 commit 都經過同一個 hook；`AGENTS.md` 本來就寫給多種 agent。
  - 不花 token：hook 是程式；AI 不用讀規則，錯了照錯誤訊息改。
- 替代方案，以及為什麼不當主要做法：

**表 3：擋 commit 錯誤的方案**

| 方案 | 什麼時候擋 | 擋得到誰 | 缺點 |
| --- | --- | --- | --- |
| git hook | commit 前 | 所有 agent 與人 | 每個 clone 要設定一次；`--no-verify` 可以略過 |
| Claude Code 的 hook（`.claude/settings.json` 的 PreToolUse，執行 `git commit` 前檢查） | commit 前 | 只有 Claude Code | 別的 agent 與手動 commit 擋不到 |
| 規定只用 `commit_own.py` commit | commit 時 | 遵守規則的 agent | 還是靠 agent 記得 |
| GitHub Actions 等 CI | push 之後 | 所有人 | 太晚：錯已經進 commit；這裡只有 publish 時才 push 到 main |
| 在 `publish_snapshot.py` 檢查 | publish 時 | 所有人 | 更晚：累積很多 commit 才發現 |
| 定期的 chore 稽核，像 [[keep-english]] | 事後 | 所有人 | 只發現，不預防 |

- git hook 的兩個缺點的補法：
  - 設定：git 的 hook 預設在 `.git/hooks/`，不在 git 裡、不跟著 clone，而且本 workspace 的 `.git` 被 Dropbox 忽略；把 hook 放在 repo 追蹤的資料夾，例如 `skill-groups/common/hooks/`，用 `git config core.hooksPath` 指過去。
    目前沒有設 `core.hooksPath`，`.git/hooks/` 也只有 sample。
  - 略過：`--no-verify` 是故意的動作，不會不小心發生；publish 照表 1 的 `AGENTS.shared.md` L21–22 那一列，用環境變數略過。
- Claude Code 的 hook 可以補 git hook 看不到的事，例如 agent 要 `git add` 的是不是自己的檔；它只對 Claude Code 有效，不取代 git hook。
  `.claude/settings.json` 已經用 `attribution` 讓 Claude Code 不寫 `Co-Authored-By`。

### 要問使用者的問題

- ✅ 表 1 的每一條要不要做、怎麼做；擋下用 FAIL 還是 WARN。
- ✅ hook 怎麼裝：放在哪個追蹤的資料夾、用 `core.hooksPath` 指過去；每個 clone 與 Forge 要設定一次，會影響 Forge，要加 `CHANGES.md` 的 entry。
- ✅ 要不要讓 `gen_config.py` 檢查並設定 `core.hooksPath`：它在 config 一改就要跑，每個 clone 與 Forge 跑一次就裝好；但它多了一件與 config 無關的事。
- ✅ 要不要加 Claude Code 的 PreToolUse hook，補 git hook 看不到的事。

### 使用者的回答

- rule doc 與 rule script 保持一致：每條規則一個編號，script 印出的編號與 rule doc 的標題一一對上；每條規則的對錯例子寫進 rule doc，跑 rule script 驗證（[[Task 158]]）。
- hook 怎麼裝：放在 `skill-groups/common/hooks/`，用 `core.hooksPath` 指過去；Forge 用 common 的路徑，拿到同一份 hook，改一次大家都更新；要加 `CHANGES.md` 的 entry。
- 由 `gen_config.py` 檢查並設定 `core.hooksPath`：每個 clone 與 Forge 跑一次就裝好；沒設或設錯時，它印一行說明改了什麼。
- 先不加 Claude Code 的 PreToolUse hook：先做 git hook，用一陣子再看漏了什麼。
- commit 的開頭只放行 `task N: `、`task N.M: ` 與 `chore <name>: `；`mods/` 的工作以後也開 task；一個 commit 有多個 task 時只寫主要的那個。
- 判斷得準的報 FAIL：commit 的開頭、含 `Co-Authored-By`、不在 `workBranch` 或在 `main` 上 commit、加或刪 skill 之後 Skills 表 stale（`gen_config.py --check`）、staged 的檔有看不見的字元（Cf、Zl、Zp 與非 ASCII 的 Zs）。
- 判斷不準的：
  - 報 WARN：staged 的檔 header quote 是 CHANGED；`common/` 有改而 `CHANGES.md` 沒改；staged 的檔整檔的行尾跟 HEAD 不同。
  - 留在 md，不寫 hook：asd-ste 未核准 draft 時的 source file、chinese 只 commit 本 run 的檔。
- 只 commit 自己的 hunk：寫 `commit_own.py`，hook 不查。
  - 它接收要 commit 的檔，檢查 index 是空的、以 bytes 組 HEAD 加自己的行的 blob、HEAD 檢查與 commit 串成一個指令；`stage_blob.py` 併進它。
  - task-rules.md 與 chore-rules.md 的那幾條縮成一行「用 `commit_own.py`」。
  - 它的 rule doc 是旁邊的 `commit_own.md` 與 twin，5 條規則；task-rules.md 與 chore-rules.md 那一行指向它，規則只寫在這裡。
    這改掉了 [[Task 62.1]] 讓兩份各自寫完整的決定。
- 範圍拆成兩半：本 task 做 hook、`commit_own.py` 與 `scan_invisible.py`；`place_task.py` 移到 [[Task 158.4]]。
- hook 與 `commit_own.py` 做好之後，memory 的 `no-co-authored-by`、`task-commit-prefix`、`blob-staging-keeps-line-endings` 刪掉；`workspace-tasks-md` 與 `write-tool-decodes-unicode-escapes` 縮成一行指向 script；`MEMORY.md` 跟著改。
- hook 的 rule doc 是 `skill-groups/common/hooks/hooks.md` 與 twin，照 `check_change_tree.md` 的格式寫成 STE 檔。
- `common/` 有改而 `CHANGES.md` 沒改：commit message 寫 `No Forge change: <cause>` 就不報；因為要讀 message，這條放在 `commit-msg` hook。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」。
- ✅ Step 2 - 寫 rule doc `skill-groups/common/hooks/hooks.md` 與 twin：每條 hook 規則的編號、原因、例外、結果、對錯例子與訊息。
- ✅ Step 3 - 寫 `commit-msg` 與 `pre-commit` hook，以及 `scan_invisible.py`；`commit-msg` 也呼叫 `check_change_tree.py`；`gen_config.py` 檢查並設定 `core.hooksPath`。
- ✅ Step 4 - 寫 `commit_own.py`。
- ✅ Step 5 - 規則的 md 縮成一行指向檢查或 `commit_own.md`：`AGENTS-tmp.md`（重新產生 `AGENTS.md`）、`AGENTS.shared.md`、task-rules.md、chore-rules.md 與 twin；整理 memory；加 `CHANGES.md` 的 entry。
- ✅ Step 6 - 用 rule doc 的對錯例子與 m1 最近的 commit 驗證。

## 5. 驗證

- 每條做了的規則：寫錯的例子被擋下，錯誤訊息寫出修法；寫對的例子通過。
- repo 現有的檔都通過新的檢查，或列出要修的檔。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- hook、`commit_own.py` 與驗證的過程，記在日誌與兩份 rule doc。

## 7. 日誌

### 2026-11-27

#### 當天摘要

- 提出
  - [[Task 158]] 的 Step 5 開出這一項；收到 [[Task 158.1]] 的 `check_change_tree.py`，Goal 加上由 `commit-msg` 呼叫它。
- 為什麼用 git hook 與怎麼裝
  - 比較了 6 個方案，寫成表 3；使用者選 hook 放 `skill-groups/common/hooks/`、由 `gen_config.py` 設定、先不加 Claude Code 的 hook。
- Step 1 與 Step 2
  - 查了原文與現有的 script；使用者回答 8 題，`place_task.py` 移到 [[Task 158.4]]。
  - 寫了 `hooks.md` 與 twin，9 條規則；改到 `common/` 的 commit 有 2/3 沒寫 `CHANGES.md`，加了 `No Forge change:` 那一行。
- Step 3 與 Step 4
  - 寫了兩個 hook、`hooks.py`、`scan_invisible.py`，`gen_config.py` 設定 `core.hooksPath`；使用者選現在裝，裝上了。
  - 寫了 `commit_own.py` 與它的 rule doc `commit_own.md`；之後本 task 的 commit 都用它。
- Step 5 與 Step 6
  - task-rules.md、chore-rules.md、`AGENTS-tmp.md` 的 commit 規則縮成一行；memory 整理；`CHANGES.md` 加一筆。
  - 在 clone 裡跑 26 個例子都通過；重跑 m1 最近 300 個 commit，只擋快照與 8 個不合規則的工作 commit。

#### 當天成果

- 狀態：完成——2026-11-27 git hook 裝上，`commit_own.py` 與兩份 rule doc 寫好，rule doc 的 26 個例子都通過；Forge 照 `CHANGES.md` 自己裝。
- hook 在本 repo 已經生效；`commit_own.py`、`scan_invisible.py`、`hooks.md`、`commit_own.md` 與 twin 在 common。
- 表 2 列出 rule doc 的例子與結果；commit 只在本機。
