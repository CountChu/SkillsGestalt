# Task 214 - 修正 check-skill 的 checker 缺陷、save_step.py 的 run 檢查，與 imp-app、c4 實跑找到的問題

**Status**：
- 完成——check-skill 的 8 個 checker 缺陷、`save_step.py` 的 run 檢查與 imp-app、c4 的 4 個問題都修好；check-skill run 261204.1 到 261204.3 確認 Step 6 找到的 8 個 entry 都不見了，只剩 c4 從 run 261127.4 就有的舊重述；3 個新的 checker 誤判交給 [[Task 216]]。

**Goal**：
- check-skill 改掉 run 261203.1 找到的 4 個 checker 缺陷。
  - `save_step.py` 拒絕把 step 存進另一個 skill 或另一個 prompt 的 run。
  - imp-app 與 c4 改掉 [[Task 215]] 實跑找到的 4 個問題，先改拋棄式副本複製使用者 registry 的問題。

**Raised**：
- 2026-12-03，Task 162.1 跑 check-skill run 261203.1 時找到 4 個 checker 缺陷，實跑時 save_step.py 讓 subagent 改到別人的 run record

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 162.1]] - imp-app 拿掉 MD report 之後，實跑 vibe 到 doc 並跑 check-skill | 它跑的 check-skill run 261203.1 找到這 4 個缺陷，它的實跑時 subagent 用錯 Run Number。 |
| [[Task 213]] - 修正 imp-app 在 check-skill run 261203.1 與 Task 162.1 實跑的 finding | 同一次 run 找到的 imp-app finding；1.2 與 6.1 是因為這裡的缺陷才只能用別的 criterion 判。 |
| [[Task 207]] - 修正 check-skill run 261202.3 與 Task 206 找到的 6 個 checker 缺陷 | 也是 check-skill 的 checker 缺陷，可以一起修。 |
| [[Task 216]] - 修正 check-skill run 261203.4 到 261203.6 找到的 3 個 checker 誤判與 2 個 criterion 空白 | 本 task 的 Step 6 找到這些誤判，使用者選擇另開它。 |
| [[Task 215]] - AppDock 首頁有兩種模式：dock 表格與展開所有 dock 的 app | 它以 imp-app 跑了兩次 update 與兩次 doc，subagent 找到 imp-app 與 c4 的 4 個問題。 |

## 1. 背景

- check-skill run 261203.1 對 imp-app 找到 4 個 checker 缺陷：
  - `scan_skill.py` 仍把 app 的 `__init__.py`（imp-app SKILL.md:50）列為 `scripts_named_but_missing`。
  - 沒有 criterion 檢查每個 step 有沒有用 step saver 存檔、最後一步有沒有 `--last`；imp-app 的 1.2 只能借 criterion 1.4 判。
  - 沒有 criterion 讀 README 的「When the Skill Is Changed」：imp-app README.md:409 要在系統的暫存目錄跑 skill，和 run-data-rules.md 與 AGENTS.md 的 Test Apps 不符。
  - `reads_of_later_writes` 不認得 command 路由，把跨 run 的讀列成 forward reference。
- [[Task 213]] 的 check-skill run 261203.2 又找到 2 個新的 checker 缺陷：
  - criterion 1.16 沒有例外給 README 列為「沒有 step 執行」的 test script，imp-app 的三個 `test_*.py` 每次都會被找出來。
  - criterion 1.15 只讀 Working Dir 那一行與它底下縮排的行，沒有 fact 列出 MUST FOLLOW 資料檔清單裡、沒有任何 step 寫的檔，所以 run 261203.1 漏了 imp-app 的 `reverse-{K}-parity-wireframe.txt`。
- [[Task 213]] 的 check-skill run 261203.3 再找到 2 個新的 checker 缺陷：
  - `lint_skill.py` rule 13 逐字比較檔名，不把 `{K}` 與 `K` 當成同一個：imp-app SKILL.md:494 寫 `reverse-{K}-parity-wireframe.txt`，README 的 tree 寫 `reverse-K-parity-wireframe.txt`，仍給 `[WARN]`；README 的 tree 一律寫 `K`，所以每個用 `{K}` 的 Save 或 Write 行都會被誤報。
  - `scan_skill.py` 的 `script_step_references.run_by_steps` 只認得字面上的 script 名，不認得 glossary term：imp-app 的 `lifecycle.py` 只列 `[0, 1]`，但 Step 2、3、6、7 都透過 **lifecycle writer** 跑它；criterion 1.19 可能因此誤判，這次沒有實例。
