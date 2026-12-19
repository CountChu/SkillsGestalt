# Task 132.7 - RSDC 的 Dataflow 不再引用 DFD

**Status**：
- 完成——三種資料與缺陷搬到新的 data-types.md，標準與 DFD.md 都引用它、彼此互不引用；記錄 DFD.md 的 13 份 README 都重記了，四個 skill 跟著改的事拆成 [[Task 132.9]]。

**Goal**：
- 三種資料與兩種缺陷搬到新的 data-types.md 與它的 twin。
- RSDC-Standard 的 Dataflow 與兩個 template 不再提 DFD，改引用 data-types.md；DFD.md 也引用 data-types.md，標準與 DFD.md 互不引用。
- 記錄 DFD.md 的 README 都重記，CHANGES.md 那一則加上這次的修改。

**Raised**：
- 2026-11-16，使用者說 RSDC 的 Dataflow 這一節不應出現 DFD。

**Depends on**：
- [[Task 132.6]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 132.2]] - check-rsdc 檢查讀寫表、System Context 與第 3 章的 view | 等這個 task；[[Task 132.2]] 照標準 Dataflow 的 Defects 檢查讀寫表。 |
| [[Task 132.4]] - gen-rsdc-app、gen-rsdc-skill 與 imp-app 呼叫 /c4 {app} | 等這個 task；[[Task 132.2]] 照標準 Dataflow 的 Defects 檢查讀寫表。 |
| [[Task 132.5]] - 舊格式的 RSDC 改成新格式 | 重寫舊 RSDC 時，header quote 不再有 `[[DFD]]`；compile-skill README 第 208 行也跟著改。 |
| [[Task 132.9]] - check-skill、gen-skill、imp-home 與 gen-imp-app 跟上 data-types.md | 收這個 task 留下的四個 skill：check-skill 與 gen-skill 也讀 data-types.md，imp-home 與 gen-imp-app 拿掉 RSDC 標準用 DFD.md 畫法的說法。 |

## 1. 背景

- [[Task 132.1]] 讓讀寫表引用 DFD.md 的「Types of Data」與「What Counts as a Defect」，兩個 template 也以 `> [[DFD]]` 記錄 DFD.md。
- 使用者指出，讀寫表取代了 DFD，Dataflow 這一節就不該再提 DFD。
- DFD.md 的這兩節用的是 DFD 的說法：process、線、雙頭箭頭；7 個 skill 的 README 仍用 DFD.md 畫自己的 Dataflow 圖。

## 2. 結論

- 使用者決定：三種資料與兩種缺陷放在新的 [data-types.md](../skill-groups/common/references/data-types.md)，只用中立的說法，不提讀寫表也不提 DFD；它用 STE 寫，有 twin。
- 標準的 Dataflow 與 DFD.md 都引用 data-types.md，各自只說明讀寫表或 DFD 怎麼呈現它們；標準與 DFD.md 互不引用。
  理由是使用者指出的環：DFD.md 若引用標準，標準將來再引用 DFD.md 時，就成了「標準 → DFD.md → 標準」。
- 兩個 template 的 Type 欄改成「as 2.2 defines them」，`> [[DFD]]` 換成 `> [[data-types]]`，拿掉第 16 行的 DFD.md，也拿掉第 3 章 Execution Flow 的「nothing here is drawn as a DFD」。
- 「輪流修改的 record」改成第一種缺陷底下的例外：data-types.md 用子項目，標準讀寫表的 Defects 與 DFD.md 併進第一項的句子，三處都只剩兩種缺陷，見「例外收進第一種缺陷」一節。
- data-types.md 的「資料沒有來源」依種類寫出來源，one-run data 寫「Its type does not depend on its source」，external input 加上 role 可以在兩次執行之間手動修改它；DFD.md 的同一句改成先排除 external input，見「種類與來源的措辭」一節。
- 使用者決定拿掉標準第 3 章 Execution Flow 的「Do not make a DFD.」，不補別的句子；標準第 1 到 4 章不再提 DFD。
- 記錄 DFD.md 的 13 份 README 都重記了：c4 的兩份由 [[Task 132.3]] 重記；其餘 11 份不等 [[Task 135]] commit，使用者決定用 blob staging，只 commit DFD.md 那一行。
- 使用者決定：check-skill 的 check 6 與 gen-skill 的 Step 5 也要讀 data-types.md，imp-home 與 gen-imp-app 要拿掉 RSDC 標準用 DFD.md 畫法的說法；這四個 skill 拆成 [[Task 132.9]]，這次的 README 照樣重記，因為 README 的說法都還成立。
- 使用者決定：compile-skill README 第 208 行說 SkillCompiler-RSDC 依賴 DFD.md，這句到 [[Task 132.5]] 把那份 RSDC 改成新格式時才不對，所以記進 132.5 的待辦。
- 使用者決定：5 份 twin 的記錄行直接用 `depends_on.py record` 重記，不跑 chinese，因為記錄行沒有要翻譯的字。
- 版本仍是 261116，Changes in This Version 的 261116 一節加上一段。

