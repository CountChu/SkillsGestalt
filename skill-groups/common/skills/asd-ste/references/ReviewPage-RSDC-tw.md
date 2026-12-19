# ReviewPage - RSDC

> [[RSDC-Standard]]  `2026-11-28`  `ff9f1b920853`
> [[data-types]]  `2026-12-13`  `3745c7e1c995`
> [[RSDC-App-tmp]]  `2026-12-13`  `fc8ad4cb70ad`
> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-27`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：absolute、asd-ste、body、box、browser、browser pane、build、button、byte-order mark、darker、decode、description、desktop app、digit、divider、draft、editor、English、escape、hexadecimal、hint、HTML fragment、index、invariant、letter、loopback address、lowercase、newline、package、parent、parser、password、pixel、pointer、port、probe、Python、redirect、relative、Review Builder、review server、Review Server、save、schema、scroll、secret、static server、strict mode、tab bar、toggle button、tooltip、virtual environment、window。

- **App**：`asd-ste` skill 的 review page。
  它把 STE 草稿放在草稿所改寫的檔案旁邊，連同兩份 TW twin。
  它給審核草稿的人使用，並保存 reviewer 給 review notes 每一個 item 的標記。
- **Started with**：`node review_server.js`，它提供 `asd-ste` 的 Step 6 以 `make_review.py` 建出的每一份 review page。
- **Authority**: 若 app 的程式碼與本文件不一致，就改程式碼。

# 1. Requirements — "What problem does this solve?"

本章寫出 app 的目標，以及 app 為使用者解決的問題。
它用使用者自己的說法。
它不寫 app 的設計。
所以它不寫任何 component、函式庫、路由或取自 app 原始碼的 identifier。
它也不寫任何一次執行量到的值。

本章可以指名 app 所取代的做法，即使那個做法是一支程式。
它也可以指名那個做法為使用者造成的問題。
這些是使用者的問題，所以寫在這一章。

## 1.1 Target Users

- **The reviewer** —— 在 STE 草稿取代它所改寫的檔案之前，核准這份草稿的人。
  reviewer 一次審一份草稿，一份草稿可能要分好幾次審完。
  reviewer 必須看到每一處修改與被修改的原文並排，英文與繁體中文都要。
  reviewer 也必須知道哪些重點已經有了決定。
- **Callers** —— 為 reviewer 呼叫 app 的每一支程式或頁面：人使用的頁面、AI agent，或 script。

## 1.2 Core Vision

reviewer 對照草稿與原文的方式，就像人在審查程式碼時讀程式碼。
兩份文字並排，reviewer 直接跳到 agent 要 reviewer 檢查的每一處。
reviewer 在每個重點上留下一個標記，這個標記一直保留到那個重點改變為止。
reviewer 的工作最後得出一個 reviewer 與 agent 都讀得懂的決定。
這個決定說明哪些部分正確、哪些部分必須改，以及哪些部分要 agent 先說明。

## 1.3 Current Pain Points

在有這個頁面之前，reviewer 在對話裡、在兩個編輯器視窗裡審核草稿。
agent 提的重點與 reviewer 的回答，只存在對話裡。
這個頁面讓 reviewer 對照兩份文字，並保存每個重點的決定的紀錄。
是否取代原文的決定，仍屬於 reviewer，在對話中做出。

- **一個重點指出一行，reviewer 得自己去找。**
  agent 的每個重點，引用最多四個檔案裡的行。
  reviewer 得一一手動查找每一行，還要找對檔案，看的是英文還是繁體中文。
- **畫面上的兩份長檔案無法保持對齊。**
  reviewer 只有在一節一節手動捲動兩份檔案時，才能把原文與它的草稿一起讀。
- **對話沒有把決定從一次審核保留到下一次。**
  每個重點的紀錄（被接受、被拒絕，或 reviewer 看不懂）只存在對話裡。
  所以第二次審核從沒有任何紀錄開始。
  而且 reviewer 分不出 agent 改寫過的重點，與已經有決定的重點。
- **reviewer 同意一項修改時，唯一的標記看起來和核准一樣。**
  reviewer 同意草稿必須修改時，沒有標記能表達這一點。
  唯一的標記是「核准」，而它會讓沒改過的草稿取代原文。

## 1.4 System Goals

- **一個地方對照** —— 原文、草稿與它們的兩份 twin 都在同一頁上，點一下就能打開一個重點的各行。
- **每一欄各自獨立** —— 每個檔案各自捲動，reviewer 選擇時，也能一節一節跟著另一個檔案走。
- **每個重點的標記會保留** —— reviewer 在每個重點上的標記，在頁面重新建出之後仍在。
  只有改變了的重點不保留它的標記。
- **不會混淆的標記** —— 四種標記分別表示「照現狀正確」、「先告訴我」、「要改」與「還沒審」。
  頁面說明修改要用哪一個標記，以及核准會取代整份原文。
- **所有審核一眼看完** —— 一個頁面列出 reviewer 審核中的每一份草稿，以及它有幾個 item 已有標記。
- **不必安裝，不對外公開** —— 頁面在沒有安裝任何套件的電腦上也能運作，而且只有那台電腦能存取它。
- **可從 hub 開啟，也能獨自執行** —— hub 是使用者打開各個 app 的那一個共同入口。
  使用者從 hub 打開這個 app，不必先啟動它。
  而且 app 可以獨自執行，不需任何修改。

# 2. Specification — "What are the system rules?"

本章寫出 app 的外部行為，即 caller 看得到的行為。
它說出 caller 看得到的資料、caller 能送出的 request，以及 app 會拒絕的 request。
讀本文件的人或 agent，拿這一章來對照檢查 app。
所以，這一章若有一句不正確，使用 app 的人就能找到這個錯誤。
本章指名 caller 呼叫的路由，以及 hub 所掛載的 handler，因為它們的名稱是契約。
設計的其他部分，它一概不指名。

## 2.1 Terminology

後面各節用到、卻沒有一節定義的每一個名詞。
本節為每一個這樣的名詞定義一次。

- **Caller** —— 1.1 所說的 caller，擔任本章給它的 role。
  它是呼叫 app 路由的程式或頁面。
- **Hub** —— 1.4 所說的 hub，擔任本章給它的 role。
  它是一支程式，在它自己選定的路徑前綴之下提供這個 app。
  它不是 app 自己的 server。
- **Reviewer** —— 1.1 的 reviewer：打開 review page、為它的 item 加上標記的人。
- **Run directory** —— `asd-ste` 的一個 Checkpoint Dir：存放 `asd-ste` 一次執行所寫出的所有檔案的目錄。
  review page 是這些檔案之一。
- **Workspace root** —— 人或 agent 啟動 app 的程式時所在的 workspace 的根目錄。
  它是程式以參數取得的目錄。
  程式沒有取得目錄時，它是從目前的目錄往上，最近一個有含 `skillGroups` 的 `config.yaml` 的目錄。
  程式不從它自己檔案所在的目錄找它。
  這是因為 workspace 可以從另一個 workspace，在 skill group 所在之處讀取 app 的 skill group。
- **Review root** —— 存放 app 所提供的各個 run directory 的目錄。
  伺服器沒有取得其他目錄時，它是 workspace root 下的 `checkpoints/asd-ste`。
  review root 是相對路徑時，程式從 workspace root 讀起。
- **Item** —— review notes 的一個清單項目。
  它底下的每個清單項目，也各是一個 item。
  底下有 item 的 item，只是這些 item 的標題，它沒有 review status。
- **Review status** —— 一個 item 的標記：待審、審核通過、待解釋或不通過。
  審核通過表示草稿在這一處照現狀正確。
  不通過表示草稿這一處必須修改。
  reviewer 同意這個 item 建議的修改，或想要別的寫法時，也是如此。
  reviewer 想要沿用原文的寫法時，也是如此。
  待解釋表示 reviewer 不知道 agent 怎麼處理這個 item，由 agent 在對話中說明。
- **Line reference** —— review notes 指出行的方式：四個檔案之一的第 N 行、範圍 N-M，或清單 N,M。
- **Tab** —— 頁面的三種檢視之一：English、中文，以及草稿與它的 TW twin 逐行對照。

## 2.2 Artifact Types

app 使用的每一種資料：它的定義、它的用途，以及它必須有的內容。
資料分三種：

- **external input**，來自 app 外部的來源，在每一次呼叫之後仍然存在。
  前一次執行寫下的 record，對只讀取它的那一次執行而言是 external input。
- **record**，由 app 寫入，在寫入它的那次呼叫之後仍保留。
- **one-run data**，只存在於一次執行之中，可以來自任何來源。
  對 app 來說，一次執行就是一次呼叫。

**External input**

*The four files* —— 下面這些輸入，合稱 **the four files**。
它們是頁面並排顯示的文字。
它們位在建頁呼叫所指名的地方，`asd-ste` 把它們放在原文旁邊。

- **Source file** —— 草稿所改寫的英文 Markdown 檔。
  app 只讀取它。
- **STE draft** —— 以 STE 寫的草稿，可以取代原文。
  app 只讀取它。
- **Source twin** —— 原文的繁體中文 TW twin。
  app 只讀取它。
- **Draft twin** —— 草稿的 TW twin。
  它與草稿逐行對應。
  唯一的例外是 twin 在 frontmatter 下加的那一段，它指回英文檔。

其餘的輸入位在 run directory 裡：

- **Run checkpoint** —— 這份草稿那次執行的 step file。
  STE check 的 step file 必須有它的 verdict 與留下的 warning。
  寫出草稿的那個 step 的 step file 若存在，則有保留原文寫法的句子。
- **Review notes** —— agent 請 reviewer 檢查的重點。
  它們是由標題與清單組成的 HTML 片段，以繁體中文寫，每一行都以 line reference 指出。

**Record**

- **Review page** —— 一次建頁寫進 run directory 的頁面。
  它有三個 tab 上的 the four files，以及 run checkpoint 與草稿對這份草稿給出的資料。
  它也有 review notes，底下沒有 item 的每個 item 前都帶狀態方框。
  它也有建頁當時的 review statuses。
- **Review statuses** —— 存在 run directory 裡的 record，記錄每個不是待審的 item 的 review status。
  它記下標記當時這個 item 的文字，以及最後一次儲存的時間。
  run directory 還沒有 review statuses 時，建頁可以從同一份原文前一個 run directory 的 review statuses 開始。

**One-run data**

- **The request** —— caller 在一次呼叫中送出的資料：建頁所用的 the four files、run checkpoint、review notes 與 review statuses。
  對伺服器來說，它是一個路由；儲存時，它是頁面上的整組標記。
- **The outcome** —— app 對那次呼叫的回答。
  對建頁來說，它是 review page 與它的摘要，或 app 沒有寫出頁面的原因。
  對伺服器來說，它是一個頁面、一份索引、review statuses、一次儲存的計數，或拒絕 request 的原因。

## 2.3 System Context

使用 app 的人與程式，以及 app 連到的外部 system：`c4/workspace.dsl` 的 view `SystemContext`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["System Context View: ReviewPage"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>Reviewer</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>The person who opens a review<br />page and marks its items.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Caller</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The agent that builds a<br />review page and starts the<br />server.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>The four files</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The source file, the STE<br />draft and their two TW twins,<br />which a build sets side by<br />side.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>Run checkpoint</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The step files of the draft's<br />run, with the STE check's<br />verdict.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff
    5("<div style='font-weight: bold'>Review notes</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The points the reviewer is<br />asked to judge, as an HTML<br />fragment.</div>")
    style 5 fill:#999999,stroke:#6b6b6b,color:#ffffff
    6("<div style='font-weight: bold'>Workspace root</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The config.yaml with<br />skillGroups that marks the<br />root of the workspace.</div>")
    style 6 fill:#999999,stroke:#6b6b6b,color:#ffffff
    7("<div style='font-weight: bold'>ReviewPage</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Sets an STE draft beside the<br />file it rewrites, with the<br />two TW twins, and keeps the<br />mark a reviewer gives each<br />item of the review notes.</div>")
    style 7 fill:#1168bd,stroke:#0b4884,color:#ffffff

    2-. "<div>Runs it to build a review<br />page</div><div style='font-size: 70%'>[Command line]</div>" .->7
    7-. "<div>Reads the four files</div><div style='font-size: 70%'>[File read]</div>" .->3
    7-. "<div>Reads the STE check's verdict</div><div style='font-size: 70%'>[File read]</div>" .->4
    7-. "<div>Reads the review notes</div><div style='font-size: 70%'>[File read]</div>" .->5
    7-. "<div>Finds the workspace root</div><div style='font-size: 70%'>[File read]</div>" .->6
    1-. "<div>Opens a review page and marks<br />its items</div><div style='font-size: 70%'></div>" .->7

  end
```

