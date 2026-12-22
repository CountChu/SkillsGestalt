# Chores

會重複做的例行工作。
每個 chore 是 `chores/<name>.md` 一個檔案，用名稱命名，例如 `keep-english.md`。
本檔只放下面的摘要表：先讀這張表，看哪一項該做了，再只開需要的那個 chore。
chore 檔的格式與摘要表的維護方式，見 [chore-rules.md](../skill-groups/common/rules/chore-rules.md)；檢查指令見根目錄的 [AGENTS.md](../AGENTS.md)。

| Chore | Started | Title | 何時要做 | 上次執行 | Status |
| --- | --- | --- | --- | --- | --- |
| [[knowledge-to-wiki]] | 2026-12-19 | 把 task 的知識寫進 LLM wiki | 使用者要求把 task 的知識寫進 LLM wiki 時 | — | 🔁 |
| [[recheck-skills]] | 2026-12-13 | 定期以 check-skill 檢查每個 skill | `stale_skills.py list` 列出 stale skill | 2026-12-20 | 🔁 |
| [[build-forge]] | 2026-11-25 | 建立一個新的 Forge | 使用者要建立一個新的 Forge 時 | 2026-12-15 | 🔁 |
| [[install-gestalt]] | 2026-11-13 | 在新電腦上裝 SkillsGestalt | 要在一台新電腦上裝 SkillsGestalt，也要在上面改、發佈時 | 2026-11-13 | 🔁 |
| [[checkpoints-cleanup]] | 2026-11-12 | 清理 checkpoints\ 的舊項目 | checkpoints\ 超過 config.yaml 的 cleanCheckpoints.maxSizeGB（沒寫時 10 GB） | — | 🔁 |
| [[follow-gestalt]] | 2026-10-31 | 跟上 Gestalt 的改動 | `{skillGroups.common}/CHANGES.md` 有比上次處理的那一筆新的條目 | — | 🔁 |
| [[pull-gestalt]] | 2026-10-31 | 把 GitHub 上的新快照拿進工作分支 | 發佈之前、git fetch 看到新快照時，或使用者要求時 | 2026-12-22 | 🔁 |
| [[publish-gestalt]] | 2026-10-30 | 發佈到 GitHub | 使用者要求發佈到 GitHub 時 | 2026-12-19 | 🔁 |
| [[keep-english]] | 2026-10-18 | keep-English 稽核 | tw-keep-english.md 換了版本，和上次稽核的版本不同 | 2026-12-13 | 🔁 |
| [[rerecord-ste-custom]] | 2026-10-18 | 集中重記 ste-custom.md | 當天改過 ste-custom.md，而且當天的修改都做完了 | 2026-11-26 | 🔁 |

Status：🔁 使用中　⏸️ 暫停　⏹️ 停用。

上次執行：下面「執行紀錄」一節裡這個 chore 最新的日期；— 表示還沒做過。

## 執行紀錄

### recheck-skills

#### 2026-12-20

- 排程工作 `recheck-skills-idle` 在閒置時自動跑，未 commit：結果、指紋與 [[Task 259]] 都等使用者審過再一起 commit。
  - 三個條件都通過：其他 session 都沒在跑，最後活動在 2 小時之前；沒有 5 小時的項目，每週用量 5%；開始時 `dashboard/` 沒有未 commit 的改動。
- `list` 列出 16 個 stale skill，這一批是 build-bundle、check-skill 與 explain-findings；imp-dodo-ctl 已不在 common。
- 三個都只跑到 check-skill 的 Step 5，做了全部 6 個 check，沒有改 skill；Needs check 都清掉，各自記下指紋：
  - build-bundle：run 261220.1，⚠️ 0 · 2。
  - check-skill：run 261220.2，⚠️ 0 · 10。
  - explain-findings：run 261220.3，❌ 1 · 7。
- checker defect 都在各自的 `entries.json`，[[Task 259]] 的背景也列出它們。
- step 7 建立 [[Task 259]]，列出三個 skill 的 20 個 finding，未 commit。
- 再跑 `list`：還剩 13 個 stale skill。

#### 2026-12-15

- 排程工作 `recheck-skills-idle` 在閒置時自動跑，未 commit：結果、指紋與 [[Task 249]] 都等使用者審過再一起 commit。
  - 三個條件都通過：其他 session 都沒在跑，最後活動在 1 小時 48 分鐘之前；沒有 5 小時的項目，每週用量 20%；開始時 `dashboard/` 沒有未 commit 的改動。
- `list` 列出 19 個 stale skill，這一批是 gen-skill、imp-app 與 asd-ste；imp-dodo-ctl 已不在 common。
- 三個都只跑到 check-skill 的 Step 5，做了全部 6 個 check，沒有改 skill；Needs check 都清掉，各自記下指紋：
  - gen-skill：run 261215.1，❌ 7 · 3。
  - imp-app：run 261215.2，❌ 4 · 6。
  - asd-ste：run 261215.3，❌ 4 · 2；description 有 1205 字元，超過 1024 的上限。
- checker defect 都在各自的 `entries.json`，[[Task 249]] 的背景也列出它們。
- step 7 建立 [[Task 249]]，列出三個 skill 的 26 個 finding，未 commit。
- 再跑 `list`：還剩 16 個 stale skill。

#### 2026-12-13

- 第一次，由 [[Task 54]] 跑：`list` 列出 22 個 stale skill，第一批是 build-bundle、imp-dodo-ctl 與 asd-ste。
  - 使用者說 imp-dodo-ctl 要封存，不查：它的 run 261213.92 停在 Step 3，沒有寫儀表板與指紋；改照優先序補上 reformat-md。
- 三個都只跑到 check-skill 的 Step 5，沒有改 skill，各自記下指紋：
  - build-bundle：run 261213.91，❌ 4 · 7；儀表板原本沒有它的列。
  - asd-ste：run 261213.93，❌ 7 · 11；Needs check 清掉。
  - reformat-md：run 261213.94，❌ 3 · 10；Needs check 清掉。
- 三次 run 都記下 checker defect：criterion 1.17 與 gen-skill 的 `run-step-n.md` 互相衝突，`scan_skill.py` 也有幾個誤判，都在各自的 `entries.json`。
- 再跑 `list`：還剩 20 個 stale skill；imp-dodo-ctl 還在 common，搬去封存之前仍會排在第一。
- run 261213.91 的 Working Dir 被 [[Task 223]] 的暫用掃描清掉：它誤用了同一個 run 編號，事後刪掉資料夾，review.html 已不在。
  - [[Task 54]] 結案後補建 [[Task 236]] 時，重跑 build-bundle：run 261213.99，❌ 4 · 6，取代 261213.91；儀表板的列與指紋都更新了。
- 第二次，[[Task 254]] 驗證排程時以手動的排程工作 `recheck-skills-now` 啟動：同時跑了兩次，同一批是 check-md-deps、check-rsdc 與 explain-findings（跳過 imp-dodo-ctl）。
  - 兩次都通過檢查：沒有 5 小時的項目，每週用量 8%；開始時 `dashboard/` 沒有未 commit 的改動。
  - check-md-deps 查了兩次：run 261213.95 ❌ 5 · 13，run 261213.96 ❌ 2 · 11；使用者決定以儀表板上的 .96 為準。
  - check-rsdc：run 261213.97，❌ 8 · 9；explain-findings：run 261213.98，❌ 3 · 4；兩個的 Needs check 都清掉，三個都記下指紋。
  - checker defect 都在各自的 `entries.json`：`scan_skill.py` 的 `shared_terms` 只讀 `# TERMINOLOGY`、`named_data_files` 認不得 `<n>`、把 `render_findings.md` 記成 script，以及 criterion 1.17 與 `run-step-n.md` 的衝突。
  - 沒有做建 task 的 step 7：跑的時候 chore 還沒有這一步。
  - 再跑 `list`：還剩 19 個 stale skill。
  - 之後使用者刪掉 `recheck-skills-now` 與它的兩個 session，結果由 [[Task 254]] 的 session commit。

### build-forge

#### 2026-12-15

- 建立 GeminiChatForge，根目錄是 `~/GitHub2027/GeminiChatForge`，work branch 是 m1，llmWikiDir 是 `<root>/wiki`。
  - remote 是 private 的 `https://github.com/CountChu/GeminiChatForge`，由 `gh repo create` 建立，還沒有發佈。
  - `setup_forge.py --check` 每一項都 PASS；Task 1 的 commit 是 5b11163 與 346b5cd。
- 之後要在這個 Forge 建 task，把 `~/GitHub2027/GeminiChatOrganizer` 搬進 `apps/GeminiChatOrganizer/`。

### install-gestalt

#### 2026-11-13

- 第一次，在 DevBox（Windows 11）做，work branch 是 `devbox`：repo 已經 clone 好，本機 `main` 追蹤 `origin/main`，是快照 `9b7b872`（SkillsGestalt 2026-11-13）。
  `git switch -c devbox main`，`branch.devbox.pushRemote` 設成 `no_push`，`git push` 以 128 失敗；`config.yaml` 只改 `wikiDir`；`.venv` 用 Python 3.12 建，`pip install` 以 0 結束。
- 這台的 Git 在全系統設了 `core.autocrlf=true`，checkout 出來的檔是 CRLF，`gen_agents_md.py` 以 2 結束；這個 clone 設 `core.autocrlf=false`，重新 checkout 之後 `--check` 是 PASS。
  這一步由 [[Task 105]] 加進本 chore 的第 3 步（`ea4ada9`）。
- `publish-keywords.local.txt` 從原本那台複製過來；`check` 的掃描是 `nothing found`，因為 `devbox` 已有 `ea4ada9`，印出的是 3 個檔的改動，不是 `no change since the last release`；`incoming` 印出 `nothing to pull`。
- `external/ASD-STE100_ISSUE9.pdf` 也從原本那台複製過來；之後 `check_tasks.py` 與 `check_chores.py` 都是 PASS。
- 這台沒有 `skill-groups/external/`。
  `git status` 只列出 `external/`，和 [[Task 104]] 試做的那份相同；不列出 `config.yaml`、`.venv/` 與 `publish-keywords.local.txt`。

### pull-gestalt

#### 2026-12-22

- 在 `m1` 做：使用者要求，拿進 `countdell` 發佈的 `a981512`（SkillsGestalt 2026-12-22），變動 28 個檔：新 skill write-knowledge、`knowledge_stamp.py`、chore write-task-knowledge 改名為 [[knowledge-to-wiki]]，以及 [[Task 255]] 到 [[Task 258]]。
  `incoming` 的掃描是 `nothing found`。
  舊的 `m1` 存成 tag `archive/m1-261222-pull`（`5dd88fd`）；本機 `main` 從 `b78d924` 移到 `a981512`；`m1` 的 22 個 commit rebase 上去。
- 本機還沒 commit 的 Task 255 與 256 和快照撞號，使用者決定改號：Task 255 改成 [[Task 259]]，Task 256 改成 [[Task 260]]；pull 之前先 `git stash -u` 收起來，之後放回、改號，各自 commit。
- 衝突：rebase 時 `dashboard/chore-summary.md` 有 1 次，摘要表的 pull-gestalt 列取較新的日期 2026-12-20，執行紀錄兩邊都留；放回時摘要表的 knowledge-to-wiki 列取快照的名字，recheck-skills 列取較新的日期 2026-12-20；task 摘要表的子表 2.8 改成 2.5。
- `git diff --name-status main m1` 有 `external/` 與 `skill-groups/external/`；`gen_config.py` 沒有改動；check_tasks 與 check_chores 都是 PASS。

#### 2026-12-20

- 在 `countdell` 做：使用者要求，拿進 `m1` 發佈的 `b78d924`（SkillsGestalt 2026-12-19），變動 325 個檔，主要是取消 `run step N`（[[Task 239]] 到 [[Task 243]]）、DodoCtl 搬到 `apps/DodoCtl`（[[Task 252]]）、封存 compile-skill 與 gen-rsdc-skill（[[Task 247]]）與 chore [[recheck-skills]]（[[Task 254]]）；`incoming` 的掃描是 `nothing found`。
  舊的 `countdell` 存成 tag `archive/countdell-261220-pull`；本機 `main` 從 `3d13a25` 移到 `b78d924`；`countdell` 的 2 個 commit rebase 上去，用 `--autostash` 留住 Obsidian 改的設定。
- 衝突：`dashboard/chore-summary.md` 摘要表的 3 列「上次執行」，各取較新的日期：pull-gestalt 與 publish-gestalt 是 2026-12-19，keep-english 是 2026-12-13；執行紀錄兩邊都留。
- `gen_config.py --check`、check_tasks 與 check_chores 都是 PASS。

#### 2026-12-19

- 在 `m1` 做：使用者要求，拿進 `countdell` 發佈的 `3d13a25`（SkillsGestalt 2026-12-19），變動 20 個檔，有 [[Task 233]]、[[Task 234]]、[[Task 235]] 與 chore [[write-task-knowledge]]；`incoming` 的掃描是 `nothing found`。
  第 1 步時工作區還有別的 session 的改動，等它們 commit 之後才做。
  舊的 `m1` 存成 tag `archive/m1-261219-pull`；本機 `main` 從 `2a44789` 移到 `3d13a25`；`m1` 的 128 個 commit rebase 上去。
- 撞號：`m1` 還沒發佈的 Task 233、234、235 也用了這三個號碼，經使用者同意改成 [[Task 252]]、[[Task 253]]、[[Task 254]]。
  先以 `git filter-branch --index-filter` 把 `m1` 的 128 個 commit 裡的路徑改名，再 rebase；檔的內容與 commit 訊息不改。
  之後的 commit 只改快照裡沒有的行：標題、摘要表、`CHANGES.md` 與其他檔的連結，三個 task 的日誌各記一筆。
  [[Task 251]] 原本要用 254，但 check_tasks 的 rule 1 不許留下沒有檔的號碼，所以先用了 251，改號的目標順延成 252 到 254。
