# 規則盤點

[[Task 158]] 的盤點表：列出每一條規則，以及它現在由什麼保證或檢查。
2026-11-27 收齊了五個來源：AGENTS.md 的來源、`common/rules/` 的 7 份 rule doc、memory 的 feedback、20 個 skill 的 MUST FOLLOW 與 README。
一個章節或一組同類的規定算一條；「犯過幾次」在 Step 3 再補。

欄位：

- 種類：檔案的格式（讀檔就能判斷對錯）、做事的方式（agent 怎麼做，例如用哪個 tool、先讀什麼、怎麼 commit）、要判斷的（要判斷好不好）。
- 方式：A 是產生檔案的 script，讓它錯不了；B 是 rule script，md 縮成一行；C 是留在 md。
- 層級：1 是 template 或產生檔案的 script 已經保證；2 是 script 已經檢查；3 是只有文件寫。
  只保證或只檢查一部分時寫「（部分）」。
- 2026-11-29，[[Task 158]] 的 Step 6 照 [[Task 158.1]] 到 [[Task 158.10]] 做了的事，改了 183 列的方式、層級、現有的檢查與怎麼做；行號與其他欄照舊是 2026-11-27 的，統計見第 12 節。
- 怎麼做、後果、成本、省的 token、犯過幾次、分數：Step 3 的評估（2026-11-27），只評估層級 3、「（部分）」與 md 超過 10 行的層級 2，共 320 條；其他列寫 —。
  - 後果、成本與省的 token 照 [[Task 158]] 表 7 的分級，0 到 3。
  - 犯過幾次只從 task 檔的日誌、commit message 與 memory 的 feedback 找，是下限；括號裡是證據。
  - 分數是 (犯過幾次 × 後果 + 省的 token) ÷ 成本。
  - 表 8 的 G1 是重述 common rule doc 的列，G2 是從 `SKILL-tmp.md` 照抄的條文；同一組只評估一次，其他列寫「見 G1」或「見 G2」。

## 1. 統計

**表 1：各來源的規則數**

| 來源 | 規則數 | 層級 1 | 層級 2 | 層級 3 | A | B | C |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AGENTS.md 的來源 | 19 | 5 | 9 | 5 | 5 | 9 | 5 |
| task-rules.md | 41 | 6 | 23 | 12 | 9 | 24 | 8 |
| chore-rules.md | 21 | 1 | 11 | 9 | 4 | 13 | 4 |
| md-style.md | 12 | 7 | 3 | 2 | 4 | 6 | 2 |
| run-data-rules、skill-writing、tools、report-md-rules | 36 | 5 | 16 | 14 | 8 | 14 | 14 |
| memory 的 feedback | 11 | 1 | 1 | 9 | 1 | 6 | 4 |
| 各 skill 的 MUST FOLLOW | 165 | 42 | 37 | 86 | 20 | 59 | 86 |
| 各 skill 的 README | 57 | 0 | 45 | 12 | 0 | 56 | 1 |
| 合計 | 362 | 67 | 145 | 149 | 51 | 187 | 124 |

層級含「（部分）」；`run-data-rules.md` L186–197 是範圍說明，沒有層級。
表 8 有 20 列是重述 common rule doc 的合併列。

## 2. AGENTS.md 的來源

AGENTS.md 由 `skill-groups/common/templates/AGENTS-tmp.md` 與 `AGENTS.shared.md` 產生。

**表 2：AGENTS.md 的來源**

| 來源與行號 | 規則 | 種類 | 方式 | 層級 | 現有的檢查 | 怎麼做 | 後果 | 成本 | 省的 token | 犯過幾次 | 分數 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `AGENTS-tmp.md` L9–24 | 不改 `AGENTS.md`、`CLAUDE.md`、`config.yaml`：改 template、`AGENTS.shared.md` 或 `config.shared/local.yaml`，再跑 `gen_config.py` | 做事的方式 | A | 1 | `gen_config.py`（再呼叫 `gen_agents_md.py`）產生這三個檔；`gen_config.py --check` 比對三個檔和產生的結果（只有 chores install/pull/follow-gestalt、build-forge 會跑它） | — | — | — | — | — | — |
| `AGENTS-tmp.md` L22 | 加或刪 skill 之後跑 `gen_config.py`，讓 Skills 表跟著更新 | 做事的方式 | A | 2 | pre-commit hook 規則 6（gen_config.py --check） | 已由 Task 158.6 做 | 2 | 3 | 1 | 2（Task 115 表 4 第 2 項（gen-skill 漏跑 gen_config.py）、Task 124 gen-skill 5.1） | 1.7 |
| `AGENTS-tmp.md` L28–51 | 每個 reply 結尾要有一條 horizontal rule 和「📌 對應 task」，格式、排序、title 照摘要表 | 檔案的格式 | C | 3 | —（reply 不是檔案，沒有 hook 檢查） | Claude Code Stop hook 檢查最後一則 reply 有 horizontal rule 與「📌 對應 task」行，title 對照 task-summary.md；做不到就留在 md | 1 | 3 | 2 | 0 | 0.7 |
| `AGENTS-tmp.md` L55–72 | `/<name>` 照 Skills 表找 skill，讀第一個 skill group 的 `SKILL.md`；不用搜尋找 skill；表裡沒有就看 chore，再沒有就停 | 做事的方式 | C | 1（部分） | `gen_agents_md.py` 產生的表讓 agent 不必搜尋；查找的動作本身沒有檢查 | 留在 md：表由 gen_agents_md.py 產生，查找動作沒有可檢查的產物 | 2 | 1 | 0 | 0 | 0.0 |
| `AGENTS-tmp.md` L74–77 | 改 skill 之前先讀它的 `README.md` 和 `skill-writing.md`，同一個 run 做完「When the Skill Is Changed」並跑它的 checks | 做事的方式 | B | 2（部分） | `check_change_tree.py`（hook 的規則 4，WARN）查一起改的檔；`run_skill_checks.py`（hook 的規則 12）跑 checks；「先讀 README」只寫在文字 | Task 158.8 決定不做：「先讀 README」只能留在文字，一起改與跑 checks 已由 Task 158.1、158.5、158.6 做，AGENTS-tmp L74–79 已在 Task 158.2 指向 hook 的規則 4 與 12 | 2 | 3 | 1 | 3（Task 168（補上 Task 161.6 Step 6 漏掉的 229 組 header quote）、Task 161.6（README 要求的 /check-skill 沒跑）、23a2e28d（上一輪漏的 README 行）） | 2.3 |
| `AGENTS-tmp.md` L79–81 | 寫或改 Markdown 要照 `md-style.md` | 檔案的格式 | B | 2（部分） | hook 的規則 14 對 staged 的 Markdown 跑 `check_md_style.py --index`（md-style 的 7 條）；拼法與不寫歷史另由 `check_ste.py` 或人查 | 已由 Task 158.10 做 | 1 | 3 | 1 | 0 | 0.3 |
| `AGENTS-tmp.md` L83–94 | 檔名後綴 `-tmp`／`.shared.`／`.local.` 表示用途，也表示在不在 git | 檔案的格式 | B | 2（部分） | `.gitignore` 只忽略 `/config.local.yaml` 和 `/publish-keywords.local.txt`，沒有 `*.local.*` 的通則 | 在 .gitignore 加 *.local.* 通則，並在 gen_agents_md.py --check 加一項：git ls-files 不得含 .local. | 3 | 1 | 1 | 0 | 1.0 |
| `AGENTS-tmp.md` L98–101 | 在 `config.yaml` 的 `workBranch` 上工作 | 做事的方式 | B | 2 | pre-commit hook 規則 5；commit_own.py 規則 2 | 已由 Task 158.6 做 | 3 | 3 | 1 | 0 | 0.3 |
| `AGENTS-tmp.md` L103–104 | commit message 不放 `Co-Authored-By` | 檔案的格式 | B | 2 | commit-msg hook 規則 2；.claude/settings.json 的 attribution | 已由 Task 158.6 做 | 1 | 3 | 1 | 1（memory no-co-authored-by.md（2026-11-13 m1 的 commit 帶了 trailer）） | 0.7 |
| `AGENTS-tmp.md` L106–111 | 改英文檔時，同一個 run 用 chinese skill 改 `-tw.md` twin | 做事的方式 | B | 2（部分） | hook 的規則 13（暫存的 twin 沒有 chinese run record 就 FAIL）；規則 12 與 15 跑 `check_parity.py --keep`（FAIL 擋下）；規則 15 在 skill 以外英文檔暫存而 twin 沒暫存時 WARN（`No twin change:` 豁免） | 已由 Task 158.8 做（規則 15 與 `--keep`）；twin 沒有 chinese run 由 Task 158.15 的規則 13 做 | 2 | 3 | 1 | 0 | 0.3 |
| `AGENTS-tmp.md` L113–114 | twin 保留 `tw-keep-english.md` 的詞；清單版本變了就做 keep-english chore | 檔案的格式 | B | 2 | `audit_keep_english.py audit/due`；`check_parity.py --keep` | — | — | — | — | — | — |
| `AGENTS-tmp.md` L116–125 | task 照 `task-rules.md`，改完跑 `check_tasks.py` | 檔案的格式 | B | 2 | `check_tasks.py`（約 24 項：檔名、摘要表的列、head、chapters、Related、圖示…） | — | — | — | — | — | — |
| `AGENTS-tmp.md` L127–138 | chore 先讀摘要表，照 `chore-rules.md`，改完跑 `check_chores.py` | 檔案的格式 | B | 2（部分） | `check_chores.py` 檢查格式；「先讀摘要表」沒有檢查 | git pre-commit hook 在 chores/ 或 chore-summary.md 有改動時跑 check_chores.py；「先讀摘要表」留在 md | 2 | 3 | 1 | 0 | 0.3 |
| `AGENTS.shared.md` L3–7 | 會影響 Forge 的 `common` 改動，要在 `CHANGES.md` 加一筆 | 要判斷的 | B | 2（部分） | commit-msg hook 規則 3（WARN） | 已由 Task 158.6 做 | 3 | 1 | 1 | 0 | 1.0 |
| `AGENTS.shared.md` L9–14 | 測試 app 放 `experiment/<name>`，每個 skill 只留最新的一個 | 做事的方式 | B | 3 | — | Task 158.4 決定不做：每個 skill 只有一個 app，沒犯過 | 1 | 2 | 1 | 0 | 0.5 |
| `AGENTS.shared.md` L16–17 | subagent 不讓 skill commit；由起它的 session 用 task prefix commit | 做事的方式 | C | 3 | — | 留在 md：subagent 不 commit 屬於做法，可在 imp-app 等 skill 的 commit 步加「subagent 不跑」的條件 | 2 | 3 | 0 | 0 | 0.0 |
| `AGENTS.shared.md` L21–22 | 不在本地 `main` 上 commit | 做事的方式 | B | 2 | pre-commit hook 規則 5；commit_own.py 規則 2 | 已由 Task 158.6 做 | 3 | 3 | 1 | 0 | 0.3 |
| `AGENTS.shared.md` L24–28 | 舊 hash 到 `archive/master`、`archive/<branch>-<yymmdd>` 這些 tag 裡找 | 做事的方式 | A | 1 | `publish_snapshot.py` 建 `archive/{work}-{yymmdd}` tag | — | — | — | — | — | — |
| `AGENTS.shared.md` L30–31 | 照 publish-gestalt 發布；snapshot 不放 `Co-Authored-By` | 做事的方式 | A | 1（部分） | `publish_snapshot.py` 預設不加 trailer，但有 `--co-author` 選項能加上 | 刪掉 publish_snapshot.py 的 --co-author 選項，md 只留「照 publish-gestalt」一行 | 1 | 1 | 1 | 1（b16b3000（2026-11-13 main snapshot 帶 Co-Authored-By）） | 2.0 |

## 3. task-rules

**表 3：task-rules.md**

| 來源與行號 | 規則 | 種類 | 方式 | 層級 | 現有的檢查 | 怎麼做 | 後果 | 成本 | 省的 token | 犯過幾次 | 分數 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `task-rules.md` L16–19 | 每個 task 一個檔案 `tasks/Task N.md`，寫目前狀態與改的檔案 | 檔案的格式 | B | 2 | `check_tasks.py` 第 1 項（folder 只有 Task N.md／Task N.M.md） | — | — | — | — | — | — |
| `task-rules.md` L20–31 | summary 在 `dashboard/task-summary.md`；可用 `tasksDir`、`taskSummary`、`vaultDir` 改位置；先讀表 1、表 2 再開 task | 檔案的格式 | A | 1（部分） | `gen_agents_md.py` 把這些值寫進 `AGENTS.md` 的路徑與檢查指令；「先讀表 1、表 2」只有 md 說 | 路徑已由 gen_agents_md.py 產生，md 留一行；「先讀表 1、表 2」可在 SKILL/AGENTS 的 task 步驟留一句，不需 script。 | 1 | 1 | 2 | 0 | 2.0 |
| `task-rules.md` L32–35 | workspace 只記自己的 task；只能引用它用的 skill group 所屬 workspace 的 task | 要判斷的 | C | 3 | — | 留在 md：哪些 task 屬於本 workspace 要判斷；可在 check_tasks.py 加一項只擋 Related／Depends on 裡指向別的 workspace 的 wikilink。 | 3 | 1 | 0 | 1（Task 62.4 2026-10-18（搬出別的 workspace 的 task）） | 3.0 |
| `task-rules.md` L36–39 | task 檔用繁體中文寫，`tw-keep-english.md` 的詞留英文，沒有 twin | 檔案的格式 | B | 2（部分） | `check_tasks.py` 規則 17（keep-English 改成 FAIL）與規則 1（擋 `-tw.md`）（hook 的規則 10 跑它）；是否繁中不查 | 已由 Task 158.4 做（不做 CJK 比例的 warning） | 1 | 1 | 1 | 2（5a92ef6b（Task 68，33 處）、b7dac3c8（Task 69，976 行）） | 3.0 |
| `task-rules.md` L40–43 | 用 `<!-- keep-english: off -->`／`ok` 讓檢查略過整檔或一行 | 檔案的格式 | B | 2 | `check_tasks.py` 第 17 項 | — | — | — | — | — | — |
| `task-rules.md` L47–50、L60–63 | task 與 note 用 wikilink，repo 內檔案用 Markdown link（相對路徑）；別的 workspace 的 task 寫成 `Task N @ <workspace>` 文字 | 檔案的格式 | B | 2（部分） | `check_tasks.py` 規則 10 只查 link 找得到檔案，規則 19 在 Related 接受 `Task N @`；用哪種 link 不查 | Task 158.4 決定不做：沒犯過（表 3） | 2 | 1 | 1 | 0 | 1.0 |
| `task-rules.md` L51–59 | commit、PR、build、work item 用完整 URL 的 Markdown link，文字是短 hash 或號碼；只在本地的 commit 寫短 hash 不加 link | 檔案的格式 | C | 3 | — | Task 158.4 決定不做：留在 md（第 7 題；m1 的 commit 不上 GitHub，task 檔只有 1 個 commit link） | 1 | 1 | 1 | 0 | 1.0 |
| `task-rules.md` L64–65 | summary 表裡不寫 `[[Task N\|text]]` | 檔案的格式 | B | 2 | `check_tasks.py` 規則 2、3（每列五格、開頭是 `[[Task N]]`）（hook 的規則 10 跑它） | 已由 Task 158.4 做（md 縮短） | 1 | 1 | 1 | 0 | 1.0 |
| `task-rules.md` L69–80 | 新 task 號碼取最大號加 1，號碼不重用；搬走的號碼寫進 `空號：` 行（`、` 分隔、加一句說明） | 檔案的格式 | A | 1 | `new_task.py` 先 fetch，取本地、origin/main 與空號的最大號加 1；`check_tasks.py` 規則 1、23、24（hook 的規則 10 跑它） | 已由 Task 158.4 做 | 3 | 1 | 2 | 3（workspace-tasks-md.md（Task 90 被覆蓋，2026-10-31）、470e4610（104–107 改成 114–117）、task-numbers-shared-across-clones.md（103 改成 104）） | 11.0 |
| `task-rules.md` L84–90 | sub task 檔 `Task N.M.md`，heading `# Task N.M - 標題`，M 從 1 起，也從 Task-tmp.md 做 | 檔案的格式 | B | 2 | `check_tasks.py` 第 1、4 項 | — | — | — | — | — | — |
| `task-rules.md` L91–96 | sub task 內容只寫在 sub task；母 task 只留一行一項的清單（link、icon、標題），狀態變時同步 icon | 檔案的格式 | A | 3 | — | Task 158.4 決定不做：沒犯過；掃到的 Task 41 一處由 Step 4 修 | 2 | 1 | 1 | 0 | 1.0 |
| `task-rules.md` L100–117 | summary 有三個表、四個 `##` section（順序固定）、表 1／表 3 的粗體名稱行與欄位 | 檔案的格式 | B | 2 | `check_tasks.py` 規則 2、18、20（hook 的規則 10 跑它） | 已由 Task 158.4 做（md 縮短，不另做 summary template） | 2 | 2 | 2 | 0 | 1.0 |
| `task-rules.md` L118–124、L149–154 | 表 1、表 2 的 row 是表 3 的 row 去掉 Raised，同順序；sub task 在母 task 下、用 `├─`／`└─` tree line | 檔案的格式 | B | 2 | `check_tasks.py` 規則 2（tree line）、18（hook 的規則 10 跑它） | 已由 Task 158.4 做（md 縮短） | 2 | 1 | 2 | 0 | 2.0 |
| `task-rules.md` L125–132 | 表 2 依主題分 subtable `**表 2.N：<title>**`，從 2.1 編號；加 row 時重新檢視分組 | 要判斷的 | C | 2（部分） | `check_tasks.py` 第 18 項（編號、非空）；怎麼分組要判斷 | 留在 md：分組要判斷；編號與非空已由 check_tasks.py 第 18 項查，可刪去重複說明。 | 1 | 1 | 0 | 0 | 0.0 |
| `task-rules.md` L133–141 | 新增 task 加在表 3 頂端並依狀態加進表 1／表 2；狀態變時在三個表移動 row | 做事的方式 | A | 2 | `check_tasks.py` 第 18 項（比對結果，不幫忙搬） | — | — | — | — | — | — |
| `task-rules.md` L142–148 | 完成或取消的 task 在表 2 留兩天（最後一天與隔天），之後移除 | 檔案的格式 | A | 2 | `check_tasks.py` 第 18 項（過期只 warning） | — | — | — | — | — | — |
| `task-rules.md` L155–159 | Depends on 欄位列出 link 加該 task 現在的 icon；四個狀態 icon 與表下的 legend | 檔案的格式 | A | 2 | `check_tasks.py` 第 8、9、12、14 項 | — | — | — | — | — | — |
| `task-rules.md` L160–164 | 取消時 Status 寫原因，保留檔案與 row，檢查依賴它的 task | 做事的方式 | C | 2（部分） | `check_tasks.py` 規則 6、8（Status 字與 icon）、規則 26（「——」後有文字）；原因與依賴者不查 | Task 158.4 決定不做 | 2 | 1 | 1 | 0 | 1.0 |
| `task-rules.md` L170–172 | task 檔從 Task-tmp.md 做，替換每個 `{NAME}` | 做事的方式 | A | 1 | `new_task.py` 從 Task-tmp.md 做出檔並填號碼、標題、狀態、日期；`check_tasks.py` 規則 25 擋殘留的 placeholder（hook 的規則 10 跑它） | 已由 Task 158.4 做 | 2 | 2 | 1 | 0 | 0.5 |
| `task-rules.md` L176–179 | head 有五項 Status、Goal、Raised、Depends on、Related，依序、粗體行、下接 list 或表、後空一行 | 檔案的格式 | B | 1（部分） | `Task-tmp.md`（由 `new_task.py` 填）；`check_tasks.py` 規則 6、11、19 查其中幾項，Goal 與順序不查 | Task 158.4 決定不做 | 1 | 1 | 1 | 0 | 1.0 |
| `task-rules.md` L180–184 | Status list 只有一項：狀態加工作進度一行 | 檔案的格式 | B | 2 | `check_tasks.py` 規則 6（一項、狀態字）、規則 26（「——」後有進度）（hook 的規則 10 跑它） | 已由 Task 158.4 做 | 1 | 1 | 1 | 0 | 1.0 |
| `task-rules.md` L185–190 | Goal 每個結果一項，部分寫成子項，不可有第三層 | 檔案的格式 | B | 1（部分） | `Task-tmp.md` 示範 `{GOAL_PART}`；不查 | Task 158.4 決定不做 | 1 | 1 | 1 | 0 | 1.0 |
| `task-rules.md` L191–197 | Raised 一項「日期，原因」；Depends on 只列必須先完成的同 workspace task，只寫 link 或 `- —` | 檔案的格式 | B | 2（部分） | `check_tasks.py` 規則 6、7、11、13（hook 的規則 10 跑它）；哪些算前提、同 workspace 要判斷 | 已由 Task 158.4 做（只縮 md，不加擋別的 workspace） | 2 | 1 | 1 | 0 | 1.0 |
| `task-rules.md` L198–203 | Related 表欄位 Task、Reason，Task 格寫表 3 的標題，沒有就 `- —` | 檔案的格式 | B | 2 | `check_tasks.py` 第 19 項 | — | — | — | — | — | — |
| `task-rules.md` L207–209 | 七個 `##` chapter 依序、名稱照 template，沒內容寫 `—`，不能刪 | 檔案的格式 | B | 2（部分） | `check_tasks.py` 規則 16；空 chapter 寫 `—` 不查 | Task 158.4 決定不做 | 1 | 1 | 1 | 0 | 1.0 |
| `task-rules.md` L213–227、L260–263 | `1. 背景`、`2. 結論`、`5. 驗證` 各寫什麼；結論用短項與表格，並和日誌一致 | 要判斷的 | C | 3 | — | 留在 md：內容要判斷；可在 check_tasks.py 加一項只擋「完成」的 task 的 2. 結論 為 `—`。 | 2 | 1 | 0 | 1（1cca15fe（Task 150.1，23 份完成的 task 補上缺的結論）） | 2.0 |
| `task-rules.md` L231–240 | `3. 規劃` 先收集資料再問使用者，用四個 `###` section，每項開頭用 step 的 icon | 做事的方式 | C | 1（部分） | `Task-tmp.md` 給四個 section；`check_tasks.py` 第 22 項只擋 `[ ]` | 留在 md：先收集資料再問要判斷；四個 section 已由 Task-tmp.md 給，可在 check_tasks.py 加查四個 `###` 存在。 | 1 | 1 | 0 | 0 | 0.0 |
| `task-rules.md` L244–251 | `4. 要做的` 每項 `- ⬜ Step N - <work>`，icon 隨進度改；不可用 `[ ]`／`[x]` | 檔案的格式 | B | 2 | `check_tasks.py` 第 22 項；`replace_task_boxes.py` 改舊檔；Step 格式本身不查 | — | — | — | — | — | — |
| `task-rules.md` L252–256 | 每個 step 動手前要清楚：要改的檔、改法、之後的檢查、結果記在哪 | 要判斷的 | C | 3 | — | 留在 md：動手前想清楚是判斷，無法由 script 查。 | 2 | 3 | 0 | 0 | 0.0 |
| `task-rules.md` L267–272 | `6. 知識` 分三個 `###` section，各放哪類資訊 | 要判斷的 | C | 1（部分） | `Task-tmp.md` 給三個 section；內容要判斷 | 留在 md：內容要判斷；三個 `###` 已由 Task-tmp.md 給，md 只留一句各放什麼。 | 1 | 1 | 0 | 0 | 0.0 |
| `task-rules.md` L273–275 | 新 topic 的標題不可有 `#`、`^`、`[`、`]`、`\|` | 檔案的格式 | B | 3 | —（write-topic Step 0 擋新 title） | Task 158.4 決定不做 | 2 | 1 | 1 | 0 | 1.0 |
| `task-rules.md` L276–285 | 寫進 topic 的項目加 ✅ 與 link：同 vault 用 wikilink，不同 vault 用 obsidian URI（空格 `%20`）；vault 的定義 | 檔案的格式 | B | 2（部分） | `check_tasks.py` 規則 10（link、`%20`）與規則 29（有 ✅ 的項目要有 link）（hook 的規則 10 跑它）；寫進 topic 卻沒加 ✅ 不查 | 已由 Task 158.4 做（只查有 ✅ 的項目要有 link） | 2 | 1 | 2 | 1（4b6946b3（別的 vault 的 topic 用 wikilink，點了變空 note）） | 4.0 |
| `task-rules.md` L289–294 | `7. 日誌` 每天一個 `### yyyy-mm-dd`，第一天是 Raised 日、依時間往下，天內每個 topic 一個 `####` | 檔案的格式 | B | 2 | `check_tasks.py` 第 15 項 | — | — | — | — | — | — |
| `task-rules.md` L295–302 | 過完的一天改寫成只有 `#### 當天摘要`（每 topic 一項、一到五個子項）與 `#### 當天成果`；完成或取消時最後一天也改 | 檔案的格式 | B | 2 | `check_tasks.py` 第 21 項 | — | — | — | — | — | — |
| `task-rules.md` L303–309 | 當天成果先寫 `- 狀態：`（照當天最後一個改 task 檔的 commit），再寫結果與表；只在本地的 commit 說一次 | 檔案的格式 | A | 2（部分） | `check_tasks.py` 規則 21 只查開頭是 `- 狀態：`；和 commit 是否一致不查 | Task 158.4 決定不做 | 1 | 2 | 1 | 0 | 0.5 |
| `task-rules.md` L310–311 | 日誌只寫為 Goal 做的工作，別的工作寫到它自己的 task | 要判斷的 | C | 3 | — | 留在 md：哪些工作屬於 Goal 要判斷。 | 2 | 3 | 0 | 1（task-todo-planning-step.md（Task 143 日誌刪去格式工作的 topic）） | 0.7 |
| `task-rules.md` L312–314 | 日期只寫在日誌的 day section heading，不寫在規劃或 topic heading | 檔案的格式 | B | 2 | `check_tasks.py` 規則 27（hook 的規則 10 跑它）；只禁標日子，資料裡的日期可寫 | 已由 Task 158.4 做 | 1 | 1 | 1 | 0 | 1.0 |
| `task-rules.md` L318–323 | 比較、分組、數量用表格；表格不縮排、全檔從 1 編號、前面有 `**表 N：名稱**` 粗體行 | 檔案的格式 | B | 2（部分） | `check_tasks.py` 規則 28（hook 的規則 10 跑它）；何時用表要判斷 | 已由 Task 158.4 做 | 1 | 1 | 1 | 0 | 1.0 |
| `task-rules.md` L328–330 | commit subject 用小寫 `task N: ` 或 `task N.M: ` 開頭 | 做事的方式 | B | 2 | commit-msg hook 規則 1 | 已由 Task 158.6 做 | 2 | 3 | 1 | 4（task-commit-prefix.md、0291dcb4、e22e4db2（2026-11-01 改 task-rules 無前綴）、634a0281 等 6 個（2026-11-19 無前綴）） | 3.0 |
| `task-rules.md` L331–345 | 只 commit 自己的 hunk；summary 與有 sub task 的 task 檔一律 stage HEAD 加自己行的 blob；HEAD 檢查與後續步驟用 `&&` 串成一個指令；commit 前確認 index 只有自己的 path | 做事的方式 | A | 1（部分） | commit_own.py 規則 1–5 | 已由 Task 158.6 做（hook 不查 index 有沒有未宣告的 path：使用者決定只用 commit_own.py） | 3 | 3 | 2 | 4（84aafa21（54ece18 漏了 8 個 summary row）、23bd6323（blob 把 CRLF 轉成 LF）、workspace-tasks-md.md（2026-11-15 index 有別的 session 的檔）） | 4.7 |
| `task-rules.md` L348–363 | 每次改動後從 root 跑 `check_tasks.py`（要給 `--vault`） | 做事的方式 | B | 2 | hook 的規則 10 對 index 跑 `check_tasks.py --index`，FAIL 就擋 | 已由 Task 158.4 做 | 2 | 3 | 2 | 0 | 0.7 |

