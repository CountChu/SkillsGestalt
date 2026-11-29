# Task 158.3 - 各 skill 的 Step 0 script 擋錯的輸入

**Status**：
- 完成——c4、gen-rsdc-skill、imp-app、imp-home、write-note 與 write-topic 的 Step 0 都跑自己的 Gate，表 1 的 14 條與 llmWikiDir 那一條由 script 查，md 只留指向 `gate.md` 的一句。

**Goal**：
- 6 個 skill 各自在 Step 0 的 script 擋錯的輸入，例如 platform、note 是否存在、title 的禁用字元、上一次 run 的值。
  - 每條規則的 md 縮成一行指向檢查；檢查擋下錯時，錯誤訊息寫出違反哪一條、在哪一行、怎麼改。

**Raised**：
- 2026-11-27，[[Task 158]] 盤點規則並排出優先順序之後，使用者選了這一項。

**Depends on**：
- —

**Related**：

- —

## 1. 背景

- 這一項的規則與評估來自 [rule-inventory.md](../dashboard/rule-inventory.md) 的表 10；[[Task 158]] 的結論寫了怎麼排序。
- [[Task 158.5]] 結案時留下一件事給本 task：imp-home「第一次 update 之後拒絕 gen」只寫在 SKILL.md；表 1 的 imp-home lifecycle 那一列寫好 gate script 之後，替它寫 test，並拿掉 imp-home README 手動那一條的 gen 部分。
- 共 14 條規則，找得到的犯錯共 0 次：

**表 1：要處理的規則**