- 衝突：`dashboard/chore-summary.md`、`dashboard/task-summary.md` 與 `skill-groups/common/CHANGES.md`，兩邊都留。
  rebase 留下了舊狀態的重複列：表 3 的 9 列、表 2.4 的兩列 Task 226 與摘要表的兩列 recheck-skills，都刪掉，各留最新的一列。
  合併時漏掉 `CHANGES.md` 的三行「Forge 要做的：」，已補回；publish-gestalt 2026-12-12 的兩筆，`m1` 發佈 `2a44789` 那筆在上面，因為它較晚。
  rebase 途中，已不在 git 的 `workspace.json` 擋住了舊 commit 的 checkout：先搬到暫存處，rebase 完再放回。
- `git diff main m1` 有 `external/` 與 `skill-groups/external/`；`gen_config.py` 印出 unchanged，`check_tasks.py` 與 `check_chores.py` 都是 PASS。

#### 2026-12-17

- 在 `countdell` 做：新的 Task 233 過不了 check_tasks 的 rule 23，因為 `origin/main` 已有 [[Task 232]]；使用者要先 pull，再用 233。
  拿進 `m1` 發佈的快照，`main` 從 `9bbd4f7` 移到 `2a44789`（SkillsGestalt 2026-12-12），變動 38 個檔，有 [[Task 232]]；`incoming` 的掃描是 `nothing found`。
  舊的 `countdell` 存成 tag `archive/countdell-261217-pull`；rebase 2 個 commit，沒有衝突。
- Task 233 的改動在 rebase 前先 `git stash`；`.obsidian/` 的改動不是本次的，由 `git rebase --autostash` 收起再放回。
- `git diff main countdell` 沒有 `external/` 與 `skill-groups/external/`：這個 clone 在 pull 之前也沒有追蹤它們，`external/` 是未追蹤的目錄。
- `gen_config.py` 印出 unchanged，`check_tasks.py` 與 `check_chores.py` 都是 PASS。

#### 2026-12-12

- 在 `m1` 做：使用者要發佈，先做本 chore，拿進 `countdell` 發佈的 `9bbd4f7`（SkillsGestalt 2026-12-12），變動 9 個檔，有 [[Task 230]]（check_tasks 的 rule 10）與 [[Task 231]]（rule 28 允許子表）；`incoming` 的掃描是 `nothing found`。
  舊的 `m1` 存成 tag `archive/m1-261212-pull`；本機 `main` 從 `3d2f419` 移到 `9bbd4f7`。
- 撞號：`m1` 也有一個還沒發佈的 Task 230，經使用者同意改成 [[Task 232]]。
  第一次 rebase 在 `tasks/Task 230.md` 撞上 add/add，那個檔被 9 個 commit 改過，先 abort。
  先以 `git filter-branch --index-filter` 把 `m1` 的 19 個 commit 裡的路徑改成 `tasks/Task 232.md`，再 rebase；檔的內容與 commit 訊息不改。
  之後的 commit 改了檔名、標題、摘要表、`CHANGES.md` 與 [[Task 184]] 的連結，並在 Task 232 的日誌記一筆。
- 衝突：`dashboard/chore-summary.md` 的 publish-gestalt 2026-12-10 兩邊都留，`m1` 發佈 `3d2f419` 那筆在上面，因為它較晚。
  `dashboard/task-summary.md` 有 3 次，兩邊都留；多出的兩列舊的 Task 230 在改號的 commit 裡刪掉。
- `git diff main m1` 有 `external/` 與 `skill-groups/external/`；`gen_config.py` 印出 unchanged，`check_tasks.py` 與 `check_chores.py` 都是 PASS。
- build-bundle 由接著的 publish-gestalt 最後一步做，不在這裡另做一次。
- 在 `countdell` 做：使用者要發佈，先做本 chore，拿進 `m1` 發佈的 `3d2f419`（SkillsGestalt 2026-12-10），變動 1 個檔，是 `m1` 的執行紀錄；`incoming` 的掃描是 `nothing found`，作者是 `CountChu`。
  經使用者同意，舊的 `countdell` 存成 tag `archive/countdell-261212-pull`；本機 `main` 從 `cbc4a42` 移到 `3d2f419`；`countdell` 的 4 個 commit rebase 上去，沒有衝突，以 `--autostash` 留著 Obsidian 改的 `.obsidian/` 設定檔。
  `git diff main countdell` 是還沒發佈的 [[Task 230]]、[[Task 231]] 與執行紀錄：這個 clone 的 `external/` 本來就沒有進 git。
  `gen_config.py` 印出 unchanged，`check_tasks.py` 與 `check_chores.py` 都是 PASS。

#### 2026-12-10

- 在 `m1` 再做一次：使用者又要發佈，先做本 chore，拿進 `countdell` 發佈的 `be4d25a` 與 `cbc4a42`（都是 SkillsGestalt 2026-12-10），變動 24 個檔，有 [[Task 227]] 的「6. 知識」新格式與 rule 31、[[Task 228]] 與 [[Task 229]] 的 Windows 測試修正；`incoming` 的掃描是 `nothing found`，作者是 `CountChu`。
  舊的 `m1` 存成 tag `archive/m1-261210-pull-1`；本機 `main` 從 `9c79b03` 移到 `cbc4a42`；`m1` 的 2 個 commit rebase 上去。
- 衝突：`dashboard/chore-summary.md` 的 publish-gestalt 2026-12-10，兩邊各加了一筆（`countdell` 發佈 `be4d25a`、`m1` 發佈 `9c79b03`）：兩筆都留，`be4d25a` 在上面，因為它較晚。
- `git diff main m1` 有 `external/` 與 `skill-groups/external/`；`gen_config.py` 印出 unchanged，`check_tasks.py` 與 `check_chores.py` 都是 PASS，rule 31 沒有擋下 `m1` 的 task。
- build-bundle 由這次 publish-gestalt 的最後一步做，不在這裡另做一次。
- 在 `countdell` 做：使用者要發佈，先做本 chore，拿進 `m1` 發佈的 `9c79b03`（SkillsGestalt 2026-12-10），變動 214 個檔；`incoming` 的掃描是 `nothing found`，作者是 `CountChu`。
  經使用者同意，舊的 `countdell` 存成 tag `archive/countdell-261210-pull`；本機 `main` 從 `c5ca056` 移到 `9c79b03`；`countdell` 的 2 個 commit rebase 上去，以 `--autostash` 留著 Obsidian 改的 `.obsidian/` 設定檔。
  新快照把這台的 Task 213 改名為 [[Task 226]]，因為 `m1` 已有 Task 213。
- 衝突：`dashboard/chore-summary.md` 兩處，兩邊都留。
  pull-gestalt 與 publish-gestalt 的列各取較新的「上次執行」：2026-12-10 與 2026-12-09。
  publish-gestalt 的 2026-12-09（`countdell` 發佈 `c5ca056`）與 2026-12-03（`m1` 發佈 `267e797`）兩段都留；2026-12-09 那段的 `[[Task 213]]` 改成 `[[Task 226]]`。
  `git diff main countdell` 只有摘要表：這個 clone 的 `external/` 本來就沒有進 git。
  `gen_config.py` 印出 unchanged，`check_tasks.py` 與 `check_chores.py` 都是 PASS。
- 在 `m1` 做：使用者要發佈，先做本 chore，拿進 `countdell` 發佈的 `c5ca056`（SkillsGestalt 2026-12-09），變動 3 個檔；`incoming` 的掃描是 `nothing found`，作者是 `CountChu`。
  舊的 `m1` 存成 tag `archive/m1-261210-pull`；本機 `main` 從 `267e797` 移到 `c5ca056`；`m1` 的 110 個 commit rebase 上去。
- 衝突：兩邊各開了一個 Task 213，`countdell` 的是「publish 的掃描加 secrets」，`m1` 的是「修正 imp-app 在 check-skill run 261203.1 與 Task 162.1 實跑的 finding」，已有 commit 用這個編號。
  使用者選了 `m1` 的留 213，`countdell` 的改成 Task 226：rebase 用 `-X theirs` 先留 `m1` 這邊，再補回 `tasks/Task 226.md` 與摘要表的兩列；chore-summary 的兩筆紀錄沒有衝突，都留著。
  `countdell` 下次 pull 時，它的 `tasks/Task 213.md` 會和 `m1` 的衝突：照本筆把它的改成 226。
- `git diff main m1` 有 `external/` 與 `skill-groups/external/`；`gen_config.py` 印出 unchanged，`check_tasks.py` 與 `check_chores.py` 都是 PASS。
- build-bundle 由這次 publish-gestalt 的最後一步做，不在這裡另做一次。

#### 2026-12-03

- 在 `countdell` 做：使用者要發佈，先做本 chore，拿進 `m1` 發佈的 `961903f`（SkillsGestalt 2026-12-02）與 `267e797`（SkillsGestalt 2026-12-03），變動 201 個檔；`incoming` 的掃描是 `nothing found`，作者是 `CountChu`。
  經使用者同意，舊的 `countdell` 存成 tag `archive/countdell-261203-pull`；本機 `main` 從 `96332b9` 移到 `267e797`；`countdell` 的 2 個 commit rebase 上去。
  工作區只有 Obsidian 改的 `.obsidian/appearance.json` 與 `community-plugins.json`，新快照沒有碰它們，所以 rebase 用 `--autostash`，之後原樣放回。
- 衝突：`dashboard/chore-summary.md` 的 publish-gestalt 2026-12-01，兩邊各在最上面加了一筆（`countdell` 發佈 `96332b9`、`m1` 發佈 `0b35f9f`）：兩筆都留，`96332b9` 在上面，因為它較晚。
  `git diff main countdell` 只有摘要表：這個 clone 的 `external/` 本來就沒有進 git，pull 之前也一樣。
  `gen_config.py` 印出 unchanged，`check_tasks.py` 與 `check_chores.py` 都是 PASS。

#### 2026-12-02

- 在 `m1` 做：使用者要發佈，先做本 chore，拿進 `countdell` 發佈的 `96332b9`（SkillsGestalt 2026-12-01），變動 3 個檔，是 [[Task 196]] 在 Windows 驗證 LF 與執行紀錄；`incoming` 的掃描是 `nothing found`。
  第 1 步時 [[Task 205]] 的 session 還有沒 commit 的改動，等它 commit 之後才做；這次沒有用 `--autostash`。
  經使用者同意，舊的 `m1`（`39d98312`）存成 tag `archive/m1-261202-pull`；本機 `main` 從 `0b35f9f` 移到 `96332b9`；`m1` 的 26 個 commit rebase 上去。
- 衝突：`dashboard/chore-summary.md` 的 publish-gestalt 2026-12-01 兩邊各加了一筆，兩筆都留，`m1` 的在 `countdell` 的上面，因為它較晚。
  `dashboard/task-summary.md` 在改了摘要表的 commit 都和 Task 196 的列衝突：兩邊的列都留，Task 196 用新快照的 ✅；表 2.4 的 Task 196 與 Task 205 照表 3 的順序對調。
  `git diff main m1` 有 `external/` 與 `skill-groups/external/`；`gen_config.py` 印出 unchanged，`check_tasks.py` 與 `check_chores.py` 都是 PASS。

#### 2026-12-01

- 在 `countdell` 的第二次：使用者要發佈，先做本 chore，拿進 `m1` 發佈的 `0b35f9f`（[[Task 187]] 的 LF、[[Task 92]]、[[Task 183]]、AppDock、[[Task 196]]），變動 84 個檔，`incoming` 的掃描是 `nothing found`。
  `countdell` 在 `ce6d123` 之後只有 publish-gestalt 的紀錄，所以使用者決定只拿進來、不發佈。
  經使用者同意，舊的 `countdell`（`5ab29f0`）存成 tag `archive/countdell-261201-pull-2`；本機 `main` 從 `ce6d123` 移到 `0b35f9f`；`countdell` 的 2 個 commit rebase 上去，沒有衝突。
  還沒 commit 的 `.obsidian/` 以 `git rebase --autostash` 保留，沒有 commit。
  `gen_config.py` 印出 unchanged，`check_tasks.py` 與 `check_chores.py` 都是 PASS。
- 在 `m1` 做：拿進 `countdell` 發佈的 `ce6d123`（SkillsGestalt 2026-12-01），變動 31 個檔，主要是 hooks、md-style、`check_change_tree.py`、`check_md_style.py`、write-note 的 `gate.py` 與 [[Task 193]] 到 [[Task 195]]；掃描是 `nothing found`。
  經使用者同意，舊的 `m1`（`a1999110`）存成 tag `archive/m1-261201-pull`；本機 `main` 從 `84f4e10` 移到 `ce6d123`；`m1` 的 2 個 commit rebase 上去，成為 `08a65e61` 與 `d201a5d4`。
- 衝突：`dashboard/chore-summary.md` 的 publish-gestalt 2026-11-30，兩邊各加了一筆第四次的發佈紀錄；兩筆都留，`m1` 的在 `countdell` 的上面，因為它較晚。
  別的 session 還沒 commit 的 imp-home `config.yaml` 與 Task 187 以 `git rebase --autostash` 保留。
  `git diff main m1` 有 `external/` 與 `skill-groups/external/`；`gen_config.py` 印出 unchanged，`check_chores.py` 是 PASS。
  `check_tasks.py` 的 rule 8 給 1 個 FAIL：別的 session 還沒 commit 的 Task 183 的 Status 是「進行中」，表的圖示仍是 ⬜，不是這次拿進來的檔。
- 在 `countdell` 做：拿進 `m1` 發佈的 `84f4e10`（[[Task 186]]：兩份 skill template 變短，common 的 20 個 skill 刪掉同樣的句子），變動 81 個檔，作者與 committer 是 CountChu，`incoming` 的掃描是 `nothing found`。
  經使用者同意，舊的 `countdell`（`28c5369`）存成 tag `archive/countdell-261201-pull`；本機 `main` 從 `441db91` 移到 `84f4e10`；`countdell` 的 9 個 commit rebase 上去，3 個內容已在快照裡而被略過。
