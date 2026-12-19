# Task 132 - RSDC 用 C4 圖與讀寫表取代 DFD，c4 改成只讀 app

**Status**：
- 完成——11 個 sub task 都已完成：RSDC 用 System Context、讀寫表與 C4 view 取代 DFD，c4 只讀 app，check-rsdc 比對 RSDC 與 `c4/workspace.dsl`；skill README 的 Dataflow 怎麼寫移到 [[Task 143]]。

**Goal**：
- 決定 RSDC 是否用 C4 圖取代 DFD；採用後，RSDC 用 System Context、讀寫表與 C4 view 取代 DFD。
  - 讀寫表的欄、讀寫表與 C4 的用詞，以及第 2 章與第 3 章的節，由使用者決定。
- c4 改成只讀 app 的原始碼，把 C4 model 寫在 RSDC 旁的 `c4/`；寫 RSDC 的 skill 先呼叫 c4，再嵌入匯出的圖。
- check-rsdc 檢查新格式，並比對 RSDC 與 `c4/workspace.dsl`。
- 舊格式的 RSDC 轉成新格式。
- 每項決定與理由記在「結論」一章。

**Raised**：
- 2026-11-15，使用者問 [c4](../skill-groups/common/skills/c4/SKILL.md) 能不能取代 RSDC 裡的 DFD：DFD 通常畫得太複雜，原本想用它了解系統架構，但做不到。

**Depends on**：
- —

**Related**：

- —

## 1. 背景

- 使用者的動機：原本想看 DFD 了解系統架構，但 DFD 通常畫得太複雜，達不到這個目的。
- RSDC 有兩個地方用 DFD，兩個地方都按照 [DFD.md](../skill-groups/common/references/DFD.md) 的畫法：
  - 第 2 章的 Dataflow 一定要有 DFD。
    它是唯一說明每個 stage 讀寫哪些資料、每個資料項由誰寫與誰讀、屬於哪一類的地方（[RSDC-Standard.md](../skill-groups/common/references/RSDC-Standard.md) 第 110–130 行）。
  - 第 3 章的 Execution Flow 在需要時才用 DFD，用元件的 step 名字，可以畫分支、重試與平行處理（同一份檔第 282–292 行）。
- 有 7 個 skill 的 README.md 也用 DFD 畫 `## Dataflow`：asd-ste、c4、check-rsdc、check-skill、clean-checkpoints、compile-skill、gen-skill。
- c4 skill 現在從 RSDC 與它的 twin 讀出 C4 model，寫成 RSDC 旁邊的 `c4/workspace.dsl`，有 System Context、Container、Component、Dynamic 與 Deployment 五種 view。
  它的 relationship 一部分來自 2.3 的 Dataflow（[c4-modeling-rules.md](../skill-groups/common/skills/c4/references/c4-modeling-rules.md) 的 "From an RSDC to a C4 Model"）。
- [imp-app](../skill-groups/common/skills/imp-app/SKILL.md) 的命令依序是 `vibe`、`reverse`、`update`，只能往前，所以 app 的程式碼一定比 RSDC 先有。

其他關係：

- 採用後的實作會改到 check-skill 的 criterion 6.5 與 check_rsdc.py 的 DFD 檢查；改之前要看有沒有其他還沒完成的 task 正在改這兩個檔。
- InvestForge 要做的事，不在這個 workspace：InvFinSight 的 DFD 漏了 request 到 Draw the answer 的箭頭；c4 改好後，對 InvFinSight 重跑 `/c4 {app}`，產生英文的 `docs/c4/workspace.dsl`。
  [[Task 132.6]] 的新版發布後，InvestForge 用 renumber_rsdc.py 改 9 份 RSDC 與 check-stop-price 的節號；它也替 check-stop-price 沒寫節名的 20 個 § 引用補上節名，fenced block 裡的 1 個 §2.8 要自己改。

## 2. 結論

結案時的樣子：
- RSDC 的 2.3 是 System Context，2.4 Dataflow 以讀寫表說明每個資料由誰寫、從什麼做出、誰讀；第 3 章用 Containers、Components 與 dynamic view，圖都是 c4 畫的 C4 model 匯出後嵌入。
- c4 只讀 app 的原始碼，把 C4 model 寫在 RSDC 旁的 `c4/`；gen-rsdc-app、gen-rsdc-skill 與 imp-app 先呼叫 c4，再和使用者對名稱。
- check-rsdc 檢查讀寫表、System Context 與 view，並以檔案路徑、嵌入的圖與 relationship 比對 `workspace.dsl`。
- Home、ReviewPage 與 SkillCompiler 三份 RSDC 已轉成新格式；InvFinSight-RSDC 交給 InvestForge，MermaidView-RSDC 等 [[Task 141]]。

