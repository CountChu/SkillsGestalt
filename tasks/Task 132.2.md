# Task 132.2 - check-rsdc 檢查讀寫表、System Context 與第 3 章的 view

**Status**：
- 完成——check_rsdc.py 已改讀讀寫表、System Context 與第 3 章的 view；`/check-skill check-rsdc` 四次 run 的項目都已套用，對 InvFinSight-RSDC 跑的 `/check-rsdc` 七項都執行，review page 顯示每個 item。

**Goal**：
- check_rsdc.py 拿掉 2.3 的 DFD 檢查，改讀讀寫表、System Context 與第 3 章的 view。
  - 讀寫表：每個名字是 stage 或 role、external input 沒有 writer、Made from 只用於 record 且 record 的 writer 讀它、兩種缺陷。
  - 第 2 章照 [[Task 132.6]]、第 3 章照 [[Task 132.1]] 的新編號。
- check-rsdc 的 `--skill` 把只寫節號、沒寫節名的 § 引用判 FAIL。
- check-rsdc 的 SKILL.md、README 與 twin 跟著改，README 重記指紋，CHANGES.md 加 entry；`/check-skill check-rsdc` 的每項結果都有決定。
- 對 InvFinSight-RSDC 跑 `/check-rsdc`：七項 check 都執行，review page 顯示每個 item。

**Raised**：
- 2026-11-16，[[Task 132]] 決定採用「目前的方案」。

**Depends on**：
- [[Task 132.1]]
- [[Task 132.6]]
- [[Task 132.7]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 132.8]] - check-rsdc 以檔案路徑比對 RSDC 與 workspace.dsl | 接手以檔案路徑比對 `workspace.dsl`。 |
| [[Task 132.7]] - RSDC 的 Dataflow 不再引用 DFD | 已重記 check-rsdc 的 `README.md` 與 `README-tw.md` 記錄的 DFD.md。 |
| [[Task 137]] - check-skill 與 check-rsdc 的報告在有 twin 時以中文為主 | 等這個 task 完成，再把「有 twin 時報告以中文為主」寫進 check-rsdc 與 check-skill 的 Step 4。 |
| [[Task 128]] - 修正 check-skill run 261115.4 與沙盒測試找到的 7 個 checker 缺陷 | 修 check-skill 的 checker 缺陷；表 4 的缺陷也屬於 check-skill，和它同類，修的時候一起看。 |

## 1. 背景

- [check_rsdc.py](../skill-groups/common/scripts/check_rsdc.py) 原本檢查 2.3 的 DFD：形狀、hexagon、藍線與 legend。
- [[Task 132]] 在 InvFinSight 試做時寫了兩支原型 script，放在 session 的 scratchpad，可能已被清掉：
  - `dfd_facts.py` 從 DFD 抽出每份資料的類型、writer、reader。
  - `check_rw_table.py` 讀讀寫表，找 record 有多個 writer（後面的 writer 也讀它就是輪流編輯，不算）、資料沒有來源、Made from 的資料 writer 沒有讀；並和 DFD 對照。
- 試做時這支原型找到 InvFinSight 的 DFD 漏了 request 到 Draw the answer 的箭頭。

其他關係：

- check-skill 的 criterion 6.5 還是讀 skill README 的 DFD，這個 sub task 不改它。
- check-rsdc 的 `README.md` 與 `README-tw.md` 第 7、8 行是 [[Task 135]] 還沒 commit 的重記；這裡的 commit 不帶這兩行。

## 2. 結論

- [check_rsdc.py](../skill-groups/common/scripts/check_rsdc.py) 拿掉 DFD 的檢查，改讀 2.3 System Context、2.4 Dataflow 的讀寫表，以及 3.1 Containers、3.2 Components 與 3.3 Core Component Responsibilities 的 view；每一項見表 1。
- 載入 template 時，check_rsdc.py 不再要求 legend，改為確認 template 有讀寫表的表頭、兩段缺陷的標籤，以及 System Context、Dataflow、Containers、Components 與 Core Component Responsibilities 這幾節；少一項就以 exit status 2 停下。
- `--skill` 把沒寫節名的 § 引用判 FAIL，並附上 [renumber_rsdc.py](../skill-groups/common/scripts/renumber_rsdc.py) 補節名的指令；check-stop-price 報出 20 個。
- 使用者的決定，見「收集的資料」的「決定」一節：
  - 以檔案路徑比對 `workspace.dsl` 拆成 [[Task 132.8]]，等 [[Task 132.3]] 定好路徑格式；這裡只檢查 RSDC 本身。
  - role 與資料的名字取自 Terminology 與 Artifact Types 的粗體詞，比對時忽略大小寫與開頭的 The、A、An，對不上判 FAIL。
  - 表上的缺陷：Data Read/Write Rules 有 template 的那一段並寫出那份資料時 WARN，沒寫出 FAIL；有那一段、表上卻沒有那種缺陷，也 FAIL。
  - check-rsdc 仍是七項 check：check 1 改名 Template shape and tables，也讀這些輸出，make_review.py 不改。
  - 四項 view 檢查都加；System Context 的名稱對不上判 FAIL。
