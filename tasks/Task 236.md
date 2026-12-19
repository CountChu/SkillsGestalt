# Task 236 - 處理 recheck-skills 第一次執行的 finding：build-bundle、asd-ste、reformat-md

**Status**：
- 完成——三個 skill 的 finding 都處理了，check-skill 的 checker defect 也修了；自我檢查留下的事交給 [[Task 244]]

**Goal**：
- [[recheck-skills]] 第一次執行查出的每個 finding，都決定修或不修；要修的就修，並重跑 check-skill 確認。
  - 三個 skill：build-bundle、asd-ste 與 reformat-md。

**Raised**：
- 2026-12-13，[[recheck-skills]] 第一次執行查了 3 個 skill，都是 ❌；[[Task 54]] 結案後規定每次執行後建立一個 task 列出 finding

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 54]] - 建立 chore recheck-skills：定期以 check-skill 檢查每個 skill | 它建立 [[recheck-skills]]，並在結案後規定每次執行後建立一個 task；本 task 是第一次執行的那一個。 |

## 1. 背景

**表 1：第一次執行的總覽**

| Skill | Run | Verdict | Review page |
| --- | --- | --- | --- |
| build-bundle | 261213.91 | ❌ 4 · 7 | 已不在：[[Task 223]] 的暫用掃描誤用了同一個 run 編號，事後刪掉了資料夾 |
| build-bundle | 261213.99 | ❌ 4 · 6 | http://127.0.0.1:8792/261213.99/ ，`checkpoints/check-skill/261213.99/review.html` |
| asd-ste | 261213.93 | ❌ 7 · 11 | http://127.0.0.1:8792/261213.93/ ，`checkpoints/check-skill/261213.93/review.html` |
| reformat-md | 261213.94 | ❌ 3 · 10 | http://127.0.0.1:8792/261213.94/ ，`checkpoints/check-skill/261213.94/review.html` |

- 網址要 review server 在跑才開得了；261213.99 取代報告不見的 261213.91。

- [[recheck-skills]] 在 2026-12-13 第一次執行，以 check-skill 查到 Step 5，不改 skill；結果記在 [Skills Dashboard](../dashboard/skills.md)。
- 每個 skill 一節：run 編號、Verdict 與報告，finding 從那次 run 的 `entries.json` 抄出，位置是 finding 說明裡引用的檔與行號。

### build-bundle

- run 261213.99，Verdict ❌ 4 · 6；報告在 `checkpoints/check-skill/261213.99/review.html`。
- 它取代 run 261213.91（❌ 4 · 7）：[[Task 223]] 的暫用掃描誤用了同一個 run 編號，事後刪掉了 `checkpoints/check-skill/261213.91/`，報告不見了。
- 1.3 與 5.1 的共同原因：`build_bundle.py` 把目前目錄當成 workspace 根。
- 另有 3 個 checker defect，都在 `scan_skill.py`，沒有列為 entry：它不比對 `~/` 開頭的路徑，所以漏掉 2.1；它把 SKILL.md:29 的粗體規則誤報為回答「哪些 step 跑 script」的句子；它只查 Run Number 有沒有畫出，所以漏掉 6.1。

**表 2：build-bundle 的 finding**