使用者看過 InvFinSight 試做的圖後，採用「目前的方案」（見「收集的資料」的同名一節），並決定：
- 讀寫表用試做的五欄：Data、Type、Written by、Made from、Read by。
- 讀寫表用資料的名字，C4 用程式的名字，兩邊不必一樣；check-rsdc 用檔案路徑對應。
- gen-rsdc-skill 產生的 `c4/` 放在 skill 的 `references/c4/`。
- 三種資料與兩種缺陷由 [data-types.md](../skill-groups/common/references/data-types.md) 定義；標準的 Dataflow 與 DFD.md 都引用它，各自只說明讀寫表或 DFD 怎麼呈現；標準與 DFD.md 互不引用，以免成環；RSDC 的 Dataflow 不提 DFD，DFD.md 只給 skill 的 Dataflow 圖用（[[Task 132.7]]）。
- 第 3 章重新編號：3.1 Containers、3.2 Components（每個有 component 的 container 一張 Component 圖）、3.3 Core Component Responsibilities（每個 component 寫出畫它的 view）、3.4 Execution Flow、3.5 Directory Structure、3.6 Presentation Form；Skill template 也一樣。

討論 Specification 的結構時，使用者又決定（見「收集的資料」的「System Context 自成 2.3」一節）：
- System Context 自成第 2 章的一節，放在 Artifact Types 後、Dataflow 前：2.3 System Context、2.4 Dataflow，之後各節往後移一號，兩個 template 都到 2.11 Invariants。
- Dataflow 不改名：它只剩 stage 的清單、讀寫表與其後三個小節，都在講資料。
- 新的 RSDC-Standard 版本取代還沒發布的 261116：Changes in This Version 只留一節，CHANGES.md 也併成一則。
- check-rsdc 的 `--skill` 把只寫節號、沒寫節名的 § 引用判 FAIL。
- 寫一支改號 script：照節名對應舊號與新號，改一份 RSDC 與引用它的檔；[[Task 132.5]] 與 Forge 都用它。

做 [[Task 132.6]] 時，使用者又決定：
- System Context 圖的每個人與每個外部 system，都用 Terminology 或 Artifact Types 的名稱；C4 model 的名稱不同時，由使用者選一個，再改 C4 model，或改 Terminology、Artifact Types。
  和使用者一起對名稱的 step，放在 [[Task 132.4]] 的 gen-rsdc-app、gen-rsdc-skill 與 imp-app。
- 改號 script 是 `skill-groups/common/scripts/renumber_rsdc.py`：RSDC 裡只改沒動過的舊行，沒寫節名的 § 引用補上節名，預設只列出，加 `--write` 才寫檔。

做 [[Task 132.2]] 時，使用者又決定：
- check-rsdc 以檔案路徑比對 RSDC 與 `workspace.dsl` 的部分拆成 [[Task 132.8]]，等 [[Task 132.3]] 定好 c4 為每個元素註明的檔案路徑格式；132.2 只檢查 RSDC 本身。

做 [[Task 132.7]] 時，使用者又決定：
- 定義搬到 data-types.md 後還沒跟上的四個 skill 拆成 [[Task 132.9]]：check-skill 與 gen-skill 也讀 data-types.md，imp-home 與 gen-imp-app 拿掉 RSDC 標準用 DFD.md 畫法的說法。

Sub task：
- [[Task 132.1]] ✅ RSDC 的 2.3 改用 System Context 與讀寫表，第 3 章用 Containers、Components 與 dynamic view
- [[Task 132.2]] ✅ check-rsdc 檢查讀寫表、System Context 與第 3 章的 view
- [[Task 132.3]] ✅ c4 改成只讀 app
- [[Task 132.4]] ✅ gen-rsdc-app、gen-rsdc-skill 與 imp-app 呼叫 /c4 {app}
- [[Task 132.5]] ✅ 舊格式的 RSDC 改成新格式
- [[Task 132.6]] ✅ System Context 自成 2.3，第 2 章從 Dataflow 起重新編號
- [[Task 132.7]] ✅ RSDC 的 Dataflow 不再引用 DFD
- [[Task 132.8]] ✅ check-rsdc 以檔案路徑比對 RSDC 與 workspace.dsl
- [[Task 132.9]] ✅ check-skill、gen-skill、imp-home 與 gen-imp-app 跟上 data-types.md
- [[Task 132.10]] ✅ check-rsdc 比對 workspace.dsl 的關係、record 的 writer 與嵌入的圖
- [[Task 132.11]] ✅ c4 畫單一檔的 component，並可指定 C4 Dir

