# Task 184 - 修正 Task 181 的試跑與 check-skill 找到的既有問題

**Status**：
- 完成——表 1 的 23 項都已決定：14 項由本 task 改好，8 項已由別的 task 解決，第 9 項部分改好、部分轉給 [[Task 55]]、部分不處理；check-skill 多了判準 1.24 與 1.3 的一句。

**Goal**：
- 表 1 的每一項都決定改不改，要改的就改。
  - 改 skill 時照它 README 的 When the Skill Is Changed，並跑它的檢查；改 script 時跑它的 test。

**Raised**：
- 2026-11-30，Task 181 的 Step 6 試跑 gen-skill、對 gen-skill、imp-app 與 check-skill 跑 check-skill，找到一些在 Task 181 之前就有的問題；使用者決定另開本 task

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 181]] - 用 script 找 skill 與 chore 的位置 | 本 task 的項目來自它 Step 6 的試跑與 check-skill；它只修了它自己造成的四項。 |
| [[Task 217]] - CONFIGURATION 的名字改用檔名：評估後修改 | 它改了 gen-skill 的 Step 3 與 SKILL-tmp.md，Step saver 改名為 **save_step.py**；第 20 項跟著改名。 |
| [[Task 221]] - 修正 SKILL-tmp.md 與 README-tmp.md 的 2 個缺口：run record 的圖例與接續 run 的 run step N | 它讓 SKILL-tmp.md 預設沒有 `run step N`，解決了第 4 項。 |
| [[Task 162]] - imp-app 拿掉 MD report，歷史合併進 History.md | 它的 `edcbfae8` 讓 imp-app 的 description 從 1018 字元變成 1097 字元；它已完成，所以這一項記在本 task。 |

## 1. 背景

- [[Task 181]] 的 Step 6：一個 subagent 在 clone 裡用 gen-skill 寫出 zz-trial，所有檢查都 PASS，並記下 gen-skill 原本就不清楚的 6 處；另一個 subagent 對 gen-skill、imp-app 與 check-skill 跑 check-skill，run 是 261129.1、261130.1 與 261130.2。
- 報告與 review page 在 `checkpoints/check-skill/261129.1/`、`261130.1/` 與 `261130.2/`。

**表 1：要處理的事**

