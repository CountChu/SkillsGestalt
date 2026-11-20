# Task 135 - 修正第二次沙盒測試看到的 gen-skill 與 template 問題

**Status**：
- 完成——表 1 的 7 項與表 4 的 5 個措辭問題都改好了，第三次沙盒測試通過；看到的 checker 缺陷併進 [[Task 128]]。

**Goal**：
- 修好第二次沙盒測試看到的 gen-skill 與兩份 template 的 7 個問題（表 1），中文版以 chinese skill 更新，宣告 template 的 README 重記。
- 在沙盒裡再測一次：重測的 skill 沒有缺少的標題，也沒有留下 placeholder，表 1 的問題不再出現。
- 修好第三次沙盒測試看到的措辭問題（表 4），以 STE、parity 與 `depends_on.py` 檢查。

**Raised**：
- 2026-11-15，[[Task 115]] 的第二次沙盒測試看到；使用者決定另開 task，讓 Task 115 結案。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 115]] - 修正沙盒測試找到的 gen-skill 與 SKILL-tmp.md 問題 | 在它的第二次沙盒測試看到這些問題，記在它的表 10。 |
| [[Task 128]] - 修正 check-skill run 261115.4 與沙盒測試找到的 7 個 checker 缺陷 | 第 4 項和準則 6.2 有關，使用者決定改 template，準則不動，它的缺陷 3 就算解決；第三次沙盒看到的 In Prompt 缺陷也併進它；gen-skill 也等它修好 checker 之後的重新檢查。 |

## 1. 背景

[[Task 115]] 照兩次沙盒測試修了 gen-skill、[SKILL-tmp.md](../skill-groups/common/templates/SKILL-tmp.md) 與 README-tmp.md。
第二次沙盒測試由 subagent 在 scratchpad 建一個最小的 Forge，以 gen-skill（沙盒的 run 261115.1）寫出拋棄式 skill `count-md-words`，再以 check-skill（沙盒的 run 261115.1）6 個 check 全做。
它通過 README 的要求，第一次的 check 6 那兩個 issue 也不見了，但又看到 7 個較小的問題，見表 1。
表 1 的行號是 Task 115 第二輪修改之後的 gen-skill SKILL.md。
那次的結果放在 scratchpad，之後不一定還在，所以要的內容都記在表 1。

## 2. 結論

- 表 1 的 7 個問題都照表 2 改好了，修法見表 3；第三次沙盒測試通過 README 的要求，check-skill 是 0 個 issue，第二次測試的三個 finding 都不見了。
- 第三次沙盒測試看到的 5 個措辭問題，照表 4 改好了，修法見表 5；使用者決定這些改完不再跑沙盒。
- 兩份 template 的 STE 檢查都是 PASS，中文版的 parity 檢查都通過，宣告兩份 template 的 7 份 README 都重記了。
- 第三次沙盒測試看到的 In Prompt 缺陷併進 [[Task 128]]；準則 6.2 不必改，Task 128 的缺陷 3 由本 task 改 template 解決。
- 沒有留下的問題。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 提出時的狀態

**表 1：第二次沙盒測試看到的 gen-skill 與 template 問題**