132.1 與 132.3 可以同時做；132.6 等 132.1，可以和 132.3 同時做；132.7 等 132.6；132.2 等 132.1、132.6 與 132.7；132.4 等 132.1、132.3、132.6 與 132.7；132.5 等 132.2 與 132.4；132.8 等 132.2 與 132.3；132.9 等 132.7。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### DFD 與 C4 的比較

**表 1：DFD 與 C4 比較**

| 面向 | DFD | C4 |
| --- | --- | --- |
| 描述什麼 | 資料怎麼在各個活動之間流動 | 系統由哪些元件組成、誰呼叫誰 |
| 用詞 | stage，或第 3 章的 step 名字 | container、component |
| 資料分類 | record、external input、one-run data，每一類有自己的形狀 | 沒有這種分類；資料檔只是一個帶 `"Database"` tag 的 container |
| 誰寫誰讀 | 藍線與黑線分開「寫進 record」與「只拿來控制」；雙向箭頭表示輪流編輯 | relationship 只有一句動詞片語與 technology |
| 能找出的缺陷 | record 有多個 writer、資料沒有來源、stage 讀到之後才寫的資料 | 沒有；`structurizr inspect` 只檢查描述、technology 這類完整性 |
| 順序 | Order Imposed by the Data：資料造成的順序 | Dynamic view：呼叫的順序 |

依賴 DFD 畫法的工具：
- [check_rsdc.py](../skill-groups/common/scripts/check_rsdc.py) 檢查形狀、hexagon、藍線與 legend。
- check-skill 的 [scan_skill.py](../skill-groups/common/skills/check-skill/scripts/scan_skill.py) 從形狀算出 `multi_writer_records` 與 `unsourced_data`，criterion 6.5 用這些結果判斷。
- mods/mermaid-view。

#### DFD 為什麼太複雜

用一個 script 數了每張 DFD 的節點與線：節點是 mermaid 裡開了形狀的 id，線是 `--` 與 `-.-`。

**表 2：現有 DFD 的大小**

| 圖 | 節點 | 線 | 其中 step file 節點 |
| --- | --- | --- | --- |
| asd-ste README | 34 | 83 | 8 |
| InvFinSight RSDC | 32 | 66 | — |
| check-skill README | 23 | 54 | — |
| gen-skill README | 19 | 46 | — |
| check-rsdc README | 19 | 45 | — |
| c4 README | 18 | 34 | 6 |
| compile-skill README | 13 | 36 | — |
| clean-checkpoints README | 12 | 21 | 4 |

- DFD.md 的規則是為檢查設計的：每一筆讀寫的資料都要畫，包括 step file、`config.yaml` 與 rule doc，才能找出「record 有多個 writer」與「資料沒有來源」。
- 藍線與黑線、三種資料的形狀與雙向箭頭，也是為了讓 criterion 6.5 與 check_rsdc.py 能機械地檢查。
- 所以 DFD 越完整，檢查越有效，人越難一眼看出架構。
- C4 分層縮放，每張圖只看一層：System Context 通常不到 10 個方塊，再往下是 Container、Component，Dynamic 一次只畫一個功能。

#### System Context 放第 2 章，Container 放第 3 章

- System Context 適合第 2 章：它只畫系統、使用者與外部系統，第 1.1 節、2.2 與 2.3 的 external input、Interfaces 本來就有這些。
- Container 不適合第 2 章：container 是 runtime 或資料存放處；第 2 章只用活動的名字，所以 Container 放到第 3 章開頭。
- 以前 RSDC-Standard 拿掉讀寫表，是因為它與 DFD 重複，兩份會變得不一樣；DFD 不再是主要的圖之後，讀寫表就是唯一的一份。

**表 3：Dataflow 現在的功能與新的去處**

| Dataflow 現在負責的 | C4 能取代嗎 | 新的去處 |
| --- | --- | --- |
| 每個 stage 讀寫哪些資料 | 不能，relationship 只有一句話 | 讀寫表 |
| 資料的類型 | 不能 | 讀寫表 |
| 找出 record 有多個 writer、資料沒有來源 | 不能 | check_rsdc.py 改讀讀寫表 |
| Order Imposed by the Data | 不能 | 保留文字 |

#### 在 InvFinSight 試做