**表 1：改了的檔**

| 檔 | 改了什麼 |
| --- | --- |
| [data-types.md](../skill-groups/common/references/data-types.md) 與 twin | 新增：三種資料與兩種缺陷，第一種缺陷的例外是輪流修改的 record；寫入者與讀取者指 system 中寫入與讀取資料的部分 |
| [RSDC-Standard.md](../skill-groups/common/references/RSDC-Standard.md) 與 twin | 檔頭記錄 `[[data-types]]`；Artifact Types 用一句引用 data-types.md；Dataflow 引用 data-types.md，不再提 DFD.md；Type 欄改成「as data-types.md tells」；讀寫表的 Defects 只寫表怎麼呈現兩種缺陷；第 3 章 Execution Flow 拿掉「Do not make a DFD.」；261116 一節加一段 |
| [DFD.md](../skill-groups/common/references/DFD.md) 與 twin | 開頭、Types of Data 與 What Counts as a Defect 改成引用 data-types.md，只留 DFD 怎麼畫；檔頭記錄 `[[data-types]]`；Technical words 拿掉 edit 與 file |
| [RSDC-App-tmp.md](../skill-groups/common/skills/gen-rsdc-app/assets/RSDC-App-tmp.md) 與 twin | `> [[DFD]]` 換成 `> [[data-types]]`；第 16 行不再提 DFD.md；Type 欄改成「as 2.2 defines them」；Execution Flow 拿掉「nothing here is drawn as a DFD」 |
| [RSDC-Skill-System-tmp.md](../skill-groups/archived/skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md) 與 twin | 同上 |
| [CHANGES.md](../skill-groups/common/CHANGES.md) | 那一則加上這次的修改與 Forge 要做的 |

還沒解決的問題：
- 四個 skill 還沒跟上 data-types.md，見 [[Task 132.9]]。
- 4 份舊 RSDC 與 twin 記錄的 `[[DFD]]` 仍是 CHANGED，由 [[Task 132.5]] 改成新格式時拿掉。
- 標準 261008 一節的變更紀錄還有一個連到 DFD.md 的連結；那是舊版本的紀錄，而且 DFD.md 不再連回標準，所以不會成環。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 先讓 DFD.md 引用標準

- 動手前問了使用者 7 個問題，那時決定三種資料由標準的 Artifact Types、缺陷由讀寫表定義，DFD.md 引用標準。
- 標準與 DFD.md 都用 STE 寫。
  `check_ste.py` 對標準沒有新的發現；只有 Artifact Types 的 artifact 不在字典裡，標準原本就這樣用。
  DFD.md 的「joins」改成「is between」。
- 標準的「輪流修改不算缺陷」也搬了 DFD.md 的一句：第一個寫入者之前的 stage 可以讀這份 record，讀到的是它當時的樣子；少了這句，內容就沒有搬完。
- 兩個 template 拿掉 `[[DFD]]` 之後只剩一個連結，第 11、14、19 行的 links 改成單數；中文「連到標準的連結」不分單複數，第 11 與 19 行沿用原句。

**表 2：第一次的 chinese run**

| run | source | change set | 結果 |
| --- | --- | --- | --- |
| 261116.14 | RSDC-Standard.md | 5 個 hunk，34 行 | parity 0 failure；change set 以外 795 行不變 |
| 261116.15 | DFD.md | 7 個 hunk，14 行 | parity 0 failure；100 行不變 |
| 261116.16 | RSDC-App-tmp.md | 7 個 hunk，7 行 | parity 0 failure |
| 261116.17 | RSDC-Skill-System-tmp.md | 7 個 hunk，7 行 | parity 0 failure |