## 4. chore-rules

**表 4：chore-rules.md**

| 來源與行號 | 規則 | 種類 | 方式 | 層級 | 現有的檢查 | 怎麼做 | 後果 | 成本 | 省的 token | 犯過幾次 | 分數 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `chore-rules.md` L13 | 建立、修改或停止 chore 的工作要記成一個 task | 做事的方式 | C | 3 | — | 留在 md：一句話，無法由 script 判斷工作是否為 chore 的建立或修改。 | 2 | 3 | 0 | 0 | 0.0 |
| `chore-rules.md` L17–22 | 每個 chore 一個 `chores/<name>.md`；`chores/` 裡不放 program 或目錄 | 檔案的格式 | B | 2 | `check_chores.py` 第 1 項 | — | — | — | — | — | — |
| `chore-rules.md` L23–30 | summary 在 `dashboard/chore-summary.md`，可用 `choreSummary`、`vaultDir` 改；先讀表再開 chore | 檔案的格式 | A | 1（部分） | `gen_agents_md.py`（`{choreSummary}`、`{vaultDir}`）；閱讀順序只有 md 說 | 路徑已由 gen_agents_md.py 產生，md 留一行；「先讀表」留一句。 | 1 | 1 | 1 | 0 | 1.0 |
| `chore-rules.md` L31–33 | chore 只改做它的 workspace 的檔案；只做它用的 skill group 所屬 agency 的 chore | 要判斷的 | C | 3 | — | 留在 md：範圍要判斷；可在 check_chores.py 加一項擋 chore 的指令寫到 workspace 外的路徑。 | 3 | 1 | 0 | 0 | 0.0 |
| `chore-rules.md` L34–37 | chore 檔用繁體中文寫，keep-English 的詞留英文，沒有 twin | 檔案的格式 | B | 2（部分） | `check_chores.py` 規則 19（keep-English）與規則 20（`-tw.md`）（hook 的規則 11 跑它）；是否繁中不查 | 已由 Task 158.4 做 | 1 | 1 | 1 | 0 | 1.0 |
| `chore-rules.md` L41–47 | 名稱只用小寫字母、數字、hyphen，字母開頭；workspace 看得到的 chore 不重名 | 檔案的格式 | B | 2 | `check_chores.py` 第 1、3、4 項 | — | — | — | — | — | — |
| `chore-rules.md` L48–51 | 改名時同時改所有 link 與 run record；停用的 chore 留檔、名稱不重用 | 做事的方式 | C | 2（部分） | `check_chores.py` 第 13、15 項（link 找得到、run 對得上 row）；重用不查 | 留在 md：link 與 run record 已由 check_chores.py 第 13、15 項查；可加查停用名稱不被新 chore 重用（讀 git log 的舊檔名）。 | 2 | 1 | 0 | 0 | 0.0 |
| `chore-rules.md` L55–65 | 自己的 chore 與 task 用 wikilink，repo 檔案用 Markdown link，別的 agency 的 chore 寫成文字；表裡不用 `[[name\|text]]` | 檔案的格式 | B | 2（部分） | `check_chores.py` 第 2、13 項；用哪種 link 不查 | 在 check_chores.py 第 13 項加查 link 種類（chore／task 用 wikilink、repo 檔用 Markdown link），表裡已由第 2 項擋，md 縮成一行。 | 1 | 1 | 2 | 0 | 2.0 |
| `chore-rules.md` L69–76 | 做別的 agency 的 chore：加一列，名稱寫文字，Title 與何時要做照對方檔案；`agencies` 給 root | 檔案的格式 | B | 2 | `check_chores.py` 第 2、4、7、10 項 | — | — | — | — | — | — |
| `chore-rules.md` L77–78、L113–115 | private chore 在 When 行後有 `**Private**` 行；不做別的 agency 的 private chore | 檔案的格式 | B | 2（部分） | `check_chores.py` 第 18 項；`**Private**` 行的位置不查 | 在 check_chores.py 第 18 項加查 `**Private**` 行緊接在 When 行之後；不做別人的 private chore 留一句。 | 2 | 1 | 1 | 0 | 1.0 |
| `chore-rules.md` L79–81、L108–112 | chore 沒有自己的 program；路徑寫 `{skillGroups.X}`，不寫某個 workspace 的值 | 檔案的格式 | B | 2 | `check_chores.py` 第 17 項 | — | — | — | — | — | — |
| `chore-rules.md` L85–104 | chore 檔格式：heading、Status／Started／When（／Private）行、五個編號 `##` chapter，沒內容寫 `—` | 檔案的格式 | A | 2（部分） | `check_chores.py` 第 6、8、14 項；沒有 Chore-tmp template，`—` 不查 | 寫 Chore-tmp.md template，並在 check_chores.py 加查五個 chapter 與空 chapter 的 `—`，md 縮成一行。 | 1 | 2 | 1 | 0 | 0.5 |
| `chore-rules.md` L105–107 | `2. 何時要做` 寫條件與怎麼看出條件發生；`3. 怎麼做` 寫指令、步驟與怎麼 commit | 要判斷的 | C | 3 | — | 留在 md：兩個 chapter 的內容要判斷。 | 2 | 3 | 0 | 0 | 0.0 |
| `chore-rules.md` L116–118 | chore 的 checkpoint 放 `checkpoints/chores/<name>` | 做事的方式 | B | 3 | — | 在 check_chores.py 加一項：chore 檔提到的 checkpoint 路徑必須在 `checkpoints/chores/<name>` 下。 | 1 | 1 | 1 | 0 | 1.0 |
| `chore-rules.md` L119–120 | chore 檔不放 run record | 檔案的格式 | B | 3 | — | 在 check_chores.py 加一項：chore 檔出現 run record 的 heading 或 yymmdd.N 列表就 FAIL。 | 1 | 1 | 1 | 0 | 1.0 |
| `chore-rules.md` L125–129 | 表依 Started 新到舊、同日依名稱；欄位 Chore、Started、Title、何時要做（= When 行）、上次執行 | 檔案的格式 | A | 2 | `check_chores.py` 第 2、5、9、10、16 項 | — | — | — | — | — | — |
| `chore-rules.md` L130–136 | `## 執行紀錄` 每個做過的 chore 一個 `###`、每天一個 `####`、新到舊、不早於 Started；每次執行都更新它與上次執行 | 檔案的格式 | B | 2 | `check_chores.py` 第 15、16 項 | — | — | — | — | — | — |
| `chore-rules.md` L137–139 | 狀態變時改 Status 行與表中 icon（🔁 ⏸️ ⏹️），legend 在表下 | 檔案的格式 | B | 2 | `check_chores.py` 第 11、12 項 | — | — | — | — | — | — |
| `chore-rules.md` L143–145 | chore 執行的 commit 用 `chore <name>: `；建立或修改 chore 的 commit 用 `task N: ` | 做事的方式 | B | 2（部分） | commit-msg hook 規則 1 | 已由 Task 158.6 做 | 2 | 3 | 1 | 0 | 0.3 |
| `chore-rules.md` L146–159 | 只 commit 自己的 hunk；`chore-summary.md` 一律 stage blob；`&&` 串 HEAD 檢查；commit 前確認 index | 做事的方式 | A | 1（部分） | commit_own.py 規則 1–5 | 已由 Task 158.6 做 | 3 | 3 | 2 | 0 | 0.7 |
| `chore-rules.md` L163–177 | 每次改動後從 root 跑 `check_chores.py`（要給 `--vault`） | 做事的方式 | B | 3 | —（沒有 hook 確保有跑） | git pre-commit hook：staged 檔含 chores/ 或 dashboard/chore-summary.md 時自動跑 check_chores.py --vault .。 | 2 | 3 | 2 | 0 | 0.7 |

## 5. md-style

**表 5：md-style.md**

| 來源與行號 | 規則 | 種類 | 方式 | 層級 | 現有的檢查 | 怎麼做 | 後果 | 成本 | 省的 token | 犯過幾次 | 分數 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `md-style.md` L11 | unordered list 用 `-`，不用 `*` | 檔案的格式 | B | 2 | `check_md_style.py` 規則 2（hook 的規則 14 跑它） | 已由 Task 158.10 做 | 1 | 3 | 1 | 0 | 0.3 |
| `md-style.md` L12–15 | heading 文字不加 `**`；編號寫 `1. name`，不寫 `1\. name` | 檔案的格式 | B | 2 | `check_md_style.py` 規則 3（hook 的規則 14 跑它） | 已由 Task 158.10 做 | 1 | 1 | 1 | 0 | 1.0 |
| `md-style.md` L16–19 | directory tree、ASCII 圖等預排格式的區塊放 fenced code block；會被當 tag 或 heading 的 `\#` 保留跳脫 | 檔案的格式 | B | 2（部分） | `check_md_style.py` 規則 5、6 給 WARN（hook 的規則 14 跑它） | 已由 Task 158.10 做 | 1 | 1 | 1 | 0 | 1.0 |
| `md-style.md` L20–22 | 移除 NotebookLM／Gemini 匯出的 citation marker | 檔案的格式 | B | 2（部分） | `check_md_style.py` 規則 4，只查看起來是原樣貼上的檔（hook 的規則 14 跑它） | 已由 Task 158.10 做 | 1 | 1 | 1 | 0 | 1.0 |
| `md-style.md` L23–26 | 數學寫成 Obsidian math `$…$`／`$$…$$`，display math 單獨一行；改掉 chat export 的跳脫 LaTeX | 檔案的格式 | B | 2 | `check_md_style.py` 規則 1：clean mode 的 reformat_md.py 有差異就 FAIL（含 transform 7；hook 的規則 14 跑它） | 已由 Task 158.10 做 | 1 | 1 | 1 | 0 | 1.0 |
| `md-style.md` L27–38 | prose 一行一句（句尾的定義、例外、heading 與表格等不動、list item 續行縮排）；`skill-groups/external/` 除外 | 檔案的格式 | B | 2 | `check_md_style.py` 規則 1（clean mode，transform 10）與規則 7（twin 一句對一句）；hook 的規則 14 跑它，external／archived 除外 | 已由 Task 158.10 做 | 1 | 3 | 2 | 2（336665d8（CHANGES.md 一行兩句）、reformat-splits-numbered-chapter-names.md） | 1.3 |
| `md-style.md` L39–40 | 繁體中文 twin 和英文檔一句對一句、一行對一行 | 檔案的格式 | B | 2 | `check_parity.py`（chinese skill，逐行比對）；`check_reformat.py --twin`（逐區塊比行數） | — | — | — | — | — | — |
| `md-style.md` L44–58 | 自己寫的檔用 `--mode clean`；用 `--twin` 讓 twin 用同一個 mode | 做事的方式 | C | 3 | — | 留在 md：選 mode 要判斷；可讓 reformat_md.py 在 repo 內檔案預設 `--mode clean`、偵測到 `-tw.md` 時自動加 `--twin`，md 縮成一行。 | 2 | 1 | 0 | 0 | 0.0 |
| `md-style.md` L46–151 | transform 1–10 的行為與限制說明（mode 判斷、各 transform、已知限制） | 做事的方式 | A | 1 | `reformat_md.py` 本身就是這些行為；這段是 script 的說明書，可以搬進它的 docstring | — | — | — | — | — | — |
| `md-style.md` L155–158 | reformat 只能改換行與換行旁的空格，不改字 | 檔案的格式 | B | 2 | `check_reformat.py`（clean mode 有別的字元改變就 fail） | — | — | — | — | — | — |
| `md-style.md` L160–165 | 英文用美式拼法；引文、專有名詞與程式用的名稱不改，STE 檔把它放進 `Technical words:` | 檔案的格式 | B | 2（部分） | `check_ste.py --spelling`（`us-spelling.json`，只查 STE 檔） | 把 check_ste.py --spelling 擴到所有英文 md（pre-commit hook 或 check_md_style.py 呼叫），引文與 code 照舊排除。 | 1 | 1 | 1 | 1（Task 18.7（Task 60 改 8 處英式拼法）） | 2.0 |
| `md-style.md` L166–173 | 文字不寫自己的歷史（舊版、取代的方法）；`tasks/`、`chores/`、`dashboard/` 等紀錄檔除外 | 要判斷的 | C | 3 | —（md 自己說沒有工具查） | 留在 md：是否在寫自己的歷史要判斷；check-skill 已可報出，md 縮成一句。 | 1 | 1 | 0 | 1（435d5431（Task 58 刪 scratch-rules 的歷史句）） | 1.0 |

## 6. 其他 rule doc

**表 6：run-data-rules、skill-writing、tools、report-md-rules**

