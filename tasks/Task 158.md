# Task 158 - 盤點規則，評估改成 deterministic check 與省 token

**Status**：
- 完成——362 條規則盤點完，前 15 項做法開成 19 個 sub task 都做完；只靠 AI 照做的層級 3 從 149 條減成 97 條，AGENTS 與各 skill 改成先寫檢查、rule doc 改規則時才讀。

**Goal**：
- 一張盤點表，列出兩種規則：
  - 只靠 AI 讀了照做、沒有程式檢查的規則。
  - 已有程式檢查、但 md 還很長的規則：評估能不能縮短 md、省多少 token，例如 task-rules。
  - 來源：AGENTS.md（含 AGENTS-tmp.md 與 AGENTS.shared.md）、`common/rules/` 的 rule doc、各 skill 的 SKILL.md 的 MUST FOLLOW、各 skill 的 README.md、memory 裡的 feedback。
  - 每一條寫出：能不能移到倒金字塔的第 1 層（設計上讓錯不出來）或第 2 層（deterministic check）、怎麼做、實作成本、犯過幾次。
  - 每一條也寫出方式（A、B 或 C，見「收集的資料」的表 4）與省多少 token。
- 一份優先順序：依「(犯錯次數 × 後果 + 省的 token) ÷ 實作成本」排。
- 使用者選出要實作的規則；每一條或每一組另開 sub task。

**Raised**：
- 2026-11-20，讀了 Lauren Tan〈All Code Is Slop (Except Mine)〉的整理之後，使用者決定盤點 SkillsGestalt 裡只寫在文件、沒有檢查的規則。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 61]] - 規則只寫一次：找出定規則的 md 之間重複的規則 | 也是逐份讀 rule doc；它列出的 18 份定規則的 md 可以當作盤點的起點。 |
| [[Task 56]] - 建立 md 巡檢的 chore：md-style 與重複的規則 | md-style 的規則是候選之一：已有 `reformat_md.py`，但沒有每次都跑。 |
| [[Task 169]] - 檢討 run record 的欄位，每一步的時間拿掉或由 script 記 | 它拿掉了盤點表的一條規則（每個 step 的時間），並改了另一條（`run step N`）；Step 6 更新盤點表時照它改。 |

## 1. 背景

- 影片〈SpaceX 主任工程師教你：讓 AI 少寫垃圾〉整理 Lauren Tan 的演講，使用者以 Gemini 讀出的整理在 `~/Downloads/https___www.youtube.com_watch_v=OPAdcgNb4ts.md`。
- 演講把糾正 agent 的方法排成倒金字塔，越上層越便宜、越徹底：
  1. 改程式碼與設計，讓錯的寫法寫不出來。
  2. deterministic check：lint、型別、測試，每次必跑，寫錯就擋下並說出修法。
  3. 給 agent 讀的文件：AGENTS.md、註解；沒照做也不會報錯。
  4. 人工審查。
- 演講的團隊把每次糾正寫成檢查，從 7 條累積到 167 條，並把註解從 65,000 多個減到 1,200 多個。
- SkillsGestalt 已經有不少第 2 層的檢查：`check_tasks.py`、`check_chores.py`、`check_ste.py`、`check_parity.py`、`diff_md.py --verify`、`depends_on.py`、check-skill 的 `scan_skill.py`。
- 但仍有規則只在第 3 層，例如：
  - 改 skill 前先讀 README，`⇄` 的檔在同一次改完。
  - 動內容前先問使用者 5 個問題（memory）。
  - 只 commit 自己的 hunk；摘要表與有 sub task 的 task 檔用 blob staging。
  - twin 要走 chinese skill。
  - 改了 `common` 而影響 Forge 時，要加 CHANGES.md 的 entry。
- 已有檢查的規則，md 仍要全文讀：例如 `check_tasks.py` 查了 23 項，`task-rules.md` 還是約 5,700 個 token，每次改 task 都要讀。

## 2. 結論

- 盤點表在 [rule-inventory.md](../dashboard/rule-inventory.md)：五個來源共 362 條規則；評估了 320 條，依做法合併成 44 項，完整的順序是它的表 10。
- 分數是各條 (犯過幾次 × 後果 + 省的 token) 的合計，除以各條成本中最高的；分數一樣時，犯過次數多的在前，再來是成本低的。
- 優先順序的前 15 項：

**表 1：優先順序的前 15 項**