#### 改成中立的 data-types.md

- 使用者指出 DFD.md 不該引用標準，否則將來 RSDC 引用 DFD 時會成環。
  嚴格說，某份 RSDC 引用 DFD 還不算環：RSDC → DFD.md → 標準，RSDC → 標準。
  但標準從此不能引用 DFD.md，否則就是「標準 → DFD.md → 標準」；而且 DFD.md 是通用的畫法，不該依賴某一份標準。
- 動手前又問了使用者 8 個問題，結果見「結論」。
- data-types.md 照 DFD.md 原本的兩節改寫：process 改成寫入者（writer）與讀取者（reader），不提表也不提圖；STE 檢查 PASS。
- 標準讀寫表的 Defects 只寫表怎麼呈現缺陷。
  多個寫入者：Written by 有兩個以上的 stage，而且第一個之後的某個 stage 不在 Read by。
  沒有來源：讀到的資料不是 external input，Written by 也沒有寫入者。
  輪流修改不算缺陷：第一個寫入者之後的每一個 stage，Written by 與 Read by 兩欄都有。
- 兩個 template 又有兩個連結，第 11、14、19 行的 links 改回複數。
- 標準、DFD.md 與兩個 template 都記錄 `[[data-types]]`；`check_rsdc.py --standard` 對兩個 template 都是 8 項 PASS，多出的兩項就是 data-types.md 的指紋。

**表 3：第二次的 chinese run**

| run | source | change set | 結果 |
| --- | --- | --- | --- |
| 261116.18 | data-types.md | 新的 twin，全文翻譯 | parity 0 failure |
| 261116.19 | RSDC-Standard.md | 7 個 hunk，14 行 | parity 與 `--verify` 都是 0 failure |
| 261116.20 | DFD.md | 5 個 hunk，5 行 | parity 與 `--verify` 都是 0 failure |
| 261116.21 | RSDC-App-tmp.md | 4 個 hunk，5 行 | parity 與 `--verify` 都是 0 failure |
| 261116.22 | RSDC-Skill-System-tmp.md | 4 個 hunk，5 行 | parity 與 `--verify` 都是 0 failure |

#### 種類與來源的措辭

- 使用者問「資料沒有來源」列的三種來源，是否和三種資料衝突。
  內容不衝突：種類看資料存在多久、system 保不保留，來源看資料從哪裡來，而每一種資料都有合法的來源。
  但有兩處讓它看起來像衝突：one-run data 寫「Its source is not important」，讀起來像不需要來源；來源清單的第一項「It is an external input」是一種資料，不是來源。
- DFD.md 跟著寫錯了一句：被讀的資料本身就是 external input 時，本來就沒有線進入它，照那句卻會被當成缺陷。
- 改法：data-types.md 依種類寫出來源，one-run data 改成「Its type does not depend on its source」，external input 加一句 role 可以在兩次執行之間手動修改它；DFD.md 那句改成先排除 external input，和標準讀寫表的寫法一樣。
- STE：「decide」與「outside」不在核准字裡，改成「depend」與「between runs」。
- chinese run 261116.23（data-types.md，4 個 hunk）與 261116.24（DFD.md，1 個 hunk）的 parity 與 `--verify` 都是 0 failure。
  記錄 `[[data-types]]` 的 8 個檔重記後都是 UNCHANGED，`check_rsdc.py --standard` 對兩個 template 都是 8 項 PASS。

#### 例外收進第一種缺陷

- 使用者問「不算缺陷」放在「What Counts as a Defect」是不是矛盾。
  邏輯上不矛盾：261010 版加這一項，是為了讓 check-and-correct 迴圈不被當成「多個寫入者」的缺陷。
  但它和兩種缺陷並列，第一種缺陷又要讀者去看本節最後一項，結構對不上。
- 改法：data-types.md 把它改成第一種缺陷底下的子項目「The exception: a record that writers change in turn」，並拿掉指向最後一項的那一句。
  標準讀寫表的 Defects 與 DFD.md 都把它併進第一項的句子，DFD.md 的開頭只說兩種缺陷。