| 來源與行號 | 規則 | 種類 | 方式 | 層級 | 現有的檢查 | 怎麼做 | 後果 | 成本 | 省的 token | 犯過幾次 | 分數 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `run-data-rules.md` L17–27 | 每個 run 有 `{yymmdd}.{N}`；Step 0 取最大 N 加 1 並立刻寫 run record；三種檔用同一個號碼 | 檔案的格式 | A | 1（部分） | `save_step.py --new-run` 取號並立刻寫 run record（規則 1、2）；`lint_skill.py` 規則 15 查 SKILL.md 有叫它；handoff file 的號碼仍由 skill 自己帶 | 已由 Task 158.9 做 | 2 | 3 | 1 | 0 | 0.3 |
| `run-data-rules.md` L31–45 | 一個 Working Dir（Temp Dir 或 Checkpoint Dir），在 CONFIGURATION 選定，之後叫 Working Dir | 檔案的格式 | B | 2 | `lint_skill.py` 規則 2（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它）：CONFIGURATION 宣告多於一個 Working Dir 就 FAIL | 已由 Task 158.2 做（改成多於一個才 FAIL，沒有也可以） | 2 | 1 | 1 | 0 | 1.0 |
| `run-data-rules.md` L47–56 | 每步輸出寫進 `step_{N}.yaml`，只放輸出；data file 也在 Working Dir，名字寫在 MUST FOLLOW | 檔案的格式 | A | 1（部分） | `save_step.py --run --step` 寫 step file（規則 5、7、8；沒有 Working Dir 的 skill 不寫）；data file 的名字仍由 `check-skill` 1.4 判斷 MUST FOLLOW | 已由 Task 158.9 做 | 2 | 3 | 1 | 0 | 0.3 |
| `run-data-rules.md` L58–70 | 暫存檔放 Working Dir，檔名說明用途、不帶 skill 名；script 不用 `tempfile`／`os.tmpdir()` | 檔案的格式 | B | 2（部分） | `lint_skill.py` 規則 3（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它）：script 用系統暫存目錄就 FAIL，test 與隔離目錄例外；檔名不帶 skill 名不查 | 已由 Task 158.2 做（tempfile 這一半；檔名說明用途留在 md） | 2 | 1 | 2 | 2（80b49b98（Task 146 check_rsdc.py 寫到系統暫存目錄）、684758f2（publish_snapshot.py 用 tempfile）） | 6.0 |
| `run-data-rules.md` L71–75 | script 從目前目錄往上找 workspace root，不用自己的檔案位置找 | 檔案的格式 | B | 2 | `lint_skill.py` 規則 4（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它）：script 從自己的檔往上找 config.yaml 就 FAIL | 已由 Task 158.2 做（只抓 __file__ 往上找 config.yaml；沒做共用 find_root()） | 2 | 1 | 1 | 3（aa815249（Task 100.4 check-skill script 改從 workspace root 讀）、a04f0d11（asd-ste make_review.py）、9bca33c9（check_owner_skill.py）） | 7.0 |
| `run-data-rules.md` L76–78 | 不在 run 裡的 script 用 `temp\<script>-…\` 並在結束前刪掉 | 檔案的格式 | B | 2（部分） | `lint_skill.py` 規則 5（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它）：script 在 workspace 做暫存目錄卻沒有 finally／atexit 刪掉就 FAIL；`temp\<script>-…\` 的命名不查 | 已由 Task 158.2 做（刪除這一半） | 1 | 2 | 1 | 0 | 0.5 |
| `run-data-rules.md` L80–87 | skill 不刪 Working Dir；手動刪時給完整名稱、不用 wildcard | 做事的方式 | C | 2（部分） | clean-checkpoints 的 `clean_checkpoints.py` 是手動清理工具（沒去讀它是否禁止 wildcard） | 留在 md，並在 clean_checkpoints.py 拒絕 wildcard 參數 | 3 | 1 | 0 | 0 | 0.0 |
| `run-data-rules.md` L91–110 | run record 的路徑和欄位（skill、run、prompt、result、stopped_at、steps），以及 stopped_at 怎麼更新 | 檔案的格式 | A | 1 | `save_step.py` 寫 run record 的欄位與 stopped_at、result、end（規則 3、4）；`lint_skill.py` 規則 15 查 SKILL.md 有叫它；不另加 run record 檢查 | 已由 Task 158.9 做 | 2 | 2 | 2 | 1（bf64d78e（Task 100.5 stopped_at 改成每步重寫）） | 2.0 |
| `run-data-rules.md` L111–131 | step 的 time 要讀系統時鐘，taken＝end−begin，只算整分鐘，不估計 | 檔案的格式 | A | 1 | `save_step.py` 從本機時鐘寫 `begin` 與 `end`，agent 不給時間；每個 step 的時間已由 Task 169 拿掉 | 已由 Task 158.9 做 | 1 | 3 | 2 | 2（223d0a12（Task 104 check-skill 改成在 Step 0 讀一次時鐘）、e9bc713e（add-tags 不再跑 Get-Date）） | 1.3 |
| `run-data-rules.md` L132–133 | `run step N` 把新做的步加進 steps 並寫新的 result | 檔案的格式 | A | 1（部分） | `save_step.py --run --prompt --model` 在 prompts 加一項，並重寫 result、stopped_at、移除 end（規則 4）；沒有檢查 run step N 有給 `--prompt` | 已由 Task 158.9 做 | 1 | 3 | 1 | 0 | 0.3 |
| `run-data-rules.md` L135–149 | handoff file 放 `handoff\{skill}\{yymmdd}.{N}.md`；讀的一方用使用者指定的或號碼最大的，並說讀了哪個 | 做事的方式 | B | 2（部分） | `.gitignore` 有 `handoff/`；其他沒有檢查 | 寫 handoff.py（寫入用號碼、讀取取最大號並印出路徑），兩端 skill 改成跑它 | 2 | 2 | 2 | 0 | 1.0 |
| `run-data-rules.md` L151–159 | `database\` 放跨 run 累積的資料，不刪；檔名寫在 MUST FOLLOW | 做事的方式 | C | 2（部分） | `.gitignore` 有 `database/` | 留在 md：database\ 不刪已由 skill 不寫刪除指令保證，.gitignore 已有 | 3 | 1 | 0 | 0 | 0.0 |
| `run-data-rules.md` L161–166 | MD report 放在 vault 裡它的 skill 資料夾，`Run record` 欄位給路徑 | 檔案的格式 | B | 2（部分） | `lint_skill.py` 規則 6（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它）：SKILL.md 寫死 report 路徑就 FAIL；`reportDir` 解析仍是 `scan_skill.py` facts、check-skill 2.1–2.3；`Run record` 欄位不查 | 已由 Task 158.2 做（literal_report_paths 升為 FAIL） | 1 | 2 | 1 | 1（f79712af（Task 165.1 舊規則把 wikiDir 最後一段當 vault）） | 1.0 |
| `run-data-rules.md` L168–184 | 不用 agent scratchpad、系統暫存目錄、workspace root、原始檔旁邊（不需讀 workspace 的測試例外） | 檔案的格式 | B | 2（部分） | `lint_skill.py` 規則 7（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它） 擋 SKILL.md 寫 scratchpad、規則 3 擋 script 用系統暫存目錄；workspace root 與原始檔旁邊不查 | 已由 Task 158.2 做（scratchpad 與系統暫存目錄） | 2 | 1 | 2 | 1（80b49b98（Task 146）） | 4.0 |
| `run-data-rules.md` L186–197 | app 自己的 `temp\` 和 `__pycache__` 不受這些規則管 | 要判斷的 | C | — | —（是範圍說明，不是要求） | — | — | — | — | — | — |
| `skill-writing.md` L16–19 | 改 skill 之前讀 README，同一個 run 做完一起要改的檔和 checks | 做事的方式 | B | 2（部分） | 重複刪掉，只留 `AGENTS-tmp.md` L74–79：一起改由 `check_change_tree.py`（hook 的規則 4）查，checks 由 `run_skill_checks.py`（hook 的規則 12）跑；先讀 README 查不了 | 已由 Task 158.2 做（刪掉 skill-writing.md 這一份） | 2 | 1 | 1 | 0 | 1.0 |
| `skill-writing.md` L20–25 | 每個 skill 有從 `README-tmp.md` 寫的 README；`SKILL.md` 不連到它；`SKILL.md` 有 twin 時 README 也有 twin | 檔案的格式 | B | 2（部分） | `lint_skill.py` 規則 8（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它）：缺 README、有 SKILL twin 無 README twin、SKILL.md 連到 README 就 FAIL；缺 README 也由 `run_skill_checks.py` 規則 1 報；照 README-tmp.md 寫仍由 check-skill 1.2 判斷 | 已由 Task 158.2 做 | 2 | 1 | 1 | 1（bd48ef32（gen-imp-app 改從 README-tmp.md 寫 README）） | 3.0 |
| `skill-writing.md` L26–33 | glossary（TERMINOLOGY／DEDICATED TERMINOLOGY）每個名詞只定義一次，各步不再定義 | 要判斷的 | C | 2（部分） | `check-skill` 1.3、4.1–4.7（facts 加 agent 判斷） | 留在 md（判斷重述要 agent）；scan_skill.py 可加一項：同一個粗體名詞在 glossary 以外再被定義就 WARN | 1 | 1 | 0 | 5（cd58980e（run 261120.14 glossary 重述 routing）、7b7d1625（run 261120.17 steps 與 MUST FOLLOW 重述 glossary）、9ac6f28f（check-rsdc 重述 MUST FOLLOW）） | 5.0 |
| `skill-writing.md` L34–37 | 每一步自足，不往後引用（forward reference） | 檔案的格式 | B | 2（部分） | `lint_skill.py` 規則 9（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它） 只報 WARN（控制流程要人判斷） | 已由 Task 158.2 做（由 facts 改成 WARN，不是 FAIL） | 2 | 1 | 1 | 0 | 1.0 |
| `skill-writing.md` L38–44 | 能用程式確定做的步就跑 script；在 README「Files Each Step Uses」只說一次 | 要判斷的 | C | 2（部分） | `check-skill` 1.12 | 留在 md：一步能不能 script 化要判斷，check-skill 1.12 已涵蓋 | 2 | 1 | 0 | 0 | 0.0 |
| `skill-writing.md` L45–47 | skill 跑的程式不用 LLM | 檔案的格式 | B | 2 | `lint_skill.py` 規則 10（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它）：skill 的程式 import LLM 套件就 FAIL | 已由 Task 158.2 做 | 2 | 1 | 1 | 0 | 1.0 |
| `skill-writing.md` L48–52 | 每步一句 Purpose，放在 README「Step Purposes」，不重述做法 | 要判斷的 | C | 2（部分） | `scan_skill.py` step_purposes → `check-skill` 1.10、1.11（品質要人判斷） | 留在 md：Purpose 的品質要判斷，scan_skill.py 已檢查有無 | 1 | 1 | 0 | 0 | 0.0 |
| `skill-writing.md` L53–56 | 步驟寫動作，不寫單一 agent 才有的 tool 名稱 | 檔案的格式 | B | 2 | `lint_skill.py` 規則 11（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它）：SKILL.md 寫只有一個 agent 才有的 tool 名稱就 FAIL；check-skill 5.6 | 已由 Task 158.2 做 | 2 | 1 | 1 | 2（0e00b2d7（Task 97.3 check-skill 用 vscode_askQuestions）、69e67888（Task 124 gen-skill 假設 VS Code）） | 5.0 |
| `tools.md` L14–27 | 搜尋一律用 `rg`，不用 `grep`（macOS 的 `ugrep`） | 做事的方式 | B | 3 | —（可以用 PreToolUse hook 擋 `grep`） | Claude Code PreToolUse hook 擋 Bash 指令開頭是 grep（git grep 除外），md 只留一行 | 1 | 3 | 2 | 0 | 0.7 |
| `tools.md` L29–39 | 照要知道的事選 rg 旗標；確認沒有命中用 `-c`／`-l` | 做事的方式 | C | 3 | — | 留在 md | 1 | 1 | 0 | 0 | 0.0 |
| `tools.md` L40–42 | 驗證用的搜尋要涵蓋所有可能含該字串的目錄 | 要判斷的 | C | 3 | — | 留在 md | 2 | 1 | 0 | 0 | 0.0 |
| `tools.md` L44–79 | 只讀需要的範圍：預設 `rg -B/-A`，多處命中或沒有 pattern 時用 `sed -n` | 做事的方式 | C | 3 | — | 留在 md（省 token 的讀檔習慣無法以 script 判斷） | 1 | 1 | 0 | 0 | 0.0 |
| `tools.md` L81–90 | `cat` 只用在小檔或規則要求全讀時；不一次 `cat` 多個大檔 | 做事的方式 | B | 3 | — | Claude Code PreToolUse hook：cat 的檔合計超過門檻（例如 20 KB）就擋，改用 rg／sed -n | 1 | 3 | 1 | 0 | 0.3 |
| `tools.md` L92–97 | 檢查 JSON／YAML 只印下一步要用的欄位 | 做事的方式 | C | 3 | — | 留在 md | 1 | 1 | 0 | 0 | 0.0 |
| `report-md-rules.md` L9–14 | report 檔名寫在 MUST FOLLOW；路徑 `{wikiDir}\{skill}\…`，從 `config.yaml` 讀 wikiDir，不寫死 | 檔案的格式 | B | 2（部分） | `check-skill` 2.1–2.3、1.4 | 由共用 report_path.py 從 config.yaml 算出 report 路徑，check-skill 2.1–2.3 改用它的結果判 FAIL | 2 | 2 | 1 | 0 | 0.5 |
| `report-md-rules.md` L13–14、L39 | report 已存在時保留 Created，更新 header，刪掉 header 之後的內容 | 做事的方式 | A | 3 | — | 寫 write_report_header.py：已存在時保留 Created、更新 header、刪掉 header 後的內容 | 2 | 2 | 1 | 0 | 0.5 |
| `report-md-rules.md` L15–33 | header template：Skill、Run record、Created、Updated、Prompt | 檔案的格式 | A | 3 | —（沒有 script 產生或檢查 report header） | 同一支 write_report_header.py 從 template 產生 header，並加 --check 驗證欄位 | 1 | 2 | 1 | 0 | 0.5 |
| `report-md-rules.md` L34–40、L48–51 | DATETIME 讀系統時鐘；寫入內容的每一步結束時更新 Updated | 檔案的格式 | A | 3 | — | write_report_header.py --touch 讀系統時鐘更新 Updated，各寫入步結束時跑它 | 1 | 2 | 1 | 2（e9bc713e（add-tags 的 Updated 不再用 PowerShell Get-Date）、811e0d03（Task 51 Updated 欄位）） | 1.5 |
| `report-md-rules.md` L41–45 | Prompt 記標準的 `/<skill> args` 呼叫，不記外面包的文字 | 要判斷的 | C | 3 | — | 由 write_report_header.py 接收 /<skill> args 寫入 Prompt；規則留一行 | 1 | 2 | 1 | 0 | 0.5 |
| `report-md-rules.md` L54–60 | 能用檔案編輯 tool 寫 report 就直接寫，不經 shell | 做事的方式 | C | 3 | — | 留在 md | 1 | 1 | 0 | 0 | 0.0 |
| `report-md-rules.md` L61–84 | 不經 PowerShell 雙引號字串；用 single-quoted here-string、UTF-8 無 BOM；寫完讀 bytes 確認 | 做事的方式 | C | 3 | — | Task 158.2 決定不做：`write_report_header.py` 不存在 | 2 | 2 | 2 | 3（4abaa0d8（write-note Step 0 不再跑 PowerShell）、e4ac98ec（write-note-new-files）、e9bc713e（add-tags）） | 4.0 |

## 7. memory 的 feedback

memory 在 `~/.claude/projects/<這個 workspace>/memory/`，只在這台電腦。

**表 7：memory 的 feedback**

| 來源與行號 | 規則 | 種類 | 方式 | 層級 | 現有的檢查 | 怎麼做 | 後果 | 成本 | 省的 token | 犯過幾次 | 分數 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `memory: ask-five-questions-before-changes.md` | 改任何內容之前至少問使用者 5 個問題（兩輪），有 go-ahead 也要問 | 做事的方式 | C | 3 | — | 留在 md（memory）：問問題屬於對話，無法以 script 檢查 | 2 | 1 | 0 | 1（memory ask-five-questions-before-changes.md（2026-10-11 直接改了 task-20.md）） | 2.0 |
| `memory: blob-staging-keeps-line-endings.md` | 用 Python 組 blob 時用 bytes 保留 CRLF／LF；staging 後看 `git diff --cached --stat` | 做事的方式 | A | 1（部分） | commit_own.py（以 bytes 組 blob，CRLF 照 HEAD）；pre-commit hook 規則 9（WARN） | 已由 Task 158.6 做 | 3 | 2 | 2 | 1（memory blob-staging-keeps-line-endings.md（23bd632 把 check_tasks.py 整檔轉成 LF）） | 2.5 |
| `memory: no-co-authored-by.md` | commit message 不放 `Co-Authored-By` | 檔案的格式 | B | 2 | commit-msg hook 規則 2 | 已由 Task 158.6 做 | 1 | 1 | 2 | 1（memory no-co-authored-by.md） | 3.0 |
| `memory: reply-in-traditional-chinese.md` | 所有 reply 用繁體中文，長的 hand-back 也一樣 | 做事的方式 | C | 3 | — | 留在 md（memory），或 Claude Code Stop hook 檢查 reply 中文字比例 | 1 | 3 | 0 | 1（memory reply-in-traditional-chinese.md（2026-10-10 gen-rsdc-app hand-back 用英文）） | 0.3 |
| `memory: read-skill-readme-before-changing.md` | 改 skill 的任何檔之前先讀 README，做完 ⇄ 一起要改的檔並跑 checks | 做事的方式 | B | 2（部分） | memory 只留兩點；規則在 `AGENTS-tmp.md` L74–79，一起改由 `check_change_tree.py`（hook 的規則 4）查，checks 由 `run_skill_checks.py`（hook 的規則 12）跑 | 已由 Task 158.2 做（memory 縮短，只留問五個問題與 Dataflow 同步） | 2 | 1 | 2 | 1（memory read-skill-readme-before-changing.md（2026-10-11）） | 4.0 |
| `memory: rule-wording-follow-not-write-to.md` | 英文規則寫「follow <file>」，不寫「write … to <file>」 | 要判斷的 | B | 3 | —（`check_ste.py` 沒有這個 pattern，但可以加） | 在 check_ste.py 加一個 pattern：「write … to [file]」就 WARN，memory 刪掉 | 1 | 1 | 2 | 1（memory rule-wording-follow-not-write-to.md（06f479a）） | 3.0 |
| `memory: task-todo-planning-step.md` | 新 task 從 `Task-tmp.md` 做：head 的順序、7 個 chapters、3. 規劃 的 4 個 section、日誌由舊到新且只記 Goal 的工作 | 檔案的格式 | A | 1（部分） | `new_task.py` 從 Task-tmp.md 做出檔；`check_tasks.py` 規則 15、16、21、22、25 查格式（hook 的規則 10 跑它）；「只記 Goal 的工作」要判斷 | 已由 Task 158.4 做 | 1 | 1 | 2 | 1（memory task-todo-planning-step.md（2026-11-19 Task 143）） | 3.0 |
| `memory: task-commit-prefix.md` | commit 用 `task N: `／`task N.M: `／`chore N: ` 當 prefix | 檔案的格式 | B | 2 | commit-msg hook 規則 1 | 已由 Task 158.6 做 | 1 | 3 | 2 | 1（memory task-commit-prefix.md（2026-10-12 使用者要求 prefix task 23）） | 1.0 |
| `memory: workspace-tasks-md.md` | 新 task 檔用 `cp -n` 放上去並先查最大號碼；index 有別的 session 的檔就等；比對 HEAD 加上自己的列組成的 blob | 做事的方式 | A | 1（部分） | `new_task.py` 先 fetch、取最大號加 1、用 O_EXCL 建檔不蓋過；blob 與 index 的部分由 `commit_own.py`（Task 158.6）；commit_own.py 規則 1、3–5；new_task.py（Task 158.4） | 已由 Task 158.4 與 Task 158.6 做 | 3 | 2 | 2 | 1（memory workspace-tasks-md.md） | 2.5 |
| `memory: write-tool-decodes-unicode-escapes.md` | 程式裡的 `\uXXXX` 用 Bash 加 Python 寫；寫完掃 Cf／Zl／Zp 字元 | 做事的方式 | B | 2 | pre-commit hook 規則 7（scan_invisible.py） | 已由 Task 158.6 做 | 2 | 3 | 2 | 1（memory write-tool-decodes-unicode-escapes.md（2026-10-07 mermaid-view regex 裡的 BOM）） | 1.3 |
| `memory: template-comparison-format.md` | RSDC template 比較用條列的 Seq 區塊，帶 🟢🟡🔴、行號和 tw 內容，不用表格 | 檔案的格式 | C | 3 | — | 留在 md（memory）：reply 的呈現格式無法以 script 檢查 | 1 | 1 | 0 | 1（memory template-comparison-format.md（2026-10-10 表格超出頁面）） | 1.0 |

## 8. 各 skill 的 MUST FOLLOW

每個 skill 只是重述 common rule doc 的條目合成一列，標「重述 <rule doc>」；skill 自己的規則一條一列。

**表 8：各 skill 的 MUST FOLLOW**

| 來源與行號 | 規則 | 種類 | 方式 | 層級 | 現有的檢查 | 怎麼做 | 後果 | 成本 | 省的 token | 犯過幾次 | 分數 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asd-ste/SKILL.md` L131–137 | 一次只跑一個步驟並顯示編號；`run step N` 只跑 Step N，接在 source file 最新的 run 上（用 `draft.py runs` 找），缺少需要的 step file 就說要先跑哪一步並停下 | 做事的方式 | C | 2（部分） | `draft.py runs` 列出 run；check-skill 準則 1.4 只看 SKILL.md 有沒有宣告（agent 判斷，不是 script） | 由 SKILL-tmp.md 依 skill 有無 selector、step file、MD report 產生標準行，scan_skill.py 比對 MUST FOLLOW 與 template 一致；結尾連結交給 obsidian_link.py 產生 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `asd-ste/SKILL.md` L138–140、L172–174 | 不寫 MD report，只寫 run record；commit、TW twin、取代只在使用者同意後做，commit 只放 draft，Step 7 不 commit | 做事的方式 | B | 2（部分） | `lint_skill.py` 規則 12（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它）：commit 的 step 前沒有問使用者與 On a yes 就 FAIL；只 commit draft 與 Step 7 不 commit 留在 md | 已由 Task 158.2 做（G-commit；pre-commit hook 擋非 draft 沒做） | 3 | 3 | 1 | 0 | 0.3 |
| `asd-ste/SKILL.md` L141、L143–145、L149、L153–154 | 重述 run-data-rules.md：Obey 行，加上 begin 時間取自系統時鐘、不估算時間，最後一步寫 `result: completed`，停下時寫 `result: stopped` 與 `stopped_at`，不刪 Working Dir 的檔案 | 做事的方式 | A | 1（部分） | `save_step.py` 寫 time、`result`、`stopped_at`；重述已刪，`lint_skill.py` 規則 14 擋 Obey 行之後重述 run-data-rules.md（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它） | 已由 Task 158.2 做（G1：刪掉重述） | 2 | 1 | 3 | 1（b377873 (Task 100.5)） | 5.0 |
| `asd-ste/SKILL.md` L142–145 | step file 與 run record 只能用 `save_step.py` 寫，不能手寫；Step 7 用 `--last` | 做事的方式 | A | 1（部分） | `save_step.py` 寫 step file；`lint_skill.py` 規則 15 查有跑 step saver；手寫沒有東西擋 | Task 158.2 決定不做：簽章是 run 的行為，靜態掃描看不到，留在 md | 2 | 1 | 1 | 0 | 1.0 |
| `asd-ste/SKILL.md` L146–149 | Working Dir 的每個檔案只有一個 writer step（列出每步的檔名）；唯一例外是 `draft.py recheck` 寫 Step 3 的檔案 | 檔案的格式 | B | 2（部分） | check-skill 準則 6.4：`scan_skill.py` 從 README Dataflow 算出的 `multi_writer_records` | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `asd-ste/SKILL.md` L150–152 | 同一個 source file 的 review 狀態會帶到下一個 run：沒有 `step_6-status.json` 的 run 就用最新的前一個 run 的那份，並說是哪一個 run | 做事的方式 | A | 1 | `make_review.py` 讀前一個 run 的 `step_6-status.json` | — | — | — | — | — | — |
| `asd-ste/SKILL.md` L155–158 | 使用者核准 draft 之前，source file 是唯讀的；有缺陷只回報，只有 Step 7 用核准的 draft 取代它 | 做事的方式 | C | 3 | — | Task 158.6 決定不做：判斷不準（hook 看不出 draft 是否已核准），留在 md | 3 | 3 | 1 | 0 | 0.3 |
| `asd-ste/SKILL.md` L159–161 | 拒絕 TW twin、STE 檔與非英文的 source | 做事的方式 | A | 1 | `draft.py paths`（是否 twin、是否 `ste`）；`check_ste.py` 的 `NOT-ENGLISH` verdict | — | — | — | — | — | — |
| `asd-ste/SKILL.md` L162–163 | 不改 kept span（heading、identifier、路徑、連結目標、placeholder） | 檔案的格式 | B | 2 | `check_ste.py --src --ste`：kept span 遺失就 [FAIL] | — | — | — | — | — | — |
| `asd-ste/SKILL.md` L164–167 | 保留每一個陳述：STE 只改說法不改內容；不能改寫的就保留原字並在 Step 2 列出 | 要判斷的 | C | 3 | —（md 本身說「no script finds it」） | 留在 md（STE 改寫是否保留語意要 agent 判斷） | 2 | 3 | 0 | 0 | 0.0 |
| `asd-ste/SKILL.md` L168–169 | header quote 的日期與 fingerprint 不手寫，只能由 `depends_on.py record` 寫 | 檔案的格式 | A | 1（部分） | depends_on.py record／check；pre-commit hook 規則 8（WARN） | 已由 Task 158.6 做（WARN，hook 分不出手寫與依賴改了） | 2 | 1 | 1 | 0 | 1.0 |
| `asd-ste/SKILL.md` L170–171 | draft 用 UTF-8 無 BOM，用建檔／編輯工具寫，不經 shell 字串 | 檔案的格式 | B | 2（部分） | `check_ste.py` L1025 檢查 BOM；被 shell 改掉的 backtick 或 `$` 沒有檢查 | 在 draft.py 讀檔時檢查 UTF-8 無 BOM、失敗就停；md 只留一行 | 1 | 1 | 1 | 0 | 1.0 |
| `asd-ste/SKILL.md` L175–177 | 結束前用可點的 Markdown 連結顯示 draft、review 頁與 run record 的路徑（Step 7 之後改成 source file），連結目標從 workspace 起算、用正斜線 | 做事的方式 | A | 1（部分） | `obsidian_link.py <path> --md` 印出 draft、run record 等從 workspace 起算的連結；有沒有顯示仍只寫在 md | 已由 Task 158.9 做 | 1 | 1 | 1 | 0 | 1.0 |
| `ask-note/SKILL.md` L60–63 | 一次只跑一個步驟；沒有 `run step N` selector，不能自創 selector | 做事的方式 | C | 3 | check-skill 準則 1.4（agent 判斷宣告） | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `ask-note/SKILL.md` L64–66 | 不寫 MD report 也不寫 step file，只寫 run record；不寫 vault、不改 note | 做事的方式 | C | 1（部分） | `search_notes.py` 不寫檔（README 的手動測試確認這點） | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `ask-note/SKILL.md` L74–75 | 重述 run-data-rules.md：Obey 行，加上 Step 4 之前停下的 run 寫 `result: stopped` 與 `stopped_at` | 做事的方式 | B | 2（部分） | `lint_skill.py` 規則 14 擋 Obey 行之後重述 run-data-rules.md（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它）；只抓 stopped、`stopped_at`、時鐘等字樣 | 已由 Task 158.2 做（G1：刪掉重述，只留 Obey 行） | 2 | 1 | 3 | 1（b377873 (Task 100.5)） | 5.0 |
| `ask-note/SKILL.md` L67–69 | 只依 Notes Dir 作答；不呼叫 API、不靠記憶或先前對話補洞，答不出的部分要說出來 | 要判斷的 | C | 3 | — | 留在 md（只依 Notes Dir 作答要 agent 自律） | 2 | 3 | 0 | 0 | 0.0 |
| `ask-note/SKILL.md` L70–71 | 答案的每個 claim 都要對得上 Evidence Table 的一列，對不上就刪掉或改寫 | 要判斷的 | C | 3 | — | 留在 md（claim 對 Evidence Table 要 agent 判斷） | 2 | 3 | 0 | 0 | 0.0 |
| `ask-note/SKILL.md` L72–73 | Evidence Table 是最後顯示的內容，後面只能接 run record 的連結 | 做事的方式 | C | 3 | — | 留在 md（輸出順序，一行即可） | 1 | 3 | 0 | 0 | 0.0 |
| `ask-note/SKILL.md` L76–79 | 結束前用可點的 Markdown 連結顯示 run record 路徑，提早停下的 run 也一樣 | 做事的方式 | C | 3 | — | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `c4/SKILL.md` L79–82 | 一次只跑一個步驟；`run step N` 只跑 Step N，前面步驟的輸出從 step file 讀 | 做事的方式 | C | 3 | check-skill 準則 1.4（agent 判斷宣告） | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `c4/SKILL.md` L83–84 | 只在 macOS 與 Linux 上跑（Viewer Opener 要用 process tools 與獨立的 session） | 做事的方式 | B | 2 | c4 `gate.py` 規則 1（Step 0 跑它，非 macOS／Linux 就 FAIL） | 已由 Task 158.3 做 | 1 | 1 | 1 | 0 | 1.0 |
| `c4/SKILL.md` L85–86 | 不寫 MD report；產出是 workspace file、view files，以及 Structurizr local 顯示的圖 | 做事的方式 | C | 3 | check-skill 準則 1.4（agent 判斷宣告） | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `c4/SKILL.md` L87 | 重述 run-data-rules.md：只有 Obey 行 | 做事的方式 | B | 2（部分） | `lint_skill.py` 規則 14 擋 Obey 行之後重述 run-data-rules.md（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它）；只抓 stopped、`stopped_at`、時鐘等字樣 | 已由 Task 158.2 做（G1：刪掉重述，只留 Obey 行） | 2 | 1 | 3 | 1（b377873 (Task 100.5)） | 5.0 |
| `c4/SKILL.md` L88–95 | Working Dir 的每個檔案只有一個 writer step；後面的步驟把決定寫進自己的 step file；第一個 writer 重跑會清掉後面的結果 | 檔案的格式 | B | 2（部分） | check-skill 準則 6.4：`scan_skill.py` 的 `multi_writer_records` | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `c4/SKILL.md` L96–97 | 只讀 app 的 source，不讀 RSDC 或它的 twin | 做事的方式 | C | 3 | —（check-skill 準則 4.4 拿這一條當重述 c4-modeling-rules.md 的例子） | 留在 md（不讀 RSDC 是讀取範圍的自律） | 2 | 3 | 0 | 0 | 0.0 |
| `c4/SKILL.md` L98–100 | model 裡只放 source 給的東西：每個項目都有 `source`，workspace file 把它留成每個 element 的 property `source` | 檔案的格式 | B | 2（部分） | `check_dsl.py` 的 `no_source`（只查 element；relationship 與 deployment node 沒查） | 在 c4 的 workspace 檢查 script 加一項：每個 element 沒有 property source 就 FAIL | 2 | 1 | 1 | 0 | 1.0 |
| `c4/SKILL.md` L101 | description、動詞片語、view 標題與註解都用英文寫 | 檔案的格式 | B | 3 | — | 在 c4 的檢查 script 加一項：description、view 標題含 CJK 字元就 FAIL | 1 | 1 | 1 | 0 | 1.0 |
| `c4/SKILL.md` L102–103 | 更新時保留使用者在現有 workspace file 定下的 element 名稱，以及 source 沒給的 deployment | 檔案的格式 | B | 2（部分） | `check_dsl.py --previous` 的 `diff`（`renamed` 會報名稱變動，但不擋） | 在 c4 的更新 script 比對舊 workspace，element 改名或 deployment 消失就警告 | 2 | 2 | 1 | 0 | 0.5 |
| `c4/SKILL.md` L104–105 | workspace file 只用本機的 structurizr 指令檢查，不把 DSL 送到遠端 server | 做事的方式 | A | 1 | `check_dsl.py` 跑本機的 structurizr 指令 | — | — | — | — | — | — |
| `c4/SKILL.md` L106–110 | 結束前用可點的 Markdown 連結顯示 run record 路徑，只跑一步的 run 也一樣 | 做事的方式 | C | 3 | — | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `check-md-deps/SKILL.md` L64–66 | 一次只跑一個步驟；沒有 `run step N` selector，每次都是完整的 run | 做事的方式 | C | 3 | check-skill 準則 1.4（agent 判斷宣告） | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `check-md-deps/SKILL.md` L67–68 | 不寫 MD report 也不寫 step file；除了 run record，只在 Step 3 改 target file，TW twin 只透過 `chinese` skill 改 | 做事的方式 | B | 2（部分） | `lint_skill.py` 規則 13（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它） 只報 WARN：step 寫的檔要在 README 的 tree 裡；只有 Step 3 改 target file、twin 走 chinese 留在 md | 已由 Task 158.2 做（改成通用的 G-writes） | 2 | 1 | 1 | 0 | 1.0 |
| `check-md-deps/SKILL.md` L69–70 | 使用者指名要套用的建議之前，除了 run record 什麼檔都不改 | 做事的方式 | C | 3 | — | 留在 md（使用者指名之前不改檔，一行即可） | 2 | 3 | 0 | 0 | 0.0 |
| `check-md-deps/SKILL.md` L71–72 | 只有讀過變動處、確認 target file 仍成立的 dependency 才建議 `record` | 要判斷的 | C | 3 | — | 留在 md（是否仍成立要 agent 讀過才知道） | 2 | 3 | 0 | 0 | 0.0 |
| `check-md-deps/SKILL.md` L73 | 重述 run-data-rules.md：只有 Obey 行 | 做事的方式 | B | 2（部分） | `lint_skill.py` 規則 14 擋 Obey 行之後重述 run-data-rules.md（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它）；只抓 stopped、`stopped_at`、時鐘等字樣 | 已由 Task 158.2 做（G1：刪掉重述，只留 Obey 行） | 2 | 1 | 3 | 1（b377873 (Task 100.5)） | 5.0 |
| `check-md-deps/SKILL.md` L74–75 | Step 2 結束時用可點的 Markdown 連結顯示 run record 路徑，Step 3 有跑的話它結束時再顯示一次 | 做事的方式 | C | 3 | — | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `check-rsdc/SKILL.md` L115–120 | 一次只跑一個步驟；沒有 selector，每次都是完整的 run；Step 5 也不算 selector | 做事的方式 | C | 3 | check-skill 準則 1.4（agent 判斷宣告） | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `check-rsdc/SKILL.md` L121–125 | Steps 0–4 不改 checked RSDC 與它的 twin（連空白都不改）；Step 5 只改使用者選的 entry 與 direct fix | 做事的方式 | B | 2（部分） | `check_rsdc.py` 規則 2 `--record-hash`／`--verify-hash`（check-rsdc Step 1 記、Step 4 比）；Step 5 只改選的 entry 不查 | 已由 Task 158.7 做 | 3 | 1 | 1 | 0 | 1.0 |
| `check-rsdc/SKILL.md` L126–129 | 不寫 MD report 也不寫 step file；只在 Working Dir 寫 checker output、entries file、review page，並寫 run record，Step 5 才寫 RSDC 與它的 twin | 做事的方式 | B | 2（部分） | `lint_skill.py` 規則 13（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它） 只報 WARN：step 寫的檔要在 README 的 tree 裡 | 已由 Task 158.2 做（改成通用的 G-writes） | 2 | 1 | 1 | 0 | 1.0 |
| `check-rsdc/SKILL.md` L130–131 | 重述 run-data-rules.md：Obey 行，加上 Step 4 結束前停下的 run 寫 `result: stopped` 與 `stopped_at` | 做事的方式 | B | 2（部分） | `lint_skill.py` 規則 14 擋 Obey 行之後重述 run-data-rules.md（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它）；只抓 stopped、`stopped_at`、時鐘等字樣 | 已由 Task 158.2 做（G1：刪掉重述，只留 Obey 行） | 2 | 1 | 3 | 1（b377873 (Task 100.5)） | 5.0 |
| `check-rsdc/SKILL.md` L132–140 | Working Dir 的每個檔案只有一個 writer；status file 只由 review server 寫；Step 5 每跑一次 checker 就寫新的 `checker-<n>-after.txt` | 檔案的格式 | B | 2（部分） | check-skill 準則 6.4：`scan_skill.py` 的 `multi_writer_records` | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `check-rsdc/SKILL.md` L141–143 | 每個決定只依 RSDC 與 RSDC Standard 的文字，不讀系統的程式碼 | 要判斷的 | C | 3 | — | 留在 md（不讀程式碼是判斷來源的自律） | 2 | 3 | 0 | 0 | 0.0 |
| `check-rsdc/SKILL.md` L144–149 | 結束前用可點的 Markdown 連結顯示 run record 路徑；還沒寫 run record 就停下時不給路徑，說明停在哪裡 | 做事的方式 | C | 3 | — | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `check-rsdc/SKILL.md` L150–156 | report 裡的每個檔案與行號都是可點的絕對路徑連結 `[<file>:<n>](<absolute-path>:<n>)`（正斜線，有空格時用 `<…>` 包住）；entries file 改用 line reference | 檔案的格式 | B | 1（部分） | `make_review.py` 把 `{{en:N}}`／`{{tw:N}}` 轉成 review 頁的連結；chat 裡的連結沒有檢查 | 由 obsidian_link.py 加 --line 產生 `[file:n](abs:n)` 連結，md 只留一行 | 1 | 1 | 1 | 0 | 1.0 |
| `check-skill/SKILL.md` L104–108 | 一次只跑一個步驟；沒有 selector，不能自創；Step 6 也不算 selector | 做事的方式 | C | 3 | check-skill 準則 1.4（agent 判斷宣告） | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `check-skill/SKILL.md` L109–112 | Steps 0–5 不改被檢查的 skill；Step 6 只改使用者選的 entry，明顯的修正也要等使用者選 | 做事的方式 | C | 3 | — | check-skill 的 Step 0 記下被檢查 skill 的 git hash，Step 5 結束時比對，有變就 FAIL | 3 | 1 | 1 | 0 | 1.0 |
| `check-skill/SKILL.md` L113–117 | 不寫 MD report 也不寫 step file；facts file、entries file、review page、status file 各只有一個 writer；其他打開的檔案只讀不寫 | 檔案的格式 | B | 2（部分） | check-skill 準則 6.4：`scan_skill.py` 的 `multi_writer_records` | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `check-skill/SKILL.md` L118–120 | Skills Dashboard 只能合併、不能整份重寫，不可手改：這次沒查的 skill 與 check 保留原值與日期 | 檔案的格式 | A | 1 | `update_dashboard.py` 負責合併 | — | — | — | — | — | — |
| `check-skill/SKILL.md` L121 | 重述 run-data-rules.md：只有 Obey 行 | 做事的方式 | B | 2（部分） | `lint_skill.py` 規則 14 擋 Obey 行之後重述 run-data-rules.md（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它）；只抓 stopped、`stopped_at`、時鐘等字樣 | 已由 Task 158.2 做（G1：刪掉重述，只留 Obey 行） | 2 | 1 | 3 | 1（b377873 (Task 100.5)） | 5.0 |
| `check-skill/SKILL.md` L122–125 | 結束前顯示 dashboard（`obsidian://` URI）與 run record（從 workspace 起算、正斜線）的可點連結；提早停下時也要顯示，並說 dashboard 沒更新 | 做事的方式 | C | 3 | — | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `check-skill/SKILL.md` L126–135 | report 引用的每個檔案與行號都是可點的絕對路徑連結（正斜線、用 `<…>` 包住、範圍連到第一行、不連續的行分開引用）；entries file 改用 line reference | 檔案的格式 | B | 1（部分） | `make_review.py` 把 line reference 轉成 review 頁的連結；chat 裡的連結沒有檢查 | 由 obsidian_link.py 加 --line 產生行號連結（範圍連第一行），md 只留一行 | 1 | 1 | 2 | 0 | 2.0 |
| `check-wiki-doc/SKILL.md` L36–37 | 一次只跑一個步驟；沒有 selector，每次都是完整的 run | 做事的方式 | C | 3 | check-skill 準則 1.4（agent 判斷宣告） | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `check-wiki-doc/SKILL.md` L38–39 | 不寫 MD report 也不寫 step file；改的是架構文件、待查文件與 HTML 依賴圖，並寫 run record | 做事的方式 | C | 3 | check-skill 準則 1.4（agent 判斷宣告） | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `check-wiki-doc/SKILL.md` L40–41 | 重述 run-data-rules.md：Obey 行，加上 Step 4 之前停下的 run 寫 `result: stopped` 與 `stopped_at` | 做事的方式 | B | 2（部分） | `lint_skill.py` 規則 14 擋 Obey 行之後重述 run-data-rules.md（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它）；只抓 stopped、`stopped_at`、時鐘等字樣 | 已由 Task 158.2 做（G1：刪掉重述，只留 Obey 行） | 2 | 1 | 3 | 1（b377873 (Task 100.5)） | 5.0 |
| `check-wiki-doc/SKILL.md` L42–45 | 結束前用可點的 Markdown 連結顯示 run record 路徑，提早停下的 run 也一樣 | 做事的方式 | C | 3 | — | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `chinese/SKILL.md` L73–77 | 逐步執行並標出步驟編號；`run step N` 只跑 Step N，無 step file，各步從 prompt 與磁碟重推，仍先取 Run Number 並寫 run record | 做事的方式 | C | 1（部分） | SKILL-tmp.md 提供骨架；check-skill 準則 1.4 判斷有無宣告（agent 判斷，不是 script） | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `chinese/SKILL.md` L81、L101 | 重述 run-data-rules.md、tw-keep-english.md（reference）：只連結，Run Number、run record 與 keep-English 規則都在該檔 | 做事的方式 | B | 2（部分） | `lint_skill.py` 規則 14 擋 Obey 行之後重述 run-data-rules.md（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它）；只抓 stopped、`stopped_at`、時鐘等字樣 | 已由 Task 158.2 做（G1：刪掉重述，只留 Obey 行） | 2 | 1 | 3 | 1（b377873 (Task 100.5)） | 5.0 |
| `chinese/SKILL.md` L78–80 | 不產 MD report 與 step file；只寫 twin、run record、keep-English list（只加詞），以及 Step 4 的 commit | 做事的方式 | B | 2（部分） | `lint_skill.py` 規則 13（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它） 只報 WARN（G-writes），規則 12 擋 commit 前沒有 gate（G-commit） | 已由 Task 158.2 做（改成通用的 G-writes 與 G-commit） | 2 | 1 | 1 | 0 | 1.0 |
| `chinese/SKILL.md` L82–87 | 只在 user 同意後 commit，只 commit 本 run 的檔案，不 push、不開 branch、不 amend；source 檔唯讀，發現缺陷只回報 | 做事的方式 | C | 3 | —（hook 規則 13 只查改了的 twin 有 chinese run，不查本條） | Task 158.6 決定不做：判斷不準，同意與否與本 run 的檔留在 md | 3 | 3 | 1 | 0 | 0.3 |
| `chinese/SKILL.md` L88–90 | 拒絕已是繁體中文或檔名以 `-tw.md` 結尾的 source；語言以 `scan_md.py` 的判定為準 | 檔案的格式 | B | 2 | `scan_md.py` verdict `ALREADY-CHINESE`；Step 0 檢查檔名 | — | — | — | — | — | — |
| `chinese/SKILL.md` L91–100 | kept-English span 不翻；template 的共用行照抄 template twin；glossary term 指定義時保持英文 | 要判斷的 | B | 2（部分） | `check_parity.py`：placeholder、inline code（改單向計數）、link target、template 共用行、glossary 粗體次數（FAIL）；未加粗與 `--keep` 為 WARN（hook 的規則 12 與 15 跑它） | Task 158.8 決定不做：不把 `audit_keep_english.py` 加進 chinese 的 Step 3，Step 3 與 hook 的 `--keep` 已是同一個搜尋 | 1 | 1 | 2 | 3（0f916ab (chore 2)、2bc3ee5 (chore keep-english)、5d0339a (Task 150)） | 5.0 |
| `chinese/SKILL.md` L102–109 | frontmatter 只翻 `description`，寫成 `>-` folded scalar 並用 `yaml.safe_load` 驗證；無 frontmatter 時逐行對應，不在兩個中文字之間斷行 | 檔案的格式 | B | 2（部分） | `check_parity.py`：frontmatter parses、keys、name、description 是 `>-`（FAIL，Task 158.8 加）、行數與行種類；兩個中文字之間斷行只 WARN（hook 的規則 12 與 15 跑它） | 已由 Task 158.8 做 | 2 | 1 | 2 | 0 | 2.0 |
| `chinese/SKILL.md` L110–112 | twin 有 baseline 時只翻 change set，其餘行逐 byte 保留 | 檔案的格式 | B | 2 | `diff_md.py --verify`（未變的行不同即 exit 1） | — | — | — | — | — | — |
| `chinese/SKILL.md` L113–123 | bold 要能渲染；UTF-8 無 BOM，不經 PowerShell 雙引號 echo；標點跟隨 span 的語言（全形、`——`）；中英之間空一格 | 檔案的格式 | B | 2（部分） | `check_parity.py`：no BOM（FAIL）；bold 不渲染、中英空格、半形標點緊鄰中文字（WARN，半形標點由 Task 158.8 加）；`——` 與 PowerShell 不查（hook 的規則 12 與 15 跑它） | 已由 Task 158.8 做（半形標點 WARN） | 1 | 1 | 2 | 0 | 2.0 |
| `chinese/SKILL.md` L124–131 | 結束前用可點擊的 Markdown link 顯示 twin 與 run record 的路徑 | 做事的方式 | C | 1（部分） | SKILL-tmp.md 提供條文 | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `clean-checkpoints/SKILL.md` L64–67 | 逐步執行；`run step N` 從 step file 讀前面各步的輸出 | 做事的方式 | C | 1（部分） | SKILL-tmp.md；check-skill 準則 1.4（agent 判斷） | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `clean-checkpoints/SKILL.md` L68 | 重述 run-data-rules.md：只連結（Run Number、step file、run record、Working Dir） | 做事的方式 | B | 2（部分） | `lint_skill.py` 規則 14 擋 Obey 行之後重述 run-data-rules.md（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它）；只抓 stopped、`stopped_at`、時鐘等字樣 | 已由 Task 158.2 做（G1：刪掉重述，只留 Obey 行） | 2 | 1 | 3 | 1（b377873 (Task 100.5)） | 5.0 |
| `clean-checkpoints/SKILL.md` L69–70 | data file 是 Working Dir 中的 `items.yaml`，不是 step file | 檔案的格式 | A | 1 | `clean_checkpoints.py list` 把它寫進 `temp\clean-checkpoints\{run}\` | — | — | — | — | — | — |
| `clean-checkpoints/SKILL.md` L71–78 | Working Dir 的每個檔只有一個 writer step；重跑前面的 step 會無聲清掉後面各步的資料 | 做事的方式 | C | 1（部分） | SKILL-tmp.md；check-skill 準則 6.4（agent 判斷） | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `clean-checkpoints/SKILL.md` L79–82 | 不永久刪除，不移除 user 沒確認的項目；只有 Step 3 的 script 能移到資源回收筒；Step 0–2 不改 `checkpoints\` | 做事的方式 | A | 1（部分） | `clean_checkpoints.py recycle` 只移到回收筒；`test_clean_checkpoints.py` 驗 `list` 不改 `checkpoints\`（`run_skill_checks.py` 規則 4 跑 test） | 已由 Task 158.2 做（加 test 一案，不是 lint 規則） | 3 | 1 | 1 | 0 | 1.0 |
| `clean-checkpoints/SKILL.md` L83–90 | 結束前用 link 顯示 run record 路徑 | 做事的方式 | C | 1（部分） | SKILL-tmp.md | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `compile-skill/SKILL.md` L77–83 | 逐步執行；每次 `run step N` 都先跑 Step 0 並開新 run；無 MD report 與 step file，只輸出 Compiled Script | 做事的方式 | C | 1（部分） | SKILL-tmp.md；check-skill 準則 1.4 | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `compile-skill/SKILL.md` L84–85 | 重述 run-data-rules.md：Run Number、run record、無 Working Dir、`result: stopped` 與 `stopped_at` | 做事的方式 | B | 2（部分） | `lint_skill.py` 規則 14 擋 Obey 行之後重述 run-data-rules.md（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它）；只抓 stopped、`stopped_at`、時鐘等字樣 | 已由 Task 158.2 做（G1：刪掉重述，只留 Obey 行） | 2 | 1 | 3 | 1（b377873 (Task 100.5)） | 5.0 |
| `compile-skill/SKILL.md` L86–88 | 所有程式由 SKILL.md 跑；compile SOP 不提任何程式，也不提本 skill | 檔案的格式 | B | 3 | — | Task 158.2 決定不做：run 的行為留在 md（可以放進 checks 區塊） | 2 | 1 | 1 | 0 | 1.0 |
| `compile-skill/SKILL.md` L89–93 | 每一步只做 compile SOP 指名的步驟，不重述 SOP；兩者衝突時以 SOP 為準並回報；SOP 步驟對應到本 skill 的步驟 | 要判斷的 | C | 3 | — | 留在 md（對應 SOP 步驟要 agent 判斷） | 2 | 3 | 0 | 0 | 0.0 |
| `compile-skill/SKILL.md` L94–97 | compile 時不改 compile SOP；只寫 Compiled Script 與 run record，不改 Agentic Panel 或 target skill 的其他檔 | 做事的方式 | B | 3 | — | check_compiled.py 比對 compile SOP 與 target skill 的 hash，run 中有變就 FAIL | 3 | 1 | 1 | 0 | 1.0 |
| `compile-skill/SKILL.md` L98–105 | 結束前用 link 顯示 Compiled Script 與 run record 的路徑 | 做事的方式 | C | 1（部分） | SKILL-tmp.md | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `gen-imp-app/SKILL.md` L142–150 | 逐步執行；每次 invocation 只跑一步，不從頭跑到尾；沒有 Step 4，交接之後改用 `/imp-{app}` | 做事的方式 | C | 1（部分） | SKILL-tmp.md 只給逐步與 `run step N` | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `gen-imp-app/SKILL.md` L151–153 | 每個改動要先證明（啟動 app、執行路徑、讀結果）才記錄；prompt log 把證明記在改動旁 | 做事的方式 | C | 3 | — | 留在 md（證明改動要 agent 實際操作） | 2 | 3 | 0 | 0 | 0.0 |
| `gen-imp-app/SKILL.md` L154–158 | app 是 production code：命令列不放 secret（走 stdin）；host、path、URL 用 allow-list；輸出到頁面的值都要 escape | 要判斷的 | C | 3 | — | 在 gen-imp-app 的 app 檢查 script 加一項：命令列帶 secret、缺 allow-list、未 escape 的輸出就 FAIL | 3 | 2 | 1 | 0 | 0.5 |
| `gen-imp-app/SKILL.md` L159–161、L166–168 | Step 3 的設計從 source 推導，不從 prompt log；wireframe 從 live DOM 逐元素掃描，不從 markup | 做事的方式 | C | 3 | — | 留在 md（從 source 與 live DOM 推導是做法，script 不易查） | 2 | 3 | 0 | 0 | 0.0 |
| `gen-imp-app/SKILL.md` L162–165 | design pair、wireframe pair、skill pair 在同一個 run 一起改；skill pair 先改 SKILL.md | 檔案的格式 | B | 2（部分） | `check_owner_skill.py`：design pair sections match、wireframe pair shapes match；skill pair 不查（不變） | Task 158.7 決定不做：gen-imp-app 已由 Task 163 搬到 skill-groups/archived/；另外「pair 只改一邊」使用者選不加新檢查 | 2 | 1 | 1 | 0 | 1.0 |
| `gen-imp-app/SKILL.md` L169–175 | owner skill 不重述元素清單，不寫架構與 UI 細節，只指向 design pair 與 wireframe pair | 要判斷的 | C | 3 | `check_owner_skill.py` 只查 SKILL.md 有沒有提到兩個 pair | Task 158.2 決定不做：gen-imp-app 已由 Task 163 封存 | 1 | 1 | 1 | 0 | 1.0 |
| `gen-imp-app/SKILL.md` L176–180 | 依賴是單向的：design pair 與 wireframe pair 不提 SKILL.md、owner skill、builder | 檔案的格式 | B | 2（部分） | `check_owner_skill.py` RSDC "names no procedure"（PROCEDURE_TERMS，只查 design pair）（不變） | Task 158.7 決定不做：gen-imp-app 已由 Task 163 搬到 skill-groups/archived/ | 2 | 1 | 1 | 0 | 1.0 |
| `gen-imp-app/SKILL.md` L181–184 | Step 3 把檔案搬到 owner skill，不複製，不留兩份可改的原檔 | 做事的方式 | B | 3 | — | Step 3 的搬檔用 git mv 的 script 做，再檢查原位不留檔 | 2 | 1 | 1 | 0 | 1.0 |
| `gen-imp-app/SKILL.md` L185–198 | built app 不需任何 skill：只用 Node 與 Python 標準庫，不用 npm、CDN、外部字型；沒有 `config.yaml` 是正常的；app 可掛載（handler、`require.main` guard、相對位址） | 檔案的格式 | B | 2（部分） | `check_owner_skill.py`：no node_modules、node stdlib only、page has no external refs、app.js publishes createApp、server.js guards its listen、page emits no origin-root address；缺 `config.yaml` 與 prepare 時拒絕的規則不查 | 在 app 檢查 script 加一項：掃 require/import、npm、CDN、外部字型，並查 require.main guard 與 mountable handler | 3 | 2 | 2 | 0 | 1.0 |
| `gen-imp-app/SKILL.md` L199–203 | 重述 report-md-rules.md 與 run-data-rules.md：一個 Run Number、MD report、Working Dir、run record；probe 放在 Working Dir | 做事的方式 | C | 3 | — | Task 158.2 決定不做：gen-imp-app 已由 Task 163 封存 | 2 | 1 | 3 | 1（b377873 (Task 100.5)） | 5.0 |
| `gen-imp-app/SKILL.md` L204–208 | data file 是 `owner-skill-check.json`，handoff file 是 `handoff\gen-imp-app\{yymmdd}.{N}.md`；一個 run 跨多次 invocation，訂出 `result` 與 `stopped_at` 的值 | 檔案的格式 | A | 1（部分） | `check_owner_skill.py --out` 寫 json；`resolve_session.py` 給 handoff 路徑並寫第一份 run record（已封存，不改） | Task 158.9 決定不做：Task 163 已把 gen-imp-app 搬到 skill-groups/archived/ | 2 | 1 | 1 | 0 | 1.0 |
| `gen-imp-app/SKILL.md` L209–221 | `step_2.yaml` 只有一個 writer，每輪整份重寫；結束前用 link（MD report 用 obsidian URI）顯示路徑 | 做事的方式 | C | 1（部分） | SKILL-tmp.md | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `gen-rsdc-app/SKILL.md` L112–114 | 逐步執行；沒有 `run step N`，每次都是完整的 run | 做事的方式 | C | 1（部分） | SKILL-tmp.md；check-skill 準則 1.4 | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `gen-rsdc-app/SKILL.md` L115、L137 | 重述 run-data-rules.md：只連結（step file、run record、Working Dir、handoff file） | 做事的方式 | B | 2（部分） | `lint_skill.py` 規則 14 擋 Obey 行之後重述 run-data-rules.md（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它）；只抓 stopped、`stopped_at`、時鐘等字樣 | 已由 Task 158.2 做（G1：刪掉重述，只留 Obey 行） | 2 | 1 | 3 | 1（b377873 (Task 100.5)） | 5.0 |
| `gen-rsdc-app/SKILL.md` L116–124 | 不產 MD report；最後一步把結果整份寫進 handoff file；結束前用 link 顯示 handoff file 與 run record | 做事的方式 | C | 1（部分） | SKILL-tmp.md（只有顯示路徑那段） | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `gen-rsdc-app/SKILL.md` L125–129 | 每份文件成對，同一個 run 一起改；twin 由 chinese skill 寫，不手寫 | 做事的方式 | B | 2（部分） | check_change_tree.py 規則 1（commit-msg hook 規則 4 呼叫，WARN）；chinese 的 check_parity.py | Task 158.6 決定不做：pair 只改一邊交給 check_change_tree.py 規則 1（WARN，不擋），不另寫；twin 由 chinese 寫留在 md | 2 | 3 | 1 | 0 | 0.3 |
| `gen-rsdc-app/SKILL.md` L130–132 | design pair 不提本 skill、呼叫它的 skill 或任何工具 | 檔案的格式 | B | 2（部分） | `check_rsdc.py` 規則 1 `--forbid`（gen-rsdc-app Step 3、Step 4 跑它）；名單只列 gen-rsdc-app、imp-app、check_rsdc.py、structurizr，其他工具不查 | 已由 Task 158.7 做 | 2 | 1 | 1 | 0 | 1.0 |
| `gen-rsdc-app/SKILL.md` L133–135 | SKILL.md、design template、tools 都不 hardcode app 名稱、app dir、port、title、endpoint | 檔案的格式 | B | 2（部分） | check-skill 準則 2.7（`scan_skill.py` hardcoded_paths，只查路徑） | Task 158.2 決定不做：要讀 registry，留在 md | 2 | 1 | 1 | 0 | 1.0 |
| `gen-rsdc-app/SKILL.md` L136–138、L141–142 | 不改程式碼，不啟動 app，只寫列出的檔案；只有 c4 的 Structurizr local 可以留著在跑；output dir 裡已有的 pair 能不能覆蓋由呼叫者決定 | 做事的方式 | C | 3 | — | 留在 md（不啟動 app、覆蓋由呼叫者決定是做事範圍） | 2 | 3 | 0 | 0 | 0.0 |
| `gen-rsdc-app/SKILL.md` L139–140 | 每個 view 照 view file 嵌入；名稱在 C4 model 改，再重新匯出 | 檔案的格式 | B | 2 | `check_rsdc.py --rsdc`：System Context、Container、Component 的 view 與 structurizr export 比對 | — | — | — | — | — | — |
| `gen-rsdc-skill/SKILL.md` L119–121 | 逐步執行；`run step N` 跑 Step 0、1、2、N 再跑 12，各步從 step file 讀取，Step 12 只更新跑過的段落 | 做事的方式 | C | 1（部分） | SKILL-tmp.md 只給基本骨架；check-skill 準則 1.4 | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `gen-rsdc-skill/SKILL.md` L127–128 | 重述 report-md-rules.md、run-data-rules.md：只連結 | 做事的方式 | B | 2（部分） | `lint_skill.py` 規則 14 擋 Obey 行之後重述 run-data-rules.md（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它）；只抓 stopped、`stopped_at`、時鐘等字樣 | 已由 Task 158.2 做（G1：刪掉重述，只留 Obey 行） | 2 | 1 | 3 | 1（b377873 (Task 100.5)） | 5.0 |
| `gen-rsdc-skill/SKILL.md` L122–124、L141–143 | 只寫 RSDC、Skill Source、Skill README 與 C4 model 的 Step 6 改名，不寫繁體中文，twin 留 stale 並在 report 說明；不改 target skill 程式的行為 | 做事的方式 | B | 2（部分） | `lint_skill.py` 規則 13（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它） 只報 WARN：step 寫的檔要在 README 的 tree 裡；不寫繁中、不改程式行為留在 md | 已由 Task 158.2 做（改成通用的 G-writes） | 2 | 1 | 2 | 0 | 2.0 |
| `gen-rsdc-skill/SKILL.md` L125–126 | 每個 view 照 view file 嵌入 | 檔案的格式 | B | 2 | `check_rsdc.py --rsdc` 與 C4 model 的 export 比對 | — | — | — | — | — | — |
| `gen-rsdc-skill/SKILL.md` L129–135 | `step_{N}.yaml` 只有 Step N 寫；重跑會清掉後面各步；停下的步驟先存帶 `stopped` 的 step file，Step 12 仍要跑 | 做事的方式 | C | 1（部分） | SKILL-tmp.md（one writer）；check-skill 準則 6.4 | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `gen-rsdc-skill/SKILL.md` L136–140 | RSDC standard 與 template 決定 RSDC 的內容，每次 run 整份重讀；run 中不改 standard、template、Source Scanner、RSDC Checker | 做事的方式 | B | 2（部分） | gen-rsdc-skill `gate.py --record` 在 Step 0 記 5 個檔的 fingerprint、`--compare` 在 Step 12 比對（規則 1）；`check_rsdc.py --standard`；整份重讀留在 md | 已由 Task 158.3 做 | 3 | 1 | 1 | 0 | 1.0 |
| `gen-rsdc-skill/SKILL.md` L144–146 | 依賴單向：Skill Source 引用 RSDC，RSDC 不提 target skill | 檔案的格式 | B | 2 | `check_rsdc.py --rsdc --skill-name` 與 `--skill`："RSDC never names the skill" | — | — | — | — | — | — |
| `gen-rsdc-skill/SKILL.md` L147–152 | RSDC 第 2 章定義 skill 依賴的每個名稱；skill 只引用第 1、2 章 | 檔案的格式 | B | 2（部分） | `check_rsdc.py --skill` 規則 3（程式名與 --flag 不在第 2 章給 WARN）與規則 15（引用不可落在第 3、4 章）（gen-rsdc-skill Step 11 跑它）；其他名稱不查 | 已由 Task 158.7 做 | 2 | 1 | 2 | 0 | 2.0 |
| `gen-rsdc-skill/SKILL.md` L153–157 | skill 與系統之間只用命令列（不 import）；RSDC 沒有 Directory Structure 段 | 檔案的格式 | B | 2（部分） | `check_rsdc.py` 擋 Directory Structure 段；不 import 不查 | Task 158.2 決定不做 import 那一半：靜態掃描看不到；Directory Structure 已由 check_rsdc.py 擋 | 2 | 1 | 1 | 0 | 1.0 |
| `gen-rsdc-skill/SKILL.md` L158–168 | 結束前用 link 顯示 MD report、run record、RSDC、Skill Source、Skill README 的路徑 | 做事的方式 | C | 1（部分） | SKILL-tmp.md | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `gen-skill/SKILL.md` L68–74 | 逐步執行；沒有 `run step N`，也不可自創；不產 MD report 與 step file，輸出是新 skill 目錄與 run record | 做事的方式 | C | 1（部分） | SKILL-tmp.md；check-skill 準則 1.4 | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `gen-skill/SKILL.md` L75–76 | 重述 run-data-rules.md：Run Number、run record、Working Dir、`result: stopped` 與 `stopped_at` | 做事的方式 | B | 2（部分） | `lint_skill.py` 規則 14 擋 Obey 行之後重述 run-data-rules.md（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它）；只抓 stopped、`stopped_at`、時鐘等字樣 | 已由 Task 158.2 做（G1：刪掉重述，只留 Obey 行） | 2 | 1 | 3 | 1（b377873 (Task 100.5)） | 5.0 |
| `gen-skill/SKILL.md` L77–84 | 結束前用 link 顯示 run record 路徑 | 做事的方式 | C | 1（部分） | SKILL-tmp.md | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `gen-skill/SKILL.md` L85–86 | 產生的 SKILL.md 不連到它的 README.md | 檔案的格式 | B | 2 | `scan_skill.py` readme_content_in_skill_md.links_to_readme；check-skill 準則 1.11 | — | — | — | — | — | — |
| `gen-skill/SKILL.md` L87–89 | 新 skill 的 SKILL.md 與 README.md 去掉 template 的 STE 標記（header quote 的兩行與 header note） | 檔案的格式 | C | 3 | gen-skill 的 Step 7 由 agent 再讀四個新檔、去掉留下的 STE 標記（沒有 script） | 已由 Task 158.2 做（gen-skill 沒有 script，改成最後一步由 agent 查） | 1 | 1 | 1 | 1（1c6e4b6 (Task 64)） | 2.0 |
| `gen-skill/SKILL.md` L90–91 | 不手寫 header quote 的日期與 fingerprint | 檔案的格式 | A | 1 | `depends_on.py record` 寫入；`depends_on.py check` 與 check-skill 準則 1.13 會發現改動 | — | — | — | — | — | — |
| `gen-skill/SKILL.md` L92–94 | twin 由 chinese skill 寫，不手寫 | 做事的方式 | B | 2 | `hooks.py` 規則 13（commit-msg）擋沒有 completed chinese run 的 twin 變更，`No chinese run:` 行例外；chinese `check_parity.py` 驗證結果 | 已由 Task 158.15 做 | 1 | 3 | 1 | 0 | 0.3 |
| `imp-app/SKILL.md` L179–182 | 從 `reverse` 起由文件決定程式；`doc` 要先寫出改動的目的、代價與被否決的方案，再寫 design | 要判斷的 | C | 3 | — | 留在 md（先寫目的、代價與否決方案是做事順序） | 2 | 3 | 0 | 0 | 0.0 |
| `imp-app/SKILL.md` L183–188 | lifecycle 只能往一個方向走：lifecycle record 有 `reverse` 後拒絕 `vibe`，有 `update` 或 `doc` 後拒絕 `reverse` | 做事的方式 | B | 2 | imp-app `gate.py` 規則 1（Step 0 跑它，讀 `.imp-app.json` 拒絕反向 command）；record 由 `lifecycle.py` 寫（Task 158.16） | 已由 Task 158.3 做 | 3 | 1 | 1 | 0 | 1.0 |
| `imp-app/SKILL.md` L189–191 | 每個 command 都要說出程式是否在文件上次跟上之後又改過（code hasher 比對 code hashes） | 做事的方式 | B | 2 | imp-app `gate.py` 規則 2（Step 0 跑 `code_hashes.py --compare`，documentsLag 就 WARN） | 已由 Task 158.3 做 | 2 | 1 | 1 | 0 | 1.0 |
| `imp-app/SKILL.md` L192–196 | RSDC 與 wireframe 的 twin 在同一次 run 裡一起改、編號相同；twin 的 heading 與檔名、key、術語都保留英文 | 檔案的格式 | B | 2（部分） | `check_rsdc.py --tw` 的規則 6 到 13（Task 158.14）；hook 的規則 15 在 `experiment/` 與 app 的 docs 只改一邊時 WARN、twin 跑 `check_parity.py --keep`（FAIL）；同一次 run 不查 | 已由 Task 158.8 做（規則 15 套用到 skill 以外的 pair）；RSDC 的編號與 keep-English 由 Task 158.14 做 | 2 | 1 | 1 | 0 | 1.0 |
| `imp-app/SKILL.md` L197–199 | app 的文件不提到這個 skill、command 或它的工具 | 檔案的格式 | B | 2（部分） | `check_rsdc.py` 規則 1 `--forbid` 與規則 14（imp-app Step 7 跑它）；只查 design pair、名單上的名稱，一般字的 command 不查 | 已由 Task 158.7 做 | 2 | 1 | 1 | 0 | 1.0 |
| `imp-app/SKILL.md` L200–213 | 架構與安全：Node 只負責 serve 與 spawn、domain 在 python kernel；只用標準函式庫、不用 CDN；沒有 config.yaml 是正常的；不在 command line 放 secret、用 allow-list、escape 每個值、不為了讓 command 通過而放寬 guard；新的值放進 app config | 要判斷的 | C | 3 | — | 在 app 檢查 script 加一項：Node 端含 domain 邏輯、非標準庫、CDN、命令列 secret、未 escape 就 FAIL | 3 | 2 | 2 | 0 | 1.0 |
| `imp-app/SKILL.md` L214–219 | 每個 app 從第一版起就能被 mount：`server.js` 的 `listen` 有 guard、旁邊有 mountable handler、頁面用相對位址 | 檔案的格式 | A | 3 | —（沒有 `server.js` 的 template；只有 imp-home 掛載時才會發現） | 在 app 檢查 script 加一項：server.js 的 listen 沒有 require.main guard、沒有 mountable handler、頁面用絕對位址就 FAIL | 3 | 1 | 2 | 0 | 2.0 |
| `imp-app/SKILL.md` L220–222、L235–240 | app dir 是原始碼：deploy 只往外複製；`test`、`start`、`deploy` 不改 app dir（deploy 只加自己的 lifecycle record 項目）；`vibe`、`reverse`、`update`、`doc` 不留下 server，並在結尾說出沒有觀察到的事 | 做事的方式 | C | 1（部分） | `deploy_app.py` 只從 app dir 複製到 target；app dir 的 hash 比對與結尾的 server 檢查沒有做 | Task 158.5 決定不做：使用者選了留給 imp-app 的 task（結論「沒做到的」） | 3 | 2 | 2 | 0 | 1.0 |
| `imp-app/SKILL.md` L223–232 | 每個改動都要有 unit test，沒有就記成 unproven；`test` 有兩半，UI test 要在真的 browser 裡操作、走過每個 visibility state；0 個 test 就是 0，不算綠，並列出沒被提到的原始檔與找不到的 test 檔 | 做事的方式 | B | 2（部分） | `run_tests.py`：0 個 test 時 exit 非零，輸出 `sourceFilesNoTestMentions` 與 `undiscoveredTestFiles`；UI test 與 unproven 只寫在 md | test runner 把 0 個 test 回報成 FAIL 並列出沒有 test 的原始檔；UI 的 visibility state 留在 md | 2 | 2 | 2 | 0 | 1.0 |
| `imp-app/SKILL.md` L233–234 | playwright-cli 的參數值以 `-` 開頭時，放在 `--` 之後 | 做事的方式 | A | 3 | — | 寫一個 playwright-cli 包裝 script，以 `-` 開頭的值自動放在 `--` 後面 | 2 | 2 | 1 | 1（Task 159 2026-11-21） | 1.5 |
| `imp-app/SKILL.md` L241–251 | target 只用 registry 的名稱；deploy 沒指名 target 就拒絕（`all` 才代表全部）；一次 run 只處理一個 app dir，沒指名就問；這個檔案、template 與工具裡不寫死 app | 做事的方式 | B | 2（部分） | imp-app `gate.py` 規則 3（Step 0 查 deploy 有 target 且在 targets list）；`deploy_app.py`；一次一個 app dir 由 `--app-dir` 必填；不寫死 app 留在 md | 已由 Task 158.3 做（不寫死 app 照結論留在 md） | 2 | 1 | 2 | 0 | 2.0 |
| `imp-app/SKILL.md` L252–262、L291–292 | 除了 `test`、`start` 以外的每個 command 都要寫進 lifecycle record；一個 app 只用一個 Run Number，後面的 command 接著同一次 run，用 `--new` 才開新的 run；MD report 只建立一次，之後更新 Updated 並往後加；lifecycle record 與 prompt log 留在 app dir（run-data-rules 的例外） | 做事的方式 | A | 1（部分） | `lifecycle.py` 寫 lifecycle record 與 phase（lifecycle.md 規則 1–4）；`resolve_session.py` 接續 Run Number，`--new` 才開新 run；prompt log 只往後加、app dir 例外仍只寫在 md | 已由 Task 158.16 做 | 2 | 1 | 2 | 0 | 2.0 |
| `imp-app/SKILL.md` L263–264 | `reverse` 與 `doc` 只在 macOS 與 Linux 上跑 | 做事的方式 | B | 2 | imp-app `gate.py` 規則 4（Step 0 跑它，reverse、doc 在非 macOS／Linux 就 FAIL） | 已由 Task 158.3 做 | 1 | 1 | 1 | 0 | 1.0 |
| `imp-app/SKILL.md` L280–290 | 會重複的 command，其 step file 每次加一筆；Working Dir 的 data file 用 `{K}` 編號、不寫第二次（unit-tests、update probes／log、deploy manifest、code-diff、doc-{K}、dsl-draft、reverse parity） | 檔案的格式 | A | 1（部分） | `save_step.py --append` 往 step file 加一筆（規則 9）；`--next-k` 給 `{K}`（規則 10）；`run_app_tests.py`、`deploy_app.py`、`code_hashes.py --diff` 自己算 `{K}`；不擋覆寫已有的 data file | 已由 Task 158.16 做 | 2 | 1 | 2 | 0 | 2.0 |
| `imp-app/SKILL.md` L293–298 | 結束前只顯示 server origin、app dir、MD report、run record 四個 link（obsidian URI、workspace 相對路徑），並說明哪些 command 才顯示 server origin | 做事的方式 | C | 1（部分） | SKILL-tmp.md 給出格式；check-skill 用判斷檢查，不是 script | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `imp-app/SKILL.md` L265–279 | 重述 SKILL-tmp.md、report-md-rules.md、run-data-rules.md、RSDC-Standard.md、playwright-cli：一次跑一個 step、`run step N`、one writer step、重跑會清掉資料，以及各 rule doc 的 Obey 行（只放 link） | 做事的方式 | B | 1（部分） | SKILL-tmp.md 寫出這些行；`lint_skill.py` 規則 14 擋 Obey 行之後重述 run-data-rules.md（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它） | 已由 Task 158.2 做（G1：重述已刪或本來就只有 Obey 行） | 2 | 1 | 3 | 1（b377873 (Task 100.5)） | 5.0 |
| `imp-home/SKILL.md` L120–123、L183 | 由 design 決定程式（target model 例外）；以 target documents 為準，change request 也要寫進 target documents | 要判斷的 | C | 3 | — | 留在 md（以 design 為準、change request 寫進文件是做事方式） | 2 | 3 | 0 | 0 | 0.0 |
| `imp-home/SKILL.md` L124–126 | `gen` 在同一次 run 裡把它依據的 seed documents 與 seed model 複製到 target，沒複製就不算完成 | 做事的方式 | A | 3 | — | gen 的 script 複製 seed documents 與 seed model，並在結尾檢查 target 有它們，沒有就 FAIL | 2 | 1 | 1 | 0 | 1.0 |
| `imp-home/SKILL.md` L127–132、L137–138 | lifecycle 只能往一個方向走：`setup` 每個 target 只跑一次（有 lifecycle record 就拒絕）；第一次 `update` 後拒絕 `setup` 與 `gen` | 做事的方式 | B | 2 | imp-home `gate.py` 規則 1（Step 0 跑它，拒絕 setup 重跑與 update 之後的 gen）；`setup_target.py` 也拒絕已有 record 的 target | 已由 Task 158.3 做 | 3 | 1 | 2 | 0 | 2.0 |
| `imp-home/SKILL.md` L133–134 | 如果 `gen` 在 target documents 最後一次修改之後跑過，`update` 要先重讀文件 | 做事的方式 | B | 2 | imp-home `gate.py` 規則 2（Step 0 比 gen 時間與文件修改時間，需要時 WARN 要重讀） | 已由 Task 158.3 做 | 2 | 1 | 1 | 0 | 1.0 |
| `imp-home/SKILL.md` L135–136 | `Home-RSDC.md` 與 twin、wireframe pair 在同一次 run 裡一起改、編號相同 | 檔案的格式 | B | 2（部分） | `check_rsdc.py --tw --keep` 規則 7 到 13（Home-RSDC pair）與 `check_parity.py`（wireframe pair）（imp-home Step 3 跑它們）；「同一次 run」不查 | 已由 Task 158.7 做 | 2 | 1 | 1 | 0 | 1.0 |
| `imp-home/SKILL.md` L139–147 | `test` 與 `run` 什麼都不改；`gen` 與 `update` 不 serve，結尾說 hub 還沒跑過，`gen` 要明說 `server.js` 從沒啟動過 | 做事的方式 | C | 3 | — | test、run 的 script 比對 target 的 hash；gen、update 的結尾訊息由 script 印出 | 2 | 2 | 1 | 0 | 0.5 |
| `imp-home/SKILL.md` L148–153 | setup tool 只給 `setup` 用；`setup` 之後沒有 command 改 seed | 做事的方式 | B | 2（部分） | imp-home `gate.py` 規則 3（Step 0 記 seedFingerprint，各 command 最後一步 `--compare` 比對）；setup tool 只給 setup 用留在 md | 已由 Task 158.3 做（setup tool 只給 setup 用照結論留在 md） | 3 | 1 | 1 | 0 | 1.0 |
| `imp-home/SKILL.md` L154–163 | 不寫死 hub；一次 run 只處理一個 target，沒指名就問；hub name 是 seed 的來源，不是目錄名稱；兩個 target 用同一個 seed entry（同一個 port）時要提出來 | 做事的方式 | B | 2（部分） | imp-home `gate.py` 規則 4（Step 0 比對其他 target 的 hub 與 port，相同就 WARN）；`--target` 必填；`setup_target.py`；不寫死 hub 與沒指名就問留在 md | 已由 Task 158.3 做（scan_skill.py 查寫死的 hub 沒有做） | 2 | 1 | 2 | 0 | 2.0 |
| `imp-home/SKILL.md` L164–165 | 每個改了 target 的 command 都要寫進 lifecycle record | 做事的方式 | B | 1（部分） | `setup_target.py` 寫第一筆；`gen`／`update` 的項目只寫在 md | lifecycle 工具在改 target 的 command 結尾自動寫 lifecycle record | 2 | 1 | 1 | 0 | 1.0 |
| `imp-home/SKILL.md` L166–172 | mount 只用 app registry 的項目，不用 prompt 裡的路徑；這個 skill 不啟動也不修別的東西（c4 留下的 Structurizr 例外）；缺少 `app.js` 時指出 owner skill，然後停下 | 做事的方式 | B | 2（部分） | `setup_target.py` 的 `--mount` 必須是 `apps` 的 key；啟動與修理只寫在 md | mount script 只接受 registry 名稱，缺 app.js 時印出 owner skill 並停 | 2 | 1 | 1 | 0 | 1.0 |
| `imp-home/SKILL.md` L177 | prompt 裡的 target 或 command 和上一次 run 的 `step_0.yaml` 不同時，停下並說出上一次的值 | 做事的方式 | B | 2 | imp-home `gate.py` 規則 5（`--run-step N` 時比對上一次 step_0.yaml 的 target、command，不同就 FAIL） | 已由 Task 158.3 做 | 2 | 1 | 1 | 0 | 1.0 |
| `imp-home/SKILL.md` L184–189 | 結束前只顯示 server origin（只在 `test`、`run`）、target、MD report、run record 四個 link | 做事的方式 | C | 1（部分） | SKILL-tmp.md 給出格式 | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `imp-home/SKILL.md` L173–176、L178–182 | 重述 SKILL-tmp.md、report-md-rules.md、run-data-rules.md：一次跑一個 step、`run step N`（和 `run` command 是兩回事）、Obey 行、gate 拒絕時停在 `step_0` | 做事的方式 | B | 1（部分） | SKILL-tmp.md 寫出這些行；`lint_skill.py` 規則 14 擋 Obey 行之後重述 run-data-rules.md（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它） | 已由 Task 158.2 做（G1：重述已刪或本來就只有 Obey 行） | 2 | 1 | 3 | 1（b377873 (Task 100.5)） | 5.0 |
| `reformat-md/SKILL.md` L51–54、L58 | 重述 SKILL-tmp.md 與 run-data-rules.md：一次跑一個 step、`run step N`、Obey run-data-rules（只放 link） | 做事的方式 | B | 1（部分） | SKILL-tmp.md 寫出這些行；`lint_skill.py` 規則 14 擋 Obey 行之後重述 run-data-rules.md（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它） | 已由 Task 158.2 做（G1：重述已刪或本來就只有 Obey 行） | 2 | 1 | 3 | 1（b377873 (Task 100.5)） | 5.0 |
| `reformat-md/SKILL.md` L55–57 | 不改使用者指定的 MD 檔與它的 twin，只寫 `#v1` copy、step file 與 run record | 做事的方式 | A | 3 | — | Task 158.2 決定不做：run 的行為留在 md（可以在 Step 2 比對 hash） | 3 | 1 | 1 | 0 | 1.0 |
| `reformat-md/SKILL.md` L59–62 | 結束前用 workspace 相對路徑的 link 顯示 `#v1` copy 與 run record，`#` 寫成 `%23` | 做事的方式 | A | 3 | — | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `reformat-md/SKILL.md` L63–64 | pair 的兩個檔案一起 reformat，用英文檔的 mode | 做事的方式 | A | 1 | `reformat_md.py --twin` 讓 twin 用英文檔的 mode；Step 1 的指令帶 `--twin`；`check_reformat.py --twin` 比對 | 已由 Task 158.10 做（script 原本已做到，只縮 md） | 1 | 1 | 1 | 0 | 1.0 |
| `reformat-md/SKILL.md` L65–66 | 使用者加的內容原樣保留，只 reformat，不刪除也不合併 | 檔案的格式 | B | 2 | `check_reformat.py`：列出少掉或多出來的文字並判為失敗 | — | — | — | — | — | — |
| `reformat-md/SKILL.md` L67–68 | 不為了讓驗證通過而去改 `#v1` 檔；script 弄丟的文字當成 script 的缺陷回報 | 做事的方式 | B | 2（部分） | `check_reformat.py` 列出少掉或多出的文字並 FAIL，當 script 的缺陷回報；有沒有手改 `#v1` 檔沒有檢查 | 已由 Task 158.10 做（check 原本已有，只縮 md） | 2 | 1 | 1 | 0 | 1.0 |
| `write-note/SKILL.md` L38–41、L51、L56 | 重述 SKILL-tmp.md 與 run-data-rules.md：一次跑一個 step、沒有 `run step N`、沒有 MD report 也沒有 step file、Obey run-data-rules、停下時寫 `result: stopped` 與 `stopped_at` | 做事的方式 | B | 1（部分） | SKILL-tmp.md 寫出這些行；`lint_skill.py` 規則 14 擋 Obey 行之後重述 run-data-rules.md（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它） | 已由 Task 158.2 做（G1：重述已刪或本來就只有 Obey 行） | 2 | 1 | 3 | 1（b377873 (Task 100.5)） | 5.0 |
| `write-note/SKILL.md` L42–45 | 非英文內容翻成英文，URL、程式碼、識別字、專有名詞原樣保留，意思不能走樣 | 要判斷的 | C | 3 | — | 留在 md（翻譯保留意思要 agent 判斷） | 2 | 3 | 0 | 0 | 0.0 |
| `write-note/SKILL.md` L46–47 | prompt 有 `notes:` 時，Step 0 先確認那個 note 在 `{wikiDir}` 下存在，才寫任何東西 | 做事的方式 | B | 2 | write-note `gate.py` 規則 2（Step 0 跑它，note 不在 llmWikiDir 或同名多個就 FAIL） | 已由 Task 158.3 做 | 2 | 1 | 1 | 0 | 1.0 |
| `write-note/SKILL.md` L48–50 | 不支援 tags：有 `tags:` 時在 Step 0 告訴使用者，然後繼續；不讀也不改既有的 `Tags:` | 做事的方式 | B | 2（部分） | write-note `gate.py` 規則 3（有 `tags:` 就 WARN 並繼續）；不改既有 `Tags:` 留在 md | 已由 Task 158.3 做（不改既有 Tags: 照表 1 留在 md） | 1 | 1 | 1 | 0 | 1.0 |
| `write-note/SKILL.md` L52–55 | 結束前顯示 daily note（只在有寫入時）與 run record 的 link | 做事的方式 | C | 3 | — | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `write-note-new-files/SKILL.md` L46–49、L59、L64 | 重述 SKILL-tmp.md 與 run-data-rules.md：一次跑一個 step、沒有 `run step N`、沒有 MD report 也沒有 step file、Obey run-data-rules、`result: stopped`／`stopped_at` | 做事的方式 | B | 1（部分） | SKILL-tmp.md 寫出這些行；`lint_skill.py` 規則 14 擋 Obey 行之後重述 run-data-rules.md（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它） | 已由 Task 158.2 做（G1：重述已刪或本來就只有 Obey 行） | 2 | 1 | 3 | 1（b377873 (Task 100.5)） | 5.0 |
| `write-note-new-files/SKILL.md` L50–51 | 只讀 `data.json`、只改目標 daily note；不改 `data.json`，不呼叫 ADO write API | 做事的方式 | C | 3 | — | Task 158.2 決定不做：run 的行為留在 md（可以前後比對 data.json 的 hash） | 2 | 1 | 1 | 0 | 1.0 |
| `write-note-new-files/SKILL.md` L52–55 | 照 write-note 的 header 與 `## <N>. <Title>` 格式；`Note:` 優先用 wikilink，不行才用 Markdown link；只寫 `Note:`，但把 `Notes:` 當成同一種項目 | 檔案的格式 | B | 3 | — | 由寫入 script 產生 header 與 `## <N>. <Title>` 格式；Note: 連結由 obsidian_link.py 給 | 1 | 2 | 1 | 0 | 0.5 |
| `write-note-new-files/SKILL.md` L56–58 | 不支援 tags（和 write-note 相同的規則） | 做事的方式 | C | 3 | — | 留一份：只連到 write-note 的規則（c140），刪掉重述 | 1 | 1 | 1 | 0 | 1.0 |
| `write-note-new-files/SKILL.md` L60–63 | 結束前顯示 daily note（只在有寫入時）與 run record 的 link | 做事的方式 | C | 3 | — | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `write-topic/SKILL.md` L45–46、L53 | 重述 SKILL-tmp.md 與 run-data-rules.md：一次跑一個 step、沒有 `run step N`、Obey run-data-rules（只放 link） | 做事的方式 | B | 1（部分） | SKILL-tmp.md 寫出這些行；`lint_skill.py` 規則 14 擋 Obey 行之後重述 run-data-rules.md（hook 的規則 12 經 `run_skill_checks.py` 規則 7 跑它） | 已由 Task 158.2 做（G1：重述已刪或本來就只有 Obey 行） | 2 | 1 | 3 | 1（b377873 (Task 100.5)） | 5.0 |
| `write-topic/SKILL.md` L47–50 | topic 檔名是 `<Title>.md`，放在 `{wikiDir}\write-topic\`；title 有禁用字元時不寫檔，在 Step 0 請使用者換一個 title | 檔案的格式 | B | 2（部分） | write-topic `gate.py` 規則 2（Step 0 查 title 的禁用字元 #^[]\| 就 FAIL，並印出路徑）；寫到那個檔名由 agent 照 md | 已由 Task 158.3 做 | 1 | 1 | 1 | 0 | 1.0 |
| `write-topic/SKILL.md` L51–52 | topic 檔是 wiki page：header 沒有 `Run record` 與 `Prompt`，run 不刪除既有內容 | 檔案的格式 | B | 3 | — | 寫入 script 產生 header（無 Run record、Prompt）並只 append；scan 查既有內容沒被刪 | 2 | 1 | 1 | 0 | 1.0 |
| `write-topic/SKILL.md` L54–59 | 結束前只顯示 topic 檔（obsidian URI，空格寫成 `%20`）與 run record 的 link | 做事的方式 | A | 3 | — | 見 G2 | 2 | 2 | 3 | 1（f79712a (Task 165.1)） | 2.5 |
| `write-topic/SKILL.md` L60–65 | 預設輸出英文，緊接在後面的獨立一行 `Chinese` 改成繁體中文；翻譯 prose，URL、程式碼等原樣保留，意思不能走樣 | 要判斷的 | C | 3 | — | 留在 md（翻譯保留意思要 agent 判斷，只留一行說明 Chinese 行） | 1 | 3 | 0 | 0 | 0.0 |

## 9. 各 skill 的 README

只收「When the Skill Is Changed」與改完要跑的 check；20 份 README 都沒有標題含「Check」的章節，要跑的 check 寫在「When the Skill Is Changed」的最後一段。

**表 9：各 skill 的 README**

| 來源與行號 | 規則 | 種類 | 方式 | 層級 | 現有的檢查 | 怎麼做 | 後果 | 成本 | 省的 token | 犯過幾次 | 分數 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asd-ste/README.md` L351–473 | 依相依樹一起改：SKILL 與 README 的 twin、6 個 script 與講到它們的步驟、ste-rules 與 ste-custom、ReviewPage-RSDC 與它的 C4，以及要重做的既有輸出（draft、review 頁、STE 檔） | 做事的方式 | B | 2（部分） | `check_change_tree.py` 規則 1–5（hook 的規則 4 跑它）：根改了、⇄ 的檔沒改報 WARN，`No change:` 取消；⇄ 讀不懂或檔不在報 FAIL；「outputs already written」是文字的根，跳過；加了括號說明的根（ste-custom.md、ReviewPage-RSDC.md 等）自 [[Task 158.19]] 起也會查 | 已由 Task 158.1 與 Task 158.19 做 | 2 | 2 | 3 | 1（memory read-skill-readme-before-changing.md） | 2.5 |
| `asd-ste/README.md` L475–476、L486–488、L492 | 改完要跑：3 對檔案的 `check_parity.py`、`depends_on.py check`、`/check-skill asd-ste`、`check_rsdc.py --tw --c4` | 做事的方式 | B | 2（部分） | `run_skill_checks.py` 規則 2（check_parity.py）、規則 3（depends_on.py check）、規則 5（checks 區塊的 check_rsdc.py --tw --c4 與 check_ste.py）；hook 的規則 12 跑規則 2、5，規則 3 由 hook 的規則 8 做；/check-skill 仍由人跑 | 已由 Task 158.5 做 | 2 | 2 | 1 | 1（memory read-skill-readme-before-changing.md） | 1.5 |
| `asd-ste/README.md` L477–485、L489–491 | 拿 commit `1710643`／`ed0076e`／`9722c0f` 的檔案，對 `check_ste.py`、`draft.py`（paths、replace、recheck、runs）、`save_step.py`、`make_review.py`、`review_server.js` 做手動功能測試，以及在 workspace 外跑 Steps 0–6 | 做事的方式 | B | 3 | —（沒有 test script，全靠手動） | 寫 test_asd_ste.py：拿 1710643／ed0076e／9722c0f 的檔案當 fixture，對 check_ste.py、draft.py、save_step.py、make_review.py 做 assert，由 run_skill_checks.py 一起跑。 | 2 | 3 | 3 | 0 | 1.0 |
| `ask-note/README.md` L138–165 | 依相依樹一起改：README 的 Dataflow 等三節、`search_notes.py` 與 JSON 的 key、write-note 的 note 格式 | 做事的方式 | B | 2 | `check_change_tree.py` 規則 1–5（hook 的規則 4 跑它）：根改了、⇄ 的檔沒改報 WARN，`No change:` 取消；⇄ 讀不懂或檔不在報 FAIL | 已由 Task 158.1 做 | 2 | 2 | 2 | 0 | 1.0 |
| `ask-note/README.md` L167–170 | 改完要跑：`depends_on.py check`、`/check-skill ask-note` | 做事的方式 | B | 2（部分） | `run_skill_checks.py` 規則 3（depends_on.py check）；hook 的規則 8 在 commit 時查 header quote，規則 12 跑 run_skill_checks.py 的其他規則；/check-skill 仍由人跑 | 已由 Task 158.5 做 | 2 | 2 | 1 | 0 | 0.5 |
| `ask-note/README.md` L171–172 | 在系統暫存目錄做兩份 note 跑 `search_notes.py`，確認 section、行號、日期、排序、大小寫都對，而且不寫檔 | 做事的方式 | B | 2 | `test_search_notes.py`；`run_skill_checks.py` 規則 4 跑它（hook 的規則 12 跑規則 4） | 已由 Task 158.5 做 | 2 | 2 | 1 | 0 | 0.5 |
| `c4/README.md` L223–270 | 依相依樹一起改：twin、c4-modeling-rules 的兩節名稱、`check_dsl.py`／`open_viewer.py` 的參數與 key、structurizr 版本、各 app 既有的 `docs/c4`，以及讀 view files 的 skill | 做事的方式 | B | 2（部分） | `check_change_tree.py` 規則 1–5（hook 的規則 4 跑它）：根改了、⇄ 的檔沒改報 WARN，`No change:` 取消；⇄ 讀不懂或檔不在報 FAIL；「outputs already written」（各 app 的 docs/c4）與「the skills that read the outputs」是文字的根，不查 | 已由 Task 158.1 做 | 2 | 2 | 2 | 0 | 1.0 |
| `c4/README.md` L272–276 | 改完要跑：3 對檔案的 `check_parity.py`、`depends_on.py check`、`/check-skill c4` | 做事的方式 | B | 2（部分） | `run_skill_checks.py` 規則 2（twin 的 check_parity.py）與規則 3（depends_on.py check）；hook 的規則 12 跑規則 2，規則 3 由 hook 的規則 8 做；/check-skill 仍由人跑 | 已由 Task 158.5 做 | 2 | 2 | 1 | 0 | 0.5 |
| `c4/README.md` L277–278 | 在 InvestForge 的 InvFinSight 上跑 `/c4`：`validate: OK`、沒有 `no_source`、每個 view 一個檔、URL 打得開；第二次跑沒有變動 | 做事的方式 | B | 2（部分） | `check_dsl.py`（validate、`no_source`、`diff`）；整個流程是手動跑 | 寫 test_c4.py：對固定的 fixture DSL 跑 check_dsl.py，assert validate OK、沒有 no_source、第二次 diff 為空；真實 app 的 /c4 留在 md。 | 2 | 2 | 1 | 0 | 0.5 |
| `check-md-deps/README.md` L144–178 | 依相依樹一起改：twin、`scan_md_deps.py` 的 verdict 與 key、`depends_on.py`、`diff_md.py`、check-wiki-doc 的 report 格式 | 做事的方式 | B | 2 | `check_change_tree.py` 規則 1–5（hook 的規則 4 跑它）：根改了、⇄ 的檔沒改報 WARN，`No change:` 取消；⇄ 讀不懂或檔不在報 FAIL | 已由 Task 158.1 做 | 2 | 2 | 2 | 0 | 1.0 |
| `check-md-deps/README.md` L180–184 | 改完要跑：`check_parity.py` ×2、`depends_on.py check`、`/check-skill check-md-deps` | 做事的方式 | B | 2（部分） | `run_skill_checks.py` 規則 2（twin 的 check_parity.py）與規則 3（depends_on.py check）；hook 的規則 12 跑規則 2，規則 3 由 hook 的規則 8 做；/check-skill 仍由人跑 | 已由 Task 158.5 做 | 2 | 2 | 1 | 0 | 0.5 |
| `check-md-deps/README.md` L185 | 在暫存目錄準備格式錯誤、dependency 變動、twin 有未 commit 變更的檔案，確認 Dependency Scanner 給出 `UNCHANGED`／`malformed`／`CHANGED`／`FULL` | 做事的方式 | B | 2 | `test_scan_md_deps.py`；`run_skill_checks.py` 規則 4 跑它（hook 的規則 12 跑規則 4） | 已由 Task 158.5 做 | 2 | 2 | 1 | 0 | 0.5 |
| `check-rsdc/README.md` L314–366 | 依相依樹一起改：twin、`check_rsdc.py`（gen-rsdc-app 與 gen-rsdc-skill 也用）、`check_ste.py`、RSDC-Standard、data-types、兩個 RSDC template、`make_review.py` 與 `review_server.js` 的對應關係 | 做事的方式 | B | 2（部分） | `check_change_tree.py` 規則 1–5（hook 的規則 4 跑它）：根改了、⇄ 的檔沒改報 WARN，`No change:` 取消；⇄ 讀不懂或檔不在報 FAIL；「the skills that share the RSDC Checker」（gen-rsdc-app、gen-rsdc-skill）是文字的根，不查 | 已由 Task 158.1 做 | 2 | 2 | 3 | 0 | 1.5 |
| `check-rsdc/README.md` L368–372 | 改完要跑：`check_parity.py` ×2、`depends_on.py check`、`/check-skill check-rsdc` | 做事的方式 | B | 2（部分） | `run_skill_checks.py` 規則 2（twin 的 check_parity.py）與規則 3（depends_on.py check）；hook 的規則 12 跑規則 2，規則 3 由 hook 的規則 8 做；/check-skill 仍由人跑 | 已由 Task 158.5 做 | 2 | 2 | 1 | 1（Task 132 2026-11-17（132.2 漏跑 check-rsdc README 的兩項檢查）） | 1.5 |
| `check-rsdc/README.md` L373–375 | 在 InvestForge 的 InvFinSight-RSDC.md 上跑 `/check-rsdc`：8 個 check 都跑、review 頁顯示每個 entry、Step 5 套用使用者選的 entry；結果記在 InvestForge 的 Task 24 | 做事的方式 | C | 3 | — | 留在 md：要在 InvestForge 的真實 RSDC 上看 review 頁，結果記在 InvestForge 的 Task 24。 | 2 | 1 | 0 | 0 | 0.0 |
| `check-skill/README.md` L259–311 | 依相依樹一起改：twin、checking-criteria、`scan_skill.py`、`update_dashboard.py`、review 的 script 組、template、skill-writing、DFD、data-types、`depends_on.py` 的函式，以及 gen-skill | 做事的方式 | B | 2（部分） | `check_change_tree.py` 規則 1–5（hook 的規則 4 跑它）：根改了、⇄ 的檔沒改報 WARN，`No change:` 取消；⇄ 讀不懂或檔不在報 FAIL；「the skill that writes what this one checks」（gen-skill）與既有輸出是文字的根，不查 | 已由 Task 158.1 做 | 2 | 2 | 3 | 2（Task 128 2026-11-18（漏改的 README）、Task 120（README:227 漏列 load_config）） | 3.5 |
| `check-skill/README.md` L313–318 | 改完要跑：在 asd-ste、gen-skill、check-skill 上跑 `scan_skill.py`，3 對檔案的 `check_parity.py`、`depends_on.py check`、`/check-skill check-skill` | 做事的方式 | B | 2（部分） | `run_skill_checks.py` 規則 2（twin 的 check_parity.py）與規則 3（depends_on.py check）；hook 的規則 12 跑規則 2，規則 3 由 hook 的規則 8 做；/check-skill 仍由人跑；`scan_skill.py` 要 run number、會寫檔，仍手動跑 | 已由 Task 158.5 做 | 2 | 2 | 1 | 0 | 0.5 |
| `check-wiki-doc/README.md` L171–205 | 依相依樹一起改：checking-criteria 的條次、dependency-graph 規則、`build_dependency_graph.py` 與 HTML asset、`scan_md_deps.py`、`depends_on.py record`；既有的狀態表與圖會留在舊格式 | 做事的方式 | B | 2 | `check_change_tree.py` 規則 1–5（hook 的規則 4 跑它）：根改了、⇄ 的檔沒改報 WARN，`No change:` 取消；⇄ 讀不懂或檔不在報 FAIL | 已由 Task 158.1 做 | 2 | 2 | 2 | 0 | 1.0 |
| `check-wiki-doc/README.md` L207–210 | 改完要跑：`depends_on.py check`、`/check-skill check-wiki-doc` | 做事的方式 | B | 2（部分） | `run_skill_checks.py` 規則 3（depends_on.py check）；hook 的規則 8 在 commit 時查 header quote，規則 12 跑 run_skill_checks.py 的其他規則；/check-skill 仍由人跑 | 已由 Task 158.5 做 | 2 | 2 | 1 | 0 | 0.5 |
| `check-wiki-doc/README.md` L211–212 | 把架構文件複製到暫存目錄，跑一個準則，確認 Step 4 之後是 `UNCHANGED`、狀態表有結果、HTML 圖有每一條 edge | 做事的方式 | B | 3 | —（端對端測試仍手動） | Task 158.5 決定不做：要實際跑一次 skill 的端對端測試，照 Step 1 的回答留著手動 | 2 | 2 | 1 | 0 | 0.5 |
| `chinese/README.md` L179–218 | 依變更樹同步更新相關檔（twin、README 三段的 step 名稱、三個 script、tw-keep-english.md、depends_on.py 等） | 做事的方式 | B | 2（部分） | `check_change_tree.py` 規則 1–5（hook 的規則 4 跑它）：根改了、⇄ 的檔沒改報 WARN，`No change:` 取消；⇄ 讀不懂或檔不在報 FAIL；「the skills that record this SKILL.md」是文字的根，不查 | 已由 Task 158.1 做 | 2 | 2 | 2 | 0 | 1.0 |
| `chinese/README.md` L220–224 | 改動後跑 `check_parity.py`（兩組）、`depends_on.py check`、`/check-skill chinese` | 做事的方式 | B | 2（部分） | `run_skill_checks.py` 規則 2（twin 的 check_parity.py）與規則 3（depends_on.py check）；hook 的規則 12 跑規則 2，規則 3 由 hook 的規則 8 做；/check-skill 仍由人跑 | 已由 Task 158.5 做 | 2 | 2 | 1 | 0 | 0.5 |
| `chinese/README.md` L225 | 在系統暫存目錄手動測一次：沒有 twin 時是 `FULL`，改一行後是 `INCREMENTAL`，Step 3 沒有 `[FAIL]` | 做事的方式 | B | 2 | `test_check_parity.py`（`run_skill_checks.py` 的規則 4 跑它，hook 的規則 12 執行） | 已由 Task 158.8 做 | 2 | 2 | 1 | 0 | 0.5 |
| `clean-checkpoints/README.md` L139–171 | 依變更樹同步更新（script 的用語、預設值與 exit code、config.shared.yaml、CHANGES.md、chore、rule doc） | 做事的方式 | B | 2 | `check_change_tree.py` 規則 1–5（hook 的規則 4 跑它）：根改了、⇄ 的檔沒改報 WARN，`No change:` 取消；⇄ 讀不懂或檔不在報 FAIL | 已由 Task 158.1 做 | 2 | 2 | 2 | 0 | 1.0 |
| `clean-checkpoints/README.md` L173–176 | 改動後跑 `depends_on.py check` 與 `/check-skill clean-checkpoints` | 做事的方式 | B | 2（部分） | `run_skill_checks.py` 規則 3（depends_on.py check）；hook 的規則 8 在 commit 時查 header quote，規則 12 跑 run_skill_checks.py 的其他規則；/check-skill 仍由人跑 | 已由 Task 158.5 做 | 2 | 2 | 1 | 0 | 0.5 |
| `clean-checkpoints/README.md` L177–178 | 在暫存目錄做假 workspace，跑 `list` 與 `recycle` 驗證每個 verdict | 做事的方式 | B | 2 | `test_clean_checkpoints.py`；`run_skill_checks.py` 規則 4 跑它（hook 的規則 12 跑規則 4） | 已由 Task 158.5 做 | 2 | 2 | 1 | 0 | 0.5 |
| `compile-skill/README.md` L176–229 | 依變更樹同步更新；compile SOP 跟隨 design document 列出的 14 個段落 | 做事的方式 | B | 2 | `check_change_tree.py` 規則 1–5（hook 的規則 4 跑它）：根改了、⇄ 的檔沒改報 WARN，`No change:` 取消；⇄ 讀不懂或檔不在報 FAIL；SKILL-Compile.md 與 SkillCompiler-RSDC.md 的根帶括號說明，自 [[Task 158.19]] 起也會查 | 已由 Task 158.1 與 Task 158.19 做 | 2 | 2 | 3 | 0 | 1.5 |
| `compile-skill/README.md` L231–236 | 改動後跑 `check_parity.py`（四組）、`depends_on.py check`、`check_rsdc.py --rsdc`（含 `--tw`）、`/check-skill compile-skill` | 做事的方式 | B | 2（部分） | `run_skill_checks.py` 規則 2、3 與規則 5（checks 區塊的 check_rsdc.py --rsdc，單獨與加 --tw）；hook 的規則 12 跑規則 2、5，規則 3 由 hook 的規則 8 做；/check-skill 仍由人跑 | 已由 Task 158.5 做 | 2 | 2 | 1 | 0 | 0.5 |
| `compile-skill/README.md` L237 | 改到 Compiled Script 的規格時，compile 一個暫用 skill，確認 Step 3、4 通過後刪掉 | 做事的方式 | B | 3 | —（端對端測試仍手動） | Task 158.5 決定不做：要實際跑一次 skill 的端對端測試，照 Step 1 的回答留著手動 | 2 | 2 | 1 | 0 | 0.5 |
| `gen-imp-app/README.md` L193–229 | 依變更樹同步更新（兩個 script 的參數與輸出、templates、gen-rsdc-app、rule doc） | 做事的方式 | B | 2（部分） | gen-imp-app 已由 Task 163 移到 `skill-groups/archived/skills/`；`check_change_tree.py` 只讀 skillGroups，不讀 archived（rule doc 規則 3 的例外）；原有的 check-skill 準則 1.10、1.12 也不再跑 | Task 158.1 決定不做：只查 skillGroups 的 19 份 change tree，gen-imp-app 已由 Task 163 封存，這條規則已沒有對象 | 2 | 2 | 2 | 0 | 1.0 |
| `gen-imp-app/README.md` L231–236 | 改動後跑 `depends_on.py check`、`/check-skill gen-imp-app`，並用一個小型 owner skill 測 `check_owner_skill.py`（含三種必須失敗的情況） | 做事的方式 | B | 2（部分） | `depends_on.py check`；check-skill；skill 已封存，`run_skill_checks.py` 不查它 | Task 158.5 決定不做：Task 163 已把 gen-imp-app 搬到 skill-groups/archived/，run_skill_checks.py 只看 skillGroups | 2 | 2 | 1 | 0 | 0.5 |
| `gen-rsdc-app/README.md` L232–276 | 依變更樹同步更新（design template pair、check_rsdc.py、depends_on.py、c4、chinese、rule doc） | 做事的方式 | B | 2（部分） | `check_change_tree.py` 規則 1–5（hook 的規則 4 跑它）：根改了、⇄ 的檔沒改報 WARN，`No change:` 取消；⇄ 讀不懂或檔不在報 FAIL；「the skills that use this skill」與既有輸出是文字的根；c4、chinese 是 ─▶，不查 | 已由 Task 158.1 做 | 2 | 2 | 2 | 0 | 1.0 |
| `gen-rsdc-app/README.md` L278–283 | 改動後跑 `check_parity.py`、`depends_on.py check`、`/check-skill gen-rsdc-app`，再用一個小 app 跑一次 skill | 做事的方式 | B | 2（部分） | `run_skill_checks.py` 規則 2（twin 的 check_parity.py）與規則 3（depends_on.py check）；hook 的規則 12 跑規則 2，規則 3 由 hook 的規則 8 做；/check-skill 仍由人跑；小 app 的端對端測試仍手動 | 已由 Task 158.5 做 | 2 | 2 | 1 | 0 | 0.5 |
| `gen-rsdc-skill/README.md` L328–375 | 依變更樹同步更新（RSDC template pair、check_rsdc.py、scan_source.py、README-tmp.md、rule doc） | 做事的方式 | B | 2 | `check_change_tree.py` 規則 1–5（hook 的規則 4 跑它）：根改了、⇄ 的檔沒改報 WARN，`No change:` 取消；⇄ 讀不懂或檔不在報 FAIL | 已由 Task 158.1 做 | 2 | 2 | 2 | 1（3d12f878（Task 132.4 補改 132.1 留下的 DFD 用語）） | 2.0 |
| `gen-rsdc-skill/README.md` L377–382 | 改動後跑 `check_parity.py`、`depends_on.py check`、`/check-skill gen-rsdc-skill`，再用一個小 skill 跑一次，Step 9、11 沒有 `[FAIL]` | 做事的方式 | B | 2（部分） | `run_skill_checks.py` 規則 2（twin 的 check_parity.py）與規則 3（depends_on.py check）；hook 的規則 12 跑規則 2，規則 3 由 hook 的規則 8 做；/check-skill 仍由人跑；小 skill 的端對端測試仍手動 | 已由 Task 158.5 做 | 2 | 2 | 1 | 0 | 0.5 |
| `gen-skill/README.md` L219–264 | 依變更樹同步更新（SKILL-tmp 與 README-tmp 的 placeholder、段落與 note、DFD.md、data-types.md、depends_on.py、gen_config.py） | 做事的方式 | B | 2 | `check_change_tree.py` 規則 1–5（hook 的規則 4 跑它）：根改了、⇄ 的檔沒改報 WARN，`No change:` 取消；⇄ 讀不懂或檔不在報 FAIL | 已由 Task 158.1 做 | 2 | 2 | 2 | 0 | 1.0 |
| `gen-skill/README.md` L266–271 | 改動後跑 `check_parity.py`、`depends_on.py check`、`/check-skill gen-skill`，再產一個暫用 skill 跑 check-skill，確認它出現在 AGENTS.md 後刪掉 | 做事的方式 | B | 2（部分） | `run_skill_checks.py` 規則 2（twin 的 check_parity.py）與規則 3（depends_on.py check）；hook 的規則 12 跑規則 2，規則 3 由 hook 的規則 8 做；/check-skill 仍由人跑；暫用 skill 的端對端測試仍手動 | 已由 Task 158.5 做 | 2 | 2 | 1 | 0 | 0.5 |
| `imp-app/README.md` L349–390 | 改 SKILL.md 時，相依樹上的檔案一起改：twin、README 的 Dataflow／Step Purposes／Files、四個 script、Wireframe-tmp.md、config.yaml；也要處理依賴的 gen-rsdc-app、c4、check_rsdc、RSDC-Standard、chinese、playwright-cli、imp-home 與 rule doc | 做事的方式 | B | 2（部分） | `check_change_tree.py` 規則 1–5（hook 的規則 4 跑它）：根改了、⇄ 的檔沒改報 WARN，`No change:` 取消；⇄ 讀不懂或檔不在報 FAIL；「也要處理依賴的」gen-rsdc-app、c4、check_rsdc 等是 ─▶，既有輸出是文字的根，不查 | 已由 Task 158.1 做 | 2 | 2 | 2 | 0 | 1.0 |
| `imp-app/README.md` L394 | SKILL.md 與 SKILL-tw.md、README.md 與 README-tw.md 的 `check_parity.py` 沒有 `[FAIL]` | 檔案的格式 | B | 2 | `chinese/scripts/check_parity.py` | — | — | — | — | — | — |
| `imp-app/README.md` L395–396 | `depends_on.py check` 都是 UNCHANGED，否則讀過再 record；`/check-skill imp-app` 沒有問題，或對每個結果做決定 | 做事的方式 | B | 2（部分） | `run_skill_checks.py` 規則 2（twin 的 check_parity.py）與規則 3（depends_on.py check）；hook 的規則 12 跑規則 2，規則 3 由 hook 的規則 8 做；/check-skill 仍由人跑；規則 4 也跑 imp-app 的 test script | 已由 Task 158.5 做 | 2 | 2 | 1 | 0 | 0.5 |
| `imp-app/README.md` L397 | 在系統的暫存目錄依 lifecycle 順序跑每個 command，確認 reverse 之後拒絕 vibe、第一次 update 之後拒絕 reverse | 做事的方式 | B | 3 | — | 寫 test_imp_app_lifecycle.py：在暫存目錄依 lifecycle 呼叫 gate script，assert reverse 後拒絕 vibe、update 後拒絕 reverse。 | 2 | 2 | 1 | 0 | 0.5 |
| `imp-home/README.md` L241–278 | 改 SKILL.md 時，相依樹上的檔案一起改：twin、README 三節、setup_target.py、config.yaml、server/ 與 references/、test_hub.js；也要處理依賴的 c4、check_rsdc、imp-app 與 rule doc | 做事的方式 | B | 2（部分） | `check_change_tree.py` 規則 1–5（hook 的規則 4 跑它）：根改了、⇄ 的檔沒改報 WARN，`No change:` 取消；⇄ 讀不懂或檔不在報 FAIL；「也要處理依賴的」c4、check_rsdc、imp-app 是 ─▶，既有輸出是文字的根，不查 | 已由 Task 158.1 做 | 2 | 2 | 2 | 1（23a2e28d（Task 136 2026-11-20 補上上一輪漏改的 README 行）） | 2.0 |
| `imp-home/README.md` L282 | SKILL 與 README 的 twin 跑 `check_parity.py`，沒有 `[FAIL]` | 檔案的格式 | B | 2 | `chinese/scripts/check_parity.py` | — | — | — | — | — | — |
| `imp-home/README.md` L283–284 | `depends_on.py check` 與 `/check-skill imp-home` | 做事的方式 | B | 2（部分） | `run_skill_checks.py` 規則 2（twin 的 check_parity.py）與規則 3（depends_on.py check）；hook 的規則 12 跑規則 2，規則 3 由 hook 的規則 8 做；/check-skill 仍由人跑 | 已由 Task 158.5 做 | 2 | 2 | 1 | 0 | 0.5 |
| `imp-home/README.md` L285 | 在暫存目錄依序跑 setup、gen、update，再跑 test 與 run；確認第一次 update 後拒絕 setup 與 gen，test 顯示 link list 的每個 button | 做事的方式 | B | 2（部分） | `test_setup_target.py`（拒絕 update 之後的 setup）與 `test_gate.py`（拒絕第一次 update 之後的 gen，Task 158.3 做的）；`run_skill_checks.py` 規則 4 跑它們（hook 的規則 12）；link list 的 button 仍手動跑 skill 看 | 已由 Task 158.5 做 | 2 | 2 | 1 | 0 | 0.5 |
| `reformat-md/README.md` L140–168 | 改 SKILL.md 時一起改 README 三節、reformat_md.py、check_reformat.py、test_reformat.py、md-style.md；script 的參數或輸出改了，會影響其他用到它的 skill | 做事的方式 | B | 2 | `check_change_tree.py` 規則 1–5（hook 的規則 4 跑它）：根改了、⇄ 的檔沒改報 WARN，`No change:` 取消；⇄ 讀不懂或檔不在報 FAIL | 已由 Task 158.1 做 | 2 | 2 | 2 | 0 | 1.0 |
| `reformat-md/README.md` L172–173 | `depends_on.py check` 與 `/check-skill reformat-md` | 做事的方式 | B | 2（部分） | `run_skill_checks.py` 規則 3（depends_on.py check）；hook 的規則 8 在 commit 時查 header quote，規則 12 跑 run_skill_checks.py 的其他規則；/check-skill 仍由人跑；規則 4 也跑 test_reformat.py | 已由 Task 158.5 做 | 2 | 2 | 1 | 0 | 0.5 |
| `reformat-md/README.md` L174 | 跑 `test_reformat.py`，每個 test 都通過 | 做事的方式 | B | 2 | `reformat-md/scripts/test_reformat.py` | — | — | — | — | — | — |
| `write-note/README.md` L115–142 | 改 SKILL.md 時一起改 README 三節；daily note 的格式改了，write-note-new-files 也要改；舊的 daily note 保持舊格式 | 做事的方式 | B | 2 | `check_change_tree.py` 規則 1–5（hook 的規則 4 跑它）：根改了、⇄ 的檔沒改報 WARN，`No change:` 取消；⇄ 讀不懂或檔不在報 FAIL | 已由 Task 158.1 做 | 2 | 2 | 2 | 0 | 1.0 |
| `write-note/README.md` L146–147 | `depends_on.py check` 與 `/check-skill write-note` | 做事的方式 | B | 2（部分） | `run_skill_checks.py` 規則 3（depends_on.py check）；hook 的規則 8 在 commit 時查 header quote，規則 12 跑 run_skill_checks.py 的其他規則；/check-skill 仍由人跑 | 已由 Task 158.5 做 | 2 | 2 | 1 | 0 | 0.5 |
| `write-note/README.md` L148–149 | 在暫存 vault 對同一天跑兩次，內容用中文並帶 `tags:` 與 `notes:`；確認新增了 section 2、保留 Created、說明不支援 tags、沒寫 `Tags:` | 做事的方式 | B | 3 | — | 寫 check script：AI 在暫存 vault 跑兩次 write-note 後，assert 有 section 2、保留 Created、沒有 Tags: 行。 | 2 | 2 | 1 | 0 | 0.5 |
| `write-note-new-files/README.md` L125–153 | 改 SKILL.md 時一起改 README 三節；依賴 write-note 的 header 與 section 格式，以及 Obsidian plugin 的 `data.json` 結構 | 做事的方式 | B | 2 | `check_change_tree.py` 規則 1–5（hook 的規則 4 跑它）：根改了、⇄ 的檔沒改報 WARN，`No change:` 取消；⇄ 讀不懂或檔不在報 FAIL | 已由 Task 158.1 做 | 2 | 2 | 2 | 0 | 1.0 |
| `write-note-new-files/README.md` L157–158 | `depends_on.py check` 與 `/check-skill write-note-new-files` | 做事的方式 | B | 2（部分） | `run_skill_checks.py` 規則 3（depends_on.py check）；hook 的規則 8 在 commit 時查 header quote，規則 12 跑 run_skill_checks.py 的其他規則；/check-skill 仍由人跑 | 已由 Task 158.5 做 | 2 | 2 | 1 | 0 | 0.5 |
| `write-note-new-files/README.md` L159–160 | 用含三個檔案（其中兩個 basename 相同）的 `data.json` 跑兩次；確認 wikilink 與 Markdown link 用對、第二次沒加新行並說明不支援 tags、daily note 本身不在 section 裡 | 做事的方式 | B | 3 | — | 寫 check script：用 fixture data.json 跑兩次後，assert link 形式、第二次沒加新行、daily note 不在 section 裡。 | 2 | 2 | 1 | 0 | 0.5 |
| `write-topic/README.md` L113–139 | 改 SKILL.md 時一起改 README 三節；title 的禁用字元跟著 task-rules.md；舊的 topic 檔保持舊格式 | 做事的方式 | B | 2 | `check_change_tree.py` 規則 1–5（hook 的規則 4 跑它）：根改了、⇄ 的檔沒改報 WARN，`No change:` 取消；⇄ 讀不懂或檔不在報 FAIL | 已由 Task 158.1 做 | 2 | 2 | 2 | 0 | 1.0 |
| `write-topic/README.md` L143–144 | `depends_on.py check` 與 `/check-skill write-topic` | 做事的方式 | B | 2（部分） | `run_skill_checks.py` 規則 3（depends_on.py check）；hook 的規則 8 在 commit 時查 header quote，規則 12 跑 run_skill_checks.py 的其他規則；/check-skill 仍由人跑 | 已由 Task 158.5 做 | 2 | 2 | 1 | 0 | 0.5 |
| `write-topic/README.md` L145–146 | 在暫存 vault 跑三次：建立、用 `Chinese` 加內容、title 帶 `#`；確認 section 2、保留 Created、不翻譯第一節、第三次要求換 title 且不寫檔 | 做事的方式 | B | 3 | — | 寫 check script：AI 跑三次 write-topic 後，assert section 2、保留 Created、第一節沒翻譯、title 帶 # 時沒寫檔。 | 2 | 2 | 1 | 0 | 0.5 |