- 草稿放在 `InvestForge/InvFinSight/docs/trial/Dataflow-c4-trial.md` 與它的 twin `Dataflow-c4-trial-tw.md`，不 commit，也不改 RSDC 本身。
- 圖用 c4 run 261115.1 已經寫好的 `InvFinSight/docs/c4/workspace.dsl`；Structurizr local 開在 `http://127.0.0.1:8080/`。
- 2.3 保留 stage 的清單，DFD 換成 System Context 圖與讀寫表（18 列，欄是 Data、Type、Written by、Made from、Read by）。
- Data Read/Write Rules、Order Imposed by the Data、Exception Paths 只各改一句，或不改。
- 第 3 章開頭加 Containers 一節；3.2 用一張表把 3.4 的六項 capability 對到 `workspace.dsl` 的六個 dynamic view，並拿掉「以 DFD 的記法繪製」那一句。

**表 4：試做的結果**

| 項目 | 結果 |
| --- | --- |
| 讀寫表與 DFD 的對照 | 原型 script 從 DFD 抽出每份資料的類型、writer 與 reader，和讀寫表比較，差異 0 |
| 找 record 有多個 writer | 把 Rank the record 加成 Stored filing 的第二個 writer，script 報出缺陷 |
| 找資料沒有來源 | 把 Closes 的 writer 拿掉，script 報出缺陷 |
| 輪流編輯 | 一個 writer 也在 Read by 欄，就等於 DFD 的雙向箭頭；script 照 DFD.md 的規則不把它算成缺陷 |
| 藍線 | Made from 欄取代藍線，而且 script 能檢查它：Made from 的資料，writer 一定要讀 |
| mermaid 的 `C4Context` 與 `C4Container` | 能畫，但箭頭的標籤疊在一起，Container 圖的線交錯，看不清楚 |
| C4 配色的 mermaid flowchart | 清楚：System Context 10 個方塊，Container 15 個方塊（三個 close 來源合成一個） |
| twin | `check_parity.py` 通過，195 行對 195 行 |

試做找到的問題：
- **InvFinSight 的 DFD 原本就有一個漏洞**：legend 說 request 的欄位會存進 Page memory，但 DFD 沒有 request 到 Draw the answer 的箭頭。
  讀寫表的 Made from 欄寫出 request 之後，script 報出「Page memory 由 request 做成，但它的 writer Draw the answer 不讀 request」。
  DFD 的藍線只標在 Draw the answer 與 Page memory 之間，看不出來源少了一條。
- **兩邊的用詞對不上**：DFD 的 Close sources，在 C4 是 TWSE daily closes、TPEx daily closes 與 Quote directory 三個外部系統；App config 在 DFD 是 external input，在 C4 是系統裡的一個 container。

原型 script 放在 session 的 scratchpad，重開機可能會被清掉：`dfd_facts.py` 從 DFD 抽事實，`check_rw_table.py` 檢查讀寫表並和 DFD 對照。
採用時，這兩支的邏輯搬進 check_rsdc.py。

#### C4 圖由工具產生

本機的 structurizr 指令有 `structurizr export -w <workspace.dsl> -f mermaid -o <目錄>`：在 InvFinSight 上一次產生 12 個 view 的 `.mmd`，格式是 C4 配色的 flowchart（`graph LR`）。
畫出來的圖放在 `InvestForge/InvFinSight/docs/trial/export-system-context.png` 與 `export-containers.png`。

**表 5：手寫與工具產生的比較**

| 面向 | 手寫 flowchart | `structurizr export -f mermaid` |
| --- | --- | --- |
| 來源 | 照 dsl 手抄，多一份要人維護的內容，會和 dsl 不一致 | 由 dsl 產生，沒有第二份 |
| 內容 | 可以自己精簡 | 照 view 全部畫出，Container 圖很寬、線很多 |
| 原始碼 | 短 | 有很多 HTML `<div>`：System Context 約 4.5 KB，Containers 約 8 KB |
| 線 | 實線 | 虛線，有幾段斷掉 |

#### 目前的方案

**RSDC 的寫法**

1. **2.3 System Context 與 2.4 Dataflow**：System Context 自成 2.3，放在 Artifact Types 後；2.4 Dataflow 保留 stage 的清單，DFD 換成讀寫表，Data Read/Write Rules、Order Imposed by the Data、Exception Paths 保留文字；Dataflow 之後各節往後移一號。
   讀寫表是唯一說明每份資料的類型、writer 與 reader 的地方，不再畫圖重複它。
2. **第 3 章**：3.1 放 Containers 圖，3.2 放每個有 component 的 container 的 Component 圖，3.3 Core Component Responsibilities 寫出每個 component 的 view；3.4 Execution Flow 連到 `workspace.dsl` 的 dynamic view，不再用 DFD。
3. **圖由工具產生**：用 `structurizr export -f mermaid` 從 `workspace.dsl` 產生，嵌進 RSDC；Container 圖太寬、線太多，接受現狀，細節用 Structurizr local 看。
4. **語言**：c4 的說明與動詞片語用英文；dsl 只有一份；RSDC twin 裡的圖和英文 RSDC 完全一樣，不翻譯。