## 2.4 Dataflow

資料如何在 app 的活動之間移動。
本節寫出各個 stage，以及每個 stage 讀取與寫入的資料。
它也寫出每一份資料的寫入者，以及可以讀取它的 stage 與 role。
它也寫出資料所造成的順序。
一次呼叫依序有以下各 stage：

- **Build the page** 以 the four files 檢查每一個 line reference。
  接著它寫出 review page，連同建頁所依據的 review statuses。
- **Show the page** 回答 review page，或所有 review page 的索引。
  索引列出每一份 review page 裡各 review status 的 item 數。
- **Read the statuses** 把最後一次儲存的 review statuses 交給頁面。
  所以 reviewer 看到最新的標記，而不是建頁當時的標記。
  run directory 還沒有 review statuses 時，頁面保留建頁時的標記。
  接著頁面的第一次儲存，把它們寫進 run directory。
- **Save the statuses** 以那一份 review page 的 item 檢查頁面送來的標記。
  接著它把它們寫成 review statuses。

### Read/Write Table

每一列是一份資料。
這張表是唯一寫出每個 stage 讀寫哪些資料的地方。
對每一份資料，它也是唯一寫出它的種類、寫入者，以及讀取它的每個 stage 或 role 的地方。
沒有任何圖再寫一次這些資訊。

- **Type** —— external input、one-run data 或 record，如 2.2 所定義。
- **Written by** —— 寫入它的每個 stage 或 role。
  external input 沒有寫入者。
  手動修改 external input 的 role 寫在括號裡。
  前一次執行的 record，在括號裡寫出前一次執行的寫入者。
  也說明這次執行怎麼找到這份 record。
- **Made from** —— 只用於 record：寫入者放進 record、或用來產生 record 內容的資料。
  寫入者會讀取這一欄列出的每一份資料。
  只控制寫入者的資料（例如 run checkpoint 的 verdict，或一次儲存拿來核對 key 的 review page）不列在這一欄。
- **Read by** —— 讀取它的每個 stage 或 role。
  讀取一份 record 也寫入它的 stage 兩欄都有：它輪流修改這份 record。

| Data | Type | Written by | Made from | Read by |
|---|---|---|---|---|
| the four files | external input | — | — | Build the page |
| Run checkpoint | external input | — | — | Build the page |
| Review notes | external input | — | — | Build the page |
| request | one-run data | caller | — | Build the page, Show the page, Read the statuses, Save the statuses |
| Review page | record | Build the page | the four files, Review notes, Review statuses | Show the page, Save the statuses |
| Review statuses | record | Save the statuses | request | Build the page, Show the page, Read the statuses |
| outcome | one-run data | Build the page, Show the page, Read the statuses, Save the statuses | — | caller |

app 外部的 role：caller，它提供 request，並讀取 outcome。
caller 是建出頁面的 agent，或 reviewer 用來顯示、讀取與儲存的頁面。

### Data Read/Write Rules

本節寫出表中的資料、表寫不出來的資訊。
對每一份資料，它說出這份資料適用在哪裡，以及寫入者是否整份寫入。
它也說出寫入者寫入之後資料是否保持不變，以及由哪個 stage 或 role 刪除它：

- **external input** 不以任何 stage 為寫入者，讀取它的每個 stage 都只讀不寫。
- **request 與 outcome** 只存在於該次呼叫之中。
  review statuses 保留一次儲存的 request 裡的標記。
  review page 只保留 request 指名的路徑。
  沒有其他項目保留它們，所以沒有項目刪除它們。
- **Review page** —— Build the page 整份寫出它，每次建頁取代上一次。
  建頁之後沒有 stage 改它，app 也不刪除它。
- **Review statuses** —— Save the statuses 整份寫出它們，每次儲存都以頁面送來的那一組取代整組。
  app 不刪除它們。
  Build the page 讀取它們、不寫入它們，所以新的建頁會保留所有標記。

### Order Imposed by the Data