- 沒問使用者、自己決定的三項，都照標準與 [[Task 132.6]] 的決定：Dataflow 列出的 stage 沒出現在表裡判 FAIL；Dataflow 有 mermaid 圖判 FAIL；Dataflow 多出讀寫表與其後三節以外的小節，從 WARN 改成 FAIL。
- check-rsdc 的 SKILL.md、README 與兩個 twin 跟著改；README 重記 RSDC-Standard.md、data-types.md、check_rsdc.py、兩個 template 與 tw-keep-english.md，記錄的 DFD.md 仍等 [[Task 132.7]]；CHANGES.md 加一則。
- 驗證結果見表 2。
- check-rsdc README 的「After a change」要求的 `/check-skill check-rsdc` 跑了三次，見表 3 與「收集的資料」的「`/check-skill check-rsdc`」一節：
  - run 261117.6 與 261117.7 的 item 都照使用者的選擇套用；twin 由 chinese run 261117.16 到 261117.19 跟著改。
  - 兩次都報出共用的 check_rsdc.py 從目前目錄讀相對路徑；使用者選 (a)，和輸出沒有設成 UTF-8 的問題一起記到 [[Task 132.8]]。
  - 重跑的 run 261117.8 報出 3 個 issue、6 個 recommendation，其中三項推翻前兩次記成 checker defect 的判斷；使用者全照建議選，已套用，twin 由 chinese run 261117.20、261117.21 跟著改。
  - 4.4(a) 讓 twin 不對應成為 issue，check 7 可以給 ❌，CHANGES.md 加一則；6.3(b) 的 check_rsdc.py 印出每一行記到 [[Task 132.8]]。
  - 三次 run 每次都有新項目，使用者決定：再跑一次，那次 run 的每項決定完，這項待辦就算完成。
  - 第四次 run 261117.9 報出 5 個 issue、3 個 recommendation：check 1 到 3 乾淨，check 4 三項，check 5 只剩已決定的一項，check 6 四項（其中一項已決定）；使用者全照建議選，已套用，twin 由 chinese run 261117.22、261117.23 跟著改，這項待辦完成。
  - check-skill 自己的 checker defect 見表 4，和 [[Task 128]] 同類，由別的 task 修。
- 對 InvFinSight-RSDC 跑的 `/check-rsdc`（run 261117.1）七項 check 都執行，review page 顯示 14 個 item：11 個 issue、3 個 recommendation，見「收集的資料」的「InvFinSight 的 `/check-rsdc`」一節；InvestForge 不改，item 留給它自己的 session。

**表 1：check_rsdc.py 的新檢查**

| 位置 | 檢查 | 不符時 |
| --- | --- | --- |
| 2.3 | 嵌入的圖是 System Context view 的 export | FAIL |
| 2.3 | 每個 person 與外部 system 的名稱是 2.1、2.2 的詞 | FAIL |
| 2.4 | 只有讀寫表與其後三節，開頭列出 stage，沒有圖 | FAIL |
| 2.4 | 有讀寫表，每一列五格 | FAIL |
| 讀寫表 | Type 是 external input、one-run data 或 record | FAIL |
| 讀寫表 | Written by、Read by 的名字是 stage，或 2.1、2.2 的詞；Data 是 2.1、2.2 的詞 | FAIL |
| 讀寫表 | external input 沒有 writer，手動修改的 role 寫在括號裡 | FAIL |
| 讀寫表 | 只有 record 有 Made from；Made from 的每一項是表中的一列，record 的 writer 讀它 | FAIL |
| 讀寫表 | Dataflow 列出的每個 stage 都在表裡 | FAIL |
| 讀寫表 | record 有多個 writer，後面的 writer 沒讀它；或 stage 讀的資料沒有來源 | Rules 寫出 WARN，沒寫出 FAIL |
| 讀寫表 | Rules 有缺陷的那一段，表上卻沒有那種缺陷 | FAIL |
| 3.1 | 嵌入的圖是 Container view 的 export | FAIL |
| 3.2 | 每個小節寫出 The view `X`，並嵌入 Component view 的 export | FAIL |
| 3.3 | 每個 component 寫出的 view，是 3.2 嵌入的 view | FAIL |
| `--skill` | 每個 § 引用都寫了節名 | FAIL |

**表 2：驗證**