**c4 只讀 app**

**表 6：各 skill 的分工**

| skill 或命令 | 做什麼 |
| --- | --- |
| c4 | 只讀 app 的原始碼，產生或更新 app 的 `docs/c4/workspace.dsl`；更新時 id 穩定，列出差異 |
| gen-rsdc-app、gen-rsdc-skill、imp-app `reverse` | 先呼叫 `/c4 {app}`，再從程式碼寫 RSDC，用 `structurizr export` 把 System Context、Containers 與 Component 圖嵌進 RSDC，最後跑 check-rsdc 比對 |
| imp-app `update` | 先改 RSDC，再改程式，再重跑 `/c4 {app}` 並重新嵌圖，最後跑 check-rsdc 比對，差異應該是 0 |
| check-rsdc | 以檔案路徑為鍵，比對 RSDC 的 3.3 component、讀寫表與 `workspace.dsl`：component 有沒有、關係、record 的 writer；也檢查讀寫表的兩種缺陷 |

5. **c4 的參數只有 app**：c4 不讀 RSDC，也不讀它的 twin；所以沒有「c4 讀 RSDC，RSDC 又嵌 c4 的圖」的循環。
6. **`c4/` 一律放在 app 的 `docs/c4/`**。
7. **id 只從程式碼產生，每次都穩定**：Structurizr local 存在 `workspace.json` 的手動版面不會掉；更新時列出新增、刪除與改名的元素與關係。
8. **出處是檔案路徑**：每個元素註明它來自程式碼的哪個檔。
9. **RSDC 為準**：RSDC 寫著 "Authority: any implementation disagreeing with this document is what changes"；check-rsdc 找到差異時，改程式，再重跑 `/c4 {app}`。
10. **update 先改 RSDC**：RSDC 本身就是目標，不需要另存一份目標 dsl；很多修改只動 RSDC 的文字，不動架構。
    update 進行中，RSDC 裡的圖是舊的，重新嵌圖後才更新。
11. **大的架構調整可以先畫 dsl 草稿**：imp-app 的 `update` 加一個可選的 step；草稿放在這次 run 的 Working Dir，不覆蓋 `docs/c4/workspace.dsl`，也不進比對。
12. **gen-rsdc-skill 呼叫的 `/c4 {app}`，對象是 skill 執行的那組程式**，不是 skill 本身。
13. **skill README 的 Dataflow**：RSDC 做完再決定。

#### System Context 自成 2.3

使用者問 Specification 的結構時，決定 System Context 自成第 2 章的一節，放在 Artifact Types 後、Dataflow 前，Dataflow 不改名。

**放在第 2 章**
- System Context 是黑箱：只畫系統，以及系統外使用它、被它使用的人與系統；Containers 與 Components 打開系統，是白箱，所以放第 3 章。
- 圖由程式碼逆向產生，不決定它放哪一章：使用者指出，逆向的目的就是得到抽象的圖，所以看抽象的層次，不看來源。

**放在 Artifact Types 後、Dataflow 前**
- InvFinSight 試做的 System Context，除了系統本身有 9 個元素：Reader、Maintainer、Caller、Hub 在 2.1 Terminology 定義；Filing page、TWSE daily closes、TPEx daily closes、Holdings workbook、Quote directory 是 2.2 Artifact Types 的 external input。
  箭頭的說明也寫到 2.2 的資料，例如 App config 與 record。
- RSDC-Standard 261010 版加了「A topic before the Dataflow tells about its names」：圖用到的每個名稱，都要先由 Terminology 或 Artifact Types 定義。
  放在 2.1 後面，上面 5 個元素會比它們的定義先出現。
- 讀寫表裡系統外的 role，System Context 都已經畫過。

**重新編號的代價**
- 261116 還沒發布：main 與 origin/main 最後一份快照是 2026-11-13，裡面的 RSDC-Standard 是 261016。
  每份 RSDC 本來就要為 261116 重寫，重新編號一起做，Forge 只要遷移一次。
- [depends_on.py](../skill-groups/common/scripts/depends_on.py) 的 `cited` 用節名找節，重新編號後還是找得到原來那一節；只因標題行的號碼變了，報一次 CHANGED。
- [check_rsdc.py](../skill-groups/common/scripts/check_rsdc.py) 的 `--skill` 檢查每個 § 引用的節號與節名是否相符，號碼已經不對的引用會 FAIL。
- 只寫節號、沒寫節名的 § 引用，兩支工具都只能照號碼找節，重新編號後會悄悄指到別的節。
  [gen-rsdc-skill](../skill-groups/archived/skills/gen-rsdc-skill/SKILL.md) 本來就規定引用要寫節號加節名。
