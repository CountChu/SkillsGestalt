# Task 159 - 釐清 imp-app run 261120.1 記下的 7 個不清楚之處

**Status**：
- 完成——imp-app 的 5 項與 `depends_on.py` 都已改並 commit，第 1 項移到 [[Task 162]]；驗證 run 的新做法都出現，`--c4` 沒有 `[FAIL]`，它記下的 19 個不清楚之處另開 [[Task 167]]。

**Goal**：
- imp-app 的 5 個不清楚之處，每一個都決定改不改 SKILL pair，要改的就改：
  - 後續指令 append 到 MD report 時，header 的 Prompt 要不要換：移到 [[Task 162]]，它拿掉 MD report。
  - doc 改 wireframe 時，可不可以啟動 app 去看頁面。
  - wireframe 的中文版由誰寫，要不要跑 chinese skill。
  - `doc-{K}/` 裡除了 `c4-export/`，還有 checker 自己的輸出。
  - update 在副本上跑的測試，不在 MUST FOLLOW 的資料檔清單裡。
- gen-rsdc-app 的 `depends_on.py record` 範例：app dir 不在 vault 或 git 底下時要加 `--root`，決定改不改，要改的就改。
- `playwright-cli fill` 遇到負數要在值前加 `--`：不改 external 的 playwright-cli，改呼叫它填數字的 skill。

**Raised**：
- 2026-11-20，[[Task 136]] 第 5 章的驗證（imp-app run 261120.1）由一個只讀 SKILL.md 的 subagent 跑，它記下 7 個不清楚之處；使用者決定 [[Task 136]] 標完成，這 7 個另開 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 136]] - 探討 imp-app update 改成先改 code、再改 RSDC 與相關文件 | 7 個不清楚之處來自它第 5 章的驗證。 |
| [[Task 136.1]] - imp-app 加 doc 指令，update 改成只改程式 | 其中 4 個在它加的 doc 指令與改過的 update。 |
| [[Task 162]] - imp-app 拿掉 MD report，歷史合併進 History.md | 第 1 項的 MD report 由它拿掉，所以第 1 項不在本 task 做。 |
| [[Task 165]] - wikiDir 拆成 reportDir 與 llmWikiDir，每個 workspace 都是 vault | 它改 imp-app 的連結與 MD report 的位置；兩邊改同一個 SKILL pair 時錯開。 |
| [[Task 167]] - 釐清 imp-app run 261126.1 記下的 18 個不清楚之處 | Step 7 的驗證記下的不清楚之處由它處理。 |

## 1. 背景

- [[Task 136]] 的驗證：subagent 只讀 [imp-app 的 SKILL.md](../skill-groups/common/skills/imp-app/SKILL.md)，在 scratchpad 做一個單位換算器 UnitConv，依序跑 vibe、reverse、update、doc，Run Number 是 261120.1。
  驗證通過：doc 之後 `check_rsdc.py --c4` 是 PASS 48、0 FAIL、0 WARN。
- 它跑的時候遇到 7 處 SKILL.md 沒有說清楚、要自己判斷的地方，記在 [[Task 136]] 的「日誌」2026-11-20：
  - imp-app 5 處，見 Goal 的第一項。
  - [gen-rsdc-app 的 SKILL.md](../skill-groups/common/skills/gen-rsdc-app/SKILL.md) 1 處：`depends_on.py record` 的範例。
  - `skill-groups/external` 的 playwright-cli 1 處：`fill` 的值是負數時，被當成選項。
- 這次的 run data 留著：Working Dir 是本 repo 的 `checkpoints/imp-app/261120.1/`，git 忽略它；run record 是 `database/skill-runs/imp-app/261120.1.yaml`。
  只有 UnitConv 這個 app dir 在 scratchpad，重開機可能被清掉。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ imp-app 的 SKILL pair 對 MD report header、doc 的 wireframe、`doc-{K}/` 的內容與資料檔清單現在怎麼寫。
