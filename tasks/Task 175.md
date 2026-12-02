# Task 175 - 釐清 Task 161.4 兩次試跑記下的 15 個不清楚之處

**Status**：
- 完成——表 1 的 15 項與試跑找到的表 3、表 4、表 5 都已改；Step 11 的再試跑證實表 3 與表 4 成立，表 5 由測試與檢查確認。

**Goal**：
- 表 1 的 15 個不清楚之處，每一個都決定改不改，要改的就改。
  - 改 skill 時照它 README 的 When the Skill Is Changed，並跑它的檢查。

**Raised**：
- 2026-11-27，[[Task 161.4]] Step 4 的兩次試跑（gen-rsdc-app run 261127.2、gen-rsdc-skill run 261127.1）記下一些跟 STE 無關的不清楚之處；使用者決定另開本 task 收集，之後逐項問。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 161.4]] - gen-rsdc-app 與 gen-rsdc-skill 寫出 STE 的 RSDC | 本 task 的不清楚之處來自它 Step 4 的兩次試跑。 |
| [[Task 158.3]] - 各 skill 的 Step 0 script 擋錯的輸入 | 它給 gen-rsdc-skill 的 Step 0 加了 Gate；本 task 的 #6 改的範例在同一份 SKILL.md。 |
| [[Task 158.7]] - check_rsdc.py 加檢查 | 它給 `check_rsdc.py` 加了規則 1 到 3；本 task 的 #3 加規則 4。 |
| [[Task 158.14]] - check_rsdc.py 現有的檢查加上編號，寫進 rule doc 與 test | 它已完成，把 `check_rsdc.py` 的檢查編成規則 1 到 42；本 task 的新規則接著編成 43。 |
| [[Task 199]] - 修正共用 script 與檢查程式在 Task 175 試跑找到的問題 | Step 8 找到的共用 script 的問題在那裡。 |
| [[Task 200]] - 修正 gen-rsdc-app 在 check-skill run 261201.1 的既有 finding | Step 8 的 check-skill 找到的既有 finding 在那裡，等本 task 結案再做。 |
| [[Task 201]] - 修正 gen-rsdc-skill 在 check-skill run 261201.2 的既有 finding | 同上，gen-rsdc-skill 的部分。 |
| [[Task 202]] - 修正 clean-checkpoints 在 check-skill run 261201.3 的既有 finding | 同上，clean-checkpoints 的部分。 |

## 1. 背景

- gen-rsdc-app 的試跑對 UnitConv173 在暫存目錄的副本跑完整的 run；gen-rsdc-skill 的試跑對 clean-checkpoints 只跑 Step 0 到 9，之後刪掉它寫的 `references/`。
- 跟 STE 有關的不清楚之處由 [[Task 161.4]] Step 4 修；twin 的 `[WARN]` 也要整份重建的問題交給 [[Task 158.8]]。

**表 1：15 個不清楚之處**

| # | 來源 | 不清楚之處 |
| --- | --- | --- |
| 1 | gen-rsdc-app | 英文半邊的缺陷在 Step 4 才發現時，可不可以中途停掉 chinese，`step_3.yaml` 之後怎麼更新 |
| 2 | gen-rsdc-app | Step 2 不比對 software system 的名稱：C4 model 叫 UnitConv173，prompt 的 app name 是 UnitConv，沒有一步會問 |
| 3 | check_rsdc.py | 沒有發現 2.9 寫的 stage 名稱在 2.4 已經不存在 |
| 4 | gen-rsdc-skill | Step 7 刪掉 template 的 `> Version:` 行對不對，template 的連結放在 STE 連結之前或之後 |
| 5 | gen-rsdc-skill | Step 7 要把很長的 view 檔手抄進 RSDC，又要用 file-creation tool 寫整份，容易抄錯 |
| 6 | gen-rsdc-skill | 範例用 `{skillGroups.dedi}`，這個 `config.yaml` 沒有這個 key，Step 0 也沒列在要替換的值裡 |
| 7 | gen-rsdc-skill | c4 skill 也把 workspace 與 view 的標題命名成 skill 的名稱，Step 6 只改 software system 的名稱 |
| 8 | gen-rsdc-skill | Step 6 的 Names 表包含 store，`contextNames` 卻只列 person 與 external system |
| 9 | gen-rsdc-skill | 每個 stage 要一個執行它的 component，但一個 module 的 system 在 C4 只有一個 component |
| 10 | gen-rsdc-skill | 程式自己決定 run directory 的路徑時，template 2.1 的句子不合，RSDC 又不能寫出 skill 的路徑 |
| 11 | gen-rsdc-skill | template 2.6 說程式碼不給預設值，程式有預設值時怎麼寫 |
| 12 | gen-rsdc-skill | 2.3 System Context 的 person 要在 2.1 或 2.2 定義，template 沒說 |
| 13 | clean-checkpoints | `clean_checkpoints.py` 208 行也比對不含副檔名的名稱，SKILL.md 沒說 |
| 14 | clean-checkpoints | 程式以 `SKILL='clean-checkpoints'` 組出工作路徑並讀 skill 的 `step_2.yaml` |
| 15 | clean-checkpoints | 這個 workspace 的 `config.yaml` 沒有 `tasksDir` 與 `taskSummary`，所以不會檢查還開著的 task |

