# {SYSTEM} - RSDC

> Version: 261121
> [[RSDC-Standard]]  `2026-11-28`  `ff9f1b920853`
> [[data-types]]  `2026-12-13`  `3745c7e1c995`
> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-26`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：header note、model、subsection、technical word。

> **這是 template，不是一份文件。**
> 每一個 `{PLACEHOLDER}` 都以 system 自己的程式與它們執行的資料填寫。
> 一份填好的文件若還留著 placeholder，就有一部分沒有人、也沒有 agent 寫。

> 有些區塊只示範一個 stage、一種資料、一支程式或一個模組。
> system 有幾個這一類的項目，就為每一個寫一個這樣的區塊。
> 標為 **Optional** 的節，若 system 沒有可寫的內容，就不寫那一節。
> 之後各節的編號依序遞補。

> `RSDC-Skill-System-tmp-tw.md` 是這個檔案的 twin，逐行對應。
> RSDC 從這個檔案取得的每一個句子，twin 都提供它在 RSDC twin 中的寫法。
> 形狀只取自這個檔案。

> 填好的文件在檔頭引用區、緊接在 `> [[data-types]]` 之下、兩個 STE 連結之上，連到這個檔案：`> [[RSDC-Skill-System-tmp]]`。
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

- **System**: {SYSTEM} —— {THE_SYSTEM_IN_PLAIN_WORDS}
- **Run as**: `python <program> <arguments>`
- **Authority**: 若 system 的程式碼與本文件不一致，就改程式碼。

# 1. Requirements — "What problem does this solve?"

本章寫出 {THE_SYSTEM} 的目標，以及 {THE_SYSTEM} 為使用者解決的問題。
它不寫 {THE_SYSTEM} 的設計。
所以它不寫技術、不寫架構、不寫檔案，也不寫程式。
它也不寫任何一次執行量到的值。

本章可以指名 {THE_SYSTEM} 所取代的做法，即使那個做法是一支程式。
它也可以指名那個做法為使用者造成的問題。
這些是使用者的問題，所以寫在這一章。

## 1.1 Target Users

- **{THE_USER}** —— {WHO_ACTS_ON_THE_RESULTS_HOW_OFTEN_AND_WHAT_THEY_NEED}
- **Caller** —— 替 {THE_USER} 執行 {THE_SYSTEM} 的每一個 agent 或人：依程序工作的 AI agent，或一個人。
  caller 把 {THE_SYSTEM} 找到的項目，做成 {THE_USER} 讀的文字。

## 1.2 Core Vision

{WHAT_THE_SYSTEM_ACHIEVES_AND_WHY_IT_MATTERS}

## 1.3 Current Pain Points

{HOW_IT_IS_DONE_TODAY_AND_WHAT_THE_SYSTEM_TAKES_OVER_FROM_IT} {WHAT_OF_IT_IS_DELIBERATELY_NOT_CARRIED_OVER}

> 下面的每一條都寫成使用者遇到的問題。
> 不要寫成「缺少某某功能」，因為缺少的功能在問題之前就先給了解法。

- **{AN_OBSTACLE_IN_THE_CURRENT_PROCESS}**
  {THE_INEFFICIENCY_OR_MUDDLED_LOGIC_IT_CAUSES}

## 1.4 System Goals

> 每個目標的名稱要短，並且和其他目標的名稱不同。
> 目標表依名稱引用每一個目標。

- **{GOAL}** —— {A_PROPERTY_THE_SYSTEM_MUST_HAVE_THAT_SOMEONE_ELSE_COULD_CHECK}
- **不花 token** —— {THE_SYSTEM} 只依不變的規則做決定，它沒有任何部分會閱讀散文或從散文取得資訊。
  所以同樣的輸入永遠得到同樣的結果，一次執行也不花任何 token。

# 2. Specification — "What are the system rules?"

本章寫出 {THE_SYSTEM} 的資料，以及資料如何在它的 stage 之間移動。
它也寫出它的 record 的名稱與結構，以及它如何得到它所需的每一個值。
它也寫出它的輸出必須講清楚的資訊。
讀本文件的人或 agent，拿這一章來對照檢查 {THE_SYSTEM}。
所以，這一章若有一句不正確，執行 {THE_SYSTEM} 的人就能找到這個錯誤。
本章指名 caller 執行的程式，以及 system 之外的程序也會載入的模組。

它也指名存放規則副本的常數，因為這些項目的名稱是契約。
設計的其他部分，它一概不指名。

## 2.1 Terminology

後面各節用到、卻沒有一節定義的每一個名詞。
本節為每一個這樣的名詞定義一次。

> 每個名詞只定義一次。
> 若別的節又定義一次某個 term，這個 term 就有第二份定義，兩份定義終將變得不同。
>
> 定義裡不用任何資料的名稱。
> 本節之後的 Artifact Types 一節定義資料。

> 只有當程式把某些規則抄成常數或函式時，才保留 {THE_SOURCE_DOCUMENTS} 與 Keeper 這兩個 term。
> 那些規則寫在給人讀的文字裡，例如交易計畫。

- **Caller** —— 1.1 所說的 caller，擔任本章給它的 role。
  它是執行這些程式的每一個 agent 或人。
- **Run directory** —— caller 為一次執行指定的目錄。
  這次執行寫出的每一個項目都放進這個目錄。
- **{THE_SOURCE_DOCUMENTS}** —— {WHAT_THEY_ARE}：散文，沒有任何程式讀得了。
- **Keeper** —— 讓程式中的規則副本與 {THE_SOURCE_DOCUMENTS} 保持一致的人或 agent。
  keeper 手動做這件事，而且不在任何一次執行之中做。
- **{PERSON}** —— {A_PERSON_OF_1_1}，擔任本章給它的 role。
- **{TERM}** —— {ITS_ONE_DEFINITION}

> 程式可能用自己的位置組出 run directory。
> 這時照實寫出來，並寫出設定它的程式常數。
> 不要寫出 skill 的路徑。
> 也把它寫成 Defects 那一節的一個 defect。
> 這裡不要引用 Defects 那一節：由 defect 引用這一節。

## 2.2 Artifact Types

{THE_SYSTEM} 使用的每一種資料：它的定義、它的用途，以及它必須有的內容。
{THE_SCOPE_OF_ONE_RUN}
資料分三種：

- **external input**，來自 system 外部的來源，在每一次執行之後仍然存在。
  前一次執行寫下的 record，對只讀取它的那一次執行而言是 external input。
- **record**，由 system 寫入，在寫入它的那次執行之後仍保留。
- **one-run data**，只存在於一次執行之中，可以來自任何來源。

**External input**

> 只有當讀寫表把多份輸入寫在同一列時，才為它們命名一個群組。
> 否則每份輸入各寫成一個項目。
>
> 每份輸入的位置，寫成 caller 指定的位置。
> 不要寫成某一台電腦上的絕對路徑。

> 程式抄下 {THE_SOURCE_DOCUMENTS} 的規則時，把這些副本寫成一份 external input，命名為 {COPIES}。
> 這些副本就在程式裡，由 keeper 寫入，但不在任何一次執行之中寫入。

*{INPUT_GROUP}* —— 以下各份輸入，合稱 **{INPUT_GROUP}**：{WHAT_THE_GROUP_IS}。
它們位於 {THE_LOCATIONS_THE_CALLER_NAMES} 之下。

- **{EXTERNAL_INPUT}** —— {WHAT_IT_IS_WHERE_IT_LIES_WHAT_IT_IS_FOR_AND_WHAT_ITS_CONTENT_MUST_BE}

**Record**

- **{RECORD}** —— {WHAT_IT_IS_WHAT_IT_IS_FOR_AND_WHAT_ITS_CONTENT_MUST_BE}

**One-run data**

- **Request** —— caller 交給一次執行的資料：{WHAT_THE_REQUEST_HOLDS}。
- **Outcome** —— 每支程式停止時交回的資料：它的 exit status，以及它印出的各行。

## 2.3 System Context

使用 system 的人與程式，以及 system 連到的外部 system：`c4/workspace.dsl` 的 view `SystemContext`。

> 照這個 template 的第一個區塊所說的方式嵌入這個 view。
> view 中的每個人與每個外部 system，都用 2.1 或 2.2 給它的名稱。
> C4 model 給的名稱若不同，就和使用者一起決定一個名稱。
> 然後在嵌入這個 view 之前，把 C4 model、2.1 或 2.2 改成那個名稱。

```mermaid
{SYSTEM_CONTEXT_VIEW}
```

## 2.4 Dataflow

資料如何在 {THE_SYSTEM} 的活動之間移動。
本節寫出各個 stage，以及每個 stage 讀取與寫入的資料。
它也寫出每一份資料的寫入者，以及可以讀取它的 stage 與 role。
它也寫出資料所造成的順序。
一次執行依序有以下各 stage：

- **{STAGE_1}** {WHAT_IT_DOES}
- **{STAGE_2}** {WHAT_IT_DOES}

### Read/Write Table

每一列是一份資料。
這張表是唯一寫出每個 stage 讀寫哪些資料的地方。
對每一份資料，它也是唯一寫出它的種類、寫入者，以及讀取它的每個 stage 或 role 的地方。
沒有任何圖再寫一次這些資訊。

> 一次執行用到的每一份資料各寫一列。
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
| {RECORD} | record | {STAGE_1} | request | {STAGE_2}、caller |
| outcome | one-run data | {STAGE_1}、{STAGE_2} | — | caller |

system 外部的 role：{EACH_ROLE_WITH_WHAT_IT_SUPPLIES_AND_WHAT_IT_READS}。

### Data Read/Write Rules

本節寫出表中的資料、表寫不出來的資訊。
對每一份資料，它說出這份資料適用在哪裡，以及寫入者是否整份寫入。
它也說出寫入者寫入之後資料是否保持不變，以及由哪個 stage 或 role 刪除它：

- **external input** 不以任何 stage 為寫入者，讀取它的每個 stage 都只讀不寫。
- **request 與 outcome** 只存在於該次執行之中。
  {WHAT_OF_THEM_A_RECORD_KEEPS}
  沒有其他項目保留它們，所以沒有項目刪除它們。
- **{RECORD}**
  {WHETHER_WRITTEN_WHOLE_READ_ONLY_ONCE_WRITTEN_AND_WHO_DELETES_IT}

> system 寫入的 record 可能有第二個寫入者，而它不先讀取這份 record。
> 在這種情況下，保留下面這一段並指名那份 record。
> 否則刪除這一段。
> record 後面的每個寫入者若也都讀取它，這些寫入者就是依序編輯它。
> 這不是缺陷，所以不要寫這一段。

**依「唯一寫入者」判準的一項缺陷。**
system 寫入的每一份 record 都必須只有一個寫入者。
只有當後面的每個寫入者也都讀取這份 record 時，多於一個寫入者才是正確的。
這樣後面的每個寫入者都是編輯前一個寫入者寫下的資料。
否則，一個 stage 重跑時，會抹掉另一個 stage 的結果，而且沒有任何訊息告訴你。
{THE_RECORD_WITH_TWO_WRITERS_WHAT_IT_COSTS_AND_WHAT_WOULD_REMOVE_IT}

> 若某個 stage 讀取的資料沒有來源，保留下面這一段並指名那份資料。
> 資料不是 external input、沒有外部的 role 提供它、也沒有任何 stage 寫入它時，它就沒有來源。
> 若沒有這一類的資料，刪除這一段。

**依「資料都有來源」判準的一項缺陷。**
stage 讀取的資料，必須是 external input，或由外部的 role 提供，或由某個 stage 寫入。
否則 system 沒有任何部分產生這份資料。
這樣你要等到這份資料第一次缺少時，才會發現這個問題。
{THE_DATA_WITH_NO_SOURCE_WHAT_IT_COSTS_AND_WHAT_WOULD_SUPPLY_IT}

### Order Imposed by the Data

- **{STAGE_1} 先於 {STAGE_2}** —— {THE_DATA_THAT_IMPOSES_IT}
- 沒有任何 stage 讀取後面 stage 寫入的東西。

### Exception Paths

> 每一條 exception path 也寫出那次執行的 outcome：exit status，以及這次執行印出的各行。
> exit status 為 0、卻沒有印出任何一行，也是 caller 收到的 outcome。

- **什麼都不寫入就結束** —— {WHEN_A_RUN_WRITES_NOTHING_AND_WHAT_IT_LEAVES}
- **中途停止** —— {WHEN_A_RUN_STOPS_PART_WAY_AND_WHAT_IT_LEAVES}
- **從中途重新進入** —— {WHICH_STAGE_RUNS_ALONE_AND_WITH_WHAT_RESULT}

> 本節不寫出 stage 內部的工作。
> Design 在它的 Execution Flow 中寫出 stage 內部的工作。
> stage 內部的某個順序，或它的各部分之間傳遞的資料，可能是某個檢查所依賴的規則。
> 這時就用一個句子寫出這條規則，寫成從 stage 外面的人所看到的樣子。
> 把它放在它那一類的規則之中：某條 Derivation Rule、某條 Invariant，或上面的某條 exception path。

## 2.5 Naming and Data Structures

{THE_SYSTEM} 如何為它寫出或讀取的資料命名，以及那些資料的結構。

- **Run directory** —— {WHAT_LIES_IN_IT_AND_WHICH_RUNS_SHARE_ONE}
- **{DATA}** —— {ITS_NAME_AND_ENCODING}

> 只在下列其中一種情況下，才保留下面這一行：
> - 某個名稱遵循讀取它的程式或人所依賴的規則，例如分隔符或日期格式。
> - 程式從名稱或標頭中讀出某個值。

{EACH_NAMING_OR_PARSING_RULE_AND_WHAT_BREAKS_WHEN_IT_IS_BROKEN}

{DATA} 的欄位：

> 只有當兩個 stage 寫同一份 record 時，才保留 Part 欄。

| Field | Meaning | Part |
|---|---|---|
| `{FIELD}` | {WHAT_IT_HOLDS} | {THE_STAGE_THAT_WRITES_IT} |

> 代碼標籤就是契約。
> 每一個代碼標籤都照 system 原始碼的寫法準確寫出。
> 讀取代碼標籤的每個程式或人，都拿它與自己知道的值逐字比對。
> 所以代碼標籤只要有一個字元不同，就沒有任何程式或人認得這個值。

存放代碼標籤的欄位，以及每個欄位可以存放的所有代碼標籤：

| Field | Values |
|---|---|
| `{FIELD}` | {EVERY_VALUE_IT_MAY_HOLD} |

{THE_PRECISION_OF_EVERY_NUMBER_WRITTEN}

## 2.6 Config Schemas

> **Optional.**
> 只有當程式讀取設定檔時才寫。
> 那個檔案是 2.2 的一份 external input，本節用 2.2 給它的名稱稱呼它。

> 這張表沒有 Default 欄。
> 設定檔缺少某個欄位時，程式給出一則訊息，說這個欄位缺少。
> 程式碼不替這個欄位補上值。
> 預設值會取代缺少的值，而且沒有任何訊息告訴你程式用了它。
> 程式碼若補上預設值，也不要加 Default 欄。

> 把預設值寫在 2.7，並把它寫成 Defects 那一節的一個 defect。
> 2.7 不要引用 Defects 那一節：由 defect 引用 2.7。

{THE_SYSTEM} 讀取的每一個設定檔必須有的欄位，以及欄位之間的限制。
{WHAT_A_PROGRAM_DOES_WITH_A_FILE_THAT_BREAKS_ITS_SCHEMA}

{CONFIG_FILE} 的欄位：

| Field | Meaning | Allowed values | What changing it costs |
|---|---|---|---|
| `{FIELD}` | {WHAT_IT_MEANS} | {WHAT_IT_MAY_HOLD_AND_WHICH_FIELDS_IT_DEPENDS_ON} | {WHAT_A_CHANGE_TO_IT_CHANGES} |

## 2.7 Derivation Rules

> **Optional.**
> 只有當 {THE_SYSTEM} 使用一個它沒有直接看到的值時才寫。
>
> 例子要用不是取自目前文件的值。
> 取自目前文件的數字，文件一改就不正確了。
>
> 2.1 沒有定義 {THE_SOURCE_DOCUMENTS} 時，刪除下面第一段的第二行。

{THE_SYSTEM} 如何得到它沒有直接看到的每一個值。
{HOW_A_RULE_CITES_THE_PASSAGE_ITS_COPY_COMES_FROM}

### {DERIVED_VALUE}

- {WHERE_IT_COMES_FROM_IN_ORDER_OF_PREFERENCE_AND_WHY}
- {WHAT_MUST_NEVER_STAND_IN_FOR_IT}
- {HOW_IT_IS_MARKED_WHEN_NO_SOURCE_ANSWERS}

## 2.8 Presentation Contract

{THE_SYSTEM} 呈現的是資料，不是報告：{ITS_RECORDS}，以及每支程式的 outcome。
用這些資料為 {THE_USER} 做出文字的人或 agent，決定那份文字的形式與內容。
本節寫出資料必須講清楚的資訊。
所以，與資料一致的文字，只會給讀它的人正確的資訊。

**{RECORD} 講清楚的事**

- **{WHAT_IT_MUST_MAKE_PLAIN}**
  {HOW_AND_WHAT_GOES_WRONG_IF_IT_DOES_NOT}

**每一種呈現都要回答的問題**

> 每一題都要回答。
> 「沒有」是正確的回答，但每一題都必須回答。

1. *沒有結果時，record 與 outcome 給出哪些資料？
   system 在哪裡寫出它沒有用到的項目數量？*
   {ANSWER}
2. *caller 能啟動哪些程式？
   caller 不能啟動的程式，原因是什麼？*
   {ANSWER}
3. *有人看到 system 在 caller 自己的環境中正確讀取每一份輸入了嗎？*
   {ANSWER}
4. *資料若在 system 之外也取得得到，system 能給出那個位址嗎？*
   {ANSWER}
5. *caller 把項目的數量縮小之後，record 裡的數字與下一個 step 相符嗎？*
   {ANSWER}
6. *system 對一個批次的項目數量設了什麼上限？
   system 如何拒絕更大的數量，結果又是否可能是一份 system 沒有寫完的 record？*
   {ANSWER}
7. *system 拒絕 caller 的 request 之後，caller 必須做哪一個 step？*
   {ANSWER}
8. *在預設設定下，哪些人與程式可以取得輸出？
   存取範圍變大時，誰會知道？*
   {ANSWER}

## 2.9 CLI

每支程式都是 Python script，由它的 caller 以 `python <program> <arguments>` 執行。
命令列是 caller 存取 system 的唯一途徑。
caller 把參數交給程式，然後讀取 exit status、印出的各行與寫出的 record。
caller 不 import 程式來呼叫它的函式。

程式能做的工作，由 {THE_PROGRAMS_AND_SHARED_MODULES_THERE_ARE} 完成。
2.2 的 request 以程式的參數傳入：{WHICH_PROGRAM_TAKES_WHICH_OF_ITS_VALUES}。
程式讀取的每一個位置也都以參數傳入，沒有任何程式使用自己的位置。
程式若從自己的位置去找輸入，一旦有人把它搬到別的位置，它就會停止。

> 程式若使用自己的位置，刪掉上面兩句。
> 寫出哪一個程式使用哪一個位置，並把它寫成 Defects 那一節的一個 defect。
> 這裡不要引用 Defects 那一節：由 defect 引用這一節。

- **{COMPONENT_1}**，程式 `{FILE_1}` —— 它計算 {STAGE_1} 的結果。
  - **Invocation** —— `python {FILE_1} {EVERY_ARGUMENT}`
  - **Standard output** —— {WHAT_IT_PRINTS}
  - **Exit status** —— {EACH_CODE_AND_WHEN}
  - **Refuses** —— {WHAT_IT_REFUSES_AND_WITH_WHAT_EXIT_STATUS}
- **{COMPONENT_2}**，程式 `{FILE_2}` —— 它計算 {STAGE_2} 的結果。
  - **Invocation** —— `python {FILE_2} {EVERY_ARGUMENT}`
  - **Standard output** —— {WHAT_IT_PRINTS}
  - **Exit status** —— {EACH_CODE_AND_WHEN}
  - **Refuses** —— {WHAT_IT_REFUSES_AND_WITH_WHAT_EXIT_STATUS}

> 一句寫不下一支程式的所有 stage 時，寫 `— it calculates the results of {N} stages.`。
> 然後在下一行寫出這些 stage：`These stages are {STAGE_1}, {STAGE_2} and {STAGE_3}.`

- **{SHARED_MODULE}**，模組 `{SHARED_MODULE_FILE}` —— {WHAT_IT_DOES}。
  system 之外的程序也會載入它：{WHO_ELSE_LOADS_IT}。
  所以它本身就是一個介面，而只有下列函式是與那些程序之間的契約：
  - `{FUNCTION_AND_ITS_ARGUMENTS}` —— {WHAT_IT_RETURNS}

> 只有當 system 之外有程序載入這個模組時，才保留模組那一條。
> 只有程式載入的模組位於 system 內部，本節不指名它。
> 3.3 指名它。

## 2.10 Rule Constants

> **Optional.**
> 只有當程式把某些規則抄成常數或函式時才寫。
> 那些規則寫在給人讀的文字裡，例如交易計畫。

2.2 的 {COPIES} 在 2.9 各程式中的樣子：有名稱的常數與函式。
它們各自是 {THE_SOURCE_DOCUMENTS} 某一部分的副本。
每個名稱都是與 keeper 之間契約的一部分。
若有人把常數改了名，keeper 就找不到這個常數。
這樣那個常數所存的副本就會變得不正確，而且沒有人看得出來。

這些副本出自 {THE_SOURCE_DOCUMENTS} 的以下章節：

- `{SOURCE_DOCUMENT}` —— {THE_SECTIONS_ITS_COPIES_COME_FROM}

| Constant | Kept in | Mirrors |
|---|---|---|
| `{CONSTANT}` | {COMPONENT_1} | {THE_PASSAGE_IT_COPIES} |

{WHICH_CONSTANTS_ARE_KEPT_IN_TWO_PROGRAMS_AND_WHAT_IS_DELIBERATELY_NOT_A_COPY}

## 2.11 Invariants

在每一個 stage 都成立、沒有例外的規則：

- **{A_RULE}**
  {WHAT_BREAKS_WHEN_IT_IS_BROKEN}
- **完全不用 LLM。**
  每一個 stage 都是程式：同樣的輸入得到同樣的 record，一次執行不花任何 token。
  stage 若需要 LLM，它所做的決定沒有人能再做一次。

1.4 的目標，以及承載它們的規則：

| Goal | Carried by |
|---|---|
| {GOAL} | {THE_SECTIONS_AND_RULES_THAT_CARRY_IT} |
| 不花 token | 2.9，每一個 stage 的結果都由一支程式計算；以及上面的「完全不用 LLM」規則 |

# 3. Design — "How is the system structured?"

本章寫出 system 的 container、執行 2.4 各 stage 的 component，以及每個 component 如何完成它的工作。
本章沒有 Directory Structure。
執行這些程式的人或 agent 說出它們的位置。
每一個位置都以參數傳給程式，所以本章沒有任何部分依賴這些位置。

本章也沒有 Presentation Form。
沒有人使用 system 自己的控制項，因為 2.9 寫出了命令列與它交回的資料。
如 2.8 所說，人看到的資料呈現什麼形式，由呈現資料的人或 agent 決定。

> 沒有任何一節寫 agent 或 LLM 的 step。
> system 只有它的程式。

## 3.1 Containers

system 的程式與資料檔，以及使用它們的人與程式：`c4/workspace.dsl` 的 view `Containers`。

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

每個 component 一條，寫出它的檔案、畫它的 3.2 view、它唯一的工作與它的邊界。
這些 component 是 2.9 指名的每一個 component，以及 system 之外沒有任何項目呼叫的每一個 component。
跨越邊界的一次修改，就是對兩個 component 的修改。
2.4 的每一個 stage 都由其中一個 component 執行。
若沒有任何 component 執行某個 stage，就沒有人為那項活動寫程式碼。

- **{COMPONENT_1}**，檔案 `{FILE_1}` —— 2.9 中執行 {STAGE_1} 的程式，畫在 view `{COMPONENT_VIEW}` 中。
  它唯一的工作：{ITS_ONE_JOB}。
  它的邊界：{WHAT_A_CHANGE_CROSSING_IT_WOULD_BREAK}。
- **{COMPONENT_2}**，檔案 `{FILE_2}` —— 2.9 中執行 {STAGE_2} 的程式，畫在 view `{COMPONENT_VIEW}` 中。
  它唯一的工作：{ITS_ONE_JOB}。
  它的邊界：{WHAT_A_CHANGE_CROSSING_IT_WOULD_BREAK}。

> 一句寫不下一個 component 的所有 stage 時，寫 `the program of 2.9 that does {N} stages`。
> 然後在下一行寫出這些 stage：`These stages are {STAGE_1}, {STAGE_2} and {STAGE_3}.`

- **{SHARED_MODULE}**，檔案 `{SHARED_MODULE_FILE}` —— 2.9 中的模組，由 {WHICH_PROGRAMS_LOAD_IT} 與 system 之外的程序載入。
  它畫在 view `{COMPONENT_VIEW}` 中。
  它唯一的工作：{ITS_ONE_JOB}。
  它的邊界：{WHAT_A_CHANGE_CROSSING_IT_WOULD_BREAK}。
- **{MODULE}**，模組 `{MODULE_FILE}` —— 由 {WHICH_PROGRAMS_LOAD_IT} 載入，system 之外沒有任何項目載入它。
  所以你可以改變它的函式的結構，而 2.9 不必改變。
  它畫在 view `{COMPONENT_VIEW}` 中。
  它唯一的工作：{ITS_ONE_JOB}。
  它的邊界：{WHAT_A_CHANGE_CROSSING_IT_WOULD_BREAK}。

> 給每個 component 寫出 C4 模型以 `source` 給它的檔案，每個都放在反引號裡，寫在破折號之前。
> `check-rsdc` 靠這些檔案找出 RSDC 與 C4 model 中成對的 component。

> 只做一個 stage 一部分的程式要寫明，例如 `the first part of {STAGE}`。
> 那個 stage 讀寫的資料，對那支程式而言不是必要的。
> stage 的其餘部分在 system 之外讀寫那些資料。

> 若 2.9 指名了 system 之外的程序也會載入的模組，保留那個模組那一條。
> 只有程式載入的每一個模組，各寫一條像最後一條那樣的。
> 刪除 system 沒有的每一種 component。

它們如何互動：{WHAT_PASSES_BETWEEN_THE_COMPONENTS_AND_THROUGH_WHAT}

> 說出 component 之間傳遞什麼資料，以及如何傳遞。
> 沒有任何程式呼叫另一支程式時，也要寫明。
> 它可以是下列其中一種：
> - 一支程式寫出、另一支程式讀取的 2.4 record
> - 這些程式載入的模組。

## 3.4 Execution Flow

3.3 的每一支程式在運行時如何完成工作。
依序寫出它的 step，用程式碼給它們的名稱。
也寫出每一個分支、每一次重試與平行處理。
也寫出程式自己選擇、而非資料造成的每一個順序。
2.9 每一個命令的呼叫順序，是 `c4/workspace.dsl` 的一個 dynamic view。
本節引用第 2 章的規則，不重述它們。

> 2.9 的每一個命令各寫一列。

| Command of 2.9 | Dynamic view |
|---|---|
| {COMMAND} | `{DYNAMIC_VIEW}` |

> 每支程式寫一個小節。
> 模組在運行時沒有自己的工作。
> 載入模組的程式的 step 寫出模組所做的工作。

### {COMPONENT_1}

1. {ITS_STEPS_IN_ORDER}

### {COMPONENT_2}

1. {ITS_STEPS_IN_ORDER}

# 4. Coding — "How should the code be written?"

本章讓程式碼維持高品質，並讓程式在每一個平台上都一樣運作。
它寫出這些項目：

- 程式碼遵守的規則
- 程式碼可以使用的工具
- 程式碼如何保持安全
- 以前發生過的問題
- 人如何證明程式遵守每一條規則
- 仍然存在的問題。

## 4.1 Key Development Guidelines

> 其中，在適用時包括：

> - **Config-driven** —— system 讀取設定檔時，由設定檔控制它的邏輯，而不是程式碼。
> - **AI-First** —— 程式印出的每一行都說出程式找到的項目，以及在哪裡找到它們。
>   這樣呼叫程式的 agent 不必讀程式碼，就能做下一步。
> - **輸入值沒有預設值**
> - **執行時不發出 prompt**
> - **規則值只放在 Rule Constants 一節的具名常數裡**

> guideline 可以守住第 2 章的某條規則，例如每一個位置都以參數傳入的這條規則。
> 那條 guideline 引用那條規則，並說明程式碼如何守住它。
> 它不再陳述一次那條規則。

- **{A_GUIDELINE}**
  {WHAT_BREAKS_WITHOUT_IT}

## 4.2 Implementation Guidelines and Tools

- 使用 Python {PYTHON_VERSION} 以上，取自 workspace 的 `.venv`。
- {EACH_LIBRARY_AND_WHAT_IT_IS_FOR}
- {THE_PROGRAMMING_STYLE_SUCH_AS_TYPE_HINTS}
- {THE_ENCODING_OF_WHAT_IS_WRITTEN}

## 4.3 Safety and Robustness

> 其中，在適用時包括：
> - 兩次執行同時寫入同一份 record 時的結果，以及阻止這個結果的部分
> - system 在寫入資料之前，如何對照每一個輸入的契約檢查它。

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
要證明一條規則正確，人必須看到 system 做出這條規則所說的操作。
只讀過必須做出這個操作的程式碼是不夠的。

| Claim | Rule | Proven by | Performed by |
|---|---|---|---|
| {A_CLAIM} | {ITS_SECTION} | {THE_OBSERVATION_AND_THE_DATA_IT_WAS_MADE_ON} | {WHO_SHOWS_IT} |
| {A_CLAIM_NOT_YET_PROVEN} | {ITS_SECTION} | — | *not verified*：{WHAT_HAS_BEEN_READ_SO_FAR} |

> 表中沒有標為「not verified」的列時，刪除下面這一段。

**標為 not verified 的列**，是人或 agent 必須撰寫的檢查。
{HOW_EACH_COULD_BE_MADE_MECHANICAL}

## 4.6 Defects

程式做了第 2 章說它們不該做之操作的每一處。
每一處都寫出有人看到它的位置，以及它造成的問題：

- **{A_DEFECT}**
  {WHERE_IT_WAS_OBSERVED_AND_WHAT_IT_COSTS}

> 沒有缺陷時，以一行取代清單：目前沒有已知缺陷。
