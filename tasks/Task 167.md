# Task 167 - 釐清 imp-app run 261126.1 記下的 18 個不清楚之處

**Status**：
- 完成——18 個不清楚之處與 X1 都已決定並改好，驗證 run 261126.2 照新寫法做；check-skill run 261126.8 找到的 Task 167 問題已修，新的 17 個不清楚之處交給 [[Task 173]]。

**Goal**：
- imp-app 的 9 個不清楚之處，每一個都決定改不改 SKILL pair，要改的就改。
- 其他 skill 的 9 個不清楚之處，每一個都決定改不改，要改的就改：
  - gen-rsdc-app 的 `RSDC-App-tmp.md` 3 個。
  - c4 2 個。
  - chinese 2 個。
  - imp-app 的 `Wireframe-tmp.md` 2 個。
- 測試用的 app 改放 git 追蹤的 `experiment/`（X1），`artifacts/UnitConv159` 搬過去。

**Raised**：
- 2026-11-26，[[Task 159]] Step 7 的驗證（imp-app run 261126.1）由一個只讀 SKILL.md 的 subagent 跑，它記下 imp-app 11 個、其他 skill 10 個不清楚之處；使用者決定 [[Task 159]] 標完成，其中 19 個另開本 task，之後 chinese 的 run record 時間移到 [[Task 169]]。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 159]] - 釐清 imp-app run 261120.1 記下的 7 個不清楚之處 | 本 task 的不清楚之處來自它 Step 7 的驗證。 |
| [[Task 162]] - imp-app 拿掉 MD report，歷史合併進 History.md | 驗證記下的 MD report header 的 Prompt 由它處理，不在本 task；兩邊都改 imp-app 的 SKILL pair。 |
| [[Task 161]] - 評估把 RSDC 的兩份 template 與填好的 RSDC 改成 STE | T1 到 T3 改 `RSDC-App-tmp.md`，它的 [[Task 161.4]] 與 [[Task 161.5]] 還沒做；改同一個檔時錯開。 |
| [[Task 169]] - 檢討 run record 的欄位，每一步的時間拿掉或由 script 記 | chinese 的 run record 時間難以逐步量（原本的 Z3）移到它。 |

## 1. 背景

- 驗證 run 的 Working Dir 是 `checkpoints/imp-app/261126.1`，app 原本在 `artifacts/UnitConv159`，Step 1 搬到 `experiment/UnitConv159`，依序跑了 vibe、reverse、update 與 doc。
- 18 個不清楚之處：imp-app 9 個（表 1 的 1 到 9），`RSDC-App-tmp.md` 3 個（T1 到 T3），c4 2 個（C1、C2），chinese 2 個（Z1、Z2），`Wireframe-tmp.md` 2 個（W1、W2）；每一個的現況與建議見表 1。
- 不在範圍：
  - MD report header 的 Prompt 放哪一個指令，由 [[Task 162]] 處理。
  - Structurizr local 要留著（600、925 行）：驗證時是我要它停掉，不是 SKILL.md 不清楚。
  - chinese 的 run record 時間難以逐步量：是 run-data-rules 共通的問題，由 [[Task 169]] 處理。
  - check-skill run 261126.1 的 9 個 checker defect。

## 2. 結論

- 18 個不清楚之處與 X1 都照表 1 的「決定」改好，見「日誌」的各 Step。
- imp-app run 261126.2 由一個只讀 SKILL.md 的 subagent 從 vibe 跑到 doc，這 18 個地方都照新寫法做，`check_rsdc.py --c4` 沒有 `[FAIL]`。
- check-skill run 261126.8 在四個 skill 找到 34 個 entry，只有 imp-app 1.3 由本 task 帶進來（reverse 的 parity 檔沒有 `{K}`），已修；其餘是較舊的問題，沒有改。
- 驗證 run 另記下 24 個新的不清楚之處：17 個由 [[Task 173]] 處理，3 個交給 [[Task 162]]，1 個交給 [[Task 161]]，1 個交給 [[Task 169]]，2 個不收。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 18 個不清楚之處，每一個在現在的檔裡怎麼寫、缺了什麼、run 261126.1 實際怎麼做，以及建議。
- ✅ `RSDC-App-tmp.md` 與 c4 有沒有其他 task 正在改，改的時候要不要錯開。
- ✅ 要改的檔有哪些，哪些是 script。