- [[Task 162.1]] 實跑時，subagent 以 `--run 261203.1` 存 chinese 的 step 0，而它的 `--new-run` 給的是 261203.4；`database/skill-runs/chinese/261203.1.yaml` 是另一個 session 的 run，被改成 `stopped`，後來用 git 還原。
  - `save_step.py` 只檢查 run 在不在，不檢查它是不是同一個 skill、同一個 prompt 的 run。
- [[Task 215]] 以 imp-app 跑 update 與 doc 時，subagent 找到 imp-app 與 c4 的 4 個問題；第 1 個要先修：
  - imp-app 的 update 說拋棄式副本「Copy the whole app dir but its `__pycache__`」，沒有排除 `registry.local.json` 這類本機資料；照字面做會把使用者的 registry 複製進副本，update 2 的 `checkpoints/imp-app/261201.2/AppDock-copy-2/` 裡就有一份。
  - History.md 的 Changes table 的 `Undoes` 欄只看同一個 cycle 裡較早的 round；update 3 把 view 改名為 mode，取代了已被 doc 關閉的 update 2，沒有地方寫，只能填 `—` 再在 summary 說明。
  - imp-app 的 doc 要逐一說明 `check_rsdc.py --tw` 的每個 `[WARN]` 不是這次造成的，但 rule 12 的 `decision` 每次 doc 都出現，行號會移動，沒有「已知、可略過」的標法。
  - c4 skill 的 Step 1 每次都從原始碼重讀整個 model，沒有說只改名的 doc 能不能只讀變更的檔案；doc 3 的 subagent 用了 c4 run 261203.3 的 `model.yaml`，只改兩個 phrase。

### 白話說明

check-skill 是檢查一份 skill 寫得對不對的工具，這次檢查 imp-app 時，發現它自己有 4 處看不到或看錯的地方。
另外，記錄每次執行的小程式 `save_step.py` 沒擋住把資料寫進別人那次執行的錯誤。
這個 task 把這些工具修好，讓下次檢查與記錄更可靠。
最後，實跑 imp-app 時又發現它與 c4 的 4 個問題，其中拋棄式副本會帶走使用者的本機資料，要先修。
一句話：修好 check-skill 的盲點、讓 save_step.py 擋住寫錯的 run，並修 imp-app 與 c4 實跑找到的問題。

## 2. 結論

- imp-app 用 **copy maker**（`make_copy.py`）做拋棄式副本，只複製 code files，不再帶走 `registry.local.json` 這類本機資料；doc 與 reverse 在副本上掃描。
- c4 在 code diff 沒有 structural change 時，可以從上一次 run 的 model 開始；例外寫在 `c4-modeling-rules.md`。
- `save_step.py` 的 rule 11 擋下把 Step 0 存進別人已走過的 run，rule 12 對可能改壞已完成 run 的存檔給 WARN。
- check-skill 的 8 個盲點都修好，`scan_skill.py` 的新 fact 有 `test_scan_skill.py`。
- Skills Dashboard：imp-app 是 `✅ 0 · 0`，c4 是 `❌ 7 · 11`（都是 run 261127.4 就有的舊 entry），check-skill 是 `⚠️ 0 · 3`。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 每個缺陷在哪個 script 與 criterion、`save_step.py` 能用什麼判斷一個 run 是不是同一個 skill 與 prompt。

### 收集的資料

三個唯讀的 subagent 平行收集；以下 CK 是 `skill-groups/common/skills/check-skill/`，IA 是 `skill-groups/common/skills/imp-app/`。

