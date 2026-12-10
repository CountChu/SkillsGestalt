# Task 162.1 - imp-app 拿掉 MD report 之後，實跑 vibe 到 doc 並跑 check-skill

**Status**：
- 完成——實跑 5 項驗證有 4 項 PASS，check-skill run 261203.1 有 7 個 issue、16 個 recommendation；imp-app 的修正交給 [[Task 213]]，checker 缺陷與 `save_step.py` 交給 [[Task 214]]。

**Goal**：
- 在一個暫存的 app dir 依序跑 imp-app 的 vibe、reverse、update、test 與 doc，確認 [[Task 162]] 改的 History.md 照 SKILL.md 寫與讀。
  - 除了 start 之外每個 command 一筆，標題是 `## {n} {command} - run {yymmdd}.{N}, {yyyy-mm-dd}`，最後一行指向 step file。
  - 讀的 step 照標題的 command 讀到對的那幾筆；結尾顯示 History.md，並說它沒有 commit。
  - 跑 `/check-skill imp-app`，每個結果沒有問題，或對每個結果做出決定。

**Raised**：
- 2026-11-29，[[Task 162]] 的 Step 4 只跑程式的檢查，使用者選擇把完整的實跑與 `/check-skill` 另開成 sub task。

**Depends on**：
- [[Task 162]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 162]] - imp-app 拿掉 MD report，歷史合併進 History.md | 本 task 做它的「5. 驗證」裡的實跑與 `/check-skill`。 |
| [[Task 182]] - reduce-md skill：逐行標記 md 能不能刪，先用在 imp-app 的 SKILL.md | 它的 reduce-md run 261130.2 刪掉 imp-app SKILL.md 的行，其中有 prompt log、lifecycle writer 與寫 lifecycle record 的規則。 |
| [[Task 197]] - 放回 reduce-md 誤刪的 imp-app Step 1 內容 | 放回 run 261130.2 從 Step 1 刪掉的內容。 |
| [[Task 209]] - 修 reduce-md 三個缺陷並放回它誤刪的規則 | 放回 imp-app SKILL.md 其餘的 104 行；本 task 實跑驗的是放回後的版本。 |
| [[Task 213]] - 修正 imp-app 在 check-skill run 261203.1 與 Task 162.1 實跑的 finding | 修本 task 找到的 imp-app 問題。 |
| [[Task 214]] - 修正 check-skill 的 checker 缺陷、save_step.py 的 run 檢查，與 imp-app、c4 實跑找到的問題 | 修本 task 找到的 checker 缺陷與 `save_step.py` 的問題。 |
| [[Task 158.16]] - imp-app 的 lifecycle record 與 {K} 編號由 script 寫 | 已結案：lifecycle record 由 `lifecycle.py` 寫，step file 以 step saver 的 `--append` 累加，`{K}` 由 `--next-k` 給；它只在暫存 workspace 模擬，實跑由本 task 驗。 |

## 1. 背景

- [[Task 162]] 改了 imp-app 的 SKILL pair 與 README pair：不寫 MD report，prompt log 改成 `{appDir}\docs\History.md`，test 與 deploy 也寫一筆，start 不寫。
- 它的 Step 4 跑了程式的檢查：`run_skill_checks.py imp-app gen-rsdc-app` 與 `lint_skill.py` 沒有 failure，parity 0 failure，`resolve_session.py --dry-run` 不再印 `mdReport`。
- 沒有跑的是實跑與 `/check-skill`：要開瀏覽器，跑 gen-rsdc-app、c4、chinese 與 STE，約 1 到 2 小時。
- imp-app 的 README 的 When the Skill Is Changed 也要求一次實跑：vibe 在 reverse 之後被擋，reverse 在第一次 update 之後被擋。
- [[Task 158.16]] 之後，imp-app 以 `lifecycle.py` 寫 lifecycle record，以 step saver 的 `--append` 與 `--next-k` 寫 step file 與取 `{K}`：實跑也驗這些。
- 本 task 開出之後，[[Task 182]] 的 reduce-md run 261130.2 刪掉 imp-app SKILL.md 的行，[[Task 197]] 與 [[Task 209]] 再放回來；本 task 要驗的 History.md、lifecycle writer 與寫 lifecycle record 的規則都在放回的行裡。
- [[Task 175]] 給 `check_rsdc.py` 加了 rule 43，[[Task 199]] 讓它少了 4 個誤報：doc 之後的 `check_rsdc.py --c4` 用的是新的規則。
- AGENTS.md 的 Test Apps 一節：測試做 app 的 skill 時，app 放在 `experiment/<app 名稱>`，每個 skill 只留最新的一個，由開 subagent 的 session commit；`experiment/UnitConv173` 有 `.imp-app.json`，是 imp-app 先前的測試 app。