| 對象 | 結果 |
| --- | --- |
| 測試 RSDC：App template 的形狀，InvFinSight 試做的 18 列讀寫表，structurizr export 的 5 個 view | 只報出兩個真的問題：System Context 的 Callers 不是 2.1 的詞（2.1 寫 Caller）；Page memory 由 request 做成，但它的 writer Draw the answer 不讀 request |
| 修好這兩處的版本 | 0 FAIL |
| 20 個 mutation：兩種缺陷的寫出與沒寫出、stale 的段落、輪流修改、名字、Made from、Type、stage、Dataflow 的圖與小節、view | 全部照預期 |
| `--skill` 與沒寫節名的引用 | FAIL；照附上的指令跑 renumber_rsdc.py 補上節名後 PASS；check-stop-price 報出 20 個 |
| 這裡的 4 份舊 RSDC 與 InvFinSight-RSDC | 不會當掉，各 5 個 FAIL：缺 `[[data-types]]`、缺 System Context 等節、Dataflow 有 DFD、有圖、沒有讀寫表 |
| `--standard` 與 `--tw` | 兩個 template 各 8 PASS；InvFinSight 的 pair check PASS |

**表 3：`/check-skill check-rsdc` 的 run**

| Run | 結果 | 使用者的選擇 |
| --- | --- | --- |
| 261117.6 | 3 個 issue、9 個 recommendation | fix 1.1–1.3、3.1、3.2、4.1、4.2、4.3(b)、5.1(a)、6.1–6.3 |
| 261117.7 | 2 個 issue、9 個 recommendation | fix 1.1、1.2、4.1–4.4、5.1、6.1、6.2、5.2(a)、6.3(a)，以及 SKILL.md 的 Technical words 拿掉 architecture、加上 keep-English list |
| 261117.8 | 3 個 issue、6 個 recommendation：check 1 到 3 乾淨，check 4 五項，check 5 只剩已決定的相對路徑，check 6 三項 | fix 4.1–4.3、4.4(a)、4.5(a)、5.1(a)、6.1、6.2、6.3(b)；4.1 的 alone 改用 STE 字典有的字 |
| 261117.9 | 5 個 issue、3 個 recommendation：check 1 到 3 乾淨，check 4 三項，check 5 只剩已決定的相對路徑，check 6 四項（含已決定的 12 行） | fix 4.1–4.3、5.1(a)、6.1、6.2、6.3(a)、6.4(a)；四句改用 STE 的字，README 的 Technical words 加 chinese、commit、git history、term，SKILL.md 拿掉 layout、style |

**表 4：check-skill 的 checker defect**