| 編號 | 種類 | Criterion | Finding | 位置 |
| --- | --- | --- | --- | --- |
| 1.1 | issue | 1.25 | `# MUST FOLLOW` 要每次停下都顯示 run record 的路徑，但 Step 0 會在 run record 寫出之前停下 | SKILL.md:32、SKILL.md:39、SKILL.md:72、SKILL.md:79 |
| 1.2 | recommendation | 1.13 | README.md 的 header quote 有 2 個相依檔 CHANGED | README.md:5、README.md:8 |
| 1.3 | recommendation | 1.20 | Step 1 說 exit `2` 是 Bundle 路徑不對，但 script 在不是 git 根目錄時也以 `2` 結束 | SKILL.md:106-107、scripts/build_bundle.py:109-110、scripts/build_bundle.py:22 |
| 1.4 | recommendation | 1.23 | Overview 表 Step 1 的 Writes 欄沒有 run record | README.md:104、README.md:26、README.md:27、SKILL.md:112 |
| 2.1 | issue | 2.8 | build_bundle.py 把作者的 Dropbox 目錄寫死成預設值 | scripts/build_bundle.py:32 |
| 3.1 | recommendation | 3.4 | description 沒說每個月一個 bundle，檔名加上 `-{mm}` | SKILL.md:101、SKILL.md:16、SKILL.md:3、scripts/build_bundle.py:12-14 |
| 3.2 | recommendation | 3.5 | description 沒有「backup」「back up」這類使用者會說的字 | README.md:20、SKILL.md:3 |
| 4.1 | issue | 4.4 | glossary 的 **Destination** 又寫了一次 script 找路徑與加 `-{mm}` 的規則 | SKILL.md:101、SKILL.md:15、SKILL.md:16、scripts/build_bundle.py:6-14 |
| 5.1 | recommendation | 5.8 | build_bundle.py 以目前目錄當 workspace 根，從子目錄執行就以 `2` 停下 | scripts/build_bundle.py:104、scripts/build_bundle.py:108-110 |
| 6.1 | issue | 6.3 | Dataflow 沒畫 Step 1 讀 Step 0 從 `config.yaml` 找到的 `skillGroups` | README.md:52-60、SKILL.md:75-78、SKILL.md:98 |

### asd-ste

- run 261213.93，Verdict ❌ 7 · 11；報告在 `checkpoints/check-skill/261213.93/review.html`。
- 另有一個 checker defect：1.17 會把 `# TERMINOLOGY` 裡的 `run step N` 判為 recommendation，但 gen-skill 的 run-step-n.md 要求這樣放；本次沒有列為 entry。

**表 3：asd-ste 的 finding**

| 編號 | 種類 | Criterion | Finding | 位置 |
| --- | --- | --- | --- | --- |
| 1.1 | issue | 1.4 | Step 7 的 draft.py replace 拒絕時只說「停止」，沒有以 `--stopped` 存 `step_7.yaml` | SKILL-tw.md:136、SKILL-tw.md:552、SKILL-tw.md:570 |
| 1.2 | issue | 1.11 | SKILL.md 的 Step 2 仍有回答 scripted-versus-not 規則的粗體句 | README-tw.md:239、SKILL-tw.md:329 |
| 1.3 | recommendation | 1.13 | README.md 的 header quote 有 6 個相依檔 CHANGED | README-tw.md:5-9、README-tw.md:11 |
| 1.4 | recommendation | 1.13 | ReviewPage-RSDC.md 的 header quote 有 2 個相依檔 CHANGED | references/ReviewPage-RSDC-tw.md:4-5 |
| 1.5 | recommendation | 1.15 | Working Dir 那一行沒有列出 Steps 2、3、4 寫的 `step_N-<key>.json` | SKILL-tw.md:105、SKILL-tw.md:360、SKILL-tw.md:426、SKILL-tw.md:453 |
| 1.6 | recommendation | 1.20 | Step 6 沒有說 make_review.py 的兩個 `[WARN]` 要怎麼處理 | SKILL-tw.md:513-515、scripts/make_review.py:750、scripts/make_review.py:753 |
| 1.7 | recommendation | 1.20 | Step 6 說探測以 `0` 結束就已在提供 review page，沒有要 agent 比對它印出的 review root | SKILL-tw.md:520、SKILL-tw.md:523、scripts/review_server.js:260 |
| 1.8 | recommendation | 1.3 | `# CONFIGURATION` 有五個只有一個 step 使用的工具 | — |
| 1.9 | issue | 1.4 | Step 0 解析 `run step N`，卻不論 N 為何都取新的 Run Number 並存 `step_0.yaml` | SKILL-tw.md:117-118、SKILL-tw.md:248、SKILL-tw.md:263、SKILL-tw.md:279 |
| 2.1 | recommendation | 2.4 | md-style.md 的兩個連結把 skill group 的根寫死 | SKILL-tw.md:39、SKILL-tw.md:343 |
| 2.2 | recommendation | 2.4 | forge-setup.md 的連結把 skill group 的根寫死 | SKILL-tw.md:223 |
| 4.1 | issue | 4.4 | Steps 2 與 7 以「digest」稱呼 **ste-rules.md** | SKILL-tw.md:31、SKILL-tw.md:352、SKILL-tw.md:353、SKILL-tw.md:550 |
| 4.2 | recommendation | 4.5 | `# CONFIGURATION` 定義了 **chinese/SKILL.md**，卻沒有任何地方用到 | SKILL-tw.md:99 |
| 4.3 | issue | 4.4 | header quote 與 header note 的形式在 glossary、Step 2、Step 7 與 ste-rules.md 各寫一份 | SKILL-tw.md:47-48、SKILL-tw.md:50、SKILL-tw.md:351-352、SKILL-tw.md:550 |
| 4.4 | issue | 4.4 | glossary 的 **review status** 寫了 `# MUST FOLLOW` 與 Step 7 的規則 | SKILL-tw.md:72、SKILL-tw.md:75、SKILL-tw.md:77、SKILL-tw.md:133 |
| 5.1 | recommendation | 5.8 | check_ste.py 的 `--src`、`--ste`、`--dict`、`--custom`、`--spelling` 從目前目錄讀，只有 `--report` 與 `--findings` 從 workspace 根讀 | SKILL-tw.md:293、scripts/check_ste.py:1215-1216、scripts/check_ste.py:1222、scripts/check_ste.py:1227 |
| 6.1 | issue | 6.3 | Dataflow 沒畫 Step 2 讀 `step_1-findings.json` | README-tw.md:179、README-tw.md:284、SKILL-tw.md:334 |
| 6.2 | recommendation | 6.2 | User 到 Answers 的箭頭是黑色，但 Answers 會寫進 step file | README-tw.md:100、README-tw.md:183、README-tw.md:196 |