### 白話說明

這個 task（一項記錄在案、可以跨多次工作接著做的待辦工作）要實際跑一次 imp-app，它是一份 skill（給 AI agent 照著做的一份操作說明），用來一步步做出並維護一個網頁 app。
上一個 task 改了 imp-app 記錄歷史的方式，把每次執行的經過改記在 app 裡的 History.md 這份檔案，但當時只跑了程式的自動檢查，沒有真的從頭跑一遍。
所以這裡要在一個暫時的資料夾，依序跑建立、反推、更新、測試與寫文件這幾個 command（imp-app 的子指令），看歷史紀錄寫得對不對、不該跑的順序有沒有被擋下。
最後再用 check-skill（檢查一份 skill 寫得對不對的 skill）檢查 imp-app，對每個結果做出決定。
中間 imp-app 的說明曾被另一個工具誤刪一段，後來放回來了，所以這次跑的正好也驗證放回的內容。
實跑完成，歷史紀錄的寫法與兩個該擋的順序都對；找到的問題與 check-skill 的結果交給兩個新 task 修。
一句話：真的從頭跑一遍 imp-app，確認它新的歷史紀錄方式與檢查都沒有問題。

## 2. 結論

- 實跑：subagent 在 `experiment/TaskBoard1621` 依序跑完 vibe、reverse、vibe（被擋）、update、reverse（被擋）、update、test 與 doc，imp-app run 261203.1；沒有 commit，沒有跑 deploy 與 start。
- 「5. 驗證」的結果見表 1，imp-app 的問題見表 2。
- `/check-skill imp-app`：run 261203.1 有 7 個 issue、16 個 recommendation，Skills Dashboard 的 imp-app 列從 `❌ 2 · 5` 變成 `❌ 7 · 16`；`lint_skill.py` 的 16 條 rule 都 PASS。
  - 對到表 2 的列：第 2 列是 1.2 與 1.4，第 4 列是 1.14，第 5 列部分是 1.13，第 6 列是 4.5；第 1、3、7、8 列沒有 criterion 對得到。
  - 它也找到 4 個 checker 缺陷：`scan_skill.py` 把 app 的 `__init__.py` 列為缺少的 script、沒有 criterion 查 step saver 與 `--last`、沒有 criterion 讀 README 的「When the Skill Is Changed」、`reads_of_later_writes` 不認得 command 路由。
- 使用者的決定：23 個 finding 與表 2 第 1、3、7、8 列交給 [[Task 213]]；4 個 checker 缺陷與 `save_step.py` 不檢查 run 是否屬於同一個 skill 交給 [[Task 214]]；1.14 與 4.5 留到 [[Task 213]] 再問；app 本身的缺陷不修。
- app 本身有一個缺陷：`public/app.css` 的 `#statusCounts { display:flex }` 蓋過 `hidden`，refusal 時仍顯示空的清單；test 找到，記在 RSDC 4.6 與 Wireframe 6，留給下一次 update。

**表 1：「5. 驗證」的結果**

