# Skill Compiler - RSDC

> [[RSDC-Standard]]  `2026-11-28`  `ff9f1b920853`
> [[data-types]]  `2026-11-28`  `8517344bb56a`
> [[RSDC-Skill-System-tmp]]  `2026-11-28`  `90da18f8ef10`
> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-28`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：absolute、automation、builder、byte、byte-order mark、checkout、checkpoint、classification、classify、client、compilation、compile、compiler、credential、declare、decode、description、developer、digest、digit、docstring、encode、executable、fail、flag、freshness、guess、headless、helper、hex、hexadecimal、integrate、interpreter、introspect、key store、line ending、literal、LLM、log、lowercase、memory、natural language、offset、option、parameter、parent、parser、pass、phase、prove、Python、raise、refusal、relative、render、scheduler、schema、service、SkillCompiler、stale、step inventory、success、terminal、type hint、verification、verify、working directory。

- **System**: SkillCompiler —— skill compiler。
  它把一個 skill 的 workflow 編譯成 headless 的 Python script，讓程式能做的 step 不靠 LLM 就能執行。
  它也檢查它寫出的 script。
- **Run as**: `python <program> <arguments>`
- **Authority**: 若 system 的程式碼與本文件不一致，就改程式碼。

# 1. Requirements — "What problem does this solve?"

本章寫出 skill compiler 的目標，以及 skill compiler 為使用者解決的問題。
它不寫 skill compiler 的設計。
所以它不寫技術、不寫架構、不寫檔案，也不寫程式。
它也不寫任何一次執行量到的值。

本章可以指名 skill compiler 所取代的做法，即使那個做法是一支程式。
它也可以指名那個做法為使用者造成的問題。
這些是使用者的問題，所以寫在這一章。

## 1.1 Target Users

- **AI automation agents** —— 閱讀 skill 的定義，並把它轉成可以獨自執行之 script 的 AI agent。
- **Automation workflow users** —— 一再執行同一個 skill 之任務的開發者與終端機使用者。
  他們希望每一次執行用的 token 越少越好。
- **Callers** —— 替這些使用者執行 compiled skill 的每一個 agent 或人：依程序工作的 AI agent，或一個人。
  caller 依 compiled skill 找到的項目，寫出這些使用者讀的文字。

## 1.2 Core Vision

skill compiler 把 skill 的自然語言，編譯成 deterministic、可獨立執行的自動化 script。
因此一再執行的任務，用的 token 會大幅減少。
同時，skill compiler 讓運作的邏輯與使用者介面完全分離。
因此這個自動化系統容易整合、容易擴充，也容易防止誤用。

## 1.3 Current Pain Points

目前，skill 只能透過 agent 執行。
每一次執行，LLM 都再讀一次 skill 以自然語言寫成的 step，並執行每一個 step。
程式能做的 step 它要做，需要判斷的 step 它也要做。

skill 的 workflow 穩定之後，skill compiler 接手程式能做的 step。
它不做需要 LLM 的 step：它把這些 step 交還給使用者或 agent。
這是設計上的決定。
它也不修正 workflow：那件工作留給 skill 本身。

- **成本與效能的浪費** —— skill 的每一次執行，都依賴 LLM 再讀一次以自然語言寫成的冗長指示。
  因此每一次執行都用掉許多 token，回應也慢。
- **臃腫且耦合的 script** —— 有些傳統 script 既依自動排程運作，也與人互動。
  這些 script 常把顯示介面、等待輸入的邏輯，混進運作的邏輯裡。
  因此系統不容易維持正確，也不容易擴充到 Web、GUI、TUI 等平台。
- **全自動與半自動的邊界模糊** —— 傳統 script 做不了需要 LLM 理解文字語意的任務。
  但完全由 LLM 運作的 workflow 沒有暫停點。
  因此需要人確認某個 step 時，使用者很難讓 workflow 停下來。
- **skill 與它的 compiled script 悄悄變得不同** —— skill 以自然語言寫成的定義，可能在 compiler 編譯它之後改變。
  這時沒有任何部分會顯示：compiled script 做的事，定義現在已經不再這麼說。
  因此一份不是最新的 script 繼續執行，看起來卻像是最新的。

## 1.4 System Goals

- **行為等同** —— 編譯只能改變一個 workflow 用的 token 數量。
  compiled script 必須與 agent 執行 skill 時給出相同的結果。
- **雙重邊界識別** —— system 必須能從兩個維度找出 step 的屬性：
  - **Execution dimension** —— 區分可以 headless 執行的 Automated 流程，與需要人或 Agent 的 Interactive 流程。
  - **Cognitive dimension** —— 區分 Deterministic 的程式邏輯，與需要 LLM 判斷文字語意的 Cognitive 決定。
- **執行與互動分離** —— system 必須讓可自動執行的任務邏輯，與有人參與的流程保持清楚分離。
  在這些流程中，人提供輸入、確認某個 step 正確，或提供引導。
- **step 自我描述** —— system 必須以結構化的方式，清楚說明任務 step、所需的輸入與運作的邊界。
  因此外部工具或 Agent 能引導使用者完成 workflow。
- **可追溯的新鮮度** —— system 必須能判斷一份 compiled script 是否與目前的 skill 定義相符。
  因此沒有人會把由過時定義編譯而成的 script 當成最新版本。
- **穩定後才編譯** —— compiler 只在 skill 的 workflow 穩定之後才編譯它。
  這是因為編譯的目的，是不再為已經穩定的工作花費 token。

  當 compiled script 的結果與所需的結果相差太多時，退回 skill 本身。
  修改 skill，並以 skill 的方式執行它，直到它再次穩定。
  到那時才把它編譯成新版的 script。
  人不在 compiled script 裡修正 workflow。
- **不花 token** —— 每一個可以自動執行的 step，都變成不會改變、也不需要 LLM 的邏輯。
  compiled script 只依不會改變的規則做決定，它沒有任何部分會閱讀散文，或從散文取得資訊。
  因此同樣的輸入永遠得到同樣的結果，一次呼叫也不花任何 token。
  system 只在 compiler 編譯 skill 時花 token，skill 的每一個版本一次。

# 2. Specification — "What are the system rules?"

本章寫出 skill compiler 的資料，以及資料如何在它的各 stage 之間移動。
它也寫出它的 record 的名稱與結構，以及它如何得到它所需的每一個值。
它也寫出它的輸出必須講清楚的資訊。

讀本文件的人或 agent，拿本章來檢查 skill compiler。
因此，如果本章有一句寫錯，執行 skill compiler 的人就能找出這個錯誤。
本章指名 caller 執行的程式，以及程式從 Compiled Script 讀取的欄位，因為這些名稱是 contract。
設計的其他部分，它一概不指名。

## 2.1 Terminology

後面各節用到、卻沒有一節定義的每一個名詞。
本節為每一個這樣的名詞定義一次。

- **Caller** —— 1.1 所說的 caller，擔任本章給它的 role。
  它是執行這些程式的每一個 agent 或人。
  它是在終端機前執行某支程式的人、背後有人操作的使用者介面、scheduler，或 Agent。
  caller 位於 system 之外。
  它選擇要執行的 Step Action，並提供該 step 的 input variable。
  每一次執行的結果都回到它。
- **Person revising the skill** —— 以人手撰寫與修改 skill 之 `SKILL.md` 的人。
  這是改變它的唯一途徑。
- **Person compiling** —— 要求編譯某個 skill 的人。
  這個人決定編譯要把哪些工作交給人。
- **Step Action** —— skill 的 `SKILL.md` 中，`Workflow` 區段裡帶有標題的 step，例如 `Step 0`、`Step 1` 或 `Step 2`。
- **Cognitive dimension** —— 它說明一個 step 的結果是否需要 LLM。
  **Deterministic** 的 step 只是程式邏輯。
  **Cognitive** 的 step 是關於文字語意的判斷，需要 LLM。
- **Execution dimension** —— 它說明一個 step 是否需要人。
  **Automated** 的 step 是可以 headless 執行的流程。
  **Interactive** 的 step 是需要人或 Agent 的流程。
- **Action type** —— 兩個 dimension 交叉而成的四種 type 之一：Deterministic Automated、Cognitive Automated、Deterministic Interactive 與 Cognitive Interactive。
  每個 Step Action 只有一種 type。
- **Input variable** —— Step Action 在一次執行中向 caller 取得的值。
  step 寫出它的名稱、是否必要、它的提示說明與它的 data type。
- **Handoff** —— Cognitive step 的結局，而不是它的一次執行。
  控制權還給使用者或 Agent，由他們透過 skill 執行該 step。
- **Introspection** —— compiled script 向 caller 說明這份 script，而不執行任何 step。
  它說明它的 Step Action、每一個 step 的 Action type，以及每一個 step 需要的輸入。
- **Core work** —— 處理 skill 自己資料的工作。
  這項工作在編譯之前，就必須已是 skill 所執行的程式。
- **Chore** —— 由通用規則或該 step 的文字完整說明的工作。
  例如讀取設定、解析 request 或寫入 checkpoint。
  編譯可以把這項工作寫進 script。

## 2.2 Artifact Types

skill compiler 使用的每一種資料：它的定義、它的用途，以及它必須有的內容。
一次編譯使用一份 Skill Source，最多寫出一份 Compiled Script。
一次呼叫執行一份 Compiled Script 的一個 Step Action，或說明它所有的 Step Action。
資料分三種：

- **external input**，來自 system 外部的來源，在每一次執行之後仍然存在。
- **record**，由 system 寫入，在寫入它的那次執行之後仍保留。
- **one-run data**，只存在於一次執行之中，可以來自任何來源。

**External input**

- **Skill Source** —— 位於 `skills` 目錄下某個目錄中的 `SKILL.md` 檔案。
  system 只接受這種 skill source 格式。

*Workspace configuration and credentials* —— 以下各份輸入，合稱 **workspace configuration and credentials**。
compiled skill 的 step 從 script 執行時所在的環境讀取它們。
它們位於 caller 執行 script 時的工作目錄之下，以及它的環境中。

- **Workspace configuration** —— workspace 的設定檔。
  step 讀取它的方式，與 skill 的 step 讀取它的方式相同。
- **Credentials** —— Skill Source 所讀取的每一個 credential，從它所指名的環境變數或 key store 讀取。

**Record**

- **Compiled Script** —— compiler 由 Skill Source 做成的可執行檔案。
  它是 Skill Source 所在目錄中，名為 `skill.py` 的檔案。
  每個 caller 都在那個位置找它。
  它也從那個位置，找到它必須與這份 script 比對的 Skill Source。
  它是 **headless** 的：執行期間，它不會停下來要求輸入。
  它的能力只透過它清楚寫出的輸入與輸出 contract 提供。

  它還必須帶有 compiler 編譯時所依據之 Skill Source 內容的 fingerprint，以及編譯的時間。
  程式不必執行這份 script，就能讀取這些值。
  它有以下各部分：
  - **Action Logic Builders**：每個 Step Action 一個函式。
    每個函式呼叫 skill 的該 step 所執行的程式，或把 Cognitive step 交還出去。
    或者，它做人判定為 chore 的工作。
    函式不呼叫另一個 step 的 builder，也不為之後的呼叫在 memory 中保留任何資料。
  - **Schema Exporter**，它印出 introspection metadata，不執行任何 Step Action。
  - **Source Fingerprint**：它所記錄的兩個值，fingerprint 與編譯時間。
    它也帶有一項檢查，在每一次呼叫一開始，把該 fingerprint 與 script 旁邊的 Skill Source 比對。
    它不會再改寫這兩個值。
- **Step outputs** —— skill 保存的檔案與狀態，也就是 Deterministic step 執行時寫出的那些。

**One-run data**

- **The request** —— caller 交給一次執行的資料。
  它是一個 Step Action 的 step identifier 與它的 input variable，或要求 introspection 的 request。
  一次編譯會像 caller 那樣，給出它所需之執行的 request。
- **Outcome** —— 每支程式停止時交回的資料：它的 exit status，以及它印出的各行。
  對一次 Step Action 的執行而言，它是三種 outcome 之一：
  - 成功
  - refusal：程式無法依 request 執行，於是什麼都不做
  - handoff：把 Cognitive step 交給使用者或 Agent。

  每一種 outcome 都有它自己的 exit status。
  stale script 的 refusal 也有它自己的 exit status。
  因此 caller 知道該重新編譯這份 script，修改自己的 request 沒有用。
  無法分辨這些 outcome 的 caller，會把 refusal 或 handoff 當成成功。
  這時下一個 step 便從沒有發生過的工作出發。
- **Introspection metadata** —— introspection 印出的資料。
  它列出 Compiled Script 的 Step Action、每一個 step 的 Action type，以及每一個 step 接受的 input variable。
- **The decisions** —— person compiling 在一次編譯中的回答。
  對每一個工作沒有執行任何程式的 Deterministic Step Action，回答說明那部分工作是 core work 還是 chore。
- **The findings** —— 一次編譯的報告。
  它說明 system 不使用某份 Skill Source 的原因，以及哪些 step 是沒有程式的 core work。
  它也說明 Compiled Script 違反的每一項 contract。
  它也說明結果與其 Skill Source 不同的每一個 step。
  對每一個這樣的 step，它說明差異出在 script 還是來源。

## 2.3 System Context

使用 system 的人與程式，以及 system 連到的外部 system：`c4/workspace.dsl` 的 view `SystemContext`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["System Context View: SkillCompiler"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>Caller</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>Whoever runs the two programs<br />from a command line, a person<br />or an agent that follows the<br />skill's steps.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Skill Source</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The SKILL.md of the skill<br />that is judged, under a<br />skills directory of the<br />workspace.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Compiled Script</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The skill.py compiled from<br />the Skill Source, which the<br />checker runs only as a caller<br />does.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>Workspace configuration</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The config.yaml with<br />skillGroups that marks the<br />root of the workspace.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff
    5("<div style='font-weight: bold'>SkillCompiler</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Judges a skill's SKILL.md<br />before it is compiled, and<br />checks the skill.py compiled<br />from it against its<br />contracts.</div>")
    style 5 fill:#1168bd,stroke:#0b4884,color:#ffffff

    1-. "<div>Runs it with the path of a<br />SKILL.md</div><div style='font-size: 70%'>[Command line]</div>" .->5
    5-. "<div>Reads and judges it</div><div style='font-size: 70%'>[File read]</div>" .->2
    5-. "<div>Finds the root of the<br />workspace</div><div style='font-size: 70%'>[File read]</div>" .->4
    5-. "<div>Runs it in an empty temporary<br />directory</div><div style='font-size: 70%'>[Command line]</div>" .->3

  end
```