- 每份 RSDC 的節號不一定一樣：template 裡標 Optional 的節，系統用不到就不寫，後面的節號往前補。

**表 7：要改的 2.3 到 2.10 節的引用**

| 位置 | 數量 | 由誰改 |
| --- | --- | --- |
| 兩個 template | App 15 處、Skill-System 17 處，twin 相同 | [[Task 132.6]] |
| gen-rsdc-skill SKILL.md 的範例 | 第 503、631、636、643 行，twin 相同 | [[Task 132.6]] |
| 這裡的 4 份舊 RSDC | MermaidView 78、ReviewPage 54、SkillCompiler 70、Home 65，共 267 處，twin 相同 | [[Task 132.5]] |
| 引用舊 RSDC 的 skill | compile-skill README 第 101、226 行，gen-rsdc-skill SKILL.md 第 281 行，imp-home SKILL.md 第 430 行，twin 相同 | [[Task 132.5]] |
| InvestForge 的 9 份 RSDC | 381 處 | InvestForge，照 CHANGES.md |
| InvestForge 的 check-stop-price | SKILL.md 46 行，其中 11 個沒寫節名，另有 1 個在 fenced block 裡，twin 相同 | InvestForge，照 CHANGES.md |

**Dataflow 不改名**
- 內容還是資料怎麼流，只是從圖改成讀寫表；標準本來就把主題（Dataflow）和圖（DFD）分開命名。
- 移出 System Context 後，Dataflow 只剩 stage 的清單、讀寫表、Data Read/Write Rules、Order Imposed by the Data 與 Exception Paths，都在講資料；四個小節維持 `###`。
- README template 的 `## Dataflow` 與引用 RSDC 的 skill 的 `# Dataflow`，都是照 DFD.md 畫的圖；會執行系統程式的 step 畫成雙框，圖例引用 RSDC 的 Dataflow 交代框裡的事。
  兩邊同名，讀者才看得出這是同一件事的外層與內層。
- 「Dataflow」在這個 workspace 出現 328 次（不算 `tasks/` 與 `dashboard/`），在 InvestForge 出現 67 次；check_rsdc.py 也用這個標題找這一節。
  改了名，`§2.x *Dataflow*` 這類引用的節名就對不上任何一節。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 在 InvFinSight 試做，結果見「在 InvFinSight 試做」一節。
- ✅ Step 2 - 使用者看圖，決定採用「目前的方案」。
- ✅ Step 3 - 決定讀寫表的欄、讀寫表與 C4 的用詞、gen-rsdc-skill 的 `c4/` 位置。
- ✅ Step 4 - 決定 System Context 自成 2.3、Dataflow 不改名。
- ✅ Step 5 - 拆成 sub task：[[Task 132.1]]、[[Task 132.2]]、[[Task 132.3]]、[[Task 132.4]]；之後加了 [[Task 132.5]]、[[Task 132.6]]、[[Task 132.7]]、[[Task 132.8]] 與 [[Task 132.9]]。
- ✅ Step 6 - 十一個 sub task 完成。
- ✅ Step 7 - RSDC 做完後，決定 skill README 的 Dataflow 怎麼寫：移到 [[Task 143]]。

## 5. 驗證

- 使用者看過 InvFinSight 試做的圖，判斷理解用的圖看得懂，不另外訂節點數。
- 讀寫表讓 check_rsdc.py 找得出 record 有多個 writer 與資料沒有來源。
- 對一個 app 跑完 `reverse` 或 `update` 後，check-rsdc 比對 RSDC 與 `docs/c4/workspace.dsl` 的差異是 0。
  - 結果（2026-11-18）：Home、ReviewPage 與 SkillCompiler 三份 RSDC 是手動轉成新格式，不是 `reverse` 或 `update` 產生；`check_rsdc.py --c4` 都是 0 FAIL，留下的 WARN 都已接受（見 [[Task 132.10]]）。
    以 `reverse` 產生的 RSDC，留到之後真的跑時再看。
- 每項決定與理由記在「結論」一章。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-15

#### 當天摘要

- 提出
  - 建立 task，記下 DFD 與 C4 的初步比較（表 1）。
- 記下動機與 DFD 的大小
  - 使用者說明動機：DFD 通常畫得太複雜，看不出系統架構；記下 DFD 的大小（表 2）與第 2 章、第 3 章放哪種圖（表 3）。