| 驗證項 | 結果 | 證據 |
| --- | --- | --- |
| History.md 有 vibe、reverse、update、test 與 doc，沒有 start | PASS | 6 筆：vibe、reverse、update、update、test、doc，標題是 `## {n} {command} - run 261203.1, 2026-12-03`，最後一行指向 step file |
| doc 之後 `check_rsdc.py --c4` 沒有 `[FAIL]` | PASS | 本 session 重跑：`PASS - 50 passed, 0 failed` |
| vibe 在 reverse 之後被擋，reverse 在第一次 update 之後被擋 | PASS | 兩次都是 `[FAIL] rule 1`，exit 2，沒有寫 run record 與 History |
| update 跑兩次：step file 兩筆、`{K}` 檔兩份、lifecycle record 每個 command 一筆 | PASS | `step_3.yaml` 的 `updates` 有 2 筆；`TaskBoard1621-copy-1`、`-2` 等各兩份；`.imp-app.json` 是 vibe、reverse、update、update、doc |
| 每個 run 結尾顯示 History.md，並說它沒有 commit | 未驗 | subagent 在 run 之間沒有對使用者輸出 |

**表 2：實跑找到的 imp-app 問題**

| # | 位置 | 問題 |
| --- | --- | --- |
| 1 | SKILL.md:173–177、425 | 沒說第一次建 History.md 時，第一筆之前寫什麼；subagent 寫了 `# TaskBoard1621 History` |
| 2 | SKILL.md:496–498 | Step 2 只寫「Save `step_2.yaml`」，沒說用 step saver 與 `--last`；寫 History 與存 step file 的順序，Step 1 和 Step 2、4、6 不同 |
| 3 | SKILL.md:536–538 | throwaway copy 只改 `port`，config 裡相對於 app dir 的路徑（`summaryFile`）在 copy 裡失效，兩次 copy 都回 `no_summary` |
| 4 | SKILL.md:166、372、593、802 | test 讓 server 留著；doc 沿用它，`doc-{K}/` 沒有 :802 要的 `server.log`；沒說 doc 結束時要關掉 test 留下的 server |
| 5 | SKILL.md:192–201、472–476、604 | 看 Refusal 這類狀態要一份改壞 config 的 copy，reverse 與 test 沒有給它名稱，資料檔清單也沒有 |
| 6 | SKILL.md:485、771；chinese SKILL.md:258、300 | imp-app 拒絕 chinese 的 commit，twin 永遠沒有 baseline，每次 doc 都是 FULL；subagent 沿用沒改的行，偏離 FULL 的規則 |
| 7 | SKILL.md:204–210 | 每個 command 結尾要顯示四個連結；由 subagent 跑時沒有對象可以顯示 |
| 8 | Wireframe pair | 畫面上的中文文字以「。」結尾、後面接說明，一行有兩句，hook 的 md-style rule 1 擋下 commit；本 session 把那兩段文字放進反引號 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 暫存的 app dir 放在哪裡：app dir 要相對於 workspace 的根，在 report 目錄之外；實跑留下的 Checkpoint Dir、run record 與 handoff file 要不要清掉。
- ✅ imp-app 在本 task 開出之後改了什麼。

### 收集的資料

- AGENTS.md 的 Test Apps 給出 app dir：`experiment/<app 名稱>`，在 git 裡；`experiment/` 現在只有 imp-app 做的 `UnitConv173`。
- imp-app SKILL.md 被 reduce-md run 261130.2 刪過，[[Task 197]] 與 [[Task 209]] 放回；`check_rsdc.py` 有 [[Task 175]] 的 rule 43 與 [[Task 199]] 的修正。

### 要問使用者的問題

- ✅ app dir、`UnitConv173`、實跑留下的資料、Related。
- ✅ vibe 用什麼需求；要不要也跑 deploy，它要一個 target。
- ✅ 實跑由 subagent 做、由本 session commit app，還是由跑的 session 自己做。
- ✅ app 的名稱、實跑找到 imp-app 的問題時怎麼辦、`/check-skill` 的結果怎麼處理、何時 commit。

### 使用者的回答