## 2.4 Dataflow

資料如何在 skill compiler 的各個活動之間移動。
本節寫出各個 stage，以及每個 stage 讀取與寫入的資料。
它也寫出每一份資料的寫入者，以及可以讀取它的 stage 與 role。
它也寫出資料所造成的順序。

一次執行屬於兩個 phase 之一。
**compile phase** 由 Skill Source 做出 Compiled Script，而這份 script 必須正確。
**call phase** 使用這份 script，caller 每送出一次 request 就使用一次。
每個 phase 依以下順序執行它自己的 stage：

- **Compile** 由 Skill Source 做出 Compiled Script。
- **Verify** 證明 Compiled Script 遵守它的 contract，且做的正是它的 Skill Source 所說的事。
  它只以 caller 的方式執行 script：經由它的 introspection 與它的執行，而不是從 script 內部。
  它也讀取 script 的文字。
  因為它只以 caller 的方式執行 script，它證明的就是 caller 會得到的結果。
  從 script 內部做的檢查，可能在 caller 所用的入口不能運作時照樣通過。
- **Check freshness** 判斷一份 Compiled Script 是否與 compiler 編譯它時所依據的 Skill Source 相符。
  它使用 Compiled Script 帶有的 fingerprint（2.2）。
  Compiled Script 在每一次呼叫一開始自己做這項檢查，因此任何 caller 都無法讓它不做。
- **Introspect** 在 caller 送出 request 時執行 introspection。
- **Run a step** 執行 caller 依 step identifier 選出的一個 Step Action。

| Phase | Stages | Who acts | How often | Tokens |
|---|---|---|---|---|
| compile | Compile、Verify | AI automation agent | skill 的每一個版本一次 | 會花費：分類 step、寫出 script、檢查它的結果，都需要 LLM |
| call | Check freshness、Introspect、Run a step | caller；Check freshness 由 Compiled Script 對這份 script 執行 | caller 每送出一次 request 就一次 | 不花費：system 把 Cognitive step 交還出去，而不執行它 |

### Read/Write Table

每一列是一份資料。
這張表是唯一寫出每個 stage 讀寫哪些資料的地方。
對每一份資料，它也是唯一寫出它的種類、寫入者，以及讀取它的每個 stage 或 role 的地方。
沒有任何圖再寫一次這些資訊。

- **Type** —— external input、one-run data 或 record，如 2.2 所定義。
- **Written by** —— 寫入它的每個 stage 或 role。
  external input 沒有寫入者。
  手動修改 external input 的 role 寫在括號裡。
- **Made from** —— 只用於 record：寫入者放進 record、或用來產生 record 內容的資料。
  寫入者會讀取這一欄列出的每一份資料。
  只決定寫入者怎麼做的資料（例如 input variable 或 workspace configuration），不列在這一欄。
- **Read by** —— 讀取它的每個 stage 或 role。
  讀取一份 record 也寫入它的 stage 兩欄都有：它輪流修改這份 record。

| Data | Type | Written by | Made from | Read by |
|---|---|---|---|---|
| Skill Source | external input | (person revising the skill) | — | Compile, Verify, Check freshness |
| Workspace configuration | external input | — | — | Compile, Verify, Run a step |
| Credentials | external input | — | — | Run a step |
| decisions | one-run data | person compiling | — | Compile |
| findings | one-run data | Compile, Verify | — | person compiling, person revising the skill |
| request | one-run data | caller, Verify | — | Introspect, Run a step |
| Introspection metadata | one-run data | Introspect | — | caller, Verify |
| outcome | one-run data | Check freshness, Run a step | — | caller, Verify |
| Compiled Script | record | Compile | Skill Source, decisions | Compile, Verify, Check freshness, Introspect, Run a step |
| Step outputs | record | Run a step | Step outputs | Run a step, Verify, caller |


system 外部的 role：person revising the skill、person compiling 與 caller。
person revising the skill 以人手修改 Skill Source，並讀取與它相關的 findings。
person compiling 提供 decisions，並讀取一次編譯的 findings。
caller 提供 request，並讀取 introspection metadata、outcome 與 step outputs。

兩個 phase 都讀取 Compiled Script，而 compiler 每次都完整地重新編譯它。
Compile 讀取它記錄的 decisions，好把每一項決定再提出一次。
Run a step 讀取先前各 step 留下的 step outputs，並加上它自己的。