### 白話說明

另一個 task 試跑了兩個 skill（給 AI agent 照著做的一份操作說明），過程中記下 15 個說明寫得不清楚、或程式與說明對不上的地方。
這個 task 逐項決定要不要改、怎麼改，讓之後照著做的 agent 不會卡住或做錯。
15 項都已和使用者談好，決定記在表 2，相關的 skill、template（寫新文件時照抄的樣板）與一支新的 script（自動處理檔案的小程式）都已改好。
Step 7 在檢查程式 `check_rsdc.py` 加了一條新規則，抓出 API 寫了 Dataflow 沒有的 stage（處理中的一段）。
Step 8 再試跑兩個 skill，並用 check-skill（檢查 skill 的 skill）檢查三個 skill：大部分改動有效，但有些改動只改了一處，同一份 skill 的其他地方沒跟上（表 3），兩份 template 也還有會讓人寫錯的地方（表 4）。
Step 9 與 Step 10 修好這兩張表，Step 11 再試跑時都成立，又找到的 5 個小缺口（表 5）在 Step 12 修好，task 就此結案；跟本 task 無關的問題另開了 [[Task 199]] 到 [[Task 202]]。
一句話：15 個不清楚之處與試跑找到的缺口都改好、驗過了，task 已結案。

## 2. 結論

- 做了什麼：
  - 表 1 的 15 個不清楚之處都有決定（表 2），14 項改了 skill、template 或 script，#14 照實記成 defect，不改程式。
  - `check_rsdc.py` 有了規則 43：第 2 章 CLI 或 HTTP API 那一節的 `— runs X`、`— it calculates the results of X` 與 `These stages are X`，`X` 要是 Dataflow 的 stage 或 `no stage`。
  - 新的 `embed_views.py` 把 `{VIEW:<key>}` 換成 view 檔，從 workspace root 讀相對路徑；gen-rsdc-skill 與 gen-rsdc-app 都用它。
  - 試跑找到的缺口：表 3 的 13 項在 Step 9 改，表 4 的 4 項在 Step 10 改了兩份 RSDC template，表 5 的 5 項在 Step 12 改；chinese 的 Step 1 碰到舊式 placeholder 會停下。
- 怎麼驗證的：
  - Step 8 與 Step 11 各試跑一次 gen-rsdc-skill（clean-checkpoints 的副本）與 gen-rsdc-app（UnitConv173 的副本），所有檢查最後都 PASS；Step 11 故意留一個英文缺陷，走完 `englishFix-{K}/` 的路徑。
  - `test_check_rsdc.py` 75 個、`test_embed_views.py` 10 個、`test_clean_checkpoints.py` 17 個 case 都通過；新 case 有突變測試。
  - 改過的 twin 的 `check_parity.py`（`--en`、`--tw`、`--keep`）與 `diff_md.py --verify` 都是 0 failure；改到的 skill 的 `run_skill_checks.py` 都沒有 FAIL。
- 沒做的：
  - 三個 skill 原本就有的 finding 在 [[Task 200]]、[[Task 201]]、[[Task 202]]；共用 script 的 12 個問題在 [[Task 199]]。
  - 已經寫好的 RSDC 不照新 template 改寫，它們記錄的 template 會報 CHANGED。
  - Step 12 的 5 項沒有再試跑，由測試與檢查確認。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 每一個不清楚之處在現在的檔裡怎麼寫、缺了什麼，以及建議。