| # | 來源 | 事 |
| --- | --- | --- |
| 1 | imp-app check-skill 1.5，issue | description 有 1097 字元，超過 skill loader 的 1024 上限，skill 會被略過 |
| 2 | imp-app check-skill 4.1，issue | `SKILL.md` L94 wireframe pair 的條目重述 `assets/Wireframe-tmp.md` L12 |
| 3 | gen-skill 試跑 | `SKILL.md` L145–156：一行的「name: description」prompt，L155 說問使用者，L156 說忽略其他寫法 |
| 4 | gen-skill 試跑 | `SKILL.md` L253：刪掉 Prompt 2 之後，Prompt 3 要不要改號——已由 [[Task 221]] 解決：template 不再有 `run step 0` 的 Prompt 2 |
| 5 | gen-skill 試跑 | `SKILL.md` L246–247：沒有 step file 的 skill，step saver 那一行怎麼改寫 |
| 6 | gen-skill 試跑 | `SKILL.md` L305 與 L246：沒有 Working Dir 時 `run-data-rules.md` 留不留 |
| 7 | gen-skill 試跑 | `SKILL.md` L308：`save_step.py` 要不要記進 header quote |
| 8 | gen-skill 試跑 | `SKILL.md` L370：twin 是 `no` 時，讀 twin 的開頭要跳過 |
| 9 | check-skill 的 recommendation | gen-skill 7 項、imp-app 5 項、check-skill 4 項中，不是 Task 181 造成的 |
| 10 | checker defect | `scan_skill.py` 的 `unused_terms` 不看 `# CONFIGURATION` 的 term |
| 11 | checker defect | 沒有判準比對 step 的標題與它做的事 |
| 12 | checker defect | imp-app 的 `lint_skill.py` 規則 13 把 `reverse-K-…` 寫法的兩個檔誤報；`__init__.py` 被列成缺少的 script |
| 13 | script 缺陷 | check-skill 的 `update_dashboard.py` 把 `dashboard/skills.md` 的圖例寫成一行，md-style 的規則 1 會擋下；[[Task 181]] commit 前用 `reformat_md.py` 改回四行 |
| 14 | [[Task 186]] 試寫 gen-skill | `SKILL-tmp.md` 的 Step 0 有 `{skillGroups.common}` 與 `{skillGroups.{SKILL_GROUP}}`，group 是 common 時變成重複的兩個，gen-skill 沒說要合併 |
| 15 | [[Task 186]] 試寫 gen-skill | gen-skill 的 header quote「Always」清單沒有 `save_step.md`，但每個 skill 的 MUST FOLLOW 都連到它，也執行 `obsidian_link.py`；reduce-md 有記，c4 沒有 |
| 16 | [[Task 186]] 試寫 gen-skill | gen-skill 的 Step 5 說刪「the `check_parity.py` check」，但 `README-tmp.md` 只有樹中 SKILL-tw 那一行提到它 |
| 17 | [[Task 186]] 試寫 gen-skill | `README-tmp.md` 的「It also shows a step that reads the data that a subsequent step writes.」，圖中沒有這種箭頭時 gen-skill 沒說要刪；TERMINOLOGY 的 Handoff file 也沒有點名 |
| 18 | [[Task 186]] 試寫 gen-skill | README 的 header quote 用 Markdown 連結，chinese 的 `scan_md.py` 找不到 template 的固定譯句，`README-tmp-tw.md` 的譯句要手動照抄 |
| 19 | [[Task 186]] check-skill run 261130.3 | 既有 skill 的 CONFIGURATION 仍列只有一個 step 用的工具（gen-skill、reduce-md，其他 skill 多半也是）；判準 1.3 是否要補「只有一個 step 用的工具不放這裡」一起決定 |
| 20 | [[Task 186]] check-skill run 261130.3 | gen-skill：**save_step.py**（[[Task 217]] 之前叫 Step saver）放在 TERMINOLOGY；沒有 Working Dir 卻有 run-data-rules 的 Obey 行；Step 3 與 5 照 skill-writing.md 卻沒有 Obey 行；CONFIGURATION 的四個名稱 step 不用 |
| 21 | [[Task 186]] check-skill run 261130.3 | reduce-md：Dataflow 的 `S4 --> TWIN` 應是雙向（issue）；「target file 與 twin」那一行是定義；Step 4 不用 **Skill checks** 名稱；`test_reduce_md.py` 沒在 SKILL.md 提到 |
| 22 | [[Task 186]] check-skill run 261130.3 | checker 缺陷：`unused_terms` 不看 CONFIGURATION 的名稱（同第 10 項）；判準 1.16 沒把 `test_*.py` 當例外；check-skill 說不產出 step file，`save_step.py` 卻寫了 |
| 23 | 本 task 第一批的 gen-skill 試跑 | Working Dir 是 `none` 時，gen-skill 沒說 README 的 `step_0.yaml`（step 表、Files Each Step Uses 的樹、圖例）怎麼改，Dataflow 的藍色箭頭也只假設有 `step_0.yaml` |

### 白話說明

另一個 task 在試用 skill（給 AI agent 照著做的一份操作說明）與檢查工具時，順便發現了 13 個早就存在的問題。
例如 imp-app 這個 skill 的簡介太長，超過系統的字數上限，會被直接略過；有些說明寫得不清楚，檢查程式也有誤報。
這些問題不是那個 task 造成的，所以另開這個 task，逐項決定要不要改、怎麼改。
目前還沒開始，只把 13 項列在表 1，還沒問使用者，也還沒改任何檔。
下一步是查清楚每一項現在怎麼寫、提出建議的改法，再逐項問使用者。
一句話：把試用時發現的 13 個舊問題逐項問清楚，該改的就改。

## 2. 結論

- 表 1 的 23 項分四批問完、改完；每項的結果見表 3，每批的 commit 見表 2。
  - 第一批改 gen-skill 與 README-tmp.md 的說明，chinese 的 `scan_md.py` 也認得 README 的 template；第二批改 gen-skill、check-skill 與 reduce-md 的個別問題。
  - 第三批給 check-skill 加判準 1.24 Step titles，並照它改了 3 個 step 標題；第四批改 imp-app、判準 1.3，與沒有 step file 時的 README。
  - 第一、四批與 1.24 都由 subagent 試跑或試用；試跑找到的說明不清楚之處一併改了。