| 順序 | 做法 | 分數 | 犯過幾次 | 成本 | 規則數 |
| --- | --- | --- | --- | --- | --- |
| 1 | depends_on.py check 比對相依樹 | 27.0 | 5 | 2 | 20 |
| 2 | scan_skill.py 加檢查 | 18.3 | 14 | 3 | 25 |
| 3 | skill 的 Step 0 檢查 | 16.0 | 0 | 1 | 13 |
| 4 | check_tasks.py 加檢查 | 14.7 | 7 | 3 | 24 |
| 5 | run_skill_checks.py | 12.0 | 2 | 2 | 20 |
| 6 | commit_own.py 與 pre-commit hook | 8.7 | 6 | 3 | 4 |
| 7 | check_rsdc.py 加檢查 | 8.0 | 0 | 1 | 7 |
| 8 | chinese 與 keep-English 的檢查 | 6.3 | 6 | 3 | 7 |
| 9 | commit-msg hook | 6.0 | 7 | 3 | 5 |
| 10 | run record 的共用 script | 6.0 | 3 | 3 | 10 |
| 11 | template 給 | 6.0 | 1 | 1 | 3 |
| 12 | pre-commit hook | 5.3 | 3 | 3 | 9 |
| 13 | G1：重述 common rule doc 的條文改由 `SKILL-tmp.md` 只給一行 Obey，`scan_skill.py` 遇到重述就 FAIL | 5.0 | 1 | 1 | 20 |
| 14 | md-style 的檢查 | 4.0 | 2 | 3 | 9 |
| 15 | test script | 4.0 | 0 | 2 | 7 |

- 規則多的做法分數容易高，例如第 1 項有 20 條，但只犯過 5 次；第 3 項是 13 個 skill 各自的小檢查，開 sub task 時要拆開或分批。
- 犯過最多次的做法是第 2 項 `scan_skill.py` 加檢查（14 次）與第 4 項 `check_tasks.py` 加檢查（7 次）、第 9 項 commit-msg hook（7 次）。
- 使用者選了前 15 項，依改的檔合併成 10 個 sub task，見「要做的」；第 11 項的規則大多是去掉重複，併進 [[Task 158.2]]，其中 c94 移到 [[Task 158.3]]。
- 第 16 項以後的 29 項留在盤點表的表 10，之後要做再開 task。
- Step 6：16 個 sub task 做完後，盤點表照它們更新了 183 列，見盤點表的第 12 節。
  - 只靠 AI 照做的層級 3 從 149 條減成 97 條，有程式檢查的層級 2 從 145 條增成 197 條。
  - 39 列的規則已由 script 檢查、md 還留著全文，開成 [[Task 158.17]]；`check_change_tree.py` 認不出帶括號說明的根，開成 [[Task 158.19]]。
- Step 7：`AGENTS-tmp.md` 與 task、chore、spike 的 rules 先寫產生檔的 script、檢查與 hook 的規則，rule doc 只在改規則時讀；指名 `hooks.md` 的地方改成兩個 hook 跑 `hooks.py`。
  - 18 個 skill 的「Obey run-data-rules.md」拆成 step saver 一行與 Working Dir 一行；`lint_skill.py` 的規則 15 改成看 CONFIGURATION 的 **Run record**。
- Step 6 與 Step 7 之後的 3 個 sub task：
  - [[Task 158.17]]：盤點表表 12 的 34 列在 md 只留一行並指向檢查，原因搬進 rule doc 的 Cause；5 列不改，其中 3 列其實沒有 script 查。
  - [[Task 158.18]]：agent 不在 commit 前試跑 hook 的檢查，一律用 `commit_own.py`；它在 `git commit` 前再比對 staged 的路徑，不 commit 別的 session 中途 stage 的檔。
  - [[Task 158.19]]：`check_change_tree.py` 認得帶括號說明的根，asd-ste 與 compile-skill 的 8 行 ⇄ 現在會查。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 每個來源裡的每一條規則，以及它現在是否已有程式檢查，或已由 template 或 script 保證：見 [rule-inventory.md](../dashboard/rule-inventory.md)。
- ✅ 每一條規則犯過幾次：從 task 檔的日誌、commit message 與 memory 的 feedback 找。
- ✅ 可以用的檢查形式：既有的 `check_*.py`、git pre-commit hook、Claude Code 的 hook、template 與產生檔的 script。

### 收集的資料

- 盤點表在 [rule-inventory.md](../dashboard/rule-inventory.md)：
  - 五個來源共 362 條：AGENTS.md 的來源 19 條、`common/rules/` 的 7 份 rule doc 110 條、memory 的 11 份 feedback 11 條、20 個 skill 的 MUST FOLLOW 165 條、README 57 條。
  - 層級 1 有 67 條、層級 2 有 145 條、層級 3 有 149 條；方式 A 有 51 條、B 有 180 條、C 有 131 條。
  - MUST FOLLOW 只重述 common rule doc 的條目，每個 skill 合成一列，共 20 列；README 只收「When the Skill Is Changed」與改完要跑的 check。
  - 一個章節或一組同類的規定算一條；欄位是來源與行號、規則、種類、方式、層級、現有的檢查。
  - Step 3 評估了層級 3、「（部分）」與 md 超過 10 行的層級 2，共 320 條：每條加上怎麼做、後果、成本、省的 token、犯過幾次與分數。
  - 有 108 條找得到犯過的證據；分數最高的是 task 號碼（11.0，犯過 3 次），其次是 script 用 `__file__` 往上找 root（7.0）與 script 用 `tempfile`（6.0）。
  - 「發現」一節記下重複的規則、過時的 memory、md 與 script 說法不同之處，與沒有 hook 自動跑檢查；先不修。