- 衝突：`dashboard/task-summary.md` 的表 1 兩次。
  第一次快照已拿掉 [[Task 186]]、留 [[Task 192]]，用快照的；第二次 `1d7fc22` 完成 [[Task 191]]，[[Task 191]] 與 [[Task 186]] 都不留在表 1。
  [[Task 195]] 改的 write-note、write-note-new-files 與 ask-note 自動合併，`test_gate.py` 與 `run_skill_checks.py` 仍沒有 FAIL。
  還沒 commit 的 `.obsidian/` 以 `git rebase --autostash` 保留，沒有 commit。
  `gen_config.py` 印出 unchanged，`check_tasks.py` 與 `check_chores.py` 都是 PASS。
  `git diff main countdell` 沒有 `external/` 與 `skill-groups/external/`：這台的 `countdell` 本來就沒有追蹤它們，`archive/countdell-261201-pull` 也沒有。

#### 2026-11-30

- 在 `m1` 的第二次：拿進 `countdell` 發佈的 `3910171`（[[Task 190]] 的狀態等待中、[[Task 189]] 的 hook 規則 1 讀 `tasksDir`）與 `441db91`（[[Task 191]] 的第一部分、[[Task 192]]），變動 24 個檔，作者與 committer 是 CountChu，`incoming` 的掃描是 `nothing found`。
  經使用者同意，舊的 `m1`（`903ff66`）存成 tag `archive/m1-261130-pull-2`；本機 `main` 從 `287419e` 移到 `441db91`；`m1` 的 14 個 commit rebase 上去。
- 衝突：`dashboard/task-summary.md` 的表 1，快照加了 [[Task 191]]，`m1` 的 [[Task 186]] 完成時把它移出表 1；留 [[Task 191]]，拿掉 [[Task 186]]。
  `CHANGES.md`、`chore-summary.md` 與 clean-checkpoints、write-note 的 `SKILL.md` 自動合併。
  另一個 session 還沒 commit 的 `skill-groups/common/skills/imp-home/config.yaml` 以 `git rebase --autostash` 保留，沒有 commit。
  `gen_config.py` 印出 unchanged，`check_tasks.py` 與 `check_chores.py` 都是 PASS，`git diff main m1` 仍有 `external/` 與 `skill-groups/external/`。
- 在 `m1` 做：拿進 `countdell` 發佈的 `287419e`（[[Task 188]]：未完成的 task 在 `1. 背景` 最後加 `### 白話說明`，check_tasks 的規則 30），變動 29 個檔，作者與 committer 是 CountChu，`incoming` 的掃描是 `nothing found`。
  經使用者同意，舊的 `m1`（`be6848c`）存成 tag `archive/m1-261130-pull-1`，因為 `archive/m1-261130-pull` 已經有了；本機 `main` 從 `f8cab8e` 移到 `287419e`；`m1` 的 13 個 commit rebase 上去。
- 衝突：`skill-groups/common/CHANGES.md` 的 `### 2026-11-30` 兩邊各加一筆，[[Task 188]] 與 [[Task 186]]；兩筆都留，[[Task 188]] 在前，和快照的順序相同。
  工作區有另一個 session 還沒 commit 的 `skill-groups/common/skills/imp-home/config.yaml`；以 `git rebase --autostash` 保留它，沒有 commit。
  `gen_config.py` 印出 unchanged，`check_tasks.py` 與 `check_chores.py` 都是 PASS，`git diff main m1` 仍有 `external/` 與 `skill-groups/external/`。
- 在 `countdell` 的第二次：拿進 `m1` 發佈的 `f8cab8e`（[[Task 186]] 的第一步、[[Task 187]] 與 spike 261130），變動 11 個檔，作者與 committer 是 CountChu，`incoming` 的掃描是 `nothing found`。
  今天的 `archive/countdell-261130-pull` 原本指的 `00bb1c1` 沒有別的 ref，先另存成 `archive/countdell-261130-pull-1`；這個 tag 改指舊的 `countdell`（`63f226a`）。
  本機 `main` 從 `d5cee9d` 移到 `f8cab8e`；`countdell` 的 2 個 commit rebase 上去，沒有衝突，成為 `42044bb` 與 `39ca1cb`。
  工作區有 Obsidian 改的 `.obsidian/appearance.json` 與 `community-plugins.json`；經使用者同意以 `git rebase --autostash` 保留它們，沒有 commit。
  `gen_config.py --check`、`check_tasks.py` 與 `check_chores.py` 都是 PASS。
- 在 `m1` 做：拿進 `countdell` 發佈的 `d5cee9d`，變動 12 個檔，有 [[Task 185]]「hooks.py 在 Windows 讀不出檢查程式的 UTF-8 輸出」；`incoming` 的掃描是 `nothing found`。
  舊的 `m1` 存成 tag `archive/m1-261130-pull`；本機 `main` 從 `0e74642` 移到 `d5cee9d`。
  `0e74642` 發佈時 `m1` 沒有重新開始，所以先補一個重新開始的 commit `bd4d701`，把不公開的路徑放回，再把它與之後的 11 個 commit rebase 上去。
  工作區 `imp-home/config.yaml` 有 11/26 起的本機修改，經使用者同意以 `--autostash` 暫存再放回。
- 衝突：本機原本的 Task 185（reduce template）與 `countdell` 的 [[Task 185]] 同號；照使用者的決定，`countdell` 的取代本機的。
  本機的 reduce template 從第一個 commit 起就寫成 [[Task 186]]，統一換行寫成 [[Task 187]]；摘要表三張表的列照它改，185 不再列在空號，拿掉說明 185 改號的那一句。
- `gen_config.py` 沒有改變；`check_tasks.py` 與 `check_chores.py` 是 PASS；`git diff main m1` 有 `external/`、`skill-groups/external/` 與 `skill-groups/archived/`。

- 在 `countdell` 做：拿進 `m1` 發佈的 `d172df6`、`1789fbb` 與 `0e74642`，變動 650 個檔，作者與 committer 是 CountChu。
  `incoming` 有 4 筆 `[FIND]`，都是 hook 規則 2 的錯例 `noreply@anthropic.com`；新版 `publish_snapshot.py` 跳過 no-reply 地址，經使用者同意當誤報。
  舊的 `countdell`（`00bb1c1`）存成 tag `archive/countdell-261130-pull`；本機 `main` 從 `09705e3` 移到 `0e74642`；5 個 commit rebase 上去，最後是 `9b75000`。
- 衝突：`chore-summary.md` 的 [[publish-gestalt]] 2026-11-13，新快照把 `[[clone-gestalt]]` 改名為 `[[install-gestalt]]`；用新名稱，留下 `countdell` 發佈 `2f07db8` 那筆。
  write-note 的 `SKILL.md`：本機的 `00bb1c1` 把 `> Note:` 改成 `>Note:`，新快照改了同幾行（`{llmWikiDir}`，拿掉 Tags 那一步）；經使用者同意用新版內容，再套上 `>Note:`。
- `config.local.yaml` 的 `wikiDir` 改名為 `llmWikiDir`，值不變；`gen_config.py` 重新產生 `config.yaml`，並設了 `core.hooksPath`。
  `gen_config.py --check` 與 `check_chores.py` 是 PASS；`check_tasks.py` 只有 rule 10 FAIL，是 [[Task 159]] 與 [[Task 163]] 連到 `skill-groups/archived/` 與 `skill-groups/external/`，這兩個目錄不在公開的快照裡。

#### 2026-11-13

- 在 `countdell` 的第三次：拿進 `m1` 發佈的快照 `09705e3`（[[Task 114]] 到 [[Task 117]]：check-skill 的缺陷，與用 `{python}` 執行 script），變動 48 個檔，作者與 committer 是 CountChu，`incoming` 的掃描是 `nothing found`。
  開始之前發現 22:06 有程式把 pull 之前的 `dashboard/task-summary.md`（`b4f6f6b`）存回磁碟，少了 [[Task 108]] 到 [[Task 113]] 的列；Obsidian 把這個 repo 當成 vault，開著這個檔，應是它存回舊內容。
  經使用者同意以 git 還原。
  今天的 `archive/countdell-261113-pull` 原本指的 `19808ad` 沒有別的 ref，先另存成 `archive/countdell-261113-pull-2`；這個 tag 改指舊的 `countdell`（`07f8fda`）。
  本機 `main` 從 `49cf1fc` 移到 `09705e3`；`countdell` 的 3 個 commit rebase 上去，成為 `17daa2d`、`fd45f27` 與 `b648476`。
- 衝突：本節 2026-11-13 兩邊都加了紀錄；兩邊都留，`m1` 那筆在上面。
- `gen_config.py` 印出 unchanged；`gen_config.py --check`、`check_tasks.py` 與 `check_chores.py` 都是 PASS。
  這個 clone 沒有 `.venv`，所以新快照以 `{python}` 執行的 script 還不能在這裡跑；系統的 Python 有 click 8.3.0，`requirements.txt` 要的是 8.4.2。

- `m1` 這台：拿進 `countdell` 的 8 個快照，`04a90cc` 到 `49cf1fc`（[[Task 103]] 到 [[Task 113]]），變動 57 個檔，掃描 `nothing found`。
  舊的 `m1`（`470e461`）存成 tag `archive/m1-261113-pull`；本機 `main` 從 `593cb10` 移到 `49cf1fc`。
  rebase 停在第 7 個 commit：`m1` 開頭幾個 commit 用的 Task 104 到 107 和 `countdell` 的同號 task 撞在一起，到最後一個 commit 才改名為 114 到 117。
  經使用者同意改做 squash：`git rebase --abort`，再以 `git merge --squash 470e461` 把 18 個 commit 的淨改動做成一個 commit（`3db4156`），原本的 commit 留在那個 tag。
  衝突都兩邊留：`chore-summary.md` 2026-11-10 的兩筆發佈紀錄，`1cd81c2` 之後的 `593cb10` 在前；`CHANGES.md` 合成一節 2026-11-13 與一節 2026-11-12，`countdell` 的條目在前；`task-summary.md` 的 117 到 114 放在 113 之上。
  新快照改用 `gen_config.py`：建了本機的 `config.local.yaml`（`wikiDir` 照舊、`workBranch: m1`），重新產生的 `config.yaml` 只多了註解與 `workBranches`、`workBranch`。
  `gen_config.py --check`、`check_tasks.py` 與 `check_chores.py` 都是 PASS，`incoming` 印出 `nothing to pull`。
- 在 `countdell` 的第二次：拿進 `devbox` 發佈的三個快照 `8e9e9d1`（[[Task 108]]、[[Task 109]]）、`b16b300`（[[Task 110]]、[[Task 111]]、[[Task 112]]）與 `49cf1fc`（[[Task 113]]），變動 50 個檔，作者與 committer 是 CountChu，`incoming` 的掃描是 `nothing found`。
  開始之前，經使用者同意還原 `dashboard/task-summary.md` 在 16:42 只補空白的表格對齊（`git diff -w` 沒有別的差異），它不是 commit 的改動。
  經使用者同意，舊的 `countdell`（`19808ad`）存成 tag `archive/countdell-261113-pull`；這個 tag 原本指的 `1a26674` 沒有別的 ref，下面那筆紀錄引用它，所以另存成 `archive/countdell-261113-pull-1`。
  本機 `main` 從 `2f07db8` 移到 `49cf1fc`；`countdell` 的 2 個 commit rebase 上去，成為 `dfad4d2` 與 `ec47bbb`。
- 衝突：`### publish-gestalt` 的 2026-11-13 兩邊又都加了紀錄；照上次使用者的決定兩邊都留，`countdell` 發佈 `2f07db8` 那筆照時間放在 `devbox` 的第三次與第二次發佈之間。
- 照 [[clone-gestalt]] 第 5 步寫這台的 `config.local.yaml`：`wikiDir` 與原本的 `config.yaml` 相同，`workBranch` 是 `countdell`，它已經在 `config.shared.yaml` 的 `workBranches`；`gen_config.py` 重新產生 `config.yaml`。
  `gen_config.py --check`、`check_tasks.py` 與 `check_chores.py` 都是 PASS。
- 在 DevBox 的 `devbox` 做：拿進 `countdell` 發佈的快照 `2f07db8`（SkillsGestalt 2026-11-13），變動 1 個檔，是 `chore-summary.md` 的執行紀錄；作者與 committer 是 CountChu，`incoming` 的掃描是 `nothing found`。
  經使用者同意，舊的 `devbox`（`44a3890`）存成 tag `archive/devbox-261113-pull`；本機 `main` 從 `5e7a102` 移到 `2f07db8`；`devbox` 的 2 個 commit rebase 上去，沒有衝突，成為 `1b10a06` 與 `fd9a3e7`。
  `### publish-gestalt` 的 2026-11-13 自動合併：`devbox` 的 2 筆在上面，`countdell` 發佈 `9b7b872` 那 1 筆在下面。
  `git diff main devbox` 只有這次與第二次發佈的執行紀錄；這個 clone 的 `external/` 不在 git。
  `gen_agents_md.py` 印出 unchanged，`check_tasks.py` 與 `check_chores.py` 都是 PASS，`incoming` 印出 `nothing to pull`。
- 在 `countdell` 的 clone 做：拿進 DevBox 的 `devbox` 發佈的兩個快照 `7f62c8a`（[[Task 105]]）與 `5e7a102`（[[Task 106]]、[[Task 107]]：commit 訊息不寫 `Co-Authored-By`），變動 10 個檔，作者與 committer 是 CountChu，`incoming` 的掃描是 `nothing found`。
  經使用者同意，舊的 `countdell`（`1a26674`）存成 tag `archive/countdell-261113-pull`；本機 `main` 從 `9b7b872` 移到 `5e7a102`；`countdell` 的 2 個 commit rebase 上去，成為 `690e978` 與 `cd8adc8`。