## 10. 優先順序

Step 4 把評估過的規則依做法合併成 44 項（2026-11-27）：同一個工具解決的規則合成一項，其他規則各自一項；「留在 md」且不省 token 的 45 條不列。
每項的分數是各條的 (犯過幾次 × 後果 + 省的 token) 合計，除以各條成本中最高的；G1、G2 只算一次。
分數一樣時，犯過次數多的在前，再來是成本低的。

**表 10：優先順序**

| 順序 | 做法 | 分數 | 犯過幾次 | 成本 | 規則數 | 規則在哪裡 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | depends_on.py check 比對相依樹 | 27.0 | 5 | 2 | 20 | `asd-ste/README.md`、`ask-note/README.md`、`c4/README.md`、`check-md-deps/README.md`、`check-rsdc/README.md`、`check-skill/README.md`、`check-wiki-doc/README.md`、`chinese/README.md`、`clean-checkpoints/README.md`、`compile-skill/README.md`、`gen-imp-app/README.md`、`gen-rsdc-app/README.md`、`gen-rsdc-skill/README.md`、`gen-skill/README.md`、`imp-app/README.md`、`imp-home/README.md`、`reformat-md/README.md`、`write-note/README.md`、`write-note-new-files/README.md`、`write-topic/README.md` |
| 2 | scan_skill.py 加檢查 | 18.3 | 14 | 3 | 25 | `run-data-rules.md`、`skill-writing.md`、`report-md-rules.md`、`asd-ste/SKILL.md`、`check-md-deps/SKILL.md`、`check-rsdc/SKILL.md`、`chinese/SKILL.md`、`clean-checkpoints/SKILL.md`、`compile-skill/SKILL.md`、`gen-imp-app/SKILL.md`、`gen-rsdc-app/SKILL.md`、`gen-rsdc-skill/SKILL.md`、`gen-skill/SKILL.md`、`reformat-md/SKILL.md`、`write-note-new-files/SKILL.md` |
| 3 | skill 的 Step 0 檢查 | 16.0 | 0 | 1 | 13 | `c4/SKILL.md`、`imp-app/SKILL.md`、`imp-home/SKILL.md`、`write-note/SKILL.md`、`write-topic/SKILL.md` |
| 4 | check_tasks.py 加檢查 | 14.7 | 7 | 3 | 24 | `AGENTS.shared.md`、`task-todo-planning-step.md`、`task-rules.md`、`chore-rules.md` |
| 5 | run_skill_checks.py | 12.0 | 2 | 2 | 20 | `asd-ste/README.md`、`ask-note/README.md`、`c4/README.md`、`check-md-deps/README.md`、`check-rsdc/README.md`、`check-skill/README.md`、`check-wiki-doc/README.md`、`chinese/README.md`、`clean-checkpoints/README.md`、`compile-skill/README.md`、`gen-imp-app/README.md`、`gen-rsdc-app/README.md`、`gen-rsdc-skill/README.md`、`gen-skill/README.md`、`imp-app/README.md`、`imp-home/README.md`、`reformat-md/README.md`、`write-note/README.md`、`write-note-new-files/README.md`、`write-topic/README.md` |
| 6 | commit_own.py 與 pre-commit hook | 8.7 | 6 | 3 | 4 | `blob-staging-keeps-line-endings.md`、`workspace-tasks-md.md`、`task-rules.md`、`chore-rules.md` |
| 7 | check_rsdc.py 加檢查 | 8.0 | 0 | 1 | 7 | `check-rsdc/SKILL.md`、`gen-imp-app/SKILL.md`、`gen-rsdc-app/SKILL.md`、`gen-rsdc-skill/SKILL.md`、`imp-app/SKILL.md`、`imp-home/SKILL.md` |
| 8 | chinese 與 keep-English 的檢查 | 6.3 | 6 | 3 | 7 | `AGENTS-tmp.md`、`chinese/SKILL.md`、`imp-app/SKILL.md`、`chinese/README.md` |
| 9 | commit-msg hook | 6.0 | 7 | 3 | 5 | `AGENTS-tmp.md`、`no-co-authored-by.md`、`task-commit-prefix.md`、`task-rules.md`、`chore-rules.md` |
| 10 | run record 的共用 script | 6.0 | 3 | 3 | 10 | `run-data-rules.md`、`asd-ste/SKILL.md`、`gen-imp-app/SKILL.md`、`gen-skill/SKILL.md`、`imp-app/SKILL.md` |
| 11 | template 給 | 6.0 | 1 | 1 | 3 | `skill-writing.md`、`read-skill-readme-before-changing.md`、`gen-rsdc-skill/SKILL.md` |
| 12 | pre-commit hook | 5.3 | 3 | 3 | 9 | `AGENTS-tmp.md`、`AGENTS.shared.md`、`write-tool-decodes-unicode-escapes.md`、`asd-ste/SKILL.md`、`chinese/SKILL.md`、`gen-rsdc-app/SKILL.md` |
| 13 | G1：重述 common rule doc 的條文，改由 SKILL-tmp.md 只給一行 Obey，scan_skill.py 遇到重述就 FAIL | 5.0 | 1 | 1 | 20 | 表 8 的 G1（20 列） |
| 14 | md-style 的檢查 | 4.0 | 2 | 3 | 9 | `AGENTS-tmp.md`、`md-style.md`、`reformat-md/SKILL.md` |
| 15 | test script | 4.0 | 0 | 2 | 7 | `imp-app/SKILL.md`、`ask-note/README.md`、`check-md-deps/README.md`、`check-wiki-doc/README.md`、`clean-checkpoints/README.md`、`compile-skill/README.md`、`imp-home/README.md` |
| 16 | app 檢查 script | 3.5 | 0 | 2 | 4 | `gen-imp-app/SKILL.md`、`imp-app/SKILL.md` |
| 17 | report 的共用 script | 3.0 | 2 | 2 | 4 | `report-md-rules.md` |
| 18 | check_chores.py 加檢查 | 3.0 | 0 | 3 | 7 | `AGENTS-tmp.md`、`chore-rules.md` |
| 19 | check_ste.py 加檢查 | 2.7 | 2 | 3 | 3 | `rule-wording-follow-not-write-to.md`、`md-style.md`、`asd-ste/README.md` |
| 20 | G2：從 SKILL-tmp.md 照抄的條文，改由 template 產生，連結由共用 script 產生 | 2.5 | 1 | 2 | 42 | 表 8 的 G2（42 列） |
| 21 | 連結的共用 script | 2.5 | 0 | 2 | 4 | `check-rsdc/SKILL.md`、`check-skill/SKILL.md`、`write-note-new-files/SKILL.md`、`write-note-new-files/README.md` |
| 22 | 刪掉 publish_snapshot.py 的 --co-author 選項，md 只留「照 publish-gestalt」一行 | 2.0 | 1 | 1 | 1 | `AGENTS.shared.md` |
| 23 | 路徑已由 gen_agents_md.py 產生，md 留一行；「先讀表 1、表 2」可在 SKILL/AGENTS 的 task 步驟留一句，不需 script。 | 2.0 | 0 | 1 | 1 | `task-rules.md` |
| 24 | c4 的檢查 script | 2.0 | 0 | 2 | 4 | `c4/SKILL.md`、`c4/README.md` |
| 25 | 寫一個 playwright-cli 包裝 script，以 `-` 開頭的值自動放在 `--` 後面 | 1.5 | 1 | 2 | 1 | `imp-app/SKILL.md` |
| 26 | 在 .gitignore 加 *.local.* 通則，並在 gen_agents_md.py --check 加一項：git ls-files 不得含 .local. | 1.0 | 0 | 1 | 1 | `AGENTS-tmp.md` |
| 27 | 路徑已由 gen_agents_md.py 產生，md 留一行；「先讀表」留一句。 | 1.0 | 0 | 1 | 1 | `chore-rules.md` |
| 28 | 在 draft.py 讀檔時檢查 UTF-8 無 BOM、失敗就停；md 只留一行 | 1.0 | 0 | 1 | 1 | `asd-ste/SKILL.md` |
| 29 | check-skill 的 Step 0 記下被檢查 skill 的 git hash，Step 5 結束時比對，有變就 FAIL | 1.0 | 0 | 1 | 1 | `check-skill/SKILL.md` |
| 30 | check_compiled.py 比對 compile SOP 與 target skill 的 hash，run 中有變就 FAIL | 1.0 | 0 | 1 | 1 | `compile-skill/SKILL.md` |
| 31 | Step 3 的搬檔用 git mv 的 script 做，再檢查原位不留檔 | 1.0 | 0 | 1 | 1 | `gen-imp-app/SKILL.md` |
| 32 | gen 的 script 複製 seed documents 與 seed model，並在結尾檢查 target 有它們，沒有就 FAIL | 1.0 | 0 | 1 | 1 | `imp-home/SKILL.md` |
| 33 | mount script 只接受 registry 名稱，缺 app.js 時印出 owner skill 並停 | 1.0 | 0 | 1 | 1 | `imp-home/SKILL.md` |
| 34 | 留一份：只連到 write-note 的規則（c140），刪掉重述 | 1.0 | 0 | 1 | 1 | `write-note-new-files/SKILL.md` |
| 35 | 寫入 script 產生 header（無 Run record、Prompt）並只 append；scan 查既有內容沒被刪 | 1.0 | 0 | 1 | 1 | `write-topic/SKILL.md` |
| 36 | 寫 handoff.py（寫入用號碼、讀取取最大號並印出路徑），兩端 skill 改成跑它 | 1.0 | 0 | 2 | 1 | `run-data-rules.md` |
| 37 | test runner 把 0 個 test 回報成 FAIL 並列出沒有 test 的原始檔；UI 的 visibility state 留在 md | 1.0 | 0 | 2 | 1 | `imp-app/SKILL.md` |
| 38 | lifecycle 的檢查 | 1.0 | 0 | 2 | 2 | `imp-home/SKILL.md`、`imp-app/README.md` |
| 39 | Claude Code 的 hook | 1.0 | 0 | 3 | 2 | `tools.md` |
| 40 | Claude Code Stop hook 檢查最後一則 reply 有 horizontal rule 與「📌 對應 task」行，title 對照 task-summary.md；做不到就留在 md | 0.7 | 0 | 3 | 1 | `AGENTS-tmp.md` |
| 41 | 由共用 report_path.py 從 config.yaml 算出 report 路徑，check-skill 2.1–2.3 改用它的結果判 FAIL | 0.5 | 0 | 2 | 1 | `report-md-rules.md` |
| 42 | test、run 的 script 比對 target 的 hash；gen、update 的結尾訊息由 script 印出 | 0.5 | 0 | 2 | 1 | `imp-home/SKILL.md` |
| 43 | 寫 check script：AI 在暫存 vault 跑兩次 write-note 後，assert 有 section 2、保留 Created、沒有 Tags: 行。 | 0.5 | 0 | 2 | 1 | `write-note/README.md` |
| 44 | 寫 check script：AI 跑三次 write-topic 後，assert section 2、保留 Created、第一節沒翻譯、title 帶 # 時沒寫檔。 | 0.5 | 0 | 2 | 1 | `write-topic/README.md` |