### Data Read/Write Rules

本節寫出表中的資料、表寫不出來的資訊。
對每一份資料，它說出這份資料適用在哪裡，以及寫入者是否整份寫入。
它也說出寫入者寫入之後資料是否保持不變，以及由哪個 stage 或 role 刪除它：

- **external input** 不以任何 stage 為寫入者，讀取它的每個 stage 都只讀不寫。
- **The Skill Source** 只在 person revising the skill 修改它時才改變。
  變更只經由 Compile 抵達 Compiled Script。
  流程中沒有任何部分會把變更從 script 帶回來源。
- **Workspace configuration and credentials** —— call phase 從 script 執行時所在的環境讀取它們。
  它不從 script 的位置取得它們。
  它不從命令列取得 credential，也不要求輸入 credential。
  從自己的位置找 workspace 的 script，一旦有好幾個 workspace 使用同一個 skill 就會壞掉。
  而且命令列上的 credential，電腦上其他每一個 process 都讀得到。

  在 compile phase，Source Scanner 與 Contract Checker 讀取 workspace configuration，只是為了找出 workspace 的根目錄。
  它們從那個根目錄，讀取它們得到的相對位置。
- **request 與 outcome** 只存在於該次執行之中。
  沒有任何 record 保留它們。
  每一次執行的 outcome，都回到要求這次執行的一方：caller 或 Verify。
  system 不寫出它。
  沒有其他項目保留它們，所以沒有項目刪除它們。

  caller 從 introspection metadata 選出它的 request。
  request 是一個 step identifier 與該 step 的 input variable，一次呼叫一個，而且不是 credential。
  caller 已經知道自己的 request 時，不需要 Introspect，就像執行一個固定命令的 scheduler。
  它仍然只能要求 metadata 所列的 step 與輸入，因為 script 會在做任何工作之前拒絕其他所有 request。

  沒有 metadata，caller 就只能猜測 identifier 與輸入。
  每一次猜錯，都造成一次被 script 拒絕的執行。
  Verify 以同樣的方式給出 request，但它是 compile phase 的一個 stage，而不是外部的 caller。
  它所得知的東西回到編譯，而不是回到 skill 的工作。
- **The introspection metadata** —— call phase 產生它，它交給 caller 或 Verify。
  system 不寫出它，而 introspection 不做任何工作。
  如果 introspection 會做工作，caller 就無法用它在執行之前先看一看 script，因為看一看就已經是執行。
- **The decisions and the findings** 只存在於一次編譯之中。
  Compile 把 decisions 寫進 Compiled Script。
  重新編譯時，會把每一項決定再提出一次，作為預設值。
  system 不寫出 findings。
- **The Compiled Script** —— 只有 Compile 寫入它，而且整份寫入。
  兩個 phase 都讀取它。
  沒有人為了改變它的運作而編輯它：變更進入 Skill Source，只經由重新編譯抵達 script。
  以人手編輯的 script，會做它的 Skill Source 沒有說的事。
  接著下一次編譯會把這項修改拿掉，而沒有任何訊息會告訴你。

  Verify 提出的修正是編譯的一部分。
  Compile 重新寫出 script，而 Verify 從它的第一項檢查重新檢查。
  因此 caller 使用的 script，永遠是一份通過所有檢查的 script。
  有人修正了某個部分卻沒有重新檢查，就沒有人看過那個部分通過。

  call phase 不寫入 script。
  compile phase 不把其他任何 record 交給 call phase。
  如果 call phase 改變 script，那就是以人手編輯。
  而且 call phase 拿到的其他 record，會是 Compiled Script 之外，對 skill 運作的第二份定義。
- **The fingerprint and the compilation time** —— Compiled Script 帶有的這兩個值，由 Compile 依它讀到的 Skill Source 內容寫入。
  不重新編譯，就沒有人會再寫入它們。
  若有人這麼做，這些值會說程式碼是正確的，但沒有人把它與修改後的來源比對過。
  Compiled Script 在每一次呼叫一開始的 Check freshness 中讀取它們，而不執行任何 step。
  如果只有執行 script 才能發現它是 stale，script 就已經做了它的來源現在不再要求的工作。
- **The step outputs** —— Run a step 在 call phase 寫出它們，方式與 skill 的該 step 完全相同。
  它們是同樣的檔案，有同樣的名稱、位置與結構。
  之後的呼叫讀取它們，不使用寫出它們那次呼叫的 memory。
  如果 script 的輸出不同，script 就無法取代 skill。
  這是因為讀取這些輸出的每一方，都得知道是兩者中的哪一個產生了它們。
  沒有任何 stage 刪除它們：它們是 skill 的資料，就像透過 agent 執行之後一樣。

  compile phase 只讀取 Verify 所要求之執行的 step outputs。
  Verify 只在一個不會改變其他執行也使用之資料的輸入上，要求執行 Deterministic step。
  system 不執行會改變其他執行也使用之狀態的 step。
  findings 說明這個 step 沒有執行，並附上原因。
  它是這次 verification 沒有證明的 step，而不是通過的 step。

### Order Imposed by the Data

- **Compile 先於 Verify** —— 在 Compile 寫出 Compiled Script 之前，沒有 script 可以 verify。
  沒有通過 Verify 的 script 還沒有完整編譯好，因此沒有人使用它。
- **Check freshness 先於 Introspect 與 Run a step** —— 每一次呼叫都先檢查 Compiled Script 帶有的 fingerprint。
  因此不論 caller 是誰，stale script 都會拒絕這次呼叫，而不執行。
  Verify 發現 stale script 時就停下，由 compiler 重新編譯這份 script。
  Introspect 只需要 Compiled Script，caller 送出 request 時就執行。
- **Run a step in the Skill Source's order** —— 彼此相依的 step，依 Skill Source 的順序執行。
  這是因為一個 step 只能在先前各 step 保存的資料中，找到它們的結果。
  它也能在它們讀取的檔案中找到。
  skill 自己執行單一 step 時，也是以同樣的方式找到它們。
  依賴先前呼叫留下之 memory 的 step，只有在所有 step 都在同一個 process 中依序執行時才能運作。
  一次只呼叫一個 step 的使用者介面或 scheduler，從來不會這樣做。
- **Compile 之內，Validate 先於 Classify，Classify 先於 Write** —— 對它不使用的來源，compiler 不分類任何 step，也不寫出任何檔案。
  script 的結構來自各個 type。
  Write 記錄的 fingerprint，就是 Validate 從它讀到的內容算出的 fingerprint。
  在 Classify 與 Write 之間，compiler 把每一個工作沒有執行任何程式的 Deterministic step 交給人看。
  沒有程式的 core work，會讓編譯在那裡停下。
  Write 執行之後，script 就已經存在，帶著 skill 從未執行過的工作。
- **Verify 之內，Check contracts 先於 Prove the steps** —— Check contracts 不執行任何 skill 的工作。
  違反 contract 的 script，一旦在 workspace 中執行，什麼事都可能做。
  例如，它可能等待一個永遠不會來的回答，或寫到不該寫的位置。
  因此 Verify 只在 script 遵守它的 contract 之後，才執行各個 step。
  Prove the steps 以 caller 的方式，把每一個 step 各自當成一次呼叫來執行。
  因此依賴另一個 step 留下之 memory 的 step，會在這裡失敗，而不是在 caller 使用它時。
- 沒有任何 stage 讀取後面 stage 寫入的東西。
  Verify 要求的每一次執行，都是一次各自的呼叫，而 Verify 只在那次呼叫結束之後，才讀取它的結果。

### Exception Paths

- **Ending with nothing written** —— 在以下情況，system 不使用它的 Skill Source，編譯不寫出任何檔案：
  - 它的路徑不是 `skills/*/SKILL.md`
  - 它沒有 `Workflow` 區段，或區段裡沒有 `Step N` 標題
  - 兩個 Step Action 有相同的 identifier。

  這時 Compile 停下，其他 stage 也沒有資料可讀。
  只做了一部分的 script 看起來像是編譯好了，但它帶著的是對來源語意的猜測。
  findings 列出每一個原因，就像 Source Scanner 的 `INVALID` verdict 印出它們那樣，exit status 是 `2`。
  編譯在另一種情況下也不寫出任何檔案。
  person compiling 判定某個 Deterministic step 的部分工作，是沒有程式的 core work。
  這時它停下，並列出這些 step，各附它所需要的程式。

  一次呼叫若不是成功，就不寫出任何資料。
  一次 Run a step 的呼叫，以下列 outcome 之一結束，而只有第一種會寫出資料：
  - Deterministic step 的輸出，exit status 是 `0`
  - stale script 在任何工作開始之前的 refusal，exit status 是 `4`，standard output 上沒有任何一行
  - 在任何工作開始之前、指名缺少之輸入的 refusal，exit status 是 `2`
  - Cognitive step 的 handoff，exit status 是 `3`：接著由使用者或 Agent 透過 skill 執行該 step
  - 對沒有指名任何 Step Action 之 identifier 的 refusal，exit status 是 `2`。