- 衝突：`dashboard/chore-summary.md` 的 `### publish-gestalt` 兩邊都加了 2026-11-13 的紀錄；照使用者的決定兩邊都留，`devbox` 那 2 筆放上面，`countdell` 發佈 `9b7b872` 那 1 筆放下面。
- `gen_agents_md.py --check`、`check_tasks.py` 與 `check_chores.py` 都是 PASS；這個 clone 沒有設 `core.autocrlf`，`git ls-files --eol` 是 `i/lf w/lf`，所以 [[Task 105]] 的修正這裡不需要。
  從這次起，這個 clone 的 commit 也不寫 `Co-Authored-By`。

#### 2026-11-10

- 在公開 repo 的 clone 上做，work branch 是 `countdell`：拿進 `m1` 發佈的快照 `1cd81c2`（SkillsGestalt 2026-11-10），變動 133 個檔，作者與 committer 是 CountChu，`incoming` 的掃描是 `nothing found`。
  經使用者同意，舊的 `countdell`（`9c168fb`）存成 tag `archive/countdell-261110-pull`；本機 `main` 從 `8f47eda` 移到 `1cd81c2`；`countdell` 的 2 個 commit rebase 上去，沒有衝突，成為 `6e23485` 與 `5e8b1b9`，所以上面 2026-11-09 那筆的 `ba9039a` 現在只在這個 tag。
  這個 clone 沒有不公開的路徑在 git 裡，`git diff main countdell` 只有 2026-11-09 第二次發佈的紀錄；`gen_agents_md.py` 印出 unchanged，`check_tasks.py` 與 `check_chores.py` 都是 PASS。
  新快照把 tw-keep-english.md 換成 261110，所以 [[keep-english]] 該做了。
- 在 `countdell` 的第二次：拿進 `m1` 發佈的快照 `593cb10`（[[Task 101]]：Dropbox 不同步 `.git`，兩個 chore 最後加上 bundle 備份），變動 5 個檔，作者與 committer 是 CountChu，`incoming` 的掃描是 `nothing found`。
  經使用者同意，舊的 `countdell`（`2896027`）存成 tag `archive/countdell-261110-pull`；這個 tag 原本指的 `9c168fb` 沒有別的 ref，所以另存成 `archive/countdell-261110-pull-1`，和 `archive/countdell-261109-1` 的做法相同。
  本機 `main` 從 `94db4c4` 移到 `593cb10`；`countdell` 的 2 個 commit rebase 上去，沒有衝突，成為 `08fe78b` 與 `ad6b6d9`。
  `gen_agents_md.py --check`、`check_tasks.py` 與 `check_chores.py` 都是 PASS；repo 在 2026-11-10 從 OneDrive 搬到 `WorkArea\Innovation`，不在 Dropbox，bundle 仍照新步驟做在 `..\SkillsGestalt.bundle`。
- 拿進 `countdell` 發佈的兩個快照 `bb7eca1` 與 `8f47eda`（SkillsGestalt 2026-11-09）：變動 137 個檔，作者與 committer 是 CountChu，`incoming` 的掃描是 `nothing found`。
  經使用者同意，舊的 `m1`（`a04f0d1`）存成 tag `archive/m1-261110-pull`；本機 `main` 從 `1b41f68` 移到 `8f47eda`；`m1` 的 157 個 commit rebase 上去。
  開始之前，經使用者同意還原 `tasks/Task 97.md` 在 2026-11-06 只補空白的表格對齊，並移除 `.git/rebase-merge`，它是 2026-10-31 留下的空目錄。
- 衝突：`dashboard/chore-summary.md` 與 `CHANGES.md` 兩邊都留，照日期排；`tw-keep-english.md` 與中文版的 Technical words 取聯集，版本改成 261110，所以 [[keep-english]] 該做了。
  `task-rules.md` 與中文版的 Technical words 取聯集，`m1` 新加的 topic 規則照八章寫成 `7. 知識` 與 `8. 日誌`。
- 新快照把 task 改成八章：只在 `m1` 上的 13 份 Task 100 照 CHANGES.md 改好，`2. 結論` 寫 `—`（`72f88dc`）。
- `git diff main m1` 仍有 `external/` 與 `skill-groups/external/`；`gen_agents_md.py --check` 要用 `.venv` 的 python，它與 `check_tasks.py`、`check_chores.py` 都是 PASS。
- 第二次：`countdell` 又發佈了只有執行紀錄的 `b080dc7`；照使用者的決定只拿進來、不發佈，免得兩台互相發佈只有紀錄的快照。
  開始前發現 `.git/rebase-merge` 又出現：內容是早上那次 rebase 停在 128/157 時的狀態，那次 rebase 早已做完，應是 Dropbox 放回的舊副本；經使用者同意搬到 scratchpad，沒有執行 `git rebase --abort`，因為它會把 `m1` 拉回 `a04f0d1`。
  舊的 `m1`（`21c88b7`）存成 tag `archive/m1-261110-pull-2`；本機 `main` 從 `1cd81c2` 移到 `b080dc7`；`m1` 的 2 個 commit rebase 上去，沒有衝突。
  `git diff main m1` 仍有 `external/` 與 `skill-groups/external/`；`gen_agents_md.py --check`、`check_tasks.py` 與 `check_chores.py` 都是 PASS，`incoming` 印出 `nothing to pull`。
- 第三次：拿進 `countdell` 的 `94db4c4`（[[Task 102]]：`publish_snapshot.py` 可以由 `config.yaml` 的 `publish:` 設定），變動 9 個檔，掃描 `nothing found`。
  舊的 `m1`（`62e1082`）存成 tag `archive/m1-261110-pull-3`；本機 `main` 從 `b080dc7` 移到 `94db4c4`；`m1` 的 4 個 commit rebase 上去。
  衝突：`chore-summary.md` 的 `### publish-gestalt` 兩邊在同一天的段落各加一筆，兩筆都留，`b080dc7` 在前；`task-summary.md` 兩列都留，Task 102 在前。
  `publish-gestalt.md` 與 `pull-gestalt.md` 自動合併，和 `94db4c4` 相比只多了 [[Task 101]] 的 bundle 那一步。
  `gen_agents_md.py --check`、`check_tasks.py` 與 `check_chores.py` 都是 PASS，`incoming` 印出 `nothing to pull`。

#### 2026-11-02

- 在公開 repo 的 clone 上做，work branch 是 `countdell`：`incoming` 列出新快照 `1b41f68`（SkillsGestalt 2026-11-02），變動 295 個檔，作者與 committer 是 CountChu，掃描 `nothing found`。
  經使用者同意，舊的 `countdell`（`7d0dcd9`）存成 tag `archive/countdell-261102-pull`；本機 `main` 從 `65c25e5` 移到 `1b41f68`；`countdell` 的 2 個 commit rebase 上去，沒有衝突。
- rebase 過來的 4765af0 發佈紀錄自成一個 `#### 2026-10-31`，併進 `### publish-gestalt` 同一天的段落，放在 `65c25e5` 與 `93b4e1e` 兩筆之間，並註明它後來換成 `4d2c5db`。
- 新快照把 `.github/` 改名為 `skill-groups/`：本機的 `config.yaml` 的 `skillGroups` 跟著改；`gen_agents_md.py` 重新產生 AGENTS.md 與 CLAUDE.md，沒有變動。
  這個 clone 的 `external/` 不在 git，所以 `git diff main countdell` 沒有不公開的路徑。
- `incoming` 印出 `nothing to pull`；`gen_agents_md.py --check`、`check_tasks.py` 與 `check_chores.py` 都是 PASS。

#### 2026-10-31

- 第一次，在 [[Task 89]] 照手動步驟做：GitHub 的 `main` 有另一台電腦從 `countdell` 發佈的 `4765af0`，作者與 committer 是工作的身分。
  經使用者同意，在本機做出同樣檔案、訊息與時間、作者改成 CountChu 的 `4d2c5db`，以 `--force-with-lease` 換掉 GitHub 上的 `4765af0`。
- 本機 `main` 從 `93b4e1e` 移到 `4d2c5db`；舊的 `m1`（`e0365fc`）存成 tag `archive/m1-261031-pull`；`m1` 的 3 個 commit rebase 到 `4d2c5db` 上，沒有衝突；`external/` 與 `skill-groups/external/` 仍在。
- 新快照把 task 改成七章：只在 `m1` 上的 [[Task 89]] 插入 `6. 知識`；CLAUDE.md 重新產生。

### publish-gestalt

#### 2026-12-19

- 在 `m1` 做：先做 [[pull-gestalt]]，拿進 `countdell` 的 `3d13a25`，本機的 Task 233、234、235 改號成 [[Task 252]]、[[Task 253]]、[[Task 254]]。
  第一次 `check` 有 1 筆 `[FIND]`：`apps/DodoCtl/docs/History.md` 記下的 python 路徑有家目錄與一個 Forge 的名稱；照第 2 步改成 `<the Forge>/.venv/bin/python3`，commit 一次（`3d02410d`），再 `check` 是 `nothing found`。
  以 `m1` 的 `3d02410d` 做出快照 `b78d924`，接在 `3d13a25` 之後，推到 `main`；變動 325 個檔、129 個 commit，摘要寫了取消 run step N、DodoCtl 交給 imp-app、recheck-skills 與它的排程、check-skill 的準則與缺陷，與改號。
  `publish` 的掃描是 `nothing found`；訊息有一段英文摘要，沒有 `Co-Authored-By`。
  `m1` 從 `b78d924` 重新開始（`1985208b`），舊的歷史在 `archive/m1-261219`。
  `gh` 確認：GitHub 的 `main` 是 `b78d924`，前一個是 `3d13a25`，共 45 個 commit，作者是 `CountChu`；tree 有 940 項，沒有截斷，沒有排除的路徑。
- 在 `countdell` 做：`incoming` 印出 `nothing to pull`，`main` 已在 `2a44789`。
  第一次 `check` 有 43 筆 `[FIND]`，大多在 [[Task 235]]：一個 Forge 與它的 vault 的名稱；照第 2 步改成一般說法（`ffc2f70`），再跑 `check` 是 `nothing found`。
  以 `countdell` 的 `ffc2f70` 做出快照 `3d13a25`，接在 `2a44789` 之後，推到 `main`；變動 20 個檔、11 個 commit，是 [[Task 233]]（「不算知識」的 `####` section）、[[Task 234]]（write-topic 的 `source: Task N`）、[[Task 235]]（chore write-task-knowledge）與執行紀錄；沒有給 `--co-author`。
  `countdell` 從 `3d13a25` 重新開始（`12a9985`），舊的歷史在 `archive/countdell-261219`。
  這台沒有 `gh`，用 git 確認：`git ls-remote` 的 `main` 是 `3d13a25`，只比 `2a44789` 多 1 個 commit，作者是 `CountChu`，訊息沒有 `Co-Authored-By`；`main` 的 tree 沒有排除的路徑。

#### 2026-12-12

- 在 `m1` 做：先做 [[pull-gestalt]]，拿進 `countdell` 的 `9bbd4f7`，本機的 Task 230 改號成 [[Task 232]]。
  以 `m1` 的 `1414b809` 做出快照 `2a44789`，接在 `9bbd4f7` 之後，推到 `main`；變動 38 個檔、19 個 commit，是 [[Task 232]]（explain-findings 的 review page 與 `review_server.js`）、[[Task 184]]（gen-skill、check-skill、reduce-md、imp-app、chinese 與 README template）與執行紀錄。
  `check` 與 `publish` 的掃描都是 `nothing found`；訊息有一段英文摘要，沒有 `Co-Authored-By`。
  `m1` 從 `2a44789` 重新開始（`087403b7`），舊的歷史在 `archive/m1-261212`，指著 `1414b809`。
  `gh` 確認：GitHub 的 `main` 是 `2a44789`，前一個是 `9bbd4f7`，共 43 個 commit，作者是 `CountChu`；tree 有 901 項，沒有截斷，沒有排除的路徑。
- 在 `countdell` 做：先做 [[pull-gestalt]]，拿進 `m1` 的 `3d2f419`；之後 `incoming` 印出 `nothing to pull`。
  第一次 `check` 有 12 筆 `[FIND]`，都在 [[Task 230]] 與 [[Task 231]]：一個 Forge 的名稱；照第 2 步改成「一個 Forge」或「那個 Forge」，各 commit 一次（`cdf63e8`、`6f5f482`），再跑 `check` 是 `nothing found`。
  以 `countdell` 的 `6f5f482` 做出快照 `9bbd4f7`，接在 `3d2f419` 之後，推到 `main`；變動 9 個檔，是 [[Task 230]]（表格裡 `\|` 的 wikilink）、[[Task 231]]（rule 28 的子表）與執行紀錄；沒有給 `--co-author`。
  `countdell` 從 `9bbd4f7` 重新開始（`9e9296f`），舊的歷史在 `archive/countdell-261212`。
  這台沒有 `gh`，用 git 確認：`git ls-remote` 的 `main` 是 `9bbd4f7`，只比 `3d2f419` 多 1 個 commit，作者是 `CountChu`，訊息沒有 `Co-Authored-By`；`origin/main` 的 tree 沒有排除的路徑。

#### 2026-12-10

- 在 `m1` 再做一次：先做 [[pull-gestalt]]，拿進 `countdell` 的 `be4d25a` 與 `cbc4a42`。
  以 `m1` 的 `5d694037` 做出快照 `3d2f419`，接在 `cbc4a42` 之後，推到 `main`；變動 1 個檔，是 `9c79b03` 發佈與本日第二次 pull 的執行紀錄。
  `check` 與 `publish` 的掃描都是 `nothing found`；訊息有一段英文摘要，沒有 `Co-Authored-By`。
  `m1` 從 `3d2f419` 重新開始（`b074c58`），舊的歷史在 `archive/m1-261210-1`，指著 `5d694037`。
  `gh` 確認：GitHub 的 `main` 是 `3d2f419`，前一個是 `cbc4a42`，共 41 個 commit；tree 有 896 項，沒有截斷，沒有排除的路徑。