- ✅ gen-rsdc-app 的 `depends_on.py record` 範例，以及 `depends_on.py` 不加 `--root` 時怎麼找 root。
- ✅ 哪些 skill 用 `playwright-cli fill` 填數字，它們現在怎麼寫。
- ✅ 每一個改動會不會影響 Forge，要不要記進 [CHANGES.md](../skill-groups/common/CHANGES.md)。
- ✅ chinese skill 能不能翻譯沒有 template 的檔，例如 `Wireframe.md`（第 3 項）。
- ✅ test runner 在 Working Dir 怎麼給 `unit-tests-{K}.json` 編號；Step 3、4、7 共用一串編號時，step 檔能不能分出是哪一個指令寫的（第 5 項）。
- ✅ 實際跑一次 `playwright-cli fill <ref> -- "-300"`，確認值能填進欄位（第 7 項）。

### 收集的資料

- 行號是 [imp-app 的 SKILL.md](../skill-groups/common/skills/imp-app/SKILL.md) 的，另外註明的除外；每一處的資料見表 1。
- 用到 playwright-cli 的只有 imp-app：Step 2 的 wireframe 掃描（584–585 行）與 Step 4 的 UI test（709–711 行）。
  [playwright-cli 的 SKILL.md](../skill-groups/external/skills/playwright-cli/SKILL.md) 的 `fill` 範例都是字串，沒有提到以 `-` 開頭的值。
- Forge：imp-app 與 gen-rsdc-app 都在 common；改變行為的改動要記進 CHANGES.md，只補說明、不改變行為的不記。

**表 1：7 個不清楚之處的資料**

| # | 不清楚之處 | 現在怎麼寫 | 缺了什麼 | run 261120.1 實際怎麼做 |
| --- | --- | --- | --- | --- |
| 1 | MD report header 的 Prompt | 252–254 行：後續指令只刷新 header 的 **Updated**，再 append 一節；[report-md-rules.md](../skill-groups/common/rules/report-md-rules.md) 的 Prompt 是 Step 0 保存的 invocation | 沒說 Prompt 要不要換成這一次的 invocation | subagent 自己判斷 |
| 2 | doc 改 wireframe 時啟動 app | Step 2 的 reverse 啟動 app、以 playwright-cli 掃描（583–586 行）；Step 7 只說「改動寫在落點」，結尾說沒有留下 app server 在執行（893–894 行） | 沒說 doc 能不能、要不要啟動 app 看頁面 | subagent 自己判斷 |
| 3 | wireframe 的中文版由誰寫 | 189–190 行：兩半在同一個 run 一起改；Step 7 只以 `check_rsdc.py --tw` 檢查 design pair 的 twin（880–882 行） | 沒說用不用 chinese skill，wireframe twin 也沒有檢查 | subagent 寫了自己的 script（`tw1.py`、`build_twin.py` 等），並把 parity 存成 `doc-1/parity-wireframe.txt` |
| 4 | `doc-{K}/` 的內容 | 163 行與 281 行只列 `doc-{K}/c4-export/` | `doc-1/` 實際還有 `rsdc-check-c4.txt`、`rsdc-check-tw.txt`、`parity-rsdc.txt`、`parity-wireframe.txt` | checker 與 parity 的輸出都存進 `doc-1/` |
| 5 | update 在副本上跑的測試 | 640–643 行：在 `{app}-copy-{K}` 重跑 verification obligations 與 unit test；276–282 行的資料檔清單沒有它的輸出 | 輸出存在哪、叫什麼名字 | 存成 `update-1-probe-tests.txt` 與 `update-1-probes.txt` |
| 6 | gen-rsdc-app 的 `--root` | [gen-rsdc-app 的 SKILL.md](../skill-groups/common/skills/gen-rsdc-app/SKILL.md) 296 行的範例只有 `--config`；[depends_on.py](../skill-groups/common/scripts/depends_on.py) 的 `vault_root()`（353–359 行）往上找 `.obsidian` 或 `.git`，找不到就停下，要求 `--root`，還沒輪到以 `--config` 的 skillGroups 找 template | app dir 不在 vault 或 git 底下時，範例會失敗；這比較像 script 的缺陷，不只是範例 | subagent 加了 `--root` |
| 7 | `playwright-cli fill` 的負數 | imp-app 只說用 playwright-cli 驅動頁面（709 行） | 以 `-` 開頭的值會被當成選項，要在值前加 `--` | subagent 加了 `--` |