- **Stopping midway** —— Verify 發現問題時，編譯會在兩個地方之一停下。
  如果 script 違反 contract，或某個 step 產生了它的 Skill Source 沒有說的輸出，缺陷就在 script。
  script 退回 Compile，由 compiler 重新寫出，再由 Verify 從頭檢查。
  差異也可能出在 Skill Source 本身：某個 step 沒有說明它的輸出，或說法有兩種可能的語意。
  這時沒有任何 script 能是正確的，因為沒有定義可以相符。

  這個 skill 目前還不穩定。
  這個問題離開 compile phase，交給 person revising the skill，再以重新編譯的形式回來。
  有人可能修改 script，補上它的來源沒有提供的資訊。
  這時 script 就會做來源沒有說的事。
  這正是本流程不允許的以人手編輯。

  在這兩種情況下，Compile 最後寫出的 Compiled Script 都留在它的位置，而沒有人使用它。
  findings 說明哪些 step 通過、哪些 step 沒有執行及其原因，以及哪些 step 有差異。
- **Re-entering midway** —— 重新編譯是回到 compile phase 的唯一途徑，而且要經過 person revising the skill。
  它在以下情況開始：
  - Check freshness 發現 script 是 stale。
  - Verify 發現來源沒有提供必要的資訊。
  - script 的結果與所需的結果相差太多。

  這時那個人修改 skill，並以 skill 的方式執行它，直到它穩定，再由 compiler 重新編譯。
  Compile 整份寫出 Compiled Script，就像第一次那樣。
  在 call phase，Run a step 只執行一個 Step Action，作為一次各自的呼叫。
  它只在先前各 step 的 step outputs 中找到它們的結果，並以上述 outcome 之一結束。

## 2.5 Naming and Data Structures

skill compiler 如何為它寫出或讀取的資料命名，以及那些資料的結構。

- **Skill Source** —— `SKILL.md`，直接位於某個 skill 自己的目錄中，而那個目錄的上一層目錄名為 `skills`。
- **Compiled Script** —— `skill.py`，位於它的 Skill Source 旁邊、同一個目錄中。
- **Introspection metadata** —— 一份 JSON 文件，script 把它單獨印在 standard output 上，不印其他任何一行。

這兩個檔案並列：

```text
skills/
`-- target_skill/
    |-- SKILL.md       (Skill Source: read when compiling, and by every freshness check)
    `-- skill.py       (Compiled Script: pure CLI script, no built-in UI, supports introspection and multidimensional step execution)
```

這個配置不包括編譯與檢查 skill 之程式的位置。

system 只需要它們能讀取 `skills/*/SKILL.md`，並在它旁邊寫出 `skill.py`。
system 不使用路徑形狀不同的 `SKILL.md`。
路徑的形狀，就是把 Skill Source 與其他所有 Markdown 檔案區分開來的依據。
每一個 step 都必須有一個其他 step 沒有的 identifier。
system 接受有層級、由字元與數字組成的 identifier，例如 `1`、`2`、`3`、`1.1`、`1.2`、`2.a` 與 `2.b`。
**執行時，system 必須永遠依 identifier 傳送呼叫。**

Compiled Script 的欄位，程式從它的文字讀取，而不 import 或執行它：

| Field | Meaning |
|---|---|
| `SOURCE_SHA256` | compiler 編譯它時所依據之 Skill Source 內容的 fingerprint：一個 module 層級的常數，值是一個 string literal |
| `COMPILED_AT` | 編譯的日期與時間：一個 module 層級的常數，值是一個 string literal |
| the module docstring | 以 Skill Source 的 `description` 開頭，接著列出每一個 Step Action 及其 identifier 與 type，以及執行其中一個的命令；對每一個在 Skill Source 中工作沒有執行任何程式的 Deterministic step，說明有人判定那項工作是 chore |

重新編譯時，會讀回這些決定，並把每一項提出作為預設值。
因此對一個沒有改變的 step，不會有任何部分把同一個問題問人兩次。

introspection metadata 的形式如下：

```json
{
  "skill_name": "example_skill",
  "steps": [
    {
      "id": "1.1",
      "name": "Fetch raw data",
      "type": "deterministic_automated",
      "description": "Run a local Python web crawler to fetch data",
      "arguments": []
    },
    {
      "id": "1.2",
      "name": "Analyze article sentiment",
      "type": "cognitive_automated",
      "description": "Call an LLM to classify text sentiment; this system only provides a handoff prompt",
      "arguments": []
    },
    {
      "id": "1.3",
      "name": "Set export path",
      "type": "deterministic_interactive",
      "description": "Requires the user to specify a local backup directory",
      "arguments": [
        {
          "name": "output_path",
          "required": true,
          "type": "path",
          "description": "Target path for export"
        }
      ]
    },
    {
      "id": "2.0",
      "name": "Human creative review",
      "type": "cognitive_interactive",
      "description": "A human and AI jointly review revision suggestions; this system only provides a handoff prompt",
      "arguments": []
    }
  ]
}
```

introspection metadata 的欄位：

| Field | Meaning |
|---|---|
| `skill_name` | `SKILL.md` frontmatter 中的 `name`，或檔案沒有 frontmatter 時，skill 的目錄名稱 |
| `steps` | Skill Source 的每一個 Step Action，依來源的順序，不多也不少：也就是 `--step` 接受的 identifier |
| `steps[].id` | step identifier |
| `steps[].name` | 人讀得懂的 step 名稱 |
| `steps[].type` | step 的 Action type |
| `steps[].description` | 人讀得懂的 step 說明 |
| `steps[].arguments` | step 接受的每一個 input variable |
| `arguments[].name` | input variable 的名稱 |
| `arguments[].required` | 它是否必要 |
| `arguments[].type` | 它的 data type |
| `arguments[].description` | 它的提示說明 |

caller 讀的是這些名稱，而不是它們的語意：拼法不同的 type，沒有任何 caller 認得。

存放代碼標籤的欄位，以及每個欄位可以存放的所有代碼標籤：

| Field | Values |
|---|---|
| `steps[].type` | `deterministic_automated`, `cognitive_automated`, `deterministic_interactive`, `cognitive_interactive` |
| `arguments[].type` | `string`, `integer`, `number`, `boolean`, `path` |

`SOURCE_SHA256` 是 64 個小寫的十六進位數字，`COMPILED_AT` 是帶有 UTC offset 的 ISO 8601 日期與時間。

## 2.6 Derivation Rules

skill compiler 如何取得每一個它無法直接看到的值。

### Step Identifier

- Step Action 的 identifier，是它的 `Step N` 標題中的數字，去掉開頭的零。
- 指示混合了不只一種 Action type 的 step，compiler 依來源的順序把它分成 `N.1`、`N.2`、…。
  每一部分只有一種 type，之後也沒有 caller 會把這個 step 當成一個整體來呼叫。
  其他每一個 step 都保留 `N`。
- 兩個標題有相同的數字時，Skill Source 就不正確。
  否則一個 identifier 會指名兩個不同的 step，而一次呼叫會執行 script 剛好保留的那一個。

### Action Type

compiler 依 Cognitive dimension 與 Execution dimension 的交叉，把每一個 Step Action 歸入四種 Action type 之一：

| Cognitive \ Execution | Automated (headless automatic execution) | Interactive (interactive prompt intervention) |
| :---- | :---- | :---- |
| **Deterministic（只有程式邏輯）** | **1. Deterministic Automated** - *特性*：只有本機的邏輯，不花 token；本系統以一個 step 完成它，不向人提出任何問題。 | **3. Deterministic Interactive** - *特性*：只有本機的邏輯，不花 token；執行之前，人必須在本系統中提供本機的參數。 |
| **Cognitive（依賴 LLM）** | **2. Cognitive Automated** - *特性*：一個 LLM 必須做一項自動化任務。**本系統不做它**；它是一個 handoff 點。 | **4. Cognitive Interactive** - *特性*：LLM 與人必須仔細地一起工作。**本系統不做它**；它是一個 handoff 點。 |

compiler 依以下規則，把每一個 Step Action 放進這張表：

- **Cognitive dimension —— 由 step 的結果選出 dimension，而不是由它指示的字面。**
  讀取、解析、計算、render，或呼叫一個程式能呼叫的 service，都是 Deterministic。
  有些呼叫要經過只有 Agent 能用的介面。
  程式不靠 LLM 就能做出同樣的呼叫時，這樣的呼叫就是 Deterministic。
  它可以經由 service 自己的介面、一個現有的 helper，或一個函式庫來做這次呼叫。
  只有在沒有這樣的途徑時，它才是 Cognitive。

  compiler 不可以用 step 的字面來做決定。
  若它這麼做，它會把一個只是聽起來像分析的 step 交還出去，而得不到任何結果。
  它也會把一個只是聽起來像程式的 step，編譯成一個猜測。
- **Execution dimension —— 由 step 的輸入選出 dimension。**
  從人取得值的 step，不論是隨 request 給出，還是它向人要求，都是 Interactive。
  每一個這樣的值，都是它的一個 input variable，並帶有它所接受的值的種類。
  Skill Source 沒有給它預設值時，這個 input variable 就是必要的。
  不需要協助就能讀到它所有資料的 step，是 Automated step。
  如果 step 需要一個值，卻沒有對應的 input variable，那個值唯一的來源就只是一個猜測。
- **type 與輸入一致。**
  Deterministic Automated step 不需要任何 input variable，而 Deterministic Interactive step 至少有一個。
  否則一個相信 type 正確的 caller，不會為 Automated step 提供任何值，於是根本無法執行它。
- **compiler 呼叫 step 所執行的程式，而不重寫它。**
  Skill Source 的 step 執行一個程式時，compiler 把這個 Deterministic Step Action 編譯成對同一個程式的呼叫。
  有人重寫的程式，可能在沒有人執行過的部分與原本的程式不同。
  原本的程式之後每改一次，這兩個程式就相差得更遠。