- 留下的問題：
  - 改了 README-tmp.md，記錄它的各份 README 的 header 顯示 CHANGED；與第 9 項一起由 [[Task 55]] 的巡檢處理。
  - `scan_md.py` 認得 README 的 template 之後，有 twin 的 README 會報出與 README-tmp-tw.md 譯法不同的行，例如 reduce-md 有 2 行；下次改到那些 README 時由 chinese skill 的 parity 提醒。
  - imp-app 的 description 已 1020 字元，第 9 項中的 3.1 放不下，不處理。

**表 2：四批與 commit**

| 批 | 項目 | 改了什麼 | Commit |
| --- | --- | --- | --- |
| 第一批 | 3、5、7、8、14、15、16、17、18 | gen-skill 與 README-tmp.md 的說明；`scan_md.py` 與 `test_scan_md.py`；試跑另找到的 4 處 | cdc3bcbc |
| 第二批 | 20、21 | gen-skill 與 check-skill 的 **save_step.py** 搬到 CONFIGURATION；gen-skill 的 MUST FOLLOW 與 Step 6；reduce-md 的 Dataflow 與 CONFIGURATION | 0b5fd482 |
| 第三批 | 11 | 判準 1.24 Step titles；照它改 gen-skill Step 1、reduce-md Step 3 與 Step 4 的標題 | e2fc5f1f、c67a219f |
| 第四批 | 9、19、23 | imp-app 的兩句；判準 1.3 的一句；gen-skill Step 5 寫明沒有 step file 時的 README 與 Dataflow | 46f3fdaa |

**表 3：23 項的結果**

| 結果 | 項目 |
| --- | --- |
| 本 task 改好 | 3、5、7、8、11、14、15、16、17、18、19、20、21、23 |
| 已由別的 task 解決 | 1、2、4、6、10、12、13、22 |
| 部分改好、部分轉給 [[Task 55]]、部分不處理 | 9 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 表 1 每一項在現在的檔裡怎麼寫，以及建議的改法。

### 收集的資料

- 2026-12-05 一個 subagent 讀現在的檔重查 22 項，結果見表 4；本 session 抽查了第 1 項與第 3 項的行，相符。

**表 4：22 項的現況**

| # | 狀態 | 由誰解決或重疊 | 建議 |
| --- | --- | --- | --- |
| 1 | 已解決 | [[Task 213]] 的 cb97dc7f，1020 字元 | 不用改；只剩 4 字元的空間 |
| 2 | 已解決 | [[Task 182]] 的 reduce-md run 261130.2 | 不用改 |
| 3 | 還在 | — | gen-skill L139 與 L140 互相衝突：讀得出名字時請使用者確認，讀不出才問；刪 L140 |
| 4 | 已解決 | [[Task 221]] 的 50dec398 | 不用改 |
| 5 | 還在 | — | 沒有 step file 時，save_step.py 那一行拿掉「writes the step files」 |
| 6 | 已解決 | [[Task 186]] | 不用改；gen-skill 自己沒照做，見第 20 項 |
| 7 | 還在 | 同第 15 項 | 和第 15 項一起決定 |
| 8 | 還在 | — | Step 7 讀 twin 的開頭，加上「Step 1 要了 twin 時」 |
| 9 | 部分 | [[Task 213]]、[[Task 214]]、[[Task 217]]；header 的部分是 [[Task 55]] 的範圍 | 16 項中 7 項已解決；還在的是 3 份 README 與 checking-criteria.md 的 header CHANGED、imp-app 1.4 的兩句、imp-app 3.1 的 STE（空間不夠）、save_step.py 放 TERMINOLOGY（併入第 20 項） |
| 10 | 已解決 | [[Task 199]] | 不用改 |
| 11 | 部分 | [[Task 156]] 相近 | 沒有判準比對 step 的標題與它做的事；加一條 criterion，或併入 Task 156 |
| 12 | 已解決 | [[Task 214]] 的 506e65e9 | 不用改 |
| 13 | 已解決 | [[Task 199]] | 不用改 |
| 14 | 還在 | — | gen-skill 說明 group 是 common 時合併重複的 `{skillGroups.common}` |
| 15 | 還在 | 同第 7 項 | header quote 的 Always 清單加 save_step.md，obsidian_link.py 跟著 MD report；README-tmp.md 也加 |
| 16 | 還在 | — | Step 5 改成刪「SKILL-tw 分支與它的 check_parity.py 行」 |
| 17 | 還在 | — | 圖中沒有「讀後面 step 寫的資料」的箭頭時刪 README-tmp.md L44；Step 3 點名 Handoff file |
| 18 | 還在 | — | chinese 的 `scan_md.py` 的 `template_pair()` 也認 Markdown link 的 `*-tmp.md` |
| 19 | 變了 | [[Task 140]] 相近 | gen-skill 已有規則；先決定 Step 0 的存在檢查算不算「用」，再在 criterion 1.3 加一句 |
| 20 | 部分 | — | **save_step.py** 仍在 TERMINOLOGY（check-skill、asd-ste、imp-app 也不在 CONFIGURATION）；gen-skill L59 的 run-data-rules Obey 行要刪；缺 skill-writing.md 的 Obey 行；Step 6 沒用 **chinese/SKILL.md** |
| 21 | 部分 | — | reduce-md README 的 `S4 --> TWIN` 改雙向；SKILL.md L57 是定義，刪掉 |
| 22 | 已解決 | [[Task 199]]、[[Task 214]] | 不用改 |
| 23 | 還在 | — | 要設計沒有 step file 的 Dataflow；之後另問 |