- 在 `countdell` 的第二次：先做 [[pull-gestalt]]，`incoming` 印出 `nothing to pull`。
  第一次 `check` 有 30 筆 `[FIND]`，都在 [[Task 227]]：一個 Forge 的名稱、它在 ADO 的 commit 連結與它的 vault 的 Obsidian 連結；照第 2 步改成「一個 Forge」或「那個 Forge」，commit 只留短 hash（`0f4aca4`），再跑 `check` 是 `nothing found`。
  以 `countdell` 的 `0f4aca4` 做出快照 `cbc4a42`，接在 `be4d25a` 之後，推到 `main`；變動 24 個檔、15 個 commit，是 [[Task 227]]（「6. 知識」的新格式與 check_tasks.py 的規則 31）、[[Task 228]]、[[Task 229]]（common 的 skill 測試在 Windows 上通過）與執行紀錄；沒有給 `--co-author`。
  `countdell` 從 `cbc4a42` 重新開始（`cf306e4`），舊的歷史在 `archive/countdell-261210-1`。
  這台沒有 `gh`，用 git 確認：`git ls-remote` 的 `main` 是 `cbc4a42`，只比 `be4d25a` 多 1 個 commit，作者是 `CountChu`，訊息沒有 `Co-Authored-By`；`origin/main` 的 tree 沒有排除的路徑。
- 在 `countdell` 做：先做 [[pull-gestalt]]，拿進 `m1` 的 `9c79b03`；之後 `incoming` 印出 `nothing to pull`，`check` 與 `publish` 的掃描都是 `nothing found`，沒有給 `--co-author`。
  變動只有執行紀錄，使用者仍要發佈：以 `countdell` 的 `687ca30` 做出快照 `be4d25a`，接在 `9c79b03` 之後，推到 `main`；變動 1 個檔，是 2026-12-09 發佈與本日 pull 的執行紀錄。
  `countdell` 從 `be4d25a` 重新開始（`2eae7f1`），舊的歷史在 `archive/countdell-261210`。
  這台沒有 `gh`，用 git 確認：`git ls-remote` 的 `main` 是 `be4d25a`，只比 `9c79b03` 多 1 個 commit，作者是 `CountChu`，訊息沒有 `Co-Authored-By`；`origin/main` 的 tree 沒有排除的路徑。
- 在 `m1` 做：先做 [[pull-gestalt]]，拿進 `countdell` 的 `c5ca056`，它的 Task 213 改成 Task 226。
  以 `m1` 的 `643a8ee2` 做出快照 `9c79b03`，接在 `c5ca056` 之後，推到 `main`；變動 214 個檔、110 個 commit，主要是 [[Task 217]] 的名字改用檔名、[[Task 221]] 的 template 預設沒有 `run step N`、[[Task 207]]、[[Task 214]] 與 [[Task 216]] 的 checker 缺陷、[[Task 220]] 的 explain-findings 與 [[Task 225]] 的 imp-dodo-ctl。
  `check` 與 `publish` 的掃描都是 `nothing found`；訊息有五段英文摘要，沒有 `Co-Authored-By`。
  `m1` 從 `9c79b03` 重新開始（`de6da994`），舊的歷史在 `archive/m1-261210`。
  `gh` 確認：GitHub 的 `main` 是 `9c79b03`，前一個是 `c5ca056`，共 38 個 commit；tree 有 893 項，沒有截斷，沒有排除的路徑。

#### 2026-12-09

- 在 `countdell` 做：先做 [[pull-gestalt]]，`incoming` 印出 `nothing to pull`；`check` 與 `publish` 的掃描都是 `nothing found`，沒有給 `--co-author`。
  以 `countdell` 的 `31b477f` 做出快照 `c5ca056`，接在 `267e797` 之後，推到 `main`；變動 3 個檔，是 [[Task 226]]（這台當時的編號是 Task 213）的建立，以及 2026-12-01 發佈與 2026-12-03 pull 的執行紀錄。
  前兩次 `publish` 的 push 被 GitHub 拒絕：這台的 `credential.helper` 是 `store`，存的 token 已失效；程式都把 `main` 移回 `267e797`，`countdell` 不動。
  使用者清掉舊的 token，把 `credential.helper` 改成 `manager`，以 `git credential-manager github login` 登入 `CountChu`，第三次推上去。
  `countdell` 從 `c5ca056` 重新開始（`2e96db7`），舊的歷史在 `archive/countdell-261209`。
  這台沒有 `gh`，用 git 確認：`git ls-remote` 的 `main` 是 `c5ca056`，只比 `267e797` 多 1 個 commit，作者是 `CountChu`，訊息沒有 `Co-Authored-By`；`origin/main` 的 tree 沒有排除的路徑。

#### 2026-12-03

- 在 `m1` 做：先做 [[pull-gestalt]]，`incoming` 印出 `nothing to pull`。
  以 `m1` 的 `3602386d` 做出快照 `267e797`，接在 `961903f` 之後，推到 `main`；變動 109 個檔、43 個 commit，主要是 [[Task 204]] 禁止同名的 skill 與 chore、[[Task 212]] 的 skill build-bundle、[[Task 139]] 的 criterion 4.8，以及 [[Task 199]]、[[Task 200]]、[[Task 201]]、[[Task 202]]、[[Task 206]] 與 [[Task 209]] 的修正。
  `check` 與 `publish` 的掃描都是 `nothing found`；訊息有四段英文摘要，沒有 `Co-Authored-By`。
  `m1` 跟著從 `267e797` 重新開始（`5429f253`），舊的在 tag `archive/m1-261203`，指著 `3602386d`。
  GitHub 上確認：`main` 有 36 個 commit，最新的是 `267e797`，tree 是本機做出的 `51f608a`，834 個檔裡沒有排除的路徑。

#### 2026-12-02

- 在 `m1` 做：先做 [[pull-gestalt]]，拿進 `countdell` 的 `96332b9`（`bcfd88e0`）。
  以 `m1` 的 `bcfd88e0` 做出快照 `961903f`，接在 `96332b9` 之後，推到 `main`；變動 135 個檔、26 個 commit，主要是 [[Task 175]] 的規則 43 與三個 skill、[[Task 177]] 的 AppDock 與封存 imp-home、[[Task 198]] 與 [[Task 203]] 的 AGENTS，以及 [[Task 205]]。
  `check` 與 `publish` 的掃描都是 `nothing found`；訊息有三段英文摘要，沒有 `Co-Authored-By`。
  `m1` 跟著從 `961903f` 重新開始（`76a920f1`），舊的在 tag `archive/m1-261202`，指著 `bcfd88e0`。
  GitHub 上確認：`main` 有 35 個 commit，最新的是 `961903f`，tree 是本機做出的 `c44512e`，804 個檔裡沒有排除的路徑。

#### 2026-12-01

- 在 `countdell` 的第二次：先做 [[pull-gestalt]]，`incoming` 印出 `nothing to pull`；`check` 與 `publish` 的掃描都是 `nothing found`，沒有給 `--co-author`。
  以 `countdell` 的 `9fd0ef1` 做出快照 `96332b9`，接在 `0b35f9f` 之後，推到 `main`；變動 3 個檔，是 [[Task 196]] 的 Windows 驗證與執行紀錄。
  `countdell` 從 `96332b9` 重新開始（`68717ae`），舊的歷史在 `archive/countdell-261201-1`。
  這台沒有 `gh`，用 git 確認：`git ls-remote` 的 `main` 是 `96332b9`，只比 `0b35f9f` 多 1 個 commit；`origin/main` 的 tree 沒有排除的路徑。
- 在 `m1` 做：先做 [[pull-gestalt]]，`incoming` 印出 `nothing to pull`。
  以 `m1` 的 `8d72461` 做出快照 `0b35f9f`，接在 `ce6d123` 之後，推到 `main`；變動 84 個檔、19 個 commit，主要是 [[Task 187]] 的 `.gitattributes` 與 script 寫 LF，以及 [[Task 92]]、[[Task 183]] 與 [[Task 177]] 的 AppDock。
  `check` 與 `publish` 的掃描都是 `nothing found`；訊息有三段英文摘要，沒有 `Co-Authored-By`。
  `m1` 跟著從 `0b35f9f` 重新開始（`3cca445`），舊的在 tag `archive/m1-261201`，指著 `8d72461`。
  GitHub 上確認：`main` 有 33 個 commit，最新的是 `0b35f9f`，tree 是本機做出的 `d534cba`，698 個檔裡沒有排除的路徑，有 `.gitattributes`。
- 在 `countdell`：先做 [[pull-gestalt]]，拿進 `m1` 的 `84f4e10`（`fb54c22`）。
  `check` 在 `CHANGES.md` 與 [[Task 193]]、[[Task 194]]、[[Task 195]] 找到一個 Forge 的名稱 20 處，改成一般的說法再 commit（`74be2ea`）；之後 `check` 與 `publish` 的掃描都是 `nothing found`，沒有給 `--co-author`。
  以 `74be2ea` 做出快照 `ce6d123`，接在 `84f4e10` 之後，推到 `main`；變動 31 個檔，是 [[Task 191]] 的第二部分、[[Task 193]]、[[Task 194]]、[[Task 195]] 與執行紀錄。
  `countdell` 從 `ce6d123` 重新開始（`347ce89`），舊的歷史在 `archive/countdell-261201`。
  這台沒有 `gh`，用 git 確認：`git ls-remote` 的 `main` 是 `ce6d123`，只比 `84f4e10` 多 1 個 commit；`origin/main` 的 tree 沒有排除的路徑。

#### 2026-11-30

- 在 `m1` 的第四次：先做 [[pull-gestalt]]，`incoming` 印出 `nothing to pull`。
  以 `m1` 的 `0556be9` 做出快照 `84f4e10`，接在 `441db91` 之後，推到 `main`；變動 81 個檔、14 個 commit，主要是 [[Task 186]] 的兩份 skill template 變短，common 的 20 個 skill 刪掉同樣的句子。
  `check` 與 `publish` 的掃描都是 `nothing found`；訊息有兩段英文摘要，沒有 `Co-Authored-By`。
  `m1` 跟著從 `84f4e10` 重新開始（`f889273`）；`archive/m1-261130` 改指 `0556be9`，它原本指的 `1577016` 沒有別的 tag 保留，另存成 `archive/m1-261130-2`。
  GitHub 上確認：`main` 有 31 個 commit，最新的是 `84f4e10`，tree 是本機做出的 `a06afee`，674 個檔裡沒有排除的路徑。
- 在 `countdell` 的第四次：以 `3168647` 做出快照 `441db91`，接在 `3910171` 之後，推到 `main`；變動 6 個檔，是 [[Task 191]] 的第一部分（`3aa9dc7`）、[[Task 192]] 與執行紀錄。
  `check` 與 `publish` 的掃描都是 `nothing found`；發佈前把 `4aa0723` 另存成 tag `archive/countdell-261130-3`。
  `check` 之後、發佈之前，另一個 session 以 `1d7fc22` commit 了 [[Task 191]] 的第二部分，所以程式不讓 `countdell` 重新開始，它留著原本的歷史，`archive/countdell-261130` 仍指 `4aa0723`；`1d7fc22` 下次發佈。
  用 git 確認：`git ls-remote` 的 `main` 是 `441db91`，只比 `3910171` 多 1 個 commit；`origin/main` 的 tree 沒有排除的路徑，也沒有那個 Forge 與那位同事的名字。
- 在 `countdell` 的第三次：以 `4aa0723` 做出快照 `3910171`，接在 `287419e` 之後，推到 `main`；變動 21 個檔，是 [[Task 189]]、[[Task 190]] 與執行紀錄。
  發佈前，經使用者同意，把 Task 189 與 Task 190 裡一個 Forge 的名稱、一位同事的名字與測試機的細節改成一般的說法，再分兩次 commit（`c8bfb6a`、`4aa0723`）；`check` 與 `publish` 的掃描都是 `nothing found`。
  發佈前把 `34c39b9` 另存成 tag `archive/countdell-261130-2`，因為下面一筆引用它；發佈後 `archive/countdell-261130` 改指 `4aa0723`，`countdell` 從 `3910171` 重新開始（`4c346f7`）。
  用 git 確認：`git ls-remote` 的 `main` 是 `3910171`，只比 `287419e` 多 1 個 commit；`origin/main` 的 tree 沒有排除的路徑。
  另外找到 write-note 的 `SKILL.md` 有 4 處以一位同事的名字當例子，是之前的快照就公開的，這次沒有改。
- 在 `countdell` 的第二次：以 `34c39b9` 做出快照 `287419e`，接在 `f8cab8e` 之後，推到 `main`；變動 29 個檔，是 [[Task 188]] 與執行紀錄。
  第一次 `check` 有 25 筆 `[FIND]`，都是關鍵字檔裡一個 Forge 的名稱，在 Task 188、它在摘要表的列與 CHANGES.md 的一則；照第 2 步改成「一個 Forge」或「那個 Forge」並 commit（`34c39b9`），再跑 `check` 是 `nothing found`。
  發佈前把 `a6a4d64` 另存成 tag `archive/countdell-261130-1`，因為下面一筆引用它；發佈後 `archive/countdell-261130` 改指 `34c39b9`，`countdell` 從 `287419e` 重新開始（`5581fa8`）。
  用 git 確認：`git ls-remote` 的 `main` 是 `287419e`，只比 `f8cab8e` 多 1 個 commit；`origin/main` 的 tree 沒有排除的路徑，也沒有那個名稱。