### Core Work or Chore

- Deterministic Step Action 的部分工作沒有執行任何程式時，由 person compiling 對它做出決定。
  那個人一個 step 一個 step 地做這件事。
  這項決定說明那部分工作是 core work 還是 chore。
  Compile 不會在沒有那個人的情況下做這項決定。
- compiler 把先前一次編譯的 Compiled Script 所記錄的回答，提出作為預設值。
  這個回答不取代那個人的決定。
  如果那個人沒有回答某個問題，編譯就停下。
- 沒有程式的 core work 會讓編譯停下，而 compiler 不寫出任何檔案。
  這項工作退回給 person revising the skill。
  那個人把它寫成 skill 所執行的程式，並執行 skill，直到它穩定。
  如果由 Compile 寫出這項工作，它就是 skill 從未執行過的運作。

### Source Fingerprint

- Skill Source 的 fingerprint，是它文字的小寫 SHA-256 hex digest。
  計算時，以 UTF-8 decode 文字、去掉 byte-order mark、把每一個 line ending 改成 LF，再以 UTF-8 encode。
  因此 fingerprint 描述的是文字，而不是 byte 的值。
  因此沒有人會把一份沒有改變之 `SKILL.md` 的 CRLF checkout，誤認為修改過的檔案。
- compiler 從它分類的同一份內容計算 fingerprint。
  因此 script 記錄的，正是 compiler 編譯它時所依據的來源。
  如果 compiler 從之後的一次讀取計算它，fingerprint 就會為一份 compiler 從未編譯過的來源背書。
- Compiled Script 沒有 fingerprint，或它的 fingerprint 與目前 Skill Source 的不同時，它就是 **stale**。
  這時由 compiler 重新編譯它。
  Compiled Script 在做任何其他運作之前，就先檢查這一點。
  stale script 會拒絕每一次呼叫，因此沒有任何 caller 會不小心執行它。

## 2.7 Presentation Contract

skill compiler 提供的是資料，而不是報告：Compiled Script（經由它的 introspection metadata），以及每支程式的 outcome。
依這些資料為它的使用者寫出文字的人或 agent，決定那份文字的形式與用字。
本節寫出資料必須講清楚的資訊。
所以，與資料一致的文字，只會給讀它的人正確的資訊。

**introspection metadata 講清楚的事**

- **每一個 Step Action，依來源的順序，不多也不少。**
  metadata 裡沒有的 step，沒有任何部分能把它提供給人。
  Skill Source 沒有、metadata 卻有的 step，是沒有人寫下的運作。
- **每一個 step 的名稱與說明。**
  metadata 只以 identifier 列出某個 step 時，人無法選擇它，因為人無法知道它做什麼。
- **每一個 step 的 Action type，四種之一。**
  不知道 step 之 type 的 caller，無法知道哪些 step 可以在沒有人的情況下執行。
  它執行 Cognitive step，只得到一個 handoff。
  或者它在收集輸入之前就執行 Interactive step，只得到一個 refusal。
- **每一個 input variable，帶有它的提示說明與 data type，以及它是否必要。**
  不知道變數之 data type 的 caller，只能為它提供一個自由文字欄位。
  這時 caller 要到 step 執行時，才會發現值的種類不對。

**outcome 講清楚的事**

- **一次執行的 outcome，只看它的 exit status：成功、refusal、handoff 或 stale refusal。**
  不是從這次執行本身得來的 outcome，例如新出現的 step outputs，分不出 refusal 與 handoff。
- **refusal 的原因。**
  refusal 指名錯在哪裡：缺少的輸入、種類不對的值，或沒有指名任何 step 的 identifier。
  因此 caller 能修正它的 request。
  stale refusal 不在 standard output 上印出任何一行。
  它在 standard error 上說明該重新編譯這份 script，因為沒有任何 request 能修正它。
- **必須做那個被 script 交還出去之 step 的人或 agent。**
  handoff 訊息說明本系統無法做這個 step，而使用者或 Agent 必須為它呼叫 skill。

**每一種呈現都要回答的問題**

1. *沒有結果時，record 與 outcome 給出哪些資料？
   system 在哪裡寫出它沒有用到的項目數量？*
   沒有 Step Action 的 Skill Source，system 不使用它，findings 會說明這一點，compiler 也不寫出任何 Compiled Script。
   沒有工作要做的 step 是成功，並寫出 skill 的該 step 在這種情況下寫出的資料。
   findings 列出 Verify 沒有執行的每一個 step，並附上原因。
   Contract Checker 印出它失敗的檢查數量。
2. *caller 能啟動哪些程式？
   caller 不能啟動的程式，原因是什麼？*
   caller 能啟動三支程式：Compiled Script、Source Scanner 與 Contract Checker 都從命令列執行。
   Compile，以及 Verify 中證明各 step 的部分，都不是程式。
   它們需要 AI automation agent 的判斷，在有人要求編譯某個 skill 時才開始。
3. *有人看到 system 在 caller 自己的環境中正確讀取每一份輸入了嗎？*
   不是每一項。
   Contract Checker 只在 workspace 之外的一個空位置執行 script，在那裡它找不到任何 workspace configuration。
   只有 Verify 從 workspace 要求的執行，才觀察到 Deterministic step 在那裡做的讀取。
   而且只針對 Verify 執行的 step。
   findings 把沒有執行的 step 列為沒有執行。
4. *資料若在 system 之外也取得得到，system 能給出那個位址嗎？*
   Compiled Script 可以：2.5 把它放在它的 Skill Source 旁邊，而一次編譯會在最後指名它的路徑。
   step outputs 是 skill 自己的檔案，位於它的 step 寫出它們的地方。
   system 不為它們提供自己的位址。
5. *caller 把項目的數量縮小之後，record 裡的數字與下一個 step 相符嗎？*
   沒有可以縮小的數量。
   一次呼叫執行一個 Step Action，而 introspection metadata 不論哪一種 request，永遠列出所有 Step Action。
6. *system 對一個批次的項目數量設了什麼上限？
   system 如何拒絕更大的數量，結果又是否可能是一份 system 沒有寫完的 record？*
   沒有批次：一次呼叫執行一個 Step Action，一次編譯使用一份 Skill Source。
   Compile 整份寫出 Compiled Script，而 refusal 或 handoff 不寫出任何資料。
   step 可能在中途失敗，這時它的 step outputs 可能不完整。
   這由 skill 的該 step 決定，而 script 照原樣保留那個 step。
7. *system 拒絕 caller 的 request 之後，caller 必須做哪一個 step？*
   refusal `2` 之後，修正它指名的項目，再執行一次該 step。
   補上缺少的輸入、給出種類正確的值，或使用 introspection metadata 列出的 identifier。
   stale refusal `4` 之後，要求重新編譯這份 script，絕不要自己把 fingerprint 寫進去。
   handoff `3` 之後，透過 skill 執行該 step。
8. *在預設設定下，哪些人與程式可以取得輸出？
   存取範圍變大時，誰會知道？*
   輸出能到達的範圍，不超過 skill 的該 step 所能到達的範圍。
   step 在 script 從工作目錄找到的 workspace 中，於同樣的位置寫出同樣的檔案。

   Source Scanner 與 Contract Checker 不寫出任何在它們結束之後還留著的檔案。
   Contract Checker 只在 workspace 之外的暫存位置執行 script。
   只有對 Skill Source 的修改，才會讓輸出到達更遠，而那項修改會讓 script 成為 stale，直到 compiler 重新編譯它。

## 2.8 CLI

每支程式都是 Python script，由它的 caller 以 `python <program> <arguments>` 執行。
命令列是 caller 存取 system 的唯一途徑。
caller 把參數交給程式，然後讀取 exit status、印出的各行與寫出的 record。
caller 不 import 程式來呼叫它的函式。

三支程式做程式能做的工作。
Compiled Script 在 call phase 運作，Source Scanner 與 Contract Checker 在 compile phase 運作。
2.2 的 request 以 Compiled Script 的參數送達。
step identifier 是 `--step`，每一個 input variable 是以它命名的 option，而要求 introspection 的 request 是 `--export-schema`。
Source Scanner 與 Contract Checker 讀取的每一個位置，也都以參數送達。
這兩支程式都不使用自己的位置。

程式若從自己的位置去找輸入，一旦有人把它搬到別的位置，它就會停止。

Compiled Script 是唯一的例外，而且只針對它的 Skill Source。
它在這份 script 旁邊找到它的 Skill Source，因為 compiler 就在那裡編譯它。

它從工作目錄找到 workspace。
Source Scanner 與 Contract Checker 從 workspace 的根目錄讀取相對位置。
那個根目錄，是從工作目錄往上最近的一個、有 `config.yaml` 且其中有 `skillGroups` 的目錄。
這是因為執行它們的 step，都從那個根目錄指名每一條路徑。
它們照原樣讀取絕對位置，只先展開開頭的 `~`。

以下兩條規則適用於這三支程式：

- **程式的名稱屬於它的 contract。**
  寫來執行某支程式的程序，依名稱找到它。
  如果有人為程式改名，每一個這樣的程序都會壞掉，而沒有任何訊息會告訴你。
- **每一個 exit status 只代表一種結果**，因此執行程式的人只看 status 就能做下一步。
  一個錯誤的命令，可能與一份不正確的來源有相同的代碼。
  這時一個打錯一個字元的路徑，看起來就像 skill 的缺陷。
  一份 stale script，可能與一項失敗的檢查有相同的代碼。
  這時有人會以人手修正它，而不是重新編譯它。

