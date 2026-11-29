# Task 129 - 修正 check-skill run 261115.7 找到的 3 個 checker 缺陷

**Status**：
- 完成——3 個缺陷都已改；check-skill run 261118.20 重新檢查 c4、check-skill 與 gen-skill，3 個缺陷都沒有再出現，Skills Dashboard 有三個 skill 這次的結果；這次另找到的 checker 缺陷記在表 6，由 [[Task 145]] 修。

**Goal**：
- 修好 check-skill run 261115.7 找到的 3 個 checker 缺陷，每個缺陷一個 commit，CHANGES.md 各加一條。
  - 缺陷 1：step 重述它讀的 reference 也判成 issue（準則 4.4）。
  - 缺陷 2：`TERM_DEF` 把一行兩個粗體 term 讀成兩個。
  - 缺陷 3：準則 6.5 也讀 step 的文字，找 step 需要、卻沒有 step 或 script 寫出的資料。
- 以 `/check-skill c4, check-skill, gen-skill` 6 個 check 全做重新檢查：3 個缺陷不再出現，Skills Dashboard 有 c4 的結果。

**Raised**：
- 2026-11-15，[[Task 126]] 以 check-skill run 261115.7 檢查新的 c4 skill 時，報告另外列出 3 個 checker 缺陷；使用者決定另開 task。

**Depends on**：
- [[Task 127]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 126]] - 建立 c4 skill：讀 RSDC 畫出 C4 model，用 Structurizr 看圖 | 在它的 check-skill run 261115.7 找到這 3 個缺陷；c4 的那幾處由它修好。 |
| [[Task 127]] - 給 check-skill 一個審核頁，在頁面上選要套用的 item | 給 check-skill 加審核頁，也改 check-skill 的 SKILL.md、README 與 `scan_skill.py`；本 task 等它完成才動手。 |
| [[Task 128]] - 修正 check-skill run 261115.4 與沙盒測試找到的 7 個 checker 缺陷 | 修 check-skill run 261115.4 找到的另一個 checker 缺陷，也改 check-skill 的準則；2026-11-18 已完成，不再和本 task 同時改這些檔案。 |
| [[Task 138]] - 修正 check-skill run 261118.1 找到的 2 個 checker 缺陷 | 修 check-skill run 261118.1 找到的 2 個 checker 缺陷，已完成。 |
| [[Task 140]] - 修正 check-skill run 261118.4 找到的 3 個 checker 缺陷 | 修 check-skill run 261118.4 找到的 3 個 checker 缺陷，尚未開始；做第 5 項重新檢查時，避開它正在改的檔案。 |
| [[Task 145]] - 修正 check-skill run 261118.20 找到的 7 個 checker 缺陷 | 修本 task 的 run 261118.20 另找到的 7 個 checker 缺陷（表 6）。 |

## 1. 背景

[[Task 126]] 新增 c4 skill，以 check-skill run 261115.7 檢查它，6 個 check 全做（run 由 subagent 跑，沒有讓使用者挑 check）。
那次報告除了 c4 的 14 個 item，還列出 3 個 checker 缺陷。
checker 缺陷是 check-skill 自己的問題：它讓 check 漏判或誤判，但不計入任何 skill 的 finding。
check-skill 不寫 MD report，那次的報告只在對話裡，所以重點寫在第 3 章的表裡；c4 的行號是 commit `016239b` 的，check-skill 的行號是 commit `dae804c` 的。

## 2. 結論

- 3 個 checker 缺陷都已改（表 2 到表 4），每個缺陷一個 commit，CHANGES.md 各加一條。
- check-skill run 261118.20（2026-11-18）以 6 個 check 重新檢查 c4、check-skill 與 gen-skill：3 個缺陷都沒有再出現（表 1）；細節在「收集的資料」的「2026-11-18 重新檢查」。
- 那次 run 的 Step 5 更新了 vault 的 Skills Dashboard，c4 這次有了結果。
- 三個 skill 的 entry 只報告，沒有套用；這次另找到 7 個 checker 缺陷（表 6），由 [[Task 145]] 修。