- 初步評估：只看了 `common/rules/` 的 7 份 rule doc 的標題與條目，還不是盤點表。
  - 規則依「Python 能查到什麼」分三種，盤點表的「種類」一欄用它們：

**表 2：三種規則**

| 種類 | 例子 | Python 能做到的 | 現況 |
| --- | --- | --- | --- |
| 檔案的格式 | task-rules、chore-rules、md-style、run-data-rules、report-md-rules、skill-writing 的結構部分 | 讀檔就能判斷對錯 | task、chore、md-style 已有 `check_tasks.py`、`check_chores.py`、`reformat_md.py`；其他沒有 |
| 做事的方式 | `tools.md` 的用 `rg`、只讀需要的範圍；改 skill 前先讀 README；動內容前先問 5 個問題 | 只能用 Claude Code 的 hook（可以用 Python 寫），在呼叫工具前擋下 | 都沒有 |
| 要判斷的 | 每個 step 自己看得懂、Purpose 那句有意義、每個名詞只有一個定義 | 只能查「有沒有」，查不了「好不好」 | 由 check-skill 的 LLM 判斷 |

  - 規則留在 md 要花 token：讀過一次就留在 context，每一輪都再送一次；有 cache 比較便宜，但還是要算。
    以 4 bytes 一個 token 粗算：

**表 3：rule doc 的大小與 token**

| 檔案 | 大小 | 約幾個 token | 什麼時候讀 |
| --- | --- | --- | --- |
| `AGENTS.md` | 8.4 KB | 2,100 | 每個 session 都載入 |
| `task-rules.md` | 23 KB | 5,700 | 每次改 task |
| `md-style.md` | 14.5 KB | 3,600 | 每次寫 md |
| `run-data-rules.md` | 11.4 KB | 2,800 | 跑 skill 時 |
| `chore-rules.md` | 10.6 KB | 2,600 | 做 chore 時 |
| `skill-writing.md`、`tools.md`、`report-md-rules.md` | 14 KB | 3,500 | 偶爾 |

  - 規則改用 Python 有三種方式，盤點表的「方式」一欄用它們：

**表 4：三種方式**

| 方式 | 做法 | AI 要讀的 | 省多少 |
| --- | --- | --- | --- |
| A. 規則寫進產生檔案的 script | 例如 `new_task.py 158 "標題"` 產生合格的 task 檔、加摘要表的列、排好表 2.N | 一行用法 | 最多：不讀規則，也錯不了 |
| B. 規則寫進 rule script，md 縮成目錄 | md 只寫要什麼與跑哪個檢查；細節在 Python，錯了才印出那一條與修法 | 幾行 md；犯錯時多讀一則錯誤訊息 | 多；但每犯一次錯，要多一輪重寫 |
| C. 留在 md | 要判斷的規則：step 自己看得懂、Purpose 有意義、規則的原因 | 全文 | 不省；這類本來就少 |

  - B 的錯誤訊息要寫出修法，不能只寫 FAIL，否則 AI 會猜，反而更花 token。
  - 規則的原因（**Why**）可以寫成 Python 的註解，給改規則的人看，AI 平常不用讀。
  - 常錯的規則用 A，讓它錯不了；少錯的用 B 最划算。
  - 候選的先後，Step 3 再補上犯過幾次：

**表 5：候選的先後**

| 順序 | rule doc | 方式 | 做法 | 成本 |
| --- | --- | --- | --- | --- |
| 1 | `task-rules.md` | A + B | 產生 task 檔與摘要表的列的 script；`check_tasks.py` 已查 23 項，md 縮成幾 KB | 中；檔案最大、最常讀，檢查已經有了 |
| 2 | `run-data-rules.md` | B | 新的 `check_run_data.py`：查 run 的編號 `{yymmdd}.{N}`、Working Dir、`step_N.yaml` 與 run record 是否一致 | 低：全是格式 |
| 3 | `skill-writing.md` | B | 查結構：有沒有 README、每個 step 有沒有 Purpose、有沒有 glossary | 低；要先比對 check-skill 的 `scan_skill.py` 已經查了哪些 |
| 4 | `tools.md` | B | 用 Python 寫 Claude Code 的 PreToolUse hook：擋下 `grep`，大檔不准用 `cat` | 中；hook 只在 Claude Code 有效 |
| 5 | `report-md-rules.md` | B | 查 report 的檔名與欄位，例如 **Updated** | 低；report 在 wikiDir，不在 git |
| 6 | 先讀 README、先問 5 個問題 | C | hook 要讀 transcript 才知道做了沒有 | 高，容易誤判；建議留在文件 |
- rule doc 現在何時被讀：