- 在 InvFinSight 試做
  - 在 InvFinSight 試做：草稿與 twin 放在 `InvestForge/InvFinSight/docs/trial/`；讀寫表和 DFD 對照差異 0，原型 script 找得出兩種缺陷，也找到 InvFinSight 的 DFD 漏了一條箭頭（表 4）。
- 記下圖的語言與分工
  - 記下圖的語言用英文，以及 `structurizr export -f mermaid` 可以產生 C4 配色的 flowchart（表 5）。
  - 記下 c4 只讀 app、各 skill 的分工與 update 的順序（表 6）。
- 重寫 task
  - 重寫 task，只留目前的方案：標題改成「RSDC 用 C4 圖與讀寫表取代 DFD，c4 改成只讀 app」；被推翻的決定與備案拿掉，比較、DFD 大小與試做的結果留著。

#### 當天成果

- 狀態：進行中——方案已在 InvFinSight 試做：讀寫表和 DFD 對照差異 0、兩種缺陷都找得到；等使用者看圖決定是否採用。

### 2026-11-16

#### 當天摘要

- 拆成 sub task
  - 使用者採用「目前的方案」，決定讀寫表用五欄、兩邊名字各用各的並以檔案路徑對應、gen-rsdc-skill 的 `c4/` 放 `references/c4/`、DFD.md 保留；拆成 [[Task 132.1]] 到 [[Task 132.4]]。
- 第 3 章重新編號
  - 使用者說第 3 章放 Containers 後也要放 Components：第 3 章重新編號成 3.1 Containers 到 3.6 Presentation Form，Skill template 也一樣；[[Task 132.1]]、[[Task 132.2]]、[[Task 132.4]] 與 InvFinSight 的試做稿跟著改。
- Task 132.1 完成
  - [[Task 132.1]] 完成：RSDC-Standard.md 與 tw-keep-english.md 換成 261116 版，兩個 template 照著改；新開 [[Task 132.5]] 處理舊格式的 RSDC。
- System Context 自成 2.3
  - 討論 Specification 的結構：使用者決定 System Context 自成 2.3、放在 Artifact Types 後，Dataflow 不改名；理由與數字記在「System Context 自成 2.3」一節（表 7）。
    新開 [[Task 132.6]] 改標準、template 與節號並寫改號 script，新版取代 261116；[[Task 132.2]] 與 [[Task 132.4]] 改成也等 132.6，132.2 加上沒寫節名的 § 引用判 FAIL；[[Task 132.5]] 加上引用舊 RSDC 的 skill 跟著改節號。
  - [[Task 132.6]] 完成：System Context 成為 2.3，新增 renumber_rsdc.py；使用者決定 System Context 圖的名稱和 Terminology、Artifact Types 一致，對名稱的步驟放在 [[Task 132.4]]。
    check-stop-price 沒寫節名的 § 引用照 check_rsdc.py 的規則算，是 20 個，2.3 到 2.10 的有 11 個；表 7 與「與其他 task 的關係」的數字跟著更正。
- 照 tw-keep-english.md 改詞
  - 照 [tw-keep-english.md](../skill-groups/common/references/tw-keep-english.md)，「模板」改成 template、「步驟」改成 step，「號碼過期的引用」改寫成「號碼已經不對的引用」；[[Task 132.1]]、[[Task 132.2]]、[[Task 132.4]]、[[Task 132.5]] 的「模板」與「步驟」也照樣改。
- 新開 Task 132.7
  - 使用者說 Dataflow 這一節不應出現 DFD：新開 [[Task 132.7]]，三種資料改由標準的 Artifact Types、缺陷改由讀寫表定義，DFD.md 改成引用標準，template 拿掉 DFD；更正「結論」裡讀寫表引用 DFD.md 的那一項。
    [[Task 132.2]] 與 [[Task 132.4]] 也等 132.7。
  - 使用者指出 DFD.md 引用標準會有成環的風險：[[Task 132.7]] 改成把三種資料與缺陷放在新的 data-types.md，標準與 DFD.md 都引用它、互不引用；「結論」的那一項跟著改。
- Task 132.2 完成
  - [[Task 132.2]] 完成：check_rsdc.py 改讀讀寫表、System Context 與第 3 章的 view，`--skill` 把沒寫節名的 § 引用判 FAIL；以檔案路徑比對 `workspace.dsl` 拆成新開的 [[Task 132.8]]，等 [[Task 132.3]]。

#### 當天成果

- 狀態：進行中——使用者採用「目前的方案」，拆成 8 個 sub task：RSDC、check-rsdc、c4、gen-rsdc 與 imp-app、舊格式的 RSDC、第 2 章重新編號、Dataflow 不再引用 DFD，以及 check-rsdc 以檔案路徑比對 workspace.dsl。

### 2026-11-17

#### 當天摘要