**表 1：run 261118.20 重新檢查的結果**

| Skill | Verdict | Task 129 的 3 個缺陷 | 主要的 entry |
| --- | --- | --- | --- |
| c4 | ❌ 5 個 issue、4 個 recommendation | 1、3 沒有再出現；2 沒有被驗到（c4 沒有一行在破折號之前有兩個粗體 term） | 4.1、4.2：Step 1、Step 2 重述 c4-modeling-rules.md；6.1、6.2：Step 5、6 要用的資料沒有 step 寫出 |
| check-skill | ❌ 2 個 issue | 3 個都沒有再出現 | 1.1：三個 step 寫 scripted-versus-not 的回答；4.1：Step 3 重述 checking criteria |
| gen-skill | ❌ 4 個 issue | 3 個都沒有再出現；缺陷 2 另以 `term_def` 直接測 `- **RSDC** and **RSDC twin** —`，讀出兩個 label | 4.1–4.3：Step 3、Step 5 重述 skill-writing.md 與 DFD.md；6.1：Dataflow 沒畫 `--config` 讀的 `config.yaml` |

**表 2：缺陷 1 與使用者定下的做法（2026-11-15，兩輪提問）**

| # | 問題 | 決定 |
| --- | --- | --- |
| 1 | 放在哪一條準則 | 放寬準則 4.4，不另開新準則；README 已寫 4.4 要讀 step 遵循的 reference，README 與 `scan_skill.py` 都不必改 |
| 2 | 嚴重度 | step 寫出 reference 規則的條件與結果，不論與 reference 相同或相反都是 issue |
| 3 | 不報的情形 | 只寫出 reference 的名稱，或寫 reference 沒有的、step 自己的工作 |
| 4 | 修法 | 把副本換成一句讓 agent 遵循該 reference 的話，不能只刪掉 |
| 5 | 例子 | 用 c4 修正前的 Step 1 與 c4-modeling-rules.md |
| 6 | 收尾 | CHANGES.md 加一條；缺陷 1 自己一個 commit |

**表 3：缺陷 2 與使用者定下的做法（2026-11-15）**

| # | 問題 | 決定 |
| --- | --- | --- |
| 1 | 改哪幾處 | `TERM_DEF` 的 5 處都改：glossary 條目、`terminology`、`terms_defined_in_configuration`、`undefined_names`、`working_dir` |
| 2 | 怎麼讀 | 不用 regex，寫一個 parser `term_def`，回傳每個 label、最後一個 label 之後的位置與破折號之後的位置 |
| 3 | 兩個 term 之間 | 任何文字都可以：破折號之前的每個 `**…**` 都是一個 term |
| 4 | 分隔符 | 照舊：最後一個 term 之後是空白，再接 `-` 或 em dash |
| 5 | 續行 | 一行定義的每個 term 都接上續行，共用同一段定義文字 |
| 6 | 測試 | 只在 scratchpad 測，不在 repo 加測試檔 |

**表 4：缺陷 3 與使用者定下的做法（2026-11-15，兩輪提問）**

| # | 問題 | 決定 |
| --- | --- | --- |
| 1 | 範圍 | 也讀每個 step 的區段，比對它所用的每一項資料與寫出者說它寫了什麼；寫出者是 script 時讀那支 script |
| 2 | 嚴重度 | step 使用、卻沒有 step 或 script 寫出的項目是 issue |
| 3 | 例子 | c4 修正前的 Step 4 與只有每個 view 元素數目的 `check.json` |
| 4 | 跟著改的檔 | SKILL.md 與 twin 的 Step 3 表的 check 6 列、README.md 與 twin 的 Files Each Step Uses 多一行 `reads for criterion 6.5` |
| 5 | 收尾 | CHANGES.md 加一條；缺陷 3 自己一個 commit；重新檢查（要做的第 5 項）另外做 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 提出時的狀態

