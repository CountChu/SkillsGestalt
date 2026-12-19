# {APP} - RSDC

> Version: 261121
> [[RSDC-Standard]]  `2026-11-28`  `ff9f1b920853`
> [[data-types]]  `2026-12-13`  `3745c7e1c995`
> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-26`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：child process、header note、kernel、model、package、password、secret、stdin、stdout、subsection、technical word、timeout。

> **這是 template，不是一份文件。**
> 每一個 `{PLACEHOLDER}` 都以 app 自己的原始碼與它執行的結果填寫。
> 一份填好的文件若還留著 placeholder，就有一部分沒有人、也沒有 agent 寫。

> 有些區塊只示範一個 stage、一種資料、一條路由或一個 component。
> app 有幾個這一類的項目，就為每一個寫一個這樣的區塊。
> 標為 **Optional** 的節，若 app 沒有可寫的內容，就保留它的標題。
> 標題下只寫一行 `The app has none.`，twin 寫成「app 沒有這一項。」。
> 因此之後各節的編號不變。

> `RSDC-App-tmp-tw.md` 是這個檔案的 twin，逐行對應。
> RSDC 從這個檔案取得的每一個句子，twin 都提供它在 RSDC twin 中的寫法。
> 形狀只取自這個檔案。

> 填好的文件在檔頭引用區、緊接在 `> [[data-types]]` 之下、兩個 STE 連結之上，連到這個檔案：`> [[RSDC-App-tmp]]`。
> `depends_on.py` 在那個連結之後記下這個檔案的指紋。
> 文件的 twin 靠這一行找到這些句子的寫法。
> 這個檔案日後的每一次修改，也靠這一行看得出來。

> 這個形狀所遵循的標準是 `{skillGroups.common}/references/RSDC-Standard.md`，**版本** 261121。
> 這是這個形狀最後一次與它對齊的版本。
> 上面每一個連到標準的連結之後，檔頭引用區記下這個形狀所對齊的內容指紋。
> 這個 template 不重述標準的規則。
> 它的 2.3 是標準的 System Context，即 C4 模型的 view `SystemContext`。
> 它的 2.4 是標準的 Dataflow，即一張讀寫表。

> 每一張圖都是 `c4/workspace.dsl` 的一個 view，也就是本文件旁邊的 C4 模型。
> 照 `structurizr export -w c4/workspace.dsl -f mermaid` 寫出的樣子嵌入每一個 view，不要修改它。
> 若有人手動畫出或修改一張圖，這張圖就是 C4 model 的第二份副本。
> 這樣這張圖會變得和程式碼不一樣。

> 如標準所說，本文件以 STE 寫成。
> 保留檔頭引用區的兩個連結：連到 STE 規格的連結，以及連到本 repository 的 STE 規則的連結。
> 也保留 STE 的 header note。
> 在 `Technical words:` 那一行，寫出文件用到的每一個 technical word。

> 文件寫好之後，刪掉從「這是 template，不是一份文件。」那一行到這一行的各個區塊。
> 也刪掉其他每一個以 `>` 開頭的行。
> 也刪掉 `> Version:` 那一行。
> 不要刪掉檔頭引用區的連結，也不要刪掉 STE 的 header note。

- **App**: {APP} —— {THE_APP_IN_PLAIN_WORDS}
- **Started with**: `node server.js`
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

- **{THE_USER}** —— {WHO_USES_THE_APP_HOW_OFTEN_AND_WHAT_THEY_NEED}
- **Caller** —— 替 {THE_USER} 呼叫這個 app 的每一支程式或每一個頁面：使用者操作的頁面、AI agent，或一支 script。

## 1.2 Core Vision

{WHAT_THE_APP_ACHIEVES_AND_WHY_IT_MATTERS}

## 1.3 Current Pain Points

{HOW_IT_IS_DONE_TODAY_AND_WHAT_THE_APP_TAKES_OVER_FROM_IT}
{WHAT_OF_IT_IS_DELIBERATELY_NOT_CARRIED_OVER}

> 下面的每一條都寫成使用者遇到的問題。
> 不要寫成「缺少某某功能」，因為缺少的功能在問題之前就先給了解法。

- **{AN_OBSTACLE_IN_THE_CURRENT_PROCESS}**
  {THE_INEFFICIENCY_OR_MUDDLED_LOGIC_IT_CAUSES}

## 1.4 System Goals

> 每個目標的名稱要短，並且和其他目標的名稱不同。
> 目標表依名稱引用每一個目標。

- **{GOAL}** —— {A_PROPERTY_THE_APP_MUST_HAVE_THAT_SOMEONE_ELSE_COULD_CHECK}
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

> 每個名詞只定義一次。
> 若別的節又定義一次某個 term，這個 term 就有第二份定義，兩份定義終將變得不同。
>
> 定義裡不用任何資料的名稱。
> 本節之後的 Artifact Types 一節定義資料。

- **Caller** —— 1.1 所說的 caller，擔任本章給它的 role。
  它是呼叫 app 路由的程式或頁面。
- **Hub** —— 1.4 所說的 hub，擔任本章給它的 role。
  它是一支程式，在它自己選定的路徑前綴之下提供這個 app。
  它不是 app 自己的 server。
- **{PERSON}** —— {A_PERSON_OF_1_1}，擔任本章給它的 role。
- **{TERM}** —— {ITS_ONE_DEFINITION}

## 2.2 Artifact Types

app 使用的每一種資料：它的定義、它的用途，以及它必須有的內容。
資料分三種：

- **external input**，來自 app 外部的來源，在每一次呼叫之後仍然存在。
  前一次執行寫下的 record，對只讀取它的那一次執行而言是 external input。
- **record**，由 app 寫入，在寫入它的那次呼叫之後仍保留。
- **one-run data**，只存在於一次執行之中，可以來自任何來源。
  對 app 來說，一次執行就是一次呼叫。

**External input**

> 只有當讀寫表把多份輸入寫在同一列時，才為它們命名一個群組。
> 否則每份輸入各寫成一個項目。
>
> 每份輸入的位置，寫成 app 的設定所指定的位置。
> 不要寫成某一台電腦上的絕對路徑。

*{INPUT_GROUP}* —— 以下各份輸入，合稱 **{INPUT_GROUP}**：{WHAT_THE_GROUP_IS}。
它們位於 {THE_LOCATIONS_THE_CONFIGURATION_NAMES} 之下。

- **{EXTERNAL_INPUT}** —— {WHAT_IT_IS_WHERE_IT_LIES_WHAT_IT_IS_FOR_AND_WHAT_ITS_CONTENT_MUST_BE}

**Record**

- **{RECORD}** —— {WHAT_IT_IS_WHAT_IT_IS_FOR_AND_WHAT_ITS_CONTENT_MUST_BE}

**One-run data**

- **Request** —— caller 在一次呼叫中送來的資料：{WHAT_THE_REQUEST_HOLDS}。
- **Outcome** —— app 對那次呼叫的回答：{WHAT_THE_OUTCOME_HOLDS}。

## 2.3 System Context

使用 app 的人與程式，以及 app 連到的外部 system：`c4/workspace.dsl` 的 view `SystemContext`。

> 照這個 template 的第一個區塊所說的方式嵌入這個 view。
> view 中的每個人與每個外部 system，都用 2.1 或 2.2 給它的名稱。
> C4 model 給的名稱若不同，就和使用者一起決定一個名稱。
> 然後在嵌入這個 view 之前，把 C4 model、2.1 或 2.2 改成那個名稱。

```mermaid
{SYSTEM_CONTEXT_VIEW}
```

## 2.4 Dataflow

資料如何在 app 的活動之間移動。
本節寫出各個 stage，以及每個 stage 讀取與寫入的資料。
它也寫出每一份資料的寫入者，以及可以讀取它的 stage 與 role。
它也寫出資料所造成的順序。
一次呼叫依序有以下各 stage：

- **{STAGE_1}** {WHAT_IT_DOES}
- **{STAGE_2}** {WHAT_IT_DOES}

### Read/Write Table

每一列是一份資料。
這張表是唯一寫出每個 stage 讀寫哪些資料的地方。
對每一份資料，它也是唯一寫出它的種類、寫入者，以及讀取它的每個 stage 或 role 的地方。
沒有任何圖再寫一次這些資訊。

> 一次呼叫用到的每一份資料各寫一列。
> 用 2.1 或 2.2 給這份資料的名稱，一字不改。
> 只寫執行時讀取或寫入的資料。
> 一份文件引用另一份文件時，沒有任何資料移動。
> 表用資料與 stage 的名稱，C4 模型用程式碼的名稱。
> 兩邊的名稱可以不同，`check-rsdc` 以檔案路徑找出成對的名稱。

- **Type** —— external input、one-run data 或 record，如 2.2 所定義。
- **Written by** —— 寫入它的每個 stage 或 role。
  external input 沒有寫入者。
  手動修改 external input 的 role 寫在括號裡。
  前一次執行的 record，在括號裡寫出前一次執行的寫入者。
  也說明這次執行怎麼找到這份 record。
- **Made from** —— 只用於 record：寫入者放進 record、或用來產生 record 內容的資料。
  寫入者會讀取這一欄列出的每一份資料。
  只控制寫入者的資料（例如 {AN_EXAMPLE_FROM_THIS_TABLE}）不列在這一欄。
- **Read by** —— 讀取它的每個 stage 或 role。
  讀取一份 record 也寫入它的 stage 兩欄都有：它輪流修改這份 record。

| Data | Type | Written by | Made from | Read by |
|---|---|---|---|---|
| {EXTERNAL_INPUT} | external input | — | — | {STAGE_1} |
| request | one-run data | caller | — | {STAGE_1} |
| {RECORD} | record | {STAGE_1} | request | {STAGE_2} |
| outcome | one-run data | {STAGE_2} | — | caller |

app 外部的 role：{EACH_ROLE_WITH_WHAT_IT_SUPPLIES_AND_WHAT_IT_READS}。

### Data Read/Write Rules

本節寫出表中的資料、表寫不出來的資訊。
對每一份資料，它說出這份資料適用在哪裡，以及寫入者是否整份寫入。
它也說出寫入者寫入之後資料是否保持不變，以及由哪個 stage 或 role 刪除它：

- **external input** 不以任何 stage 為寫入者，讀取它的每個 stage 都只讀不寫。
- **request 與 outcome** 只存在於該次呼叫之中。
  {WHAT_OF_THEM_A_RECORD_KEEPS}
  沒有其他項目保留它們，所以沒有項目刪除它們。
- **{RECORD}**
  {WHETHER_WRITTEN_WHOLE_READ_ONLY_ONCE_WRITTEN_AND_WHO_DELETES_IT}

> app 寫入的 record 可能有第二個寫入者，而它不先讀取這份 record。
> 在這種情況下，保留下面這一段並指名那份 record。
> 否則刪除這一段。
> record 後面的每個寫入者若也都讀取它，這些寫入者就是依序編輯它。
> 這不是缺陷，所以不要寫這一段。

**依「唯一寫入者」判準的一項缺陷。**
app 寫入的每一份 record 都必須只有一個寫入者。
只有當後面的每個寫入者也都讀取這份 record 時，多於一個寫入者才是正確的。
這樣後面的每個寫入者都是編輯前一個寫入者寫下的資料。
否則，一個 stage 重跑時，會抹掉另一個 stage 的結果，而且沒有任何訊息告訴你。
{THE_RECORD_WITH_TWO_WRITERS_WHAT_IT_COSTS_AND_WHAT_WOULD_REMOVE_IT}

> 若某個 stage 讀取的資料沒有來源，保留下面這一段並指名那份資料。
> 資料不是 external input、沒有外部的 role 提供它、也沒有任何 stage 寫入它時，它就沒有來源。
> 若沒有這一類的資料，刪除這一段。

**依「資料都有來源」判準的一項缺陷。**
stage 讀取的資料，必須是 external input，或由外部的 role 提供，或由某個 stage 寫入。
否則 app 沒有任何部分產生這份資料。
這樣你要等到這份資料第一次缺少時，才會發現這個問題。
{THE_DATA_WITH_NO_SOURCE_WHAT_IT_COSTS_AND_WHAT_WOULD_SUPPLY_IT}

### Order Imposed by the Data

- **{STAGE_1} 先於 {STAGE_2}** —— {THE_DATA_THAT_IMPOSES_IT}
- 沒有任何 stage 讀取後面 stage 寫入的東西。

### Exception Paths

> 每一條 exception path 也寫出那次呼叫的 outcome。
> 空的回答、錯誤碼或逾時，也都是 caller 收到的 outcome。

- **什麼都不寫入就結束** —— {WHEN_A_CALL_WRITES_NOTHING_AND_WHAT_IT_LEAVES}
- **中途停止** —— {WHEN_A_CALL_STOPS_PART_WAY_AND_WHAT_IT_LEAVES}
- **從中途重新進入** —— {WHICH_STAGE_RUNS_ALONE_AND_WITH_WHAT_RESULT}

> 本節不寫出 stage 內部的工作。
> Design 在它的 Execution Flow 中寫出 stage 內部的工作。
> stage 內部的某個順序，或它的各部分之間傳遞的資料，可能是某個檢查所依賴的規則。
> 這時就用一個句子寫出這條規則，寫成從 stage 外面的人所看到的樣子。
> 把它放在它那一類的規則之中：某條 Derivation Rule、某條 Invariant，或上面的某條 exception path。

## 2.5 Naming and Data Structures

app 如何為它寫出或讀取的資料命名，以及那些資料的結構。

- **{DATA}** —— {ITS_NAME_AND_ENCODING}

> 只在下列其中一種情況下，才保留下面這一行：
> - 某個名稱遵循讀取它的程式或人所依賴的規則，例如分隔符或日期格式。
> - app 從名稱或標頭中讀出某個值。

{EACH_NAMING_OR_PARSING_RULE_AND_WHAT_BREAKS_WHEN_IT_IS_BROKEN}

{DATA} 的欄位：

> 只有當兩個 stage 寫同一份 record 時，才保留 Part 欄。

| Field | Meaning | Part |
|---|---|---|
| `{FIELD}` | {WHAT_IT_HOLDS} | {THE_STAGE_THAT_WRITES_IT} |

> 代碼標籤就是契約。
> 每一個代碼標籤都照 app 原始碼的寫法準確寫出。
> 讀取代碼標籤的每個程式或人，都拿它與自己知道的值逐字比對。
> 所以代碼標籤只要有一個字元不同，就沒有任何程式或人認得這個值。

存放代碼標籤的欄位，以及每個欄位可以存放的所有代碼標籤：

| Field | Values |
|---|---|
| `{FIELD}` | {EVERY_VALUE_IT_MAY_HOLD} |

{THE_PRECISION_OF_EVERY_NUMBER_WRITTEN}

## 2.6 Config Schemas

> 這張表沒有 Default 欄。
> 預設值會取代缺少的值，而且沒有任何訊息告訴你 app 用了它。
> 程式碼若補上預設值，也不要加 Default 欄。

> 把預設值寫在 2.7，並把它寫成 Defects 那一節的一個 defect。
> 2.7 不要引用 Defects 那一節：由 defect 引用 2.7。

app 的設定檔必須有的欄位，以及欄位之間的限制。
app 只讀它自己的 `app.config.json`，不讀其他設定檔。
設定檔缺少某個欄位時，app 給出一則訊息，說這個欄位缺少。
app 不替這個欄位補上值。
{WHAT_THE_APP_DOES_WITH_A_FILE_THAT_BREAKS_ITS_SCHEMA}

`app.config.json` 的欄位：

| Field | Meaning | Allowed values | What changing it costs |
|---|---|---|---|
| `{FIELD}` | {WHAT_IT_MEANS} | {WHAT_IT_MAY_HOLD_AND_WHICH_FIELDS_IT_DEPENDS_ON} | {WHAT_A_CHANGE_TO_IT_CHANGES} |

## 2.7 Derivation Rules

> **Optional.**
> 只有當 app 使用一個它沒有直接看到的值時才寫。
>
> 例子要用不是取自目前文件的值。
> 取自目前文件的數字，文件一改就不正確了。

app 如何得到它沒有直接看到的每一個值。

### {DERIVED_VALUE}

- {WHERE_IT_COMES_FROM_IN_ORDER_OF_PREFERENCE_AND_WHY}
- {WHAT_MUST_NEVER_STAND_IN_FOR_IT}
- {HOW_IT_IS_MARKED_WHEN_NO_SOURCE_ANSWERS}

## 2.8 Presentation Contract

本節說出 app 可以顯示的資料，以及可以看到它的人。
它也說出使用者必須能夠啟動哪些動作。
最後，它說出使用者看到的資料是否與 app 所做的操作一致。

**app 的輸出講清楚的事**

- **{WHAT_IT_MUST_MAKE_PLAIN}**
  {HOW_AND_WHAT_GOES_WRONG_IF_IT_DOES_NOT}

**每一種呈現都要回答的問題**

> 每一題都要回答。
> 「沒有」是正確的回答，但每一題都必須回答。

1. *沒有結果時，使用者看到哪些資料？
   app 在哪裡顯示它沒有用到的項目數量？*
   {ANSWER}
2. *使用者能啟動哪些流程？
   使用者不能啟動的流程，原因是什麼？*
   {ANSWER}
3. *有人看到每一項擷取在使用者自己的環境中都正確運作了嗎？*
   {ANSWER}
4. *如果有人也能從這個 app 以外的位置取得這些內容，app 會給出那個位址嗎？*
   {ANSWER}
5. *使用者把檢視範圍縮小之後，畫面上的數字與下一個動作的項目相符嗎？*
   {ANSWER}
6. *app 對一個動作的項目數量設了什麼上限？
   app 如何拒絕更大的數量，這個動作又是否可能在做完所有項目之前停止？*
   {ANSWER}
7. *app 拒絕使用者的 request 之後，使用者必須做什麼動作？*
   {ANSWER}
8. *在預設設定下，哪些人可以存取 app？
   存取範圍變大時，誰會知道？*
   {ANSWER}

## 2.9 HTTP API

caller——頁面、AI agent、script——可以透過 HTTP 呼叫的每一條路由。
它也寫出每次呼叫執行 2.4 的哪些 stage。

caller 只透過這些路由、或 hub 所掛載的 handler 存取 app。
caller 不 import app 的其他模組，也不讀它內部的檔案。

- `{METHOD} {ROUTE}` —— 執行 {THE_STAGES_IT_RUNS}。
  - **Takes** —— {WHAT_ITS_REQUEST_HOLDS}
  - **Answers** —— {WHAT_ITS_OUTCOME_HOLDS}
  - **Refuses** —— {WHAT_IT_REFUSES_AND_WITH_WHAT}
- `GET /healthz` —— 不執行任何 stage。
  - **Takes** —— 沒有資料
  - **Answers** —— app 在啟動時找到的值
  - **Refuses** —— 不拒絕任何 request：回答不帶任何機密

**Guards**

> 每一份允許值的清單、每一個上限都是一道 guard。
> 每一道 guard，都寫出它接受的值與它拒絕的值。
> 也寫出值剛好落在上限時的結果。
> 也寫出 guard 拒絕一個值時給的回答，以及它控制的路由。
> 它控制的每條路由，在 Refuses 那一項寫上這道 guard 的名稱。
> 文件若沒有寫出 guard 拒絕哪些值，日後的修改可能讓更多值通過它，而且沒有人看得出來。

- **{GUARD}** —— {WHAT_IT_ALLOWS_WHAT_IT_REFUSES_WITH_WHAT_ANSWER_AND_WHICH_ROUTES}

## 2.10 Mountable Handler

一個 hub 如何提供這個 app：hub 啟動時，它 require `app.js`，並呼叫 `createApp(options)` 一次。

- `mountedAt` —— app 在其下接收 request 的路徑前綴。
  每一個 request 到達 handler 之前，hub 先從它去掉這個前綴。
- `{ANY_FURTHER_OPTION}` —— {WHAT_IT_DOES}

> hub 一定會給 `mountedAt`，所以保留它那一項。
> 若 handler 不讀 `mountedAt`，也說出 handler 如何回答每一個路徑前綴之下的 request。

它給出 `(req, res)` handler，或一個給出那個 handler 的 promise。
那個 handler 像 app 自己的 server 一樣，提供 2.9 的路由，guard 也包括在內。
程式載入 `app.js` 時，app 的任何部分都不會啟動。
{WHAT_HAPPENS_WHEN_IT_CANNOT_PREPARE}

## 2.11 Invariants

在每一個 stage、每一條路由都成立、沒有例外的規則：

- **{A_RULE}**
  {WHAT_BREAKS_WHEN_IT_IS_BROKEN}

1.4 的目標，以及承載它們的規則：

| Goal | Carried by |
|---|---|
| {GOAL} | {THE_SECTIONS_AND_RULES_THAT_CARRY_IT} |
| 可從 hub 開啟，也能獨自執行 | 2.10 Mountable Handler |

# 3. Design — "How is the system structured?"

本章寫出讓 app 遵守第 2 章的設計。
它寫出 container 與 component，以及每個 component 如何完成它的工作。
它也寫出檔案的位置，以及每項 capability 呈現給使用者的形式。

## 3.1 Containers

app 的執行環境與資料檔，以及使用它們的人與程式：`c4/workspace.dsl` 的 view `Containers`。

> 照這個 template 的第一個區塊所說的方式嵌入這個 view。

```mermaid
{CONTAINERS_VIEW}
```

## 3.2 Components

每個有 component 的 container 的 component。
沒有 component 的 container 在這裡沒有 view，例如資料檔。

> 每個有 component 的 container 寫一個小節，以 container 的名稱命名。
> 在小節中，照這個 template 的第一個區塊所說的方式嵌入這個 container 的 Component view。
> view 若大到讀不了，就在 `c4/workspace.dsl` 裡把它拆成幾個 view，每一個都嵌入。
> 大 view 的每一個 component 都必須在其中一個新的 view 裡。

### {CONTAINER}

view `{COMPONENT_VIEW}`。

```mermaid
{COMPONENT_VIEW_EXPORTED}
```

## 3.3 Core Component Responsibilities

每個 component 一條，寫出它的檔案、它執行 2.4 的哪些 stage、它唯一的工作與它的邊界。
跨越邊界的一次修改，就是對兩個 component 的修改。
2.4 的每一個 stage 都由其中一個 component 執行。
若沒有任何 component 執行某個 stage，就沒有人為那項活動寫程式碼。

- **{COMPONENT}**，檔案 `{FILE}` —— 執行 2.4 的 {ITS_STAGES}，畫在 3.2 的 view `{COMPONENT_VIEW}` 中。
  它唯一的工作：{ITS_ONE_JOB}。
  它的邊界：{WHAT_A_CHANGE_CROSSING_IT_WOULD_BREAK}。

> 若一個 component 有不只一個檔案，寫「the files」，並把每一個檔案各自放在一對 backtick 之間。
> 例如：the files `public/index.html` and `public/page.js`。

它們如何互動：{WHAT_PASSES_BETWEEN_THE_COMPONENTS_AND_THROUGH_WHAT}

> 說出 component 之間傳遞什麼資料，以及如何傳遞。
> 它可以是下列其中一種：
> - 路由收到的 request 與它的回答
> - 子行程的 stdin 與 stdout
> - 一個 component 寫出、另一個 component 讀取的 2.4 record。

**Node serves and spawns, and Python decides。**

> 寫出哪些決定可以由 server 做出，哪些決定屬於 Python kernel。
> server 可以選擇 request 的路由、提供回答、產生每一個子行程，並把資料送給 kernel。
> Python kernel 做出 app 自己的邏輯的所有決定。

{WHERE_THE_LINE_SITS_FOR_THIS_APP}
server 完全不解析 app 的邏輯，所以換掉 kernel，就換掉了這個 app。

## 3.4 Execution Flow

3.3 的每一個 component 在運行時如何完成工作。
依序寫出它的 step，用程式碼給它們的名稱。
也寫出每一個分支、每一次重試與平行處理。
也寫出程式碼自己選擇、而非資料造成的每一個順序。
使用者能啟動的每一個流程，它的呼叫順序是 `c4/workspace.dsl` 的一個 dynamic view。
本節引用第 2 章的規則，不重述它們。

> 2.8 第 2 題裡使用者能啟動的每一個流程各寫一列。
> 留在頁面上、不呼叫任何路由的流程沒有 dynamic view。
> 那個流程的那一格寫 `—`。

| Flow the user can start | Dynamic view |
|---|---|
| {FLOW} | `{DYNAMIC_VIEW}` |

> 每個 component 寫一個小節。

### {COMPONENT}

1. {ITS_STEPS_IN_ORDER}

## 3.5 Directory Structure

app 的檔案在檔案系統中的位置，以及把它們分層的規則。
{HOW_THE_FILES_ARE_LAYERED_AND_WHY}

> 每個檔案寫一條。
> 這樣人或 agent 才分得出一個檔案是缺了，還是改了名。
> 3.3 已寫出的檔案，只寫它是哪一個 component。
> 那個檔案的工作寫在 3.3。

- `{FILE}` —— {WHAT_IT_IS_FOR}

**什麼可以搬動，搬動的代價是什麼。**
{WHAT_MAY_MOVE_AND_WHAT_BREAKS_WHEN_IT_DOES}
你可以把整個目錄複製到別處，不經修改就在那裡執行。
這是因為 app 只讀 2.6 的 `app.config.json`。
它以自己的目錄為基準算出每一個路徑。

## 3.6 Presentation Form

本節寫出 2.8 裡的每一條「使用者必須能夠……」，以及提供它的 component。
它也寫出它呈現給人的形式（控制項、頁面或捷徑），以及有幾個。
它也寫出使用者用來認得它的名稱。

> 每一列是 2.8 第 2 題裡使用者能啟動的一個流程。
> 對不上任何一個這類流程的列，是沒有人同意過的 capability。
> 為它寫出規則，或拿掉這一列。

> 第 2 題裡使用者不能啟動的流程可以沒有入口，所以不列在表中。
> 只規定 app 不得顯示哪些資料、或不得對哪些人顯示的規則，也可以沒有入口。
> 所以這樣的規則也不列在表中。

> 有些控制項只改變頁面顯示多少、或如何顯示，例如「全部展開」或「全部收合」。
> 拿掉這樣的控制項之後，若每一項檢查仍然正確，它就不是 capability。
> 這樣的控制項不列在表中。
> app 有這類控制項時，在表下寫明。
> 這樣日後讀本文件的人或 agent，就不會把它們當成表格中缺少的控制項去「修」。

> 使用者看到的名稱只寫在 Name the user sees 那一欄。
> 這個名稱不說明控制項的行為、版面、位置或樣式。
> 那些寫在第 4 章。
> Component 那一欄寫 3.3 的 component 名稱。

| Capability | Component | Form | Name the user sees |
|---|---|---|---|
| {CAPABILITY} | {COMPONENT} | {ITS_FORM_AND_HOW_MANY} | {LABEL_AS_SHOWN} |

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

> 其中，在適用時包括：
>
> - **Config-driven** —— app 的 `app.config.json` 控制它的邏輯，而不是程式碼。
> - **AI-First** —— 每一個 outcome 都說出 app 找到的項目，以及在哪裡找到它們。
>   這樣送出 request 的 agent 不必讀程式碼，就能做下一步。
> - **輸入值沒有預設值**
> - **執行時不發出 prompt**

> guideline 可以守住第 2 章的某條規則，例如每一個位置都來自設定的這條規則。
> 那條 guideline 引用那條規則，並說明程式碼如何守住它。
> 它不再陳述一次那條規則。

- **`server.js` 把 `listen` 放在 `require.main === module` 的判斷之後，`app.js` 匯出 `createApp(options)`。**
  否則 2.10 的 hub 載入 app 時，app 會在 hub 的 server 旁邊另外啟動第二個 server。
- **頁面發出的每一個位址都相對於頁面：`./api/x`，絕不是 `/api/x`。**
  否則 hub 在 2.10 的前綴之下提供這個 app 時，會出問題。
  頁面會向 hub 的根目錄送出 request，而不是向這個 app。
- **{A_GUIDELINE}**
  {WHAT_BREAKS_WITHOUT_IT}

## 4.2 Implementation Guidelines and Tools

- Node {NODE_VERSION} 以上，Python {PYTHON_VERSION} 以上。
- **Node 與 Python 只用標準函式庫。**
  不 `npm install`、不 `pip install`、不用 CDN，也不用頁面打開時才下載的字型。
  app 必須能在一台沒有安裝任何套件的電腦上執行。
- {THE_PROGRAMMING_STYLE_SUCH_AS_TYPE_HINTS}
- {THE_ENCODING_OF_WHAT_IS_WRITTEN}

## 4.3 Safety and Robustness

> 其中，在適用時包括：
> - 兩次呼叫同時寫入同一份 record 時的結果，以及阻止這個結果的部分
> - app 在寫入資料之前，如何對照每一個輸入的契約檢查它。

- **命令列上不放任何機密。**
  其他每一個行程都能讀到行程清單，所以密碼只經由 `stdin` 送到 Python。
- **2.9 的 guard 在 Python kernel 內部再強制執行一次。**
  否則只要有一條路由沒有做檢查，server 就會把 request 送往它後方的網路。
- **每一個抵達頁面的值都要經過跳脫，兩種引號都包括在內。**
  否則來自 request 或檔案的值，會在頁面上被當成 markup 執行。
- **{A_SAFEGUARD}**
  {WHAT_BREAKS_WITHOUT_IT}

## 4.4 Platform Traps

> **Optional.**
> 在這樣的問題發生之前，不要寫這一節。
>
> 每一個問題都寫出讓它顯現的那個不正確的結果。
> 寫出原因的規則，在有人重寫這一節時會留下來。
> 沒有寫出原因的規則，會被第一個覺得它礙事的人刪掉。

只收錄產生過「有人以為正確、實際上卻不正確」結果的問題：

- **{THE_TRAP}**
  {THE_CASE_IT_HAPPENED_ON_AND_WHAT_NOW_PREVENTS_IT}

## 4.5 Verification Obligations

本文件寫出的每一條規則、人如何證明這條規則正確，以及由誰證明。
3.3 的每一個 component 都至少在一列中。
這是必要的，因為沒有任何一列證明的 component，沒有人能證明它正確運作。
要證明一條規則正確，人必須看到 app 做出這條規則所說的操作。
只讀過必須做出這個操作的程式碼是不夠的。

| Claim | Rule | Proven by | Performed by |
|---|---|---|---|
| {A_CLAIM} | {ITS_SECTION} | {THE_OBSERVATION_AND_THE_DATA_IT_WAS_MADE_ON} | {WHO_SHOWS_IT} |
| {A_CLAIM_NOT_YET_PROVEN} | {ITS_SECTION} | — | *not verified*：{WHAT_HAS_BEEN_READ_SO_FAR} |

> 表中沒有標為「not verified」的列時，刪除下面這一段。

**標為 not verified 的列**，是人或 agent 必須撰寫的檢查。
{HOW_EACH_COULD_BE_MADE_MECHANICAL}

## 4.6 Defects

app 做了第 2 章說它不該做之操作的每一處。
每一處都寫出有人看到它的位置，以及它造成的問題：

- **{A_DEFECT}**
  {WHERE_IT_WAS_OBSERVED_AND_WHAT_IT_COSTS}

> 沒有缺陷時，以一行取代清單：目前沒有已知缺陷。