caller 以兩種方式之一使用 Compiled Script：Run a step 與 Introspect（2.4）。
它執行一個 step，或先取得 step 的清單。
使用者介面以 introspection 建立它的 step 清單與輸入欄位。
scheduler 或 Agent 從中得知哪些 step 可以在沒有人的情況下執行，哪些 step 必須交還出去。
終端機前的人，可以在選擇 step 之前，先讀它，或讀 script 自己的說明。


compile phase 中有兩項決定是精確的測試，每一項都由程式做出，而不是由閱讀的人做出。
第一項決定說明 system 是否使用某份 Skill Source。
第二項決定說明某份 Compiled Script 是否遵守它的 contract。

人在閱讀時，一個幾乎正確的錯誤可能會漏過去。
例如，step 標題可能有一個字元不對。
或者 script 可能在它的 metadata 之前多印一行，或等待一個回答，看起來卻與正確的 script 一樣。
只有程式能找出這個差異，而第二項決定還必須執行 script 才行。
每一支程式都從命令列執行，不寫出任何在它結束之後還留著的檔案，也不改變 skill 的目錄。
改變了它所檢查之項目的檢查，會為一個現在已經不存在的項目背書。

- **Compiled Script**，程式 `skill.py` —— 它計算 Check freshness、Introspect 與 Run a step 的結果。
  它一次執行一個 Step Action，或說明它所有的 Step Action。
  - **Invocation** —— `python skill.py --step <id> [--<name> <value> ...]` 執行 identifier 為 `<id>` 的那一個 Step Action（2.6）。
    它的每一個 input variable，都是以它命名的 option。
    `python skill.py --export-schema` 是 introspection，不執行任何工作的邏輯。
    introspection option 是一個特別的 option，script 的說明不顯示它。
    這是因為說明是寫給人看的文字，會隨著人改變。
  - **Standard output** —— 對 introspection，是一份 JSON 文件形式的 introspection metadata，不含其他任何資料（2.5）。
    如果 script 在它之前多印一行 log，每一個 caller 的 JSON parser 都會壞掉。
    對 handoff，是 handoff 訊息（`This step is a cognitive task and cannot be processed by this system. Please have the user or Agent invoke the corresponding Skill separately.`）
  - **Exit status** —— 以下代碼：
    - `0`：成功。
    - `2`：refusal，在任何工作開始之前，並指名錯在哪裡。
      錯誤是缺少必要的輸入、種類不對的值，或沒有指名任何 step 的 identifier。
    - `3`：Cognitive step 的 handoff，在 script 印出 handoff 訊息之後。
    - `4`：stale（2.6），任何一次呼叫都會，包括 introspection，standard output 上沒有任何一行：Check freshness（2.4）結束這次呼叫。
  - **Refuses** —— stale script 的每一次呼叫，以 `4`。
    缺少必要的輸入、種類不對的值，以及沒有指名任何 Step Action 的 identifier，各以 `2`。
- **Source Scanner**，程式 `scan_source.py` —— 它計算 Compile 結果的第一部分。
  它判斷 system 是否使用某份 Skill Source（2.4、2.5）。
  它也列出編譯所依據的項目。
  - **Invocation** —— `python scan_source.py --file <path>`，其中 `--file` 指名要檢查的 `SKILL.md`，必要。
  - **Standard output** —— 以下項目：
    - 路徑是否具有 2.5 接受的形狀
    - skill 的名稱
    - 它內容的 fingerprint（2.6）
    - **step inventory**：每一個 Step Action 的 identifier、標題與所在的行，以及它執行的程式。
      每一支程式都帶有一個標記，說明它是否在 skill 的目錄中。
    - 不會讓來源變得不正確的警告
    - verdict，`valid` 或 `INVALID`，對不正確的來源附上每一個原因。
  - **Exit status** —— 以下代碼：
    - `0`：verdict 是 `valid`。
    - `2`：INVALID，compiler 不可以從這份來源編譯任何 script。
    - `64`：沒有 verdict，因為命令不正確，或檔案不存在或程式無法讀取它。
  - **Refuses** —— 不正確的命令，以及不存在或它無法讀取的檔案，各以 `64`。
- **Contract Checker**，程式 `check_compiled.py` —— 它計算 Verify 結果的第一部分。
  它依本文件為 Compiled Script 定下的 contract 檢查它。
  它只以 caller 的方式使用 script，也讀取它的文字。
  - **Invocation** —— `python check_compiled.py --source <path> --script <path> [--timeout <seconds>]`。
    `--source` 指名 Skill Source，`--script` 指名由它編譯而成的 Compiled Script，兩者都必要。
    `--timeout` 是 script 一次執行的時間上限，超過時程式就認為 script 在等待回答。
    它是選填的，預設值是 60。
  - **Standard output** —— 每一項檢查一行，帶有一個說明它通過或失敗的標記，以及它發現的資料。
    它也印出 script 的 introspection 所列的 Step Action，以及失敗的檢查數量。
  - **Exit status** —— 以下代碼：
    - `0`：每一項檢查都通過。
    - `1`：至少一項檢查失敗。
    - `2`：Skill Source 是 INVALID，程式沒有再檢查其他任何項目。
    - `4`：Compiled Script 是 stale（2.6），程式沒有再檢查其他任何項目。
    - `64`：沒有 verdict，因為命令不正確，或它指名的某個檔案不存在或程式無法讀取它。
  - **Refuses** —— 不正確的命令，以及它指名、卻不存在或它無法讀取的檔案，各以 `64`。

## 2.9 Invariants

在每一個 stage 都成立、沒有例外的規則：

- **沒有任何程式會等人。**
  因為 script 是 headless 的，即使是人呼叫它，它也不等待回答。
  缺少輸入是一個指名它的 refusal，由那個人補上，再執行一次該 step。
  會等待回答的 script，會讓 scheduler 永遠停住，因為沒有人在那裡回答。
- **程式裡沒有 LLM。**
  system 的每一支程式，只依不會改變的規則做決定。
  因此同樣的輸入得到同樣的結果，一次呼叫也不花任何 token。
  Compiled Script 的 Cognitive step 不含任何對 LLM 的呼叫：它以 handoff 結束。
  只有 Compile 與 Verify 會花 token，skill 的每一個版本一次。
  需要 LLM 的程式，會做出一個沒有人能重做一次的判斷。
- **Deterministic 的邏輯不取代 Cognitive step。**
  猜測會執行、回報成功，卻是錯的，而之後沒有任何 step 能分辨它與正確的結果。
  handoff 清楚說明誰必須做這項工作。
- **script 拒絕它不認得的 identifier。**
  script 拒絕一次 identifier 不符合任何 Step Action 的呼叫，而不是忽略它。
  如果 script 忽略一次呼叫，它就是為沒有執行的工作回報成功。

1.4 的目標，以及承載它們的規則：

| Goal | Carried by |
|---|---|
| 行為等同 | 2.4，Run a step 寫出 step outputs 的方式與 skill 的該 step 完全相同，而 Verify 對照來源證明每一個 Deterministic step；2.6 Action Type，compiler 呼叫 step 所執行的程式，而不重寫它 |
| 雙重邊界識別 | 2.1，兩個 dimension；2.6 Action Type，把每一個 Step Action 歸入四種 Action type 之一 |
| 執行與互動分離 | 2.6 Action Type，step 從人取得的每一個值都是它的一個 input variable；上面的「沒有任何程式會等人」 |
| step 自我描述 | 2.5，introspection metadata 的欄位；2.7，metadata 講清楚的事 |
| 可追溯的新鮮度 | 2.6 Source Fingerprint；2.4，Check freshness 在每一次呼叫中最先執行 |
| 穩定後才編譯 | 2.4，重新編譯是回到 compile phase 的唯一途徑，而且要經過 person revising the skill |
| 不花 token | 2.8，call phase 的每一個 stage 都由 Compiled Script 計算；上面的「程式裡沒有 LLM」 |

# 3. Design — "How is the system structured?"

本章寫出 system 的 container、執行 2.4 各 stage 的 component，以及每個 component 如何完成它的工作。
本章沒有 Directory Structure。
執行這些程式的人或 agent 說出它們的位置。
每一個位置都以參數傳給程式，所以本章沒有任何部分依賴這些位置。
唯一重要的位置，也就是 Compiled Script 位於它的 Skill Source 旁邊，是一項 contract，由 2.5 定下。

本章也沒有 Presentation Form。
人不使用 system 自己的任何控制項，因為 2.8 定下了命令列，以及它交回的資料。
呈現資料的人或 agent，決定人看到的資料是什麼形式，如 2.7 所說。

## 3.1 Containers

system 的程式與資料檔，以及使用它們的人與程式：`c4/workspace.dsl` 的 view `Containers`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Container View: SkillCompiler"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>Caller</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>Whoever runs the two programs<br />from a command line, a person<br />or an agent that follows the<br />skill's steps.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Skill Source</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The SKILL.md of the skill<br />that is judged, under a<br />skills directory of the<br />workspace.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Compiled Script</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The skill.py compiled from<br />the Skill Source, which the<br />checker runs only as a caller<br />does.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>Workspace configuration</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The config.yaml with<br />skillGroups that marks the<br />root of the workspace.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 5 ["SkillCompiler"]
      style 5 fill:#ffffff,stroke:#0b4884,color:#0b4884

      6("<div style='font-weight: bold'>Python scripts</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python]</div><div style='font-size: 80%; margin-top:10px'>The two programs that the<br />skill's steps run.</div>")
      style 6 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    1-. "<div>Runs it with the path of a<br />SKILL.md</div><div style='font-size: 70%'>[Command line]</div>" .->6
    6-. "<div>Reads and judges it</div><div style='font-size: 70%'>[File read]</div>" .->2
    6-. "<div>Finds the root of the<br />workspace</div><div style='font-size: 70%'>[File read]</div>" .->4
    6-. "<div>Runs it in an empty temporary<br />directory</div><div style='font-size: 70%'>[Command line]</div>" .->3

  end