## 11. 發現

收集時順便看到的問題，先不修，Step 3 再決定。

- 同一條規則寫了好幾次：
  - 「改 skill 之前先讀 README」寫在 `AGENTS-tmp.md` L74–77、`skill-writing.md` L16–19 與 memory 的 `read-skill-readme-before-changing.md`。
  - 「commit 不放 `Co-Authored-By`」寫在 `AGENTS-tmp.md` L103–104 與 memory 的 `no-co-authored-by.md`。
  - commit 的規則（prefix、blob staging、`&&` 串指令、確認 index）在 `task-rules.md` 與 `chore-rules.md` 幾乎逐字重複，約 20 行。
- 過時或說法不同：
  - memory 的 `task-todo-planning-step.md` 說要做的寫成 `- [ ] Step N`，但 `check_tasks.py` 第 22 項不准 `[ ]`，要用 ⬜。
  - `check_chores.py` 的 docstring 說所有 agency 的 chore 都不重名，`chore-rules.md` L46 說兩個 Forge 可以各有同名的 chore。
  - `publish_snapshot.py` 有 `--co-author` 選項，和「snapshot 不放 `Co-Authored-By`」衝突。
  - `check_tasks.py` 第 15、16 項也接受舊格式（日誌新到舊、8 個 chapter），md 只寫 Task-tmp.md 的格式。