**表 6：rule doc 現在何時被讀**

| rule doc | 什麼時候讀 | 依據 |
| --- | --- | --- |
| `task-rules.md` | 每次新增或修改 task | AGENTS.md：「To add or change a task, follow task-rules.md」 |
| `chore-rules.md` | 每次新增、修改或執行 chore | AGENTS.md 的 Chores 一節 |
| `md-style.md` | 每次寫或改 md | AGENTS.md：「When you write or change a Markdown file … follow md-style.md」 |
| `run-data-rules.md`、`report-md-rules.md` | 每次跑 skill | 各 skill 的 MUST FOLLOW 的「Obey run-data-rules.md」 |
| `skill-writing.md` | 改 skill 時 | AGENTS.md 的 Skills 一節 |

  - 只有 `skill-writing.md` 是改 skill 時才讀；其他的在日常工作就讀。

### 要問使用者的問題

- ✅ 後果與成本怎麼分級：例如高、中、低三級各代表什麼。
- ✅ 不能移到第 1 或第 2 層的規則怎麼辦：留在文件、改寫得更短，或刪掉。
- ✅ 選哪幾條先實作，每條一個 sub task 或幾條合成一個；排出優先順序之後，在 Step 5 問。
- ✅ 搬進 Python 的規則，它的 rule doc 要不要有 `-tw.md` 中文版：現在的 rule doc 都有 twin。
- ✅ 怎麼讓 rule doc 與 rule script 保持一致：同一條規則寫在兩處，只改一處就對不上，check-skill 照 rule doc 判斷的結果會與 script 不同。
  可選的做法：
  - 每條規則一個編號，rule script 印出的編號與 rule doc 的標題一一對上。
  - 每條規則的對錯例子寫進 rule doc，跑 rule script 驗證。
  - 由 rule script 產生 rule doc。
  - 改一份時同一次改另一份，像 twin 那樣寫成規則。
- ✅ 只在 Claude Code 有效的 hook，例如 `tools.md` 的 PreToolUse hook，算不算移到第 2 層：其他 agent 不會被擋。

### 使用者的回答

- 規則的來源：各 skill 的 README.md、AGENTS.md（含 AGENTS-tmp.md 與 AGENTS.shared.md）、`common/rules/` 的 rule doc、各 skill 的 SKILL.md 的 MUST FOLLOW、memory 裡的 feedback。
- 每一條要評估：能不能移到倒金字塔的第 1 或第 2 層、怎麼做、實作成本、犯過幾次。
- 終點：交出盤點表與優先順序；要實作的另開 sub task。
- 優先順序：(犯錯次數 × 後果 + 省的 token) ÷ 實作成本（2026-11-26 加入省的 token）。
- 檢查的形式不限，每一條寫最適合的。
- 盤點的結果寫在本檔的「收集的資料」與「結論」，用表格。
- 能放進 Python 的規則就放進 Python（表 4 的 A 或 B），md 只留要判斷的規則與指向 script 的一行。
- 搬進 Python 的規則，文件分成兩種讀法：
  - AI 跑 script 時不讀文件：沒錯就什麼都不讀，有錯只讀錯誤訊息；平常讀的 md 只留一行完整的指令。
  - 錯誤訊息寫出違反哪一條、在哪一行、怎麼改。
  - 每條規則的內容、原因（**Why**）與例外，另寫一份 md 當 rule doc，給人或 AI 看。
  - AI 只在改 skill 或 rule 時讀這份 rule doc；呼叫 check-skill 時也讀，check-skill 照它判斷每一條，A、B 的規則也一樣。
- 分級，用在優先順序的公式：

**表 7：後果、成本與省的 token 的分級**

| 級 | 後果 | 實作成本 | 省的 token |
| --- | --- | --- | --- |
| 0 | — | — | 不省 |
| 1 | 只是不好看：格式或措辭不一致 | 在既有的 `check_*.py` 或 `scan_skill.py` 加一項檢查，或補一個參數 | 不到 200 個 |
| 2 | 要重做：錯了要重做，或讓後面的 run 失敗 | 寫一個新的 script 或 template | 200 到 1,000 個 |
| 3 | 壞掉別的東西：弄壞資料、發布或別人的檔，例如 commit 到 `main`、改到原檔 | 要改好幾個 skill、加 hook，或改工作方式 | 超過 1,000 個 |