- **Build the page 先於 Show the page、Read the statuses 與 Save the statuses** —— 這些 stage 顯示 review page，或用它來核對 key，而 review page 是建頁寫出的。
  沒有 review page 的 run directory 沒有頁面可顯示，也拒絕儲存。
- **Save the statuses 先於 Read the statuses 與下一次 Build the page** —— 這兩個 stage 交回的，是最後一次儲存的標記。
- 沒有任何 stage 讀取後面 stage 寫入的東西。

### Exception Paths

- **Ending with nothing written** —— 在這些情況下，建頁不寫出頁面：
  - 一個 line reference 指不到它檔案的任何一行。
  - 建頁讀不到一個檔案。
  - run checkpoint 沒有 STE check 的結果。

  這時上一次建頁的 review page 維持原樣，outcome 指出每一個有錯的 line reference，或那個檔案。
  guard 拒絕一次儲存時，那次儲存不寫任何資料，它的 outcome 說明原因。
- **Stopping midway** —— 沒有。
  建頁在最後一次寫出整份 review page。
  儲存先把 review statuses 寫到暫存檔，再把那個檔案放到正確的位置。
  所以建頁與儲存都不會留下不完整的 record。
- **Re-entering midway** —— Build the page 隨時都可以單獨執行，並保留每個沒有改變的 item 的標記。
  reviewer 當時看到的頁面，在 reviewer 重新打開它之前，仍顯示上一次的建頁結果。

## 2.5 Naming and Data Structures

app 如何為它寫出或讀取的資料命名，以及那些資料的結構。

- **Run directory** —— review root 底下直接的一個目錄。
  它的名稱只有字母、數字、`.`、`_` 與 `-`。
  `asd-ste` 把它命名為 `{yymmdd}.{N}`，也就是那次執行的 Run Number，而它的 `step_0.yaml` 以 `source_file` 指名原文。
- **Review page** —— run directory 裡的 `step_6-review.html`，UTF-8 HTML。
- **Review notes** —— run directory 裡的 `step_6-notes.html`，UTF-8 HTML。
- **Review statuses** —— run directory 裡的 `step_6-status.json`，UTF-8 JSON。
- **Run checkpoint** —— run directory 裡的 `step_3.yaml`，以及存在時的 `step_2.yaml`。
- **Line reference** —— `{{en-o:N}}` 指原文、`{{en-d:N}}` 指 STE draft、`{{tw-o:N}}` 指原文的 twin、`{{tw-d:N}}` 指草稿的 twin。
  `N-M` 是範圍，`N,M` 是清單，例如 `{{tw-d:7,9-10}}`。
  在 review notes 裡，`{{` 與 `}}` 只用於 line reference。
  兩者之間的文字不是 line reference 時，建頁就停下。
- **Item key** —— 指稱一個 item 的 12 個小寫十六進位字元。

app 為每一行編號的方式，與編輯器相同。
檔案結尾的換行字元結束最後一行，而不是開始新的一行。
第一行之前的 byte-order mark 不算在那一行裡。
app 只以 item key 把一個 item 對應到它儲存的標記。
所以程式若以不同的方式算出 key，app 一個標記也找不到。

review statuses 的欄位：

| Field | Meaning |
|---|---|
| `version` | record 的格式 |
| `updated` | 最後一次儲存的本地時間 |
| `items` | 每個不是待審的 item 一筆，以 item key 為鍵 |
| `items.{key}.s` | 這個 item 的 review status |
| `items.{key}.text` | 標記當時這個 item 的文字，最多 120 個字元 |

存放代碼標籤的欄位，以及每個欄位可以存放的所有代碼標籤：

| Field | Values |
|---|---|
| `version` | `1` |
| `items.{key}.s` | `v` 審核通過、`?` 待解釋、`x` 不通過 |

app 把 `updated` 寫到秒，格式是 `yyyy-mm-dd HH:MM:SS`。

## 2.6 Config Schemas

app 不讀任何設定檔，所以沒有 schema。
伺服器只讀 `config.yaml` 裡有沒有 `skillGroups`，以找到 workspace root。
設定檔的資料改放在命令列上，作為人或 agent 啟動每支程式的方式的一部分。
這些資料是 workspace root、review root、伺服器的 port 與位址，以及建頁用的路徑。

命令列沒有給某個值時，伺服器使用它找到的 workspace root，以及 review root `checkpoints/asd-ste`。
它也接著使用 port 8790 與位址 127.0.0.1。
建頁這時也使用它找到的 workspace root，並以原文的檔名作為頁面標題。

## 2.7 Derivation Rules

app 如何得到它沒有直接看到的每一個值。

### Item Key

- app 由三個值算出一個 item 的 key：
  它上方的標題、它父項的 key，以及它自己不含底下各 item 的文字。
  三個值中，每一段連續的空白都合成一個空格。
- 兩個 item 的三個值都相同時，以順序區分它們：第一個的計數是 0。
- key 是把這三個值與這個計數接在一起之後，SHA-1 的前 12 個十六進位字元。
- 所以只要 item、它的標題與它的父項都不變，它就保有它的 key 與它的標記。
  其中任何一個改了，它就是新的 item，狀態是待審。

### Where a Column Is

- 每一欄，以及逐行對照的 tab，都顯示它所在的 chapter 與小節。
  也就是這一欄上緣以上的最後一個第一層標題，以及在它之後的最後一個第二層標題。
- 位在第一個標題之上的欄位，不顯示任何標題。

### How Far a Review Is

- 頁面與索引上的計數，計算的是 review page 的 item，而不是 review statuses。
  一個已儲存的標記，若頁面目前沒有它的 item，就不計入任何計數。
- 待審的計數，是頁面上沒有其他標記的 item 數。
- 底下有 item 的 item 沒有狀態方框，任何計數都不包含它。

## 2.8 Presentation Contract

本節說出 app 可以顯示的資料，以及可以看到它的人。
它也說出使用者必須能夠啟動哪些動作。
最後，它說出使用者看到的資料是否與 app 所做的操作一致。

**app 的輸出講清楚的事**

- **行號指向哪一欄。**
  重點裡的行號帶著指向它那一欄的箭頭。
  左欄的箭頭在數字前，右欄的在數字後。
  它的滑鼠提示寫出 tab、欄位與檔案。
  少了箭頭，原文的第 9 行與草稿的第 9 行看起來一樣。
- **一個重點已經顯示過哪些行。**
  reviewer 從同一個 item 打開的每一行都會上色，最後一行的顏色較深。
  這些行保留顏色，直到 reviewer 從另一個 item 打開一行為止。
  否則同一個重點提到的幾行無法互相比較。
- **每種標記的意思，以及要改時用不通過的標記。**
  頁面寫明標記的順序，並給出每種標記的定義。
  審核通過表示接受草稿的現狀，不會保留原文的寫法。
  reviewer 可能同意一個 item 建議的修改，或想要別的寫法、或想沿用原文的寫法。
  這些情況都標成不通過。

  頁面也寫明，核准草稿會以草稿取代整份原文。
  否則 reviewer 可能以為審核通過會保留原文的寫法，而一個核准就會讓沒改過的草稿取代原文。
- **標記有沒有儲存。**
  由 app 提供的頁面，說明每一次儲存，或儲存沒有成功的原因。
  直接以檔案開啟的頁面，說明這個頁面不會儲存任何標記。
- **標題對不上的地方。**
  原文與草稿的標題可能不同，或標題相同但順序不同。
  這時頁面在各欄上方列出這些標題。
  這是必要的，因為這時互相跟著捲動的兩欄，只能依順序配對各節。

**每一種呈現都要回答的問題**

1. *沒有結果時，使用者看到哪些資料？
   app 在哪裡顯示它沒有用到的項目數量？*
   沒有寫出頁面的建頁，會給出每一個有錯的 line reference，reviewer 看到的是上一次建出的頁面。
   沒有任何 review page 的索引，會說明一份都沒有。
   在 item 有標記之前建出的 review page，索引列出它時不帶計數，並附上一句要它重建的說明。
   app 使用所有 item，所以沒有這樣的數量。
2. *使用者能啟動哪些流程？
   使用者不能啟動的流程，原因是什麼？*
   reviewer 可以從一個重點打開一行、選擇另一個 tab，以及讓兩欄互相跟著捲動。
   reviewer 也可以調整上下兩區的大小，以及標記一個 item。
   reviewer 也可以打開索引，並從中打開一份頁面。

   reviewer 不能建出或重建頁面，也不能從頁面啟動或關掉伺服器。
   這是因為 agent 以只有 agent 會寫的 review notes 建頁，並在同一個 step 啟動伺服器。