### reformat-md

- run 261213.94，Verdict ❌ 3 · 10；報告在 `checkpoints/check-skill/261213.94/review.html`。

**表 4：reformat-md 的 finding**

| 編號 | 種類 | Criterion | Finding | 位置 |
| --- | --- | --- | --- | --- |
| 1.1 | recommendation | 1.13 | README.md 的 header quote 有 5 個相依檔 CHANGED | README.md:4-8 |
| 1.2 | recommendation | 1.20 | Step 0 的稽核要每條 md-style 規則都有 transform，但「twin 一句對一句」這條沒有 | SKILL.md:118、SKILL.md:120 |
| 1.3 | recommendation | 1.23 | Overview 表的 Reads／Writes 欄少了 Files Each Step Uses 列出的檔案 | README.md:27、README.md:29、README.md:119-120、README.md:134 |
| 1.4 | issue | 1.4 | 宣稱支援 `run step N`，但 Step 0 沒說怎麼接續上一次執行，也不解析這個選擇子 | SKILL.md:34、SKILL.md:70、SKILL.md:98、SKILL.md:123 |
| 1.5 | recommendation | 1.20 | Step 2 說 Code fences added 是「新的」``` 區塊數，script 印的是輸出裡全部的區塊數 | SKILL.md:244、scripts/reformat_md.py:880 |
| 3.1 | recommendation | 3.5 | description 沒提到從 Word、Docs 或 chat export 貼來的 Markdown | SKILL.md:3、SKILL.md:108、SKILL.md:167-168 |
| 4.1 | issue | 4.4 | glossary 的 **`#v1` copy** 又寫了一次 `# MUST FOLLOW` 的「不改原檔」規則 | SKILL.md:18、SKILL.md:35-36、SKILL.md:133 |
| 4.2 | issue | 4.4 | Step 1 又寫了一次 md-style.md 各 transform 在哪個 mode 執行 | SKILL.md:168 |
| 4.3 | recommendation | 4.1 | Steps 0 與 1 寫 `step_N.yaml`，而不是 **Step file** | SKILL.md:12、SKILL.md:126、SKILL.md:188 |
| 4.4 | recommendation | 4.4 | 六處把 **`#v1` copy** 寫成「`#v1` file」 | SKILL.md:17、SKILL.md:47、SKILL.md:151、SKILL.md:200 |
| 5.1 | recommendation | 5.8 | 兩個 script 從目前目錄讀路徑，step 卻給從 workspace 根算起的路徑 | SKILL.md:145、SKILL.md:197、scripts/check_reformat.py:301、scripts/reformat_md.py:905 |
| 6.1 | recommendation | 6.2 | 原檔到 Step 0 的箭頭是藍色，但 Step 0 只確認它存在 | README.md:62、README.md:78、README.md:91、SKILL.md:101-106 |
| 6.2 | recommendation | 6.3 | Step 2 在驗證之後手動修改 `#v1` copy，README 卻說它只補回 transform 9 刪掉的數字 | README.md:90、README.md:137、SKILL.md:220-221 |

