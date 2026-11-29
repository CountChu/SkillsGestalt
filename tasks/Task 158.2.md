# Task 158.2 - scan_skill.py 加檢查，去掉重述與重複的規則

**Status**：
- 完成——check-skill 的 `lint_skill.py` 用 14 條規則直接給 FAIL 或 WARN，`run_skill_checks.py` 的規則 7 與 hook 的規則 12 跑它；8 份 SKILL.md 不再重述 run-data-rules.md；「改 skill 之前先讀 README」只留在 AGENTS-tmp.md；run 的行為留在 md，rule doc 的縮短交給 [[Task 158.12]]。

**Goal**：
- 把 `scan_skill.py` 交給 agent 判斷的幾項改成直接 FAIL 或 WARN；重述 common rule doc 的條文改由 `SKILL-tmp.md` 只給一行 Obey，重複的規則與 memory 只留一份。
  - 每條規則的 md 縮成一行指向檢查；檢查擋下錯時，錯誤訊息寫出違反哪一條、在哪一行、怎麼改。

**Raised**：
- 2026-11-27，[[Task 158]] 盤點規則並排出優先順序之後，使用者選了這一項。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 56]] - 建立 md 巡檢的 chore：md-style 與重複的規則 | 重複的規則用同一個報錯原則：本 task 查 `SKILL.md` 與 README，[[Task 56]] 的巡檢查其他 md。 |
| [[Task 158.5]] - run_skill_checks.py 一次跑完 README 的檢查，手動測試改成 test script | rule doc、test script 與 `run_skill_checks.py` 的寫法；hook 的規則 12 在 commit 時跑 check-skill 的 test。 |
| [[Task 158.13]] - 整理 rule script 與 rule doc 的呼叫時機 | 本 task 新的 `scan_skill.md` 會列進它的呼叫時機表。 |

## 1. 背景

- 這一項的規則與評估來自 [rule-inventory.md](../dashboard/rule-inventory.md) 的表 10；[[Task 158]] 的結論寫了怎麼排序。
- 共 47 條規則，找得到的犯錯共 16 次；G1 的 20 列是同一組，只算一次：

**表 1：要處理的規則**