### 收集的資料

- 一個 subagent 唯讀收集：兩次 run 的 run record 與 checkpoint（`checkpoints/gen-rsdc-app/261127.2/`、`checkpoints/gen-rsdc-skill/261127.1/`）都還在。
- 15 項中 13 項仍成立；#1 與 #4 部分成立：#1 的「跑完再改英文」已有，缺中途停與 step file；#4 的 app template 已由 [[Task 167]] 改好，skill template 還沒。
- 每一項的位置：
  - #1：gen-rsdc-app `SKILL.md` L355–356、L380。
  - #2：gen-rsdc-app `SKILL.md` L255；c4 的 `c4-modeling-rules.md` L77–95 只規定 system 的 id。
  - #3：`check_rsdc.py` 對 stage 只查 Dataflow 清單、讀寫表、forward reference 與 component；`RSDC-App-tmp.md` L379 的 2.9 句子。
  - #4：`RSDC-Skill-System-tmp.md` L25、L47–49；gen-rsdc-skill `SKILL.md` L487；`RSDC-App-tmp.md` L26、L50 已改。
  - #5：gen-rsdc-skill `SKILL.md` L492、L505；`check_rsdc.py --c4` 會重新 export 比對。
  - #6：gen-rsdc-skill `SKILL.md` 7 處 `{skillGroups.dedi}`；Step 0 只替換 `{skillGroups[<group>]}` 等。
  - #7：gen-rsdc-skill `SKILL.md` L453–455；試跑的 `workspace-step5.dsl` 的 workspace 與 view 標題是 skill 名稱。
  - #8：gen-rsdc-skill `SKILL.md` L442、L466 漏了 store。
  - #9：gen-rsdc-skill `SKILL.md` L380、L389；`RSDC-Skill-System-tmp.md` L500–501 允許一個 component 做幾個 stage。
  - #10：`RSDC-Skill-System-tmp.md` L122、L395；`clean_checkpoints.py` L237–242。
  - #11：`RSDC-Skill-System-tmp.md` L316–319；`RSDC-Standard.md` 的 No default for an input；`clean_checkpoints.py` L34 的 `DEFAULTS`。
  - #12：`RSDC-Skill-System-tmp.md` L169 與 L120–127。
  - #13：clean-checkpoints `SKILL.md` L3、L36；`clean_checkpoints.py` L201、L208。
  - #14：`clean_checkpoints.py` L33、L240、L342。
  - #15：clean-checkpoints `SKILL.md` L129–130；`clean_checkpoints.py` L125–132；`hooks.py`、`gen_agents_md.py` 與 task-rules.md 用預設的 `tasks` 與 `dashboard/task-summary.md`。

### 要問使用者的問題

- ✅ 表 1 的每一個不清楚之處改不改、怎麼改，逐項問。
- ✅ 要怎麼分 step 與 commit。

### 使用者的回答

- 分四輪問了 16 題，每一題都選了建議的做法，見表 2。
- 依檔分 6 個 step，每個 step 一個 commit；`check_rsdc.py` 的規則 4 放在最後，等 [[Task 158.7]] 與 [[Task 158.14]] 的 session 停手。

**表 2：每一項的決定**