### 白話說明

recheck-skills 是定期用 check-skill（檢查一個 skill 寫得對不對的 skill）重查 skill 的例行工作。
它第一次查了 3 個 skill，都有要修的地方：issue 是要修的問題，recommendation 是建議。
本 task 把這些結果一條一條列出來，讓使用者決定哪些要修、怎麼修。
一句話：處理第一次例行重查找到的問題。

## 2. 結論

- build-bundle、asd-ste 與 reformat-md：使用者在 review page 上選的 finding 都套用了，重跑 check-skill 確認，記下指紋。
  - build-bundle 不再預設 Dropbox 的目錄；兩個 chore 說明沒有 `gestaltBundle` 時會停下。
  - asd-ste 的 1.9 與 reformat-md 的 1.4（`run step N` 怎麼接續）交給 [[Task 239]]、[[Task 243]]；asd-ste 的 1.8 改成修 criterion 1.3。
- check-skill：
  - criterion 1.3 反過來：step 用到的每個工具都列在 `# CONFIGURATION`；gen-skill 跟著改。
  - criteria 1.11、1.17、1.20、2.5、2.7、check 3、5.2、6.3 補上三次執行找到的漏洞；lint 的 rule 14 到 18 都有 criterion 承接（新的 1.26 與 5.10）。
  - lint 加 rule 17（frontmatter 不能解析是 FAIL）與 rule 18（相鄰的相同行是 WARN）；rule 17 找到 explain-findings 的 description，加上引號。
  - `scan_skill.py` 修了 4 個誤判，也比對 `~/` 路徑；Dataflow 漏畫資料檔沒有 script 能可靠判斷，留給 criterion 6.3。
  - CHANGES.md 有兩筆給 Forge。
- 留給之後的事：
  - check-skill 自我檢查（run 261213.104）的 7 個 recommendation 與 5 個 checker defect：[[Task 244]]。
  - asd-ste（run 261213.102 之後又改）、check-skill、gen-skill 與 explain-findings 在儀表板仍是 Needs check。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 重跑 `/check-skill build-bundle` 到 Step 5，把它的 finding 補進「背景」。

### 收集的資料

—

### 要問使用者的問題

- ✅ 每個 finding 要不要修、怎麼修：issue 的建議做法在 `review.html` 的 fix 或 options 裡。
  - 決定的方式已定；每個 finding 的選擇由使用者在各 run 的 review page 上給。
- ✅ 修完之後要不要重跑 check-skill，以及每個 skill 是否各自 commit。

### 使用者的回答

