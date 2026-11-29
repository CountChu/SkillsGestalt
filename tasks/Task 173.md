# Task 173 - 釐清 imp-app run 261126.2 記下的 16 個不清楚之處

**Status**：
- 完成——16 個不清楚之處都已決定並改好；驗證 run 261127.1 照新寫法做，它與 check-skill 找到的 12 個缺口由 Step 8 修好，其餘 11 個交給 [[Task 174]]。

**Goal**：
- 表 1 的 16 個不清楚之處，每一個都決定改不改，要改的就改。

**Raised**：
- 2026-11-27，[[Task 167]] Step 8 的驗證（imp-app run 261126.2）由一個只讀 SKILL.md 的 subagent 跑，它記下 24 個新的不清楚之處；使用者決定另開本 task 收其中 17 個，其餘分給別的 task 或不收；收集資料之後，第 3 點交給 [[Task 162]]，剩 16 個。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 167]] - 釐清 imp-app run 261126.1 記下的 18 個不清楚之處 | 本 task 的不清楚之處來自它 Step 8 的驗證。 |
| [[Task 162]] - imp-app 拿掉 MD report，歷史合併進 History.md | 驗證記下的三個 MD report 的不清楚之處交給它。 |
| [[Task 169]] - 檢討 run record 的欄位，每一步的時間拿掉或由 script 記 | 驗證時 run record 有估的時間，交給它。 |
| [[Task 161]] - 評估把 RSDC 的兩份 template 與填好的 RSDC 改成 STE | 填好的 RSDC 還不是 STE 的警告交給它；第 13 到 15 點改的 gen-rsdc-app 與 template，[[Task 161.4]] 也要改，改的時候錯開。 |
| [[Task 158]] - 盤點規則，評估改成 deterministic check 與省 token | 第 1 點的 claim 與第 4 點的時間格式，可以改由 script 做。 |
| [[Task 174]] - 釐清 imp-app run 261127.1 記下的 10 個不清楚之處 | 本 task 驗證 run 記下的其餘不清楚之處交給它。 |

## 1. 背景

- 驗證 run 的 Working Dir 是 `checkpoints/imp-app/261126.2`，app 在 `experiment/UnitConv167`，依序跑了 vibe、reverse、update 與 doc；# 是 subagent 回報的編號。
- 不在範圍：
  - 第 3 點（Prompts.md 的格式）與第 5、6、7 點（後續 command 的 `prompt` 蓋掉前一個、MD report 的標題、MD report 的連結目標）交給 [[Task 162]]：它要重新定義 History.md。
  - 第 11 點（填好的 RSDC 不是 STE）交給 [[Task 161]]。
  - 第 24 點（run record 有估的時間）交給 [[Task 169]]。
  - 第 12 點是 subagent 漏刪 `>` 行，規則是清楚的；第 23 點是別的 session 改了 HEAD 與 app 還沒 commit，都是預期的。

**表 1：16 個不清楚之處的現況、建議與決定**