3. *有人看到每一項擷取在使用者自己的環境中都正確運作了嗎？*
   是，建頁與每一個路由都是，在 macOS 上以 Node 22 與 Python 3.9。
   agent 在桌面版 app 的瀏覽器面板中，看到頁面上的點擊在瀏覽器裡運作。
4. *如果有人也能從這個 app 以外的位置取得這些內容，app 會給出那個位址嗎？*
   the four files 是 reviewer 的檔案。
   頁面在每一欄頂端與每個行號的滑鼠提示中寫出每個檔案的名稱。
   但它不連到這些檔案。
5. *使用者把檢視範圍縮小之後，畫面上的數字與下一個動作的項目相符嗎？*
   使用者不能縮小檢視範圍。
   每個 tab 都顯示完整的檔案，計數也一律包括頁面上的所有 item。
6. *app 對一個動作的項目數量設了什麼上限？
   app 如何拒絕更大的數量，這個動作又是否可能在做完所有項目之前停止？*
   沒有處理多個 item 的 step：一次點擊標記一個 item，每次儲存送出頁面的整組標記。
   app 拒絕超過 1 MiB 的一組，而且沒有一次儲存會留下不完整的 record（2.4）。
7. *app 拒絕使用者的 request 之後，使用者必須做什麼動作？*
   無法儲存的頁面會說明這一點，標記只留在畫面上。
   這時使用者必須從伺服器的連結重新打開頁面。
   一個標記若因為頁面上沒有它的 item 而被 app 拒絕，表示頁面不是最新的。
   這時使用者必須重新打開頁面。
8. *在預設設定下，哪些人可以存取 app？
   存取範圍變大時，誰會知道？*
   只有這台電腦能存取它，因為伺服器監聽 127.0.0.1。
   伺服器啟動時，人可以指定別的位址，而 app 沒有任何部分會說明存取範圍變大了。

## 2.9 HTTP API

caller——頁面、AI agent、script——可以透過 HTTP 呼叫的每一條路由。
它也寫出每次呼叫執行 2.4 的哪些 stage。

caller 只透過這些路由、或 hub 所掛載的 handler 存取 app。
caller 不 import app 的其他模組，也不讀它內部的檔案。

此外，app 還有兩個命令列入口，由 agent 執行：

- **The build** —— 執行 Build the page。
  - **Takes** —— the four files、run checkpoint、review notes、要寫出的 review page 的路徑，有的話再加上 review statuses 的路徑。
    建頁從 workspace root 讀起相對路徑。
    命令有給的話，它也取得 workspace root 與標題。
  - **Answers** —— review page 與它的摘要。
    摘要寫出它的路徑，以及節數與行數。
    它也寫出找到的 line reference，以及各 review status 的 item。
    exit status 是 0。
  - **Refuses** —— 指不到任何一行的 line reference，以 exit status 1 回應，不寫出頁面。
    此外，以 exit status 2 回應：讀不到的檔案，或沒有 STE check 結果的 run checkpoint。
    它也以 exit status 2 拒絕錯誤的參數，或找不到 workspace root 的相對路徑。
- **The server** —— 啟動下面的路由。
  帶 probe 參數時，它只說明有沒有審核伺服器在回應。
  - **Takes** —— workspace root、review root、port 與位址，或全部省略。
    帶 probe 時，它只取得 port。
  - **Answers** —— 伺服器的 process 編號、它的 review root 與它的位址。
    然後它一直執行，直到人或 agent 停止它。
    probe 在有審核伺服器回應時給出 exit status 0，沒有程式回應時給出 1，別的程式回應時給出 2。
  - **Refuses** —— 別的程式正在使用的 port，以 exit status 1 回應。
    此外，以 exit status 2 回應：超出範圍的 port、不認得的參數，或沒有要提供的 workspace root。

路由：

- `GET /` —— 執行 Show the page。
  - **Takes** —— 沒有資料
  - **Answers** —— 索引：每一個有 review page 的 run directory，附上它的 `step_0.yaml` 指名的原文，以及它的 item。
    它也為每一個 run directory 給出各 review status 的 item 數，以及最後一次儲存的時間。
    它也說明如何關掉伺服器。
  - **Refuses** —— 不拒絕任何 request
- `GET /{run directory}/` —— 執行 Show the page。
  - **Takes** —— run directory 的名稱
  - **Answers** —— 上一次建頁寫出的 review page。
    同一個位址少了最後的 `/` 時，它回答一個導向帶 `/` 的位址的 redirect。
  - **Refuses** —— 以 404 回應：不符合 run directory 命名規則的名稱，或沒有 review page 的名稱。
    以 405 回應：其他 method。
- `GET /{run directory}/status` —— 執行 Read the statuses。
  - **Takes** —— run directory 的名稱
  - **Answers** —— review statuses。
    目前還沒有 record，或伺服器讀不到它時，它不給任何狀態，也沒有儲存的時間。
  - **Refuses** —— 與 `GET /{run directory}/` 相同的 request
- `PUT /{run directory}/status` —— 執行 Save the statuses。
  - **Takes** —— 帶 `items` 的 JSON body：頁面上所有不是待審的標記
  - **Answers** —— 儲存了幾個標記、儲存的時間，以及 2.7 的計數
  - **Refuses** —— 由下面的 guard 拒絕：
    - 以 400 回應：不是 JSON 或不含 items 的 body
    - 以 400 回應，什麼都不儲存：不在 review page 上的 key，或不是 review status 的狀態
    - 超過 1 MiB 的 body，以關閉連線回應
    - 以 404 回應：伺服器讀不到的 review page
    - 以 500 回應：伺服器寫不出去的 record
    - 以 405 回應：其他 method。
- `GET /healthz` —— 不執行任何 stage。
  - **Takes** —— 沒有資料
  - **Answers** —— app 在啟動時找到的值
  - **Refuses** —— 不拒絕任何 request：回答不帶任何機密

**Guards**

- **Loopback address** —— 伺服器監聽 127.0.0.1，除非人或 agent 以別的位址啟動它。
  這個 guard 控制所有路由。
- **Run directory name** —— 只由字母、數字、`.`、`_` 與 `-` 組成、後面最多再接一段的名稱。
  其他所有名稱，以及想跑出 review root 的名稱，伺服器都以 404 回應。
  無法解碼的路徑，它以 400 回應。
- **Keys on the page** —— 一次儲存只能指名 review page 持有的 item key。
  只要有一個 key 不同，伺服器就以 400 拒絕整次儲存。
  所以重新建頁之後，儲存無法帶回已改變的 item 的標記。
- **Review statuses** —— 儲存的狀態必須是 `v`、`?` 或 `x`。
  狀態不同時，伺服器以 400 拒絕整次儲存。
- **Body size** —— 儲存的 body 最多 1 MiB。
  body 更大時，伺服器停止接收它，並關閉連線，不給任何回答。
- **Methods** —— 頁面只接受 GET 與 HEAD，review statuses 只接受 GET 與 PUT。
  其他所有 method，伺服器以 405 回應。
- **Line references** —— 建頁拒絕每一個指不到它檔案任何一行的 line reference。
  它也拒絕 `{{` 與 `}}` 之間每一段不是 line reference 的文字。
  這時它不寫出頁面。

## 2.10 Mountable Handler

一個 hub 如何提供這個 app：hub 啟動時，它 require `app.js`，並呼叫 `createApp(options)` 一次。

- `mountedAt` —— app 在其下接收 request 的路徑前綴。
  每一個 request 到達 handler 之前，hub 先從它去掉這個前綴。
- `root` —— review root，與 app 的伺服器取得它的方式相同。

它給出 `(req, res)` handler，或一個給出那個 handler 的 promise。
那個 handler 像 app 自己的 server 一樣，提供 2.9 的路由，guard 也包括在內。
程式載入 `app.js` 時，app 的任何部分都不會啟動。
handler 讀不到 review root 時，它仍然回答，給出一份沒有列出任何 review page 的索引。

## 2.11 Invariants

在每一個 stage、每一條路由都成立、沒有例外的規則：