- 檢查少了一邊：task 檔的 keep-English 有 `check_tasks.py` 第 17 項，chore 檔的同一條規則 `check_chores.py` 沒有查。
- 沒有自動跑的地方：`.git/hooks` 只有 sample，`.claude/settings.json` 只有 attribution，所以層級 2 的檢查都要有人記得跑。
- 最容易縮短的段落：
  - `md-style.md` L42–151，約 110 行，幾乎是在重述 `reformat_md.py` 的行為。
  - run-data-rules 的 run 編號、step file、run record、time 只有 asd-ste 的 `save_step.py` 與 imp-app、gen-imp-app 的 `resolve_session.py` 產生；抽成 common 的共用 script，約 5 條可以升成 A。
  - report-md-rules 的 header 與 DATETIME 完全沒有 script，最適合做 A。
  - chore 檔沒有 template，格式直接寫在 `chore-rules.md` L87–100。
- MUST FOLLOW 與 README 的發現：
  - 7 個 README 都沒有標題含「Check」的章節：要跑的 check 全放在「When the Skill Is Changed」最後一段，README 的列都從這一節拆出來。
  - 「結束前用可點的連結顯示 run record 路徑」與「一次一步、selector」在 7 個 skill 裡幾乎一字不差，都從 `SKILL-tmp.md` L70–101 複製來，沒有 script 檢查；check-skill 準則 1.4 只由 agent 判斷，`scan_skill.py` 不抽 MUST FOLLOW 的事實。
  - 只有 asd-ste 有 `save_step.py`；另外 6 個 skill 手寫 run record，run-data-rules 的時間規則在那裡沒有 script 保證。
  - `c4/SKILL.md` L96–97「只讀 source、不讀 RSDC」還在，而 check-skill 準則 4.4 正拿它當重述 c4-modeling-rules.md 的例子：已知、還沒修。
  - `check-wiki-doc/SKILL.md` 整份用繁體中文寫，沒有英文本也沒有 twin；ask-note 也沒有 twin，所以這兩個 README 的清單沒有 `check_parity.py`。
  - 7 個 skill 都重寫了 `SKILL-tmp.md` 的同一組條文：逐步執行、`run step N`、one writer、清除警告、結束前顯示路徑；適合改成 A（template 產生）或 B（`scan_skill.py` 比對 template 原文）。
  - gen-rsdc-app L130–132 規定 design pair 不提本 skill，`check_rsdc.py` 用 `--skill-name` 就能查，但 Step 3 的範例命令（SKILL.md L318）沒傳這個參數；補上就從層級 3 變成 2。
  - 幾條很容易用 grep 改成 B，現在沒有 script 查：compile-skill L86–88（compile SOP 不提程式與本 skill）、gen-skill L87–89（新 skill 不留 STE 標記）、gen-rsdc-skill L153–155（Skill Source 不 import 系統的程式）。
  - chinese L113–123 有幾項只給 WARN（bold、空格）或完全不查（全形標點、`——`、folded scalar、斷行位置），但 MUST FOLLOW 用必須遵守的語氣，強度不一致。
  - imp-app 自相矛盾：L249–250 說 app 名稱不能出現在這個檔案或工具裡，但 L295 的例子寫了 `imp-app-InvCov-{yymmdd}.{N}.md`，四個 script 的 `--app`／`--app-dir` help 也寫 `InvCov`（例如 `resolve_session.py` L129）。
  - lifecycle gate 只寫在 md：imp-app 的 vibe、reverse 拒絕，imp-home 拒絕 gen；`resolve_session.py` 收到 `--command` 卻不讀 lifecycle record。
    這是最值得做成 B 的規則，現在兩份 README 都靠手動測試。
  - imp-app 推翻兩條共用規則：L257–259 推翻 report-md-rules 的「建立時清掉內容」，L291–292 推翻 run-data-rules 的「run data 不放在來源旁」；兩處都只寫在 MUST FOLLOW，rule doc 沒有提到這些例外。
  - reformat-md L55–57「不改原檔」只靠 agent 先複製成 `#v1`：`reformat_md.py` 的 `process()` 會直接覆寫給它的檔案；把「寫到 Working Dir」移進 script（A），就不會出錯。
  - 沒有 script 查的 pair 與格式：imp-home 的 `Home-RSDC.md` 與 twin（Step 3 跑 `check_rsdc.py` 沒加 `--tw`）；write-topic 的禁用字元。