- Task 132.2
  - [[Task 132.2]] 漏跑 check-rsdc README 的兩項檢查，改回進行中。
  - [[Task 132.2]] 完成：`/check-skill check-rsdc` 四次 run 的項目都已套用，對 InvFinSight-RSDC 跑的 `/check-rsdc` 停在 review page。
- Task 132.3
  - [[Task 132.3]]：c4 改成只讀 app 的原始碼，每個元素以 property `source` 註明檔案路徑，更新時保留名稱並列出差異；check-skill 的 6.1–6.3 等使用者決定。
  - [[Task 132.3]] 完成：套用 check-skill 的六個項目後重跑，六項全是 ✅。
  - [[Task 132.3]] 改回進行中：詢問部署移到寫檔之後，三次 run 驗證通過；重跑的 check-skill 找到 1 個 issue，等使用者決定。
  - [[Task 132.3]] 完成：舊版 c4 從 RSDC 畫的部署不留，model file 的字串加雙引號；重跑的 check-skill 六項全是 ✅。
- Task 132.7 完成
  - [[Task 132.7]] 完成：11 份 README 重記 DFD.md；新開 [[Task 132.9]]，讓 check-skill、gen-skill、imp-home 與 gen-imp-app 跟上 data-types.md。
- Task 132.8 完成
  - [[Task 132.8]] 完成：check_rsdc.py 以檔案路徑比對 RSDC 與 `c4/workspace.dsl`；新開 [[Task 132.10]]，接手關係、record 的 writer 與嵌入的圖。

#### 當天成果

- 狀態：進行中——使用者採用「目前的方案」，拆成 9 個 sub task：RSDC、check-rsdc、c4、gen-rsdc 與 imp-app、舊格式的 RSDC、第 2 章重新編號、Dataflow 不再引用 DFD、check-rsdc 以檔案路徑比對 workspace.dsl，以及四個 skill 跟上 data-types.md。

### 2026-11-18

#### 當天摘要

- Task 132.4 完成
  - [[Task 132.4]] 完成：三個 skill 的 reverse 先呼叫 c4、對名稱、再嵌圖；imp-app 的 update 兩項移到 [[Task 136]]。
- Task 132.9 完成
  - [[Task 132.9]] 完成：check-skill、gen-skill、imp-home 與 gen-imp-app 跟上 data-types.md；3 個 checker 缺陷移到 [[Task 140]]。
- Task 132.11
  - 建立 sub task：[[Task 132.11]]，[[Task 132.5]] 的盤點找到 c4 的規則與 prompt 要改。
  - [[Task 132.11]] 完成：c4 可以指定 C4 Dir，只有一個 module 的 container 也畫一個 component。
- Task 132.5 完成
  - [[Task 132.5]] 完成：Home、ReviewPage 與 SkillCompiler 三份 RSDC 轉成新格式；InvFinSight-RSDC 交給 InvestForge。
- Task 132.10 完成
  - [[Task 132.10]] 完成：check_rsdc.py 比對嵌入的圖與現在的 export，並雙向比對讀寫表與 relationship；所有 sub task 都已完成。
- 結案
  - 完成：使用者決定結案；skill README 的 Dataflow 怎麼寫移到新開的 [[Task 143]]。

#### 當天成果

- 狀態：完成——11 個 sub task 都已完成：RSDC 用 System Context、讀寫表與 C4 view 取代 DFD，c4 只讀 app，check-rsdc 比對 RSDC 與 `c4/workspace.dsl`；skill README 的 Dataflow 怎麼寫移到 [[Task 143]]。

### 2026-11-27

#### 當天摘要

- 改用語
  - 照 keep-English list，1 處譯成中文的 rule doc 改成英文，意思沒有改（[[Task 158.11]]）。

#### 當天成果

- 狀態：完成——11 個 sub task 都已完成：RSDC 用 System Context、讀寫表與 C4 view 取代 DFD，c4 只讀 app，check-rsdc 比對 RSDC 與 `c4/workspace.dsl`；skill README 的 Dataflow 怎麼寫移到 [[Task 143]]。

### 2026-12-14

#### 當天摘要

- 改連結
  - [[Task 247]] 把 compile-skill 與 gen-rsdc-skill 搬到 `skill-groups/archived/skills/`；1 個連結的目標路徑改成那裡，字句沒有改。

#### 當天成果

- 狀態：完成——11 個 sub task 都已完成：RSDC 用 System Context、讀寫表與 C4 view 取代 DFD，c4 只讀 app，check-rsdc 比對 RSDC 與 `c4/workspace.dsl`；skill README 的 Dataflow 怎麼寫移到 [[Task 143]]。