- 依類別還要問的：gen-skill 與 template 的說明是第 3、5、7、8、14、15、16、17、18 項；個別 skill 是第 20、21 項；checker 只剩第 11 項；未決定的規則是第 9、19 項；第 1 項已解決，不用問。

### 要問使用者的問題

- ✅ 表 1 的每一項改不改、怎麼改；做法與四批都已問。

### 使用者的回答

- 做法：
  - 一個 subagent 讀現在的檔，逐項回報還在、已解決或變了，以及建議改法；不重跑 check-skill。
  - 第 9 項只查 run 261129.1、261130.1 與 261130.2 的舊建議還在不在，只問還在的。
  - 已被別的 task 修好的標成已解決；別的未完成 task 在修同一件事的，轉給它。
  - 先做第 1 項，再依類別：gen-skill 與 template 的說明、個別 skill、checker、未決定的規則。
  - 依類別分批問，每批至少 5 題，問完就做那一類。
  - 每一類一個 commit，第 1 項單獨一個；有 twin 的用 chinese skill，Forge 要做事時才加 CHANGES.md entry。
  - 每批跑 `run_skill_checks.py` 與相關的 test；全部做完，對改過的 skill 只跑受影響的 check-skill check。
- 第一批，gen-skill 與 template 的說明（2026-12-11，在 [[Task 232]] 的試用頁 explain-findings run 261210.1 上問，9 題都選建議）：
  - 第 3 項：刪 gen-skill L140「Ignore any other prompt shape」；別的寫法讀得出名字與描述時請使用者確認，讀不出才問。
  - 第 5 項：gen-skill Step 3 加一句，沒有 step file 時拿掉「writes the step files」；template 不動。
  - 第 7 與 15 項：gen-skill 的 Always 加 save_step.md，obsidian_link.py 跟著 MD report；README-tmp.md 與 twin 的 header 也加；既有 README 不補。
  - 第 8 項：Step 7 改成讀 SKILL.md、README.md，以及 Step 1 要了 TW twins 時的 twin。
  - 第 14 項：gen-skill Step 3 說 group 是 common 時全部用 `{skillGroups.common}`，SKILL-tmp.md L97 只留一個。
  - 第 16 項：Step 5 改成「the SKILL-tw branch of the fenced tree, with its check_parity.py line」。
  - 第 17 項：沒有「讀後面 step 寫的資料」的箭頭時刪 README-tmp.md L44；Step 3 的 TERMINOLOGY 點名 Handoff file。
  - 第 18 項：chinese 的 `scan_md.py` 的 `template_pair()` 也認 `-tmp.md` 結尾的 Markdown link，挑與檔名相配的那個；加 test。
  - 驗證：改完在 clone 裡用 gen-skill 寫一個沒有 step file、沒有 twin 的 zz-trial，試完刪掉。