- Step 3 的評估看到的（2026-11-27）：
  - 320 條中有 108 條找得到犯過的證據；犯過幾次是下限，因為不讀 session 的 transcript，訂規則當下的修改也不算。
  - 同一套做法可以一次解決好幾條：一個 git commit-msg hook 管 commit 的開頭；一個 `commit_own.py` 加 pre-commit hook 管只 commit 自己的 hunk 與 blob staging；`scan_skill.py` 把 `tempfile`、`__file__` 往上找 root 由 facts 改成直接 FAIL；一個 `run_skill_checks.py` 一次跑完 README 列的檢查。
  - 表 9 的「依相依樹一起改」內容一樣，盤點表卻給了 B 與 C 兩種方式；Step 4 統一成 B，C 的 7 列改用 B 的評估。
  - 表 8 的 G2 是 subagent 判斷的：c5、c22、c38、c44、c62、c82、c93、c134、c150 歸進 G2；c2、c10、c29、c36、c41、c47、c54 有自己的 commit 規則或連結格式，各自評估。
  - 要先讓 AI 跑一次 skill 的手動測試（write-note、write-topic、imp-app、compile-skill），只能寫成跑完之後驗結果的檢查。
- Step 4 的排序看到的（2026-11-27）：
  - 分數把同一項各條的分子相加，所以規則多的做法容易排前面，例如「depends_on.py check 比對相依樹」有 20 條，每條省 2 到 3 級的 token，但只有 5 次犯錯。
  - 「skill 的 Step 0 檢查」是 13 個 skill 各自的小檢查，每個成本 1，合起來是好幾個 skill 都要改；開 sub task 時要拆開或分批。