- 第 3、5、7 項的 3 個細節已查證，結果見表 2。
  `fill` 是在 scratchpad 的 UnitConv 副本以 port 8819 跑的，跑完已關掉瀏覽器並停掉 server。

**表 2：3 個細節的查證**

| 項 | 怎麼查 | 結果 | 對做法的影響 |
| --- | --- | --- | --- |
| 3 | 讀 [chinese 的 SKILL.md](../skill-groups/common/skills/chinese/SKILL.md)，看 UnitConv 的 `Wireframe.md` 開頭 | 開頭沒有寫 template，chinese 每一行都翻（40 行）；不在 git 或中文版有沒 commit 的改動時判定 `FULL`，整份重翻（267 行）；最後的 Step 4 會問要不要 commit | 可以用；imp-app 的 doc 呼叫它時跳過它的 commit，由使用者自己 commit |
| 5 | 讀 [run_app_tests.py](../skill-groups/common/skills/imp-app/scripts/run_app_tests.py)（當時叫 `run_tests.py`）與 run 261120.1 的 `unit-tests-1.json` | `{K}` 是 Working Dir 裡最大的一個加 1（262 行），update、test、doc 共用一串；每個 json 記了 `appDir`，副本與 app dir 分得出來 | 共用編號，不另外命名；副本 server 的 log 存成 `update-{K}-server.log`，加進資料檔清單 |
| 7 | 在 UnitConv 的副本上跑 `playwright-cli fill e8 "-300"` 與 `playwright-cli fill e8 -- "-300"` | 不加 `--`：報錯 `Unknown options: --0, --3`，欄位還是 `1`；加 `--`：欄位是 `-300` | 照第 7 項的決定加一句，範例寫 `playwright-cli fill <ref> -- "-300"` |

### 要問使用者的問題

- ✅ 7 個不清楚之處，每一個改不改、怎麼改；建議：
  - 1：⊘ 不問，MD report 由 [[Task 162]] 拿掉，這一項跟著消失。
  - 2：可以啟動 app，照 reverse 掃描的規則：用 playwright-cli、從 Working Dir 執行、用空的 port，看完就停掉 server。
  - 3：doc 改過的兩個 twin 都走 chinese skill，與 reverse 時 gen-rsdc-app 的做法一致。
  - 4：163 行與 281 行改成 `doc-{K}/` 存 C4 export 與 checker 的輸出。
  - 5：資料檔清單加一項，例如 `update-{K}-probes.txt`，存 Step 3 在副本上跑 probe 與 unit test 的輸出。
  - 6：改 `depends_on.py`：找不到 vault 時，不停下，改以 `--config` 的 skillGroups 找；範例不用改。
  - 7：imp-app 在 Step 2 與 Step 4 用 playwright-cli 的地方加一句：值以 `-` 開頭時，在值前加 `--`。
- ✅ 改完要不要對 imp-app 與 gen-rsdc-app 各跑一輪 check-skill。
- ✅ `unit-tests-{K}.json` 要不要與 test、doc 共用一串編號（第 5 項）。
- ✅ 副本 server 的 log 要不要也列進資料檔清單（第 5 項）。

### 使用者的回答