| 規則在哪裡 | 規則 | 怎麼做 | 犯過幾次 |
| --- | --- | --- | --- |
| `c4/SKILL.md` L83–84 | 只在 macOS 與 Linux 上跑（Viewer Opener 要用 process tools 與獨立的 session） | 在 c4 的 Step 0 script 檢查 platform，非 macOS／Linux 就停 | 0 |
| `gen-rsdc-skill/SKILL.md` L138–140 | RSDC standard 與 template 決定 RSDC 的內容，每次 run 整份重讀；run 中不改 standard、template、Source Scanner、RSDC Checker | Step 0 記下 standard、template、Source Scanner、RSDC Checker 的 hash，結束時比對 | 0 |
| `imp-app/SKILL.md` L185–190 | lifecycle 只能往一個方向走：lifecycle record 有 `reverse` 後拒絕 `vibe`，有 `update` 或 `doc` 後拒絕 `reverse` | imp-app 的 Step 0 gate script 讀 lifecycle record 拒絕反向 command | 0 |
| `imp-app/SKILL.md` L191–193 | 每個 command 都要說出程式是否在文件上次跟上之後又改過（code hasher 比對 code hashes） | code hasher 已比對；讓每個 command 的 Step 0 script 自動印出結果，md 只留一行 | 0 |
| `imp-app/SKILL.md` L248–258 | target 只用 registry 的名稱；deploy 沒指名 target 就拒絕（`all` 才代表全部）；一次 run 只處理一個 app dir，沒指名就問；這個檔案、template 與工具裡不寫死 app | imp-app 的 Step 0 gate script 檢查 target 在 registry、deploy 沒指名就拒絕；scan_skill.py 查寫死的 app | 0 |
| `imp-app/SKILL.md` L270–271 | `reverse` 與 `doc` 只在 macOS 與 Linux 上跑 | 在 imp-app 的 Step 0 script 檢查 platform，reverse、doc 在非 macOS／Linux 就停 | 0 |
| `imp-home/SKILL.md` L127–132、L137–138 | lifecycle 只能往一個方向走：`setup` 每個 target 只跑一次（有 lifecycle record 就拒絕）；第一次 `update` 後拒絕 `setup` 與 `gen` | imp-home 的 Step 0 gate script 讀 lifecycle record 拒絕 setup 重跑與 update 之後的 gen | 0 |
| `imp-home/SKILL.md` L133–134 | 如果 `gen` 在 target documents 最後一次修改之後跑過，`update` 要先重讀文件 | Step 0 script 比較 gen 時間與 target documents 的修改時間，需要時印出要重讀 | 0 |
| `imp-home/SKILL.md` L148–153 | setup tool 只給 `setup` 用；`setup` 之後沒有 command 改 seed | Step 0 gate 只在 setup 時呼叫 setup tool；seed 加 hash 檢查 | 0 |
| `imp-home/SKILL.md` L154–163 | 不寫死 hub；一次 run 只處理一個 target，沒指名就問；hub name 是 seed 的來源，不是目錄名稱；兩個 target 用同一個 seed entry（同一個 port）時要提出來 | Step 0 gate 檢查一個 target、沒指名就停，並比對兩個 target 是否同一個 seed entry／port；scan_skill.py 查寫死的 hub | 0 |
| `imp-home/SKILL.md` L177 | prompt 裡的 target 或 command 和上一次 run 的 `step_0.yaml` 不同時，停下並說出上一次的值 | Step 0 script 比對 prompt 與上一次 step_0.yaml 的 target、command，不同就停 | 0 |
| `write-note/SKILL.md` L46–47 | prompt 有 `notes:` 時，Step 0 先確認那個 note 在 `{llmWikiDir}` 下存在，才寫任何東西 | write-note 的 Step 0 script 檢查 `notes:` 的 note 在 {llmWikiDir} 存在，不在就停 | 0 |
| `write-note/SKILL.md` L48–50 | 不支援 tags：有 `tags:` 時在 Step 0 告訴使用者，然後繼續；不讀也不改既有的 `Tags:` | Step 0 script 偵測 `tags:` 並印出不支援；不改 Tags: 留在 md | 0 |
| `write-topic/SKILL.md` L47–50 | topic 檔名是 `<Title>.md`，放在 `{llmWikiDir}\write-topic\`；title 有禁用字元時不寫檔，在 Step 0 請使用者換一個 title | write-topic 的 Step 0 script 檢查 title 禁用字元並組出路徑，不合就停 | 0 |

- 「怎麼做」是 [[Task 158]] Step 3 的評估，動手前要再確認。

## 2. 結論

- 6 個 skill 各有一支 `scripts/gate.py`，Step 0 先跑它；它只判斷輸入、不寫檔，FAIL 以 2 結束並停下 run，WARN 只提示。
  - gen-rsdc-skill 與 imp-home 的 gate 另有 `--compare`，在最後一步比對 Step 0 記下的 fingerprint。
- 每支 gate 有 STE 的 rule doc `gate.md`、中文版與 `test_gate.py`；`SKILL.md` 的規則縮成指向 `gate.md` 的一句，原因移到 rule doc。
- 程式看不到的 3 條留在 `SKILL.md`：gen-rsdc-skill 每次整份重讀 standard 與 template、imp-home 的 setup tool 只給 setup 用、imp-app 不寫死 app。
- [[Task 158.9]] 照「gate 與取號分開」以 `common/scripts/save_step.py --new-run` 取號，6 個 skill 的 Step 0 跑 gate 也跑 step saver；Forge 不用做事。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 表 1 每條規則的原文，以及現有的 script 已經查了什麼。
- ✅ 改了之後會影響哪些 skill、rule doc、twin 與 Forge。

### 收集的資料

- 本 task 開出之後，[[Task 165.3]] 把 `wikiDir` 換成 `llmWikiDir`（所有 Forge 共用的 LLM wiki），並加了一條 Step 0 的規則：`config.yaml` 沒有 `llmWikiDir` 時停下，什麼都不寫。
  - 寫成這一句的有 4 個 skill：ask-note L124、write-note L96、write-note-new-files L94、write-topic L107。
  - check-wiki-doc 也讀 `llmWikiDir`，但 `SKILL.md` 沒有這一句。
- 同一段時間，imp-app 的 `SKILL.md` 多了一行，表 1 的兩列行號各加 1；write-note 與 write-topic 兩列的 `{wikiDir}` 改成 `{llmWikiDir}`，行號沒變。
- 表 1 的 14 條規則在 6 個 skill：c4、gen-rsdc-skill、imp-app、imp-home、write-note 與 write-topic；Goal 寫的「13 個 skill」是開 task 時的數，現在照表 1 是 6 個。
- 現在誰查這些規則：

**表 2：表 1 的規則現在由誰查**

| 規則 | 現在誰查 | 還差什麼 |
| --- | --- | --- |
| c4 只在 macOS 與 Linux 上跑 | agent：Step 0 一句「On Windows, stop」 | 沒有 script |
| gen-rsdc-skill 的 standard、template、Source Scanner 與 RSDC Checker 在 run 中不改 | 沒有人查：Step 0 沒有 script | 記下 hash，結束時比對 |
| imp-app 的 lifecycle 單向 | agent：Step 0 讀 lifecycle record，照 SKILL.md 的 gate 判斷 | 沒有 gate script；`resolve_session.py` 只找 Run Number |
| imp-app 每個 command 都說出程式是否又改過 | `code_hashes.py --compare`，Step 0 已跑它 | 只剩把 md 縮短 |
| imp-app 的 target 只用 registry 的名稱，deploy 沒指名就拒絕 | `deploy_app.py`：只接受 registry 的名稱，沒指名就不寫，在 Step 6 才查 | Step 0 沒有查；一次一個 app dir、不寫死 app 也沒有 script |
| imp-app 的 reverse 與 doc 只在 macOS 與 Linux 上跑 | agent：Step 0 的 gate 一句 | 沒有 script |
| imp-home 的 lifecycle 單向 | `setup_target.py` 拒絕已有 lifecycle record 的 target；其他 command 由 agent 照 Step 0 的 gate 判斷 | gen 與 update 的 gate 沒有 script |
| imp-home 的 gen 之後 update 先重讀文件 | agent | 比較時間的 script |
| imp-home 的 setup tool 只給 setup 用 | agent | seed 的 hash |
| imp-home 一次一個 target、兩個 target 同一個 seed entry 或 port 要提出來 | agent：Step 0 查 port 有沒有被占 | 沒有 script |
| imp-home 的 prompt 與上一次 `step_0.yaml` 不同時停下 | agent | 沒有 script |
| write-note 的 `notes:` 的 note 要存在 | agent | write-note 沒有任何 script |
| write-note 的 `tags:` 不支援 | agent | 同上 |
| write-topic 的 title 禁用字元 | agent：Step 0 問使用者換 title | write-topic 沒有任何 script |

- 會受影響的檔：
  - 6 個 skill 的 `SKILL.md`，其中 c4、gen-rsdc-skill、imp-app 與 imp-home 有中文版；每個 skill 的 README 與中文版的 Files Each Step Uses、change tree 與檢查。
  - 新的 gate script 各有 rule doc、中文版與 `test_*.py`，照「使用者的回答」那一條。
  - Forge 用 common 的 skill，不用另外做事；只有 Forge 自己的 skill 想照做時才要看 CHANGES.md。
- 會碰到的其他 task：
  - [[Task 158.9]] 要寫共用的 `new_run.py`，每個 skill 的 Step 0 跑它；本 task 的 gate 也在 Step 0。
  - [[Task 162]] 進行中，會改 imp-app 的 `SKILL.md`，與表 1 的 imp-app 4 列改同一份檔。

### 要問使用者的問題

- ✅ 表 1 的每一條要不要做、怎麼做；擋下用 FAIL 還是 WARN。
- ✅ [[Task 165.3]] 加的那條規則（沒有 `llmWikiDir` 就停下）要不要在表 1 加一列，由 4 個 skill 的 Step 0 script 檢查；check-wiki-doc 要不要也加這一句。

### 使用者的回答

- rule doc 與 rule script 保持一致：每條規則一個編號，script 印出的編號與 rule doc 的標題一一對上；每條規則的對錯例子寫進 rule doc，跑 rule script 驗證（[[Task 158]]）。
- 表 1 的 14 條都做。
- 每個 skill 一支 gate script，放在它自己的 `scripts/`。
- 該停的是 FAIL，以 2 結束：lifecycle、platform、target、note 不存在、title 的禁用字元；只提示的是 WARN，以 0 結束：程式又改過、`tags:`、要重讀文件。
- gate 與取號分開：gate 只判斷輸入、不寫檔；[[Task 158.9]] 的 `new_run.py` 只取號與寫 run record。
- imp-app 排最後，動手前看 [[Task 162]] 的進度。
- 每支 gate 有 rule doc、中文版與 `test_gate.py`：每條規則一個編號、對錯例子與訊息，每條一個對、一個錯的 case。
- 表 1 加一列：config.yaml 沒有 `llmWikiDir` 就停下，只由 write-note 與 write-topic 的 gate 查；ask-note、write-note-new-files 與 check-wiki-doc 不為這一條加 script。

## 4. 要做的

- ✅ Step 1 - 收集資料，問使用者 7 個問題，寫出要做的。
- ✅ Step 2 - c4：`gate.py` 查 platform；rule doc、中文版與 `test_gate.py`；SKILL.md 的 Step 0 與中文版改成跑它，規則在 md 縮成一行；README 與中文版照它的 When the Skill Is Changed 改並跑檢查。
- ✅ Step 3 - write-note 與 write-topic：各一支 `gate.py`，查 `llmWikiDir`、`notes:` 的 note、`tags:`（WARN）與 title 的禁用字元；其餘同 Step 2。
- ✅ Step 4 - gen-rsdc-skill：`gate.py --record` 在 Step 0 記下 standard、template、Source Scanner 與 RSDC Checker 的 hash，`--compare` 在最後一步比對；其餘同 Step 2。
- ✅ Step 5 - imp-home：`gate.py` 查 lifecycle、一次一個 target、同一個 seed entry 或 port、prompt 與上一次 `step_0.yaml`、seed 的 hash，以及 gen 之後要重讀文件（WARN）；其餘同 Step 2，並照 [[Task 158.5]] 留下的那一點替拒絕 gen 寫 test。
- ✅ Step 6 - imp-app：先看 [[Task 162]] 的進度；`gate.py` 查 lifecycle、reverse 與 doc 的 platform、target 在 registry、一次一個 app dir，並在 Step 0 印出 `code_hashes.py --compare` 的結果；其餘同 Step 2。
- ✅ Step 7 - 驗證、CHANGES.md（Forge 不用做事時寫 No Forge change），結案。

## 5. 驗證

- 每條做了的規則：寫錯的例子被擋下，錯誤訊息寫出修法；寫對的例子通過。
- repo 現有的檔都通過新的檢查，或列出要修的檔。

**表 3：驗證結果**

| 檢查 | 結果 |
| --- | --- |
| 6 支 `test_gate.py` | c4 3、write-note 8、write-topic 4、gen-rsdc-skill 3、imp-home 14、imp-app 16 個 case 都通過 |
| 這台電腦上的 c4、write-note 與 write-topic 的 gate | 都是 PASS |
| imp-app 的 gate 對 `experiment/UnitConv173` | test 與 update 是 PASS，reverse 照規則 1 是 FAIL |
| gen-rsdc-skill 的 `gate.py --record` | 印出 5 個檔的 fingerprint |
| 6 份 `gate.md` 的 `check_ste.py --ste` | 都是 PASS，imp-home 留 port 的技術用字 WARN |
| `check_parity.py`：6 組 rule doc、4 組 SKILL 與 4 組 README | 0 failure |
| `run_skill_checks.py`：6 個 skill | 沒有 FAIL |
| `lint_skill.py --all` | 沒有 FAIL |

- imp-home 的 workspace 裡沒有 target，它的 gate 只由 `test_gate.py` 驗證。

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

- 提出
  - [[Task 158]] 的 Step 5 開出這個 sub task；背景的表 1 列出 14 條規則與 Step 3 的評估。
- 行號與 llmWikiDir
  - imp-app 的兩列行號各加 1；write-note 與 write-topic 兩列的 `{wikiDir}` 改成 `{llmWikiDir}`（[[Task 165.3]]）。
  - [[Task 165.3]] 加的「沒有 `llmWikiDir` 就停下」記進「收集的資料」。

#### 當天成果

- 狀態：尚未開始——[[Task 158]] 的 Step 5 開出，還沒開始收集資料。
- 背景的表 1 改了 4 列。

### 2026-11-28

#### 當天摘要

- 收到 [[Task 158.5]] 的一點
  - imp-home 拒絕 gen 的檢查交給本 task，記在背景。
- 行號又移了
  - [[Task 161.4]] 與 [[Task 141]] 加了句子，表 1 的 5 列行號跟著改。
- Step 1 完成：資料與問題
  - 表 1 的 14 條在 6 個 skill，表 2 列出現在誰查每一條；使用者回答 7 個問題，要做的有 7 個 step。
- Step 2 到 Step 6 完成：6 個 Gate
  - c4、write-note、write-topic、gen-rsdc-skill、imp-home 與 imp-app 各有 `gate.py`、rule doc、中文版與 `test_gate.py`，`SKILL.md` 與 README 跟著改。
  - write-topic 的 Step 0 還寫著 run record 的 `prompt` 欄，是 [[Task 169]] 漏改的一句，一起改了。
- Step 7 完成：驗證與結案
  - 6 支 test 的 48 個 case 都通過，現有的檔都過新的 gate，見表 3。

#### 當天成果

- 狀態：完成——c4、gen-rsdc-skill、imp-app、imp-home、write-note 與 write-topic 的 Step 0 都跑自己的 Gate，表 1 的 14 條與 llmWikiDir 那一條由 script 查，md 只留指向 `gate.md` 的一句。
- 驗證的結果見「5. 驗證」的表 3。
- commit：[[Task 158.5]] 的 `713fc53c`，以及 `fb3787dc`、`fad392b4`、`d5c9dbf1`、`def7ddbc`、`0b97e6ab`、`365b82a5`、`d2b796a5` 與結案的 commit，只在本機的 repository。
- 留下的：[[Task 158.9]] 的共用 script 做好後，照「gate 與取號分開」接上各 skill 的 Step 0。

### 2026-11-29

#### 當天摘要

- 跟上 [[Task 158.9]]
  - [[Task 158.9]] 沒有寫 `new_run.py`，而是把 `save_step.py` 搬到 `common/scripts/`，以 `--new-run` 取號；結論的名稱照它改。
  - 6 個有 gate 的 skill 的 Step 0 都跑 step saver，與 gate 分開；imp-home 先取號再跑 gate，其餘先跑 gate。
    2026-11-28 留下的那一件因此做完。

#### 當天成果

- 狀態：完成——c4、gen-rsdc-skill、imp-app、imp-home、write-note 與 write-topic 的 Step 0 都跑自己的 Gate，表 1 的 14 條與 llmWikiDir 那一條由 script 查，md 只留指向 `gate.md` 的一句。
- 結論的 `new_run.py` 改成 `save_step.py --new-run`；「留下的」那一件由 [[Task 158.9]] 做完。