- 第一批的做法（2026-12-11，6 題都選建議）：
  - 3 個 step，最後一個 commit；試跑找到的問題一併修好。
  - 第 3 項：別的寫法讀得出名字與描述時，顯示出來請使用者確認；讀不出才問。
  - 第 18 項：Markdown link 的 template 檔名去掉 `-tmp` 要與檔名相同；沒有相配的就當作沒有 template。
    `[[xxx-tmp]]` 的認法不變。
  - 第 18 項的 test 新寫 `test_scan_md.py`，只測 `template_pair()`。
  - 試跑由 subagent 在 scratchpad 的暫時 clone 做，不 commit，試完刪掉 clone。
  - 不加 CHANGES.md 的一則，commit message 寫 No Forge change。
- 第二批，個別 skill（7 題都選建議）：
  - 第 20 項：gen-skill 與 check-skill 的 **save_step.py** 從 TERMINOLOGY 搬到 CONFIGURATION；gen-skill 刪 MUST FOLLOW 的 run-data-rules 那一行，加一行 Obey skill-writing.md；Step 6 改用 **chinese/SKILL.md**。
  - 第 21 項：reduce-md README 的 `S4 --> TWIN` 改成 `TWIN <--> S4`；刪 SKILL.md CONFIGURATION 的「target file and twin」那一行。
  - 2 個 step，最後一個 commit；twin 用 chinese；跑 `run_skill_checks.py`；不加 CHANGES.md。
- 第三批，checker（6 題都選建議）：
  - 第 11 項：在這一批加一條判準，放在 checking-criteria.md §1 的最後，1.24 Step titles；Task 156 照舊另外做。
  - 雙向比對：標題說了 step 沒做的事，或 step 的主要動作（寫檔、commit、問使用者）標題沒提；一律 recommendation。
  - 不加 scanner 的 fact，只靠讀 step 的內容。
  - 驗證：一個 subagent 對 gen-skill 與 reduce-md 只照 1.24 讀，找到的列出來問使用者；判準有誤報就修判準。
  - 加一則 CHANGES.md，一個 commit；twin 用 chinese。
  - 1.24 找到的 3 處標題（5 題都選建議）：gen-skill `Step 1 - Ask the choices of the new skill`，reduce-md `Step 3 - Make the Review Page` 與 `Step 4 - Cut the Lines and Commit`；寫到舊標題的地方都改，twin 用 chinese；舊的 run record 與 checkpoints 不改；Task 184 加一個 step，一個 commit，不加 CHANGES.md。
- 第四批，未決定的規則與第 23 項（6 題都選建議）：
  - 第 9 項：3 份 README 與 checking-criteria.md 的 header CHANGED 轉給 [[Task 55]]；imp-app 1.4 的兩句照 check-skill 的 fix 改；imp-app 3.1 不處理，description 已 1020 字元，放不下。
  - 第 19 項：Step 0 只檢查檔在不在，不算「用」；判準 1.3 加一句，只有一個 step 用的工具列在 CONFIGURATION 是 recommendation；既有 skill 下次改時再補。
  - 第 23 項：gen-skill Step 5 寫明 Working Dir 是 `none` 時拿掉 README 的 `step_0.yaml`，Dataflow 用一個 one-run data 旗形「Parsed inputs」，沒有藍色箭頭時拿掉 `linkStyle` 與它的圖例。
  - 第 23 項再由 subagent 在暫時 clone 試跑 zz-trial；一個 commit；加 CHANGES.md 的一則。
- 試跑另找到 gen-skill 的 6 處：使用者不想再被問，說「繼續」，照建議做——改 4 處，Working Dir 是 `none` 時 README 與 Dataflow 怎麼改的 2 處列成表 1 的第 23 項，之後另問。

## 4. 要做的