| 規則在哪裡 | 規則 | 怎麼做 | 犯過幾次 |
| --- | --- | --- | --- |
| `run-data-rules.md` L31–45 | 一個 Working Dir（Temp Dir 或 Checkpoint Dir），在 CONFIGURATION 選定，之後叫 Working Dir | 在 scan_skill.py 加一項：CONFIGURATION 沒有恰好一個 Working Dir 宣告就 FAIL（不靠 agent 判斷） | 0 |
| `run-data-rules.md` L58–73 | 暫存檔放 Working Dir，檔名說明用途、不帶 skill 名；script 不用 `tempfile`／`os.tmpdir()` | 在 scan_skill.py 把 tempfile／mkdtemp／/tmp 由 facts 改成直接 FAIL（check-skill 5.7） | 2 |
| `run-data-rules.md` L74–78 | script 從目前目錄往上找 workspace root，不用自己的檔案位置找 | 在 scan_skill.py 加一項：script 用 __file__／__dirname 往上找 root 就 FAIL，共用的 find_root() 放 common/scripts | 3 |
| `run-data-rules.md` L79–81 | 不在 run 裡的 script 用 `temp\<script>-…\` 並在結束前刪掉 | 在 scan_skill.py 加一項：不在 run 裡的 script 寫 temp\ 時要有對應的刪除（try/finally）；其餘留在 md | 0 |
| `run-data-rules.md` L164–172 | MD report 放在 `reportDir`（預設是 workspace 根目錄的 `report\`）裡它的 skill 資料夾，git 保存；`Run record` 欄位給路徑（[[Task 165.2]] 改過，原本放在 vault 裡） | scan_skill.py 已查 `reportDir` 有沒有解析（resolves_reportdir）；再加查寫死的 report 路徑就 FAIL；report 不在 vault 裡了，不需要 obsidian_link.py | 1 |
| `run-data-rules.md` L173–189 | 不用 agent scratchpad、系統暫存目錄、workspace root、原始檔旁邊（不需讀 workspace 的測試例外） | 在 scan_skill.py 加一項：路徑含 scratchpad／系統暫存目錄／workspace root 直接寫檔就 FAIL | 1 |
| `skill-writing.md` L16–19 | 改 skill 之前讀 README，同一個 run 做完一起要改的檔和 checks | 刪掉這份重複，只留 AGENTS-tmp.md L74–77 一份；留下的那一份，「一起改」的部分指向 `check_change_tree.py` 與 hook 的規則 4，「跑 checks」的部分指向 `run_skill_checks.py` | 0 |
| `skill-writing.md` L20–25 | 每個 skill 有從 `README-tmp.md` 寫的 README；`SKILL.md` 不連到它；`SKILL.md` 有 twin 時 README 也有 twin | 缺 README 已由 `run_skill_checks.py` 的規則 1 報 FAIL（[[Task 158.5]]）；在 scan_skill.py 的 readme_shape 只加 FAIL：SKILL.md 連到 README、有 SKILL twin 而無 README twin | 1 |
| `skill-writing.md` L34–37 | 每一步自足，不往後引用（forward reference） | scan_skill.py 的 forward_references 由 facts 改成 FAIL | 0 |
| `skill-writing.md` L45–47 | skill 跑的程式不用 LLM | 在 scan_skill.py 加一項：skill 的 script import anthropic／openai 等 LLM 套件就 FAIL | 0 |
| `skill-writing.md` L53–56 | step 寫動作，不寫單一 agent 才有的 tool 名稱 | 在 scan_skill.py 加一份 agent 專屬 tool 名稱清單（vscode_askQuestions、AskUserQuestion…），step 出現就 FAIL | 2 |
| `report-md-rules.md` L63–86 | 不經 PowerShell 雙引號字串；用 single-quoted here-string、UTF-8 無 BOM；寫完讀 bytes 確認 | 刪掉大部分：report 一律由 write_report_header.py 與檔案編輯 tool 寫，不經 PowerShell；在 scan_skill.py 抓 step 裡的 PowerShell 字串寫檔 | 3 |
| `memory: read-skill-readme-before-changing.md` | 改 skill 的任何檔之前先讀 README，做完 ⇄ 一起要改的檔並跑 checks | 刪掉這份 memory，只留 AGENTS-tmp.md L74–77 一份；留下的那一份，「一起改」的部分指向 `check_change_tree.py` 與 hook 的規則 4，「跑 checks」的部分指向 `run_skill_checks.py` | 1 |
| `asd-ste/SKILL.md` L138–140、L172–174 | 不寫 MD report，只寫 run record；commit、TW twin、取代只在使用者同意後做，commit 只放 draft，Step 7 不 commit | 在 scan_skill.py 加一項：asd-ste 的 commit step 前要有使用者同意的 gate；git pre-commit hook 擋只含非 draft 檔的 commit | 0 |
| `asd-ste/SKILL.md` L141、L143–145、L149、L153–154 | 重述 run-data-rules.md：Obey 行，加上 begin 時間取自系統時鐘、不估算時間，最後一步寫 `result: completed`，停下時寫 `result: stopped` 與 `stopped_at`，不刪 Working Dir 的檔案 | 由 SKILL-tmp.md 只給一行「Obey run-data-rules.md」，在 scan_skill.py 加一項：MUST FOLLOW 重述 rule doc 內容就 FAIL；result、stopped_at、begin 時間交給 save_step.py 寫 | 1 |
| `asd-ste/SKILL.md` L142–145 | step file 與 run record 只能用 `save_step.py` 寫，不能手寫；Step 7 用 `--last` | save_step.py 寫入時加簽章欄，check-skill 的 scan_skill.py 驗 step file 沒有簽章就 FAIL | 0 |
| `ask-note/SKILL.md` L74–75 | 重述 run-data-rules.md：Obey 行，加上 Step 4 之前停下的 run 寫 `result: stopped` 與 `stopped_at` | 見 G1 | 1 |
| `c4/SKILL.md` L87 | 重述 run-data-rules.md：只有 Obey 行 | 見 G1 | 1 |
| `check-md-deps/SKILL.md` L67–68 | 不寫 MD report 也不寫 step file；除了 run record，只在 Step 3 改 target file，TW twin 只透過 `chinese` skill 改 | 在 scan_skill.py 加一項：check-md-deps 只有 Step 3 能寫 target file；twin 走 chinese 留在 md | 0 |
| `check-md-deps/SKILL.md` L73 | 重述 run-data-rules.md：只有 Obey 行 | 見 G1 | 1 |
| `check-rsdc/SKILL.md` L126–129 | 不寫 MD report 也不寫 step file；只在 Working Dir 寫 checker output、entries file、review page，並寫 run record，Step 5 才寫 RSDC 與它的 twin | 在 scan_skill.py 加一項：check-rsdc 寫出的檔案只能是列出的那幾個（比對 README Dataflow） | 0 |
| `check-rsdc/SKILL.md` L130–131 | 重述 run-data-rules.md：Obey 行，加上 Step 4 結束前停下的 run 寫 `result: stopped` 與 `stopped_at` | 見 G1 | 1 |
| `check-skill/SKILL.md` L119 | 重述 run-data-rules.md：只有 Obey 行 | 見 G1 | 1 |
| `check-wiki-doc/SKILL.md` L40–41 | 重述 run-data-rules.md：Obey 行，加上 Step 4 之前停下的 run 寫 `result: stopped` 與 `stopped_at` | 見 G1 | 1 |
| `chinese/SKILL.md` L81、L101 | 重述 run-data-rules.md、tw-keep-english.md（reference）：只連結，Run Number、run record 與 keep-English 規則都在該檔 | 見 G1 | 1 |
| `chinese/SKILL.md` L78–80 | 不產 MD report 與 step file；只寫 twin、run record、keep-English list（只加詞），以及 Step 4 的 commit | 在 scan_skill.py 加一項：chinese 只寫 twin、run record、keep-English list；commit 規則見 c55 | 0 |
| `clean-checkpoints/SKILL.md` L68 | 重述 run-data-rules.md：只連結（Run Number、step file、run record、Working Dir） | 見 G1 | 1 |
| `clean-checkpoints/SKILL.md` L79–82 | 不永久刪除，不移除 user 沒確認的項目；只有 Step 3 的 script 能移到資源回收筒；Step 0–2 不改 `checkpoints\` | Step 3 script 已只用回收筒；scan_skill.py 加一項：Step 0–2 不寫 checkpoints\ | 0 |
| `compile-skill/SKILL.md` L84–85 | 重述 run-data-rules.md：Run Number、run record、無 Working Dir、`result: stopped` 與 `stopped_at` | 見 G1 | 1 |
| `compile-skill/SKILL.md` L86–88 | 所有程式由 SKILL.md 跑；compile SOP 不提任何程式，也不提本 skill | 在 scan_skill.py 加一項：compile SOP 提到程式或本 skill 名稱就 FAIL | 0 |
| `gen-imp-app/SKILL.md` L169–175 | owner skill 不重述元素清單，不寫架構與 UI 細節，只指向 design pair 與 wireframe pair | 在 scan_skill.py 加一項：owner skill 含元素清單或 UI 細節就 FAIL [[Task 163]] 已把 gen-imp-app 搬到 `skill-groups/archived/`，這一列不用做。 | 0 |
| `gen-imp-app/SKILL.md` L199–203 | 重述 report-md-rules.md 與 run-data-rules.md：一個 Run Number、MD report、Working Dir、run record；probe 放在 Working Dir | 見 G1 [[Task 163]] 已把 gen-imp-app 搬到 `skill-groups/archived/`，這一列不用做。 | 1 |
| `gen-rsdc-app/SKILL.md` L115、L137 | 重述 run-data-rules.md：只連結（step file、run record、Working Dir、handoff file） | 見 G1 | 1 |
| `gen-rsdc-app/SKILL.md` L133–135 | SKILL.md、design template、tools 都不 hardcode app 名稱、app dir、port、title、endpoint | 在 scan_skill.py 加一項：SKILL.md、template、tools 含 registry 裡的 app 名稱、port 就 FAIL | 0 |
| `gen-rsdc-skill/SKILL.md` L127–128 | 重述 report-md-rules.md、run-data-rules.md：只連結 | 見 G1 | 1 |
| `gen-rsdc-skill/SKILL.md` L122–124、L141–143 | 只寫 RSDC、Skill Source、Skill README 與 C4 model 的 Step 6 改名，不寫繁體中文，twin 留 stale 並在 report 說明；不改 target skill 程式的行為 | 在 scan_skill.py 加一項：gen-rsdc-skill 寫出的檔只能是列出的四類；twin 狀態寫進 report | 0 |
| `gen-rsdc-skill/SKILL.md` L153–157 | skill 與系統之間只用命令列（不 import）；RSDC 沒有 Directory Structure 段 | 在 scan_skill.py 加一項：skill 程式 import 系統模組就 FAIL；check_rsdc.py 查無 Directory Structure 段 | 0 |
| `gen-skill/SKILL.md` L75–76 | 重述 run-data-rules.md：Run Number、run record、Working Dir、`result: stopped` 與 `stopped_at` | 見 G1 | 1 |
| `gen-skill/SKILL.md` L87–89 | 新 skill 的 SKILL.md 與 README.md 去掉 template 的 STE 標記（header quote 的兩行與 header note） | gen-skill 的產生 script 去掉 STE 標記（Task 64 已做），scan_skill.py 加一項：新 skill 留有標記就 FAIL | 1 |
| `imp-app/SKILL.md` L266–280 | 重述 SKILL-tmp.md、report-md-rules.md、run-data-rules.md、RSDC-Standard.md、playwright-cli：一次跑一個 step、`run step N`、one writer step、重跑會清掉資料，以及各 rule doc 的 Obey 行（只放 link） | 見 G1 | 1 |
| `imp-home/SKILL.md` L173–176、L178–182 | 重述 SKILL-tmp.md、report-md-rules.md、run-data-rules.md：一次跑一個 step、`run step N`（和 `run` command 是兩回事）、Obey 行、gate 拒絕時停在 `step_0` | 見 G1 | 1 |
| `reformat-md/SKILL.md` L51–54、L58 | 重述 SKILL-tmp.md 與 run-data-rules.md：一次跑一個 step、`run step N`、Obey run-data-rules（只放 link） | 見 G1 | 1 |
| `reformat-md/SKILL.md` L55–57 | 不改使用者指定的 MD 檔與它的 twin，只寫 `#v1` copy、step file 與 run record | reformat_md.py 只寫 `#v1` copy；scan_skill.py 加一項：不改輸入檔與 twin | 0 |
| `write-note/SKILL.md` L38–41、L51、L56 | 重述 SKILL-tmp.md 與 run-data-rules.md：一次跑一個 step、沒有 `run step N`、沒有 MD report 也沒有 step file、Obey run-data-rules、停下時寫 `result: stopped` 與 `stopped_at` | 見 G1 | 1 |
| `write-note-new-files/SKILL.md` L46–49、L59、L64 | 重述 SKILL-tmp.md 與 run-data-rules.md：一次跑一個 step、沒有 `run step N`、沒有 MD report 也沒有 step file、Obey run-data-rules、`result: stopped`／`stopped_at` | 見 G1 | 1 |
| `write-note-new-files/SKILL.md` L50–51 | 只讀 `data.json`、只改目標 daily note；不改 `data.json`，不呼叫 ADO write API | 在 scan_skill.py 加一項：write-note-new-files 只寫 daily note；data.json 的 hash 前後比對 | 0 |
| `write-topic/SKILL.md` L45–46、L53 | 重述 SKILL-tmp.md 與 run-data-rules.md：一次跑一個 step、沒有 `run step N`、Obey run-data-rules（只放 link） | 見 G1 | 1 |

