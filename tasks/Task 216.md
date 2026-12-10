# Task 216 - 修正 check-skill run 261203.4 到 261203.6 找到的 3 個 checker 誤判與 2 個 criterion 空白

**Status**：
- 完成——6 件都修好：scan_skill.py 的 3 個誤判與 1 個重複不再出現，criterion 1.4、1.15、1.19、6.5、skill-writing.md 與 data-types.md 補上規則。

**Goal**：
- check-skill 改掉 run 261203.4 到 261203.6 找到的 3 個 checker 誤判。
  - criterion 1.4 與 6.5 補上目前沒有規則的情況。

**Raised**：
- 2026-12-03，Task 214 的 Step 6 驗證時，Step 5 新加的 fact 帶出 3 個誤判，另有 2 個 criterion 沒有規則

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 214]] - 修正 check-skill 的 checker 缺陷、save_step.py 的 run 檢查，與 imp-app、c4 實跑找到的問題 | 它的 Step 5 加了這些 fact，Step 6 的 check-skill run 找到這些誤判。 |
| [[Task 207]] - 修正 check-skill run 261202.3 與 Task 206 找到的 6 個 checker 缺陷 | 也是 check-skill 的 checker 缺陷，可以一起修。 |

## 1. 背景

- [[Task 214]] 的 Step 6 對 imp-app、c4 與 check-skill 跑 check-skill run 261203.4、261203.5 與 261203.6，找到 3 個 checker 誤判：
  - `scan_skill.py` 的 `step_saves` 只看一行有沒有提到 step saver，所以把 check-skill SKILL.md:250 算成 Step 2 的一次存檔，帶 `last` 與 `stopped`；那一行只是在描述 `step_saves`。
  - `named_data_files` 只比對檔名，不認得定義成那個檔的 term：check-skill 的 `facts.yaml`、`entries.json`、`review.html` 與 `review-status.json` 都顯示沒有 step 寫它們；imp-app SKILL.md:212 的 `{command}-{K}-…` 也沒有展開。
  - `script_step_references` 沒有把另一份文件分開：它列出 `scan_skill.py:1389` 的「Step 5 where Step 6」，那是 docstring 裡 c4 的例子。
- 2 個 criterion 空白：
  - 6.5 沒有規則處理同一個 skill 上一次 run 寫的 record，例如 c4 的 **previous run**；6.6 對 command 路由有例外，6.5 沒有。
  - 1.4 沒說一個 step 不用 step saver、在 run record 手寫 `result: stopped` 的停止路徑怎麼判。
- 1 個小問題：`paths_after_configuration` 把 imp-app SKILL.md:568 列了兩次。

### 白話說明

check-skill 是檢查 skill 寫得對不對的工具，Task 214 給它加了幾個新的檢查資料，驗證時發現其中 3 個會看錯。
另外有 2 種情況，檢查規則還沒說怎麼判。
一句話：修好 check-skill 新檢查資料的 3 個誤判，並補上 2 條規則的空白。

## 2. 結論

- scan_skill.py 的 3 個誤判修好：`step_saves` 只認三種存檔的行，`named_data_files` 不列工具、文件、twin 與 `step_{N}.yaml`，`script_step_references` 不列雙引號緊貼的 `"Step N"`。
- 2 個 criterion 空白補上：criterion 6.5 與 data-types.md 把上一次 run 的 record 算成這次 run 的 external input；criterion 1.4 把 step 自己寫 run record 算成 issue。
- skill-writing.md 多一條規則：script 寫出另一個 skill 或文件的 step 時，放在雙引號之間。
- 重複列出的問題修好：`paths_after_configuration` 與 `names_after_configuration` 同一行完全相同的筆只留一筆。
- 別名的情況已由 [[Task 217]] 解決，本 task 不做。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 每個誤判在 `scan_skill.py` 的哪個函式、會影響哪些 skill，以及 1.4 與 6.5 要怎麼補。

### 收集的資料

- 6 件事的白話說明與原文：[[Task 220]] 的 explain-findings run 261204.1 的 `findings.html`。
- 第 1 件，`step_saves`（`scan_skill.py` 約 704–741 行）：只要一行提到 save_step.py 或 step saver 就算存檔。
  - 重掃 common 的 20 個 skill，算成存檔但不是的行有 9 行：check-skill:250 的說明（還被當成有 `--last` 與 `--stopped`），asd-ste:218 的說明，gen-skill:228 與 252 寫給新 skill 的指示，asd-ste:231、gen-rsdc-app:185 與 imp-app:343 是 Step 0 的路徑，gen-rsdc-app:353 與 imp-app:433 是只有 `--next-k` 的指令。
  - 只認加粗的 **save_step.py** 或 **step saver**、帶 `--new-run` 或 `--step` 的指令，與 asd-ste 的「- Save `step_N.yaml` with save_step.py」三種行時，剛好去掉這 9 行，沒有一個 step 變成沒有存檔；只認前兩種時，asd-ste 的 Step 1 到 7 會變成沒有存檔。