- app dir 是 `experiment/<app 名稱>`；新 app 做出來後刪掉 `UnitConv173`；Checkpoint Dir 與 run record 都留著，`checkpoints/` 之後由 chore checkpoints-cleanup 清。
- Related 加 [[Task 182]]、[[Task 197]] 與 [[Task 209]]；[[Task 175]] 與 [[Task 199]] 只在背景註明。
- Step 3 之後又問了兩輪 7 題，使用者除了關掉 review server，都選了建議：見「2. 結論」使用者的決定。
- 2026-12-03 開始前又問了兩輪 8 題，使用者都選了建議：
  - vibe：讀 `dashboard/task-summary.md`，把每個 task 列成一列，顯示編號、標題與狀態；app 名稱是 `TaskBoard1621`，放在 `experiment/TaskBoard1621`。
  - update 跑兩次，改動由 agent 提：先加依狀態篩選，再加各狀態的數量；不跑 deploy。
  - 實跑由 subagent 做，不讓 skill commit，本 session 檢查結果並 commit。
  - 找到 imp-app 的問題時記下來、繼續跑完，本 task 不改 imp-app。
  - `/check-skill imp-app` 的結果記在本 task，要改 imp-app 的另開 task。
  - commit 兩次：實跑後一次，`/check-skill` 後一次，前綴都是 `task 162.1`。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」。
- ✅ Step 2 - subagent 在 `experiment/TaskBoard1621` 依序跑 vibe、reverse、update 兩次、test 與 doc，並試 reverse 之後的 vibe、第一次 update 之後的 reverse 會被擋；刪掉 `experiment/UnitConv173`；記下結果並 commit。
- ✅ Step 3 - 跑 `/check-skill imp-app`，把結果記在本 task，要改 imp-app 的另開 task；結案並 commit。

## 5. 驗證

- History.md 依時間有 vibe、reverse、update、test 與 doc 各一筆，start 沒有。
- doc 之後 `check_rsdc.py --c4` 沒有 `[FAIL]`。
- vibe 在 reverse 之後被擋，reverse 在第一次 update 之後被擋。
- `/check-skill imp-app` 沒有新的 issue，或對每個結果做出決定。
- 同一個 command 跑兩次（例如 update）時，step file 有兩筆、`{K}` 檔有兩份，lifecycle record 每個 command 一筆。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-29

#### 當天摘要

- 提出
  - [[Task 162]] 的 Step 4 只跑程式的檢查；使用者選擇把實跑與 `/check-skill` 另開成本 task。
- [[Task 158.16]] 結案
  - 它把實跑交給本 task：Related、背景與驗證各加一項。

#### 當天成果

- 狀態：尚未開始——[[Task 162]] 已結案，可以開始收集資料。

### 2026-12-03

#### 當天摘要

- 更新過時的內容
  - imp-app SKILL.md 在本 task 開出之後被 reduce-md 刪過、又放回；`check_rsdc.py` 加了 rule 43；AGENTS.md 有了 Test Apps；問了 8 題，定下 app dir 是 `experiment/<app 名稱>`。
- Step 2：實跑
  - 又問了 8 題；subagent 在 `experiment/TaskBoard1621` 跑完 vibe 到 doc 的 8 個 command，兩次該擋的都擋下，History.md 6 筆。
  - 第一次 commit 被 hook 擋下：Wireframe pair 一行兩句，畫面上的文字改放進反引號；刪掉 `experiment/UnitConv173`。
- Step 3：check-skill
  - subagent 跑 check-skill run 261203.1：7 個 issue、16 個 recommendation，另有 4 個 checker 缺陷。
  - 又問了 7 題：imp-app 的修正開 [[Task 213]]，checker 缺陷與 `save_step.py` 開 [[Task 214]]。

#### 當天成果

- 狀態：完成——實跑 5 項驗證有 4 項 PASS，check-skill run 261203.1 有 7 個 issue、16 個 recommendation；imp-app 的修正交給 [[Task 213]]，checker 缺陷與 `save_step.py` 交給 [[Task 214]]。
- commit：`e878920b` 更新過時的內容，`2e5914c4` 是 Step 2，結案是當天最後一個 task 162.1 的 commit；commit 只在本機。
