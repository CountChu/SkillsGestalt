# Task 184 - 修正 Task 181 的試跑與 check-skill 找到的既有問題

**Status**：
- 進行中——重查完表 1 的 22 項：10 項已由別的 task 解決，其餘依類別分批問；下一批是 gen-skill 與 template 的說明。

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

### 白話說明

另一個 task 在試用 skill（給 AI agent 照著做的一份操作說明）與檢查工具時，順便發現了 13 個早就存在的問題。
例如 imp-app 這個 skill 的簡介太長，超過系統的字數上限，會被直接略過；有些說明寫得不清楚，檢查程式也有誤報。
這些問題不是那個 task 造成的，所以另開這個 task，逐項決定要不要改、怎麼改。
目前還沒開始，只把 13 項列在表 1，還沒問使用者，也還沒改任何檔。
下一步是查清楚每一項現在怎麼寫、提出建議的改法，再逐項問使用者。
一句話：把試用時發現的 13 個舊問題逐項問清楚，該改的就改。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 表 1 每一項在現在的檔裡怎麼寫，以及建議的改法。

### 收集的資料

- 2026-12-05 一個 subagent 讀現在的檔重查 22 項，結果見表 2；本 session 抽查了第 1 項與第 3 項的行，相符。

**表 2：22 項的現況**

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

- 依類別還要問的：gen-skill 與 template 的說明是第 3、5、7、8、14、15、16、17、18 項；個別 skill 是第 20、21 項；checker 只剩第 11 項；未決定的規則是第 9、19 項；第 1 項已解決，不用問。

### 要問使用者的問題

- 🔄 表 1 的每一項改不改、怎麼改；做法已問。

### 使用者的回答

- 做法：
  - 一個 subagent 讀現在的檔，逐項回報還在、已解決或變了，以及建議改法；不重跑 check-skill。
  - 第 9 項只查 run 261129.1、261130.1 與 261130.2 的舊建議還在不在，只問還在的。
  - 已被別的 task 修好的標成已解決；別的未完成 task 在修同一件事的，轉給它。
  - 先做第 1 項，再依類別：gen-skill 與 template 的說明、個別 skill、checker、未決定的規則。
  - 依類別分批問，每批至少 5 題，問完就做那一類。
  - 每一類一個 commit，第 1 項單獨一個；有 twin 的用 chinese skill，Forge 要做事時才加 CHANGES.md entry。
  - 每批跑 `run_skill_checks.py` 與相關的 test；全部做完，對改過的 skill 只跑受影響的 check-skill check。

## 4. 要做的

- ⬜ Step 1 - 收集資料、問完問題之後，再寫成清楚的 step。

## 5. 驗證

- 表 1 的每一項都有決定，要改的都已改；改過的 skill 再跑一次 check-skill，沒有新的 issue。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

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

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 問做法

- 使用者說「開始處理 184，先問」；問了兩輪 8 題，使用者都選了建議，回答記在「使用者的回答」。
- 派一個 subagent 重查表 1 的 22 項現況，只讀檔。
- subagent 重查完 22 項，結果記在表 2：10 項已由別的 task 解決，第 1 項也是，所以先問 gen-skill 與 template 的說明。