- 第 1 項移到 [[Task 162]]，其他 6 項都照建議；決定與要改的檔見表 3。
- 改完只對 imp-app 跑一輪 check-skill：gen-rsdc-app 不改，第 6 項改的是 `depends_on.py`，用它的測試驗證。
- 3 個細節先查證，清楚之後才寫「要做的」。
- 驗證加一次實際的 run：在 UnitConv 上跑一次 update 加 doc；update 的需求是加一個「對調 from 與 to」的按鈕。
- 查證之後：doc 呼叫 chinese skill 時跳過它的 commit；`unit-tests-{K}.json` 共用編號；副本 server 的 log 存成 `update-{K}-server.log`，列進資料檔清單。
- 「要做的」依檔分成 6 個 step；imp-app 的改動與它的 CHANGES.md 一個 commit，`depends_on.py` 與它的 CHANGES.md 一個 commit，check-skill 與驗證各一個。
- check-skill 找到本 task 帶進來的項目，先給使用者看再套用；寫好「要做的」就停，等使用者說開始。

**表 3：7 個不清楚之處的決定**

| # | 決定 | 要改的檔 | CHANGES.md |
| --- | --- | --- | --- |
| 1 | ⊘ MD report 由 [[Task 162]] 拿掉 | — | — |
| 2 | doc 可以啟動 app 看頁面：只在改動落在 wireframe pair 時，照 reverse 的掃描規則（playwright-cli、從 Working Dir 執行、空的 port、看完停掉）；Step 0 在 doc 時也檢查 playwright-cli | imp-app 的 SKILL pair（Step 0、Step 7） | 記 |
| 3 | doc 改過的 design pair 與 wireframe pair 的 twin 都走 chinese skill | imp-app 的 SKILL pair（Step 7） | 記 |
| 4 | `doc-{K}/` 放這次 doc 的檢查輸出：C4 export、RSDC Checker 的結果（含 `ste/`）與兩半的 parity 結果；Step 7 把 checker 與 parity check 印出的東西存進 `doc-{K}/` | imp-app 的 SKILL pair（163 行、281 行與 Step 7） | 不記 |
| 5 | Step 3 對副本跑 unit test 時用 test runner，加 `--app-dir {app}-copy-{K}`；probe 的請求與回答存成 `update-{K}-probes.txt`，加進資料檔清單 | imp-app 的 SKILL pair（Step 3、資料檔清單） | 記 |
| 6 | `depends_on.py` 找不到 vault 時不停下，繼續以 `--config` 的 skillGroups 找；兩邊都找不到才報錯並要求 `--root`；gen-rsdc-app 的範例不改 | [depends_on.py](../skill-groups/common/scripts/depends_on.py) 與它的測試 | 記 |
| 7 | 值以 `-` 開頭時，在值前加 `--`：只在 MUST FOLLOW 寫一次，放在「UI test 在真的瀏覽器裡驅動」那條之後，Step 2、4、7 都適用 | imp-app 的 SKILL pair（MUST FOLLOW） | 不記 |

## 4. 要做的

- ✅ Step 1 - [imp-app 的 SKILL.md](../skill-groups/common/skills/imp-app/SKILL.md)，改行為的 3 項（第 2、3、5 項，見表 3）：
  - Step 0 在 **doc** 時也檢查 playwright-cli。
  - Step 7 在改動落在 wireframe pair 時，照 Step 2 掃描的規則啟動 app：用 playwright-cli、從 Working Dir 執行、用空的 port，看完停掉 server。
  - Step 7 改過的 design pair 與 wireframe pair 的 twin 都走 chinese skill，跳過它 Step 4 的 commit。
  - Step 3 以 test runner 對副本跑 unit test；資料檔清單的 `unit-tests-{K}.json` 改成 Step 3、4、7 各一份，加上 `update-{K}-probes.txt` 與 `update-{K}-server.log`。
  - 檢查：md-style 通過；做完停下，給使用者看 diff。