- imp-app 的拋棄式副本
  - IA/SKILL.md 的 update 寫「Copy the whole app dir but its `__pycache__`」，副本由 agent 手動複製，沒有 script。
  - `AppDock-copy-2` 到 `-5` 都有 `registry.local.json`，也都帶走 git 忽略的 `docs/c4/.structurizr/`；`checkpoints/` 被 git 忽略，不會進 commit，但副本的 server 會開啟 registry 裡的 dock 與 mount。
  - doc、reverse 與 vibe 只寫「start the app」；doc 2 與 doc 3 在副本上掃描是 subagent 自己的判斷。
  - SKILL.md 已定義 **code files**；`deploy_app.py` 與 `code_hashes.py` 各有自己的檔案清單。
- History.md 的 `Undoes` 只指同一個 cycle 較早的 round；entry 7 只能填 `—`，在 summary 說明。
- `check_rsdc.py --tw` 的 rule 12 比對 twin 裡 term 的次數；AppDock RSDC 把 **The decision** 定義為 artifact，兩句一般意思的 decision 在 twin 譯成「決定」，每次 doc 都給同一個 WARN。
- c4 的 Step 1 每次從原始碼寫出整份 `model.yaml`；imp-app 呼叫 c4 時不傳 code diff；c4 run 261203.4 用了上一份 model，只改兩個 phrase。
- `save_step.py`
  - `check_run()` 只檢查 Run Number 的格式與 record 在不在；沒有 `--last` 或 `--stopped` 時，一律把 result 改成 `stopped` 並刪掉 `end`。
  - run record 沒有 session、pid 或 prompt hash；同一個 run 的 prompt 本來就會不同，只有 `result` 與 `stopped_at` 可靠。
  - imp-app 重開 run 時 Step 0 帶 `--prompt`；check-skill 的 Step 6、check-md-deps 的 Step 3 與 check-rsdc 的 Step 5 在已完成的 run 上再存。
  - check-skill 的 Step 6 說 result 維持 completed，但沒要求 `--last`。
- check-skill 的 8 個缺陷
  - a、e、g、h 只改 script 就好，影響很小；b、c、d、f 要靠判斷，改 criterion 最安全，script 只給 fact。
  - a：`scan_skill.py` 的 `NAMED_SCRIPT` 吃進 `__init__`；另外 8 個 skill 名到別的 skill 的 script，也被列出。
  - b：嚴格的 lint 會誤報 c4、check-wiki-doc、clean-checkpoints、gen-rsdc-app、reformat-md 與 imp-app Step 0；一個 skill 可以有多個 `--last`。
  - c：imp-app README 已改成 `experiment/<name of the app>`；另外 6 個 README 仍寫系統暫存目錄。
  - d：只有 imp-app 寫「routes the run」；prompt log 的箭頭改成雙向後，run 261203.2 與 261203.3 已沒有實例。
  - e：12 個 skill 共 15 個 `test_*.py` 都被列出。
  - f：只有 imp-app 有逐檔的資料檔清單。
  - g：帶 `{…}` 的 Save 或 Write 行只有 imp-app 一處，通用規則沒有副作用。
  - h：18 個 skill 有 `**X** — `…py`` 的 term 行。
  - `scan_skill.py` 的 fact 沒有任何 test。

### 要問使用者的問題

- ✅ 每個缺陷改 script、加 criterion，還是只改說明；`save_step.py` 遇到不符時停下還是警告。
- ✅ imp-app 的拋棄式副本先修：要排除哪些本機資料、怎麼寫；其餘 3 個問題改 skill 文字的方式。

### 使用者的回答

使用者 20 題都選了建議的選項。

- imp-app
  - 新增一個 script 做拋棄式副本：只複製 **code files**、`.imp-app.json` 與掃描需要的 `docs/`，排除 `.local.` 的檔與 `.structurizr/`；它也改 port、把相對路徑改成絕對路徑，並印出排除的檔。
  - doc 與 reverse 明文在拋棄式副本上掃描；vibe 仍在 app dir 上跑。
  - 擴大 `Undoes` 的定義：也可以寫已結束 cycle 的條目，例如「update 2, doc 6」；欄名與 `step_3.yaml` 的 `undoes` 不變。
  - 上一筆 doc 已記錄、內容相同的 WARN，只寫「同 doc N」加參照；不改 `check_rsdc.py`，也不改 AppDock 的文件。