- STE：新的兩句超過字數上限，各拆成兩句；data-types.md 不再用到 section，從 Technical words 拿掉。
- chinese run 261116.25（data-types.md）、261116.26（RSDC-Standard.md）與 261116.27（DFD.md）的 parity 與 `--verify` 都是 0 failure。
  記錄 `[[data-types]]` 的 8 個檔，以及兩個 template 與 twin 記錄的 `[[RSDC-Standard]]` 都已重記，`check_rsdc.py --standard` 對兩個 template 都是 8 項 PASS。

#### 拿掉第 3 章的「Do not make a DFD.」

- 使用者決定只拿掉這一句，不補「a tool makes the view from the C4 model」之類的句子；它是標準第 1 到 4 章最後一處提到 DFD 的地方。
- Changes in This Version 的 261116 一節保留「The Execution Flow has no DFD now」：它記的是和 261016 相比改了什麼。
- CHANGES.md 不記：拿掉禁令不會讓 Forge 要做什麼，也不會讓檢查從 PASS 變成 FAIL。
- chinese run 261116.28 只刪掉 twin 的同一行，parity 與 `--verify` 都是 0 failure。
  兩個 template 與 twin 記錄的 `[[RSDC-Standard]]` 重記後都是 UNCHANGED，`check_rsdc.py --standard` 對兩個 template 都是 8 項 PASS。

#### 重記 11 份 README

- 這 11 份記錄的 DFD.md 是 2026-11-15 的版本，指紋 `c0510ee3bbed`；現在的版本是 `09044a696f68`。
- 兩版只差三處：檔頭多記 `[[data-types]]`；開頭、Types of Data 與 What Counts as a Defect 改成連到 data-types.md，只寫 DFD 怎麼呈現它們；Technical words 少了 edit 與 file。
  形狀、線與 legend 都沒變，所以 11 份 README 的 Dataflow 圖仍然成立。
- 逐份看了 README 提到 DFD.md 的地方，說法都還成立；但也看到四個 skill 沒跟上，以及 compile-skill README 第 208 行之後要改，使用者的決定見「結論」。
- [[Task 135]] 的修改還沒 commit，它也改了這 11 份的第 7、8 行；所以每份只 stage HEAD 加上 DFD.md 那一行的 blob。
- `depends_on.py record --target ../../references/DFD.md` 只改第 3 行；之後 11 份的 DFD.md 都是 UNCHANGED，5 組 twin 的 `check_parity.py` 都是 0 failure。
- clean-checkpoints 的 README 另有 chore-rules.md 與 task-rules.md 兩項是 CHANGED，在這之前就是，不屬於這個 task。
- 4 份舊 RSDC 與 twin 記錄的 `[[DFD]]` 也是 CHANGED，留給 [[Task 132.5]]。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 三種資料與兩種缺陷搬到 data-types.md 與它的 twin。
- ✅ Step 2 - 標準與 twin 改成引用 data-types.md，Dataflow 不提 DFD。
- ✅ Step 3 - DFD.md 與 twin 改成引用 data-types.md，不引用標準。
- ✅ Step 4 - 兩個 template 與 twin 拿掉 DFD，改記 data-types.md。
- ✅ Step 5 - 拿掉標準第 3 章 Execution Flow 的「Do not make a DFD.」。
- ✅ Step 6 - CHANGES.md 那一則加上這次的修改。
- ✅ Step 7 - 讀過 DFD.md 的變更，重記這 11 份 README 記錄的 DFD.md：asd-ste、check-rsdc、check-skill、compile-skill、gen-skill 的 `README.md` 與 `README-tw.md`，以及 clean-checkpoints 的 `README.md`。
  c4 的兩份已由 [[Task 132.3]] 重記：它照現行的 DFD.md 重畫了 c4 的 Dataflow。
  [[Task 135]] 的修改還沒 commit，所以用 blob staging，只 commit DFD.md 那一行。
- ✅ Step 8 - 四個 skill 跟著 data-types.md 改的事，拆成 [[Task 132.9]]。
- ✅ Step 9 - compile-skill README 第 208 行的 DFD.md，記進 [[Task 132.5]] 的待辦。