- 在 `countdell` 做：以 `a6a4d64` 做出快照 `d5cee9d`，接在 `0e74642` 之後，推到 `main`；變動 12 個檔，是 [[Task 185]]、write-note 的 `>Note:` 與執行紀錄。
  先做 [[pull-gestalt]]，`incoming` 印出 `nothing to pull`；`check` 與 `publish` 的掃描都是 `nothing found`，沒有給 `--co-author`。
  `countdell` 跟著從 `d5cee9d` 重新開始（`60a1278`），舊的在 tag `archive/countdell-261130`。
  用 git 確認：`git ls-remote` 的 `main` 是 `d5cee9d`，只比 `0e74642` 多 1 個 commit，作者是 CountChu；`origin/main` 的 tree 沒有排除的路徑。
- 先做 [[pull-gestalt]]：`incoming` 印出 `nothing to pull`。
- 第一次 `check` 有 3 筆 `[FIND]`：`hooks.md`、它的 twin 與 `test_hooks.py` 裡 rule 2 的錯例 `noreply@anthropic.com`，是公開的 no-reply 地址，屬於誤報。
  照第 2 步改允許清單、不改內容：`publish_snapshot.py` 的 email 掃描以 `NOREPLY` 跳過 `noreply@` 或 `no-reply@` 開頭的地址（`ebbeb97`），再跑 `check` 是 `nothing found`。
- 以 `m1` 的 `ebbeb97` 做出快照 `1789fbb`，接在 `d172df6` 之後，推到 `main`；變動 525 個檔，新增 240、修改 274、刪除 8、改名 3，約 500 個 commit。
  主要是規則盤點與改成 script 的 check（[[Task 158]]）、hook 搬到 `skill-groups/common/hooks`、`locate.py` 取代 AGENTS.md 的 skill 表（[[Task 181]]）、新的 spike（[[Task 178]]）與 reduce-md skill（[[Task 182]]）、imp-app 的四次試跑與 History.md（[[Task 162]]），以及 Forge 的三個 chore（[[Task 166]]）。
  `check` 與 `publish` 的掃描都是 `nothing found`；訊息有五段英文摘要，沒有 `Co-Authored-By`。
  `m1` 跟著從 `1789fbb` 重新開始（`f9320e0`），舊的在 tag `archive/m1-261130`。
  GitHub 上確認：`main` 有 24 個 commit，最新的是 `1789fbb`，tree 是本機做出的 `d800572`，664 個檔裡沒有排除的路徑。
- 同一天第二次發佈：`incoming` 又印出 `nothing to pull`。
- 以 `m1` 的 `9791307` 做出快照 `0e74642`，接在 `1789fbb` 之後，推到 `main`；變動 28 個檔，新增 1、修改 27，12 個 commit。
  主要是 reduce-md 的兩次試跑：check-md-deps 的 `SKILL.md` 204 → 169 行，imp-app 的 966 → 674 行，以及試跑找到的缺口（[[Task 182]]）；另有 [[Task 181]] 結案與 [[Task 144]] 併入 [[Task 55]]。
  `check` 與 `publish` 的掃描都是 `nothing found`；訊息有三段英文摘要，沒有 `Co-Authored-By`。
  `publish` 時另一個 session 已在 `m1` 加了 `2266497`（[[Task 185]]），所以 `m1` 不重新開始，留著原本的歷史，到下次發佈再重新開始。
  GitHub 上確認：`main` 有 25 個 commit，最新的是 `0e74642`，766 個檔裡沒有排除的路徑。
- 同一天第三次發佈：先做 [[pull-gestalt]]，拿進 `countdell` 的 `d5cee9d`。
- 以 `m1` 的 `1577016` 做出快照 `f8cab8e`，接在 `d5cee9d` 之後，推到 `main`；變動 11 個檔，新增 3、修改 8，12 個 commit。
  主要是 [[Task 186]] 的 Step 2：`SKILL-tmp.md` 從 245 行縮到 171 行；以及檢查換行的 spike 261130.1 與 [[Task 187]]。
  `check` 與 `publish` 的掃描都是 `nothing found`；訊息有三段英文摘要，沒有 `Co-Authored-By`。
  `m1` 從 `f8cab8e` 重新開始（`872f1cc`），tag `archive/m1-261130` 改指這次的舊歷史；它原本指的 `ebbeb97` 另存成 tag `archive/m1-261130-1`，git gc 才不會清掉。
  GitHub 上確認：`main` 有 27 個 commit，最新的是 `f8cab8e`，770 個檔裡沒有排除的路徑。

#### 2026-11-20

- 先做 [[pull-gestalt]]：`incoming` 印出 `nothing to pull`。
- 以 `m1` 的 `8daabe8` 做出快照 `d172df6`，接在 `09705e3` 之後，推到 `main`；變動 385 個檔，新增 116、修改 263、刪除 5、改名 1，共 472 個 commit。
  主要是新的 check-rsdc 與 c4 skill、RSDC 改用 C4 圖（[[Task 132]]）、其餘 skill 改成新格式（[[Task 24]]）、Task-tmp.md 與 task-summary 的三張表，以及 5 個 tag skill 搬到 `skill-groups/archived`。
  `check` 與 `publish` 的掃描都是 `nothing found`；訊息有五段英文摘要，沒有 `Co-Authored-By`。
  `m1` 跟著從 `d172df6` 重新開始（`79c4859`），舊的在 tag `archive/m1-261120`。
  GitHub 上確認：`main` 有 23 個 commit，最新的是 `d172df6`，tree 和本機做出的 `40acc2f` 相同，432 個檔裡沒有排除的路徑。

#### 2026-11-13

- `m1` 這台：先做 [[pull-gestalt]]，拿進 `countdell` 的 `04a90cc` 到 `49cf1fc`；之後以 `m1` 的 `8300307` 做出快照 `09705e3`，接在 `49cf1fc` 之後，推到 `main`；變動 48 個檔，主要是 [[Task 114]] 到 [[Task 117]] 的 check-skill 修正，以及 skill 以 `{python}` 執行 script。
  `check` 與 `publish` 的掃描都是 `nothing found`；訊息有三段英文摘要，照 [[Task 106]] 不加 `--co-author`。
  `m1` 跟著從 `09705e3` 重新開始（`405ed0f`），舊的在 tag `archive/m1-261113`。
  GitHub 上確認：`main` 有 22 個 commit，最新的是 `09705e3`，tree 和本機做出的 `86732ad` 相同，321 個檔裡沒有排除的路徑。
- 第四次發佈：以 `devbox` 的 `828652e` 做出快照 `b16b300`，接在 `8e9e9d1` 之後，推到 `main`；變動 39 個檔，是 [[Task 110]]、[[Task 111]]、[[Task 112]] 與第三次發佈的執行紀錄。
  先做 [[pull-gestalt]]：`incoming` 印出 `nothing to pull`；`check` 與 `publish` 的掃描都是 `nothing found`。
  發佈前把 `c39a780` 存成 tag `archive/devbox-261113-3`，因為下面一筆引用它；發佈後 `archive/devbox-261113` 從 `c39a780` 移到 `828652e`，`devbox` 從 `b16b300` 重新開始（`5381a4e`）。
  用 git 確認：`git ls-remote` 的 `main` 是 `b16b300`；`origin/main` 的 tree 沒有排除的路徑，有 `AGENTS.shared.md` 與 `config.shared.yaml`；快照訊息沒有 `Co-Authored-By` trailer，只有摘要裡說這條規則的一句。
  別台下次 [[pull-gestalt]] 時，`config.local.yaml` 要有 `wikiDir` 與自己的 `workBranch`，不然 `gen_config.py` 以 `2` 結束（[[Task 111]]、[[Task 112]]）。
- 第三次發佈：以 `devbox` 的 `c39a780` 做出快照 `8e9e9d1`，接在 `countdell` 發佈的 `2f07db8` 之後，推到 `main`；變動 28 個檔，是 [[Task 108]]、[[Task 109]] 與這台第二次發佈、pull 的執行紀錄。
  先做 [[pull-gestalt]]：`incoming` 印出 `nothing to pull`。
  第一次 `check` 的掃描找到 [[Task 109]] 裡描述掃描結果的那一行有使用者目錄的路徑，改掉並 commit（`c39a780`）之後，`check` 與 `publish` 都是 `nothing found`。
  `devbox` 跟著從 `8e9e9d1` 重新開始（`029ccba`）；tag `archive/devbox-261113` 從 `31e193e` 移到 `c39a780`。
  發佈後把 `31e193e` 存成 tag `archive/devbox-261113-2`，因為下面一筆與 `fd9a3e7` 的訊息引用它。
  用 git 確認：`git ls-remote` 的 `main` 是 `8e9e9d1`；`origin/main` 的 tree 沒有排除的路徑，有 `config-tmp.yaml`；快照沒有 `Co-Authored-By`。
  別台下次 [[pull-gestalt]] 第 9 步要先照 [[install-gestalt]] 第 5 步寫自己的 `config.local.yaml`（[[Task 109]]）。
- 在 `countdell` 的第二次：以 `countdell` 的 `1d9fc17` 做出快照 `2f07db8`，接在 `5e7a102` 之後，推到 `main`；變動 1 個檔，是 `9b7b872` 的發佈紀錄與本日 [[pull-gestalt]] 的執行紀錄。
  先做 [[pull-gestalt]]，拿進 `devbox` 的 `7f62c8a` 與 `5e7a102`；只有執行紀錄，使用者仍決定發佈；`check` 與 `publish` 的掃描都是 `nothing found`，沒有給 `--co-author`，快照與重新開始的 commit 都沒有 `Co-Authored-By`。
  `countdell` 跟著從 `2f07db8` 重新開始（`11d4e68`），`archive/countdell-261113` 從 `7c80e47` 改指 `1d9fc17`；`7c80e47` 沒有別的 ref，下面那筆紀錄引用它，所以先另存成 tag `archive/countdell-261113-1`。
  這台沒有 `gh`，改用 git 確認：`git ls-remote` 的 `main` 是 `2f07db8`，只比 `5e7a102` 多 1 個 commit，作者是 `CountChu`；`origin/main` 的 tree 沒有排除的路徑。
- 第二次發佈：以 `devbox` 的 `31e193e` 做出快照 `5e7a102`，接在 `7f62c8a` 之後，推到 `main`；變動 8 個檔，是 [[Task 106]]、[[Task 107]] 與第一次發佈的執行紀錄。
  先做 [[pull-gestalt]]：`git fetch` 之後 `incoming` 印出 `nothing to pull`；`check` 與 `publish` 的掃描都是 `nothing found`。
  照 [[Task 106]] 改過的第 4 步，不加 `--co-author`。
  `devbox` 跟著從 `5e7a102` 重新開始（`dd61196`）；同一天第二次發佈，tag `archive/devbox-261113` 從 `a098a95` 移到 `31e193e`。
  發佈前先把 `a098a95` 存成 tag `archive/devbox-261113-1`，因為 [[install-gestalt]] 的執行紀錄引用 `ea4ada9`。
  用 git 確認：`git ls-remote` 的 `main` 是 `5e7a102`，只比 `7f62c8a` 多 1 個 commit，作者是 `CountChu`；`origin/main` 的 tree 沒有排除的路徑；`7f62c8a` 之後的 commit 都沒有 `Co-Authored-By`。
- 第一次從 DevBox 的 clone 發佈，work branch 是 `devbox`：以 `devbox` 的 `a098a95` 做出快照 `7f62c8a`（SkillsGestalt 2026-11-13），接在 `9b7b872` 之後，推到 `main`；變動 4 個檔，是 [[Task 105]] 與 [[install-gestalt]] 第一次的執行紀錄。
  先做 [[pull-gestalt]]：`git fetch` 之後 `incoming` 印出 `nothing to pull`；`check` 與 `publish` 的掃描都是 `nothing found`，發佈前自己查 diff，也沒有主機名稱、帳號名稱或公司的雲端資料夾名稱。
  這台第一次 push，Git Credential Manager 要求登入 GitHub，使用者登入之後程式自己推上去了。
  `devbox` 跟著從 `7f62c8a` 重新開始（`ba712f7`），舊的在 tag `archive/devbox-261113`。
  這台的 `gh` 沒有登入，改用 git 確認：`git ls-remote` 的 `main` 是 `7f62c8a`，只比 `9b7b872` 多 1 個 commit，作者是 `CountChu`；`origin/main` 的 tree 沒有排除的路徑。
- 第一次推上去的快照是 `4235a83`，訊息有 `Co-Authored-By`，因為照第 4 步加了 `--co-author`；使用者要求拿掉。
  經使用者同意，做出同樣 tree、parent、作者與時間、只拿掉這一行的 `7f62c8a`，以 `--force-with-lease` 換掉 GitHub 上的 `4235a83`；`devbox` 重新開始的 commit 也照樣重做（`a35eff1` 換成 `ba712f7`）。
  別台若在這之間拿進了 `4235a83`，下次 [[pull-gestalt]] 的 `incoming` 會印出 `diverged`。
  以後發佈不加 `--co-author`。
- 以 `countdell` 的 `7c80e47` 做出快照 `9b7b872`（SkillsGestalt 2026-11-13），接在 `04a90cc` 之後，推到 `main`；變動 5 個檔，是 [[Task 104]]（新的 chore [[install-gestalt]]，pull-gestalt 指向它）與上次發佈的執行紀錄。
  先做 [[pull-gestalt]]：本機的 `main` 和 `origin/main` 都是 `04a90cc`，`nothing to pull`；`check` 與 `publish` 的掃描都是 `nothing found`。
  沒有給 `--co-author`：使用者不要 commit 訊息有 `Co-Authored-By`。
  `countdell` 跟著從 `9b7b872` 重新開始（`94e838b`），舊的在 tag `archive/countdell-261113`。
  這台沒有 `gh`，改用 git 確認：`git ls-remote` 的 `main` 是 `9b7b872`，作者是 `CountChu`；`origin/main` 的 tree 沒有排除的路徑。