| # | 決定 | 在哪個 step |
| --- | --- | --- |
| 1 | chinese 報出英文半邊的缺陷時，可以停在那一步；修好英文之後重跑 RSDC Checker 與 STE check，結果寫進 `step_4.yaml` 的 `englishFixes`，`step_3.yaml` 不動 | Step 5 |
| 2 | Step 2 的表多一列 software system；名稱與 app name 不同時建議改，使用者同意就改 C4 並重新 export；`step_2.yaml` 加 `systemName` | Step 5 |
| 3 | `check_rsdc.py` 加規則 43（原為規則 4，[[Task 158.14]] 重新編號之後是 43）：2.9 的 "runs X" 的 X 是 2.4 的 stage 或 "no stage"，否則 FAIL | Step 7 |
| 4 | skill template 與 twin 照搬 app template 的兩句；gen-rsdc-skill `SKILL.md` 改成 directly below `> [[data-types]]` | Step 3、Step 4 |
| 5 | 共用的 `embed_views.py`：草稿寫 `{VIEW:<key>}`，程式換成 view 檔的內容；gen-rsdc-skill Step 7 與 gen-rsdc-app Step 3 都用 | Step 6 |
| 6 | 範例改成 `{skillGroups[<group>]}` | Step 4 |
| 7 | Step 6 也把 workspace 名稱與 view 標題改成 system name；id 與 key 保留 | Step 4 |
| 8 | 讀舊名稱與 `contextNames` 加上 store | Step 4 |
| 9 | component 取自 C4 的 component，一個可以做幾個 stage；role 名稱只在有多支程式時給 | Step 4 |
| 10 | skill template 2.1、2.9 加說明：程式自己決定位置時照實寫，並在 Defects 記一條 | Step 3 |
| 11 | 兩份 template 的 2.6 加一句：程式有預設值時沒有 Default 欄，預設值寫在 2.7，並在 Defects 記一條 | Step 3 |
| 12 | 兩份 template 的 2.1 都加 `{PERSON}` 一列；app template 原本也沒有，再問一次使用者 | Step 3 |
| 13 | clean-checkpoints `SKILL.md` 與 description 補上不含副檔名的檔名 | Step 2 |
| 14 | 不改程式，RSDC 已照實記成 defect | — |
| 15 | `clean_checkpoints.py` 沒設 `tasksDir` 與 `taskSummary` 時用 `tasks` 與 `dashboard/task-summary.md` | Step 2 |

Step 8 找到下面兩張表；使用者決定表 3 在 Step 9 修、表 4 在 Step 10 修，每一項改不改、怎麼改在那個 step 開始前問。

**表 3：本 task 的修正沒跟上的地方**

| # | 來自 | 位置 | 問題 |
| --- | --- | --- | --- |
| A1 | #1 | gen-rsdc-app `README.md` L119、L167、L169 | Dataflow 沒畫 Step 4 修英文時寫英文半邊、`ste/` 與 `c4-export/`；這是 check-skill 的 issue |
| A2 | #1 | gen-rsdc-app `SKILL.md` L361、L369–370 | handoff 取 `step_3.yaml` 的 verdict，修過英文之後最新的 verdict 在 `englishFixes` |
| A3 | #1 | gen-rsdc-app `SKILL.md` L349–350 | 修好英文後重跑 RSDC Checker 帶 `--work-dir`，會蓋掉 `step_3.yaml` 指向的 `c4-export/` 與 `ste/` |
| A4 | #1、#2 | gen-rsdc-app `README.md` L34、L36 | Overview 的 Writes 少了 Step 2 的 view files、Step 4 的英文半邊與 `rsdc-check-tw.txt` |
| A5 | #2 | gen-rsdc-app `README.md` L178、`SKILL.md` L9 | Step 2 的 Purpose 與 description 沒提 store 與 software system |
| A6 | #2、#7 | gen-rsdc-app `SKILL.md` L251–252 | Step 2 只改 element 名稱，workspace 名稱與 view 標題仍是舊名；gen-rsdc-skill 照 #7 會改 |
| A7 | #5 | gen-rsdc-app `SKILL.md` L180–189、`README.md` L194–199 | Step 0 的檔案清單沒有 `embed_views.py` 與 `save_step.py` |
| A8 | #5 | gen-rsdc-app `SKILL.md` L314、gen-rsdc-skill `SKILL.md` L496 | 沒說 `embed_views.py` 以 2 結束時怎麼辦 |
| A9 | #5 | `embed_views.py`、gen-rsdc-app `SKILL.md` L313、gen-rsdc-skill `SKILL.md` L495 | `--doc` 與 `--views` 從目前目錄解讀，`check_rsdc.py` 從 workspace root 解讀 |
| A10 | #8 | gen-rsdc-skill `SKILL.md` L77、L476 | Step 7 只照 Step 6 命名人與外部 system，漏了 store；這是 check-skill 的 issue |
| A11 | #7 | gen-rsdc-skill `SKILL.md` L108、L434、L440 | `run step 5` 重畫 C4 會還原 Step 6 的改名，沒說之後要 `run step 6` |
| A12 | #15 | clean-checkpoints `SKILL.md` L26、L113 | `tasks` 與 `dashboard/task-summary.md` 兩個預設值寫了兩份 |
| A13 | #13 | clean-checkpoints `SKILL.md` L3 | description 沒說 `checkpoints\` 底下直接放的檔案也是 item |