| 缺陷 | 位置 | Run |
| --- | --- | --- |
| 沒有 criterion 管輸出編碼；check_rsdc.py 的部分已記到 [[Task 132.8]] | checking-criteria.md 的 check 5 | 261117.6–261117.9 |
| 依平台、不依 shell 判斷反斜線：來自 SKILL-tmp.md 的 `.venv\Scripts\python.exe` 在 Windows 的 bash 裡沒加引號會出錯 | checking-criteria.md 的 5.2 | 261117.6–261117.9 |
| 給 flag 值的 bullet 算文字還是指令，沒有說；`--template` 照抄 CONFIGURATION 的反斜線路徑，在 macOS 或 Linux 會以 exit 2 結束 | checking-criteria.md 的 5.2 | 261117.7、261117.8 |
| 「沒給 Run Number」套在為每次 run 服務的 server 上，沒有判法 | checking-criteria.md 的 5.7 | 261117.9 |
| 輸入不含 script 再載入的模組，例如 check_rsdc.py 載入的 depends_on.py | check-skill 的 Step 3 | 261117.9 |
| 字面的 link target 絕不算 finding，但 SKILL-tmp.md 已改用 `{skillGroups.common}` 的 link target | checking-criteria.md 第 118 行 | 261117.6、261117.7、261117.8 |
| 沒有標出 link target 的旗標 | scan_skill.py 的 `dir_config_shape.hardcoded_paths` | 261117.8、261117.9 |
| 不掃 Step 2 執行的共用 script | scan_skill.py 的 `dir_config_shape` | 261117.6、261117.7、261117.8 |
| 做判斷的 step 把輸入引進 finding 時，輸入的箭頭要不要畫成藍色，沒有說；261117.8 照字面判成 finding | checking-criteria.md 的 6.2 | 261117.6、261117.7 |
| 一個值既決定輸出放在哪裡、又被寫進 record 時的顏色，沒有說，例如 Run Number | checking-criteria.md 的 6.2 | 261117.9 |
| 「選取」算控制還是內容，沒有說；check-skill 自己的 README 也兩種都有 | checking-criteria.md 的 6.2 | 261117.7 |
| 看不到 role 讀的資料，也沒有給 skill 自己、但不是 step 的 process 形狀：review server 讀 status file、items file 與 config.yaml；261117.8 把 Step 4 的 probe 照 6.3 判成 finding | checking-criteria.md 的 check 6 | 261117.6、261117.7、261117.9 |
| 只把 step 當寫入者：status file 只有 Review server 寫 | checking-criteria.md 的 6.6 與 scan_skill.py 的 `reads_of_later_writes` | 261117.8 |
| 沒有考慮 session：Step 5 在另一個 session 開始時，要套用的修正沒有寫明的來源 | checking-criteria.md 的 6.5 | 261117.7、261117.8、261117.9 |
| 只豁免 Step 0 對必要檔案的檢查；`node --version` 與 `.venv` 這類對執行環境的檢查算不算 read，沒有說 | checking-criteria.md 的 6.3 | 261117.8 |
| dataflow 的 fact 只讀圖，把工作交給另一個 skill 的 step 不產生 fact | scan_skill.py | 261117.9 |
| 「改共用的檔」算重大的動作，但只報每次都做的遺漏，有條件的修改報不出來 | checking-criteria.md 的 check 3 | 261117.9 |
| 只看 depends_on.py 的狀態，不比對 template 在重記前加的行；「skill 明顯需要時才報缺少的部分」沒有編號 | checking-criteria.md 的 1.13 | 261117.6 |
| 看不到 SKILL.md 重述「為什麼這個 step 不用 script」 | checking-criteria.md 的 1.11 與 1.12 | 261117.9 |
| 不比對 Step 0 檔案清單的範圍，也不比對 README 與 SKILL.md 哪一步寫 `result: completed` | checking-criteria.md 的 check 1 | 261117.9 |
| `scripts_on_disk_not_named` 只要 script 在 SKILL.md 出現過就通過，不比對 Step 0 的清單 | scan_skill.py | 261117.7 |
| 沒涵蓋 term 自己的字被用在別的東西上；「total verdict」也沒有定義 | checking-criteria.md 的 check 4 | 261117.6、261117.9 |
| 沒劃出 glossary 的「它是什麼」與 step 給的規則之間的界線；第 197 行「不論說法同不同都是 issue」是否也適用於 glossary 條目重述 step，看不出來 | checking-criteria.md 的 4.4 | 261117.7、261117.8、261117.9 |
| 只把 skill 目錄內的 reference 列為 4.4 的輸入，RSDC-Standard.md 這類目錄外的 reference 無從判定 | check-skill 的 Step 3 | 261117.8、261117.9 |
| 沒有 criterion 判同一個 glossary 定義前後句的範圍不一致；261117.8 照 4.4 判成 finding | checking-criteria.md 的 check 4 | 261117.7 |
| `terms` 只取 TERMINOLOGY，只在 CONFIGURATION 定義的名稱沒有用法的 fact | scan_skill.py | 261117.7 |
| `opening_literal` 只收定義開頭的檔名，**checker output** 的檔名不在任何 fact 裡 | scan_skill.py | 261117.8 |
| 在「/」與「:」處截斷名稱，也把 No 當成限定詞 | scan_skill.py 的 `undefined_names` | 261117.6–261117.9 |
| 沒有 criterion 比對 step 說 script 做了什麼與 script 真正做了什麼 | checking-criteria.md | 261117.7 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 決定

動手前問了使用者 8 個問題，都照建議選：
- 以檔案路徑比對 `workspace.dsl` 要靠 c4 寫的檔案路徑；InvFinSight 的 `docs/c4/workspace.dsl` 把 component 的路徑寫在 technology 欄，例如 `public/index.html, public/report.js`，資料檔 container 卻寫成「JSON（app.config.json）」這種不一致的格式，而 [[Task 132.3]] 才要定格式。
  使用者決定拆成 [[Task 132.8]]，等 132.3。
- role 與資料的名字取自 2.1、2.2 的粗體詞，對不上判 FAIL；InvFinSight 讀寫表的 reader、client、maintainer 都是它 2.1 的詞。
- 缺陷寫出 WARN、沒寫出 FAIL、段落 stale 也 FAIL。
- 新的輸出併入 check 1：make_review.py 驗證 items.json 必須正好是 check 1 到 7，加第 8 項要連它一起改。
- view 檢查四項都加：2.3 嵌入 System Context 的 export、System Context 的名稱、3.1 與 3.2 嵌入 export、3.3 的 view 在 3.2 中；名稱對不上判 FAIL，因為標準把它定為規則，[[Task 132.4]] 會在嵌入前和使用者對好名稱。
- 驗證在 scratchpad 組測試 RSDC，不 commit。
- 132.7 還剩重記 13 份 README，不影響 check_rsdc.py：現在做，完成後 commit。