- ✅ Step 2 - [imp-app 的 SKILL.md](../skill-groups/common/skills/imp-app/SKILL.md)，只補說明的 2 項（第 4、7 項，見表 3）：
  - Working Dir 的說明（163 行）與資料檔清單（281 行）：`doc-{K}/` 放這次 doc 的檢查輸出。
  - Step 2、4、7 用 playwright-cli 的地方加一句：值以 `-` 開頭時，在值前加 `--`，例如 `playwright-cli fill <ref> -- "-300"`。
  - 檢查：md-style 通過。
- ✅ Step 3 - [imp-app 的 README.md](../skill-groups/common/skills/imp-app/README.md)：照 Step 1 與 Step 2 改 Files Each Step Uses、Dataflow 與 When the Skill Is Changed，並跑 README 寫的檢查。
- ✅ Step 4 - SKILL-tw.md 與 README-tw.md 走 chinese 的流程：parity 0 failure，`--verify` 與 md-style 通過，depends_on 記錄更新，記一筆 chinese 的 run record。
- ✅ Step 5 - [depends_on.py](../skill-groups/common/scripts/depends_on.py)：`resolve()` 在 `vault_root()` 找不到 vault 時不停下，繼續以 `--config` 的 skillGroups 找；兩邊都找不到才報錯，要求 `--root`。
  - 它沒有測試檔；在 scratchpad 重現：不在 vault 或 git 底下的檔，改前報錯，改後以 `--config` 找到 `[[RSDC-App-tmp]]`。
  - 對 repo 裡現有的記錄跑 `depends_on.py check`，結果與改前相同。
- ✅ Step 6 - [CHANGES.md](../skill-groups/common/CHANGES.md)：imp-app 一則（第 2、3、5 項），與 Step 1 到 4 同一個 commit；`depends_on.py` 一則（第 6 項），與 Step 5 同一個 commit。
- ✅ Step 7 - 驗證：對 imp-app 跑一輪 check-skill，本 task 帶進來的項目先給使用者看；一個只讀 SKILL.md 的 subagent 在 UnitConv 上跑 update（加一個「對調 from 與 to」的按鈕）加 doc；結果寫進「驗證」與「日誌」。

## 5. 驗證

- 7 個不清楚之處各有決定，要改的都已改，結果記在「日誌」。
  結果：通過，第 1 項移到 [[Task 162]]，其他 6 項見表 3，commit b4f0d285、b694eacc 與 d7548ddc。
- 改過的 SKILL pair 走 chinese 的流程，parity 0 failure，`--verify` 與 md-style 通過。
  結果：通過，chinese run 261122.2、261122.3、261126.1 與 261126.2。
- `depends_on.py`：在 scratchpad 重現，不在 vault 或 git 底下的檔改前報錯、改後以 `--config` 找到 template；repo 裡現有的記錄 `check` 的結果與改前相同。
  結果：通過，91 份 md 只差在記錄 `depends_on.py` 本身的 15 份 README，重記後相同。
- 對 imp-app 跑一輪 check-skill，沒有本 task 帶進來的 issue。
  結果：沒有完全符合，check-skill run 261126.1 找到 1 個本 task 帶進來的 issue（4.1）與 6 個相關的 recommendation，已照建議套用（d7548ddc），沒有再跑一輪；使用者決定不重跑，[[Task 167]] 改 imp-app 之後會再跑。
- 一個只讀 SKILL.md 的 subagent 在 UnitConv 上跑一次 update 加 doc：doc 啟動 app 看頁面，兩個 twin 走 chinese skill，`doc-{K}/` 與 `update-{K}-probes.txt` 照新規則，doc 之後 `check_rsdc.py --c4` 沒有 `[FAIL]`，沒有新的不清楚之處。
  結果：新做法都出現，`--c4` 通過；但記下了新的不清楚之處，所以沒有完全符合；其中 19 個另開 [[Task 167]]。
  UnitConv 已隨 scratchpad 清掉，改在 `artifacts/UnitConv159` 從 vibe 跑起，imp-app run 261126.1，見「日誌」的 2026-11-26。
- `check_tasks.py` 通過。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-20