**表 5：run 261115.7 找到的 checker 缺陷**

| # | 在哪裡 | 缺陷 | 例子 |
| --- | --- | --- | --- |
| 1 | check 4，checking-criteria.md:184 的準則 4.4 | 沒有準則判一個 step 重述它所讀的 reference 的規則，而且說法和 reference 相反；4.4 只判 glossary 的條目重述規則 | c4 修正前的 Step 1 寫「每個 RSDC component 都變成它 container 的一個 component」，它讀的 c4-modeling-rules.md 卻寫「只有一個 RSDC component 的 container 沒有 component」；那次只能「比照 4.4」報成 item 4.6 |
| 2 | scan_skill.py:331 到 :335 的 `terms_defined_in_configuration`，用 :65 的 `TERM_DEF` | 一行有兩個粗體 term 時，`TERM_DEF` 的 `(.+?)` 從第一個 `**` 吃到最後一個 `**` 之前，讀成一個 term | c4 SKILL.md:58 的 `- **RSDC** and **RSDC twin** — the files that the prompt names.` 被讀成一個 term「RSDC** and **RSDC twin」 |
| 3 | check 6，checking-criteria.md:283 的準則 6.5，以及 scan_skill.py:676 的 `dataflow.unsourced_data` | `unsourced_data` 只看 DFD 圖上沒有來源的節點；step 需要、但沒有任何 step 或 script 產生的資料，不在任何 fact 裡 | c4 修正前的 Step 4 要找出沒出現在任何 view 的元素，但 `check.json` 只有每個 view 的數目；那次是讀文字才找到（item 6.4） |

- c4 的這 3 處在 [[Task 126]] 已照 item 4.6(c)、6.4(a) 修好，所以重新檢查 c4 時，缺陷 1 與 3 要另找例子，或在 scratchpad 做一份還原的副本來測。
- 那次 run 的 Step 5 沒有更新 vault 的 Skills Dashboard：subagent 跑 `update_dashboard.py` 被權限擋下，run record 寫 `result: stopped`、`stopped_at: step_5`。

#### 重新檢查

- 以 `/check-skill c4, check-skill, gen-skill` 跑 run 261118.20，6 個 check 全做；每個 skill 由一個 subagent 跑 Step 3，結果在對話與審核頁 `http://127.0.0.1:8792/261118.20/`，共 15 個 entry。
- 準則 4.4 在三個 skill 都報出 step 重述它遵循的 reference 的規則（c4 4.1–4.3、check-skill 4.1、gen-skill 4.1–4.3）：這些 step 寫在準則放寬之前。
  gen-skill 的 subagent 注意到 run 261118.4 時準則已經放寬，卻沒報這三處：準則涵蓋了，報不報仍看 agent 是否逐行讀 step。
- 準則 6.5 在 c4 靠讀 step 與 `check_dsl.py`、`open_viewer.py` 找到 6.1 與 6.2，`unsourced_data` 是空的。
- 使用者決定只報告、不套用 entry。
- Step 5 的 Skills Dashboard 變化：c4 的 Verdict 由 ❌ 1 · 2 變成 ❌ 5 · 4，check-skill 由 ⚠️ 0 · 2 變成 ❌ 2 · 0 並清掉 needs check，gen-skill 由 ✅ 0 · 0 變成 ❌ 4 · 0。
  這些升高是準則放寬之後新報出的副本，不是 skill 變差。
- run record 的 Step 3 卡在寫 run record 的 script（Dropbox 鎖住檔案），停掉後重跑；Step 3 的結束時間取最後一份 subagent 結果寫出的時間 23:07:25。

**表 6：run 261118.20 另找到的 checker 缺陷（由 [[Task 145]] 修）**