- **沒有 stage 會改變 external input。**
  app 只讀取 the four files、run checkpoint 與 review notes。
  若頁面能修改它們，reviewer 審的就會是沒有人寫過的草稿。
- **每個 record 只有一個寫入者。**
  只有 Build the page 寫 review page，只有 Save the statuses 寫 review statuses。
  若一份 record 有兩個寫入者，新的建頁可能會刪掉標記，或儲存可能會改變 reviewer 看到的頁面。
- **標記只跟著它自己的 item。**
  改變了的 item 會回到待審。
  否則一個換了寫法的重點，會保留 reviewer 對舊寫法的決定。
- **沒有頁面帶著指不到任何一行的連結。**
  只有每一個 line reference 都指到一行時，建頁才寫出頁面。
  帶著指不到任何一行的連結的頁面，看起來已經完成，其實沒有。
- **app 不從網路取得任何資料。**
  頁面與伺服器不需要來自其他電腦的任何資料。
  電腦沒有網路連線時，頁面也必須能運作。
- **頁面以繁體中文呈現。**
  頁面與索引上的每個標籤、提示與訊息，都以 reviewer 讀的繁體中文寫。
  只有檔名與英文檔的內文是英文。

1.4 的目標，以及承載它們的規則：

| Goal | Carried by |
|---|---|
| One place to compare | 2.2 Review page；2.8，行號指向哪一欄 |
| Each column on its own | 2.7 Where a Column Is；2.8，標題對不上的地方 |
| A mark per point that lasts | 2.7 Item Key；標記只跟著它自己的 item 這一條 invariant |
| Unambiguous marks | 2.1 Review status；2.8，每種標記的意思 |
| Every review at a glance | 2.9 `GET /`；2.7 How Far a Review Is |
| Nothing installed, nothing exposed | 2.9 Loopback address；app 不從網路取得任何資料這一條 invariant |
| 可從 hub 開啟，也能獨自執行 | 2.10 Mountable Handler |

# 3. Design — "How is the system structured?"

本章寫出讓 app 遵守第 2 章的設計。
它寫出 container 與 component，以及每個 component 如何完成它的工作。
它也寫出檔案的位置，以及每項 capability 呈現給使用者的形式。

## 3.1 Containers

app 的執行環境與資料檔，以及使用它們的人與程式：`c4/workspace.dsl` 的 view `Containers`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Container View: ReviewPage"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>Reviewer</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>The person who opens a review<br />page and marks its items.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Caller</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The agent that builds a<br />review page and starts the<br />server.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>The four files</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The source file, the STE<br />draft and their two TW twins,<br />which a build sets side by<br />side.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>Run checkpoint</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The step files of the draft's<br />run, with the STE check's<br />verdict.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff
    5("<div style='font-weight: bold'>Review notes</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The points the reviewer is<br />asked to judge, as an HTML<br />fragment.</div>")
    style 5 fill:#999999,stroke:#6b6b6b,color:#ffffff
    6("<div style='font-weight: bold'>Workspace root</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The config.yaml with<br />skillGroups that marks the<br />root of the workspace.</div>")
    style 6 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 7 ["ReviewPage"]
      style 7 fill:#ffffff,stroke:#0b4884,color:#0b4884

      10("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>The server that lists the<br />review pages, serves them and<br />keeps their statuses.</div>")
      style 10 fill:#438dd5,stroke:#2e6295,color:#ffffff
      12("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML and JavaScript in a browser]</div><div style='font-size: 80%; margin-top:10px'>A review page in the browser,<br />with the script that marks<br />its items.</div>")
      style 12 fill:#438dd5,stroke:#2e6295,color:#ffffff
      13[("<div style='font-weight: bold'>Review page</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML file]</div><div style='font-size: 80%; margin-top:10px'>The page one build writes<br />into the run directory.</div>")]
      style 13 fill:#438dd5,stroke:#2e6295,color:#ffffff
      14[("<div style='font-weight: bold'>Review statuses</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The mark of each item that is<br />not pending, with the time of<br />the last save.</div>")]
      style 14 fill:#438dd5,stroke:#2e6295,color:#ffffff
      8("<div style='font-weight: bold'>Python scripts</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python]</div><div style='font-size: 80%; margin-top:10px'>The script that builds the<br />review page.</div>")
      style 8 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    2-. "<div>Runs it to build a review<br />page</div><div style='font-size: 70%'>[Command line]</div>" .->8
    2-. "<div>Starts it, or asks whether it<br />is up</div><div style='font-size: 70%'>[Command line]</div>" .->10
    8-. "<div>Reads the four files</div><div style='font-size: 70%'>[File read]</div>" .->3
    8-. "<div>Reads the STE check's verdict</div><div style='font-size: 70%'>[File read]</div>" .->4
    8-. "<div>Reads the review notes</div><div style='font-size: 70%'>[File read]</div>" .->5
    8-. "<div>Finds the workspace root</div><div style='font-size: 70%'>[File read]</div>" .->6
    8-. "<div>Reads the marks saved last</div><div style='font-size: 70%'>[File read]</div>" .->14
    8-. "<div>Writes the review page</div><div style='font-size: 70%'>[File write]</div>" .->13
    1-. "<div>Opens a review page and marks<br />its items</div><div style='font-size: 70%'></div>" .->12
    12-. "<div>Asks for the index, a page<br />and its statuses, and sends<br />the marks</div><div style='font-size: 70%'>[HTTP]</div>" .->10
    10-. "<div>Reads the page to serve and<br />its item keys</div><div style='font-size: 70%'>[File read]</div>" .->13
    10-. "<div>Reads and writes the review<br />statuses</div><div style='font-size: 70%'>[File read and write]</div>" .->14
    10-. "<div>Finds the review root</div><div style='font-size: 70%'>[File read]</div>" .->6

  end
```

## 3.2 Components

每個有 component 的 container 的 component。
沒有 component 的 container 在這裡沒有 view，例如資料檔。

### Python scripts

view `Components-python`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: ReviewPage - Python scripts"]
    style diagram fill:#ffffff,stroke:#ffffff

    2("<div style='font-weight: bold'>Caller</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The agent that builds a<br />review page and starts the<br />server.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>The four files</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The source file, the STE<br />draft and their two TW twins,<br />which a build sets side by<br />side.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>Run checkpoint</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The step files of the draft's<br />run, with the STE check's<br />verdict.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff
    5("<div style='font-weight: bold'>Review notes</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The points the reviewer is<br />asked to judge, as an HTML<br />fragment.</div>")
    style 5 fill:#999999,stroke:#6b6b6b,color:#ffffff
    6("<div style='font-weight: bold'>Workspace root</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The config.yaml with<br />skillGroups that marks the<br />root of the workspace.</div>")
    style 6 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 7 ["ReviewPage"]
      style 7 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 8 ["Python scripts"]
        style 8 fill:#ffffff,stroke:#2e6295,color:#2e6295

        9("<div style='font-weight: bold'>Review Builder</div><div style='font-size: 70%; margin-top: 0px'>[Component: Python]</div><div style='font-size: 80%; margin-top:10px'>Builds one self-contained<br />review page from the four<br />files, the checkpoint, the<br />notes and the saved statuses.</div>")
        style 9 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      13[("<div style='font-weight: bold'>Review page</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML file]</div><div style='font-size: 80%; margin-top:10px'>The page one build writes<br />into the run directory.</div>")]
      style 13 fill:#438dd5,stroke:#2e6295,color:#ffffff
      14[("<div style='font-weight: bold'>Review statuses</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The mark of each item that is<br />not pending, with the time of<br />the last save.</div>")]
      style 14 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    2-. "<div>Runs it to build a review<br />page</div><div style='font-size: 70%'>[Command line]</div>" .->9
    9-. "<div>Reads the four files</div><div style='font-size: 70%'>[File read]</div>" .->3
    9-. "<div>Reads the STE check's verdict</div><div style='font-size: 70%'>[File read]</div>" .->4
    9-. "<div>Reads the review notes</div><div style='font-size: 70%'>[File read]</div>" .->5
    9-. "<div>Finds the workspace root</div><div style='font-size: 70%'>[File read]</div>" .->6
    9-. "<div>Reads the marks saved last</div><div style='font-size: 70%'>[File read]</div>" .->14
    9-. "<div>Writes the review page</div><div style='font-size: 70%'>[File write]</div>" .->13

  end
```

### Node server