**表 4：兩份 RSDC template 的問題**

| # | 來自 | 位置 | 問題 |
| --- | --- | --- | --- |
| B1 | #10、#11 | `RSDC-Skill-System-tmp.md` L134、L328、L408；`RSDC-App-tmp.md` L305–308 | 寫死 defect in 4.6；Defects 常是 4.5，照字面在 2.x 寫「4.x gives it」是往後引用，規則 25 FAIL |
| B2 | — | `RSDC-Skill-System-tmp.md` L84、L455、L606、L621 | `- **{X}** {Y}` 的粗體是一整句時，一行有兩句，STE 的 one sentence per line FAIL |
| B3 | #3 | `RSDC-Skill-System-tmp.md` L410–419 | 2.9 沒有 `— runs X` 的行，規則 43 檢查不到 skill 的 RSDC |
| B4 | — | `RSDC-Skill-System-tmp.md` L410、L517 | `does {STAGE_1}` 在一支程式有很多 stage 時句子太長；寫成 each stage of 2.4 時規則 41 讀不到 stage |

Step 11 找到下面這張表；使用者決定都在 Step 12 修，每一項怎麼改在那個 step 開始前問。

**表 5：Step 11 再試跑找到的缺口**

| # | 來自 | 位置 | 問題 |
| --- | --- | --- | --- |
| N1 | B3 | `check_rsdc.py` L1323、`check_rsdc.md` 與 twin 的規則 43 | 訊息只寫 `"runs"`，規則也讀 `it calculates the results of` 與 `These stages are`，FAIL 時讀的人找不到該改哪一行 |
| N2 | A6 | gen-rsdc-app `SKILL.md` L254 | 「give the `workspace` and the title of each view that name」可以讀成整個標題換成那個名稱；gen-rsdc-skill 寫的是取代舊名 |
| N3 | A1、A4、A5 | gen-rsdc-app `README.md` | Dataflow 沒畫 Step 4 重跑檢查時讀的 C4 model、STE rules 與 design template；Overview 的 Step 4 Reads、Step 3 Writes 的 `c4-export/` 與 `ste/`、Step 2 Does 的 store 都漏了 |
| N4 | #1 | gen-rsdc-app `SKILL.md` L357、L382 | 沒說怎麼寫 `englishFixes`；以 `--append` 寫入後，最後以 `--set`/`--json` 存 `step_4.yaml` 會整份覆寫，`englishFixes` 不見 |
| N5 | #1 | chinese `SKILL.md` L223；gen-rsdc-app `SKILL.md` L354 | chinese Step 1 碰到舊式 placeholder 只印 WARNING 與轉換指令，沒有停下的規則，而那個指令會改 source，違反 source 唯讀 |

## 4. 要做的

- ✅ Step 1 - 收集資料、問完問題之後再寫清楚。
- ✅ Step 2 - clean-checkpoints（#13、#15）：`clean_checkpoints.py` 與 docstring、`test_clean_checkpoints.py` 加一個 case、`SKILL.md`、README 照 When the Skill Is Changed；CHANGES.md 加一則。
- ✅ Step 3 - 兩份 RSDC template（#4、#10、#11、#12）：`RSDC-Skill-System-tmp.md` 與 twin、`RSDC-App-tmp.md` 與 twin；CHANGES.md 加一則。
- ✅ Step 4 - gen-rsdc-skill 的 SKILL pair 與 README pair（#4、#6、#7、#8、#9）。
- ✅ Step 5 - gen-rsdc-app 的 SKILL pair 與 README pair（#1、#2）。
- ✅ Step 6 - 新的 `embed_views.py` 與 test（#5），gen-rsdc-skill 與 gen-rsdc-app 的 SKILL pair 與 README pair 用它；CHANGES.md 加一則。
- ✅ Step 7 - `check_rsdc.py` 的規則 43（#3）：rule doc pair、`test_check_rsdc.py`，重記 7 份 README；CHANGES.md 加一則。
- ✅ Step 8 - Step 7 做完之後一起跑：gen-rsdc-skill 對一個小 skill 的副本試跑、gen-rsdc-app 對一個小 app 的副本試跑，再對 clean-checkpoints、gen-rsdc-skill 與 gen-rsdc-app 各跑一次 `/check-skill`。
- ✅ Step 9 - 表 3：先逐項問使用者，再改 gen-rsdc-app、gen-rsdc-skill、clean-checkpoints 與 `embed_views.py`。
- ✅ Step 10 - 表 4：先逐項問使用者，再改兩份 RSDC template 與 twin；B3 若改規則 43，也改 `check_rsdc.py` 與 rule doc pair。
- ✅ Step 11 - 再試跑 gen-rsdc-skill 與 gen-rsdc-app 各一次，只看表 3 與表 4 改過的地方。
- ✅ Step 12 - 表 5：先逐項問使用者，再改 `check_rsdc.py` 與 rule doc pair、gen-rsdc-app 與 chinese；改完結案。
- 每個 step 改完跑 `run_skill_checks.py <skill>`。