| # | 在哪裡 | 問題 | 那次的結果 |
| --- | --- | --- | --- |
| 1 | gen-skill Step 3 編輯 CONFIGURATION 的那一項（L224） | 沒說 MUST FOLLOW 已經連到的 report-md-rules.md 與 run-data-rules.md 要不要也列在 CONFIGURATION；SKILL-tmp.md 的 CONFIGURATION 沒有它們 | 兩份都列了，沒有 finding |
| 2 | gen-skill Step 1 的檔名樣式（L173 到 L175）與 Step 3（L207） | 檔名樣式裡 `{yymmdd}` 以外的值，例如 `{file}`，在哪裡定義、由哪一步找出、要不要存進 `step_0.yaml`，都沒說 | 在 CONFIGURATION 與 Step 0 各定義一次，check-skill 報準則 1.3 的 recommendation |
| 3 | gen-skill Step 3 的 Prompt Examples 與 Step 0（L240 到 L242、L249） | 沒要求說清楚每一種 Prompt 範例裡的輸入從哪裡取，包括用自然語言的 Prompt 3 | Step 0 只從斜線指令的下一行取輸入檔，check-skill 報準則 1.9 的 issue |
| 4 | gen-skill Step 5 的 Dataflow（L300）與 README-tmp.md 的範例 | 沒說從 `step_0.yaml` 出來的箭頭是什麼顏色；README-tmp.md 把它們都畫成黑色，但寫進 MD report 表頭的 invocation 與 run record 路徑也從 `step_0.yaml` 來，照準則 6.2 應該是藍色 | 照範例畫成黑色，check-skill 報準則 6.2 的 recommendation |
| 5 | gen-skill Step 3（L255） | Step 1 不寫 MD report 時，沒說由哪一步建立報告和它的表頭 | 寫成由 Step 2 依 report-md-rules.md 建立，沒有 finding |
| 6 | SKILL-tmp.md 的 Step 2 | 先寫 `result: completed`，之後才存 MD report | — |
| 7 | SKILL-tmp.md 的 MUST FOLLOW | 顯示路徑那一項要求 `run step 0` 也顯示 MD report 的路徑，但那時報告還沒寫出來 | — |

#### 使用者的決定

- 開始修改之前，分兩輪問了使用者 8 個問題，每一題都選建議的做法，見表 2。

**表 2：使用者的決定**

| # | 表 1 的項目 | 決定 |
| --- | --- | --- |
| 1 | 第 1 項 | 列：SKILL-tmp.md 的 CONFIGURATION 加上 Report rules 與 Run data rules 兩行；gen-skill 在沒有 MD report 時移除 Report rules 那一行 |
| 2 | 第 2 項 | 只在 Step 0：新 skill 的 Step 0 找出這個值，存進 `step_0.yaml`；其他地方只用它的名稱 |
| 3 | 第 3 項 | Step 0 要說明每個輸入在每一種 Prompt 範例裡的位置，包括 Prompt 3 |
| 4 | 第 4 項 | 改 template 與 gen-skill：README-tmp.md 範例中 `step_0.yaml` 到 Step 1 改成藍色；gen-skill 寫明進到「把存著的值寫進 record」的 step 是藍色；準則 6.2 不動，[[Task 128]] 的缺陷 3 就算解決 |
| 5 | 第 5 項 | gen-skill Step 3 加一句：第一個保留 `Save the MD report file` 的 step 建立報告與它的表頭 |
| 6 | 第 6 項 | Step 1 與 Step 2 的 `Add this step to the run record` 都移到最後 |
| 7 | 第 7 項 | 報告檔還不存在時，只顯示 run record 的路徑 |
| 8 | 沙盒測試 | 改完再跑一次，6 個 check 全做 |

#### 修改

- 照表 2 改了 SKILL-tmp.md、README-tmp.md 與 gen-skill 的 SKILL.md，每一項的修法見表 3。
- 兩份 template 以 `check_ste.py --ste` 檢查，verdict 都是 PASS：SKILL-tmp.md 第一次用了不認可的 yet，拿掉了；README-tmp.md 的圖例那一段變成 8 句，超過一段 6 句的上限，把 `step_0.yaml` 那幾句獨立成一條，並在技術用字加上 canonical skill invocation 與 header。
- 中文版以 chinese 的 run 261115.34 到 261115.37 更新，`check_parity.py` 與 `--verify` 都通過。
- 宣告兩份 template 的 7 份 README 都重記：gen-skill 的 README 全部重記，另外 6 份與它們的 5 份中文版以 `depends_on.py record --target` 只重記這兩行。

**表 3：表 1 每一項的修法**