#### 當天摘要

- 開 task
  - 從 [[Task 136]] 第 5 章的驗證開出，一個 task，Goal 分 imp-app、gen-rsdc-app、playwright-cli 三項。
  - playwright-cli 不改 external，改呼叫端。
- 收集資料
  - 讀了 imp-app、report-md-rules.md、gen-rsdc-app、`depends_on.py`、playwright-cli，以及 run 261120.1 的 Working Dir，結果寫成表 1。
  - 第 1 章改正 Working Dir 的路徑；每一個不清楚之處列出建議，還沒問。
  - 第 6 項看起來是 `depends_on.py` 的缺陷：找不到 vault 時就停下，還沒輪到以 `--config` 找 template。

#### 當天成果

- 狀態：進行中——資料已收集，每一個不清楚之處都有建議，還沒問使用者。
- 開 task 與收集資料的 commit 是 688a2e90 與 605d34e9，只在本地的 repository，不在 server 上。
- 表 1 列出 7 個不清楚之處的現況、缺口與 run 261120.1 實際的做法。

### 2026-11-21

#### 當天摘要

- 第 1 項移到 Task 162
  - 分析三種做法之後，使用者決定拿掉 MD report，把 Prompts.md 與 test、deploy 的結果一次合併進 History.md，另開 [[Task 162]]；第 1 項標 ⊘。
- 第 2 到 7 項的決定
  - 逐項白話解釋，6 項都照建議，決定見表 3。
- 查證 3 個細節並寫「要做的」
  - chinese 能翻譯沒有 template 的檔但會問要不要 commit、`unit-tests-{K}.json` 共用編號但分得出副本、`fill` 加 `--` 才填得進負數，見表 2。
  - 依檔寫出 step；`depends_on.py` 沒有測試檔，所以改在 scratchpad 重現。
- 把 Step 1 拆成兩個
  - 依會不會改變 imp-app 的行為，拆成改行為的 3 項與只補說明的 2 項，共 7 個 step。

#### 當天成果

- 狀態：進行中——第 1 項移到 [[Task 162]]，其他 6 項都照建議，3 個細節已查證，「要做的」已寫好，還沒開始 Step 1。
- 開了 [[Task 162]] 與 [[Task 163]]；表 2 與表 3 寫好，第 4 章有 7 個 step。
- commit 437c04b5、139be5b4、0ec39bfb 與 7ccab81a，只在本地的 repository，不在 server 上。

### 2026-11-22

#### 當天摘要

- Step 1：改行為的 3 項
  - Step 0 在 doc 時也檢查 playwright-cli；Step 7 在改動落在 wireframe pair 時照 Step 2 掃描頁面；Step 7 的兩個 twin 走 chinese skill 並婉拒它的 commit。
  - Step 3 以 test runner 對副本跑全部 unit test，存 `update-{K}-probes.txt` 與 `update-{K}-server.log`；`step_3.yaml` 多 `unitTests` 與 `probeFiles`；glossary 加 **chinese skill**。
  - 使用者看過 diff 後說 ok。
- Step 2：只補說明的 2 項
  - `doc-{K}/` 的說明列出內容，Step 7 把 checker 與 parity check 印出的東西存進去；`--` 的規則在 MUST FOLLOW 寫一次。
  - 另外補上英文 409 行漏掉的 doc：「Only a **test**, a **reverse** and a **doc** need `skillGroups.external`」。
- Step 3：README
  - DFD 加 `PROBES` 與 `SNAP7` 兩個節點，加 `S3 <--> UT`、`S3 --> PROBES`、`S7 --> SNAP7`，`KEEP --> S7` 改成 `S7 <--> KEEP`，都是藍色，linkStyle 重新編號；mermaid 畫得出來。
  - Files Each Step Uses、scripted-versus-not、圖的說明與相依樹跟著改。