## 12. Step 6 的更新

[[Task 158]] 的 Step 6（2026-11-29）照 16 個 sub task 做了的事，更新做過的列。
10 個 subagent 各核對 [[Task 158.1]] 到 [[Task 158.10]] 的「表 1：要處理的規則」，共 189 列，對到本表的 183 列，並讀現在的 script 確認它真的擋下那一條；[[Task 158.12]]、[[Task 158.14]]、[[Task 158.15]] 與 [[Task 158.16]] 做的併在這幾個 sub task 裡。
183 列裡，98 列的方式或層級變了，其他 85 列只改現有的檢查與怎麼做。

**表 11：Step 6 前後的層級與方式**

| 來源 | 規則數 | 層級 1 | 層級 2 | 層級 3 | A | B | C |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AGENTS.md 的來源 | 19 | 5 → 4 | 9 → 12 | 5 → 3 | 5 → 4 | 9 → 12 | 5 → 3 |
| task-rules.md | 41 | 6 → 8 | 23 → 26 | 12 → 7 | 9 → 9 | 24 → 23 | 8 → 9 |
| chore-rules.md | 21 | 1 → 2 | 11 → 13 | 9 → 6 | 4 → 4 | 13 → 13 | 4 → 4 |
| md-style.md | 12 | 7 → 1 | 3 → 9 | 2 → 2 | 4 → 1 | 6 → 9 | 2 → 2 |
| run-data-rules、skill-writing、tools、report-md-rules | 36 | 5 → 5 | 16 → 18 | 14 → 12 | 8 → 8 | 14 → 15 | 14 → 13 |
| memory 的 feedback | 11 | 1 → 3 | 1 → 4 | 9 → 4 | 1 → 3 | 6 → 5 | 4 → 3 |
| 各 skill 的 MUST FOLLOW | 165 | 42 → 44 | 37 → 66 | 86 → 55 | 20 → 21 | 59 → 80 | 86 → 64 |
| 各 skill 的 README | 57 | 0 → 0 | 45 → 49 | 12 → 8 | 0 → 0 | 56 → 56 | 1 → 1 |
| 合計 | 362 | 67 → 67 | 145 → 197 | 149 → 97 | 51 → 50 | 187 → 213 | 124 → 99 |

- 只靠 AI 讀了照做的層級 3 從 149 條減成 97 條，有程式檢查的層級 2 從 145 條增成 197 條。
- 「（部分）」從 169 條變成 173 條：很多列從 3 升到「2（部分）」，因為 script 只查一部分，或只給 WARN。
- md-style.md 的 6 列從「1（部分）」改成 2：以前 `reformat_md.py` 有跑才保證，現在 hook 的規則 14 在每次 commit 跑 `check_md_style.py`。

**表 12：規則已由 script 做，md 還沒縮成一行**

| 來源（2026-11-27） | 現在還留著的 | sub task | [[Task 158.17]] 的結果 |
| --- | --- | --- | --- |
| `AGENTS-tmp.md` L22 | AGENTS-tmp.md L21 仍寫「Also run it after you add or remove a skill」，沒指向 hook 規則 6 | [[Task 158.6]] | 已縮 |
| `AGENTS-tmp.md` L98–101 | AGENTS-tmp.md L103–106 仍是 4 行說明 workBranch，沒點名 hook 規則 5（L109 只泛指 hooks.md） | [[Task 158.6]] | 已縮 |
| `AGENTS-tmp.md` L106–111 | skill-groups/common/templates/AGENTS-tmp.md L111–118：規則本身 3 行（L113–115），另 2 行（L116–117）指向 hook 的規則 12、13、15 | [[Task 158.8]] | 已縮 |
| `AGENTS.shared.md` L3–7 | AGENTS.shared.md L5–8 仍是 4 行，加了 No Forge change 一行，沒指向 hook 規則 3 | [[Task 158.6]] | 已縮 |
| `AGENTS.shared.md` L21–22 | AGENTS.shared.md L22–23 兩行，沒指向 hook 規則 5 | [[Task 158.6]] | 已縮 |
| `task-rules.md` L64–65 | task-rules.md L60：已是一行，但沒有指向 check_tasks.md 的規則 2、3 | [[Task 158.4]] | 已縮 |
| `task-rules.md` L180–184 | task-rules.md L131–135：5 行，沒有指向規則 6、26 | [[Task 158.4]] | 已縮 |
| `task-rules.md` L191–197 | task-rules.md L142–147：Depends on 指向規則 11，Raised 兩行沒指向規則 6、7 | [[Task 158.4]] | 已縮 |
| `task-rules.md` L276–285 | task-rules.md L217–226：仍是全文，沒有指向規則 10、29 | [[Task 158.4]] | 已縮 |
| `task-rules.md` L348–363 | task-rules.md L266–275：Check 一節照 Task 158.12 的決定保留，一段話加指令 | [[Task 158.4]] | 不改：⊘ 使用者決定不動：Check 一節是要跑的指令，不是重述規則；已寫 hook 規則 10 與 check_tasks.md。 |
| `chore-rules.md` L34–37 | chore-rules.md L34–40：7 行，L38–39 指向規則 19、20，但仍說明 | [[Task 158.4]] | 已縮 |
| `run-data-rules.md` L76–78 | run-data-rules.md L68–70 仍是全文，沒有指向規則 5 | [[Task 158.2]] | 已縮 |
| `run-data-rules.md` L161–166 | run-data-rules.md L121–126 仍是全文，沒有指向規則 6 | [[Task 158.2]] | 已縮 |
| `run-data-rules.md` L168–184 | run-data-rules.md L144–155：系統暫存目錄 L147–148 指向規則 3；scratchpad L144–146、root L149–153、原始檔旁邊 L154–155 仍是全文 | [[Task 158.2]] | 已縮 |
| `skill-writing.md` L20–25 | skill-writing.md L16–21 仍是全文，沒有指向規則 8 | [[Task 158.2]] | 已縮 |
| `skill-writing.md` L34–37 | skill-writing.md L30–33 仍是全文，沒有指向規則 9 | [[Task 158.2]] | 已縮 |
| `memory: write-tool-decodes-unicode-escapes.md` | memory How to apply 仍寫 chr(92) 的作法約 3 句；掃描那一半已指向 hooks.md 規則 7 | [[Task 158.6]] | 已縮 |
| `asd-ste/SKILL.md` L138–140、L172–174 | asd-ste/SKILL.md L138–140、L168–170 仍是全文（run 的行為留在 md） | [[Task 158.2]] | 已縮 |
| `asd-ste/SKILL.md` L168–169 | asd-ste/SKILL.md L165–166 仍寫原因，沒指向 hook 規則 8 | [[Task 158.6]] | 已縮 |
| `check-md-deps/SKILL.md` L67–68 | check-md-deps/SKILL.md L68–70 仍是全文 | [[Task 158.2]] | 已縮 |
| `check-rsdc/SKILL.md` L121–125 | skill-groups/common/skills/check-rsdc/SKILL.md L122–126 仍是全文 4 行，沒有指向 check_rsdc.md | [[Task 158.7]] | 已縮 |
| `check-rsdc/SKILL.md` L126–129 | check-rsdc/SKILL.md L127–130 仍是全文 | [[Task 158.2]] | 已縮 |
| `chinese/SKILL.md` L78–80 | chinese/SKILL.md L79–81 仍是全文 | [[Task 158.2]] | 已縮 |
| `chinese/SKILL.md` L102–109 | skill-groups/common/skills/chinese/SKILL.md L104–110：7 行，L107 與 L110 各有一句指向 Step 3 的 `check_parity.py`，其餘規則文字仍在 | [[Task 158.8]] | 已縮 |
| `chinese/SKILL.md` L113–123 | skill-groups/common/skills/chinese/SKILL.md L114–126：13 行，L122 與 L126 指向 `check_parity.py`，bold、BOM、PowerShell 的說明全留 | [[Task 158.8]] | 已縮 |
| `clean-checkpoints/SKILL.md` L79–82 | clean-checkpoints/SKILL.md L81–84 仍是全文 | [[Task 158.2]] | 已縮 |
| `gen-rsdc-app/SKILL.md` L130–132 | skill-groups/common/skills/gen-rsdc-app/SKILL.md L138–140 仍是全文 3 行，沒有指向 check_rsdc.md 規則 1 | [[Task 158.7]] | 已縮 |
| `gen-rsdc-skill/SKILL.md` L122–124、L141–143 | gen-rsdc-skill/SKILL.md L129–131、L144–148 仍是全文 | [[Task 158.2]] | 已縮 |
| `gen-rsdc-skill/SKILL.md` L147–152 | skill-groups/common/skills/gen-rsdc-skill/SKILL.md L157–162 仍是全文兩條 6 行，沒有指向 check_rsdc.md | [[Task 158.7]] | 已縮 |
| `gen-skill/SKILL.md` L87–89 | gen-skill/SKILL.md L87–90 仍是全文 | [[Task 158.2]] | 不改：沒有 script 查：repo 裡查 STE 標記的只有 depends_on.py、check_rsdc.py、asd-ste 的 draft.py 等，都不查新 skill 的 SKILL.md/README.md；檢查是 gen-s |
| `imp-app/SKILL.md` L183–188 | imp-app/SKILL.md L187–191：規則一行指向 gate.md 規則 1，但下面還有 4 行『What that costs』的原因沒移到 rule doc | [[Task 158.3]] | 已縮 |
| `imp-app/SKILL.md` L192–196 | skill-groups/common/skills/imp-app/SKILL.md L195–197 與 L202–203：5 行，沒有指向任何檢查 | [[Task 158.8]] | 已縮 |
| `imp-app/SKILL.md` L197–199 | skill-groups/common/skills/imp-app/SKILL.md L204–206 仍是全文 3 行，沒有指向 check_rsdc.md 規則 1 | [[Task 158.7]] | 已縮 |
| `imp-app/SKILL.md` L241–251 | target 部分 L249 一行指向 gate.md 規則 3；『One app dir per run』L250–252 與『Never hardcode an app』L253–255 仍是多行留在 md | [[Task 158.3]] | 不改：L249 已是一行並指向 gate.md 規則 3。「One app dir per run」L250–252：gate.py 只有 argparse 的 `--app-dir` 必填，gate.md 沒有這條規則，「沒指名就問」也不查；「 |
| `imp-app/SKILL.md` L252–262、L291–292 | imp-app/SKILL.md L260–266 的 prompt log 規則仍是 7 行；L298–299 的 app dir 例外 2 行；lifecycle 與 Run Number 已各一行 | [[Task 158.9]] | 不改：lifecycle（L256–257 指向 lifecycle.md）與 Run Number（L258–259、L267–268 指 session resolver）已各一行。L260–266 的 prompt log 規則（只往後加、 |
| `imp-home/SKILL.md` L127–132、L137–138 | L130 一行指向 gate.md 規則 1，但 L131–133 還有 3 行『What that costs』原因；L137 setup 一次是一行 | [[Task 158.3]] | 已縮 |
| `imp-home/SKILL.md` L135–136 | skill-groups/common/skills/imp-home/SKILL.md L136 是一行，但沒有指向 check_rsdc.md 或 check_parity.py | [[Task 158.7]] | 已縮 |
| `imp-home/SKILL.md` L154–163 | imp-home/SKILL.md L153–162 仍有多行：Never hardcode a hub L153–155、One target per run L156–158、hub name L159–162（只有 L162 指向 gate.md 規則 4） | [[Task 158.3]] | 已縮 |
| `imp-home/README.md` L285 | skill-groups/common/skills/imp-home/README.md:327（端對端的手動檢查仍是一條） | [[Task 158.5]] | 不改：照使用者的回答標 ⊘：這是端對端的手動檢查（看 test 顯示 link list 的每個 button），還沒有 script，不是重述的規則；拒絕的部分已在同一行指向 test_gate.py。 |

- 表 12 有 39 列，照 [[Task 158]] 的 Step 6 的回答另開 sub task 縮。
- 2026-11-29，[[Task 158.17]] 縮了 34 列：規則留一行並指向它的檢查，原因搬進 rule doc 的 Cause 或刪掉；5 列不改，原因在最後一欄。
  - 其中 3 列其實沒有 script 查：gen-skill 的 STE 標記、imp-app 的 app dir 與不寫死 app、imp-app 的 prompt log；它們在表 2 到表 9 的層級本來就是 3 或「（部分）」，只是不該列進表 12。
- 沒有列進表 12 的 md 沒縮，各有原因：
  - sub task 決定不做、留在 md 的 32 列。
  - [[Task 158.1]] 的 19 列：相依樹是 `check_change_tree.py` 要讀的資料，不縮。
  - md-style.md 的 6 列：md-style.md 本身是 `check_md_style.py` 的 rule doc。
  - gen-imp-app 的列：[[Task 163]] 已把它封存到 `skill-groups/archived/`。
- 核對時看到的：
  - `check_change_tree.py` 的缺口：asd-ste 與 compile-skill 的 README 裡，相依樹的根在路徑後面加了括號說明，script 認不出這種根，它下面的 ⇄ 都沒查。
  - [[Task 158.5]] 的 5 列是新加的 rule doc 的對錯例子，不在本表；它們的 test 由 hook 的規則 16 跑。
  - [[Task 158.3]] 加了一條本表沒有的規則：`config.yaml` 沒有 `llmWikiDir` 就停下，由 write-note 與 write-topic 的 `gate.py` 規則 1 查。