view `Components-node`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: ReviewPage - Node server"]
    style diagram fill:#ffffff,stroke:#ffffff

    2("<div style='font-weight: bold'>Caller</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The agent that builds a<br />review page and starts the<br />server.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    6("<div style='font-weight: bold'>Workspace root</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The config.yaml with<br />skillGroups that marks the<br />root of the workspace.</div>")
    style 6 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 7 ["ReviewPage"]
      style 7 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 10 ["Node server"]
        style 10 fill:#ffffff,stroke:#2e6295,color:#2e6295

        11("<div style='font-weight: bold'>Review Server</div><div style='font-size: 70%; margin-top: 0px'>[Component: JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Serves the review pages of<br />one review root, lists them,<br />and keeps each page's review<br />statuses.</div>")
        style 11 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      12("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML and JavaScript in a browser]</div><div style='font-size: 80%; margin-top:10px'>A review page in the browser,<br />with the script that marks<br />its items.</div>")
      style 12 fill:#438dd5,stroke:#2e6295,color:#ffffff
      13[("<div style='font-weight: bold'>Review page</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML file]</div><div style='font-size: 80%; margin-top:10px'>The page one build writes<br />into the run directory.</div>")]
      style 13 fill:#438dd5,stroke:#2e6295,color:#ffffff
      14[("<div style='font-weight: bold'>Review statuses</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The mark of each item that is<br />not pending, with the time of<br />the last save.</div>")]
      style 14 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    2-. "<div>Starts it, or asks whether it<br />is up</div><div style='font-size: 70%'>[Command line]</div>" .->11
    12-. "<div>Asks for the index, a page<br />and its statuses, and sends<br />the marks</div><div style='font-size: 70%'>[HTTP]</div>" .->11
    11-. "<div>Reads the page to serve and<br />its item keys</div><div style='font-size: 70%'>[File read]</div>" .->13
    11-. "<div>Reads and writes the review<br />statuses</div><div style='font-size: 70%'>[File read and write]</div>" .->14
    11-. "<div>Finds the review root</div><div style='font-size: 70%'>[File read]</div>" .->6

  end
```

## 3.3 Core Component Responsibilities

每個 component 一條，寫出它的檔案、它執行 2.4 的哪些 stage、它唯一的工作與它的邊界。
跨越邊界的一次修改，就是對兩個 component 的修改。
2.4 的每一個 stage 都由其中一個 component 執行。
若沒有任何 component 執行某個 stage，就沒有人為那項活動寫程式碼。

- **Review Builder**，檔案 `make_review.py` —— 執行 2.4 的 Build the page，畫在 3.2 的 view `Components-python` 中。
  它唯一的工作：它建出一份自成一體的 review page。
  它以 the four files、run checkpoint、review notes 與 review statuses 建出這份頁面。
  它的邊界：它寫出頁面，不提供頁面。
  若一項修改讓它去讀伺服器，或讓頁面去讀 the four files，頁面就會有兩個寫入者。
  - 它也把 Page Script 寫進每一份 review page。
    Page Script 操作頁面（tab、欄位、行號連結與標記），讀取 statuses，並把 reviewer 的標記送給提供這個頁面的伺服器。
    Page Script 選出下一個標記，並送出整組。
    檢查標記是否正確的是伺服器，不是 Page Script。
- **Review Server**，檔案 `review_server.js` —— 執行 2.4 的 Show the page、Read the statuses 與 Save the statuses。
  它畫在 3.2 的 view `Components-node` 中。
  它唯一的工作：提供一個 review root 底下的 review page、列出它們，並保存每一份頁面的 review statuses。
  它的邊界：它不建出頁面，也不修改頁面。
  若一項修改讓它改寫頁面，它就成了 review page 的第二個寫入者。

它們如何互動：Review Builder 與 Review Server 不互相呼叫。
兩者之間傳遞兩樣東西。
第一樣是 review page：Review Builder 寫出它，伺服器提供它，並從中讀出 item key。
第二樣是 review statuses：伺服器寫出它們，Review Builder 在下一次建頁時讀取。
Page Script 只透過 2.9 的路由存取伺服器，用的是相對於頁面的位址。
唯一的例外是 `/healthz`。

**Python 建頁，Node 提供頁面並保存標記。**

Review Builder 做頁面的所有決定：它的版面、它的 item key，以及哪些 line reference 正確。
Review Server 只選出要保存的標記。
它從頁面讀出 item key，並以這些 key 與四種 review status 檢查每一個標記。
兩個 component 都不啟動對方：agent 執行建頁，並為所有 review page 啟動一次伺服器。

## 3.4 Execution Flow

3.3 的每一個 component 在運行時如何完成工作。
依序寫出它的 step，用程式碼給它們的名稱。
也寫出每一個分支、每一次重試與平行處理。
也寫出程式碼自己選擇、而非資料造成的每一個順序。
使用者能啟動的每一個流程，它的呼叫順序是 `c4/workspace.dsl` 的一個 dynamic view。
本節引用第 2 章的規則，不重述它們。

| Flow the user can start | Dynamic view |
|---|---|
| 打開一個重點指出的行 | — |
| 選擇三種檢視之一 | — |
| 讓兩欄互相跟著捲動 | — |
| 調整 notes 與檔案兩區的大小 | — |
| 標記一個 item | `Dynamic-reviewServer-status` |
| 看到所有 review page 並打開其中一份 | `Dynamic-reviewServer-index` |

### Review Builder

1. `main` 從 `workspace_root` 找到的 workspace root 讀起每一個相對路徑。
   它確認 the four files 每一個都是檔案，並以 `read_lines` 讀入。
2. 它以 PyYAML 載入 run checkpoint：`--checkpoint` 指名的 run directory 裡的 `step_3.yaml` 與 `step_2.yaml`。
   沒有 `step_3.yaml` 時它停下（2.9）。
3. 它以 `pane` 建出 English tab 與中文 tab。
   `pane` 在第一層標題處以 `sections` 切開每個檔案，以 `render` 呈現每一行，並把每個 fenced block 摺起來。
   它以 `line_pane` 建出逐行對照的 tab，它不把 twin 裡指回英文檔的那幾行拿來配對。
   這幾行由 `pairing_block` 找出。
4. 它以 `facts` 列出 run checkpoint 與草稿給出的資料。
5. `check_refs` 以各 tab 顯示的行，檢查這份清單與 review notes 裡的每一個 line reference。
   只要有一個 line reference 有錯，建頁就在寫出任何檔案之前以 exit status 1 停下。
6. `item_keys` 以 parser `_Items` 算出每個 item 的 key（2.7）。
   parser 沒看到所有清單項目時，沒有 item 會得到狀態方框，建頁也給出警告。
7. `read_statuses` 取出 `--status` 中屬於這份頁面的 key 的標記。
8. `add_status_boxes` 在底下沒有 item 的每個 item 前加上狀態方框，`link_refs` 把每個 line reference 轉成連結。
   接著建頁把頁面與它的樣式和 Page Script 組在一起，一次寫出。

**它寫出的 Page Script**，在瀏覽器裡打開頁面時：

1. `show` 切換 tab。
   跟著捲動的開關打開時，`follow` 把另一欄捲到同一節的同一處。
2. reviewer 點一個行號連結時，`mark` 標出那一行，展開含有那一行的摺疊區塊，並捲過去。
   另一個 item 裡的連結，會清掉上一個 item 的標示。
3. reviewer 拖曳分隔線，或在它上面按方向鍵時，上下兩區會改變大小。
   `where` 寫出每一欄所在的 chapter。
4. 狀態的部分先顯示建頁時的標記。
   接著 `load` 向伺服器取得 review statuses。
   只有在它們有儲存的時間時，它才用它們，而不用建頁時的標記。
   人可能直接以檔案打開頁面，或伺服器可能不再回應。
   這時頁面保留建頁時的標記，並說明它不會儲存任何標記。
5. 點一個狀態方框，它就換到下一個標記；頁面由伺服器提供時，`save` 送出整組標記。

### Review Server

1. `main` 以 `parseArgs` 讀取參數。
   `parseArgs` 從 `workspaceRoot` 以 `isWorkspaceConfig` 找到的 workspace root 讀出 review root。
   帶 probe 時，`probe` 向 `/healthz` 送出 request，然後停下。
2. 否則伺服器開始監聽。
   別的程式正在使用 port 時，伺服器以 exit status 1 停下。
3. `handler` 解碼路徑。
   它以 `indexPage` 回答 `/`，後者以 `sourceOf` 指名每一個 run directory 的原文；它也直接回答 `/healthz`。
   在做其他任何事之前，它先檢查 run directory 的名稱與它的 review page。
4. `saveStatus` 處理儲存。
   `readBody` 最多讀 1 MiB，`pageKeys` 從 review page 讀出 item key。
   接著 `saveStatus` 檢查每一個標記，把 record 寫到暫存檔，再把那個檔案改成正確的名稱。

## 3.5 Directory Structure

app 的檔案在檔案系統中的位置，以及把它們分層的規則。
app 的兩支程式放在 `asd-ste` skill 裡。
它們寫出的檔案放在 review root 底下的各個 run directory，git 不記錄這些檔案。

- `skill-groups/common/skills/asd-ste/scripts/make_review.py` —— Review Builder。
- `skill-groups/common/skills/asd-ste/scripts/review_server.js` —— Review Server。
- `checkpoints/asd-ste/{run directory}/step_6-review.html` —— review page。
- `checkpoints/asd-ste/{run directory}/step_6-status.json` —— review statuses。
- `checkpoints/asd-ste/{run directory}/step_6-notes.html`、`step_2.yaml` 與 `step_3.yaml` —— review notes 與 run checkpoint，由 `asd-ste` 寫出。
- `checkpoints/asd-ste/{run directory}/step_0.yaml` —— 那次執行的原文，索引會指名它。

**什麼可以搬動，搬動的代價是什麼。**
兩支程式可以一起搬，也可以分開搬，因為兩者都不寫出對方的路徑。
而且建頁讀寫的每一個路徑都以參數取得，相對路徑則從 workspace root 讀起。
伺服器從 workspace root 讀出 review root，而不是從它自己檔案所在的目錄。
所以伺服器的檔案可以放在另一個 workspace 從原處讀取的 skill group 裡。
人在不屬於任何 workspace 的目錄裡啟動伺服器時，伺服器找不到 workspace root，就會停下。

## 3.6 Presentation Form

本節寫出 2.8 裡的每一條「使用者必須能夠……」，以及提供它的 component。
它也寫出它呈現給人的形式（控制項、頁面或捷徑），以及有幾個。
它也寫出使用者用來認得它的名稱。

| Capability | Component | Form | Name the user sees |
|---|---|---|---|
| 打開一個重點指出的行 | Review Builder | 重點裡每一行、每個範圍或清單中的每一項各一個連結 | `◄ 9`、`10 ►` |
| 選擇三種檢視之一 | Review Builder | tab 列上的三個按鈕 | **English**、**中文**、**草稿英中逐行** |
| 讓兩欄互相跟著捲動 | Review Builder | tab 列右端的一個切換按鈕，一開始是關的，在逐行對照的 tab 上不能用 | **同步捲動** |
| 調整 notes 與檔案兩區的大小 | Review Builder | 一條分隔線，reviewer 可以拖曳它，或用方向鍵移動它 | — |
| 標記一個 item | Review Builder | 底下沒有 item 的每個 item 開頭的一個方框，每點一下就換到下一個標記 | `[ ]`、`[v]`、`[?]`、`[x]` |
| 看到所有 review page 並打開其中一份 | Review Server | 一個頁面，每份 review page 一列、一個連結 | **asd-ste 審核** |

2.8 中有些規則只說明 app 可以顯示哪些資料。
這些規則是關於：

- 行號的箭頭與滑鼠提示
- 一個重點各行的標示
- 每種標記的定義
- 標記的儲存
- 對不上的標題。

它們不提供任何 capability，所以在這裡沒有列。

標記的計數與 notes 上方的提示也沒有列。
它們向 reviewer 說明頁面上的資料，拿掉它們，reviewer 仍保有所有 capability。
reviewer 點摺疊區塊的摘要就能展開它，和所有瀏覽器一樣。
它只是顯示更多資料，不是一項 capability。

# 4. Coding — "How should the code be written?"

本章讓程式碼維持高品質，並讓 app 在每一個平台上都一樣運作。
它寫出這些項目：

- 程式碼遵守的規則
- 程式碼可以使用的工具
- 程式碼如何保持安全
- 以前發生過的問題
- 人如何證明 app 遵守每一條規則
- 仍然存在的問題。

## 4.1 Key Development Guidelines

- **`server.js` 把 `listen` 放在 `require.main === module` 的判斷之後，`app.js` 匯出 `createApp(options)`。**
  否則 2.10 的 hub 載入 app 時，app 會在 hub 的 server 旁邊另外啟動第二個 server。
- **頁面發出的每一個位址都相對於頁面：`./api/x`，絕不是 `/api/x`。**
  否則 hub 在 2.10 的前綴之下提供這個 app 時，會出問題。
  頁面會向 hub 的根目錄送出 request，而不是向這個 app。
- **一份頁面包含它所有的部分。**
  review page 包含它的樣式、它的 script，以及建頁時的標記。
  所以人直接以檔案打開它時，它也能運作，不需要伺服器與網路（2.11）。
- **只有一支程式算出 item key。**
  只有 Review Builder 算出 key，伺服器從頁面讀出它們，不再算一次。
  若兩支程式各自算出 key，兩個結果可能變得不同，app 就一個標記也找不到（2.5）。
- **執行時不提示輸入。**
  兩支程式以參數取得所有資料，並顯示它們做了哪些動作。
  執行它們的 agent 讀取這些輸出。

## 4.2 Implementation Guidelines and Tools

- Node 22 以上，Python 3.9 以上。
- **Node 與 Python 只用標準函式庫。**
  不 `npm install`、不 `pip install`、不用 CDN，也不用頁面打開時才下載的字型。
  app 必須能在一台沒有安裝任何套件的電腦上執行。
- Review Builder 還需要 PyYAML 來讀取 run checkpoint，workspace 的虛擬環境裡有它。
- Review Builder 使用 type hint，Review Server 是 strict mode 的 JavaScript，不用任何函式庫。
- app 寫出的所有檔案都是 UTF-8，以 LF 換行。

## 4.3 Safety and Robustness

- **命令列上不放任何機密。**
  其他每一個行程都能讀到行程清單，所以密碼只經由 `stdin` 送到 Python。
- **每一個抵達頁面的值都要經過跳脫，兩種引號都包括在內。**
  否則來自 request 或檔案的值，會在頁面上被當成 markup 執行。
  Review Builder 跳脫 the four files 的每一行與每一個標題。
  review notes 是 agent 自己的 HTML，Review Builder 照原樣使用它們。
- **伺服器在寫入任何資料之前，先檢查整次儲存。**
  只要有一個 key 或一個狀態有錯，伺服器就拒絕這次儲存。
  所以 record 不會一部分是儲存前的、一部分是儲存後的。
- **伺服器先把 review statuses 寫到暫存檔，再把那個檔案改成正確的名稱。**
  伺服器在寫入途中停止時，上一份 record 仍然完整。

## 4.4 Platform Traps

只收錄產生過「有人以為正確、實際上卻不正確」結果的問題：

- **本機頁面無法在桌面版 app 的瀏覽器面板裡保存資料。**
  瀏覽器面板把本機 HTML 檔以 `data:` 位址載入，瀏覽器在那裡不保存任何資料。
  所以每次頁面載入時，它保存在瀏覽器裡的標記都不在了。
  因此標記改由伺服器保存，並寫進檔案。
- **一個在自己檔案上層找到 workspace 的伺服器，提供了另一個 workspace 的各次執行。**
  2026-11-09，有人從 InvestForge 的根目錄啟動伺服器，而 InvestForge 從 SkillsGestalt 讀取這個 skill group。
  那個伺服器把 SkillsGestalt 的 `checkpoints/asd-ste` 當成它的 review root。
  所以伺服器從目前的目錄找 workspace root（2.1）。

## 4.5 Verification Obligations

本文件寫出的每一條規則、人如何證明這條規則正確，以及由誰證明。
3.3 的每一個 component 都至少在一列中。
這是必要的，因為沒有任何一列證明的 component，沒有人能證明它正確運作。
要證明一條規則正確，人必須看到 app 做出這條規則所說的操作。
只讀過必須做出這個操作的程式碼是不夠的。

| Claim | Rule | Proven by | Performed by |
|---|---|---|---|
| Review Builder 在每一個 line reference 都指到一行時，寫出頁面與它的摘要 | 2.9 the build | 四個 15 行的測試檔與三個 item：exit 0，每個檔案 3 節，4 個 line reference，3 個 item 待審 | agent，2026-11-01 |
| Review Builder 在 line reference 指不到任何一行時，不寫出頁面 | 2.11；2.9 Line references | 15 行的草稿裡的 `{{en-d:99}}`：exit 1，一行 `[FAIL]`，沒有頁面 | agent，2026-11-01 |
| Review Builder 拒絕不存在的檔案，以及沒有 STE check 結果的 run checkpoint | 2.9 the build | 不存在的草稿，以及沒有 `step_3` 的 run checkpoint：各自 exit 2 | agent，2026-11-01 |
| Review Builder 從 run directory 的 step file 讀取 run checkpoint | 2.5 Run checkpoint | 有 `step_3.yaml`、沒有 `step_2.yaml` 的 run directory：exit 0，頁面寫出 | agent，2026-11-06 |
| Review Builder 從 workspace root 讀起相對路徑 | 2.9 the build；2.1 Workspace root | 從測試 workspace 底下的目錄建頁，每個路徑都相對於它的根目錄：exit 0，頁面寫在 run directory 裡，建頁所在的目錄沒有任何檔案。在不屬於任何 workspace 的目錄裡：exit 2。所有路徑都是絕對路徑：exit 0 | agent，2026-11-09 |
| 新的建頁保留沒有改變的 item 的標記，而且只保留那些標記 | 2.7 Item Key；2.11 | 帶一個已知 key 與一個未知 key 的 `--status`：一個審核通過，兩個待審。一個 item 換了寫法：只有它的 key 改變 | agent，2026-11-01 |
| 行號帶著它們的箭頭 | 2.8 | 測試頁面：原文是 `◄ 3`，兩份草稿是 `3 ►` 與 `7 ►` | agent，2026-11-01 |
| Review Server 列出每一份 review page 與它的計數，並標出在標記之前建出的那一份 | 2.9 `GET /`；2.7 How Far a Review Is | 一個有兩個 run directory 的 review root，其中一份頁面沒有狀態方框：計數，以及要它重建的說明 | agent，2026-11-01 |
| Review Server 在 workspace root 底下找到它的 review root，並在索引上指名每一個 run directory 的原文 | 2.1 Workspace root；3.5；2.9 `GET /` | 在測試 workspace 底下、在沒有 `skillGroups` 的 `config.yaml` 旁邊，以及從 InvestForge 的根目錄啟動的伺服器：`/healthz` 給出那個 workspace 根目錄底下的 `checkpoints/asd-ste`。在不屬於任何 workspace 的目錄裡啟動的伺服器，以 exit 2 停下。`/` 列出兩次執行與它們的 `source_file` | agent，2026-11-09 |
| Review Server 提供頁面，對少了最後 `/` 的位址給出 redirect，並拒絕其他 request | 2.9 Guards | 200；301；POST 405；DELETE 405；沒有頁面的目錄 404；別的一段 404；`..%2f..%2fetc` 404；伺服器無法解碼的路徑 400 | agent，2026-11-01 |
| Review Server 整組儲存正確的標記，並拒絕錯誤的標記，什麼都不儲存 | 2.9 `PUT`；4.3 | 儲存一個 `?` 並讀回。一個未知的 key、狀態 `y`、不是 JSON 的 body，以及沒有 items 的 body：各自 400 | agent，2026-11-01 |
| Review Server 在 body 超過 1 MiB 時關閉連線 | 2.9 Body size | 1.1 MB 的 body：連線關閉，沒有回答 | agent，2026-11-01 |
| probe，以及別的程式正在使用的 port | 2.9 the server | 沒有程式：exit 1。審核伺服器：exit 0。別的程式：exit 2。同一個 port 上的第二個伺服器：exit 1。port 70000：exit 2 | agent，2026-11-01 |
| Page Script 切換 tab、讓各欄互相跟著捲動、標出一個重點的各行，並顯示每一欄所在的 chapter | 2.7 Where a Column Is；2.8 | 一個測試頁面與 RSDC-Standard 的頁面，在瀏覽器裡，1280×800 與 700 像素寬 | agent，2026-10-13（[[Task 40]] items 1, 5, 7） |
| Page Script 依順序把一個標記換過四種標記、每次點擊都儲存，並在頁面重新打開後保留標記 | 2.1 Review status；2.4 Save the statuses | 瀏覽器裡由 Review Server 提供的測試頁面：`[v]`、`[?]`、`[x]`、`[ ]`，每一個都在 record 裡 | agent，2026-10-13（[[Task 40]] items 3, 8） |
| 以前一次執行的 statuses 建出的頁面，在它的 run directory 還沒有 statuses 時保留它們，第一次儲存就把它們寫進那裡 | 2.4 Read the statuses | 以前一個 run directory 的 `--status` 建出的頁面，伺服器為一個沒有 record 的 run directory 提供它，在瀏覽器面板裡：頁面顯示前一次的 `[v]`，點一下就把兩個標記存進它自己的 record | agent，2026-11-06 |
| 直接以檔案打開的頁面，顯示建頁時的標記，並說明它不會儲存任何標記 | 2.8 | 直接以檔案打開的測試頁面，以及由沒有狀態路由的靜態伺服器提供的測試頁面 | agent，2026-10-18（[[Task 40]] item 9） |
| 頁面說明 reviewer 同意一項修改時，要給不通過的標記 | 2.8 | 由 Review Server 提供的一個寫規則的測試檔的頁面，以及由靜態伺服器提供的同一頁 | agent，2026-10-18（[[Task 40]] item 9） |
| hub 可以掛載這個 app | 2.10 | — | *not verified*：沒有 `app.js` |

**標為 not verified 的列**，是人或 agent 必須撰寫的檢查。
有了 `app.js` 之後，hub 那一列就會成為一項測試。
這項測試 require `app.js`，並以一個前綴與一個測試用的 review root 呼叫 `createApp`。
接著它向前綴之下 2.9 的每一條路由送出 request。
日期在 2026-11-01 之前的各列，是有人在瀏覽器裡看到的。
一支操作瀏覽器的 script 可以再做一次這些檢查。

## 4.6 Defects

app 做了第 2 章說它不該做之操作的每一處。
每一處都寫出有人看到它的位置，以及它造成的問題：

- **沒有 hub 能掛載的 handler。**
  沒有 `app.js`，而且 `review_server.js` 在被程式載入時就呼叫 `listen`。
  所以 hub 無法提供 review page（2.10），app 也不符合「可從 hub 開啟，也能獨自執行」這個目標。
- **有兩個位址是絕對位址。**
  Page Script 向 `/healthz` 送出 request，索引則以 `/{run directory}/` 連到每一份頁面。
  hub 在它的前綴之下提供這個 app 時，這兩個位址會連到 hub 的根目錄，而不是這個 app（4.1）。
- **同一個頁面打開第二份時，會抹掉第一份的標記。**
  每次儲存都以一份頁面的那一組取代整組。
  agent 在 2026-11-01 看到這個問題：儲存一個標記，接著儲存另一個標記，結果只留下第二個標記。
  reviewer 可能在兩個分頁裡標記，或在另一次儲存之前就打開的頁面裡標記。
  這時一次儲存會刪掉一些標記，而且沒有任何跡象顯示這一點。
- **超過 1 MiB 的 body 得不到回答。**
  伺服器關閉連線，而不是以 400 回答，agent 在 2026-11-01 看到這個情形。
  這時頁面只說伺服器沒有回答。
- **probe 不說明審核伺服器提供的是哪一個 workspace。**
  這個 port 上的一個伺服器，提供它啟動時所在 workspace 的 review root（2.1）。
  probe 對每一個審核伺服器都給出 exit 0（2.9）。
  2026-11-09，從 SkillsGestalt 執行的 probe，對一個從 InvestForge 根目錄啟動的伺服器給出 exit 0。
  連到那個伺服器的連結，會連到另一個 workspace 的各次執行。
  probe 顯示伺服器取得的 review root，這就能看出這個問題。
- **人可以指定另一個監聽位址，而 app 沒有任何部分會說明這一點。**
  伺服器接受它取得的每一個位址，但伺服器的說明寫的是它只使用 loopback 位址。
  若它以別的位址啟動，它會把每一份 review page 提供給網路，不給任何警告（2.8，問題 8）。