| # | 修法 | 改的地方 |
| --- | --- | --- |
| 1 | CONFIGURATION 加上 Report rules 與 Run data rules；沒有 MD report 時移除 Report rules | SKILL-tmp.md 的 CONFIGURATION、gen-skill Step 3 |
| 2 | 新增一項：檔名樣式中 `{yymmdd}` 以外的每一個值，由 Step 0 的一項找出、存進 `step_0.yaml`，只有那一項說明它是什麼 | gen-skill Step 3 |
| 3 | 每個輸入都要說明它在每一種 Prompt 範例裡的位置 | gen-skill Step 3 |
| 4 | 範例 Dataflow 的 `step_0.yaml` 到 Step 1 改成藍色，圖例另起一條說明原因；gen-skill Step 5 寫明藍色與黑色 | README-tmp.md、gen-skill Step 5 |
| 5 | 第一個保留 `Save the MD report file` 的 step 建立報告與它的表頭 | gen-skill Step 3 |
| 6 | `Add this step to the run record` 移到 Step 1 與 Step 2 的最後，`result: completed` 在存好報告之後才寫 | SKILL-tmp.md 的 Step 1、Step 2 |
| 7 | 報告檔還不存在時，例如 `run step 0` 之後，只顯示 run record 的路徑 | SKILL-tmp.md 的 MUST FOLLOW |

#### 第三次沙盒測試

- 由 subagent 沿用第二次的設定，在 scratchpad 再建一個最小的 Forge 當沙盒，寫出 `count-md-words`；這次 Step 1 不寫報告，由 Step 2 寫。
- gen-skill（沙盒的 run 261115.1）8 個 step 都跑完，Step 7 的結束碼是 0；README 要的檢查都通過。
- 表 3 的修法都照預期出現：CONFIGURATION 有兩份 rules；`{file}` 只在 Step 0 定義；Step 0 說明每種 Prompt 範例的輸入在哪裡；`step_0.yaml` 進到寫報告表頭的 Step 2 是藍色，進 Step 1 是黑色；由 Step 2 建立報告；每個 step 都以 `Add this step to the run record` 結尾；`run step 0` 之後只顯示 run record 的路徑。
- check-skill（沙盒的 run 261115.1）6 個 check 全做，0 個 issue、3 個 recommendation：準則 2.6 那一個來自 [[Task 128]] 的缺陷 6，另兩個是這個拋棄式 skill 自己的用詞。
- 第二次測試的三個 finding 都不見了：準則 1.9 的 Prompt 3 輸入、準則 1.3 的 `{file}` 定義兩次、準則 6.2 的箭頭顏色。
- 這次又看到 5 個很小的措辭問題，見表 4；也看到 1 個新的 checker 缺陷：掃描器把句首的 In 與 Prompt 連成名稱 In Prompt，列成 term 的變體。
- 使用者決定：先 commit 已經做好的修改；表 4 在本 task 修，改完不再跑沙盒；In Prompt 的缺陷併進 [[Task 128]]。

**表 4：第三次沙盒測試看到的措辭問題**

| # | 問題 | 使用者的決定 |
| --- | --- | --- |
| 1 | gen-skill 新增的「找出檔名的值」那一項沒說放在 Step 0 的哪裡；Run Number 在輸入之後才取得，那時還不能寫 `step_0.yaml` | 改成由 `step_0.yaml` 那一項列出並存這個值 |
| 2 | gen-skill 說寫進報告表頭的 canonical skill invocation 來自 `step_0.yaml`，template 卻沒說它存在哪 | SKILL-tmp.md 的 `step_0.yaml` 那一項與 README-tmp.md 的圖例都列出 canonical skill invocation |
| 3 | 「第一個保留 `Save the MD report file` 的 step 建立報告」沒說要寫進那個 step | 寫明在那個 step 裡說它建立報告 |
| 4 | SKILL-tmp.md 的 Step 0 在 `Add this step to the run record` 之後還有一句 | 把那一句移到它之前 |
| 5 | Step 0 在寫出 run record 之前就停下時，沒有 run record 的路徑可顯示 | template 的「顯示路徑」那一項加一句：這種 run 不顯示路徑，只告訴使用者停在哪裡 |

#### 照表 4 修改