| # | 在哪裡 | 缺陷 | 例子 |
| --- | --- | --- | --- |
| 1 | 準則 4.4 | 不判 `# MUST FOLLOW` 的一項重述它遵循的 reference | c4 SKILL.md:96-103 與 c4-modeling-rules.md；gen-skill SKILL-tw.md:89-90 與 skill-writing.md |
| 2 | 準則 4.4 | 沒說「它遵循的 reference」是否包含 step 交出工作的另一個 skill，或 MUST FOLLOW 要整個 run 遵循的檔 | gen-skill SKILL-tw.md:353 重述 chinese skill；SKILL-tw.md:246、253 與 run-data-rules.md 相同 |
| 3 | `scan_skill.py` 的 variant | 把引號中另一份文件的 heading 讀成 term 的 variant | c4 SKILL.md:236、242 的「Updating a Workspace File」 |
| 4 | 沒有準則 | script 文字中的 step 編號不和 SKILL.md 比對 | c4 `open_viewer.py:2` 寫 Step 5，執行它的是 Step 6 |
| 5 | 沒有準則 | CONFIGURATION 寫的 Working Dir 內容不和 script 實際寫的檔比對 | c4 SKILL.md:69 說 `check.json` 附有指令輸出，`check_dsl.py` 卻寫進 4 個 `.txt` |
| 6 | 準則 1.11 與 `readme_content_in_skill_md` | 不認 SKILL.md 裡 scripted-versus-not 的粗體句 | check-skill SKILL.md:305、346、505；run 261118.14、261118.18 也遇到，只記在 [[Task 24]] |
| 7 | 準則 1.13 | 只讀 README.md 的 header quote，不讀 reference 的 | check-skill checking-criteria.md:3 的 [[README-tmp]] 是 CHANGED，沒有報出 |

- 也再遇到 [[Task 140]] 的缺陷 1、2（check-skill 與 gen-skill）與缺陷 3（gen-skill）；這三個由 Task 140 修，不列在表 6。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 等 [[Task 127]] 完成，再讀 check-skill 的 [README.md](../skill-groups/common/skills/check-skill/README.md)，照 When the Skill Is Changed 一起改；中文版照 [chinese](../skill-groups/common/skills/chinese/SKILL.md) skill 更新。
- ✅ Step 2 - 缺陷 1：在「放寬準則 4.4，也判 step 重述並違反它讀的 reference」與「新增一條準則」之間選一個；先列出要改的文字請使用者確認。
- ✅ Step 3 - 缺陷 2：改 `TERM_DEF`，讓一行兩個粗體 term 讀成兩個，例如 `- **A** and **B** —` 讀出 A 與 B；在 scratchpad 以 c4 SKILL.md 測。
- ✅ Step 4 - 缺陷 3：只改準則 6.5 的文字，寫明也要讀 step 的文字，找 step 需要、但沒有 step 或 script 產生的資料；不改掃描器。
- ✅ Step 5 - 改完之後，以 `/check-skill c4, check-skill, gen-skill` 6 個 check 全做，確認 3 個缺陷不再出現；這次的 Step 5 也補上 c4 在 Skills Dashboard 的結果。

## 5. 驗證

- check-skill README 列的檢查都通過：`check_parity.py` 沒有 `[FAIL]`，`depends_on.py check` 都是 UNCHANGED，掃描器的檢查都過。
- 掃描 c4 時，`terms_defined_in_configuration` 列出 RSDC 與 RSDC twin 兩個 term。
- 重新檢查的報告沒有再列出表 5 的缺陷，Skills Dashboard 有 c4 這次的結果。
  結果：run 261118.20 的三份 subagent 報告都說 3 個缺陷沒有再出現；缺陷 2 由 gen-skill 的 subagent 直接以 `term_def` 測過；Dashboard 的 c4 列日期是 2026-11-18。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 準則放寬之後重新檢查，Dashboard 的數字會升高：新報出的是放寬之前就有的副本，不是 skill 變差。
- 表 6 的 7 個 checker 缺陷是 check-skill 的問題，由 [[Task 145]] 修。