#### 實作與驗證

- structurizr export 的 mermaid 有固定的 subgraph 標題，例如 `subgraph diagram ["System Context View: InvFinSight"]`，元素以 `[Person]`、`[Software System]`、`[Container: …]`、`[Component: …]` 標出種類；check_rsdc.py 用這兩點認出 export 與 view 的種類，System Context 裡標題給的名稱就是系統本身，不比對它。
- 測試 RSDC 與 22 個案例放在 session 的 scratchpad：`fx/base.md` 與 `fx/run_cases.py`，結果見表 2。
- InvFinSight 真正的 2.2 定義了 TWSE daily closes、TPEx daily closes 與 Quote directory，所以它重寫成新格式後，System Context 只會報出 Callers。
- check-rsdc 的 README 與 README-tw 有別的 session 還沒 commit 的第 7、8 行，chinese 的 diff_md.py 因此判 FULL。
  這次在 scratchpad 開一個 HEAD 的暫時 worktree，放入「HEAD 加上我的行」的 README，在那裡跑 change set（INCREMENTAL，4 個 hunk，都在 header quote 與 fenced block）、更新 twin、跑 `diff_md.py --verify`，再把 twin 放回工作區，保留那兩行；worktree 用完就移除。
- chinese run 261116.30 改 SKILL-tw.md，261116.31 改 README-tw.md；兩個 twin 的 `check_parity.py` 都是 0 failure。
- SKILL.md 的 technical words 加上 diagram；asd-ste 的 `check_ste.py` 對新寫的句子沒有報出不核可的字。

#### `/check-skill check-rsdc`

- check-skill run 261117.6 用三個 subagent 分別判 check 1 與 4、2 與 5、3 與 6，我逐項核對後寫報告：3 個 issue、9 個 recommendation，見表 3。
- 使用者在 review page 選了全部 12 項，動手前又問了兩輪 8 個問題，都照建議選：
  - description 加上讀寫表、C4 model 的圖、第 1、2 章的範圍與 review page；CONFIGURATION 加上 Run data rules；MUST FOLLOW 加上「寫出 run record 前就停下」那一句。
  - Step 2 的第 5、6 項改成照 **standard** 的那幾節檢視，不再寫出規則的第二份（4.3(b)）。
  - README 的 Dataflow 加上 Run settings 進 Step 3、checker output 進 Step 5 的箭頭，藍色箭頭與 legend 跟著改。
  - 5.1(a)：check_rsdc.py 從目前目錄讀相對路徑，記成 [[Task 132.8]] 的待辦；輸出沒有設成 UTF-8 的 checker defect 也記到那裡。
- SKILL-tw.md 由 chinese run 261117.16 跟著改；README-tw.md 有 [[Task 135]] 還沒 commit 的第 7、8 行，在 HEAD 的暫時 worktree 裡翻譯（chinese run 261117.17），再放回工作區、保留那兩行。
- check-skill run 261117.7：2 個 issue、9 個 recommendation。
  - 使用者看 review page 時要求有 twin 時說明以中文為主、twin 放左邊，記成 [[Task 137]]；這次的 items 照這個寫法重寫。
  - 重寫後 item 的 hash 變了，16:22 對舊 1.1 設的 choice 對不上 status file 的 key，頁面上 11 項都是未選；改在 chat 問了兩輪 8 個問題，使用者都照建議選。
- 4.2 拿掉「gives its architecture」、4.3 寫出 keep-English list 後，STE 多了三個 WARN；使用者決定 Technical words 拿掉 architecture、加上 keep-English list，改完後 WARN 和改之前一樣，verdict PASS。
- 這次 SKILL-tw.md 也有本 session 還沒 commit 的翻譯，diff_md.py 判 FULL；使用者決定兩個 twin 都在 HEAD 的暫時 worktree 裡翻譯（chinese run 261117.18、261117.19），翻譯後不 commit，等重跑後一起 commit。
  261117.6 的 hunk 照搬 run 261117.16、261117.17 已寫的中文，261117.7 的 hunk 用 item 裡使用者看過的中文。
- 兩對檔的 `check_parity.py` 都是 0 failure；SKILL 的一個 WARN 是 unbolded 的 standard，HEAD 的 twin 就已經把其中兩處譯成「標準」。
  `depends_on.py check` 全部 UNCHANGED，md-style 四個檔都不變，兩個英文檔的 STE 都是 PASS。
