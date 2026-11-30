# Task 175 - 釐清 Task 161.4 兩次試跑記下的 15 個不清楚之處

**Status**：
- 進行中——Step 1 到 6 完成：15 個不清楚之處的決定在表 2，clean-checkpoints、兩份 RSDC template、gen-rsdc-skill、gen-rsdc-app 與新的 `embed_views.py` 已改；接著等 [[Task 158.14]] 的 session 停手做 Step 7，再做 Step 8 的試跑與 check-skill。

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
| [[Task 158.14]] - check_rsdc.py 現有的檢查加上編號，寫進 rule doc 與 test | 它改同一份 `check_rsdc.py`；本 task 的 Step 7 等它與 [[Task 158.7]] 的 session 停手再做。 |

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
15 項都已和使用者談好，決定記在表 2，8 個 step 中的前 6 個已完成，相關的 skill、template（寫新文件時照抄的樣板）與一支新的 script（自動處理檔案的小程式）都已改好。
剩下 Step 7 是在檢查程式 `check_rsdc.py` 加一條新規則，但另一個工作階段正在改同一支程式，要等它停手才能做。
之後的 Step 8 是再試跑兩個 skill，並用 check-skill（檢查 skill 的 skill）各檢查一次，確認改動有效。
一句話：試跑發現的 15 個不清楚之處已大多改好，只等另一邊停手後補上最後一條檢查規則並重新試跑驗收。

## 2. 結論

—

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
| 3 | `check_rsdc.py` 加規則 4：2.9 的 "runs X" 的 X 是 2.4 的 stage 或 "no stage"，否則 FAIL | Step 7 |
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

## 4. 要做的

- ✅ Step 1 - 收集資料、問完問題之後再寫清楚。
- ✅ Step 2 - clean-checkpoints（#13、#15）：`clean_checkpoints.py` 與 docstring、`test_clean_checkpoints.py` 加一個 case、`SKILL.md`、README 照 When the Skill Is Changed；CHANGES.md 加一則。
- ✅ Step 3 - 兩份 RSDC template（#4、#10、#11、#12）：`RSDC-Skill-System-tmp.md` 與 twin、`RSDC-App-tmp.md` 與 twin；CHANGES.md 加一則。
- ✅ Step 4 - gen-rsdc-skill 的 SKILL pair 與 README pair（#4、#6、#7、#8、#9）。
- ✅ Step 5 - gen-rsdc-app 的 SKILL pair 與 README pair（#1、#2）。
- ✅ Step 6 - 新的 `embed_views.py` 與 test（#5），gen-rsdc-skill 與 gen-rsdc-app 的 SKILL pair 與 README pair 用它；CHANGES.md 加一則。
- ⬜ Step 7 - `check_rsdc.py` 的規則 4（#3）：rule doc pair、`test_check_rsdc.py`，重記 7 份 README；CHANGES.md 加一則。
  等 [[Task 158.7]] 與 [[Task 158.14]] 的 session 停手再做。
- ⬜ Step 8 - Step 7 做完之後一起跑：gen-rsdc-skill 對一個小 skill 的副本試跑、gen-rsdc-app 對一個小 app 的副本試跑，再對 clean-checkpoints、gen-rsdc-skill 與 gen-rsdc-app 各跑一次 `/check-skill`。
- 每個 step 改完跑 `run_skill_checks.py <skill>`。

## 5. 驗證

- 15 個不清楚之處各有決定，要改的都已改，結果記在「日誌」。
- `check_tasks.py` 通過。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-27

#### 當天摘要

- 開 task
  - 從 [[Task 161.4]] Step 4 的兩次試跑開出，收 15 個跟 STE 無關的不清楚之處，列成表 1。

#### 當天成果

- 狀態：尚未開始——15 個不清楚之處已列在表 1，還沒有收集資料。

### 2026-11-28

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### Step 1 收集資料與問使用者

- 一個 subagent 唯讀收集 15 項的位置、缺了什麼與選項，寫成「收集的資料」。
- 分四輪問了使用者 16 題，決定寫成表 2；「要做的」寫成 Step 2 到 7。
- Related 加 [[Task 158.3]]、[[Task 158.7]] 與 [[Task 158.14]]。