## 7. 日誌

### 2026-11-15

#### 當天摘要

- 提出
  - 開 task：記下 check-skill run 261115.7 的 3 個 checker 缺陷；兩輪提問定下另開 task、依賴 Task 127、缺陷 1 做時再決定、缺陷 3 只改準則、重新檢查 c4、check-skill 與 gen-skill 並補上 Skills Dashboard。
- 缺陷 1
  - 缺陷 1：與使用者討論後放寬準則 4.4（表 2），checking-criteria.md 與 twin 各加 4 行，CHANGES.md 加一條；`check_parity.py` 0 failure，reformat 不改動任何一行。
- 缺陷 2
  - 缺陷 2：`scan_skill.py` 拿掉 `TERM_DEF`，改用 parser `term_def`（表 3）；scratchpad 的 12 個測試都過；改前改後對 common 的 25 個 skill 掃描，只有 c4 的 `terms_defined_in_configuration` 從「RSDC** and **RSDC twin」變成 RSDC 與 RSDC twin，check-skill 的差異只是 `scan_skill.py` 自己的行號；`depends_on.py check` 對 README.md 是 8 個 UNCHANGED。
- 缺陷 3
  - 缺陷 3：準則 6.5 加 3 行（表 4），SKILL.md、README.md、checking-criteria.md 與 3 份 twin 一起改，CHANGES.md 加一條；`check_parity.py` 3 對都是 0 failure，reformat 不改動這 6 個檔；同一時間別的 session 改著 check-skill 的 twin 與 gen-skill，所以只 stage 本 task 的行。

#### 當天成果

- 狀態：進行中——3 個缺陷都已改：準則 4.4 也判 step 重述它遵循的 reference 的規則，`scan_skill.py` 以 parser `term_def` 讀出一行的每個粗體 term，準則 6.5 也讀每個 step 的文字與寫出資料的 script；還要以 check-skill 重新檢查 c4、check-skill 與 gen-skill。

### 2026-11-18

#### 當天摘要

- 第 1 項打勾
  - 「4. 要做的」第 1 項打勾：[[Task 127]] 已完成，三個缺陷都照 check-skill 的 README 改了。
- 更新相關 task
  - 「6. 與其他 task 的關係」：[[Task 128]] 改成已完成，加上 [[Task 138]] 與 [[Task 140]]。

#### 當天成果

- 狀態：進行中——3 個缺陷都已改：準則 4.4 也判 step 重述它遵循的 reference 的規則，`scan_skill.py` 以 parser `term_def` 讀出一行的每個粗體 term，準則 6.5 也讀每個 step 的文字與寫出資料的 script；還要以 check-skill 重新檢查 c4、check-skill 與 gen-skill。

### 2026-11-19

#### 當天摘要

- 結案
  - 「4. 要做的」第 5 項打勾：記下 check-skill run 261118.20 的結果（表 1、表 6），寫結論、驗證與知識三章，Status 改成完成。
- 開 Task 145
  - 開 [[Task 145]] 修表 6 的 7 個 checker 缺陷，表 6 與相關的句子改成「由 Task 145 修」。

#### 當天成果

- 狀態：完成——3 個缺陷都已改；check-skill run 261118.20 重新檢查 c4、check-skill 與 gen-skill，3 個缺陷都沒有再出現，Skills Dashboard 有三個 skill 這次的結果；這次另找到的 checker 缺陷記在表 6，由 [[Task 145]] 修。

### 2026-11-27

#### 當天摘要

- 改格式
  - 表號照表格在檔案中的位置重編，內文引用的表號跟著改（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——3 個缺陷都已改；check-skill run 261118.20 重新檢查 c4、check-skill 與 gen-skill，3 個缺陷都沒有再出現，Skills Dashboard 有三個 skill 這次的結果；這次另找到的 checker 缺陷記在表 6，由 [[Task 145]] 修。