- 「怎麼做」是 [[Task 158]] Step 3 的評估，動手前要再確認。

## 2. 結論

- 做到的：
  - 判斷放進一支新的 rule script [lint_skill.py](../skill-groups/common/skills/check-skill/scripts/lint_skill.py)，`scan_skill.py` 照舊只收 facts；[lint_skill.md](../skill-groups/common/skills/check-skill/scripts/lint_skill.md) 與 twin 給 14 條規則，表 3 是 Step 2 的 13 條，Step 4 加了規則 14，[[Task 169]] 之後讓它也認得 run record 的新欄位。
  - `run_skill_checks.py` 的規則 7 對每個 skill 跑它，所以 hook 的規則 12 在改到 skill 的 commit 也跑它；check-skill 的 Step 2 存 lint file，`checking-criteria.md` 有 10 條指向它，新的 1.22 要 commit 前有 gate。
  - G1：8 份 `SKILL.md` 與 4 份 twin 刪掉 MUST FOLLOW 重述 run-data-rules.md 的條文，規則 14 擋重述，gen-skill 寫明不加；`SKILL-tmp.md` 本來就只有 Obey 行。
  - 「改 skill 之前先讀 README」只留在 `AGENTS-tmp.md`，指向 `check_change_tree.py` 與 `run_skill_checks.py`；`skill-writing.md` 的那一條刪掉，memory 只留兩點。
  - 小修正：`test_clean_checkpoints.py` 驗 `list` 不改 `checkpoints\`；gen-skill 的 Step 7 查新 skill 沒有 STE 標記；gen-rsdc-skill 的 Directory Structure 已由 `check_rsdc.py` 擋。
  - CHANGES.md 的 2026-11-28 有 3 筆，Step 2 與 Step 6 寫了 No Forge change。
- 驗證：
  - 「5. 驗證」第一條：15 支 test 都沒有 FAIL；`test_lint_skill.py` 是 lint 每條規則的對錯例子，每條都改壞過，對的例子會失敗。
  - 「5. 驗證」第二條：`lint_skill.py --all` 對 19 個 skill 沒有 FAIL；`run_skill_checks.py` 在 working tree 與 `--index --skip 3,6` 都沒有 FAIL；WARN 是 32 個往後引用與 imp-app 的兩個檔。
- 沒做到的：
  - Goal 的「每條規則的 md 縮成一行指向檢查」只做了 `checking-criteria.md`；`run-data-rules.md` 與 `skill-writing.md` 裡 lint 已擋的條文還是全文，交給 [[Task 158.12]]，已寫進它的 Goal。
  - report-md-rules 那一列不做：`write_report_header.py` 不存在。
  - run 的行為，靜態掃描看不到，留在 md：asd-ste 的 step file 簽章，可以由 `save_step.py` 寫、它的 test 驗；compile-skill 的 SOP 不提程式，可以放進 checks 區塊；gen-rsdc-app 不寫死 app 名稱，要讀 registry；gen-rsdc-skill 不 import 系統模組；reformat-md 不改輸入檔，可以在 Step 2 比對 hash；write-note-new-files 不改 `data.json`，可以前後比對 hash。
  - G-writes 只看以 Save 或 Write 開頭的行，報 WARN；imp-app Step 2 的 `reverse-{K}-server.log` 與 `reverse-{K}-parity-wireframe.txt` 不在 README 的 tree 裡，留給 imp-app 的 task。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 表 1 每條規則的原文，以及現有的 script 已經查了什麼。
- ✅ 改了之後會影響哪些 skill、rule doc、twin 與 Forge。
- ✅ 表 1 的行號：本 task 開出之後，[[Task 161.4]] 又改了 gen-rsdc-app、gen-rsdc-skill 與 imp-app 的 `SKILL.md`，核對移了的行號。

### 收集的資料

- 表 1 的 `skill-writing.md` L16–19 與 memory 的 `read-skill-readme-before-changing.md` 是同一條規則，[[Task 158.1]] 完成之後可以拆成三部分：
  - 一起要改的檔都改了：[[Task 158.1]] 的 [check_change_tree.py](../skill-groups/common/scripts/check_change_tree.py) 檢查，漏改報 WARN；[[Task 158.6]] 接上 `commit-msg` hook 之後，hook 的規則 4 每次 commit 都跑它。
  - 改之前先讀 README：script 查不了，留在文字裡。
  - 跑 README 寫的 checks：[[Task 158.5]] 已做好 [run_skill_checks.py](../skill-groups/common/scripts/run_skill_checks.py)，hook 的規則 12 在 commit 改到 skill 時跑它，不在本 task。
- 本 task 開出之後，[[Task 173]] 與 [[Task 165.2]] 改了 `run-data-rules.md`，`report-md-rules.md`、check-skill 與 imp-app 的 `SKILL.md` 也有改動：表 1 有 8 列的行號跟著改。
  - [[Task 165.2]] 把 MD report 從 vault 搬到 `reportDir`，那一列的規則與做法改寫。
  - gen-imp-app 的兩列已封存，不用做（[[Task 163]]）。
- [check_change_tree.md](../skill-groups/common/scripts/check_change_tree.md) 是第一份照 [[Task 158]] 的格式寫的 rule doc：每條規則有編號、原因、例外、結果、對錯例子與 script 的訊息；本 task 給 `scan_skill.py` 加的檢查可以照它寫。
- [[Task 158.5]] 之後的做法：加了 FAIL 的 `scan_skill.py` 是 rule script，旁邊要有 rule doc `scan_skill.md` 與 twin，以及 test script `test_scan_skill.py`，照 [run_skill_checks.md](../skill-groups/common/scripts/run_skill_checks.md) 與 `test_run_skill_checks.py` 的寫法；寫完故意改壞一則訊息，確認對的例子會失敗。
  - check-skill 的 test 由 `run_skill_checks.py` 的規則 4 跑，commit 改到 check-skill 時 hook 的規則 12 也會跑。
  - 是不是真的這樣做，留到 Step 1 問。

- Step 1 由 3 個 subagent 平行讀：rule doc 那幾列與 `scan_skill.py`、G1 那幾列、各 skill 自己的規則與影響範圍；都只讀不改。
- `scan_skill.py` 的現況：
  - 1449 行，docstring 寫「Facts only - no verdicts」，沒有任何 FAIL 或 WARN；check-skill `SKILL.md` 也寫明 facts file 只放 facts。
  - 要 `--run-number`，把 facts 寫進 `checkpoints/check-skill/{run}/facts.yaml`，再由 agent 照 `references/checking-criteria.md` 判斷。
  - 沒有 rule doc，也沒有 test；check-skill 目前沒有任何 test script。
- 表 1 各列的修正，見表 2；行號照 2026-11-28 的工作樹，移了的有 gen-rsdc-app L133–135 → L138–140、gen-rsdc-skill L122–124 → L124–126、L141–143 → L146–148、L153–157 → L158–162、reformat-md L55–57 → L55–56、run-data-rules L173–189 → L187–203。
- G1：
  - 19 個 skill 裡，c4、check-md-deps、check-skill、chinese、clean-checkpoints、gen-rsdc-app、gen-rsdc-skill 只有 Obey 行；asd-ste、ask-note、check-rsdc、check-wiki-doc、compile-skill、gen-skill、write-note、write-note-new-files 重述了 stopped／`stopped_at`，asd-ste 還重述系統時鐘、`result: completed` 與不刪檔。
  - 這些重述 run-data-rules.md 都有（L106–112、L119–134、L85），Obey 行已涵蓋。
  - skill 自己特有、要留的：check-rsdc 與 check-wiki-doc 在不是最後一步的 Step 4 就寫 completed；compile-skill 沒有 Working Dir；imp-home 的 gate 拒絕時停在 `step_0`；asd-ste 的 step 只由 `save_step.py` 寫。
  - 「一次一個 step」與 `run step N` 是照 `SKILL-tmp.md` L70–76 抄的，不是重述；stopped 與時鐘那幾條 template 沒有，是各 skill 自己加的。
  - 改 `SKILL-tmp.md` 時，gen-skill L229–247 產生 MUST FOLLOW 的指示與 twin 也要改。
  - [[Task 158.9]] 會讓各 skill 加一行「用共用的 step saver」；G1 先刪純重述，與它不衝突。
- 各 skill 自己的規則：多數是 run 的行為，例如只寫哪些檔、commit 只放 draft，靜態掃描看不到；比較好的是兩條通用規則：
  - G-commit：有 `git commit` 的 step 要有問使用者、等 yes 的 gate；目前只有 asd-ste 與 chinese 會 commit。
  - G-writes：每一步寫的檔要對得上 README 的 Dataflow 與 Files Each Step Uses；寫檔要從文字猜，只適合 WARN。
- 影響範圍：check-skill 的 scripts、`SKILL.md`、README、`checking-criteria.md` 與 twin；`run_skill_checks.py` 與它的 rule doc；G1 的 19 份 `SKILL.md` 與 12 份 twin、`SKILL-tmp.md`、gen-skill 與 twin；`skill-writing.md`、`AGENTS-tmp.md` 與 memory；記錄它們的 README 要重記；CHANGES.md 告訴 Forge。

**表 2：表 1 各列的修正**

| 列 | 現在會被抓到 | 修正 |
| --- | --- | --- |
| run-data-rules：一個 Working Dir | 「恰好一個」會抓 8 個 | 多於一個才 FAIL，0 個；1.15 與 L64 允許沒有 Working Dir |
| run-data-rules：不用 `tempfile` | 1 個要判斷：compile-skill `check_compiled.py` 的 `isolated_dir` | 沒有現成的 fact，新增檢查；`test_*` 是例外 |
| run-data-rules：不用 `__file__` 找 root | 0；只要有 `__file__` 就抓會誤報 13 行 | 只抓「`__file__` 往上找 `config.yaml`」；common 沒有共用的 `find_root()`，17 個檔各寫各的 |
| run-data-rules：temp 要刪掉 | 0 | 認 try/finally 與 `atexit` |
| run-data-rules：寫死的 report 路徑 | 0 | `literal_report_paths` 由 fact 升為 FAIL |
| run-data-rules：scratchpad、系統暫存目錄 | 0 | 只抓 scratchpad 與 `gettempdir` 這類字樣 |
| skill-writing：README 與 twin | 0 | 缺 README 已由 `run_skill_checks.py` 報；連到 README、缺 README twin 報 FAIL，1.14 跟著改 |
| skill-writing：不往後引用 | 32 處、11 個 skill，多半是控制流程 | 只報 WARN |
| skill-writing：不用 LLM | 0 | 只看 import 那一行 |
| skill-writing：agent 專屬 tool 名稱 | 0 | 新的名單，排除當反例引用的情形 |
| report-md-rules L63–86 | 0 | 不做：`write_report_header.py` 不存在 |
| gen-rsdc-skill：沒有 Directory Structure 段 | — | 已由 `check_rsdc.py` L604–609 報 FAIL，這一半不用做 |
| gen-skill：去掉 STE 標記 | — | gen-skill 沒有 script，標記是 agent 在 Step 2 與 Step 5 去掉的；改成在最後一步查新檔沒有標記 |
| clean-checkpoints：Step 0–2 不改 `checkpoints\` | — | `test_clean_checkpoints.py` 加一案：`list` 跑完 `checkpoints\` 不變 |

### 要問使用者的問題

- ✅ 表 1 的每一條要不要做、怎麼做；擋下用 FAIL 還是 WARN。
  - 重複與重述的規則已有回答，見「使用者的回答」；其他各條還要問。
- ✅ G1 要不要等 [[Task 158.9]]：G1 把各 skill 的 MUST FOLLOW 縮成一行 Obey run-data-rules.md；但 [[Task 158]] 的 Step 7 寫了，這一行要等 [[Task 158.9]] 的共用 script 做好，改成用 script 寫。
  - 現在先縮，20 份 `SKILL.md` 等 [[Task 158.9]] 做完要再改一次；等它，G1 就晚做；或兩個 task 一起做。
  - G1 以外的列不受影響，可以先做。

### 使用者的回答

- rule doc 與 rule script 保持一致：每條規則一個編號，script 印出的編號與 rule doc 的標題一一對上；每條規則的對錯例子寫進 rule doc，跑 rule script 驗證（[[Task 158]]）。
- 重複的規則怎麼報（與 [[Task 56]] 同一個原則）：
  - 字詞相近的重複與重述只報 WARN，不報 FAIL：script 分不清重複和不同的規則，[[Task 61]] 第一次掃描的 65 組候選只有 4 組值得處理；有些重述是故意留的；FAIL 會讓 AI 換個說法躲過檢查，重複還在。
  - 判斷得準的才報 FAIL：MUST FOLLOW 的 Obey 行之後又寫同一主題的條文（G1）；引用的規則編號在 rule doc 裡找不到。
  - 本 task 查 `SKILL.md` 與 README；其他 md 由 [[Task 56]] 的巡檢查。
  - WARN 照 rule script 的定義寫出：跟哪份 rule doc 的第幾條相近、在哪一行、怎麼改，例如「刪掉這段，改成連到第 N 條」。
  - 已決定保留的重述照舊跳過，不再出 WARN。
  - 列出的 WARN 由使用者逐組決定：改成連結，或加進已決定保留的重述。
- Step 1 分兩輪問了 8 題：
  - 判斷放進 check-skill 一支新的 rule script，例如 `lint_skill.py`：重用 `scan_skill.py` 的函式，不要 run number、不寫檔，印 `[FAIL] rule N`；配 rule doc、twin 與 test；`scan_skill.py` 照舊只收 facts。
  - `run_skill_checks.py` 加一條規則對每個 skill 跑它，所以 hook 的規則 12 在 commit 時也跑；check-skill 的 Step 2 也讀它的結果。
  - G1 現在先做，不等 [[Task 158.9]]：先刪純重述，template 只留 Obey 行；[[Task 158.9]] 做好後再加一行。
  - 各 skill 自己的規則改成兩條通用規則：G-commit 報 FAIL，G-writes 報 WARN；run 的行為留在 md，或加 test。
  - rule doc 那幾列照表 2 的修正做；report-md-rules 那一列不做。
  - 「有 SKILL twin 卻沒有 README twin」報 FAIL，check 1.14 跟著改。
  - 重複的規則留 `AGENTS-tmp.md` L74–77 那一份，指向 hook 的規則 4 與 `run_skill_checks.py`；刪掉 `skill-writing.md` 的那一份；memory 只留它多的兩點：先問五個問題、保持 Dataflow 同步。
  - 也做三個小修正：gen-rsdc-skill 的 Directory Structure 標成已有；`test_clean_checkpoints.py` 加一案；gen-skill 那一列改成在最後一步查。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」。
  見「收集的資料」與表 2。
- ✅ Step 2 - 寫新的 rule script、它的 rule doc、twin 與 test：表 2 的 rule doc 那幾列、README 與 twin 的兩項、G-commit 與 G-writes。
  檢查：test 全部通過，故意改壞一則訊息對的例子會失敗；對 19 個 skill 跑一次，列出被抓到的檔。
  見日誌與表 3。
- ✅ Step 3 - `run_skill_checks.py` 加一條規則跑它，rule doc、twin 與 test 跟著改；check-skill 的 Step 2、`checking-criteria.md` 與 twin 把這些條目改成「script 判定」，README 跟著改。
  檢查：`run_skill_checks.py` 對 19 個 skill PASS，或列出要修的檔。
  見日誌。
- ✅ Step 4 - G1：`SKILL-tmp.md` 與 twin 只留 Obey 行，gen-skill 產生 MUST FOLLOW 的指示與 twin 跟著改；19 份 `SKILL.md` 與 12 份 twin 刪掉純重述，留下 skill 自己特有的；新的 rule script 加一條：Obey 行之後又寫同一主題就 FAIL。
  檢查：`check_parity.py`、`check_change_tree.py`、`depends_on.py check` 與新的 rule script 都通過。
  見日誌。
- ✅ Step 5 - 重複的規則：刪掉 `skill-writing.md` L16–19 那一份，`AGENTS-tmp.md` L74–77 指向 hook 的規則 4 與 `run_skill_checks.py`，跑 `gen_config.py`；memory 只留兩點。
  檢查：`gen_config.py --check` 沒有差異，twin 通過 `check_parity.py`。
  見日誌。
- ✅ Step 6 - 小修正：`test_clean_checkpoints.py` 加「`list` 不改 `checkpoints\`」；gen-skill 的最後一步查新檔沒有 STE 標記。
  檢查：`run_tests.py` 全部通過。
  見日誌。
- ✅ Step 7 - CHANGES.md 加 entry；照「5. 驗證」驗證並結案。
  見結論。

## 5. 驗證

- 每條做了的規則：寫錯的例子被擋下，錯誤訊息寫出修法；寫對的例子通過。
- repo 現有的檔都通過新的檢查，或列出要修的檔。

## 6. 知識

### 適合寫成新 topic

- ⬜ 判斷另寫一支 rule script，不改只收 facts 的 scanner：agent 用的 facts 與程式給的 verdict 分開，scanner 的約定不用改，verdict 也能在 commit 時跑。
- ⬜ 一個檢查給出很多 WARN 時，上一層只合成一行並說怎麼看全部，commit 的輸出才不會被洗版，FAIL 也不會被淹沒。

### 適合併進現有 topic

—

### 不算知識

- 規則、訊息與例外：都寫在 `lint_skill.md` 與 `run_skill_checks.md`。

## 7. 日誌

### 2026-11-27

#### 當天摘要

- 提出
  - [[Task 158]] 的 Step 5 開出這個 sub task；背景的表 1 列出 47 條規則與 Step 3 的評估。
- 重複的規則怎麼報
  - 重複只報 WARN，判斷得準的才報 FAIL，與 [[Task 56]] 各管各的檔；Related 加上 [[Task 56]]。
- 收到 [[Task 158.1]] 的 check_change_tree.py
  - README 那條規則拆成三部分，「一起改」由 `check_change_tree.py` 檢查；`check_change_tree.md` 是 rule doc 的寫法範例。
- 行號、reportDir 與 G1 的順序
  - 表 1 有 8 列的行號跟著改；MD report 那一列照 [[Task 165.2]] 改寫；gen-imp-app 的兩列已封存。
  - 加一題：G1 要不要等 [[Task 158.9]]。

#### 當天成果

- 狀態：尚未開始——[[Task 158]] 的 Step 5 開出，還沒開始收集資料。
- 背景的表 1、「收集的資料」與「使用者的回答」收了重複規則的報法與 [[Task 158.1]] 交來的事。

### 2026-11-28

#### 當天摘要

- 照 [[Task 158.5]] 與 [[Task 158.6]] 更新
  - 「收集的資料」與表 1 改成兩個 task 完成後的情況；Related 加 [[Task 158.5]] 與 [[Task 158.13]]。
- Step 1：收集資料與問問題
  - 3 個 subagent 平行讀表 1；`scan_skill.py` 只收 facts，表 1 有幾處要修正，寫成表 2。
  - 分兩輪問了 8 題：判斷放進新的 rule script，G1 現在做，各 skill 的規則改成 G-commit 與 G-writes。
- Step 2：lint_skill.py
  - 13 條規則、rule doc、twin 與 32 個例子；對 19 個 skill 跑過後，再問 4 題：隔離目錄與 `external` 是例外，imp-app 的兩個檔留給它的 task。
  - 改壞的備份目錄不在，三處沒還原，照讀到的程式碼改回。
- Step 3：接上 run_skill_checks.py 與 check-skill
  - `run_skill_checks.py` 的規則 7、check-skill 的 lint file、criteria 的 10 行與 1.22、README 的 DFD；兩支 test 的 fixture 補 README twin。
  - [[Task 157]] 改 check-skill 的 README 時蓋掉了改動，重新加回，commit 用 `--edits`。
- Step 4：G1
  - 8 份 `SKILL.md` 與 4 份 twin 刪掉重述，規則 14 擋重述，gen-skill 加一句；check-md-deps 重記 `check-wiki-doc/SKILL.md`。
- Step 5：重複的規則
  - `AGENTS-tmp.md` 指向兩個檢查，`skill-writing.md` 的那一條刪掉，memory 只留兩點，31 份檔重記 `skill-writing.md`。
- Step 6：小修正
  - `test_clean_checkpoints.py` 驗 `list`；gen-skill 的 Step 7 查 STE 標記，README 的 DFD 加兩條黑色雙向箭頭。
- Step 7：核對與結案
  - 動手前分兩輪問了 6 題：rule doc 的縮短交給 [[Task 158.12]]，寫進它的 Goal；run 的行為留在 md，寫進結論；「6. 知識」兩項適合寫成新 topic；也用 hook 的方式驗證。
  - [[Task 169]] 在驗證時改了規則 14，讓它也認得 run record 的新欄位，已 commit；驗證全部沒有 FAIL。

#### 當天成果

- 狀態：完成——check-skill 的 `lint_skill.py` 用 14 條規則直接給 FAIL 或 WARN，`run_skill_checks.py` 的規則 7 與 hook 的規則 12 跑它；8 份 SKILL.md 不再重述 run-data-rules.md；「改 skill 之前先讀 README」只留在 AGENTS-tmp.md；run 的行為留在 md，rule doc 的縮短交給 [[Task 158.12]]。
- commit：`a72e06b3`、`77fde632`、`4b91b06c`、`980ae725`、`81ae3f6d`、`a7a72605` 與這次的結案。
- twin 用 chinese skill 的 run 261128.24 到 261128.37 中屬於本 task 的那幾次，各 Step 的日誌原本寫了編號。

**表 3：lint_skill.py 的規則**

| 規則 | 結果 | `--all` 抓到的 |
| --- | --- | --- |
| 1 skill 在 skill group 裡 | FAIL | 0 |
| 2 CONFIGURATION 宣告一個 Working Dir 或沒有 | FAIL | 0 |
| 3 script 不用系統暫存目錄，test script 與隔離目錄例外 | FAIL | 0，compile-skill 的 `isolated_dir` 是例外 |
| 4 script 不從自己的檔找 workspace root | FAIL | 0 |
| 5 script 刪掉自己的暫存目錄 | FAIL | 0 |
| 6 SKILL.md 沒有寫死的 report 路徑 | FAIL | 0 |
| 7 SKILL.md 不用 scratchpad | FAIL | 0 |
| 8 有 README.md、它的 twin，SKILL.md 不連到它 | FAIL | 0，`external` 的 playwright-cli 不在 `--all` 裡 |
| 9 step 不用後面的 step | WARN | 32 |
| 10 script 不用 LLM | FAIL | 0 |
| 11 SKILL.md 不寫只有一個 agent 才有的 tool | FAIL | 0 |
| 12 commit 的 step 先問使用者（G-commit） | FAIL | 0，asd-ste 與 chinese 都有 gate |
| 13 README.md 寫出 step 寫的每個檔（G-writes） | WARN | 2，imp-app 的 Step 2 |