### 收集的資料

- 行號是 2026-11-26 的檔的行號；imp-app 的 SKILL.md 從 run 261126.1 到現在行號沒有變。
- 重疊：
  - T1 到 T3 改的 `RSDC-App-tmp.md` 由 [[Task 161]] 改成 STE；[[Task 161.3]] 與 [[Task 161.6]] 已完成，[[Task 161.4]] 與 [[Task 161.5]] 還是 ⬜。
  - 第 4、6 項與 W2 改 imp-app 的 SKILL pair，[[Task 162]] 也改它。
  - c4、chinese 與 `Wireframe-tmp.md` 沒有其他還沒完成的 task 在改。
- 第 5 項改 [code_hashes.py](../skill-groups/common/skills/imp-app/scripts/code_hashes.py)，是 script；其他都改 Markdown。

**表 1：18 個不清楚之處與 X1 的現況、建議與決定**

| # | 不清楚之處 | 現況 | 建議 | 決定 |
| --- | --- | --- | --- | --- |
| 1 | vibe 的第二行「Start it with node server.js. Do the real work in Python.」只重述固定的形狀，算不算一行 requirement（438 行） | Prompt Examples 的 vibe 範例本身就有這一行（307 行），規則是「every remaining prose line」都是 requirement；它當成第 2 個 requirement | 範例拿掉這一行，不把固定的形狀當成需求 | 照建議 |
| 2 | lifecycle record 的 `history` 每一筆有哪些欄位（49、544 行） | 沒有規定；它用 `{command, at, run, note}` | glossary 寫明這四個欄位 | 照建議；deploy 的 `target` 與 `adopted` 那一筆的 note 也寫進 glossary |
| 3 | vibe「Get that agreed before writing code」的同意記在哪裡（514–515 行） | `step_1.yaml` 沒有這個欄位；它沒有另外記 | `step_1.yaml` 加 `agreed`：說了什麼、使用者怎麼答 | 照建議 |
| 4 | reverse 寫 `Wireframe-tw.md` 是否也用 chinese skill（590–591 行） | doc 有寫（898 行附近），reverse 沒寫，`Wireframe-tmp.md` 只說沒有 -tw template；它也用 chinese skill | reverse 照 doc 的寫法，用 chinese skill 並婉拒它的 commit | 照建議；存 parity 的輸出、修好 failure、婉拒 commit，`step_2.yaml` 與 README 的 Dataflow 一起改 |
| 5 | app dir 在 git work tree 裡、但被 ignore 時，`code-diff-1.txt` 是空的（113、475、850–856 行） | `code_hashes.py` 記下 HEAD，`--diff` 寫出 0 byte 的檔，再把每個檔列為 untracked；它照 854 行把每個檔整份讀過 | `code_hashes.py` 沒有 tracked 的檔時不寫空的 diff，`diffNote` 說明原因 | 照建議 |
| 6 | `--filename` 的「there」指 Working Dir 還是 `.playwright-cli\`（592、722、865 行） | 實際存在 cwd，也就是 Working Dir，例如 `doc-1-open.yaml` | 三處改成「into the Working Dir」 | 照建議 |
| 7 | 只多一個 user action、沒有新的 component 或 relationship 時，算不算改了 C4 model 的結構（633–634 行） | 規則已寫「adds, removes or splits a component, or moves a relationship」；它不寫 dsl 草稿（`dslDraft: —`），是對的 | 補一句：新的 user action 不算改結構 | 照建議：新的 user action，或既有 component 的新 dynamic view，都不算改結構 |
| 8 | 副本怎麼換到空的 port（647 行） | 它改了副本的 `app.config.json`，8811 改成 8812 | 寫明改副本的 **app config** 的 `port` | 照建議；也寫明 `port` 是副本與 app dir 唯一的差別 |
| 9 | probe 只用 HTTP，還是也用瀏覽器（648–649 行） | 它兩種都做，都寫進 `update-1-probes.txt` | 照每一個 obligation 的 Proven by 證明：unit test 由下面跑的 test runner，頁面上看得到的由 playwright-cli 在副本上做，request 用 HTTP；`update-{K}-probes.txt` 寫 HTTP 的 request 與回應，以及每份 snapshot 的檔名 | 照修正後的建議 |
| T1 | 刪掉 template 的說明行時，`> Version:` 行算不算要留的連結 | [[Task 161.3]] 之後 48–49 行是「Also remove each other line that starts with `>`」，只留連結與 STE header note；它引用的是舊寫法 | 不改，或在那句加「including `> Version:`」 | 照建議：那句後加「Also remove the `> Version:` line.」 |
| T2 | component 的句子沒說兩個檔時怎麼寫 | 464 行「the file `{FILE}`」；checker 要每個檔各自用 backtick 包起來 | template 加兩個檔時的寫法 | 照建議：寫「the files」，每個檔各自用 backtick，以 `public/index.html` 與 `public/page.js` 為例 |
| T3 | `mountedAt` 是固定句，但這個 app 沒有讀這個 option | 401 行，hub 的段落固定寫這一句；它留著，另加一句說明 | 那一行留著；template 加一句：handler 不讀 `mountedAt` 時，留著那一行，並說明 handler 怎麼在任何 prefix 下回答（hub 一定傳這個 option） | 照修正後的建議 |
| C1 | 「the action of the control」沒說哪一個 control | [c4-modeling-rules.md](../skill-groups/common/skills/c4/references/c4-modeling-rules.md) 70 行；Swap 與 Convert 都呼叫 `./api/convert`，它把 Swap 併進 `Dynamic-index-form` | 寫明是哪一個 control，或以 Swap 與 Convert 為例 | 照建議：以放這些 control 的元素命名（例如 form），說明裡列出每個 control（例如「Convert or Swap」） |
| C2 | views 是空的時候，zsh 的 `rm -f views/*.mmd` 回 `no matches found`，串起來的指令中斷 | c4 Step 5（315 行）只說移除，沒有給指令 | 給一個沒有檔時也不出錯的指令 | 照建議：例子 `find views -maxdepth 1 -name '*.mmd' -delete` |
| Z1 | 檔在 repo 裡、但被 ignore，算不算「not in a git repository」 | chinese Step 4（396 行）只寫「not in a git repository」；它照樣問要不要 commit，再婉拒 | 加「or git ignores it」 | 照建議；檢查方法 `git check-ignore <file>` |
| Z2 | twin 一直 untracked，所以每次 doc 都判 FULL，並問要不要整份覆寫 | `diff_md.py` 沒有 baseline 時判 FULL，是設計如此；只發生在被 ignore 的 `artifacts/` | 不改 chinese，在 imp-app 註明這個情況 | 不改：X1 之後測試用的 app 有 commit，原因就沒有了 |
| W1 | 「# 2 Tables」沒說頁面沒有表格時怎麼寫 | template 沒說；它寫「The page has no table.」 | 加一句：沒有表格就寫「The page has no table.」 | 照建議：保留章名，只寫這一句 |
| W2 | `{WHICH_WINDOW_WIDTH}` 怎麼量 | imp-app 沒提；reverse 時它沒量，只寫「default」，doc 時量到 1280×720 | 掃描前以 `playwright-cli resize 1280 720` 固定，再以 `playwright-cli eval "innerWidth + ' by ' + innerHeight"` 讀回，寫進 Scanned 行（Step 2 的 591 行與 doc 的 865 行） | 照修正後的建議 |
| X1 | 測試用的 app 放在被 ignore 的 `artifacts/`，Z1 與 Z2 由此而來（使用者在 Z2 時提出） | `artifacts/` 在 `.gitignore`；`artifacts/UnitConv159` 的 `docs/c4/.structurizr/logs/structurizr.log` 有家目錄的絕對路徑 | 改放 git 追蹤的 `experiment/` | 照建議：見「使用者的回答」 |

### 要問使用者的問題

- ✅ 表 1 的每一個不清楚之處改不改、怎麼改，逐項問。
- ✅ X1：`experiment/` 的名稱、要不要公開、`.structurizr/` 怎麼辦、留多少、誰 commit、`artifacts/UnitConv159` 怎麼辦、規則寫在哪裡。
- ✅ 寫進本 task 的方式：決定記在哪裡、本 task 做不做改動、Step 怎麼分、標題、驗證、commit、chinese 怎麼和 [[Task 168]]、[[Task 170]] 錯開。

### 使用者的回答

- 18 項逐項白話說明後，使用者都照建議；第 9 項、T3 與 W2 照我重看之後修正的建議，表 1 的「建議」欄已改成修正後的版本。
- Z2 時使用者提出把 UnitConv159 放進 git 追蹤的目錄（X1）；Z1 仍照建議，Z2 改成不改。
- X1：
  - 目錄是根目錄的 `experiment/`，git 追蹤，publish 時一起公開，`publish_snapshot.py` 的 `EXCLUDED` 不加。
  - `.gitignore` 加 `experiment/**/.structurizr/`：那是 Structurizr 的快取，它的 log 有絕對路徑。
  - 每個 skill 只留最近一個測試 app，新的驗證 run 建 app 時刪掉同一個 skill 的舊 app。
  - 跑測試的 subagent 一律婉拒 commit，由主 session 以 `task N:` 前綴與 blob staging 一起 commit。
  - `artifacts/UnitConv159` 搬到 `experiment/UnitConv159`，以 `task 167:` commit。
  - 規則寫在 `AGENTS.shared.md`，改完跑 `gen_config.py`。
- 寫入：
  - 表 1 加「決定」欄，另加 X1 一列；標題維持 18 個。
  - 本 task 自己把改動做完，Step 按檔分，同一個檔的 README 與 twin 一次改完。
  - 驗證：每個 Step 跑那個 skill 的 README 給的檢查，全部改完再由一個只讀 SKILL.md 的 subagent 在 `experiment/` 跑一輪。
  - 先一個寫決定的 commit，之後每做完一個 Step 各自 commit。
  - chinese 的 Step 排最後，做之前看 `git status`，有別的 session 沒 commit 的 chinese 改動就等它 commit。

## 4. 要做的

- ✅ Step 1 - X1：把 `artifacts/UnitConv159` 搬到 `experiment/UnitConv159`，`.gitignore` 加 `experiment/**/.structurizr/`，`AGENTS.shared.md` 寫測試 app 的規則，跑 `gen_config.py`。
  `.gitignore` 早已有 `.structurizr/`，各層都適用，所以不用加。
- ✅ Step 2 - imp-app 的 SKILL pair：第 1、2、3、4、6、7、8、9 項與 W2；第 4 項連同 README pair 的 Dataflow。
  先讀 imp-app 的 README，照「When the Skill Is Changed」做，並和 [[Task 162]] 錯開。
- ✅ Step 3 - [code_hashes.py](../skill-groups/common/skills/imp-app/scripts/code_hashes.py)：第 5 項，沒有 tracked 的檔時不寫空的 diff，`diffNote` 說明原因；SKILL pair 寫 `diffNote` 的地方一起改。
- ✅ Step 4 - imp-app 的 `Wireframe-tmp.md`：W1。
- ✅ Step 5 - gen-rsdc-app 的 `RSDC-App-tmp.md` 與 `RSDC-App-tmp-tw.md`：T1、T2、T3；先讀 gen-rsdc-app 的 README，並和 [[Task 161]] 錯開。
- ✅ Step 6 - c4：C1 改 `c4-modeling-rules.md` 與它的 twin，C2 改 SKILL pair 的 Step 5；先讀 c4 的 README。
- ✅ Step 7 - chinese 的 SKILL pair：Z1；先讀 chinese 的 README，做之前看 `git status`。
- ✅ Step 8 - 驗證：一個只讀 SKILL.md 的 subagent 在 `experiment/` 跑 vibe、reverse、update 與 doc，見「驗證」。

## 5. 驗證

- 18 個不清楚之處與 X1 各有決定，要改的都已改，結果記在「日誌」。
- 改過的 SKILL pair、README pair 與 template pair 走 chinese 的流程，parity 0 failure，`--verify` 與 md-style 通過。
- 對改過的 skill 跑一輪 check-skill，沒有本 task 帶進來的 issue。
- 一個只讀 SKILL.md 的 subagent 在 `experiment/` 的一個新 app 跑 vibe、reverse、update 與 doc，這 18 個地方不再要它自己決定，doc 之後 `check_rsdc.py --c4` 沒有 `[FAIL]`；它取代 `experiment/UnitConv159`。
- `check_tasks.py` 通過。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-26

#### 當天摘要

- 開 task
  - 從 [[Task 159]] Step 7 的驗證開出；21 個不清楚之處去掉 Prompt 與 Structurizr local，收 19 個。
  - 問了 7 個問題：一個 task、標題以 run 261126.1 指出來源、⬜、Related 列 [[Task 159]] 與 [[Task 162]]。
- 收集資料
  - 核對每個不清楚之處在現在的檔裡怎麼寫、run 261126.1 實際怎麼做，寫成表 1 的建議；問了 6 個問題。
  - chinese 的 run record 時間（Z3）移到新的 [[Task 169]]，剩 18 個。
- 逐項問
  - 18 項逐項白話說明，都照建議；第 9 項、T3 與 W2 的建議重看後修正。
  - Z2 時使用者提出測試 app 放進 git 追蹤的 `experiment/`（X1），問了 8 個問題，Z2 因此不改；寫入前問了 7 個問題。
- Step 1 到 Step 4
  - X1：UnitConv159 搬到 `experiment/`，`AGENTS.shared.md` 加 Test Apps；`.gitignore` 早有 `.structurizr/`。
  - imp-app 的 SKILL pair 改第 1 到 4、6 到 9 項與 W2，README 的 Dataflow 加兩個 record。
  - `code_hashes.py` 在 git 沒有追蹤任何改過的 code file 時不寫空的 diff；`Wireframe-tmp.md` 說沒有表格時第 2 章怎麼寫。
- Step 5 到 Step 7
  - `RSDC-App-tmp.md` 與中文版加 T1 到 T3 三處寫完就刪的說明，`check_ste.py` 與 `check_rsdc.py --standard` 通過。
  - c4 加 C1 的命名與 C2 的 `find ... -delete`；chinese 的 Step 4 在 git 忽略 source file 時跳過 commit（Z1），等 [[Task 171]] commit 之後才改。
  - 重記 32 筆 README 的 header quote，CHANGES.md 加一筆；imp-app 的 RSDC-Standard.md 留給 [[Task 161]]。
- Step 8：驗證 run
  - 一個只讀 SKILL.md 的 subagent 在 `experiment/UnitConv167` 跑 vibe、reverse、update 與 doc（imp-app run 261126.2），18 項都照新寫法做，`check_rsdc.py --c4` PASS。
  - 它另記下 24 個新的不清楚之處；`experiment/UnitConv159` 由 UnitConv167 取代。

#### 當天成果

- 狀態：進行中——18 個不清楚之處與 X1 都已決定並改好，驗證 run 已跑完，`/check-skill` 還沒跑。
- 改了 imp-app、gen-rsdc-app 的 template、c4 與 chinese，見表 1 的「決定」。
- commit：`38196ca8` 收集資料、`ac05560f` 決定、`c191976d` Step 1、`ce10abb1` Step 2、`dc4559ae` Step 3、`9b2731e9` Step 4、`e3aa995b` Step 5、`a2cb1a95` Step 6、`10608b5c` Step 7、`9938aff9` Step 8 的驗證 run。

### 2026-11-27

#### 當天摘要

- check-skill
  - check-skill run 261126.8 檢查 imp-app、gen-rsdc-app、c4 與 chinese，找到 13 個 issue、21 個 recommendation；只有 imp-app 1.3 由本 task 帶進來。
  - 修 imp-app 1.3：parity 檔改名為 `reverse-{K}-parity-wireframe.txt`，列進資料檔清單；Working Dir 那一行也列出 `--filename` 存的 snapshot。
  - Wireframe-tmp.md 的 `{WHICH_WINDOW_WIDTH}` 改成 `{WHICH_WINDOW_SIZE}`，因為 W2 寫的是寬乘高；gen-rsdc-app 4.2（Step 2 重述 c4 的 export）是較舊的問題，沒有改。
- 另開 [[Task 173]]
  - 24 個新的不清楚之處問了 7 個問題後，17 個收進 [[Task 173]]；第 5、6、7 點交給 [[Task 162]]，第 11 點交給 [[Task 161]]，第 24 點交給 [[Task 169]]，各在日誌加一項。

#### 當天成果

- 狀態：完成——18 個不清楚之處與 X1 都已決定並改好，驗證 run 261126.2 照新寫法做；check-skill run 261126.8 找到的 Task 167 問題已修，新的 17 個不清楚之處交給 [[Task 173]]。
- 兩個 twin 通過 `check_parity.py` 與 `diff_md.py --verify`。