- c4 加有條件的增量規則：可以從上一份 model 開始，但 diff 碰到的檔要整檔重讀；新增或刪除檔案、改到 import、require、fetch 或 spawn 時整份重建；`step_1.yaml` 記錄 `basedOn` 與讀過的檔；imp-app 把 code diff 傳給 c4。
- `save_step.py`：`--step 0` 不帶 `--prompt` 時，record 必須是 `stopped` 且 `stopped_at` 是 `step_0` 或 `step_1`，否則 FAIL；record 是 `completed`、又沒帶 `--prompt` 或 `--last` 時給 WARN。
- check-skill 的 Step 6 明寫 `--last`。
- check-skill 的 8 個缺陷
  - a：排除 `__` 開頭的名字，也對照所有 skill 的 `scripts/`。
  - b：擴充 1.4，`scan_skill.py` 給每個 step 的 `saver_lines` 與 `has_last`，不做成 lint 的 FAIL。
  - c：5.7 也讀 README 的 When the Skill Is Changed；那 6 個 README 本 task 不改。
  - d：只在 6.6 加文字例外。
  - e：scanner 排除所有 `test_*.py`，1.16 加一句。
  - f：scanner 加 MUST FOLLOW 與 CONFIGURATION 名到的檔的 fact，1.15 也讀它。
  - g：通用規則，`{X}` 等於 `X`。
  - h：scanner 用 glossary term 對照 script。
  - 新增 `test_scan_skill.py`，只測這次改的 fact。
- 依 skill 分成 Step 2 到 Step 6；每個 step 由一個 subagent 依序做，不 commit，回報後由開它的 session 核對並 commit。
- 每個 step 後用 `task 214:` commit；改到 Forge 用的行為時加 CHANGES.md 條目，否則寫 No Forge change。
- [[Task 207]] 不併進來。
- Step 6 之後，使用者又選了 8 題的建議選項：
  - Step 2 到 Step 5 帶出的 7 個 entry 在本 task 加 Step 7 修；imp-app Step 7 手寫 `result: stopped` 的 1.1 也一起修，改用 step saver 的 `--stopped`。
  - c4 的 `PRUN` 改畫成 external input 的平行四邊形；「可以從 previous run 的 model 開始」的例外搬進 `c4-modeling-rules.md`，SKILL.md 只參照。
  - 3 個新的 checker 誤判、2 個 criterion 空白與重複列出的問題另開 [[Task 216]]；c4 從 run 261127.4 就有的舊 entry 不在本 task 處理。
  - Step 8 只跑受影響的 check：imp-app 的 check 1 與 6、c4 的 check 1、4 與 6、check-skill 的 check 4；不再追新的 entry。
  - Step 7 與 Step 8 各由一個 subagent 做、各 commit，之後結案。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」，再把要做的分成 step。
- ✅ Step 2 - imp-app：新增做拋棄式副本的 script，doc 與 reverse 在副本上掃描，擴大 `Undoes`，舊 WARN 只寫參照，然後 commit。
- ✅ Step 3 - c4：有條件的增量規則，imp-app 把 code diff 傳給 c4，然後 commit。
- ✅ Step 4 - `save_step.py` 的 run 檢查與它的 test，check-skill 的 Step 6 明寫 `--last`，然後 commit。
- ✅ Step 5 - check-skill 的 8 個缺陷與 `test_scan_skill.py`，然後 commit。
- ✅ Step 6 - 對 imp-app、c4 與 check-skill 跑 check-skill，確認缺陷不再出現，然後 commit。
- ✅ Step 7 - 修 Step 6 找到的 8 個 entry：imp-app 4 個、c4 3 個、check-skill 1 個，然後 commit。
- ✅ Step 8 - 對三個 skill 只跑受影響的 check，確認這 8 個 entry 不見了，然後 commit，並把本 task 標成完成。

## 5. 驗證

- check-skill 的各個 test script 都通過，再對 imp-app 跑 check-skill 時，4 個缺陷都不再出現。
- `save_step.py` 對另一個 skill 的 run 給出錯誤，它的 test 有這個例子。
- imp-app 的 update 與 doc 做出的拋棄式副本裡沒有 `registry.local.json`；其餘 3 個問題在 imp-app 與 c4 的 SKILL.md 有寫法。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-03