- 重跑的 check-skill run 261117.8 同樣用三個 subagent，我逐項核對：check 1 到 3 都乾淨，check 4 有 1 個 issue、4 個 recommendation，check 5 只剩已決定的相對路徑，check 6 有 2 個 issue、1 個 recommendation。
  - 三項推翻前兩次 run 記成 checker defect 的判斷：6.1（Step 4 的 probe 讀 Review server 的回答）、6.2（RSDC 與 checker output 進 Step 3 是藍色）與 4.5（**checker output** 的範圍）。
  - 4.3 要刪的 glossary 兩句在 HEAD 就有，261117.6 只改了其中的 check 一詞。
  - 6.3：check_rsdc.py 每個條件最多印 12 行，其餘只印數目；改 script 的兩個 option 都在 skill 目錄外，只能像 5.2(a) 一樣記成 [[Task 132.8]] 的待辦。
    subagent 建議加 `--all-lines`，我建議直接印出每一行，因為另外兩個 skill 只用 verdict 與 FAIL 的行。
- dashboard：check 1 從 ⚠️ 0·2 變成 ✅，check 5 從 0·2 變成 0·1，check 4 與 6 是新判出的項目，needs check 的標記清掉；review page 等使用者選。
- 使用者要 review page 的 Problem、Fix 與 option 寫成條列，記到 [[Task 137]]；261117.8 的 items 改寫成條列後重建，內容不變。
- 使用者在 review page 全照建議選；動手前問了兩輪 7 個問題，都照建議：
  - 4.1 的兩個 alone 不在 STE 字典裡，改成「on only that file」與「lines of each **checker output**」，改完 STE 的 WARN 和改之前一樣。
  - 兩個 twin 都在 HEAD 的暫時 worktree 裡翻譯（chinese run 261117.20、261117.21），放回時保留 [[Task 135]] 的兩行，不 commit。
  - 4.4(a) 讓 check 7 可以給 ❌，CHANGES.md 的 2026-11-17 加一則；6.3(b) 記成 [[Task 132.8]] 的待辦。
  - 再跑一次六個 check，那次 run 決定完就算完成，到時一次 commit。
- 兩對檔的 `check_parity.py` 都是 0 failure，SKILL 那一對仍是 HEAD 就有的 standard WARN；`depends_on.py check` 全部 UNCHANGED，四個檔的 md-style 不變，兩個英文檔的 STE 都是 PASS。
- 第四次的 check-skill run 261117.9 同樣用三個 subagent，告訴它們三項已決定的 check_rsdc.py 問題，也要它們嚴格照 criteria 的文字判，criteria 沒說清楚的讀法記成 checker defect；我逐項核對：
  - check 4：glossary 的 **checker defect** 不算 `[WARN]`，Step 3 卻算（4.1）；Step 3 的「這個 step 沒有 script」重述 standard 的兩條規則（4.2）；decision item 的條目重述 option 的定義（4.3）。
  - check 6：Step 5 交給 chinese skill 後，它寫 keep-English list、讀寫 git history，圖上沒有（6.1，chinese 自己的 Dataflow 與 gen-skill 的 README 都這樣畫）；「header quote 沒有 template」這筆 finding 的兩條箭頭應是藍色（6.2）；Step 0 請使用者補完整路徑的讀取沒有畫（6.3）。
  - 已決定的相對路徑（5.1）與 12 行上限（6.4）照舊報出，建議維持 [[Task 132.8]] 的待辦。
  - 新的 checker defect 補進表 4。
- 使用者看了 4.1、4.3、6.4 的解釋，以及「每個條件最多只印 12 行」的意思，再在 review page 全照建議選；動手前問了兩輪 8 個問題，都照建議：
  - 試套後 README 多了 9 個 STE WARN、SKILL.md 多 1 個：README 的 Technical words 加 chinese、commit、git history、term，SKILL.md 拿掉不再用到的 layout、style。
  - 四句改用 STE 的字：6.3(a) 的「asks for」改成「tells the user to give」，6.1 的「the answers to」改成「the decisions of the user for」，6.2 的「makes it a finding」改成「puts it in the findings」，6.1 的「two-headed arrows」改成單數；改完 WARN 和改之前一樣。
  - 兩個 twin 在 HEAD 的暫時 worktree 裡翻譯（chinese run 261117.22、261117.23），放回時保留 [[Task 135]] 的兩行。
  - 這項待辦勾掉，不再重跑；套用並檢查完就做 132.2 的第一個 commit。
  - InvFinSight 的 `/check-rsdc`：check 2–6 分給兩個 subagent，報告寫明被截斷的條件，停在 review page，不改 InvestForge，結果記在這裡。
- 套用時另一個 session 在 m1 上 commit 了 [[Task 70]] 與 [[Task 24]] 的 11 個 commit，只動了別的 skill、這兩個 task 與 summary，不影響這裡的 twin 與 staging。
- 兩對檔的 `check_parity.py` 都是 0 failure，`depends_on.py check` 全部 UNCHANGED，四個檔的 md-style 不變，兩個英文檔的 STE 都是 PASS。