| # | 不清楚之處 | 現況 | run 261126.2 怎麼做 | 建議 | 決定 |
| --- | --- | --- | --- | --- | --- |
| 1 | ownership check 的「claims」沒有定義 | imp-app SKILL.md 160、478 行只說找別的 skill 的 config 有沒有 claim，沒說哪個 key、路徑怎麼比；只有 imp-home 的 `config.yaml` 有 `appDir`，有些相對於別的 workspace；imp-app 自己的 `targets[].appDir` 是目的地 | `step_0.yaml` 已被 doc 蓋掉，沒有記錄可查 | 478 行補：claim 是別的 skill 的 `config.yaml` 裡、與 **app dir** 同一個目錄的 `appDir`，兩邊都換成相對於 workspace root 再比；**skill config** 的 `targets` 不是 claim。或交給 [[Task 158]] 寫成 script | 照建議；16 項問完後在 [[Task 158]] 記一筆 |
| 2 | vibe 一次多個 requirement 時，round 與 entry 對不上 | imp-app 439、523、537 行一條 requirement 一筆 prompt log entry；540 行 `rounds` 一個 invocation 一筆，552 行只有單數的 `requirement`；update 的 686 行也一樣 | `step_1.yaml` 一個 round，`requirement` 寫成 list；Prompts.md 兩筆 | 552 與 686 行改成 `requirements`（list，原文照抄），寫明 Prompts.md 一條 requirement 一筆；要先與 [[Task 162]] 的「每個 command 一筆」決定以哪個為準 | 照建議：一個 command 一筆；[[Task 162]] 已照這個決定更新 |
| 4 | `history` 的 `at` 沒說時間格式 | imp-app 50 行只寫「its timestamp」；`code_hashes.py` 105 行的 `codeHashesAt` 是 `%Y-%m-%dT%H:%M:%S%z` | `at` 是 `+08:00`，`codeHashesAt` 是 `+0800`，一個檔兩種格式 | 50 行寫明與 `codeHashesAt` 同一個格式，`date '+%Y-%m-%dT%H:%M:%S%z'`；或交給 [[Task 158]] | 先寫明格式，再在 [[Task 158]] 記一筆「`history` 的追加改由 script 做」 |
| 8 | 只 spawn kernel 的 server，開頁面與 Convert 算不算 action | c4-modeling-rules.md 68 行：server 要讀寫資料或連到 external system；spawn 同一個 system 的 container 兩者都不是 | 兩個都算，畫了 `Dynamic-index-load` 與 `Dynamic-index-convertForm` | 68 行改成「the server calls a different container, reads or writes data, or reaches an external system」，把 run 的做法寫成規則 | 照建議 |
| 9 | 併進 Convert 的 Swap 要不要寫進 `no_flow` | c4 SKILL.md 217 行「an action that gets no flow goes into `no_flow`」；併進去的 action 有共用的 flow，字面沒有明說 | 寫進 `no_flow` 並寫原因 | 217 行後加：和另一個 action 是同一個 action 的，有那個 action 的 flow，不寫進 `no_flow` | 照建議 |
| 10 | 預設的 `docs/c4/` 不在時要不要建 | c4 SKILL.md 193 行只說 prompt 指名的 C4 Dir 不在時要建 | 自己建了 | 193 行改成「If the **C4 Dir** is not there, make the directory.」 | 照建議 |
| 13 | 省略 Optional 章節後往前編號 | 規則清楚（RSDC-App-tmp.md 18 行、gen-rsdc-app 289 行），但和「每個 app 讀起來一樣」相衝；template 的固定句子寫死「2.10」（425、589、591 行），省略 Optional 的 2.7 之後就指錯章節 | 省略 4.4，後面往前編號；有寫 2.7，沒踩到 2.10 | 要問使用者：A，Optional 章節保留標題，只寫一行「The app has none.」；B，固定句子改成以章節名稱引用。與 [[Task 161.4]] 同檔 | A：Optional 章節保留章名，只寫「The app has none.」，章號不往前補 |
| 14 | 2.6 的規則只在 `>` 行，刪掉後文件不再說 | RSDC-App-tmp.md 303–306 行的規則只在 `>` 行，48 行要刪掉所有 `>` 行；Defects 要對照第 2 章 | RSDC 246 行另加一句，4.5 的 Defect 才有對照 | template 2.6 正文加一句固定句：缺 field 時給訊息、不給值；`>` 行只留原因 | 照建議 |
| 15 | `[[RSDC-App-tmp]]` 放在 header 的哪一行 | template 25 行「below the links to the standard」、gen-rsdc-app 294 行「Under the links to the standard」；兩個 STE 連結算不算沒說；`check_rsdc.py` 只查有沒有 | 放在 data-types 下面、STE 連結上面 | 25 與 294 行都改成「directly below `> [[data-types]]`, above the two STE links」 | 照建議 |
| 16 | 一般字義譯成中文，`check_rsdc --tw` 因此 WARN | 規則清楚（chinese 97–99、361–363 行）；這個 WARN 來自 imp-app 928–931 行的 `check_rsdc --tw`，931 行只說 `[FAIL]`；WARN 也列了 conversion、user 等 | WARN 留著 | 不改，或在 imp-app 931 行後加：讀每一個 `[WARN]`，譯成中文的 term 改回，一般字義留著 | 加一句：imp-app 931 行後寫出 `[WARN]` 怎麼讀，也處理 check-skill run 261126.8 的 imp-app 1.2 |
| 17 | 沒有 Working Dir 的 skill 由別的 skill 執行時，要留的檔存在哪 | 不是 run-data-rules.md 23 行，相關的是 41–44 與 60–63 行；chinese 的 script 只印到 stdout，要存的只有 imp-app 指定的 parity 輸出 | scan 輸出、prompt 與自己寫的 script 都存在 caller 的 Working Dir | run-data-rules.md 60 行後加一句 STE：沒有 Working Dir、由別的 skill 執行的 skill，把要留的檔存在那個 skill 的 Working Dir；與 [[Task 169]] 同檔 | 照建議 |
| 18 | 判 FULL 之後只譯新增的行 | 規則清楚（chinese 111、264–266、305 行），是 run 沒有照做；根本原因是 imp-app 608、927 行一律婉拒 commit，reverse 寫的 twin 永遠沒有 baseline，之後每次 doc 都是 FULL | chinese run 261126.9 判 FULL 卻只譯新增的行 | 要問使用者：A，imp-app 在 doc 之前存一份英文原檔作 baseline，`diff_md.py` 加以檔案作 baseline 的選項；B，chinese 305 行寫明只從 source 重建、不照抄舊 twin | C 加 B：reverse 與 doc 的「Say what comes next」提醒 commit 兩組 pair；chinese 305 行寫明 FULL 只從 source 重建 |
| 19 | wireframe 的 Defects 要不要同步寫進 RSDC | Wireframe-tmp.md 67 行只要「顯示錯的值」的元素同步；favicon 不是 | 沒有寫進 RSDC，符合規則 | 67 行後加「Any other defect stays in this table only.」，或不改 | 照建議：加「Any other defect stays in this table only.」 |
| 20 | 什麼算 wireframe 的缺陷，例如 favicon 404 | Wireframe-tmp.md 66 行只說頁面不該做或做錯的；瀏覽器自己要 `/favicon.ico` 算不算沒說；imp-app 743 行也沒涵蓋 | 記為缺陷 | 要問使用者方向，再在 66 行加一句，例如：瀏覽器自己發的 request 不是頁面的缺陷，頁面自己的 script 造成的 console error 才是 | 不算缺陷：瀏覽器自己發的 request 不是頁面的缺陷 |
| 21 | 拋棄式副本要包含哪些東西 | imp-app 663–671 行沒說要不要排除 `__pycache__`、`docs`、`.imp-app.json`；只複製 code files 會漏掉 app 的 data | 整份複製，排除 `__pycache__` | 663 行後加「Copy the whole **app dir** but `__pycache__\`.」 | 照建議 |
| 22 | vibe、reverse、doc 的 snapshot 與 server log 的檔名與位置 | imp-app 884 行 snapshot 存 Working Dir，所以 run 沒錯；缺的是檔名，以及 reverse、doc 掃描與 vibe probe 的 server log 位置 | 檔名各取各的：`reverse-open.yaml`、`doc-1-open.yaml`、`reverse-server.log`（沒有 K）、`vibe-1-probes.txt`、`doc-1/server.log` | 284–290 行的資料檔清單加一條：`{command}-{K}-{what}.yaml` 與 `{command}-{K}-server.log`，每次 vibe、reverse、doc 一份，doc 的放進 `doc-{K}/` | 照建議 |

- 行號是 2026-11-27 的檔的行號；表 1 原本的第 13、16、17、18、19、22 點的描述或位置，收集資料之後改正。

## 2. 結論

- 表 1 的 16 個不清楚之處都照「決定」改好，Step 1 到 Step 6 按檔改，見「日誌」的 2026-11-27。
- imp-app run 261127.1 由一個只讀 SKILL.md 的 subagent 在 `experiment/UnitConv173` 從 vibe 跑到 doc，16 項都照新寫法做；UnitConv173 取代 UnitConv167。
- check-skill run 261127.3 到 261127.6 找到本 task 帶進來的 5 個 finding，加上驗證 run 記下、跟本 task 項目有關的 6 個缺口與 `check_rsdc.py` 的訊息，共 12 個，由 Step 8 修好；其餘 finding 是較舊的問題，沒有改。
- 驗證 run 讓 chinese 在 tw-keep-english.md 加上 component、guard 與 kernel；中文版補上，keep-english chore 跑了第二次。
- 留下的問題：驗證 run 其餘的 9 個點、gen-rsdc-skill 中文版的「組件」與 check-skill 的 checker 缺陷交給 [[Task 174]]；填好的 ReviewPage-RSDC 與 Home-RSDC 對 `[[RSDC-App-tmp]]` 留著 CHANGED，到它們下一次 run 再跟上。

**表 2：改過的檔**

| 檔 | 第幾項 | Step |
| --- | --- | --- |
| imp-app 的 SKILL pair 與 README pair | 1、2、4、16、18、21、22，以及 Step 8 的 7 個缺口 | 1、8 |
| imp-app 的 `Wireframe-tmp.md` | 19、20，以及沒有缺陷時的寫法 | 4、8 |
| c4 的 SKILL pair 與 `c4-modeling-rules.md` pair | 8、9、10，以及 `merged` | 2、8 |
| gen-rsdc-app 的 SKILL pair 與 `RSDC-App-tmp.md` pair | 13、14、15，以及照 template 所說 | 3、8 |
| chinese 的 SKILL pair | 18 | 5 |
| `run-data-rules.md` pair | 17 | 6 |
| `check_rsdc.py`、tw-keep-english pair、CHANGES.md、記錄它們的 README | header quote 與 Forge 要做的 | 7、8 |

**表 3：驗證**

| 檢查 | 結果 |
| --- | --- |
| imp-app run 261127.1（vibe、reverse、update、doc） | `check_rsdc.py --c4` 與 `--tw` PASS，parity 0 failure，27 個 unit test 通過 |
| check-skill run 261127.3 到 261127.6 | 本 task 帶進來 5 個 finding，Step 8 修好 |
| 各 pair 的 `check_parity.py` 與 `diff_md.py --verify` | 0 failure |
| `check_ste.py`（RSDC-App-tmp.md、run-data-rules.md、tw-keep-english.md） | PASS |
| `check_rsdc.py --standard` | PASS |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 17 個不清楚之處，每一個在現在的檔裡怎麼寫、缺了什麼、run 261126.2 實際怎麼做，以及建議。
- ✅ 要改的檔有沒有其他 task 正在改。

### 收集的資料

- 每一點的現況、run 261126.2 的做法與建議見表 1。
- 第 16、18、19 點不算不清楚：第 16、19 點的規則清楚，run 也對；第 18 點是 run 沒有照規則做，根本原因留在表 1。
- 要選做法的：第 13、18、20 點。
- 要改的檔有 twin 的：imp-app、c4、c4-modeling-rules.md、gen-rsdc-app、RSDC-App-tmp.md、chinese、run-data-rules.md；`Wireframe-tmp.md` 沒有。
  用 STE 寫的：RSDC-App-tmp.md 與 run-data-rules.md。
- 重疊：
  - [[Task 162]] 改 imp-app 的 SKILL pair，與第 1、2、4、21、22 點同檔，第 2 點的內容也重疊。
  - [[Task 161.4]] 改 gen-rsdc-app 與 template，與第 13 到 15 點同檔。
  - [[Task 169]] 改 run-data-rules.md，與第 17 點同檔。
  - [[Task 158]] 可以接第 1、4 點。
- 2026-11-27 時，要改的檔都沒有還沒 commit 的改動。

### 要問使用者的問題

- ✅ 表 1 的每一個不清楚之處改不改、怎麼改，逐項問。
- ✅ 寫進本 task 的方式：決定記在哪裡、本 task 做不做改動、Step 怎麼分、與 [[Task 162]] 及 [[Task 161.4]] 怎麼錯開、驗證、commit。

### 使用者的回答

- 16 項逐項白話說明後，使用者都照建議；要選做法的第 13 項選 A、第 18 項選 C 加 B、第 20 項選「不算缺陷」，第 4 項選「先寫明格式，再交給 [[Task 158]]」，第 16 項選加一句。
- 寫入：
  - 表 1 加「決定」欄；本 task 自己把改動做完，Step 按檔分。
  - imp-app 的 SKILL pair 由本 task 先改，[[Task 162]] 從改好的版本開始；RSDC template 與 gen-rsdc-app 由本 task 先改、新句子以 STE 寫，[[Task 161.4]] 從改好的版本開始。
  - 驗證：每個 Step 跑那個 skill 的 README 給的檢查；全部改完，一個只讀 SKILL.md 的 subagent 在 `experiment/` 建新 app 跑 vibe 到 doc，取代 UnitConv167；再對改過的 skill 跑一次 check-skill。
  - 先一個寫決定的 commit，連同 [[Task 158]] 的日誌項；之後每個 Step 各自 commit。

## 4. 要做的

- ✅ Step 1 - imp-app 的 SKILL pair：第 1、2、4、16、18（提醒 commit）、21、22 項；先讀 imp-app 的 README，照「When the Skill Is Changed」做。
- ✅ Step 2 - c4：第 8 項改 `c4-modeling-rules.md` 與它的 twin，第 9、10 項改 SKILL pair；先讀 c4 的 README。
- ✅ Step 3 - gen-rsdc-app 的 `RSDC-App-tmp.md` 與它的 twin，以及 gen-rsdc-app 的 SKILL pair：第 13、14、15 項；新句子以 STE 寫，跑 `check_ste.py` 與 `check_rsdc.py --standard`；先讀 gen-rsdc-app 的 README。
- ✅ Step 4 - imp-app 的 `Wireframe-tmp.md`：第 19、20 項。
- ✅ Step 5 - chinese 的 SKILL pair：第 18 項（FULL 只從 source 重建）；先讀 chinese 的 README，做之前看 `git status`。
- ✅ Step 6 - `run-data-rules.md` 與它的 twin：第 17 項，以 STE 寫；做之前看 [[Task 169]] 有沒有還沒 commit 的改動。
- ✅ Step 7 - 驗證：見「驗證」；每個 Step 改過的檔，記錄它的 header quote 一起重記，CHANGES.md 加一筆。
- ✅ Step 8 - 修 Step 7 找到的 12 個缺口：check-skill 的 6 個 finding 與驗證 run 跟本 task 項目有關的 6 個；其餘交給 [[Task 174]]。

## 5. 驗證

- 16 個不清楚之處各有決定，要改的都已改，結果記在「日誌」。
- 改過的 pair 走 chinese 的流程，parity 0 failure，`--verify` 與 md-style 通過。
- 一個只讀 SKILL.md 的 subagent 在 `experiment/` 建一個新 app，跑 vibe、reverse、update 與 doc，這 16 個地方不再要它自己決定，doc 之後 `check_rsdc.py --c4` 沒有 `[FAIL]`；它取代 `experiment/UnitConv167`。
- 對改過的 skill 跑一次 check-skill，沒有本 task 帶進來的 issue。
- `check_tasks.py` 通過。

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

- 開 task 與收集資料
  - 從 [[Task 167]] Step 8 的驗證 run 261126.2 開出，收 17 個不清楚之處，其餘交給 [[Task 162]]、[[Task 161]] 與 [[Task 169]]；第 3 點再交給 [[Task 162]]，剩 16 個。
  - 一個只讀的 subagent 核對每一點的現況與 run 的做法，寫成表 1。
- 逐項問
  - 16 項逐項白話說明，使用者都照建議，第 13 項選 A、第 18 項選 C 加 B、第 20 項選「不算缺陷」；決定記在表 1，Step 按檔分。
- Step 1 到 Step 6
  - 依序改 Wireframe-tmp.md、imp-app、c4、gen-rsdc-app 與 RSDC template、chinese、run-data-rules.md；每個 Step 動手前先問問題，等別的 session commit 它在同一批檔的改動。
  - 新句子以 STE 寫的跑 `check_ste.py`；第 13 項的句子超過 20 字，拆成兩句。
- Step 7：重記與驗證
  - 29 個檔重記 61 個 target，CHANGES.md 加一筆。
  - 兩個 subagent 並行：驗證 run 261127.1 在 `experiment/UnitConv173` 從 vibe 跑到 doc；check-skill 跑四個 skill。
- Step 8：修驗證找到的缺口
  - 問了 13 個問題後修 12 個缺口，tw-keep-english 的中文版補上三列並跑 keep-english chore；12 個檔重記 24 個 target。
  - 開 [[Task 174]] 收其餘 11 個不清楚之處。

#### 當天成果

- 狀態：完成——16 個不清楚之處都已決定並改好；驗證 run 261127.1 照新寫法做，它與 check-skill 找到的 12 個缺口由 Step 8 修好，其餘 11 個交給 [[Task 174]]。
- 改過的檔見表 2，驗證見表 3。
- commit：`dfa1420f` 收集資料、`60747fbc` 與 `c4089996` 決定、`0fc6cc45` Step 4、`2c652b01` Step 1、`5d54986e` Step 2、`ea48c437` Step 3、`2d30ba17` Step 5、`7847898b` Step 6、`59f18770` Step 7 的重記、`0548f849` 驗證 app、`39525c73` Step 8；都只在本地。