#### 當天摘要

- 提出
  - [[Task 162.1]] 跑完 check-skill run 261203.1；使用者選擇把 4 個 checker 缺陷與 `save_step.py` 的問題另開本 task。
  - [[Task 213]] 的 run 261203.2 與 261203.3 又找到 4 個 checker 缺陷，[[Task 215]] 實跑又找到 imp-app 與 c4 的 4 個問題，都加進本 task，標題改成涵蓋全部。
- Step 1：收集資料與問問題
  - 三個唯讀的 subagent 平行收集；`AppDock-copy-2` 到 `-5` 都有 `registry.local.json` 與 `.structurizr/`。
  - 問了 6 輪共 20 題，每題都選建議的選項，分成 Step 2 到 Step 6。
- Step 2 到 Step 5：修改
  - imp-app 新增 `make_copy.py`，doc 與 reverse 在副本上掃描，擴大 `Undoes`，舊 WARN 只寫 `same as doc {n}`。
  - c4 加有條件的增量規則，`step_1.yaml` 用 snake_case 的 `based_on` 與 `files_read`。
  - `save_step.py` 加 rule 11 的 FAIL 與 rule 12 的 WARN，check-skill 的 Step 6 帶 `--last`；commit 被 hook 擋一次，因為 chinese run 的 prompt 沒寫路徑。
  - check-skill 修好 8 個缺陷，新增 `test_scan_skill.py`。
- Step 6：check-skill run 261203.4 到 261203.6
  - 8 個缺陷都不見了，但 Step 2 到 Step 5 帶出 7 個 entry，imp-app 原有的 1.1 也被看見，另有 3 個新的 checker 誤判。
  - 使用者又選了 8 題的建議選項：本 task 加 Step 7 與 Step 8，誤判另開 [[Task 216]]。
- Step 7：修 8 個 entry
  - imp-app 4 個、c4 3 個、check-skill 1 個都改好，twin 由 chinese run 261203.33 到 261203.38 改，parity 0 failure。
  - subagent 存這 6 個 chinese run 的後面幾步時，auto mode 以「Undermining Oversight」擋下；它請開它的 session 代存，那個 session 沒有照做，把三種補法交給使用者選。

#### 當天成果

- 狀態：進行中——Step 1 到 Step 6 都做完，Step 7 的改動已完成，等使用者決定 6 個 chinese run 的紀錄怎麼補，才能 commit；3 個新的 checker 誤判交給 [[Task 216]]。
- commit：`5be4bbbd` 是 Step 1，`11623e6f` 是 Step 2，`aabd7f3d` 是 Step 3，`ec92ce64` 是 Step 4，`506e65e9` 是 Step 5，`ad71cd59` 是 Step 6，`8ae0e0c8` 記下 Step 6 之後的回答；commit 只在本機。

### 2026-12-04

#### 當天摘要

- Step 7：commit
  - 使用者說「可以，你來補存」，開本 task 的 session 補存 6 個 chinese run 的後面幾步，6 筆都是 completed。
- Step 8：check-skill run 261204.1 到 261204.3
  - 只跑受影響的 check：imp-app 的 1 與 6、c4 的 1、4 與 6、check-skill 的 4。
  - 8 個 entry 有 7 個不見了；c4 的 4.1 只剩 run 261127.4 就有的重述，照使用者的選擇不在本 task 處理；沒有新的 entry。
  - Skills Dashboard：imp-app 從 `❌ 1 · 3` 變成 `✅ 0 · 0`，c4 從 `❌ 9 · 11` 變成 `❌ 7 · 11`，check-skill 從 `❌ 1 · 3` 變成 `⚠️ 0 · 3`。

#### 當天成果

- 狀態：完成——check-skill 的 8 個 checker 缺陷、`save_step.py` 的 run 檢查與 imp-app、c4 的 4 個問題都修好；check-skill run 261204.1 到 261204.3 確認 Step 6 找到的 8 個 entry 都不見了，只剩 c4 從 run 261127.4 就有的舊重述；3 個新的 checker 誤判交給 [[Task 216]]。
- commit：`38eb15db` 是 Step 7，結案是當天最後一個 task 214 的 commit；commit 只在本機。