- 2026-12-13 的 7 題：
  - 在 review page 上選：使用者在每個 run 的 `review.html` 對每個 entry 選 fix、skip 或選項，寫完說 apply；照 check-skill 的 Step 6 修。
  - 範圍：issue 與 recommendation 全部列入，不要的由使用者在頁面上跳過。
  - checker defect：本 task 一起修，在三個 skill 修完之後；修之前先問每個 defect 怎麼修。
  - 每個 skill 修完就由 subagent 重跑 `/check-skill` 到 Step 5，記下指紋。
  - 順序：一個一個，build-bundle、asd-ste、reformat-md。
  - 每個 skill 一個 commit，中途不再問；只有 comment 要求 entry 沒給的改動，或新的決定沒有預設時才停。

## 4. 要做的

- ✅ Step 1 - build-bundle：使用者在 run 261213.99 的 review page 選好後，照 check-skill 的 Step 6 修；重跑 `/check-skill build-bundle`，記下指紋，commit。
- ✅ Step 2 - asd-ste：同上，run 261213.93。
- ✅ Step 3 - reformat-md：同上，run 261213.94。
- ✅ Step 4 - checker defect，以及 criterion 1.3 改成每個工具都放 `# CONFIGURATION`（asd-ste 的 1.8）：列出三個 skill 的 run 記下的 checker defect，問使用者每個怎麼修，修 check-skill；寫結論，結案。

## 5. 驗證

- 修過的 skill 重跑 check-skill，修掉的 finding 不再出現，儀表板更新。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-13

#### 當天摘要

- 開 task
  - [[recheck-skills]] 加了 step 7 之後補建本 task；build-bundle 的報告不見了，重跑；使用者要「1. 背景」最前面有總覽表。
  - 問了使用者做法：在 review page 上決定，一次一個 skill，各自 commit；checker defect 最後做。
- Step 1：build-bundle
  - 套用 run 261213.99 的 9 個 finding，`build_bundle.py` 改成找 workspace 的根，不再預設 Dropbox；重跑 261213.100 找到我改出的 YAML 冒號錯誤，修了。
  - 第一次多套用了 1.1，後來又加了一次，變成重複行；刪掉重複的那行，兩個 chore 也改了說明。
- Step 2：asd-ste
  - 套用 run 261213.93 的 15 個 finding；1.4 問了使用者兩題；1.8 改成修 criterion 1.3；1.9 引出 [[Task 239]]。
  - 1.1 引出 [[Task 237]]（停下時以 `--stopped` 存檔的通則）；使用者也要 review page 的直接修正預設為套用，做成 [[Task 238]]。
  - 重跑 261213.102，修改帶出的 2 個新直接修正也改了。
- Step 3：reformat-md
  - 套用 run 261213.94 的 11 個 finding；1.4 使用者選等 [[Task 239]]。
  - 重跑 261213.103，舊的都不在了；它漏看的 5.1 問了使用者，套用。
- Step 4：checker defect
  - 問了使用者 8 題，分三組由 subagent 平行修：criterion 文字與 gen-skill、`scan_skill.py`、lint。
  - lint 的 rule 17 找到 explain-findings 的 description 不能解析，加上引號；commit 時漏寫它的「No change:」行。
  - 用 check-skill 檢查 check-skill 自己（run 261213.104，⚠️ 0 · 9）：Step 4 帶出的 1.4 與 1.2 修了，其餘開 [[Task 244]]。
- run step N
  - [[Task 239]] 的評估決定取消所有 skill 的 `run step N`；asd-ste 的 1.9 與 reformat-md 的 1.4 交給 [[Task 243]]。

#### 當天成果

- 狀態：完成——三個 skill 的 finding 都處理了，check-skill 的 checker defect 也修了；自我檢查留下的事交給 [[Task 244]]
- commit：`3182e86e`（開始）、`16228665`、`fd0dba94`（Step 1）、`e81f3c3c`、`e43fdce8`（Step 2）、`b67fdbbd`、`957e417a`、`ea3356d4`（Step 3）、`8ca89ca3`、`5d053214`、`56aea5ee`、`54be62eb`、`19404132`（Step 4）。
- 開了 [[Task 237]]、[[Task 238]]、[[Task 239]] 與 [[Task 244]]。