- 省的 token 以那一段 md 的大小粗算。
- 方式 C 的規則留在 md；重複的只留一處，改寫得更短；從 template 照抄的條文改由 template 給。
- 只在 Claude Code 有效的 hook 算第 2 層，但優先用 git 的 commit-msg 或 pre-commit hook：commit 的規則每個 agent 都會被擋；只有 tool 類的規則，例如擋 `grep`、`cat`，才用 Claude Code 的 hook。
- rule doc 有 `-tw.md` 中文版，跟現在的 rule doc 一樣，用 chinese skill 改。
- rule doc 與 rule script 保持一致：
  - 每條規則一個編號，script 印出的編號與 rule doc 的標題一一對上，由一個檢查確認。
  - 每條規則的對錯例子寫進 rule doc，跑 rule script 驗證。
- Step 3 數「犯過幾次」，從 task 檔的日誌、commit message 與 memory 的 feedback 找；每份 feedback 至少算一次；不讀 session 的 transcript。
- Step 5：
  - 優先順序的前 15 項都要做。
  - 依改的檔合併成 10 個 sub task，同一個檔只在一個 sub task 裡改；第 10 項與第 14 項改的檔不同，各自一個。
  - sub task 照分數的順序，Depends on 只寫真正的依賴：[[Task 158.5]] 等 [[Task 158.1]]。
  - 第 16 項以後的 29 項留在盤點表，結論寫一句。
  - Task 158 保持進行中，等 sub task 做完。
- rule doc 平常不讀：
  - AI 平常不讀 rule doc，只在改規則、改 skill 或跑 check-skill 時讀；格式類的規則交給 script 檢查，寫錯時由錯誤訊息說出怎麼改。
  - 2026-11-29 更正：[[Task 158.13]] 查到 check-skill 不讀 rule doc，18 份 rule doc 的開頭與 glossary 都改成只在改規則或 script 時才讀。
  - 原本有 rule doc 的規則，例如 task-rules、chore-rules、md-style，把原本的檔案本身改成 rule doc，不另開一份。
  - 只有 script、沒有 rule doc 的規則，例如 `depends_on.py`，rule doc 放在 script 旁邊，例如 `scripts/depends_on.md` 與 `depends_on-tw.md`。
  - 要做到這樣，AGENTS.md 與各 skill 的 MUST FOLLOW 要改說法，見 Step 7。
- Step 6 的做法：
  - 只更新 sub task 處理過的列，照 sub task 的決定，再對一下現在的 script。
  - md 還沒縮成一行的列，列進盤點表，另開 sub task 縮。
  - 行號保留 2026-11-27 的，表頭註明；加一張「之前 → 之後」的表；做掉的列「怎麼做」寫「已由 Task 158.N 做」，其他評估欄留著。
  - 每個 sub task 一個 subagent，並行核對。
- Step 7 的做法：
  - `AGENTS-tmp.md` 的 md-style 一段改成一行一句、hook 的規則 14 在 commit 時查，改規則時才讀 md-style.md。
  - task、chore 與 spike 三段先寫產生檔的 script 與檢查，再寫「follow」那份 rules，給檢查沒查的規則。
  - 各 skill 的「Obey run-data-rules.md」拆成兩半：step saver 寫 Run Number、step file 與 run record，指向 `save_step.md`；Working Dir 與寫在哪裡仍 Obey run-data-rules.md。
  - 沒有 Working Dir 的 skill 只留 step saver 那一行，拿掉 Obey。
  - `lint_skill.py` 的規則 15 改成看 CONFIGURATION 有沒有 Run record。
  - 指名 `hooks.md` 的地方改成 `pre-commit` 與 `commit-msg` hook，它們跑 `hooks.py`；spike-rules.md 也一起改。
  - 兩個 commit：AGENTS-tmp 與 rules 一個，SKILL pair 與 lint 一個；結案的 commit 帶 CHANGES.md。

## 4. 要做的