```

## 3.2 Components

每個有 component 的 container 的 component。
沒有 component 的 container 在這裡沒有 view，例如資料檔。

### Python scripts

view `Components-scripts`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: SkillCompiler - Python scripts"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>Caller</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>Whoever runs the two programs<br />from a command line, a person<br />or an agent that follows the<br />skill's steps.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff

    2("<div style='font-weight: bold'>Skill Source</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The SKILL.md of the skill<br />that is judged, under a<br />skills directory of the<br />workspace.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Compiled Script</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The skill.py compiled from<br />the Skill Source, which the<br />checker runs only as a caller<br />does.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>Workspace configuration</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The config.yaml with<br />skillGroups that marks the<br />root of the workspace.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 5 ["SkillCompiler"]
      style 5 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 6 ["Python scripts"]
        style 6 fill:#ffffff,stroke:#2e6295,color:#2e6295

        7("<div style='font-weight: bold'>Source Scanner</div><div style='font-size: 70%; margin-top: 0px'>[Component: Python]</div><div style='font-size: 80%; margin-top:10px'>Validates a SKILL.md and<br />prints its step inventory and<br />fingerprint.</div>")
        style 7 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
        8("<div style='font-weight: bold'>Contract Checker</div><div style='font-size: 70%; margin-top: 0px'>[Component: Python]</div><div style='font-size: 80%; margin-top:10px'>Checks a compiled skill.py<br />against its contracts by<br />running it as a caller does.</div>")
        style 8 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

    end

    1-. "<div>Runs it with a SKILL.md and<br />its skill.py</div><div style='font-size: 70%'>[Command line]</div>" .->8
    7-. "<div>Reads and judges it</div><div style='font-size: 70%'>[File read]</div>" .->2
    7-. "<div>Finds the root of the<br />workspace</div><div style='font-size: 70%'>[File read]</div>" .->4
    8-. "<div>Loads it to judge the Skill<br />Source</div><div style='font-size: 70%'>[Python import]</div>" .->7
    8-. "<div>Runs it in an empty temporary<br />directory</div><div style='font-size: 70%'>[Command line]</div>" .->3
    8-. "<div>Judges it by the Source<br />Scanner's procedure</div><div style='font-size: 70%'>[File read]</div>" .->2
    8-. "<div>Finds the root of the<br />workspace</div><div style='font-size: 70%'>[File read]</div>" .->4
    1-. "<div>Runs it with the path of a<br />SKILL.md</div><div style='font-size: 70%'>[Command line]</div>" .->7

  end
```

## 3.3 Core Component Responsibilities

每個 component 一條，寫出它的檔案、畫它的 3.2 view、它唯一的工作與它的邊界。
這些是 2.8 指名的每一個 component，以及沒有任何 system 外部項目呼叫的每一個 component。
跨越邊界的一次修改，就是對兩個 component 的修改。
2.4 的每一個 stage 都由其中一個 component 執行。
若沒有任何 component 執行某個 stage，就沒有人為那項活動寫程式碼。

- **Source Scanner**，檔案 `scripts/scan_source.py` —— 2.8 中執行 Validate（Compile 的第一部分）的程式，畫在 view `Components-scripts` 中。
  它唯一的工作：判斷 system 是否使用某份 Skill Source，並列出編譯所依據的項目。
  這些項目是 Step Action、每一個 step 執行的程式，以及 fingerprint。
  它的邊界：它不改變任何資料，而分類 step 是 Compiler 的事。
- **Contract Checker**，檔案 `scripts/check_compiled.py` —— 2.8 中執行 Check contracts（Verify 的第一部分）的程式，畫在 view `Components-scripts` 中。
  它唯一的工作：對 Compiled Script 做程式能做的每一項檢查。
  它只以 caller 的方式執行 script，並讀取它的文字。
  它的邊界：它不執行任何 Deterministic step 中 skill 的工作，因為證明各 step 是 Compiler 的事。
  它既不改變 skill 的目錄，也不改變 workspace。

component 如何互動：Contract Checker 載入 Source Scanner 的程序，用它檢查 Skill Source。
因此這兩支程式對來源與它的 fingerprint 永遠一致。
這兩支程式都不從命令列呼叫對方。
每一個 stage 剩下的部分，由 2.4 指名的兩個 role 在 system 之外執行：
- **Compiler** 是 1.1 中負責編譯的 AI automation agent。
  它執行 Compile 剩下的部分，也就是 Classify 與 Write，以及 Verify 剩下的部分，也就是 Prove the steps。
  它依照 compile SOP 工作。

  不論它依照哪一套程序，它都依本文件的規則做出 Compiled Script。
  程式能做的決定，它交給 Source Scanner 與 Contract Checker。
  它不編輯 Skill Source。
  它不在沒有人的情況下，自己決定某項工作是 core work 還是 chore。
- 2.2 的 **Compiled Script** 在每一次呼叫時執行 Check freshness、Introspect 與 Run a step。
  2.8 與 2.6 Source Fingerprint 定下它的 contract。
  Compiler 只以 caller 的方式執行它。

## 3.4 Execution Flow

3.3 的每一支程式在運行時如何完成工作。
依序寫出它的 step，用程式碼給它們的名稱。
也寫出每一個分支、每一次重試與平行處理。
也寫出程式自己選擇、而非資料造成的每一個順序。
2.8 每一個命令的呼叫順序，是 `c4/workspace.dsl` 的一個 dynamic view。
本節引用第 2 章的規則，不重述它們。

| Command of 2.8 | Dynamic view |
|---|---|
| `python scan_source.py --file <path>` | `Dynamic-scanSource-file` |
| `python check_compiled.py --source <path> --script <path>` | `Dynamic-checkCompiled-check` |
Source Scanner 與 Contract Checker 執行期間都不等待回答。
它們各自只依它所發現的資料決定 exit status。

### Source Scanner

1. 它把檔案當成文字讀取一次，並從同一份文字計算 fingerprint。
   因此 fingerprint 描述的正是它所檢查的文字。
2. 它檢查路徑的形狀：名為 `SKILL.md` 的檔案，位於上一層目錄名為 `skills` 的目錄中。
3. 有 frontmatter 時，它從 frontmatter 讀取 skill 的名稱。
   無法解析的 frontmatter 會被回報。
4. 它找出所有不在 fenced block 中的標題。
   第一個文字是 `Workflow` 的標題，不論層級，就是 Workflow 區段。
   這個區段結束於下一個同層級或更高層級的標題。
5. 在這個區段中，每一個形如 `Step N` 的標題都是一個 Step Action。
   這個形狀是一個數字，後面接著標題的結尾、一個空格，或標題之前的破折號或 `:`。
   它的 identifier 是這個數字，去掉開頭的零。
   它的範圍延伸到下一個同層級或更高層級的標題。
   只是開頭像 step 標題的標題，例如 `Step 1.5` 或 `Step 2a`，是一個警告，而不是 Step Action。
6. 對每一個 Step Action，它收集該 step 執行的程式。
   程式是 step 的 inline code 或 fenced block 中，每一個帶有程式副檔名的檔名。
   它依第一次出現的順序收集它們。

   這些副檔名是 `.py`、`.js`、`.mjs`、`.cjs`、`.ts`、`.sh`、`.ps1`、`.cmd` 與 `.bat`。
   skill 的目錄之下有同名檔案時，它把這支程式標為在 skill 的目錄中。
   它不看工具產生的目錄。
   只被提到、沒有被執行的名稱，它也會收集。
   哪些名稱是 step 所執行的，由 Classify 判斷。
7. 在以下情況，它的 verdict 是 INVALID：
   - 路徑的形狀不對
   - 沒有 Workflow 區段，或區段中沒有 Step Action
   - 兩個 Step Action 有相同的 identifier。

   否則它的 verdict 是 `valid`。
   順序不對的 step，以及缺少的編號，都是警告。

### Contract Checker

1. 它以 Source Scanner 自己的程序，重新檢查一次 Skill Source。
   因此這兩支程式對來源與它的 fingerprint 永遠一致。
   INVALID 的來源會讓檢查在那裡結束。
2. 它讀取 Compiled Script 的文字，而不執行它。
   它首先檢查記錄的 fingerprint。
   如果 fingerprint 不存在，或與 Skill Source 的不同，檢查就以 script 是 stale 結束。
   接著它檢查記錄的編譯時間。
   它也檢查 script 的文字，或執行它的 interpreter，所能顯示的每一條關於 script 程式碼的規則。
3. 它只以 caller 的方式執行 script，每一次執行都有時間上限。
   首先它執行 script 的說明與 introspection。

   接著，拿著 introspection metadata，它把每一個 Cognitive step 各自當成一次呼叫來執行，並在缺少必要輸入的情況下執行每一個 Interactive step。
   它也執行一個沒有指名任何 step 的 identifier。
   它把 metadata 與 step inventory 比對。
   來源的每一個 step 都必須在，可以是整體或分割後的形式，但不能兩者都有。
   不能有來源沒有的 step，而各 step 必須依來源的順序。

   Deterministic step 所執行、且位於 skill 目錄中的每一支程式，它的名稱都必須出現在 script 的文字中。
   在 skill 目錄中沒有對應檔案的名稱，它不檢查。
   這是因為這樣的名稱，常常只是 step 提到的名稱。
   各次執行之後，它們執行的位置必須仍然是空的。