#### Step 2 clean-checkpoints

- `clean_checkpoints.py` 沒有 `tasksDir` 與 `taskSummary` 時用 `tasks` 與 `dashboard/task-summary.md`（#15）；docstring 跟著改。
- `test_clean_checkpoints.py` 加一個 case：沒有這兩個 key 的 workspace 也保留開著的 task 提到的 item；16 個 case 都通過。
- SKILL.md 的 description、Open task、Clean item 與 Step 0 寫明預設的位置與不含副檔名的名稱（#13）；README 的相依樹記下新的預設；CHANGES.md 加一則。
- `run_skill_checks.py clean-checkpoints` 沒有 FAIL；`config.shared.yaml` 與 chore 檔不用改，寫在 commit message 裡。

#### Step 3 兩份 RSDC template

- skill template 與 twin：template 連結的位置與刪掉 `> Version:`（#4）、2.1 的 `{PERSON}`（#12）、2.1 與 2.9 的自己的位置（#10）、2.6 的預設值（#11）。
- app template 與 twin：2.1 的 `{PERSON}` 與 2.6 的預設值；收集資料時說 app template 已有 person 一列，讀了才知道沒有，使用者再選了兩份都加。
- 兩份的 `check_parity.py` 是 0 failure，`check_ste.py --ste` 是 PASS；`run_skill_checks.py` 沒有 FAIL，`check_rsdc.py` 的 CHANGED 是 [[Task 158.14]] 的改動。
- CHANGES.md 加一則。

#### Step 4 gen-rsdc-skill

- SKILL pair：7 處範例改成 `{skillGroups[<group>]}`（#6）；component 取自 C4 model，一個可以執行幾個 stage，role 名稱只在有不只一支程式時給（#9）；讀舊名稱與 `contextNames` 加上 store（#8）；Step 6 也把 `workspace` 與 view 的標題改成 system name，id 與 view key 保留（#7）；template 的連結緊接在 `> [[data-types]]` 之下（#4）。
- README pair 的 Step Purposes 跟著寫 store 與 workspace、view。
- 兩個 pair 的 `check_parity.py` 是 0 failure，`run_skill_checks.py` 沒有 FAIL；試跑與 `/check-skill` 等 Step 6 改完 gen-rsdc-skill 再一起做。

#### Step 5 gen-rsdc-app

- SKILL pair 的 Step 2：讀 software system 的 id 與名稱，表多一列，名稱不是 app name 時先列出 app name，`step_2.yaml` 加 `systemName`（#2）。
- SKILL pair 的 Step 4：chinese 在翻譯之前報出英文半邊的缺陷時讓它停下，修好後重跑 RSDC Checker 與 STE 檢查，再跑 chinese；結果寫進 `step_4.yaml` 的 `englishFixes`，`step_3.yaml` 不動（#1）。
- README pair 的 Overview 與 Files Each Step Uses 跟著改；兩個 pair 的 `check_parity.py` 是 0 failure，`run_skill_checks.py` 沒有 FAIL。
- lint 的規則 9 對新句子「Step 3 嵌入的 view」給 WARN：它只說流程，照規則保留。

#### Step 6 embed_views.py

- 新的 `common/scripts/embed_views.py`：把 mermaid block 裡的 `{VIEW:<key>}` 換成 view 檔的內容；沒有 view 檔或不在 mermaid block 裡時什麼都不寫，以 1 結束。
- `test_embed_views.py` 7 個 case 都通過；把 UnitConv173-RSDC 的 5 個 view 換回 placeholder 再跑一次，結果與原檔一字不差。
- gen-rsdc-skill 的 Step 7 與 gen-rsdc-app 的 Step 3 改成寫 placeholder、再跑它，兩個 SKILL pair 加 **View Embedder** 這個 term；兩個 README pair 的相依樹、Files Each Step Uses 與檔頭引用區記下它。
- 四個 pair 的 `check_parity.py` 是 0 failure，`run_skill_checks.py` 沒有 FAIL；CHANGES.md 加一則。
- 使用者決定：兩次試跑與三次 `/check-skill` 等 Step 7 做完再一起跑，寫成 Step 8。