- ✅ Step 1 - 逐一讀五個來源，把每一條規則列進「收集的資料」的盤點表：來源與行號、規則、種類、方式、現在的層級。
- ✅ Step 2 - 問完「要問使用者的問題」的每一題；「選哪幾條先實作」留到 Step 5。
- ✅ Step 3 - 第 3 層的每一條，評估能不能移到第 1 或第 2 層、怎麼做、成本、省多少 token，並從日誌、commit 與 memory 數出犯過幾次。
- ✅ Step 4 - 依「(犯錯次數 × 後果 + 省的 token) ÷ 實作成本」排出優先順序，寫進「結論」。
- ✅ Step 5 - 使用者選出要實作的規則，開 sub task。
- ✅ Step 6 - sub task 都完成後，更新盤點表的層級與方式，確認做了的規則在 md 只剩一行。
- ✅ Step 7 - 照 [[Task 158.13]] 的表，改 `AGENTS-tmp.md` 的「follow task-rules.md」「follow md-style.md」等句子，改成改完跑檢查、改規則時才讀 rule doc；各 skill 的 MUST FOLLOW 的「Obey run-data-rules.md」等 [[Task 158.9]] 做好後改成用 script 寫；改 template 會影響 Forge，加 CHANGES.md 的 entry。
  - [[Task 158.9]] 已完成：19 個 skill 都跑 step saver，`lint_skill.py` 的 rule 15 查它；[[Task 158.13]] 也已完成，它的表 1 與表 2 是這一步的依據。
  - 指名 rule doc 的地方改成指名 rule script：`AGENTS-tmp.md` L109 的 `hooks/hooks.md`，與 task-rules.md、chore-rules.md、spike-rules.md 和它們的 twin 裡連到 `hooks.md` 的句子，改成「`pre-commit` 與 `commit-msg` hook，它們跑 `hooks.py`」，rule 編號照留；`hooks.md` 自己寫著只在改規則時讀。
    其他指名 rule doc 的連結，照 [[Task 158.13]] 的表 1 一併找出來改；它的 `hooks.py` 那一列沒有列 spike-rules.md。

sub task：

- [[Task 158.1]] ✅ check_change_tree.py 比對 README 的相依樹
- [[Task 158.2]] ✅ scan_skill.py 加檢查，去掉重述與重複的規則
- [[Task 158.3]] ✅ 各 skill 的 Step 0 script 擋錯的輸入
- [[Task 158.4]] ✅ check_tasks.py 加檢查
- [[Task 158.5]] ✅ run_skill_checks.py 一次跑完 README 的檢查，手動測試改成 test script
- [[Task 158.6]] ✅ git hook：commit 的開頭、只 commit 自己的 hunk 與 pre-commit 檢查
- [[Task 158.7]] ✅ check_rsdc.py 加檢查
- [[Task 158.8]] ✅ chinese 與 keep-English 的檢查
- [[Task 158.9]] ✅ run record 的共用 script
- [[Task 158.10]] ✅ md-style 的檢查
- [[Task 158.11]] ✅ 把譯成中文的 rule doc 改成英文
- [[Task 158.12]] ✅ 縮短 task-rules.md：程式已擋的規則只留在 rule doc
- [[Task 158.13]] ✅ 整理 rule script 與 rule doc 的呼叫時機
- [[Task 158.14]] ✅ check_rsdc.py 現有的檢查加上編號，寫進 rule doc 與 test
- [[Task 158.15]] ✅ hook 擋下沒有 chinese run record 的 twin 變更
- [[Task 158.16]] ✅ imp-app 的 lifecycle record 與 {K} 編號由 script 寫
- [[Task 158.17]] ✅ 縮短 md：script 已做的規則只留一行
- [[Task 158.18]] ✅ commit 前不 commit 就跑 hook 的檢查
- [[Task 158.19]] ✅ check_change_tree.py 認得帶括號說明的根

## 5. 驗證

- 盤點表涵蓋五個來源，每一條規則都有來源與行號、種類、方式，以及現在的層級。
  - 結果：通過；362 條，表 2 到表 9 每一列都有這幾欄，`run-data-rules.md` 的範圍說明那一列沒有層級。
- 第 3 層的每一條都有評估：能不能移、怎麼做、成本、省多少 token、犯過幾次。
  - 結果：通過；Step 3 評估了 320 條，含層級 3、「（部分）」與 md 超過 10 行的層級 2。
- 「結論」有優先順序，以及使用者選的規則與開出的 sub task。
  - 結果：通過；表 1 是前 15 項，開成 [[Task 158.1]] 到 [[Task 158.19]]。
- 盤點表裡做過的列，層級與現有的檢查都是現況，而且對過現在的 script。
  - 結果：通過；10 個 subagent 對 189 列，對到 183 列，舊值與盤點表一致，抽查 3 個說法與 code 相符。
- `AGENTS-tmp.md`、三份 rules 與 18 個 skill 的新寫法通過檢查。
  - 結果：通過；`lint_skill.py --all` 0 FAIL，18 個 skill 的 `run_skill_checks.py` 0 failure，改過的英文檔 `check_ste.py --ste` PASS，中文版 `check_parity.py` 與 `diff_md.py --verify` 0 failure。

## 6. 知識

—

## 7. 日誌

### 2026-11-20

#### 當天摘要

- 提出
  - 讀了 Lauren Tan 的演講整理，對照 SkillsGestalt 的規則與檢查，發現仍有不少規則只寫在文件裡。
  - 開 task 前分兩輪問了使用者 6 個問題，決定見「規劃」的「使用者的回答」。