#### InvFinSight 的 `/check-rsdc`

- check-rsdc run 261117.1，只讀 InvestForge：英文檔的 checker 是 FAIL（5 個，都來自舊格式），twin 的比對是 PASS 加 3 個 WARN。
- check 2–6 分給兩個 subagent，check 1 與 7 照 checker output 判，我逐項核對。
- 結果：check 1 兩項（header quote、舊格式）；check 2 兩項（app dir 與 hub 的 handler 是 forward reference，後者來自 app template 第 273 行）；check 3 乾淨；check 4 兩項（11 條規則沒寫後果）；check 5 三項（版面、Coding 的做法、拒絕訊息的字句）；check 6 三項；check 7 兩項（識別碼、Calculation 譯成「計算」）。
- 「twin 用得比英文檔少的 term」又只印了 12 行（另有 156 行），報告寫明只判看得到的行。
- 照使用者的決定停在 review page，不套用；結果記在這裡，不寫進 InvestForge 的 Task 24。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - check_rsdc.py 拿掉 2.3 的 DFD 檢查，改成讀讀寫表：每個名字是 stage 或 role、external input 沒有 writer、Made from 只用於 record、兩種缺陷、Made from 的資料 writer 一定要讀。
- ✅ Step 2 - 以檔案路徑比對 RSDC 3.3、讀寫表與 `docs/c4/workspace.dsl`，以及 3.3 的 Component view 在 `workspace.dsl` 裡：移到 [[Task 132.8]]，等 [[Task 132.3]]。
- ✅ Step 3 - check_rsdc.py 裡第 3 章的節，照 [[Task 132.1]] 的新編號改：3.1 Containers、3.2 Components、3.3 Core Component Responsibilities、3.4 Execution Flow、3.5 Directory Structure、3.6 Presentation Form。
  節號本來就從 template 讀；新加的 view 檢查以節名找節。
- ✅ Step 4 - check_rsdc.py 照 [[Task 132.6]] 的第 2 章檢查：System Context 是 2.3 一節，Dataflow 的小節只有讀寫表與其後三節。
- ✅ Step 5 - check-rsdc 的 `--skill` 把只寫節號、沒寫節名的 § 引用判 FAIL。
  [gen-rsdc-skill](../skill-groups/archived/skills/gen-rsdc-skill/SKILL.md) 規定引用要寫節號加節名；[[Task 132.6]] 重新編號後，這種引用會悄悄指到別的節，[depends_on.py](../skill-groups/common/scripts/depends_on.py) 也只能照號碼找節。
- ✅ Step 6 - check-rsdc 的 SKILL.md、README 與 twin 跟著改；CHANGES.md 加 entry。
- ✅ Step 7 - 重記 check-rsdc `README.md` 與 `README-tw.md` 的 RSDC-Standard.md、兩個 template 與 tw-keep-english.md 指紋：[[Task 132.1]] 換了它們，那時 README 還在描述 DFD 的檢查，所以沒有重記。
  也加記 data-types.md，並重記 check_rsdc.py。
- ✅ Step 8 - 跑 check-rsdc README「After a change」列的 `/check-skill check-rsdc`：每項檢查沒有問題，或對每個結果做出決定。
  使用者決定：套用 run 261117.8 之後再跑一次，那次 run 的每項決定完，這項就算完成。
- ✅ Step 9 - 對 InvestForge 的 `InvFinSight/docs/InvFinSight-RSDC.md` 跑 `/check-rsdc`：七項 check 都執行，review page 顯示每個 item。

## 5. 驗證

- 在 InvFinSight 試做的讀寫表上，找得出兩種缺陷的 mutation，也報出 Page memory 的漏洞：通過，見表 2。
- 對一個 RSDC 與它的 `docs/c4/workspace.dsl` 的比對，移到 [[Task 132.8]]。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 測試 RSDC 與案例只放在 session 的 scratchpad，重開機可能會被清掉。
- chinese 的 diff_md.py 遇到 twin 有別的 session 還沒 commit 的改動時判 FULL；這次用 HEAD 的暫時 worktree 取得 change set，見「實作與驗證」一節。
  twin 有本 session 自己還沒 commit 的翻譯時也判 FULL，同樣用 worktree，見「`/check-skill check-rsdc`」一節。
- check-skill 的 status file 以 item 編號加 item 內容的 hash 當 key：重寫 items file 之後，原本的 choice 都對不上，要重新選。
- 表 4 的 checker defect 是 check-skill 的問題，要由別的 task 修。

## 7. 日誌

### 2026-11-16

#### 當天摘要

- 提出
  - 建立 sub task，內容來自 [[Task 132]] 的「目前的方案」。