- 第 2 件，`named_data_files`（約 744–775 行）：重掃後有 21 個檔名沒有 step 寫。
  - 15 個是 skill-groups 裡的工具或文件，例如 `lint_skill.py`、`gate.md`、`hooks.md`；3 個是 twin，例如 `X-RSDC-tw.md`；1 個是 `step_{N}.yaml`。
  - 2 個是 imp-app:212 的 `{command}-{K}-{what}.yaml` 與 `{command}-{K}-server.log`：把 `{X}` 當萬用字時，對到 Step 2 與 Step 4 的 `reverse-{K}-…` 與 `test-{K}-…`。
  - 別名的情況：[[Task 217]] 把 `# CONFIGURATION` 的名字改成檔名之後，已經沒有。
- 第 3 件，`script_step_references`：重掃 20 個 skill 的 script，誤判只在 check-skill 的 checker：scan_skill.py 5 筆（L41、L706、L1415 兩筆、L1571），lint_skill.py 2 筆（L202、L295），說的都是被檢查的 skill 的 step。
  - 不能整個不掃 checker：check-skill 也靠讀 script 查 1.16、1.18、1.20、2.7、5.x；也不能排除 check-skill 全部的 script：make_review.py 與 review_server.js 的 Step 4、Step 6 是真的參照。
  - 引號緊貼 `Step N` 的寫法，目前只有 test 檔有一處，test 檔本來就不掃，所以沒有衝突。
- 第 4 件，criterion 6.5：讀上一次 run 留下的資料的 skill，目前只有 c4，它的 Step 0 與 Step 1 讀 previous run 的 `step_0.yaml` 與 `model.yaml`。
  - data-types.md 說 system 中沒有寫入者寫 external input，但這兩個檔是 c4 自己的 Step 0 與 Step 1 在上一次 run 寫的。
  - c4 README 在 [[Task 214]] 的 Step 7 已畫成平行四邊形；`unsourced_data` 不列平行四邊形，所以 scanner 不用改。
- 第 5 件，criterion 1.4：imp-app 原本在兩條停止路徑叫 LLM 自己寫 `result: stopped`，[[Task 214]] 的 Step 7 已改成 save_step.py 加 `--stopped`。
  - grep 20 個 skill 的 SKILL.md，沒有一個 step 自己寫 run record。
- 第 6 件：一行有兩個同種的路徑時，例如 imp-app:570 的 `--app-dir` 與 `--out`，`paths_after_configuration` 每找到一個就寫一筆，兩筆完全一樣；`names_after_configuration` 用同一個迴圈。

### 要問使用者的問題

- ✅ 每個誤判改 script 還是只改 criterion；1.4 與 6.5 的新規則怎麼寫。

### 使用者的回答

- 先處理第 1 件與第 2 件。
- 第 1 件：只認加粗的 **save_step.py** 或 **step saver**、帶 `--new-run` 或 `--step` 的 save_step.py 指令，與「- Save `step_N.yaml` with save_step.py」；去掉的行不再列。
- 第 2 件：工具、文件、twin 與 `step_{N}.yaml` 都不算資料檔，不再列；step 裡沒有的 `{X}` 當萬用字；別名不做，記進結論。
- criterion 1.4 與 1.15 各加一句說明，twin 用 chinese skill 改。
- 驗證：test_scan_skill.py 加 case，重掃 20 個 skill；不跑完整的 check-skill。
- 每個 step 做完就 commit。
- 第 3 件：只認雙引號緊貼的 `"Step N"`，當成別的 skill 或文件的 step，不再列；scan_skill.py:41 的例子改成 `Step N`；寫進 criterion 1.19 與 skill-writing.md，skill-writing.md 跑完整的 asd-ste，twin 用 chinese skill；test 加 3 個 case；分 3 個 commit；加 CHANGES.md entry。
- 第 4 件：上一次 run 的 record 算這次 run 的 external input，data-types.md 加一條例外，criterion 6.5 跟著說明；圖例沒寫哪個 step 寫的、怎麼找到那次 run，是 recommendation；scanner 不改；data-types.md 手寫，跑 `check_ste.py --ste`；c4 README 的圖例缺的才補；對照 c4 README 手查，不跑完整的 check-skill；一個 commit，CHANGES.md 的 entry 加一項。
- 第 5 件：一個 step 自己寫 run record（`result: stopped`、`stopped_at`、`end` 等），不用 save_step.py，是 issue；只說明 save_step.py 寫什麼的行不算；不舉 imp-app 當例子；scanner 不改；grep 20 個 skill 驗證；一個 commit，CHANGES.md 的 entry 加一項。
- 第 6 件：同一行完全相同的筆只留一筆，`names_after_configuration` 一起改；test 加 case，重掃 20 個 skill 比對；不改 criterion 與 SKILL.md；同一個 commit 結案。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」，再把要做的分成 step。
- ✅ Step 2 - 第 1 件：`step_saves` 只認三種存檔的行，test_scan_skill.py 加 case，重掃 20 個 skill。
- ✅ Step 3 - 第 2 件：`named_data_files` 不列工具、文件、twin 與 `step_{N}.yaml`，`{X}` 當萬用字，test 加 case，重掃。
- ✅ Step 4 - criterion 1.4 與 1.15 各加一句說明，twin 用 chinese skill 改。
- ✅ Step 5 - 第 3 件：`script_step_references` 不列雙引號緊貼的 `"Step N"`，改 scan_skill.py 與 lint_skill.py 的 7 筆，test 加 3 個 case。
- ✅ Step 6 - criterion 1.19 加一句說明，twin 用 chinese skill 改。
- ✅ Step 7 - skill-writing.md 用 asd-ste 加一條規則，twin 用 chinese skill 改，CHANGES.md 加 entry。
- ✅ Step 8 - 第 4 件：data-types.md 加上一次 run 的 record 的例外，criterion 6.5 跟著說明，c4 README 的圖例補上寫它的 step，twin 用 chinese skill 改。
- ✅ Step 9 - 第 5 件：criterion 1.4 加一句，step 自己寫 run record 是 issue，twin 用 chinese skill 改。
- ✅ Step 10 - 第 6 件：`paths_after_configuration` 與 `names_after_configuration` 同一行完全相同的筆只留一筆，test 加 case，重掃 20 個 skill，結案。