#### 當天成果

- 狀態：尚未開始——範圍、評估項目與終點已定，還沒開始盤點。
- 「規劃」記下規則的五個來源、每一條的評估項目、優先順序的算法與終點。

### 2026-11-26

#### 當天摘要

- 評估用 Python 寫規則
  - 只看了 `common/rules/` 的 7 份 rule doc，評估寫進「收集的資料」。
  - 規則分成三種：檔案的格式、做事的方式、要判斷的；Step 1 的盤點表加「種類」一欄。
  - 問題加一題：只在 Claude Code 有效的 hook 算不算第 2 層。
- Step 2 與驗證對上規劃
  - Step 2 改成問完每一題；「選哪幾條先實作」留到 Step 5。
  - 驗證的盤點表一項加上「種類」。
- 規則改用 Python，省 token
  - 使用者指出規則留在 md 要花 token；rule doc 的大小與 token 寫進表 3。
  - 三種方式寫進表 4；盤點表加「方式」一欄，評估加「省多少 token」。
  - 使用者的回答改成能放進 Python 的就放進 Python；優先順序的算法加入省的 token；表 5 的候選 task-rules 排第一。
- 搬進 Python 的規則的文件
  - AI 跑 script 時不讀文件，只讀錯誤訊息；錯誤訊息要寫出哪一條、哪一行、怎麼改。
  - 規則的內容、原因與例外另寫一份 md 當 rule doc；AI 只在改 skill 或 rule 時讀，呼叫 check-skill 時也讀。
  - 問題加兩題：rule doc 要不要有中文版；rule doc 與 rule script 怎麼保持一致。

#### 當天成果

- 狀態：尚未開始——範圍、評估項目與終點已定，還沒開始盤點。
- 使用者的回答：能放進 Python 的規則就放進 Python，md 只留要判斷的規則與指向 script 的一行；文件分成 AI 跑 script 時讀的錯誤訊息，與改規則時讀的 rule doc。
- 「收集的資料」有表 2 到表 5；「要問使用者的問題」有 6 題，Step 2 問其中 5 題。

### 2026-11-27

#### 當天摘要

- Goal 加上已有檢查的規則
  - Goal 改成列兩種規則：沒有程式檢查的，與已有檢查、但 md 還很長的，例如 task-rules。
  - 標題改成「盤點規則，評估改成 deterministic check 與省 token」；摘要表與 [[Task 164]] 的 Related 跟著改。
- 盤點表的前三個來源
  - 兩個 subagent 平行讀 AGENTS.md 的來源、`common/rules/` 與 memory。
  - 盤點表放在 [rule-inventory.md](../dashboard/rule-inventory.md)，加「現有的檢查」一欄；Status 改成進行中。
- MUST FOLLOW 與 README
  - 三個 subagent 平行讀 20 個 skill；盤點表加表 8 MUST FOLLOW 165 條、表 9 README 57 條。
  - 五個來源收齊，共 362 條，Step 1 完成；新的發現記在盤點表。
- 問完 Step 2 的問題
  - 分兩輪問了 8 題；後果、成本與省的 token 都分級，寫成表 7。
  - 方式 C 的規則留在 md 並去掉重複；hook 優先用 git hook；rule doc 有中文版，用規則編號與對錯例子和 script 保持一致。
- Step 3 的評估
  - 4 個 subagent 平行評估 320 條，結果由 script 併進盤點表。
  - 108 條找得到犯過的證據；分數最高的是 task 號碼、script 用 `__file__` 往上找 root、script 用 `tempfile`。
- Step 4 的優先順序
  - 表 9 的「依相依樹一起改」統一成方式 B。
  - 評估過的規則合併成 44 項，完整的順序是盤點表的表 10；結論寫前 15 項，成為本檔的表 1。
- Step 5 開出 sub task
  - 前 15 項依改的檔合併成 10 個 sub task：[[Task 158.1]] 到 [[Task 158.10]]；第 11 項併進 [[Task 158.2]]。
  - 加 Step 6：sub task 都完成後更新盤點表。
- 收到 [[Task 173]] 的兩點
  - imp-app 的 ownership check 之後可以改由 script 找，例如放進 `resolve_session.py`。
  - lifecycle record 的 `history` 之後可以改由 script 追加。
- rule doc 平常不讀
  - 查了 rule doc 現在何時被讀，寫成表 6；使用者的回答加一條：rule doc 平常不讀，只有 script 的規則，rule doc 放在 script 旁邊。
  - 加 Step 7：改 `AGENTS-tmp.md` 與各 skill 的 MUST FOLLOW 讀 rule doc 的說法。
- 開出 [[Task 158.11]]
  - 把譯成中文的 rule doc 與英文的 "rule file" 改成 rule doc，同一天做完。