#### 2026-11-12

- 以 `countdell` 的 `00dd814` 做出快照 `04a90cc`（SkillsGestalt 2026-11-12），接在 `593cb10` 之後，推到 `main`；變動 9 個檔，是 [[Task 103]]（skill 與 chore `clean-checkpoints`）。
  本機的 `main` 和 `origin/main` 都是 `593cb10`，不必先做 [[pull-gestalt]]；`check` 與 `publish` 的掃描都是 `nothing found`。
  發佈前自己查 diff，發現 2026-11-10 [[pull-gestalt]] 的執行紀錄寫了公司的雲端資料夾名稱，掃描沒抓到；改掉之後才發佈（`00dd814`）。
  `countdell` 跟著從 `04a90cc` 重新開始（`492602c`），舊的在 tag `archive/countdell-261112`。
  這台沒有 `gh`，改用 git 確認：`git ls-remote` 的 `main` 是 `04a90cc`，只比 `593cb10` 多 1 個 commit；`origin/main` 的 tree 沒有排除的路徑。

#### 2026-11-10

- 第二次（`m1`）：先做 [[pull-gestalt]]，拿進 `countdell` 的 `94db4c4`；之後以 `m1` 的 `0def18d` 做出快照 `593cb10`，接在 `94db4c4` 之後，推到 `main`；變動 5 個檔、4 個 commit，主要是 [[Task 101]]。
  `check` 與 `publish` 的掃描都是 `nothing found`；訊息有兩段英文摘要，照使用者的決定不加 Co-Authored-By。
  `m1` 跟著從 `593cb10` 重新開始（`483b85e`），`archive/m1-261110` 從 `dda8233` 改指 `0def18d`；經使用者同意，早上的歷史另存成 tag `archive/m1-261110-1`（指向 `dda8233`）。
  GitHub 上確認：`main` 有 13 個 commit，最新的是 `593cb10`，tree 和本機做出的 `619f93f` 相同，299 個檔裡沒有排除的路徑。
- 第二次發佈：以 `countdell` 的 `015b0f6` 做出快照 `94db4c4`，接在 `b080dc7` 之後，推到 `main`；變動 9 個檔，是 [[Task 102]]（`publish_snapshot.py` 可以由 `publish:` 設定、`--orphan`）與 [[keep-english]] 261110 稽核。
  先做 [[pull-gestalt]]：本機的 `main` 和 `origin/main` 都是 `b080dc7`，`nothing to pull`；`check` 與 `publish` 的掃描都是 `nothing found`。
  `countdell` 跟著從 `94db4c4` 重新開始（`de150e1`）；同一天第二次發佈，tag `archive/countdell-261110` 從 `65a42e4` 移到 `015b0f6`。
  這台沒有 `gh`，改用 git 確認：`git ls-remote` 的 `main` 是 `94db4c4`，只比 `b080dc7` 多 1 個 commit，作者是 `CountChu`；`origin/main` 的 tree 沒有排除的路徑。
  m1 的 Task 101 還沒發佈，所以快照有 Task 102、沒有 Task 101，`check_tasks.py` 在快照上會報 101 號沒有檔案，直到 m1 發佈。
- 以 `countdell` 的 `65a42e4` 做出快照 `b080dc7`，接在 `1cd81c2` 之後，推到 `main`；變動 1 個檔，是 2026-11-09 第二次發佈與本日 [[pull-gestalt]] 的執行紀錄。
  先做 [[pull-gestalt]]，拿進 `m1` 發佈的 `1cd81c2`；`check` 與 `publish` 的掃描都是 `nothing found`，程式自己推上去了。
  `countdell` 跟著從 `b080dc7` 重新開始（`0a7cf29`），舊的在 tag `archive/countdell-261110`。
  GitHub 上確認：`main` 是 `b080dc7`，只比 `1cd81c2` 多 1 個 commit，沒有排除的路徑，也沒有 `skill-groups/archived/`。
  [[keep-english]] 261110 還沒做，使用者決定先發佈。
- 先做 [[pull-gestalt]]：GitHub 上有 `countdell` 的 `bb7eca1` 與 `8f47eda`，拿進來之後 `m1` 是 `dda8233`。
- 以 `m1` 的 `dda8233` 做出快照 `1cd81c2`，接在 `8f47eda` 之後，推到 `main`；變動 133 個檔，修改 87、新增 15、刪除 31，共 158 個 commit。
  主要是 [[Task 100]] 的 run data：run-data-rules.md 取代 scratch-rules 與 report-yaml-rules，6 個很少用的 skill 搬到 `skill-groups/archived`；其餘是 script 從執行所在的 workspace 找根目錄、task-rules 的 Obsidian URI，以及 keep-English list 261110。
  `check` 與 `publish` 的掃描都是 `nothing found`，快照的作者與 committer 是 `publish_snapshot.py` 的 `IDENTITY`；訊息有五段英文摘要，照使用者的決定不加 Co-Authored-By。
  `m1` 跟著從 `1cd81c2` 重新開始（`871ac1c`），舊的在 tag `archive/m1-261110`；GitHub 上確認：`main` 有 10 個 commit，最新的是 `1cd81c2`，tree 和本機做出的 `6415266` 相同，297 個檔裡沒有排除的路徑。

#### 2026-11-09

- 第二次發佈：以 `countdell` 的 `822e561` 做出快照 `8f47eda`，接在 `bb7eca1` 之後，推到 `main`；變動 2 個檔，是第一次發佈與 [[keep-english]] 261108 稽核的執行紀錄。
  先做 [[pull-gestalt]]：本機的 `main` 和 `origin/main` 都是 `bb7eca1`；`check` 與 `publish` 的掃描都是 `nothing found`。
  這次程式自己推上去了，不必由使用者推。
  `countdell` 跟著從 `8f47eda` 重新開始（`ba9039a`），`archive/countdell-261109` 從 `e7e9684` 改指 `822e561`；經使用者同意，早上的歷史另存成 tag `archive/countdell-261109-1`（指向 `e7e9684`），因為下面那筆紀錄引用它。
  GitHub 上確認：`main` 是 `8f47eda`，只比 `bb7eca1` 多 1 個 commit，沒有排除的路徑。
- 以 `countdell` 的 `e7e9684` 做出快照 `bb7eca1`，接在 `1b41f68` 之後；變動 136 個檔，其中 127 個是 task 改成八章，來自 5 個 commit：task 的八章與 2.
  結論、結論用表格、伺服器上的項目連到它的 URL，以及 tw-keep-english.md 261108。
  先做 [[pull-gestalt]]：本機的 `main` 和 `origin/main` 都是 `1b41f68`，沒有東西要拿進來；`check` 與 `publish` 的掃描都是 `nothing found`，快照的作者與 committer 是 `publish_snapshot.py` 的 `IDENTITY`。
  程式推送失敗：這個 clone 仍沒有 GitHub 的帳號資料，由使用者自己執行 `git push origin main:main`；之後用程式的 `restart_work` 讓 `countdell` 從 `bb7eca1` 重新開始（`4feaeaf`），舊的在 tag `archive/countdell-261109`。
  GitHub 上確認：`main` 是 `bb7eca1`，只比 `1b41f68` 多 1 個 commit，沒有排除的路徑。

#### 2026-11-02

- 以 `m1` 的 `2a2ff3d` 做出快照 `1b41f68`，接在 `65c25e5` 之後，推到 `main`；變動 295 個檔，改名 159、修改 110、新增 23、刪除 3，共 45 個 commit。
  主要是 [[Task 97]] 把 `.github` 搬到 `skill-groups`、把規則搬進 `AGENTS.md`；其餘來自 [[Task 18.8]]、[[Task 27]]、[[Task 41]]、[[Task 41.1]]、[[Task 92]] 到 [[Task 99]]、兩個 task-rules 的修改，以及上次發佈的執行紀錄。
  先做 [[pull-gestalt]]：`incoming` 印出 `nothing to pull`；`check` 與 `publish` 的掃描都是 `nothing found`，快照的作者與 committer 是 `publish_snapshot.py` 的 `IDENTITY`。
  快照的訊息有六段英文摘要；照使用者的決定，這次不加 Co-Authored-By。
  `m1` 跟著從 `1b41f68` 重新開始（`3507e58`），舊的在 tag `archive/m1-261102`；GitHub 上確認：`main` 有 7 個 commit，最新的是 `1b41f68`，tree 和本機做出的 `7f8582e` 相同，313 個檔裡沒有排除的路徑，也沒有舊的 `.github/`。

#### 2026-10-31

- 第二次發佈：以 `m1` 的 `3933273` 做出快照 `65c25e5`，接在 `4d2c5db` 之後，推到 `main`；變動 18 個檔，新增 4、改名 1、修改 13，來自 [[Task 89]]、[[Task 90]]、[[Task 91]]，以及早上那次發佈的執行紀錄。
  先做 [[pull-gestalt]]：`incoming` 印出 `nothing to pull`；`check` 與 `publish` 的掃描都是 `nothing found`，快照的作者與 committer 是 `publish_snapshot.py` 的 `IDENTITY`。
  發佈之前，經使用者同意，把早上的歷史另存成 tag `archive/m1-261031-1`（指向 `b2e967f`）：`archive/m1-261031` 一改指，就有 34 個 commit 沒有任何 ref，其中 14 個 hash 被文件引用，11 個在 CHANGES.md；以後的做法由 [[Task 92]] 決定。
  `m1` 跟著從 `65c25e5` 重新開始（`e1db93c`），`archive/m1-261031` 改指 `3933273`；GitHub 上確認：`main` 有 6 個 commit，最新的是 `65c25e5`，tree 和本機做出的 `450e498` 相同，293 個檔裡沒有排除的路徑。
- 第一次從公開 repo 的 clone 發佈，work branch 是 `countdell`，不是 `m1`：以 `countdell` 的 `96b7534` 做出快照 `4765af0`，接在 `93b4e1e` 之後；變動 124 個檔，其中 108 個是 task 加上「6. 知識」這一章。
  快照 commit 第一次帶有改動的摘要（`--summary-file`），摘要寫的是 10 個 commit 做的事。
  程式推送失敗：這個 clone 沒有 GitHub 的帳號資料，由使用者自己執行 `git push origin main:main`；之後用程式的 `restart_work` 讓 `countdell` 從 `4765af0` 重新開始（`93357d9`），舊的在 tag `archive/countdell-261031`。
  GitHub 上確認：`main` 是 `4765af0`，只比 `93b4e1e` 多 1 個 commit，沒有排除的路徑。
  它的作者是工作的身分，之後由 [[pull-gestalt]] 換成 `4d2c5db`。
- 以 `m1` 的 `b2e967f` 做出快照 `93b4e1e`，接在 `258940e` 之後，推到 `main`；變動 63 個檔，新增 23、改名 3、刪除 1、修改 36，來自 [[Task 26]]、[[Task 79]] 到 [[Task 88]]，以及 keep-english 與上次 publish-github 的執行紀錄。
  `check` 與 `publish` 的掃描都是 `nothing found`。
  `m1` 跟著從 `93b4e1e` 重新開始（`b9933dd`），舊的在 tag `archive/m1-261031`；GitHub 上確認：`main` 有 4 個 commit，最新的是 `93b4e1e`，tree 和本機做出的 `e5c202f` 相同，289 個檔裡沒有排除的路徑。

#### 2026-10-30

- 第一次在 `m1` 與 `main` 的新名稱下發佈：以 `m1` 的 `fb13518` 做出快照 `258940e`，接在 `cba1032` 之後，推到 `main`；變動 6 個檔，是 [[Task 79]] 的改名與重做 `m1`。
  `m1` 跟著從 `258940e` 重新開始（`54647f7`），舊的在 tag `archive/m1-258940e`，後來改名為 `archive/m1-261030`；GitHub 上確認：`main` 有 3 個 commit，267 個檔裡沒有排除的路徑。
- 第一次用程式發佈：以 master 的 `caadd77` 做出快照 `cba1032`，接在 `b2c697a` 之後，推到 `main`；變動 6 個檔，就是本 chore、程式與 [[Task 78]] 完成的那些。
  GitHub 上確認：`main` 有 2 個 commit，266 個檔裡沒有排除的路徑。
- 第一次發佈，在程式寫好之前照 [[Task 78]] 的步驟手動做：以 master 的 `9629f0a` 做出快照 `b2c697a`，建立公開的 repo，推到 `main`。
- 寫好程式之後試跑：`check` 對 master 的 `5c5094a` 是 `nothing found`；對清理之前的 `6cb068b` 找到 101 筆，以 `1` 結束。

### keep-english

#### 2026-12-13

- 清單 261212 版（[[Task 63]] 加上 task、sub task、chore、session、vault、wikilink 與 git 的 4 個詞）：82 對中英對照，4 份中文版有 7 行警告。
  - 「工作階段」指 session：save_step 的 `save_step-tw.md` 2 行，封存的 imp-home `SKILL-tw.md` 1 行。
  - 「雜務」指 chore：compile-skill 的 `SKILL-Compile-tw.md` 1 行。
  - 「規則檔」指 rule doc：仍是 check-skill 的 `checking-criteria-tw.md` 3 行。
- 和 2026-11-27 的 261127 版報告比：3 筆新出現（上面「工作階段」與「雜務」的 3 份），1 筆消失（gen-rsdc-skill `SKILL-tw.md` 的「組件」）。
- 「英文也寫中文」0 行。
- 只列出，沒有改中文版；要不要另開 task 改，由使用者決定。
- 報告：`checkpoints/chores/keep-english/2026-12-13-261212.txt`。

#### 2026-11-27