## 5. 驗證

- 15 個不清楚之處各有決定，要改的都已改，結果記在「日誌」。
- 表 3 與表 4 每一項都有決定，Step 11 的試跑沒有再碰到它們。
- `check_tasks.py` 通過。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

- `save_step.py` 存一個 step 時會整份重寫 step file，所以先用 `--append` 寫的值，在同一步最後以 `--set` 或 `--json` 存檔時就不見了；一步裡要累積的值，最後存檔時一起寫。
  可以併進說明 save_step.py 的 topic。
- 一份 RSDC 的節號會隨 template 的版本與選填的節而變（CLI 在 2.8 或 2.9，Defects 在 4.5 或 4.6），所以檢查程式照標題找節，template 寫「Defects 那一節」而不寫編號。
  可以併進說明 RSDC 的 topic。

### 不算知識

- 規則 43、`embed_views.py` 與兩份 template 的寫法，都已寫在它們的 rule doc 與 template 裡。

## 7. 日誌

### 2026-11-27

#### 當天摘要

- 開 task
  - 從 [[Task 161.4]] Step 4 的兩次試跑開出，收 15 個跟 STE 無關的不清楚之處，列成表 1。

#### 當天成果

- 狀態：尚未開始——15 個不清楚之處已列在表 1，還沒有收集資料。

### 2026-11-28

#### 當天摘要

- Step 1 收集資料與問使用者
  - 一個 subagent 唯讀收集 15 項的位置、缺了什麼與選項；分四輪問了使用者 16 題，決定寫成表 2。
  - Related 加 [[Task 158.3]]、[[Task 158.7]] 與 [[Task 158.14]]。
- Step 2 clean-checkpoints
  - `clean_checkpoints.py` 沒設 `tasksDir` 與 `taskSummary` 時用預設的位置（#15），SKILL.md 寫明不含副檔名的名稱（#13）；`test_clean_checkpoints.py` 的 16 個 case 都通過。
- Step 3 兩份 RSDC template
  - skill template 與 app template 和它們的 twin 照 #4、#10、#11、#12 改；app template 原本沒有 person 一列，使用者再選了兩份都加。
- Step 4 與 Step 5
  - gen-rsdc-skill 的 SKILL pair 照 #4、#6、#7、#8、#9 改；gen-rsdc-app 的 Step 2 比對 system name（#2），Step 4 可以停下修英文半邊（#1）。
  - 四個 pair 的 `check_parity.py` 是 0 failure，`run_skill_checks.py` 沒有 FAIL；lint 的規則 9 的 WARN 照規則保留。
- Step 6 embed_views.py
  - 新的 `embed_views.py` 把 `{VIEW:<key>}` 換成 view 檔的內容，`test_embed_views.py` 7 個 case 都通過，UnitConv173-RSDC 換回 placeholder 再跑，結果一字不差。
  - 使用者決定：兩次試跑與三次 `/check-skill` 等 Step 7 做完再一起跑，寫成 Step 8。

#### 當天成果