- 改格式
  - 拿掉 `3. 規劃` 的 14 個 date stamp，意思沒有改（[[Task 158.4]]）。

#### 當天成果

- 狀態：進行中——優先順序的前 15 項開成 10 個 sub task，都還沒開始；等它們做完再更新盤點表。
- 盤點表 [rule-inventory.md](../dashboard/rule-inventory.md) 有五個來源的 362 條規則，評估了 320 條，合併成 44 項並排出順序。
- Step 1 到 Step 5 完成；開出 [[Task 158.1]] 到 [[Task 158.11]]。

### 2026-11-28

#### 當天摘要

- 開出 [[Task 158.13]]
  - 沒有東西呼叫 `run_tests.py`，開出 [[Task 158.13]] 整理 rule script 與 rule doc 的呼叫時機；Step 7 照它的表改 `AGENTS-tmp.md`。
- [[Task 158.5]]、[[Task 158.2]] 與 [[Task 158.7]] 完成
  - `run_skill_checks.py`、`run_tests.py`、`lint_skill.py` 與 `check_rsdc.py` 的規則做好；rule doc 的縮短交給 [[Task 158.12]]，`check_rsdc.py` 的編號開成 [[Task 158.14]]。
- [[Task 169]] 改了 run record
  - 盤點表 [rule-inventory.md](../dashboard/rule-inventory.md) 的 L174 與 L175 過時，照計畫留到 Step 6 再改；Related 加上 [[Task 169]]。
- [[Task 158.9]] 與 [[Task 158.15]] 完成
  - step saver 搬到 `common/scripts/`，19 個 skill 都用它；gen-skill 一列開成 [[Task 158.15]] 並完成，imp-app 兩列開成 [[Task 158.16]]。

#### 當天成果

- 狀態：進行中——16 個 sub task，完成的有 158.1、158.2、158.3、158.4、158.5、158.6、158.9、158.11 與 158.15；等它們做完再更新盤點表。
- sub task 清單每天照現況改；完成的 sub task 見上面的摘要。
- commit：`7f433288`、`713fc53c`、`a72e06b3`、`b17a7f0b`、`8bd3a6cd`、`d4da62a5`、`da6d42a2`、`f82daf8d`、`197e3b35` 與 `caa80f21`，由各 sub task 寫進本檔，只在本機的 repository。

### 2026-11-29

#### 當天摘要

- 跟上現況
  - sub task 清單照現況改：[[Task 158.3]] 與 [[Task 158.8]] 標成 ✅，Status 的完成數照清單改。
- 9 個 sub task 完成
  - [[Task 158.8]]、[[Task 158.10]]、[[Task 158.12]]、[[Task 158.13]]、[[Task 158.14]] 與 [[Task 158.16]] 在 Step 6 之前完成。
  - [[Task 158.17]]、[[Task 158.18]] 與 [[Task 158.19]] 由 Step 6 與 Spike 261129.1 開出，當天做完。
- Step 6：盤點表照 sub task 更新
  - 10 個 subagent 核對 189 列，改了 183 列；層級 3 從 149 條減成 97 條，層級 2 從 145 條增成 197 條。
  - md 沒縮的 39 列開成 [[Task 158.17]]，`check_change_tree.py` 的缺口開成 [[Task 158.19]]。
- Step 7：AGENTS-tmp、rules 與各 skill 改說法
  - 先寫產生檔的 script、檢查與 hook 的規則，rule doc 改規則時才讀；指名 `hooks.md` 改成兩個 hook 跑 `hooks.py`。
  - 18 個 skill 的「Obey run-data-rules.md」拆成 step saver 與 Working Dir 兩行；`lint_skill.py` 的規則 15 看 CONFIGURATION 的 **Run record**。
  - Spike 261129.1 試出 AGENTS 答不出 commit 前怎麼跑檢查，開成 [[Task 158.18]]。
- 結案
  - 「結論」與「驗證」跟上 Step 6、Step 7 與最後 3 個 sub task；使用者決定結案。

#### 當天成果

- 狀態：完成——362 條規則盤點完，前 15 項做法開成 19 個 sub task 都做完；只靠 AI 照做的層級 3 從 149 條減成 97 條，AGENTS 與各 skill 改成先寫檢查、rule doc 改規則時才讀。
- commit：`c0f7e128`、`ea07564a`、`b6840eed`、`b3261606`、`e5db0387`（Step 6）、`c14d2643` 與 `7a34b265`（Step 7）、`25620a00`、`34e27542`，以及本次結案；各 sub task 的 commit 寫在它們自己的檔。
- 盤點表 [rule-inventory.md](../dashboard/rule-inventory.md) 的第 12 節：表 11 是前後的層級與方式，表 12 是 39 列 md 的結果。