- 照表 4 改了 SKILL-tmp.md、README-tmp.md 與 gen-skill 的 SKILL.md，每一項的修法見表 5。
- SKILL-tmp.md 第一次有兩句超過 STE 的長度上限，改短之後兩份 template 的 verdict 都是 PASS。
- 中文版以 chinese 的 run 261116.1 到 261116.4 更新，`check_parity.py` 與 `--verify` 都通過。
- 宣告兩份 template 的 7 份 README 都重記了；clean-checkpoints 的 README 另有 chore-rules.md 與 task-rules.md 兩項是 CHANGED，在這之前就是。
- commit 這一批之前，發現 `dashboard/task-summary.md` 被另一個 session 寫成 0 bytes；本 task 的 commit 以 HEAD 加上自己的那一列為 blob，commit 之後再從 HEAD 還原 working tree 的這份檔；另一個 session 還沒 commit 的列，例如 [[Task 132]] 的子 task，要由它自己補回。

**表 5：表 4 每一項的修法**

| # | 修法 | 改的地方 |
| --- | --- | --- |
| 1 | 找出檔名的值那一項只找出它，由 `step_0.yaml` 那一項列出並存它 | gen-skill Step 3 |
| 2 | `step_0.yaml` 那一項列出 canonical skill invocation；圖例也列出它 | SKILL-tmp.md 的 Step 0、README-tmp.md |
| 3 | 第一個存報告的 step 要在自己的文字裡寫明它建立報告 | gen-skill Step 3 |
| 4 | Step 0 的 `Add this step to the run record` 自成最後一項，在 MD report 那一句之後 | SKILL-tmp.md 的 Step 0 |
| 5 | 寫出 run record 之前就停下的 run 不顯示路徑，只告訴使用者停在哪裡 | SKILL-tmp.md 的 MUST FOLLOW |

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 先讀 gen-skill 的 [README.md](../skill-groups/common/skills/gen-skill/README.md) 與 [skill-writing.md](../skill-groups/common/rules/skill-writing.md)；SKILL-tmp.md 與 README-tmp.md 是共用的 STE template，先列出改法，請使用者確認。
  2026-11-15 做完，見表 2。
- ✅ Step 2 - 照表 1 修 gen-skill 與兩份 template，中文版以 chinese skill 更新；改了 template，宣告它的 7 份 README 要讀過後重記。
  2026-11-15 做完，見表 3。
- ✅ Step 3 - 在沙盒裡再測一次：以 `/gen-skill` 寫一個拋棄式 skill，以 `/check-skill` 檢查它，再刪掉沙盒。
  2026-11-15 做完，見「第三次沙盒測試」一節。
- ✅ Step 4 - 照表 4 修 gen-skill 與兩份 template，改完以 STE、parity 與 `depends_on.py` 檢查，不再跑沙盒。
  2026-11-16 做完，見表 5。

## 5. 驗證

- 沙盒裡重測的 skill 沒有缺少的標題，也沒有留下 placeholder，表 1 的問題不再出現。
- 兩份 template 的 `check_ste.py --ste` 是 PASS；`check_parity.py` 沒有 `[FAIL]`；`depends_on.py check` 都是 UNCHANGED。

## 6. 知識

—

## 7. 日誌

### 2026-11-15

#### 當天摘要

- 提出
  - 提出：[[Task 115]] 的第二次沙盒測試看到 7 個問題，使用者決定另開 task。
- 改 template 與第三次沙盒測試
  - 開始：問了使用者 8 個問題（表 2），照表 3 改了兩份 template 與 gen-skill，重記宣告它們的 7 份 README；第三次沙盒測試通過，見第 3 章。

#### 當天成果

- 狀態：尚未開始——第二次沙盒測試看到的 7 個 gen-skill 與 template 問題都還沒改。

### 2026-11-16

#### 當天摘要

- 先 commit 表 1 的修改
  - 使用者決定先 commit 表 1 的修改；第三次沙盒看到的 5 個措辭問題記在表 4，在本 task 修，不再跑沙盒；In Prompt 的 checker 缺陷併進 [[Task 128]]。
  - 表 1 的修改 commit 成 `51007b8`，只在本機。
- 結案
  - 結案：照表 4 改好 5 個措辭問題（表 5），檢查都通過；見第 2 章。

#### 當天成果

- 狀態：進行中——表 1 的 7 項改好了，第三次沙盒測試通過；它看到的 5 個措辭問題（表 4）正在改。