## 5. 驗證

- check-skill 的 test script 都通過，再對 imp-app、c4 與 check-skill 跑 check-skill 時，這些誤判都不再出現。
  - 結果：test_scan_skill.py 35 個 case 全部 PASS；每個 step 重掃 20 個 skill，只少了誤判與重複的筆；沒有再跑完整的 check-skill，使用者選擇只重掃。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

- 檢查 script 的 scanner，修誤判之前先重掃所有 skill，存下修改前的 facts，修改後逐一比對，確認只少了誤判的筆。

### 不算知識

—

## 7. 日誌

### 2026-12-03

#### 當天摘要

- 提出
  - [[Task 214]] 的 Step 6 找到 3 個 checker 誤判、2 個 criterion 空白與 1 個重複列出的問題；使用者選擇另開本 task，不讓 Task 214 一直延長。

#### 當天成果

- 狀態：尚未開始——列出了 3 個 checker 誤判、2 個 criterion 空白與 1 個重複列出的問題，還沒查怎麼改。

### 2026-12-04

#### 當天摘要

- 第 1 件到第 3 件：scan_skill.py 的誤判
  - 用 [[Task 220]] 的 explain-findings 把 6 件事整理成 HTML，再問問題。
  - `step_saves` 只認三種存檔的行，重掃 20 個 skill 只少了 9 行。
  - `named_data_files` 不列工具、文件、twin 與 `step_{N}.yaml`，21 個空的檔名都不見了。
  - `script_step_references` 不列雙引號緊貼的 `"Step N"`；scan_skill.py 與 lint_skill.py 的 7 筆加上雙引號。
- criterion 與規則
  - criterion 1.4、1.15 與 1.19 跟著說明；skill-writing.md 多一條雙引號的規則，用 `check_ste.py --ste` 檢查。
- 第 4 件：上一次 run 的 record
  - data-types.md 加例外：只讀的上一次 run 的 record 是這次 run 的 external input；criterion 6.5 跟著說明。
  - c4 README 的圖例補上寫它的 step；重掃 c4，`unsourced_data` 是空的。
- 第 5 件：手寫 run record
  - criterion 1.4 加一句：step 自己寫 run record 是 issue；20 個 skill 都沒有這種寫法。
- 第 6 件：重複的筆
  - `paths_after_configuration` 與 `names_after_configuration` 同一行完全相同的筆只留一筆；重掃 20 個 skill，asd-ste、explain-findings、imp-app 與 reformat-md 少了 9 筆重複，其他不變。

#### 當天成果

- 狀態：完成——6 件都修好：scan_skill.py 的 3 個誤判與 1 個重複不再出現，criterion 1.4、1.15、1.19、6.5、skill-writing.md 與 data-types.md 補上規則。
- commit：`33d77ed6` 到 `bc799338` 是 Step 1 到 Step 9，Step 10 與結案是當天最後一個 task 216 的 commit；commit 只在本機。
- test：test_scan_skill.py 35 個 case、test_lint_skill.py 44 個 case 全部 PASS；把 script 換回舊的時，新的 case 會 FAIL。
- twin：chinese run 261204.32 到 261204.39 改了 6 次 twin，parity 都是 0 failure；唯一的 WARN 是 checking-criteria-tw.md 之前就有的「規則檔」。
- CHANGES.md 的 Task 216 entry 寫了所有修正與 Forge 要做的事。