4. 它把 skill 的目錄複製到第二個暫存位置，並修改複本的 `SKILL.md`。
   接著它執行複本中的 script 兩次：它的 introspection 與它的第一個 step。
   每一次執行都必須以 stale 結束，standard output 上沒有任何一行。
   這兩次執行發生在它們自己的空位置中，執行之後那裡必須仍然是空的。
   除了它的 `SKILL.md`，複本的目錄必須沒有改變。
   程式絕不碰 skill 自己的目錄。
5. 它把 skill 的目錄與第一次執行之前的狀態比對：目錄必須沒有改變。

# 4. Coding — "How should the code be written?"

本章讓程式碼維持高品質，並讓程式在每一個平台上都一樣運作。
它寫出這些項目：

- 程式碼遵守的規則
- 程式碼可以使用的工具
- 程式碼如何保持安全
- 人如何證明程式遵守每一條規則
- 仍然存在的問題。

## 4.1 Key Development Guidelines

- **Strictly Headless** —— 在 `skill.py` 中，不要呼叫 `input()`、`click.prompt()` 或其他任何會等人的函式（2.9）。
  每一個 input variable 都以命令列 option 送達。
  credential 是唯一的例外：script 從 Skill Source 讀取它的同一個環境變數或 key store 讀取它。

## 4.2 Implementation Guidelines and Tools

- 使用 Python 3.10 或之後的版本，來自 workspace 的 `.venv`。
- `click`，用來建立 Compiled Script 的命令列介面；以及 `PyYAML`，Source Scanner 用它讀取 frontmatter。
- 每一個函式都有 type hint。
- 程式以 UTF-8 讀取每一個檔案，並去掉 byte-order mark。
- 對 Compiled Script，`skill.py`：
  - 為每一個 input variable 的 option，給它與宣告的 `type` 相符的 `click` parameter type。
    也就是 `path` 用 `click.Path`，其他的用 `str`、`int`、`float` 與 `bool`。
    因此 script 會在做任何工作之前，拒絕種類不對的值。
  - 以 `hidden=True` 宣告 `--export-schema`。
    caller 給出它時，以 Python 的函式 `json.dumps()` 印出 metadata（2.5），再呼叫 `sys.exit(0)`。
  - 依 2.5 的寫法寫出 `SOURCE_SHA256`、`COMPILED_AT` 與 module docstring。
  - 從目前的工作目錄找出 workspace，也就是 workspace configuration 檔所在的地方。
    不要從 script 檔案自己的位置找它。

## 4.3 Safety and Robustness

- **Refusal 由 `click` 產生** —— `click` 拒絕缺少的必要 option、parameter type 不接受的值，以及沒有指名任何 step 的 identifier。
  最後一種由 script 以 `click.BadParameter` 拋出。
  每一種 refusal 都在任何工作開始之前，以 `click` 對錯誤命令的 status 2 結束 script，也就是 2.8 的 refusal status。

## 4.4 Verification Obligations


本文件寫出的每一條規則、人如何證明這條規則正確，以及由誰證明。
3.3 的每一個 component 都至少在一列中。
這是必要的，因為沒有任何一列證明的 component，沒有人能證明它正確運作。
要證明一條規則正確，人必須看到 system 做出這條規則所說的操作。
只讀過必須做出這個操作的程式碼是不夠的。

這張表是先前各章的規則最後落腳的地方。
沒有一列在這裡的規則，或那一列是 *not verified* 的規則，只在沒有人打破它的時候才成立。
這就等於一條沒有人寫下的規則。

| Claim | Rule | Proven by | Performed by |
|---|---|---|---|
| system 不使用的來源得不到 script | 2.4、2.8 | 格式的 verdict，在 compiler 分類任何 step 之前得出；`INVALID` 的 verdict 讓執行停下 | Source Scanner |
| 每一個 Step Action 有一個 identifier，取自它的 `Step N` 標題 | 2.6 | 出現兩次的數字得到 `INVALID` 的 verdict | Source Scanner |
| compiler 重新編譯 stale script，沒有人使用它 | 2.6、2.8 | 記錄的 fingerprint 對照目前的 Skill Source，在其他任何檢查之前 | Contract Checker |
| stale script 拒絕每一次呼叫 | 2.6、2.8、3.4 | script 從其目錄的一份複本執行，複本的 `SKILL.md` 已被修改；不論 introspection 或執行，它都以代碼 4 結束，standard output 上沒有任何一行 | Contract Checker |
| 沒有任何程式會等人 | 2.9、4.1 | script 的文字中沒有等待輸入的呼叫，而每一次執行都不得到任何輸入，並有時間上限 | Contract Checker |
| Python 3.10+、`click` 與每一個函式的 type hint | 4.2 | interpreter，以及 script 的文字 | Contract Checker |
| introspection 不在說明中，並印出一份 schema 格式的 JSON 文件 | 2.5、2.8 | `--help` 列出 `--step` 但不列出這個 flag；flag 的輸出是一份 parser 能讀的文件，帶有每一個必要的 key、Action type 與 argument `type` | Contract Checker |
| metadata 列出每一個 Step Action，依來源的順序，不多也不少 | 2.5 | 它的 identifier 對照 Skill Source 的 identifier | Contract Checker |
| 輸入與 Action type 相符 | 2.6 | 沒有任何 Deterministic Automated step 需要輸入；每一個 Deterministic Interactive step 都有一個 | Contract Checker |
| Cognitive step 會 handoff | 2.8、2.9 | 每一個都各自當成一次呼叫執行時，印出 handoff 訊息並以 handoff 代碼結束 | Contract Checker |
| script 在做任何工作之前拒絕缺少的輸入 | 2.8、4.3 | 每一個 Interactive step 在缺少必要輸入的情況下執行時，指名缺少的輸入，並以 refusal status 結束 | Contract Checker |
| script 拒絕沒有指名任何 step 的 identifier | 2.8、2.9 | 帶有這種 identifier 的執行以 refusal status 結束 | Contract Checker |
| introspection 與 refusal 不寫出任何資料 | 2.4、2.8 | 每一次執行都發生在 workspace 之外的空位置，每一次執行之後那裡仍然是空的；skill 的目錄沒有改變，stale 複本也只有它的 `SKILL.md` 改變 | Contract Checker |
| Deterministic step 寫出的資料與 skill 的該 step 相同 | 1.4、2.4 | 該 step 在一個不會改變其他執行也使用之資料的輸入上，從 workspace 執行一次；Compiler 把它的結果與其來源 step 所說的輸出比對 | Compiler：先看結果，再做決定 |
| 各自當成一次呼叫執行的 step，在先前各 step 保存的資料中找到先前的工作 | 2.4 | 那次執行的每一個 step 都是一次各自的呼叫 | Compiler |
| 執行程式的 Deterministic step 呼叫那支程式，而不重寫它 | 2.6 | Skill Source 的 Deterministic step 所執行、且位於 skill 目錄中的每一支程式，名稱都出現在 Compiled Script 的文字中；放在別處的程式不檢查 | Contract Checker |
| 沒有程式的 core work 讓編譯停下 | 2.6 | Compiler 在寫出任何東西之前，把每一個工作沒有執行任何程式的 Deterministic step 交給人，並把決定記錄在 Compiled Script 中 | Compiler：由人做決定 |
| Source Scanner 與 Contract Checker 遵守它們的命令列 contract | 2.8 | — | *not verified* |
| 每一個 step 的 Action type 都正確 | 2.6 | Compiler 在寫出任何程式碼之前，把分類交給人看；沒有任何檢查證明它 | *not verified* |
| Cognitive step 不含任何對 LLM 的呼叫 | 2.9 | — | *not verified* |
| script 不從命令列取得 credential | 2.4、4.1 | — | *not verified* |
| script 從工作目錄找出 workspace | 2.4、4.2 | — | *not verified*：從自己的位置找 workspace 的 script，在兩個位置剛好相同時，會遵守每一項檢查 |
| 每一個輸入的 `click` type 都與宣告的 `type` 相符 | 4.2 | — | *not verified* |
| module docstring 以說明開頭，並列出每一個 Step Action | 2.5 | — | *not verified* |
| 沒有人以人手編輯 Compiled Script | 2.4 | — | *not verified*：fingerprint 涵蓋的是 Skill Source，而不是 script |


**標為 not verified 的列**，是人或 agent 必須撰寫的檢查。
除了一項之外，其他都可以由程式來做。

它可以讀取 script 的文字，找出 LLM client，或一個取得 credential 的 option。
它也可以在那份文字中，找出一條從 script 自己的位置算出的路徑。
它也可以找出與宣告的 type 不同的 option type，或不以說明開頭的 docstring。
它也可以對各種來源與 script 執行 Source Scanner 與 Contract Checker，並記錄 script 本身的 fingerprint。
分類是例外：它是一項判斷，也始終是一項判斷。
Compiler 在寫出任何程式碼之前先把它交給人看，因此人能修正它。

## 4.5 Defects

程式做了第 2 章說它們不該做之操作的每一處。
每一處都寫出有人看到它的位置，以及它造成的問題：

目前沒有已知缺陷。