- Step 4：兩個 twin
  - chinese run 261122.2（SKILL）與 261122.3（README），都是 INCREMENTAL；parity 0 failure，`--verify` 0 failure，md-style 不改任何行。

#### 當天成果

- 狀態：進行中——第 1 項移到 [[Task 162]]，其他 6 項都照建議，3 個細節已查證，「要做的」已寫好，還沒開始 Step 1。
- imp-app 的 SKILL pair 與 README pair 改好，還沒 commit。
- README 的 `depends_on.py check` 報 `check_rsdc.py` 與 `RSDC-Standard.md` CHANGED，是 [[Task 161]] 改的；使用者決定留給它，本 task 不重記。

### 2026-11-26

#### 當天摘要

- CHANGES.md 與 commit
  - imp-app 那則只寫改行為的 3 項；4 個 imp-app 檔、CHANGES.md 與本 task 同一個 commit；README 的 depends_on CHANGED 留給 [[Task 161]]。
- Step 5：depends_on.py
  - `vault_root()` 找不到 vault 時回傳 None，`resolve()` 繼續以 `--config` 的 skillGroups 找；兩邊都找不到時 `record` 提示 `--root`，`check` 記成 MISSING。
  - 在 scratchpad 重現：改前報錯，改後找到 `[[RSDC-App-tmp]]`；91 份 md 的 `check` 只差在記錄 `depends_on.py` 本身的 15 份 README，重記後相同。
- Step 7：check-skill run 261126.1
  - 1 個 issue、7 個 recommendation、9 個 checker defect；使用者說套用：4.1、1.1、4.2、5.1 與 6.1 照建議改，1.3 選 (a)，3.1 選 (b)，1.2 留給 [[Task 161]]。
  - 中文版走 chinese run 261126.1 與 261126.2；9 個 checker defect 只記在 run 261126.1。
- Step 7：驗證 run
  - 一個只讀 SKILL.md 的 subagent 在 `artifacts/UnitConv159` 跑 vibe、reverse、update 與 doc（imp-app run 261126.1）；我核對過，新做法都出現。
  - doc 之後 `--c4` 是 PASS 48、0 FAIL、2 WARN；副本與 app dir 的 unit test 都是 30 個全過；它啟動的東西都已停掉。
  - 它記下 imp-app 11 個、其他 skill 10 個不清楚之處；它自己的偏差是 chinese 的 run record 有幾個時間是估的，twin 沿用舊譯文、補新行後以 parity 驗證。
- 收尾
  - 問了 7 個問題：去掉由 [[Task 162]] 處理的 Prompt 與我的指示造成的 Structurizr local，其他 19 個另開 [[Task 167]]，一個 task、只開不收集資料；本 task 第 5 章的兩條照實記下，check-skill 不重跑。
  - 問的時候算成 16 個；對照 subagent 的回報，其他 skill 是 10 個不是 7 個，所以是 19 個。

#### 當天成果

- 狀態：完成——imp-app 的 5 項與 `depends_on.py` 都已改並 commit，第 1 項移到 [[Task 162]]；驗證 run 的新做法都出現，`--c4` 沒有 `[FAIL]`，它記下的 19 個不清楚之處另開 [[Task 167]]。
- commit b4f0d285、b694eacc、d7548ddc 與 8aec4842，只在本地的 repository，不在 server 上。
- 開了 [[Task 167]]，19 個不清楚之處列在它的「背景」。

### 2026-11-29

#### 當天摘要

- [[Task 158.13]] 把 imp-app 的 `run_tests.py` 改名成 `run_app_tests.py`
  - 表裡的連結改指新名字，並註明當時的名字。

#### 當天成果

- 狀態：完成——imp-app 的 5 項與 `depends_on.py` 都已改並 commit，第 1 項移到 [[Task 162]]；驗證 run 的新做法都出現，`--c4` 沒有 `[FAIL]`，它記下的 19 個不清楚之處另開 [[Task 167]]。
- 表裡 imp-app test runner 的連結改成 `run_app_tests.py`。