- 狀態：進行中——Step 1 到 6 完成：15 個不清楚之處的決定在表 2，clean-checkpoints、兩份 RSDC template、gen-rsdc-skill、gen-rsdc-app 與新的 `embed_views.py` 已改；接著等 [[Task 158.14]] 的 session 停手做 Step 7，再做 Step 8 的試跑與 check-skill。
- 表 2 有 15 項的決定；clean-checkpoints、兩份 RSDC template、gen-rsdc-skill、gen-rsdc-app 與新的 `embed_views.py` 改好，各 step 的 CHANGES.md 都有一則。

### 2026-12-01

#### 當天摘要

- 更新 task
  - [[Task 158]] 已結案，[[Task 158.14]] 把規則編到 42，所以 Step 7 不用再等，新規則是 43。
- Step 7 `check_rsdc.py` 的規則 43
  - 2.9 每個 `— runs X` 的 `X` 要是 Dataflow 的 stage 或 `no stage`；原型對 13 份 RSDC 試過，拿掉引號、略過小寫開頭的條件後沒有誤報。
  - `test_check_rsdc.py` 加 8 個 case，71 個都通過；rule doc pair 走 chinese run 261201.28；另一個 session 的 `e59a8d02`（[[Task 177]]）帶走了其中幾個檔。
- Step 8 試跑與 check-skill
  - gen-rsdc-skill run 261201.1 與 gen-rsdc-app run 261201.2 都跑完，所有檢查最後 PASS；check-skill run 261201.1 到 261201.3 找到 1、4、2 個 issue。
  - 修正沒跟上的地方列成表 3、template 的問題列成表 4；共用 script 的問題開 [[Task 199]]，三個 skill 原本就有的 finding 開 [[Task 200]]、[[Task 201]]、[[Task 202]]。
- Step 9 表 3
  - `embed_views.py` 從 workspace root 讀相對路徑；gen-rsdc-app、gen-rsdc-skill 與 clean-checkpoints 照表 3 改，中文版走 chinese run 261201.30 到 261201.32。
- Step 10 表 4
  - 兩份 template 改 Defects 的寫法、粗體整句換行與 stage 太多時的寫法；規則 43 照標題找 CLI 或 HTTP API，也讀 skill 的寫法，75 個 case 都通過。
  - 先前以位置參數跑的 `check_parity.py` 沒有執行，改用 `--en`、`--tw`、`--keep` 重跑 6 個 twin，都是 0 failure。

#### 當天成果

- 狀態：進行中——Step 1 到 10 完成：表 3 與表 4 都已改；接著做 Step 11 的試跑。
- `check_rsdc.py` 有了規則 43，兩次試跑與三次 check-skill 的結果在表 3 與表 4，都已改好；另開 [[Task 199]] 到 [[Task 202]]。

### 2026-12-02

#### 當天摘要

- Step 11 再試跑
  - gen-rsdc-skill run 261202.1 與 gen-rsdc-app run 261202.1 都跑完，所有檢查最後 PASS；表 3 與表 4 的修正都成立。
  - 故意留的英文缺陷讓 chinese run 261202.1 在翻譯前停下，重跑的檢查寫進 `englishFix-1/`；software system 改名時 workspace 與 view 標題跟著改。
  - 5 個新缺口列成表 5；`open_viewer.py`、`save_step.py` 與 `update_dashboard.py` 的問題加進 [[Task 199]]。
- Step 12 表 5
  - 使用者先答了 8 題：N1 訊息列出三種寫法；N2 改成取代舊名；N3 README 全部補；N4 `englishFixes` 在最後存檔時一次寫；N5 chinese 停下並交回給呼叫者，只改 SKILL.md；不再試跑就結案；做完等使用者說 commit。
  - 規則 43 的訊息、gen-rsdc-app 的 SKILL pair 與 README pair、chinese 的 SKILL pair 照表 5 改；中文版走 chinese run 261202.3 到 261202.6，parity 與 verify 都是 0 failure。
  - 24 份 README 記錄的 `chinese/SKILL.md` 讀過後重記（封存的 imp-home 除外），4 個 README pair 重記 `check_rsdc.py`；12 個改到的 skill 的 `run_skill_checks.py` 都沒有 FAIL。

#### 當天成果

- 狀態：完成——表 1 的 15 項與試跑找到的表 3、表 4、表 5 都已改；Step 11 的再試跑證實表 3 與表 4 成立，表 5 由測試與檢查確認。
- 結論見「2. 結論」；後續的工作在 [[Task 199]] 到 [[Task 202]]。