- ✅ Step 1 - 第一批：改 gen-skill 的 SKILL.md（第 3、5、7、8、14、15、16、17 項）與 README-tmp.md 的 header 與 L44；用 chinese 改 twin；跑 `run_skill_checks.py gen-skill`。
- ✅ Step 2 - 第一批：chinese 的 `scan_md.py` 的 `template_pair()` 認 Markdown link（第 18 項）；新寫 `test_scan_md.py`；跑 test 與 `run_skill_checks.py chinese`。
- ✅ Step 3 - 第一批：subagent 在暫時 clone 用 gen-skill 寫沒有 step file、沒有 twin 的 zz-trial；修好找到的問題；Task 184 記結果；一個 commit。
- ✅ Step 4 - 第二批：gen-skill 與 check-skill 的第 20 項；用 chinese 改 twin；跑 `run_skill_checks.py`。
- ✅ Step 5 - 第二批：reduce-md 的第 21 項；用 chinese 改 twin；跑 `run_skill_checks.py`；Task 184 記結果；一個 commit。
- ✅ Step 6 - 第三批：checking-criteria.md 加 1.24 Step titles；用 chinese 改 twin；加 CHANGES.md 的一則；跑 `run_skill_checks.py check-skill`。
- ✅ Step 7 - 第三批：subagent 對 gen-skill 與 reduce-md 只照 1.24 讀；有誤報就修判準；Task 184 記結果；一個 commit；找到的不符列出來問使用者。
- ✅ Step 8 - 第三批：照 1.24 改 3 個 step 標題（gen-skill Step 1，reduce-md Step 3 與 Step 4），寫到它們的地方與 twin 一起改；一個 commit。
- ✅ Step 9 - 第四批：imp-app 1.4 的兩句；判準 1.3 加一句；gen-skill Step 5 寫明沒有 step file 時的 README 與 Dataflow；twin 用 chinese；第 9 項的 header 部分記進 [[Task 55]]。
- ✅ Step 10 - 第四批：subagent 在暫時 clone 試跑 zz-trial，只看 README；修好找到的問題；加 CHANGES.md 的一則；一個 commit。

## 5. 驗證

- 表 1 的每一項都有決定，要改的都已改；改過的 skill 再跑一次 check-skill，沒有新的 issue。
  - 結果：每批都跑了 `run_skill_checks.py`，沒有 FAIL；`test_scan_md.py` 與 `test_check_parity.py` 都 PASS；每個 twin 的 parity 都 PASS。
  - 結果：gen-skill 由 subagent 在暫時 clone 試跑兩次，判準 1.24 試用在 gen-skill 與 reduce-md。
  - 結果：改過的 skill 不再跑 check-skill：使用者決定以上面的檢查與試跑代替，因為 check-skill 花費大。

## 6. 知識

### 適合寫成新 topic

#### 用試跑驗證 skill 說明的改動

- 做法：
  - 改了 skill 的說明之後，在暫時 clone 裡讓一個 subagent 照改過的說明做一次，不讓它 commit。
  - 給它全部的回答，讓它不必問使用者；只請它看改過的那幾點，並回報哪裡要自己猜。
  - 它要猜的地方就是說明沒寫清楚的地方：照它的做法把說明寫明確。
- 注意：
  - 試跑的人沒看過改動的理由，才看得出說明夠不夠清楚。
  - 檢查 script 只看得出格式，看不出 agent 照說明做得對不對。
- 來源：
  - [[Task 184]] 的第一批與第四批試跑 gen-skill，第三批試用判準 1.24。

### 適合併進現有 topic

—

### 不算知識

- gen-skill、check-skill、reduce-md、imp-app 與 chinese 的各句改動，見表 2。

## 7. 日誌

### 2026-11-30

#### 當天摘要

- 建立 task
  - 由 [[Task 181]] 的 Step 6 開出：使用者決定既有的問題另開本 task；imp-app 的 description 原本要記在 [[Task 162]]，但它已完成，所以記在本 task。
- 收到 Task 186 的項目
  - [[Task 186]] 的 Step 8 試寫 gen-skill 並對 gen-skill 與 reduce-md 跑 check-skill，把不是它造成的問題記成表 1 的第 14 到 22 項。
  - [[Task 186]] 縮短了 gen-skill 的 Step 3 並改了 `SKILL-tmp.md`，第 3 到 8 項的行號與內容要重看。

#### 當天成果

- 狀態：尚未開始——由 [[Task 181]] 的 Step 6 開出，表 1 列了要處理的事，還沒問使用者，也還沒改任何檔。

### 2026-12-04

#### 當天摘要