- 跟上 Task 132.1
  - 第 3 章加 Components 並重新編號：比對改用 3.3，加一項檢查 3.3 寫出的 view。
  - [[Task 132.1]] 完成，CHANGES.md 寫明新格式的 RSDC 在這裡改好之前跑 check-rsdc 會 FAIL；check-rsdc README 的指紋留到這裡重記。
- 跟上 Task 132.6
  - [[Task 132]] 決定 System Context 自成 2.3：改成也等 [[Task 132.6]]，照新的第 2 章檢查，並把沒寫節名的 § 引用判 FAIL。
  - [[Task 132.6]] 完成：template 的 System Context 是 2.3，Dataflow 是 2.4；check_rsdc.py 載入新的 template 時停在「the template lacks: How to read the diagram:」，這裡改 check_rsdc.py 時一併處理。
- 照 tw-keep-english.md 改詞
  - 照 [tw-keep-english.md](../skill-groups/common/references/tw-keep-english.md)，「模板」改成 template（[[Task 132]]）。
- 跟上 Task 132.7
  - [[Task 132.7]]：讀寫表的兩種缺陷與輪流修改不算缺陷，改由標準 Dataflow 讀寫表的 Defects 定義，check_rsdc.py 照它檢查，不再看 DFD.md；這個 task 也等 132.7。
  - [[Task 132.7]] 改了做法：三種資料與缺陷由新的 data-types.md 定義，標準 Dataflow 的 Defects 只寫讀寫表怎麼呈現它們，check_rsdc.py 照標準的這幾條檢查表；`check_rsdc.py --standard` 也會檢查 template 記錄的 data-types.md。
- 拆出 Task 132.8
  - 使用者決定以檔案路徑比對 `workspace.dsl` 拆成 [[Task 132.8]]，等 [[Task 132.3]]；標題從「check-rsdc 檢查讀寫表，並比對 RSDC 與 workspace.dsl」改成「check-rsdc 檢查讀寫表、System Context 與第 3 章的 view」。
- 改好 check_rsdc.py
  - 完成：check_rsdc.py 改讀讀寫表、System Context 與第 3 章的 view，`--skill` 把沒寫節名的 § 引用判 FAIL；check-rsdc 的 SKILL.md、README 與 twin（chinese run 261116.30、261116.31）、CHANGES.md 跟著改。

#### 當天成果

- 狀態：完成——check_rsdc.py 改讀讀寫表、System Context 與第 3 章的 view，`--skill` 把沒寫節名的 § 引用判 FAIL；以檔案路徑比對 `workspace.dsl` 移到 [[Task 132.8]]。

### 2026-11-17

#### 當天摘要

- 補跑 README 的檢查
  - 做 [[Task 132.3]] 時發現，check-rsdc README「After a change」列的 `/check-skill check-rsdc` 與對 InvFinSight-RSDC 跑 `/check-rsdc` 沒有跑；使用者決定記成待辦，狀態改回進行中。
- /check-skill check-rsdc
  - `/check-skill check-rsdc`：run 261117.6 與 261117.7 的 item 照使用者的選擇套用，twin 由 chinese run 261117.16 到 261117.19 跟著改，checker defect 記成表 4；重跑的 run 261117.8 報出 9 項，等使用者選。
  - 套用 run 261117.8 的 9 項，twin 由 chinese run 261117.20、261117.21 跟著改；CHANGES.md 加一則，6.3(b) 記到 [[Task 132.8]]；使用者決定再跑一次，決定完就算完成。
  - 第四次的 check-skill run 261117.9 報出 8 項，新的 checker defect 補進表 4；等使用者選。
  - 套用 run 261117.9 的 8 項（chinese run 261117.22、261117.23），`/check-skill check-rsdc` 這項待辦完成。
- 結案
  - 完成：對 InvFinSight-RSDC 跑 check-rsdc run 261117.1，七項都執行，review page 顯示 14 個 item；狀態改成完成。

#### 當天成果

- 狀態：完成——check_rsdc.py 已改讀讀寫表、System Context 與第 3 章的 view；`/check-skill check-rsdc` 四次 run 的項目都已套用，對 InvFinSight-RSDC 跑的 `/check-rsdc` 七項都執行，review page 顯示每個 item。

### 2026-12-14

#### 當天摘要

- 改連結
  - [[Task 247]] 把 compile-skill 與 gen-rsdc-skill 搬到 `skill-groups/archived/skills/`；1 個連結的目標路徑改成那裡，字句沒有改。

#### 當天成果

- 狀態：完成——check_rsdc.py 已改讀讀寫表、System Context 與第 3 章的 view；`/check-skill check-rsdc` 四次 run 的項目都已套用，對 InvFinSight-RSDC 跑的 `/check-rsdc` 七項都執行，review page 顯示每個 item。