## 5. 驗證

- 標準 Dataflow 一項與兩個 template 都不再出現 DFD；DFD.md 不再連到標準。
  結果：通過。
- 五個 twin 的 `check_parity.py` 通過，改過的四個 `diff_md.py --verify` 也通過。
  結果：通過，見表 3。
- 標準、DFD.md、data-types.md、兩個 template 與它們的 twin，`depends_on.py check` 都是 UNCHANGED。
  結果：通過。
- 13 份 README 重記之後是 UNCHANGED。
  結果：通過：11 份的 DFD.md 都是 UNCHANGED，5 組 twin 的 `check_parity.py` 都是 0 failure；c4 的兩份在 [[Task 132.3]] 重記。

## 6. 知識

### 適合寫成新 topic

- 標題：參考文件的內容搬到別的檔之後，重記指紋前要查讀它的 skill。
  內容：`depends_on.py` 的 CHANGED 要人讀過變更、確認文件仍成立才重記；DFD.md 把三種資料與缺陷的定義搬到 data-types.md 後，記錄它的 README 說法都還成立，但 check-skill 的 check 6 與 gen-skill 的 Step 5 要用搬走的定義，卻只列 DFD.md。
  來源：這個 task 的「重記 11 份 README」一節，與 [[Task 132.9]]。

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-16

#### 當天摘要

- 提出並做了大部分
  - 建立並做了大部分：標準定義三種資料與缺陷，DFD.md 改成引用標準，兩個 template 拿掉 DFD；13 份 README 的重記留到別的 session commit 之後。
- 改放 data-types.md
  - 使用者指出 DFD.md 引用標準會有成環的風險：三種資料與缺陷改放新的 data-types.md，標準與 DFD.md 都引用它、互不引用；template 改記 `[[data-types]]`。
- 來源與種類
  - 使用者問來源與種類是否衝突：data-types.md 依種類寫出來源，措辭不再像衝突；DFD.md 的「Data with no source」改成先排除 external input；記錄 data-types.md 的 8 個檔重記。
- 「不算缺陷」改成例外
  - 使用者問「不算缺陷」放在缺陷一節是否矛盾：三處都把它改成第一種缺陷的例外，只剩兩種缺陷；記錄它們的檔都重記。
- 拿掉 Execution Flow 的句子
  - 拿掉標準第 3 章 Execution Flow 的「Do not make a DFD.」，標準第 1 到 4 章不再提 DFD；兩個 template 與 twin 重記 `[[RSDC-Standard]]`。

#### 當天成果

- 狀態：進行中——三種資料與缺陷搬到新的 data-types.md，標準與 DFD.md 都引用它、彼此互不引用；還要等別的 session commit 之後，重記 13 份記錄 DFD.md 的 README。

### 2026-11-17

#### 當天摘要

- 跟上 Task 132.3
  - [[Task 132.3]] 照現行的 DFD.md 重畫 c4 `README.md` 的 Dataflow，並重記 c4 的 `README.md` 與 `README-tw.md` 記錄的 DFD.md；要重記的 README 剩 11 份。
- 結案
  - 完成：11 份 README 記錄的 DFD.md 重記了，[[Task 135]] 還沒 commit，所以用 blob staging 只 commit 那一行；四個 skill 跟著改的事拆成新開的 [[Task 132.9]]，compile-skill README 第 208 行記進 [[Task 132.5]]。

#### 當天成果

- 狀態：完成——三種資料與缺陷搬到新的 data-types.md，標準與 DFD.md 都引用它、彼此互不引用；記錄 DFD.md 的 13 份 README 都重記了，四個 skill 跟著改的事拆成 [[Task 132.9]]。

### 2026-12-14

#### 當天摘要

- 改連結
  - [[Task 247]] 把 compile-skill 與 gen-rsdc-skill 搬到 `skill-groups/archived/skills/`；1 個連結的目標路徑改成那裡，字句沒有改。

#### 當天成果

- 狀態：完成——三種資料與缺陷搬到新的 data-types.md，標準與 DFD.md 都引用它、彼此互不引用；記錄 DFD.md 的 13 份 README 都重記了，四個 skill 跟著改的事拆成 [[Task 132.9]]。