- 照 Task 217 與 Task 221 更新
  - 表 1 的第 4 項已由 [[Task 221]] 解決：SKILL-tmp.md 預設沒有 `run step N`，不再有 `run step 0` 的 Prompt 2，gen-skill 也不再刪它；這一列留著，加上註記。
  - 第 20 項的 Step saver 在 [[Task 217]] 改名為 **save_step.py**，它仍在 gen-skill 的 TERMINOLOGY，沒有 Working Dir 卻有 run-data-rules 的 Obey 行也還在。
  - [[Task 217]] 與 [[Task 221]] 又改了 gen-skill 的 Step 3 與 `SKILL-tmp.md`，第 3 到 8 項的行號與內容開始做時要重看；Related 加上這兩個 task。

#### 當天成果

- 狀態：尚未開始——由 [[Task 181]] 的 Step 6 開出，表 1 列了要處理的事，還沒問使用者，也還沒改任何檔。
- commit：afb7d656。

### 2026-12-05

#### 當天摘要

- 問做法
  - 使用者說「開始處理 184，先問」；問了兩輪 8 題，使用者都選了建議，回答記在「使用者的回答」。
  - 派一個 subagent 只讀檔，重查表 1 的 22 項現況。
  - 結果記在表 4：10 項已由別的 task 解決，第 1 項也是，所以先問 gen-skill 與 template 的說明。

#### 當天成果

- 狀態：進行中——重查完表 1 的 22 項：10 項已由別的 task 解決，其餘依類別分批問；下一批是 gen-skill 與 template 的說明。
- commit：0b596c54。

### 2026-12-11

#### 當天摘要

- 問第一批
  - 第一批 9 題先用臨時的 HTML 問；使用者要通用的 review page，開了 [[Task 232]]。
  - 在 explain-findings run 261210.1 的頁面上答完，9 題都選建議。
- 第一批的做法與 Step 1、Step 2
  - 問了做法 6 題，都選建議。
  - Step 1：gen-skill 的 SKILL.md 改了第 3、5、7 與 15、8、14、16、17 項；README-tmp.md 的 header quote 加 `obsidian_link.py` 與 `save_step.md`；chinese run 261211.1 與 261211.2 改了 twin。
  - Step 2：`scan_md.py` 的 `template_pair()` 也認相配的 `-tmp.md` Markdown link；新寫 `test_scan_md.py`；chinese run 261211.3 與 261211.4 改了 twin。
- Step 3 開始
  - subagent 在 scratchpad 的暫時 clone 試跑 gen-skill。

#### 當天成果

- 狀態：進行中——第一批 gen-skill 與 template 的說明 9 題已問完，都選建議；下一步是照回答改這一批。
- commit：51feac5b（第一批的回答）；Step 1 與 Step 2 的改動留到第一批的 commit。

### 2026-12-12

#### 當天摘要

- 第一批收尾
  - subagent 在暫時 clone 試跑 gen-skill，7 個點都 OK；它另找到 6 處，改了 4 處，2 處列成第 23 項。
  - commit cdc3bcbc。
- 第二批：個別 skill
  - 問了 7 題；改 gen-skill、check-skill 與 reduce-md 的第 20、21 項；commit 0b5fd482。
- 第三批：checker
  - 問了 6 題；加判準 1.24，subagent 試用後修掉 4 種誤報；commit e2fc5f1f。
  - 又問 5 題，照 1.24 改 3 個 step 標題；commit c67a219f。
- 第四批：未決定的規則與第 23 項
  - 問了 6 題；改 imp-app、判準 1.3 與 gen-skill Step 5；header CHANGED 轉給 [[Task 55]]。
  - subagent 試跑沒有 step file 的 README，照它要猜的 3 處把說明寫明確；commit 46f3fdaa。
- 結案
  - 問了 5 題：結論加表 2 與表 3，原本的表 2 改成表 4，內容不改，寫一個新 topic，留下的問題只寫在結論，check-skill 不再跑。

#### 當天成果

- 狀態：完成——表 1 的 23 項都已決定：14 項由本 task 改好，8 項已由別的 task 解決，第 9 項部分改好、部分轉給 [[Task 55]]、部分不處理；check-skill 多了判準 1.24 與 1.3 的一句。
- commit：cdc3bcbc、0b5fd482、e2fc5f1f、c67a219f、46f3fdaa，與結案的 commit。