- 第二次，清單仍是 261127 版（[[Task 173]] 的驗證 run 讓 chinese 加上 component、guard 與 kernel，中文版同日補上）：53 對中英對照，2 份中文版有 6 行警告。
  - 「規則檔」指 rule doc 剩 check-skill 的 `checking-criteria-tw.md` 3 行，其他的已由 [[Task 158.11]] 改掉。
  - 「組件」指 component 是 gen-rsdc-skill 的 `SKILL-tw.md` 3 行；「守衛」與「內核」沒有出現。
- 版本沒有換，所以報告蓋掉同一天的 `2026-11-27-261127.txt`，比的仍是 261116 版：2 筆新出現（上面兩份），2 筆消失（asd-ste 與 gen-skill `README-tw.md` 的「腳本」）。
- 只列出，沒有改中文版；gen-rsdc-skill 的「組件」交給 [[Task 173]] 之後開的 task。

- 清單 261127 版（[[Task 158]] 在 glossary 加上 rule doc 與 rule script）：52 對中英對照，4 份中文版有 6 行警告，全是「規則檔」指 rule doc。
- 和 2026-11-16 的 261116 版報告比：4 筆新出現，2 筆消失。
  新出現的是 asd-ste 的 `SKILL-tw.md` 與 `ste-custom-tw.md`、check-skill 的 `checking-criteria-tw.md`、chinese 的 `SKILL-tw.md` 的「規則檔」。
  消失的是 asd-ste 與 gen-skill `README-tw.md` 的「腳本」。
- 「英文也寫中文」1 行，不算進警告，和上次相同。
- 只列出，沒有改中文版；task 檔另有 25 份、83 處「規則檔」，由 `check_tasks.py` 列出，要不要改由使用者決定。
- 報告：`checkpoints/chores/keep-english/2026-11-27-261127.txt`。

#### 2026-11-16

- 清單 261116 版（[[Task 132.1]] 加上 C4 的 container 與 view）：43 對中英對照，2 份中文版有 5 行警告。
- 和 2026-11-15 的 261115 版報告比：0 筆新出現，17 筆消失；沒有任何中文版用「容器」或「視圖」。
  消失的 17 筆是 [[Task 73]] 與 [[Task 115]] 這段時間改掉的譯法，例如 gen-rsdc-app、gen-rsdc-skill 與 imp-app `SKILL-tw.md` 的「腳本」。
- 剩下的都是 script 的「腳本」：asd-ste `README-tw.md` 3 行、gen-skill `README-tw.md` 2 行；這兩份在工作區有別的 session 還沒 commit 的改動，稽核讀的是工作區。
- 「英文也寫中文」1 行，不算進警告：MermaidView-RSDC-tw.md 的「角色」，和上次相同。
- 只列出，沒有改中文版；要改的仍記在 [[Task 73]]。
- 報告：`checkpoints/chores/keep-english/2026-11-16-261116.txt`。

#### 2026-11-15

- 清單 261115 版（[[Task 133]] 在 glossary 加上「字彙表」）：43 對中英對照，12 份中文版有 87 行警告。
- 程式和本機上一份報告比，那是 2026-11-06 的 261106 版，因為 261110 版的報告只在 `countdell` 的 clone：4 筆新出現，22 筆消失。
  新出現的 4 筆都是「字彙表」：chinese `SKILL-tw.md` 3 行、check-skill `SKILL-tw.md` 10 行、checking-criteria-tw.md 9 行、check-md-deps `SKILL-tw.md` 1 行。
- 另外和今天 [[Task 73]] 第一批之後的 261110 版稽核比，那份報告只在 session 的 scratchpad：多了「字彙表」的 23 行；gen-skill `SKILL-tw.md` 從 7 行變成 0 行、`README-tw.md` 從 3 行變成 2 行，是 [[Task 115]] 還沒 commit 的改動，HEAD 仍是 7 行與 3 行；其他 10 份相同。
- 最多的 3 種譯法：script 的「腳本」54 行（8 份）、glossary 的「字彙表」23 行（4 份）、glossary 的「詞彙表」3 行（2 份）。
- 「英文也寫中文」1 行，不算進警告：MermaidView-RSDC-tw.md 的「角色」，和上次相同。
- 只列出，沒有改中文版；要改的記在 [[Task 73]]。
- 報告：`checkpoints/chores/keep-english/2026-11-15-261115.txt`。

#### 2026-11-10

- 清單 261110 版（261108 與 261106 合併，有 working data）：38 對中英對照，19 份中文版有 189 行警告；working data 的「工作資料」沒有找到任何一筆。
- 在 `countdell` 的 clone 稽核，和 2026-11-09 的 261108 版報告比：2 筆新出現，2 筆消失。
  - 新出現：checking-criteria-tw.md 與 gen-skill `SKILL-tw.md` 的 template「範本」各 1 行。
  - 消失：gen-rsdc-skill `SKILL-tw.md` 的「標準化的 skill 叫用方式」，imp-app `SKILL-tw.md` 的「標準的 skill 呼叫」。
  - 行數改變：imp-home `SKILL-tw.md` 的「步驟」24 → 31 行，check-skill `SKILL-tw.md` 的「腳本」22 → 25 行，imp-app `SKILL-tw.md` 的「腳本」10 → 9 行，asd-ste `SKILL-tw.md` 的「標準形式的 skill 呼叫」2 → 1 行；這些和 `m1` 2026-11-06 那筆列出的相同，是 `1cd81c2` 帶進來的。
- 最多的 3 種譯法：script 的「腳本」131 行（14 份）、step 的「步驟」31 行（1 份）、identifier 的「識別碼」9 行（7 份）。
- 「英文也寫中文」1 行，不算進警告：MermaidView-RSDC-tw.md 的「角色」，和上次相同。
- 只列出，沒有改中文版；要改的仍記在 [[Task 73]]。
- 報告：`checkpoints/chores/keep-english/2026-11-10-261110.txt`，只在 `countdell` 的 clone。

#### 2026-11-09

- 清單 261108 版（加上 bug、build、feature、pipeline、pull request、server、test case、work item）：39 對中英對照，19 份中文版有 182 行警告。
- 在 `countdell` 的 clone 稽核：這裡沒有 `checkpoints/`，程式印出 no earlier report to compare with，所以和 2026-10-30 那筆執行紀錄的數字比：多 1 份中文版，少 4 行警告；新加的 term 沒有找到任何一筆。
- 最多的 3 種譯法：script 的「腳本」129 行（14 份），上次 133 行（15 份）；step 的「步驟」24 行（1 份），和上次相同；identifier 的「識別碼」9 行（7 份），上次 7 行（5 份）。
- 「英文也寫中文」1 行，不算進警告：MermaidView-RSDC-tw.md 的「角色」，和上次相同。
- 只列出，沒有改中文版；要改的仍記在 [[Task 73]]。
- 報告：`checkpoints/chores/keep-english/2026-11-09-261108.txt`，只在 `countdell` 的 clone。

#### 2026-11-06

- 清單 261106 版（[[Task 100.11]] 加上 working data）：38 對中英對照，19 份中文版有 191 行警告；working data 的「工作資料」沒有找到任何一筆。
- 和 2026-10-30 的 261030 版相比，報告列出 37 筆新出現、37 筆消失，大多是 `.github/common/` 搬到 `skill-groups/common/` 的路徑；照新路徑對照，實際的差異是：
  - 增加：imp-home `SKILL-tw.md` 的「步驟」24 → 31 行，check-skill `SKILL-tw.md` 的「腳本」22 → 25 行，checking-criteria-tw.md 的「腳本」13 → 14 行與「範本」1 行，gen-skill `SKILL-tw.md` 的「範本」1 行，ReviewPage-RSDC-tw.md 與 MermaidView-RSDC-tw.md 的「識別碼」各 1 行。
  - 減少：MermaidView-RSDC-tw.md 的「腳本」「範本」「術語」，gen-rsdc-skill `SKILL-tw.md` 的「標準化的 skill 叫用方式」，asd-ste `SKILL-tw.md` 的「標準形式的 skill 呼叫」2 → 1 行。
- 最多的 3 種譯法：script 的「腳本」132 行（14 份）、step 的「步驟」31 行（1 份）、identifier 的「識別碼」9 行（7 份）。
- 「英文也寫中文」1 行，不算進警告，和上次相同。
- 只列出，沒有改中文版；要改的仍記在 [[Task 73]]。
- 報告：`checkpoints/chores/keep-english/2026-11-06-261106.txt`。

#### 2026-10-30

- 清單 261030 版（[[Task 81]] 加上 agency、Forge、Gestalt）：37 對中英對照，18 份中文版有 186 行警告。
- 和 2026-10-20 的 261018 版相比：0 筆新出現，5 筆消失，都是 compile-skill 的 `SKILL-tw.md` 與 `SkillCompiler-RSDC-tw.md`；新加的三個 term 沒有找到任何一筆。
- 最多的 3 種譯法：script 的「腳本」133 行（15 份）、step 的「步驟」24 行（1 份）、identifier 的「識別碼」7 行（5 份）。
- 「英文也寫中文」1 行，不算進警告：MermaidView-RSDC-tw.md 的「角色」，和上次相同。
- 只列出，沒有改中文版；要改的仍記在 [[Task 73]]。
- 報告：`checkpoints/chores/keep-english/2026-10-30-261030.txt`，2026-10-30 從 `checkpoints/chores/chore-2/` 搬過來。

#### 2026-10-20

- 清單 261018 版：33 對中英對照，19 份中文版有 264 行警告；這是第一份報告，沒有上一份可比。
- 最多的 3 種譯法：script 的「腳本」206 行（16 份）、step 的「步驟」24 行（1 份）、identifier 的「識別碼」9 行（6 份）。
- 「英文也寫中文」1 行，不算進警告：MermaidView-RSDC-tw.md 的「角色」。
- 只列出，沒有改中文版；要改的記在 [[Task 73]]。
- 報告：`checkpoints/chores/keep-english/2026-10-20-261018.txt`，2026-10-30 從 `checkpoints/chores/chore-2/` 搬過來。

### rerecord-ste-custom

#### 2026-11-26

- 第五次執行：[[Task 161.6]] 讓 ste-custom.md 多了 66 個字，之後 `draft.py recheck --root .` 重檢 39 份；InvestForge 沒有記錄 ste-custom.md 的檔案，所以不加它的 `--root`。
  第一輪時 task-rules.md 有一句 21 個字的指示句，從 2026-11-20 就 FAIL，它與中文版沒有重記；使用者決定拆成兩句之後，兩份都重記（commit `62a1c28e`、`cb0878ee`，當時誤用 `task 161.6:` 前綴）。
  之後 ste-custom.md 又收了 standard 的名詞、fence 加了 fenced，再跑一次，39 份都重記，以 0 結束；新指紋 `d1d54608901b`。

#### 2026-10-30

- 第四次執行：[[Task 61]] 讓 ste-custom.md 第 8 行改成照 ste-rules 的 House Rule 5，之後 `draft.py recheck --root . --root ../InvestForge` 重檢 26 份，26 份都重記，以 0 結束；新指紋 `8cc2e2061175`。
  這次沒有草稿；13 份 STE 檔的 `check_ste.py --ste` 都 PASS，警告和之前相同：RSDC-Standard 4 則被動句，tw-keep-english 與 md-style 是 no-op 被拆成的 op；13 份中文版跟著英文檔重記。
  比上次多的 2 份是 README-tmp 與它的中文版；InvestForge 沒有記錄 ste-custom.md 的檔案。

#### 2026-10-19

- 第三次執行：[[Task 32.8]] 到 [[Task 32.11]] 審核時，ste-custom.md 又改了幾次，加上 program、deterministic、search、need、exception、run、prompt 等字與保留名稱的規則。
  SKILL-tmp 取代原檔之後，`draft.py recheck --root .` 重檢 24 份，24 份都重記，以 0 結束；新指紋 `5978e1af2fcf`。
  SKILL-tmp 的草稿每次修改後都立刻跑了 Step 3，取代後的 SKILL-tmp.md 與它的中文版已記著新指紋，不在這 24 份裡；InvestForge 沒有記錄 ste-custom.md 的檔案。
  12 份 STE 檔的 `check_ste.py --ste` 都 PASS，警告和之前相同：RSDC-Standard 4 則被動句，tw-keep-english 與 md-style 是 no-op 被拆成的 op；12 份中文版跟著英文檔重記。
  所有草稿都已取代，這次沒有草稿；之後 `--dry-run` 一份都不列。

#### 2026-10-18

- 第一次執行：當天 ste-custom.md 最後一次修改是 [[Task 52]]，之後 `draft.py recheck --root .` 重檢 22 份，22 份都重記，以 0 結束；新指紋 `3c5050b6a240`。
  6 份草稿的檢查都 PASS，沒有新的 WARN，`step_3` 都已存；5 份 STE 檔的 `check_ste.py --ste` 都 PASS，警告和之前相同：RSDC-Standard 4 則被動句，tw-keep-english 與 md-style 是 no-op 被拆成的 op。
  之後 `--dry-run` 一份都不列。
- 第二次執行：[[Task 32.7]] 審 scratch-rules 時，ste-custom.md 又改了兩次，加上 own、擴大 create 的意思；scratch-rules 取代原檔之後，`draft.py recheck --root .` 重檢 20 份，20 份都重記，以 0 結束；新指紋 `e12251a917f1`。
  scratch-rules 的草稿每次修改後都立刻跑了 Step 3，取代後的 scratch-rules.md 與它的中文版已記著新指紋，不在這 20 份裡。
  4 份草稿的檢查都 PASS，沒有新的 WARN，`step_3` 都已存；6 份 STE 檔的 `check_ste.py --ste` 都 PASS，警告和之前相同：RSDC-Standard 4 則被動句，tw-keep-english 與 md-style 是 no-op 被拆成的 op。
  skill-writing 的草稿由 [[Task 32.8]] 在審，重記只改了它與中文版檔頭的 `[[ste-custom]]` 那一行；之後 `--dry-run` 一份都不列。
