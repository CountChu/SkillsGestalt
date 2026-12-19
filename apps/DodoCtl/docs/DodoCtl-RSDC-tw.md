# DodoCtl - RSDC

> [[RSDC-Standard]]  `2026-12-13`  `ff9f1b920853`
> [[data-types]]  `2026-12-13`  `3745c7e1c995`
> [[RSDC-App-tmp]]  `2026-12-13`  `fc8ad4cb70ad`
> [[ASD-STE100_ISSUE9.pdf]]  `2026-12-13`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> 技術用字：attribute、body、browser、button、chain、child process、comment、database、dependency、digit、file descriptor、frame、handler、index、integer、interpreter、JSON、kernel、loader、log、memory、midnight、millisecond、model、newline、node、package、parser、pipe、port、prefix、progress、query parameter、runner、schema、shell、stderr、stdin、stdout、stream、task、terminal、toggle、tree、unit test、venv、workspace、wrapper。

- **App**: DodoCtl —— 一頁，把一個 workspace 的 task 顯示成一棵 tree。
  它執行一個 task 或一個 action，並在執行期間顯示輸出。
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

- **The user** —— 在一台電腦上執行一個 workspace 的分析人員。
  user 每天執行這個 workspace 的 task 好幾次，例如報表與儀表板的資料。
  user 必須看到有哪些 task，並按一下就啟動其中一個。
  user 也必須在執行期間讀輸出，並回答一個在等按鍵的 task。
- **Callers** —— 替 user 呼叫這個 app 的每一支程式或每一個頁面：人操作的頁面、AI agent，或一支 script。
- **The maintainer** —— 把 app 的一份複本放進每個 workspace 的人，帶著那個 workspace 的名稱與 task。

## 1.2 Core Vision

user 打開一頁，看到 workspace 的 task 排成一棵 tree。
一個 task 顯示它啟動的 task，即使它們在另一個檔案裡，而每個狀態顯示一次執行走到哪裡。
user 按一下就啟動一個 task，或只啟動它的一個 step，並在它執行時於頁面上讀輸出。

一個 task 可以指名必須在它之前通過的 task，也包括另一個 workspace 的 task。
當其中之一沒有通過時，頁面不執行這個 task，並說出原因。
然後 user 仍可照樣執行這個 task。
app 啟動 workspace 的 task runner，並顯示結果。
但 app 不做 task runner 的工作。

## 1.3 Current Pain Points

現在 user 打開一個 terminal，並啟動 workspace 的 Python 環境。
接著 user 進到正確的目錄，憑記憶打出 task 的名稱。
user 為每個長的 task 留一個 terminal，並在 terminal 裡讀輸出。
app 接手 task 的啟動、輸出，以及對一個在等待的 task 的回答。
app 不判斷一個 task 是否為最新，也不排定 task 的順序。
它也不執行 task 的 step：workspace 的 task runner 繼續做這件工作。

- **user 必須知道每個 task 的名稱。**
  在 user 執行一個 task 之前，user 看不到有哪些 task，也看不到一個 task 啟動哪些 task。
- **一個在等按鍵的 task 在一個 terminal 裡，user 必須再找到它。**
  user 不回答，task 就不繼續。
- **同時執行的兩個 task 會讓彼此停下。**
  task runner 只保存一個資料庫，第二個打開它的執行會帶著 user 看不懂的錯誤停下。
- **user 不知道一個 task 需要的 task 今天是否通過。**
  當 user 在一個失敗的 task 之後執行一個 task，這個 task 會用到不是最新或不存在的資料。

## 1.4 System Goals

- **One click for one task** —— user 從頁面啟動一個 task 或 task 的一個 step，不用命令列。
- **The output while it runs** —— 頁面在 task 寫出輸出時就顯示它，而不是在結束時。
- **Two runs do not stop each other** —— 同時執行的兩個 task 各得到一個 verdict。
- **A task waits for its prerequisites** —— 若一個 prerequisite 今天沒有通過，頁面不啟動這個 task。
  它說出是哪一個 prerequisite，以及原因。
- **One configuration for each workspace** —— 每個 workspace 在一個檔案裡給 app 它的名稱、它的 port 與它的 dodo file，程式碼保持不變。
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
- **User** —— 1.1 的 user，打開頁面、執行 task 並回答它們的人。
- **Maintainer** —— 1.1 的 maintainer，寫一個 workspace 的 app config 並把 app 放進去的人。
- **doit** —— workspace 的 Python 環境的 task runner。
  它連同 dependency 執行一個 task，並給出每個 action 的 verdict。
- **Task** —— dodo file 中的函式 `task_<name>`，它給 doit 一個 task 的 action 與 dependency。
  app 以不含 `task_` 的名稱顯示一個 task。
- **Action** —— task 的一個 step：一個命令，或 doit 呼叫的一個 Python 函式。
  action 在它的 task 中從 0 起算的位置，就是它的 index。
- **Dependency** —— doit 在一個 task 之前執行的 task，因為這個 task 在 `task_dep` 指名它。
- **Nested call** —— 只是一個 doit 命令的 action，例如 `doit -f task.py crawl_1`。
  它在它們的 dodo file 中啟動它指名的 task。
- **Offered task** —— app config 為它的 dodo file 指名的 task。
  app 只顯示並執行 offered task。
- **Task run** —— 由 doit 連同 dependency 執行整個 task。
- **Action run** —— 由 doit 單獨執行一個 task 的一個 action。
- **Verdict** —— doit 以 exit code 0 結束時為 `Pass`，其他所有結束為 `Fail`。
- **Prerequisite** —— 必須通過，另一個 task 的 task run 才能開始的 task。
  它可以在同一個 dodo file、另一個 dodo file，或一個 peer app 執行的 dodo file 中。
- **Peer app** —— app 的另一份複本，在另一個 workspace 中。
  app 讀它的 run record。
- **Run target** —— 一個 dodo file、一個 task，以及 action 的 index：一次執行所執行的項目。
- **Blocked** —— 一個 run target 的狀態：因為一個 prerequisite 未滿足，app 拒絕了它的 task run。
- **Workspace venv** —— workspace 的 Python 環境，它有 `doit` package。
  app config 的欄位 `python` 給出它的 Python 的路徑。
- **ps** —— 作業系統中給出 process 清單的程式。
- **Forge workspace** —— 一個 workspace，它從自己 `config.yaml` 的區塊 `dodoCtl` 得到一份 app 的複本，帶著自己的 app config。

## 2.2 Artifact Types

app 使用的每一種資料：它的定義、它的用途，以及它必須有的內容。
資料分三種：

- **external input**，來自 app 外部的來源，在每一次呼叫之後仍然存在。
  前一次執行寫下的 record，對只讀取它的那一次執行而言是 external input。
- **record**，由 app 寫入，在寫入它的那次呼叫之後仍保留。
- **one-run data**，只存在於一次執行之中，可以來自任何來源。
  對 app 來說，一次執行就是一次呼叫。

**External input**

- **App config** —— app 目錄中的檔案 `app.config.json`。
  它給出標題、port、Python、dodo file 連同它們的 offered task 與 prerequisite，以及 peer app。
- **Dodo file** —— app config 在 `doDoFiles` 指名的、workspace 的一個 Python 檔案，含有它的 task。
  app 列出 task 時與 doit 執行 task 時讀它，且不改它。
  app import 它，所以 app 會執行這個檔案最上層的程式碼。
- **Peer run record** —— peer app 的 run record，在 `peerApps` 每個目錄下的 `.doit-db/records.json`。
  peer app 在它先前的執行中寫它，app 只讀它。
  所以它是先前一次執行的 record，也是 app 的 external input。

**Record**

- **Run record** —— app 目錄中的檔案 `.doit-db/records.json`。
  task run 走到的每個 task 在其中各有一筆。
  這一筆給出該 task 最後一次的開始、結束、狀態與通過。
- **Run database** —— 每個 task 一個、每次 action run 一個的 doit 資料庫檔案，在 app 目錄的 `.doit-db/` 中。
  doit 寫它，也只有 doit 讀它。

**One-run data**

- **The request** —— caller 在一次呼叫中送出的資料：一個 dodo file、一個 task、一個 action index、字 `force`，或一行輸入。
- **The task list** —— 一個 dodo file 的 task，連同它們的 action、dependency 與 nested call。
  app 為一次呼叫從 dodo file 讀它。
- **The outcome** —— app 對那次呼叫的回答：dodo file、標題、一份 task list、一個 refusal，或一次執行的 stream。

## 2.3 System Context

使用 app 的人與程式，以及 app 連到的外部 system：`c4/workspace.dsl` 的 view `SystemContext`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["System Context View: DodoCtl"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>A person who opens the page,<br />expands the task tree, runs a<br />task or one action, and types<br />input for a running task.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    10("<div style='font-weight: bold'>DodoCtl</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Shows the tasks of the<br />configured dodo files as a<br />tree, runs a task or one<br />action through doit, and<br />holds back a task whose<br />prerequisites did not pass.</div>")
    style 10 fill:#1168bd,stroke:#0b4884,color:#ffffff
    2["<div style='font-weight: bold'>Maintainer</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>A person who assembles the<br />app into the app directory of<br />a Forge workspace.</div>"]
    style 2 fill:#08427b,stroke:#052e56,color:#ffffff
    3("<div style='font-weight: bold'>Dodo file</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The dodo files of the user<br />that the configuration names,<br />with their task functions and<br />actions.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>doit</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The task runner of the Python<br />environment, which runs a<br />task with its dependencies<br />and judges each action.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff
    5("<div style='font-weight: bold'>Workspace venv</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The Python that the python<br />key of the configuration<br />names, or else python3 or<br />python on the path, with the<br />doit package; a configured<br />Python puts its directory<br />first on the path of each<br />child.</div>")
    style 5 fill:#999999,stroke:#6b6b6b,color:#ffffff
    6("<div style='font-weight: bold'>Peer app</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Other DodoCtl directories<br />whose run records the app<br />reads for the prerequisites.</div>")
    style 6 fill:#999999,stroke:#6b6b6b,color:#ffffff
    7("<div style='font-weight: bold'>ps</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The process list of the<br />operating system.</div>")
    style 7 fill:#999999,stroke:#6b6b6b,color:#ffffff
    8("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that requires<br />app.js and serves the app<br />under a path of its own.</div>")
    style 8 fill:#999999,stroke:#6b6b6b,color:#ffffff
    9("<div style='font-weight: bold'>Forge workspace</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A workspace whose config.yaml<br />gives the dodoCtl block, and<br />which gets the assembled app<br />directory.</div>")
    style 9 fill:#999999,stroke:#6b6b6b,color:#ffffff

    1-. "<div>Opens the page, expands the<br />tree, runs a task or an<br />action, and sends input</div><div style='font-size: 70%'></div>" .->10
    2-. "<div>Runs the build script</div><div style='font-size: 70%'></div>" .->10
    8-. "<div>Requires app.js and calls<br />createApp</div><div style='font-size: 70%'>[Node.js require]</div>" .->10
    10-. "<div>Finds the configured Python<br />or python3 on the path, asks<br />its version and its doit, and<br />starts each child with it</div><div style='font-size: 70%'>[Process]</div>" .->5
    10-. "<div>Lists the processes under a<br />run each second</div><div style='font-size: 70%'>[Process]</div>" .->7
    10-. "<div>Reads the run records of each<br />peer app</div><div style='font-size: 70%'>[File read]</div>" .->6
    10-. "<div>Imports the dodo file and<br />calls each task function</div><div style='font-size: 70%'>[Python import]</div>" .->3
    10-. "<div>Runs the task with its<br />dependencies</div><div style='font-size: 70%'>[Python import]</div>" .->4
    4-. "<div>Writes the database of the<br />run</div><div style='font-size: 70%'>[File write]</div>" .->10
    10-. "<div>Reads the dodoCtl block and<br />writes the assembled app<br />directory</div><div style='font-size: 70%'>[File read and write]</div>" .->9

  end
```

## 2.4 Dataflow

資料如何在 app 的活動之間移動。
本節寫出各個 stage，以及每個 stage 讀取與寫入的資料。
它也寫出每一份資料的寫入者，以及可以讀取它的 stage 與 role。
它也寫出資料所造成的順序。
一次呼叫依序有以下各 stage：

- **Prepare** 在 app 啟動時讀一次 app config、找到 Python，並讀 run record。
- **Relay** 取得一個 request、做 guard、在 app config 中找到 dodo file，並回答 dodo file 與標題。
- **List** 在一個 child process 中 import 一個 dodo file，並給出它的 task list。
  它只保留 offered task，並依 app config 的順序。
- **Check** 在 task run 之前，把一個 task 的 prerequisite 與 run record 及 peer run record 比對。
- **Run** 為一次 task run 或 action run 啟動 doit，並給那次執行一個 run database。
  它以 stream 送出輸出、progress、process 與 verdict。
- **Record** 把 task run 走到的每個 task 的開始與 verdict 寫進 run record。
  app 啟動時，它也把每個仍為 `running` 的 task 標成 `fail` 與 `interrupted`。
- **Input** 把 request 的一行寫到一個執行中 task 的 stdin。

### Read/Write Table

每一列是一份資料。
這張表是唯一寫出每個 stage 讀寫哪些資料的地方。
對每一份資料，它也是唯一寫出它的種類、寫入者，以及讀取它的每個 stage 或 role 的地方。
沒有任何圖再寫一次這些資訊。

- **Type** —— external input、one-run data 或 record，如 2.2 所定義。
- **Written by** —— 寫入它的每個 stage 或 role。
  external input 沒有寫入者。
  手動修改 external input 的 role 寫在括號裡。
  對先前一次執行的 record，在括號中寫先前那次執行的寫入者。
  也寫出這次執行如何找到這個 record。
- **Made from** —— 只用於 record：寫入者放進 record、或用來產生 record 內容的資料。
  寫入者會讀取這一欄列出的每一份資料。
  只控制寫入者的資料（例如 app config）不在這一欄。
- **Read by** —— 讀取它的每個 stage 或 role。
  讀取一份 record 也寫入它的 stage 兩欄都有：它輪流修改這份 record。

| Data | Type | Written by | Made from | Read by |
|---|---|---|---|---|
| App config | external input | (maintainer) | — | Prepare, Relay, List, Check, Record |
| Dodo file | external input | (user) | — | List, Run |
| Peer run record | external input | (peer app) | — | Check |
| request | one-run data | caller | — | Relay, Check, Run, Input |
| task list | one-run data | List | — | Relay, Record |
| Run record | record | Record | outcome, task list | Prepare, Check, Record |
| Run database | record | Run | — | Run |
| outcome | one-run data | Relay, Check, Run | — | caller, Record, user |

app 外部的 role：caller 提供 request 並讀 outcome。
user 讀頁面，並在兩次執行之間寫 dodo file。
maintainer 在 app 的兩次啟動之間寫 app config。
peer app 在它先前的執行中，以它的 stage Record 寫 peer run record。
app 在 `peerApps` 每個目錄下的 `.doit-db/records.json` 找到那個 record。

### Data Read/Write Rules

本節寫出表中的資料、表寫不出來的資訊。
對每一份資料，它說出這份資料適用在哪裡，以及寫入者是否整份寫入。
它也說出寫入者寫入之後資料是否保持不變，以及由哪個 stage 或 role 刪除它：

- **external input** 不以任何 stage 為寫入者，讀取它的每個 stage 都只讀不寫。
- **request 與 outcome** 只存在於該次呼叫之中。
  run record 保存一次 task run 的開始、結束與 verdict，以及它走到的每個 task 的這些值。
  沒有其他項目保留它們，所以沒有項目刪除它們。
- **The task list** 只在這次呼叫期間存在。
  每次 task run，Record 從 List 取得這次執行走到的每個 dodo file 的 task list。
- **The run record** 只有一個寫入者，Record。
  Prepare 在 app 啟動時讀它一次，並保存在記憶體中。
  Record 改記憶體中的那份複本，並把整個檔案寫到一個暫存檔。
  接著它把那個檔案的名稱改成 run record 的名稱。
  所以寫入中途停下，會留下先前的 run record。
  沒有 stage 刪除任何一筆，但 user 可以刪除這個檔案。
- **Check 讀 Record 在先前呼叫中寫的那幾筆。**
  當 Check 拒絕這次呼叫，這次呼叫只讀 run record。
  對那次呼叫而言，run record 是先前一次執行的 record，因此是 external input，如 2.2 所說。
  先前一次呼叫的 Record 寫了它，而 Prepare 在 app 目錄的 `.doit-db/records.json` 找到它。
- **The run database** 對某人執行過一次以上的每個 task 與每個 action 各有一個檔案。
  doit 寫它，app 沒有 stage 讀它或刪除它。
  目錄 `.doit-db/` 是資料，組裝不得覆寫它。
- **The peer run record** 在每次檢查時重新讀取，app 不寫它。

### Order Imposed by the Data

- **Prepare before all other stages** —— 每個 stage 都用 Prepare 讀到的 app config 與 run record。
- **Relay before List, Check, Run and Input** —— 它們每一個都取得 Relay 檢查過的 dodo file 與 task。
- **Check before Run** —— 只有每個 prerequisite 都滿足，或 request 帶有 `force` 時，Run 才開始一次 task run。
- **Run before Record** —— Record 寫入 Run 給出的 progress 與 verdict。
  app 啟動時，Record 標記 Prepare 讀到的那幾筆。
- **Run before Input** —— Input 只寫給 Run 啟動且尚未結束的 task。
- 沒有任何 stage 讀取後面 stage 寫入的東西。

### Exception Paths

- **Ending with nothing written** —— Relay 的 guard 拒絕的 request 得到狀態 400，什麼都不啟動。
  List 無法 import 的 dodo file 給出狀態 500 與 Python 的錯誤。
  Check 拒絕的 task run 得到狀態 409，附上每個未滿足的 prerequisite，run record 不變。
  給一個沒有在執行的 task 的輸入得到狀態 404。
- **Stopping midway** —— caller 關閉連線時，Run 停止這次執行的 child process。
  task 的 action 啟動的 process 會繼續到結束。
  Record 這時不寫 verdict，task 一直是 `running`，直到 app 下次啟動。
  Python 無法啟動時，stream 在 stderr 給出錯誤，並以 `Fail` 結束。
- **Re-entering midway** —— 每次啟動時，Prepare 把每個仍為 `running` 的 task 標成 `fail` 與 `interrupted`。
  處於那個狀態的 prerequisite 在再次通過前都未滿足。
  只有當某人再按一次 Run，run target 才會再執行。

## 2.5 Naming and Data Structures

app 如何為它寫出或讀取的資料命名，以及那些資料的結構。

- **The app config** —— UTF-8 的 JSON object。
- **The run record** —— UTF-8 的 JSON object，縮排兩個空格，從 key 對應到一筆。
- **The run database** —— task 為 `.doit-db/{dodo}-{task}.db`，action run 為 `.doit-db/{dodo}-{task}-action{n}.db`，其中 `{dodo}` 是 dodo file 不含 `.py` 的名稱。
- **A task name** —— 函式不含 `task_` 的名稱。
  在 app config 的 `tasks` 與 `requires` 中，task 用它函式的名稱，含 `task_`。

run record 一筆的 key 是 dodo file 的絕對路徑，接著 `::`，再接 task 名稱。
所以只有當 app 與每個 peer app 給出相同的絕對路徑時，一個 task 的 key 才在兩邊相同。
移動 workspace 會改變每個 key，此後每個 prerequisite 都沒有執行紀錄。

run record 的一筆：

| Field | Meaning |
|---|---|
| `status` | task 最後的狀態 |
| `start` | task 最後一次開始的時間 |
| `end` | task 最後一次結束的時間 |
| `lastPass` | task 最後一次通過的時間 |
| `interrupted` | app 在執行期間停下時為 `true` |

task list 的一個項目：

| Field | Meaning |
|---|---|
| `name` | task 名稱 |
| `actions` | 每個 action，依 task 中的順序：`kind`、`text`，以及 nested call 的 `invokes` |
| `task_dep` | dependency，依 task 中的順序 |

nested call 的 `invokes` 有 `file`、`as` 與 `tasks`：
- `file` 是這個 call 啟動的 dodo file 在 app config 中的路徑。
  app config 沒有指名那個檔案時，它是 `null`。
- `as` 是 action 所寫的檔案。
- `tasks` 是這個 call 的 task 名稱。

stream 的一個 frame 是一行，`data: ` 接一個 JSON object，再接一個空行。

存放代碼標籤的欄位，以及每個欄位可以存放的所有代碼標籤：

| Field | Values |
|---|---|
| run record 的 `status` | `running`、`pass`、`fail` |
| action 的 `kind` | `cmd`、`python` |
| frame 的 `type` | `stdout`、`stderr`、`progress`、`procs`、`done` |
| progress frame 的 `state` | `start`、`pass`、`fail` |
| `done` frame 的 `status` | `Pass`、`Fail` |
| refusal 的 `error` | `Invalid task name`、`Invalid action index`、`Invalid dodo file`、`Prerequisites not met`、`No running process for this task`、`Invalid JSON from parser` |

run record 中的每個時間都是 UTC、ISO 8601，精確到 millisecond。
prerequisite 原因中的每個時間都是本地時間，`YYYY-MM-DD HH:MM`。

## 2.6 Config Schemas

app 的設定檔必須有的欄位，以及欄位之間的限制。
app 只讀它自己的 `app.config.json`，不讀其他設定檔。
設定檔缺少某個欄位時，app 給出一則訊息，說這個欄位缺少。
app 不替這個欄位補上值。
檔案不是 JSON 時，app 不啟動。
app 不檢查欄位，對缺少的欄位或型別錯誤的欄位也不給訊息。

`app.config.json` 的欄位：

| Field | Meaning | Allowed values | What changing it costs |
|---|---|---|---|
| `title` | app 在它的 workspace 中的名稱，頁面在標題與標頭顯示它 | 文字 | 只有人看到的名稱 |
| `port` | `node server.js` 接收 request 的 port | 沒有其他程式使用的整數 | 重新啟動一次，而每個指向先前 port 的連結都失效 |
| `python` | 執行每個 child process 的 Python，相對於 app 目錄或絕對路徑 | 一個有 `doit` package 的 Python 的路徑，或 `null` 表示用 `PATH` 的 Python | 哪個 doit 執行每個 task，以及每個 action 得到哪個環境 |
| `doDoFiles` | dodo file，每個帶有 `path`、`tasks` 與可選的 `requires` | 一筆或多筆的清單 | 頁面顯示並執行的 task |
| `doDoFiles[].path` | dodo file，相對於 app 目錄 | 一個 Python 檔案的路徑 | 頁面顯示的 dodo file；第一筆是預設檔案 |
| `doDoFiles[].tasks` | 這個檔案的 offered task，依頁面顯示它們的順序 | 含 `task_` 的函式名稱清單 | 頁面顯示的 task；檔案沒有的名稱不顯示，也沒有訊息 |
| `doDoFiles[].requires` | 一個 task 的 prerequisite 清單 | 從含 `task_` 的函式名稱對應到清單的 JSON object；每個項目是同一個檔案的 task 名稱，或 `{ file, task }`，其中 `file` 相對於 app 目錄 | Check 拒絕哪些 task run |
| `peerApps` | peer app 的目錄，相對於 app 目錄 | 路徑清單 | Check 讀的 run record |

app 在啟動時讀這個檔案一次。
對這個檔案的改變，要到下次啟動才生效。
workspace 的另一個 app 也從這個檔案讀 `doDoFiles`，用來畫出 task 的流程。
所以改一個 key 的名稱或移動這個檔案，也會讓那個 app 停下。

欄位 `port` 以前的名稱是 `serverPort`。
`port` 這個名稱，是 workspace 的每個 app 為它的 port 所用的名稱。
只有 `serverPort` 的 app config 會得到作業系統選的 port。
以前由程式碼給出 workspace venv 的路徑，現在由欄位 `python` 給出。
所以 app 在另一個目錄的複本，用它的 app config 給出的 Python。

## 2.7 Derivation Rules

app 如何得到它沒有直接看到的每一個值。

### The Python that runs each child process

- app config 給出 `python` 時，app 用那個路徑，相對於 app 目錄或絕對路徑，不做改變。
  那個檔案不存在時，每次列出與每次執行都顯示啟動的錯誤，而不是另一個 Python 的結果。
- `python` 為 `null` 或不存在時，app 找 `PATH` 的每個目錄。
  在每個目錄中，它先用 `python3`，再用 `python`。
  找不到 Python 時，它直接用名稱 `python3`，不做改變。
- 伺服器通常從一個 workspace venv 未啟用的 terminal 啟動，而在 macOS 上沒有單獨的 `python`。
  所以由 app config 給出 Python 的路徑。
  以前，app 從 app 目錄找 `../../.venv/bin`，而在另一個目錄的複本不給任何訊息就用 `PATH` 的 Python。
- 這是 app 啟動的唯一 interpreter，每次執行都從那個 Python 的 `doit` package 取得 doit。
- 每個 child process 都得到 `PYTHONUNBUFFERED=1`。
  `python` 來自 app config 時，那個 Python 的目錄排在每個 child process 的 `PATH` 最前面。
  那個目錄是一個 venv 的 `bin` 時，每個 child process 也得到 `VIRTUAL_ENV`。
  所以 task 的 action 中的 `python` 或 `doit` 用同一個環境，而 nested doit 會立即寫出它的每一行。

### The dodo file of a request and of the page

- 沒有給 `file` 的 request 用 `doDoFiles` 的第一筆。
- 頁面用 `path` 與它位址的 query parameter `file` 文字相同的那一筆。
  其他每個值，以及沒有 `file` 時，它用第一筆。

### The defaults that the code supplies

- 沒有 `title` 時，app 用 `DodoCtl`。
- 沒有 `doDoFiles` 時，app 用空清單，頁面不顯示任何 task。
- 沒有 `peerApps` 時，app 只讀自己的 run record。
- 沒有 `port` 時，伺服器在作業系統選的 port 上接收 request。
- 沒有 `python` 時，app 用 `PATH` 的 Python，與 `null` 相同。

### If a prerequisite is met

- Check 從 run record 與每個 peer run record 取 prerequisite 最新的一筆。
  最新的一筆是 `start` 與 `end` 中較晚者最晚的那一筆。
- prerequisite 在它那一筆符合下列情形時未滿足：
  - 不存在：`has no run on record`
  - 為 `running`：`is still running, since …`
  - 為 `interrupted`：`did not finish - the app stopped while it ran, from …`
  - 為 `fail`：`failed at …`
  - 最後一次通過在今天本地午夜之前：`last passed at …, before today`
  - 已不是最新：`is out of date: {task} last passed at …, before its prerequisite {prerequisite} passed at …`
- 當 prerequisite 的鏈中在它之上的一個 task，在需要它的 task 之後通過，這個 prerequisite 就已不是最新。
  Check 只沿著這個 app config 的 `requires` 走這條鏈。
  它在這個 app config 沒有指名的 dodo file 的 task 停下。
  它也在先前找過的 task，以及沒有 `lastPass` 的 task 停下。
- 不是名稱也不是 `{ file, task }` 的 prerequisite 未滿足：`is not a prerequisite this app can read`。
- Check 只檢查某人按下的那個 task。
  它不檢查它之下的 dependency 或 nested call 的 task。

## 2.8 Presentation Contract

本節說出 app 可以顯示的資料，以及可以看到它的人。
它也說出使用者必須能夠啟動哪些動作。
最後，它說出使用者看到的資料是否與 app 所做的操作一致。

**app 的輸出講清楚的事**

- **The tasks as a tree.**
  最上層是頁面的 dodo file 的 offered task，依 app config 的順序。
  一個 task 之下是它的 dependency，接著是它的 action。
  一個 nested call 之下是它啟動的 task，即使來自另一個 dodo file。
  若頁面只顯示一份清單，user 看不到一個 task 啟動哪些 task。
- **The tasks that the app does not run.**
  不是 offered task 的 task，以及 app config 沒有指名的 dodo file 的每個 task，都顯示 `not offered`，沒有 Run。
  一個也在自己之上的 task 顯示 `cycle`，所以 dodo file 中的迴圈不會變成頁面上的迴圈。
- **The status of each run target.**
  每個 run target 顯示 `—`、`Running`、`Pass`、`Fail` 或 `Blocked`。
  同一個 run target 的所有 node 顯示相同的狀態與相同的 log。
  對執行開始後頁面才顯示的 node 也是如此。
- **How far a run got.**
  一次執行走到它之下的每個 task 與每個 action 時，把它顯示為 `Running`，接著顯示為 `Pass` 或 `Fail`。
  頁面從 task run 的 progress、nested doit 的各行輸出，以及這次執行的 process 得到這些。
  nested call 的 task 在它的 action 開始時顯示 `Running`，在 action 結束時顯示 action 的 verdict。
  當一個 nested call 啟動了幾個 task 並給出 `Fail`，頁面無法知道是哪個 task 失敗，它們會回到 `—`。
  若頁面只在結束時顯示 verdict，user 看不到一個長的 task 正在哪個 step。
- **The output while the task writes it.**
  一次執行的 log 在 stdout 與 stderr 的每一段到來時就取得它，stderr 用不同的顏色。
  一次執行之下的 target 顯示一行指名這次執行的文字，輸出留在這次執行的 log 中。
- **The cause of a refusal.**
  Check 拒絕的 task run 顯示 `Blocked`、每個未滿足的 prerequisite 及其原因，以及按鈕 Run anyway。
  若頁面顯示 `Fail`，user 會以為 task 執行過且失敗了。
- **A run database that another doit uses.**
  stderr 含有 `DatabaseException` 時，log 多一行，指名資料庫檔案。
  這一行說明 doit 一次只讓一個 process 使用這個資料庫。

**每一種呈現都要回答的問題**

1. *沒有結果時，使用者看到哪些資料？
   app 在哪裡顯示它沒有用到的項目數量？*
   沒有 offered task 時，tree 是空的。
   task list 載入失敗時，tree 顯示 `Failed to load tasks:` 與錯誤。
   沒有輸出的執行顯示空的 log 與它的 verdict。
   頁面不顯示一個 dodo file 中不是 offered task 的 task 數量。
2. *使用者能啟動哪些流程？
   使用者不能啟動的流程，原因是什麼？*
   user 可以啟動下列流程，每一個都是必要的：
   - 打開頁面
   - 打開 tree 的一個 node
   - 執行一個 task
   - 照樣執行一個 blocked 的 task
   - 執行一個 action
   - 送出一行輸入。

   user 無法從頁面改 app config、dodo file 或 run record。
   一個 action 若是它 task 唯一的子項且不展開，就沒有 Run。
   它 task 的 Run 做同樣的工作。
3. *有人看到每一項擷取在使用者自己的環境中都正確運作了嗎？*
   app 不從網路取得資料。
   它讀這台電腦的 dodo file 與 run record。
   有人在瀏覽器中看過試用設定的頁面，即有兩個 task 的 `tests/fixtures/dodo.py`。
4. *如果有人也能從這個 app 以外的位置取得這些內容，app 會給出那個位址嗎？*
   沒有：task 的輸出只在它那次執行的 stream 中。
5. *使用者把檢視範圍縮小之後，畫面上的數字與下一個動作的項目相符嗎？*
   沒有：頁面不顯示數字，而收起的 node 保留它的執行。
6. *app 對一個動作的項目數量設了什麼上限？
   app 如何拒絕更大的數量，這個動作又是否可能在做完所有項目之前停止？*
   app 對 task 的數量、同時執行的數量，或 log 的大小都不設上限。
   伺服器一次執行一個 run target，因為它為每個 task 名稱只保存一個 child process。
   task run 在第一個失敗的 action 停下，就如 doit 讓它停下一樣。
7. *app 拒絕使用者的 request 之後，使用者必須做什麼動作？*
   對 `Blocked`，user 執行 prerequisite，或按 Run anyway。
   對無法 import 的 dodo file，user 改正檔案，再打開一次頁面。
   對 `Fail`，user 讀 log。
8. *在預設設定下，哪些人可以存取 app？
   存取範圍變大時，誰會知道？*
   伺服器在這台電腦所有的網路介面上、在 `port` 接收 request。
   每個 task 以 user 對這台電腦檔案的存取權執行，所以 app 在網路上不安全。
   沒有任何東西告訴人其他電腦可以存取它。

## 2.9 HTTP API

caller——頁面、AI agent、script——可以透過 HTTP 呼叫的每一條路由。
它也寫出每次呼叫執行 2.4 的哪些 stage。

caller 只透過這些路由、或 hub 所掛載的 handler 存取 app。
caller 不 import app 的其他模組，也不讀它內部的檔案。

- `GET /`、`GET /index.html` —— 不執行任何 stage。
  - **Takes** —— 可選的 query parameter `file`，由頁面讀取
  - **Answers** —— 頁面，來自 `public/`
  - **Refuses** —— `public/` 沒有的路徑，狀態 404 與 `{ "error": "Not found" }`。
    走出 `public/` 的路徑，或以 `.` 開頭的名稱，得到同樣的回答。
- `GET /api/dodo-files` —— 執行 Relay。
  - **Takes** —— 沒有資料
  - **Answers** —— app config 的 `doDoFiles`，不做改變
  - **Refuses** —— 不拒絕任何 request
- `GET /api/app` —— 執行 Relay。
  - **Takes** —— 沒有資料
  - **Answers** —— `{ "title": ... }`
  - **Refuses** —— 不拒絕任何 request
- `GET /api/tasks?file={path}` —— 執行 Relay 與 List。
  - **Takes** —— `file`，一個設定好的路徑，或不給 `file` 表示第一個
  - **Answers** —— offered task 的 task list，依 app config 的順序
  - **Refuses** —— guard **Dodo file**，狀態 400。
    無法 import 的 dodo file 給出狀態 500 與 Python 的 stderr。
    無法啟動的 Python 給出狀態 500，`Cannot run {python}: {message}`。
    child process 不是 JSON 的輸出給出狀態 500，`Invalid JSON from parser`。
- `POST /api/run/{task}?file={path}&action={n}&force=1` —— 執行 Relay、Check、Run 與 Record。
  - **Takes** —— task 名稱、`file`，以及可選的 `action` 與 `force`。
    有 `action` 時，app 做一次 action run，Check 與 Record 不運作。
    有 `force=1` 時，Check 不運作。
  - **Answers** —— 一個 `text/event-stream` 的 stream，含 frame `stdout`、`stderr`、`progress`、`procs`，以及結尾的一個 `done`。
    `progress` frame 只來自 task run：它的 dodo file 的一個 task 或 action 開始或結束了。
    `procs` frame 給出這次執行之下所有 process 的命令列，大約每秒一次，只在它們改變時。
  - **Refuses** —— guard **Task name**、**Action index** 與 **Dodo file**，狀態 400。
    帶有未滿足 prerequisite 的 task run 得到狀態 409，`{ error: "Prerequisites not met", unmet: [{ file, task, reason }] }`。
    task 沒有的 index 會以一個 `stderr` frame 與 `Fail` 結束 stream。
    dodo file 沒有的 task 也以這個方式結束 stream。
- `POST /api/input/{task}?action={n}` —— 執行 Relay 與 Input。
  - **Takes** —— task 名稱、可選的 `action`，以及 JSON body `{ "text": ... }`
  - **Answers** —— `{ "ok": true }`。
    沒有 `text` 時，app 寫一個 newline。
  - **Refuses** —— guard **Task name** 與 **Action index**，狀態 400。
    那個 task 沒有執行中的 child process 時，狀態 404，`No running process for this task`。
    不是 JSON 物件的 body 得到狀態 400，`Invalid JSON body`。
- `GET /healthz` —— 不執行任何 stage。
  - **Takes** —— 沒有資料
  - **Answers** —— app 在啟動時找到的值：`title`、`port`、`root`、`configPath`、`doDoFiles`、`peerApps`、`node`、`assembledAt` 與 `preparedAt`。
    它也給出 `python`，含 `configured`、`cmd`、`from`、`venv`、`version`、`doit` 與 `error`。
    所以人在一次執行給出 `Fail` 之前，就看得到哪個 Python 執行 task，以及它有沒有 doit。
  - **Refuses** —— 不拒絕任何 request：回答不帶任何機密

這份清單沒有的路由或 method 得到狀態 404 與 `{ "error": "Not found" }`。

**Guards**

- **Task name** —— 接受由一個以上的字元 `a-z`、`A-Z`、`0-9`、`_` 與 `-` 組成的名稱。
  它在 child process 啟動前，以狀態 400 與 `Invalid task name` 拒絕其他所有名稱。
  它控制 `POST /api/run/{task}` 與 `POST /api/input/{task}`。
  它也丟掉 task 不符合它的每一行 progress。
- **Action index** —— 接受由一個以上數字 `0-9` 組成的 `action`，或沒有 `action`。
  它在 child process 啟動前，以狀態 400 與 `Invalid action index` 拒絕其他所有值。
  它控制 `POST /api/run/{task}` 與 `POST /api/input/{task}`。
  app 從 dodo file 讀 action，而不是從 request。
  所以瀏覽器選擇執行哪個 action，但不選擇它執行的命令。
- **Dodo file** —— 接受與 `doDoFiles` 某個 `path` 文字相同的 `file`，或沒有 `file`。
  它以狀態 400 與 `Invalid dodo file` 拒絕其他所有值。
  它控制 `GET /api/tasks` 與 `POST /api/run/{task}`。
  列出 task 會 import 這個檔案並執行它的程式碼。
  所以是這份清單讓瀏覽器無法執行另一個檔案，檢查路徑則做不到。
- **Prerequisites** —— 當 task 的每個 prerequisite 都如 2.7 所說已滿足，或 request 帶有 `force=1` 時，接受一次 task run。
  它以狀態 409 與 `unmet` 拒絕它。
  它控制沒有 `action` 的 `POST /api/run/{task}`。
  prerequisite 的檔案只是 run record 的一個 key：app 不讀它、不列出它，也不執行它。

## 2.10 Mountable Handler

一個 hub 如何提供這個 app：hub 啟動時，它 require `app.js`，並呼叫 `createApp(options)` 一次。

- `mountedAt` —— app 在其下接收 request 的路徑前綴。
  每一個 request 到達 handler 之前，hub 先從它去掉這個前綴。
- `root` —— app 讀取 app config、dodo file、相對的 `python` 與 `.doit-db/` 的目錄。
  app 先把它變成絕對路徑。
  沒有它時，`app.js` 的目錄就是 root。
- `configPath` —— 另一個 `app.config.json`。

handler 不讀 `mountedAt`。
它依 hub 去掉 prefix 後剩下的路徑回答每個 request。
頁面把每個 request 送到相對於自己的位址，所以頁面在每個 prefix 之下都能運作。

它給出 `(req, res)` handler。
這個 handler 只用 Node 的標準函式庫：hub 給它 `node:http` 的 `req` 與 `res`，不安裝任何 package。
那個 handler 像 app 自己的 server 一樣，提供 2.9 的路由，guard 也包括在內。
程式載入 `app.js` 時，app 的任何部分都不會啟動。
`createApp` 無法讀 app config，或 app config 不是 JSON 時，它帶著錯誤停下，不給 handler。
`createApp` 在給出 handler 之前建立 `.doit-db/` 並讀 run record。

## 2.11 Invariants

在每一個 stage、每一條路由都成立、沒有例外的規則：

- **app 啟動 doit，而不做 doit 的工作。**
  它不判斷一個 task 是否為最新，也不排定 task 的順序。
  它也不執行 action。
  若它這麼做，頁面與命令列對同一個 task 會給出兩個不同的結果。
- **dodo file 是受信任的輸入，瀏覽器則不是。**
  只有 app config 指名一個 dodo file 時，app 才 import 並執行它。
  否則瀏覽器可以讓 app 執行瀏覽器選的檔案中的程式碼。
- **列出 task 不啟動任何 task。**
  若會啟動，只是打開一個 node 的人就執行了一個 task。
- **每次執行都有自己的 run database。**
  doit 一次只讓一個 process 使用一個資料庫。
  若兩次執行用同一個資料庫，第二次會以 `DatabaseException` 停下。
  這只在沒有 task 使用 `file_dep` 或 `targets` 時正確，因為這時資料庫不保存兩個 task 必須共用的資料。
- **一個 run target 一次執行一次。**
  伺服器為每個 task 名稱 `{task}` 或 `{task}#{n}` 保存一個 child process，而不是為每次執行或每個 dodo file。
  同一個 task 名稱的第二次執行會在那份清單中取代第一個 child process，它的輸入會送到第二個。
  兩個有相同 task 名稱的 dodo file 共用這個名稱。
- **頁面的標頭只指名一個設定好的 dodo file。**
  否則標頭會指名一個 app 拒絕的檔案。
- **來自 task 的每個值，它的名稱、action 與輸出，都以文字進入頁面。**
  否則 task 的輸出會在頁面中以 markup 執行。

1.4 的目標，以及承載它們的規則：

| Goal | Carried by |
|---|---|
| One click for one task | 2.9 `POST /api/run/{task}`，2.8 the tasks as a tree |
| The output while it runs | 2.9 一次執行的 stream，2.8 the output while the task writes it |
| Two runs do not stop each other | 2.4 run database，上面第四條規則 |
| A task waits for its prerequisites | 2.7 if a prerequisite is met，2.9 Prerequisites guard |
| One configuration for each workspace | 2.6 Config Schemas |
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

  subgraph diagram ["Container View: DodoCtl"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>A person who opens the page,<br />expands the task tree, runs a<br />task or one action, and types<br />input for a running task.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2["<div style='font-weight: bold'>Maintainer</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>A person who assembles the<br />app into the app directory of<br />a Forge workspace.</div>"]
    style 2 fill:#08427b,stroke:#052e56,color:#ffffff
    3("<div style='font-weight: bold'>Dodo file</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The dodo files of the user<br />that the configuration names,<br />with their task functions and<br />actions.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>doit</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The task runner of the Python<br />environment, which runs a<br />task with its dependencies<br />and judges each action.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff
    5("<div style='font-weight: bold'>Workspace venv</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The Python that the python<br />key of the configuration<br />names, or else python3 or<br />python on the path, with the<br />doit package; a configured<br />Python puts its directory<br />first on the path of each<br />child.</div>")
    style 5 fill:#999999,stroke:#6b6b6b,color:#ffffff
    6("<div style='font-weight: bold'>Peer app</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Other DodoCtl directories<br />whose run records the app<br />reads for the prerequisites.</div>")
    style 6 fill:#999999,stroke:#6b6b6b,color:#ffffff
    7("<div style='font-weight: bold'>ps</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The process list of the<br />operating system.</div>")
    style 7 fill:#999999,stroke:#6b6b6b,color:#ffffff
    8("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that requires<br />app.js and serves the app<br />under a path of its own.</div>")
    style 8 fill:#999999,stroke:#6b6b6b,color:#ffffff
    9("<div style='font-weight: bold'>Forge workspace</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A workspace whose config.yaml<br />gives the dodoCtl block, and<br />which gets the assembled app<br />directory.</div>")
    style 9 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 10 ["DodoCtl"]
      style 10 fill:#ffffff,stroke:#0b4884,color:#0b4884

      11("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML in a browser]</div><div style='font-size: 80%; margin-top:10px'>The page in the browser: the<br />task tree with its Run, Run<br />anyway and Log buttons, and<br />the input row.</div>")
      style 11 fill:#438dd5,stroke:#2e6295,color:#ffffff
      13("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>The process that serves the<br />page and the API, starts the<br />Python children and keeps the<br />run records.</div>")
      style 13 fill:#438dd5,stroke:#2e6295,color:#ffffff
      16("<div style='font-weight: bold'>Python children</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python 3]</div><div style='font-size: 80%; margin-top:10px'>The Python processes that the<br />server starts: the parser of<br />a dodo file, and the runners<br />of a task or of one action.</div>")
      style 16 fill:#438dd5,stroke:#2e6295,color:#ffffff
      20("<div style='font-weight: bold'>Build script</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python 3, PyYAML]</div><div style='font-size: 80%; margin-top:10px'>The script that assembles the<br />app into the app directory of<br />a Forge workspace.</div>")
      style 20 fill:#438dd5,stroke:#2e6295,color:#ffffff
      22[("<div style='font-weight: bold'>App config</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The title, the port, the<br />Python, the dodo files with<br />their offered tasks and<br />prerequisites, and the peer<br />apps.</div>")]
      style 22 fill:#438dd5,stroke:#2e6295,color:#ffffff
      23[("<div style='font-weight: bold'>Run database</div><div style='font-size: 70%; margin-top: 0px'>[Container: doit database files]</div><div style='font-size: 80%; margin-top:10px'>One doit database file for<br />each task and for each action<br />run alone.</div>")]
      style 23 fill:#438dd5,stroke:#2e6295,color:#ffffff
      24[("<div style='font-weight: bold'>Run record</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The run record of each task:<br />when it last started, when it<br />last ended, how, and when it<br />last passed.</div>")]
      style 24 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    1-. "<div>Opens the page, expands the<br />tree, runs a task or an<br />action, and sends input</div><div style='font-size: 70%'></div>" .->11
    2-. "<div>Runs the build script</div><div style='font-size: 70%'></div>" .->20
    11-. "<div>Asks for the dodo files, the<br />title, the tasks, a run and<br />input</div><div style='font-size: 70%'>[HTTP, JSON and server-sent events]</div>" .->13
    8-. "<div>Requires app.js and calls<br />createApp</div><div style='font-size: 70%'>[Node.js require]</div>" .->13
    13-. "<div>Reads the port and the title</div><div style='font-size: 70%'>[File read]</div>" .->22
    13-. "<div>Finds the configured Python<br />or python3 on the path, asks<br />its version and its doit, and<br />starts each child with it</div><div style='font-size: 70%'>[Process]</div>" .->5
    13-. "<div>Starts the parser of one dodo<br />file and reads its task list</div><div style='font-size: 70%'>[Process, JSON on stdout]</div>" .->16
    13-. "<div>Lists the processes under a<br />run each second</div><div style='font-size: 70%'>[Process]</div>" .->7
    13-. "<div>Makes the directory and gives<br />each run its own database<br />file</div><div style='font-size: 70%'>[File system]</div>" .->23
    13-. "<div>Reads the run records at the<br />start, and writes each start<br />and verdict of a whole task</div><div style='font-size: 70%'>[File read and write]</div>" .->24
    13-. "<div>Reads the run records of each<br />peer app</div><div style='font-size: 70%'>[File read]</div>" .->6
    16-. "<div>Imports the dodo file and<br />calls each task function</div><div style='font-size: 70%'>[Python import]</div>" .->3
    16-. "<div>Runs the task with its<br />dependencies</div><div style='font-size: 70%'>[Python import]</div>" .->4
    4-. "<div>Writes the database of the<br />run</div><div style='font-size: 70%'>[File write]</div>" .->23
    20-. "<div>Reads the dodoCtl block and<br />writes the assembled app<br />directory</div><div style='font-size: 70%'>[File read and write]</div>" .->9

  end
```

## 3.2 Components

每個有 component 的 container 的 component。
沒有 component 的 container 在這裡沒有 view，例如資料檔。

### Pages

view `Components-public`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: DodoCtl - Pages"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>A person who opens the page,<br />expands the task tree, runs a<br />task or one action, and types<br />input for a running task.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff

    subgraph 10 ["DodoCtl"]
      style 10 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 11 ["Pages"]
        style 11 fill:#ffffff,stroke:#2e6295,color:#2e6295

        12("<div style='font-weight: bold'>Index</div><div style='font-size: 70%; margin-top: 0px'>[Component: HTML, JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Draws the task tree, starts a<br />run, follows its stream onto<br />every node it reaches, and<br />sends input.</div>")
        style 12 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      13("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>The process that serves the<br />page and the API, starts the<br />Python children and keeps the<br />run records.</div>")
      style 13 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    1-. "<div>Opens the page, expands the<br />tree, runs a task or an<br />action, and sends input</div><div style='font-size: 70%'></div>" .->12
    12-. "<div>Asks for the dodo files, the<br />title, the tasks, a run and<br />input</div><div style='font-size: 70%'>[HTTP, JSON and server-sent events]</div>" .->13

  end
```

### Node server

view `Components-node`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: DodoCtl - Node server"]
    style diagram fill:#ffffff,stroke:#ffffff

    5("<div style='font-weight: bold'>Workspace venv</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The Python that the python<br />key of the configuration<br />names, or else python3 or<br />python on the path, with the<br />doit package; a configured<br />Python puts its directory<br />first on the path of each<br />child.</div>")
    style 5 fill:#999999,stroke:#6b6b6b,color:#ffffff
    6("<div style='font-weight: bold'>Peer app</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Other DodoCtl directories<br />whose run records the app<br />reads for the prerequisites.</div>")
    style 6 fill:#999999,stroke:#6b6b6b,color:#ffffff
    7("<div style='font-weight: bold'>ps</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The process list of the<br />operating system.</div>")
    style 7 fill:#999999,stroke:#6b6b6b,color:#ffffff
    8("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that requires<br />app.js and serves the app<br />under a path of its own.</div>")
    style 8 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 10 ["DodoCtl"]
      style 10 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 13 ["Node server"]
        style 13 fill:#ffffff,stroke:#2e6295,color:#2e6295

        14("<div style='font-weight: bold'>Server</div><div style='font-size: 70%; margin-top: 0px'>[Component: JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Reads the port and the title,<br />calls createApp and listens<br />with its handler on<br />node:http.</div>")
        style 14 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
        15("<div style='font-weight: bold'>App</div><div style='font-size: 70%; margin-top: 0px'>[Component: JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Serves the page, the API and<br />the health answer, checks the<br />prerequisites, starts the<br />Python children, streams a<br />run and writes the run<br />records.</div>")
        style 15 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      11("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML in a browser]</div><div style='font-size: 80%; margin-top:10px'>The page in the browser: the<br />task tree with its Run, Run<br />anyway and Log buttons, and<br />the input row.</div>")
      style 11 fill:#438dd5,stroke:#2e6295,color:#ffffff
      16("<div style='font-weight: bold'>Python children</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python 3]</div><div style='font-size: 80%; margin-top:10px'>The Python processes that the<br />server starts: the parser of<br />a dodo file, and the runners<br />of a task or of one action.</div>")
      style 16 fill:#438dd5,stroke:#2e6295,color:#ffffff
      22[("<div style='font-weight: bold'>App config</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The title, the port, the<br />Python, the dodo files with<br />their offered tasks and<br />prerequisites, and the peer<br />apps.</div>")]
      style 22 fill:#438dd5,stroke:#2e6295,color:#ffffff
      23[("<div style='font-weight: bold'>Run database</div><div style='font-size: 70%; margin-top: 0px'>[Container: doit database files]</div><div style='font-size: 80%; margin-top:10px'>One doit database file for<br />each task and for each action<br />run alone.</div>")]
      style 23 fill:#438dd5,stroke:#2e6295,color:#ffffff
      24[("<div style='font-weight: bold'>Run record</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The run record of each task:<br />when it last started, when it<br />last ended, how, and when it<br />last passed.</div>")]
      style 24 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    11-. "<div>Asks for the dodo files, the<br />title, the tasks, a run and<br />input</div><div style='font-size: 70%'>[HTTP, JSON and server-sent events]</div>" .->15
    8-. "<div>Requires app.js and calls<br />createApp</div><div style='font-size: 70%'>[Node.js require]</div>" .->15
    14-. "<div>Calls createApp and listens<br />with its handler</div><div style='font-size: 70%'>[Node.js require]</div>" .->15
    14-. "<div>Reads the port and the title</div><div style='font-size: 70%'>[File read]</div>" .->22
    15-. "<div>Reads the title, the Python,<br />the dodo files, their tasks<br />and prerequisites, and the<br />peer apps</div><div style='font-size: 70%'>[File read]</div>" .->22
    15-. "<div>Finds the configured Python<br />or python3 on the path, asks<br />its version and its doit, and<br />starts each child with it</div><div style='font-size: 70%'>[Process]</div>" .->5
    15-. "<div>Starts the parser of one dodo<br />file and reads its task list</div><div style='font-size: 70%'>[Process, JSON on stdout]</div>" .->16
    15-. "<div>Lists the processes under a<br />run each second</div><div style='font-size: 70%'>[Process]</div>" .->7
    15-. "<div>Makes the directory and gives<br />each run its own database<br />file</div><div style='font-size: 70%'>[File system]</div>" .->23
    15-. "<div>Reads the run records at the<br />start, and writes each start<br />and verdict of a whole task</div><div style='font-size: 70%'>[File read and write]</div>" .->24
    15-. "<div>Reads the run records of each<br />peer app</div><div style='font-size: 70%'>[File read]</div>" .->6

  end
```

### Python children

view `Components-python`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: DodoCtl - Python children"]
    style diagram fill:#ffffff,stroke:#ffffff

    3("<div style='font-weight: bold'>Dodo file</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The dodo files of the user<br />that the configuration names,<br />with their task functions and<br />actions.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>doit</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The task runner of the Python<br />environment, which runs a<br />task with its dependencies<br />and judges each action.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 10 ["DodoCtl"]
      style 10 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 16 ["Python children"]
        style 16 fill:#ffffff,stroke:#2e6295,color:#2e6295

        17("<div style='font-weight: bold'>Dodo parser</div><div style='font-size: 70%; margin-top: 0px'>[Component: Python]</div><div style='font-size: 80%; margin-top:10px'>Imports one dodo file, calls<br />each task function and prints<br />the tasks with their actions<br />and nested doit calls as<br />JSON.</div>")
        style 17 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
        18("<div style='font-weight: bold'>Task runner</div><div style='font-size: 70%; margin-top: 0px'>[Component: Python]</div><div style='font-size: 80%; margin-top:10px'>Runs one whole task through<br />doit, and reports the start<br />and the verdict of each task<br />and action on fd 3.</div>")
        style 18 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
        19("<div style='font-weight: bold'>Action runner</div><div style='font-size: 70%; margin-top: 0px'>[Component: Python]</div><div style='font-size: 80%; margin-top:10px'>Runs one action of a task<br />through doit, as a task of<br />that one action under the<br />same name.</div>")
        style 19 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      13("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>The process that serves the<br />page and the API, starts the<br />Python children and keeps the<br />run records.</div>")
      style 13 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    13-. "<div>Starts the parser of one dodo<br />file and reads its task list</div><div style='font-size: 70%'>[Process, JSON on stdout]</div>" .->17
    13-. "<div>Starts a whole task, reads<br />its output and progress, and<br />writes input to it</div><div style='font-size: 70%'>[Process, stdin, stdout, stderr and fd 3]</div>" .->18
    13-. "<div>Starts one action, reads its<br />output, and writes input to<br />it</div><div style='font-size: 70%'>[Process, stdin, stdout and stderr]</div>" .->19
    17-. "<div>Imports the dodo file and<br />calls each task function</div><div style='font-size: 70%'>[Python import]</div>" .->3
    18-. "<div>Loads the dodo module</div><div style='font-size: 70%'>[Python import]</div>" .->3
    18-. "<div>Runs the task with its<br />dependencies</div><div style='font-size: 70%'>[Python import]</div>" .->4
    19-. "<div>Loads the dodo module</div><div style='font-size: 70%'>[Python import]</div>" .->3
    19-. "<div>Runs one action as a task of<br />its own</div><div style='font-size: 70%'>[Python import]</div>" .->4

  end
```

### Build script

view `Components-build`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: DodoCtl - Build script"]
    style diagram fill:#ffffff,stroke:#ffffff

    2["<div style='font-weight: bold'>Maintainer</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>A person who assembles the<br />app into the app directory of<br />a Forge workspace.</div>"]
    style 2 fill:#08427b,stroke:#052e56,color:#ffffff

    9("<div style='font-weight: bold'>Forge workspace</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A workspace whose config.yaml<br />gives the dodoCtl block, and<br />which gets the assembled app<br />directory.</div>")
    style 9 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 10 ["DodoCtl"]
      style 10 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 20 ["Build script"]
        style 20 fill:#ffffff,stroke:#2e6295,color:#2e6295

        21("<div style='font-weight: bold'>Build app</div><div style='font-size: 70%; margin-top: 0px'>[Component: Python]</div><div style='font-size: 80%; margin-top:10px'>Copies the components, keeps<br />node_modules and .doit-db,<br />and writes app.config.json<br />from the dodoCtl block.</div>")
        style 21 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

    end

    2-. "<div>Runs the build script</div><div style='font-size: 70%'></div>" .->21
    21-. "<div>Reads the dodoCtl block and<br />writes the assembled app<br />directory</div><div style='font-size: 70%'>[File read and write]</div>" .->9

  end
```

## 3.3 Core Component Responsibilities

每個 component 一條，寫出它的檔案、它執行 2.4 的哪些 stage、它唯一的工作與它的邊界。
跨越邊界的一次修改，就是對兩個 component 的修改。
2.4 的每一個 stage 都由其中一個 component 執行。
若沒有任何 component 執行某個 stage，就沒有人為那項活動寫程式碼。

- **Server**，檔案 `server.js` —— 做 2.4 的 Prepare 的一部分，在 3.2 的 view `Components-node` 中。
  它唯一的工作：讀 `port` 與 `title`，取得 App 的 handler，並以 `node:http` 開始 listen。
  它的邊界：它自己不提供任何路由。
  加在這裡的路由，是 hub 不提供的路由。
- **App**，檔案 `app.js` —— 做 2.4 的 Prepare、Relay、Check、Record 與 Input，在 3.2 的 view `Components-node` 中。
  它也做 List 的一部分與 Run 的一部分。
  它唯一的工作：讀 app config、為每個 request 選路由、做 guard，並啟動每個 child process。
  它也送出 `public/` 的檔案、以 stream 送出一次執行、保存 child process，並寫 run record。
  它的邊界：它不讀 dodo file，也不執行 action。
  伺服器讀到的 dodo file，是 doit 不會以同樣方式看到的檔案。
- **Dodo parser**，程式 `app.js#parseDodo` —— 做 2.4 的 List 的一部分，在 3.2 的 view `Components-python` 中。
  它唯一的工作：import 一個 dodo file、呼叫每個 `task_` 函式，並把每個 task 連同它的 action 以 JSON 寫到 stdout。
  它的邊界：它不啟動 doit。
  啟動 doit 的清單，就是執行 task 的清單。
- **Task runner**，程式 `app.js#TASK_RUNNER` —— 為 task run 做 2.4 的 Run 的一部分，在 3.2 的 view `Components-python` 中。
  它唯一的工作：透過 doit 執行一個 task，並把每個 task 與 action 的開始與 verdict 寫到它的第四個 pipe。
  它的邊界：它的 wrapper 呼叫 doit 原本的函式，不改變執行中的任何東西。
- **Action runner**，程式 `app.js#ACTION_RUNNER` —— 為 action run 做 2.4 的 Run 的一部分，在 3.2 的 view `Components-python` 中。
  它唯一的工作：從 dodo file 讀 task 的 action `{n}`。
  接著它給 doit 一個只有那一個 action、名稱相同的 task。
  它的邊界：它從 dodo file 讀 action，而不是從 request。
- **Index**，檔案 `public/index.html` —— 不做 2.4 的任何 stage，在 3.2 的 view `Components-public` 中。
  它唯一的工作：顯示 tree、啟動某人選的每個 task 或 action，並在每個 node 上顯示 stream。
  它的邊界：它從 2.9 的路由取得每個 task，不保存其他 task 資料。
- **Build app**，檔案 `build/build_app.py` —— 不做 2.4 的任何 stage，在 3.2 的 view `Components-build` 中。
  它唯一的工作：把 app 複製到一個 Forge workspace 的 app 目錄。
  它也從那個 workspace 的 `config.yaml` 的區塊 `dodoCtl` 寫出 `app.config.json`。
  它的邊界：它不寫、不刪除，也不進入 `node_modules/` 與 `.doit-db/`。

component 如何互動：Server 把每個 request 交給 App 的 handler。
Index 呼叫 2.9 的路由，並讀一次執行的 stream。
App 以 `-c` 的引數帶入每個 Python child 的程式，並以引數帶入它的值來啟動它。
Dodo parser 在 stdout 給出 task list。
Task runner 與 Action runner 在 stdout 與 stderr 給出輸出，Task runner 在第四個 pipe 給出 progress。
App 把一次執行的輸入寫到它 child process 的 stdin。

**Node serves and spawns, and Python decides。**

伺服器選路由、做 guard，並啟動每個 child process。
它也讀一次執行的 progress、process 與輸出，並以 frame 送出。
但伺服器也做 app 的一部分邏輯。
它依 app config 的順序保留 offered task、判斷 prerequisite 是否滿足，並寫 run record。
doit 與 Python child 選擇每個 task 與每個 action，並給出每個 verdict。
server 完全不解析 app 的邏輯，所以換掉 kernel，就換掉了這個 app。

## 3.4 Execution Flow

3.3 的每一個 component 在運行時如何完成工作。
依序寫出它的 step，用程式碼給它們的名稱。
也寫出每一個分支、每一次重試與平行處理。
也寫出程式碼自己選擇、而非資料造成的每一個順序。
使用者能啟動的每一個流程，它的呼叫順序是 `c4/workspace.dsl` 的一個 dynamic view。
本節引用第 2 章的規則，不重述它們。

| Flow the user can start | Dynamic view |
|---|---|
| Open the page | `Dynamic-index-load` |
| Open a node of the tree | `Dynamic-index-load` |
| Run a task | `Dynamic-index-runTask` |
| Run a blocked task all the same | `Dynamic-index-runTask` |
| Run one action | `Dynamic-index-runAction` |
| Send a line of input | `Dynamic-index-send` |

當頁面已有一個 dodo file 的 task list，那個檔案的 node 就用那份清單，不呼叫任何路由。

### Server

1. `main` 從 `app.config.json` 讀 `port` 與 `title`。
2. 它以 `server.js` 的目錄與 app config 的路徑呼叫 `createApp`。
3. 它把 handler 交給 `http.createServer`，在 `port` 上 listen，並寫出 `{title} running at http://localhost:{port}`。
4. `main` 只在 `require.main === module` 時執行。

### App

1. `createApp` 把 `root` 變成絕對路徑、讀 app config，並如 2.7 所說，以欄位 `python` 呼叫 `findPython`。
   `probePython` 取得那個 Python 的版本與它的 `doit` 的版本，供 `/healthz` 使用。
2. 它建立 `.doit-db/`、以 `readRecords` 讀 run record，並把每筆 `running` 標成 `fail` 與 `interrupted`。
3. `handler` 依 method 與 `?` 之前的路徑選擇路由，並以 `URLSearchParams` 讀 query。
   對不在 `/api/` 之下的路徑的 `GET` 交給 `serveStatic`，它送出 `public/` 的一個檔案。
4. 對 `GET /api/tasks`，`findDoDoEntry` 做 guard Dodo file，`parseDodo` 啟動 Dodo parser。
   接著路由依 `tasks` 的順序保留 offered task，並給每個 `invokes` 它設定好的路徑，或 `null`。
5. 對 `POST /api/run/{task}`，路由做 guard Task name、Action index 與 Dodo file。
   沒有 `action` 也沒有 `force=1` 時，`unmetPrerequisites` 以 `latestRecord` 與 `staleLink` 做 Check。
6. `dbFileFor` 給出 run database，路由以 `spawn` 啟動 child process。
   task run 的 child process 有四個 pipe，action run 的有三個。
   `runningProcesses` 以 `runKey` 保存 child process。
7. 對 task run，`recorderFor` 為這個 task 寫入 `running`，並依 frame 的順序把每個 `progress` frame 寫進 run record。
   對 nested call 的 action，它從 Dodo parser 取得那個 dodo file 的 task list。
   接著它把這個 call 之下的每個 task 標成 action 的狀態。
   在 `done` 時，它標成 `running` 的每個 task 都得到這次執行的 verdict。
8. `progressFrame` 讀第四個 pipe 的每一行，並丟掉不正確的行。
9. `readProcs` 每秒執行 `ps -axo pid=,ppid=,args=`，保留 child process 之下的 process，並在它們改變時送出 `procs` frame。
10. stdout 與 stderr 的每一段都以 frame 送出。
    stderr 含有 `DatabaseException` 時，路由多送一個帶有 2.8 那一行的 `stderr` frame。
11. `finish` 只送出 `done` 一次。
    無法啟動的 child process 會給出 `error` 與 `close`，只有第一個結束 stream。
12. caller 在 `done` 之前關閉連線時，路由停止 child process。
13. 對 `POST /api/input/{task}`，`readJsonBody` 讀 body，路由以 `runKey` 找到 child process。
    接著它把文字寫到那個 child process 的 stdin。

### Dodo parser

1. 它進到 dodo file 的目錄，以 `importlib` import 這個檔案。
2. 它依名稱的順序，呼叫每個名稱以 `task_` 開頭的函式。
3. 對每個 action，`describe` 為字串或字串清單給出 `cmd`，為其他每個 action 給出 `python`。
4. `invokes` 讀只是一個 `doit` 命令的 `cmd`。
   這個命令有 `doit`、可選的 `run`、可選的 `-f` 或 `--file` 帶一個檔案，以及一個以上的 task 名稱。
   以 `-` 開頭的其他字、shell 字元，或沒有 task 名稱，都不給 `invokes`。
5. 它把清單以 JSON 寫到 stdout。

### Task runner

1. 它以 doit 的 `get_module` 載入 dodo file，這會把檔案的目錄放在 `sys.path` 最前面。
2. `Reporting`，一個 `ModuleTaskLoader`，載入檔案的每個 task，`wrap` 包住它的 `execute`。
   一個 task 開始時，`wrap_action` 包住它每個 action 的 `execute`。
3. 每個 wrapper 在 file descriptor 3 上寫 `start`，接著呼叫原本的函式，再依 `BaseFail` 寫 `pass` 或 `fail`。
4. `DoitMain` 以 `--db-file` 執行 task，它的 exit code 回到伺服器。

### Action runner

1. 它以 `get_module` 載入 dodo file，並呼叫 task 的函式。
2. 檔案沒有這個 task，或 task 不是一個 task 時，它帶著訊息停下。
   task 沒有 action `{n}` 時，它也停下。
3. 它建立一個名稱相同、只有 action `{n}`、帶著 task 的 `verbosity` 的 task。
4. `OneAction`，一個 `TaskLoader2`，把那個 task 與 dodo file 的 `DOIT_CONFIG` 交給帶著 `--db-file` 的 `DoitMain`。

### Index

1. `loadPageFile` 取得 dodo file 與標題，並如 2.7 所說選出頁面的 dodo file。
2. `loadTasks` 取得 task list，以 `taskNode` 顯示每個 offered task，並把每個最上層的 task 展開一層。
3. node 展開時，`buildTask` 顯示 dependency，接著顯示 action。
   `containedNode` 把不是 offered task 的 task，或在自己之上的 task，顯示為沒有子項的 node。
   `taskListOf` 對每個 dodo file 取得 task list 一次，並保存它。
4. `startRun` 送出執行，並讀 stream 的 frame。
   狀態 409 讓 run target 成為 `Blocked`。
5. `descendantsOf` 從 task list 找出這次執行之下的每個 run target，`settleUnder` 設定它們每一個。
6. `progress` frame 交給 `applyProgress`。
   stdout 的一行 `.  {task}` 交給 `liveStart`，`procs` frame 連同 `commandIsAction` 交給 `applyProcs`。
7. 執行失敗時，`failurePairs` 讀輸出中 `TaskFailed - taskid:` 與 `Command failed:` 的行，`readCall` 標出失敗的 action。
8. `sendInput` 送出輸入列的文字。
9. `expandAll` 與 `collapseAll` 展開與收起 node，不執行任何 task。

### Build app

1. `find_workspace` 找出往上最近、含有帶 `skillGroups` 的 `config.yaml` 的目錄，或用 `--workspace`。
2. `load_skill_config` 讀區塊 `dodoCtl`，`title`、`serverPort` 或 `doDoFiles` 缺少時，`assert_required_keys` 停下。
3. 它把每個 component 複製到 app 目錄，不碰 `node_modules/` 與 `.doit-db/`。
4. 它寫 `app.config.json`，再讀一次，當一個 key 或值不同時停下。

## 3.5 Directory Structure

app 的檔案在檔案系統中的位置，以及把它們分層的規則。
根目錄的檔案啟動並提供 app。
`public/` 是頁面，`build/` 是組裝進 Forge workspace，`docs/` 是文件。
`tests/` 是 unit test 與試用的 dodo file。
Python child 是 `app.js` 中的文字，不是檔案。
`app.js#TASK_RUNNER` 是 `app.js` 中的文字 `TASK_RUNNER`。

- `server.js` —— Server
- `app.js` —— App，以及 Dodo parser、Task runner 與 Action runner 的文字
- `public/index.html` —— Index
- `build/build_app.py` —— Build app
- `app.config.json` —— 2.6 的 app config，供在這個目錄中試用，`python` 設為 `null`
- `start.cmd` —— 在 Windows 上於這個目錄啟動 `node server.js`
- `README.txt` —— 如何啟動 app 與如何執行它的 unit test，給沒有寫這個 app 的人
- `tests/app.test.js` —— App、Dodo parser、Task runner 與 Action runner 的 unit test，用 `node:test`
- `tests/server.test.js` —— Server 的 unit test，用 `node:test`
- `tests/fixtures/dodo.py` —— 有兩個 task `hello` 與 `after` 的 dodo file，供試用
- `.gitignore` —— 讓 `.doit-db/` 不進 git
- `.doit-db/` —— 2.2 的 run record 與 run database，不在 git 中
- `.imp-app.json` —— 改變過 app 的命令的紀錄
- `docs/` —— 本文件、它的 twin、wireframe 與 C4 model

**什麼可以搬動，搬動的代價是什麼。**
移動 app 目錄會改變 run record 的 key，此後每個 prerequisite 都沒有執行紀錄。
你可以把整個目錄複製到別處，不經修改就在那裡執行。
這是因為 app 只讀 2.6 的 `app.config.json`。
它以自己的目錄為基準算出每一個路徑。

在另一個目錄的複本不需要安裝任何 package。
它用 `python` 給出的 Python，所以相對的 `python` 必須從新的目錄看也正確。
`python` 設為 `null` 時，它用 `PATH` 的 Python。

## 3.6 Presentation Form

本節寫出 2.8 裡的每一條「使用者必須能夠……」，以及提供它的 component。
它也寫出它呈現給人的形式（控制項、頁面或捷徑），以及有幾個。
它也寫出使用者用來認得它的名稱。

| Capability | Component | Form | Name the user sees |
|---|---|---|---|
| Open the page | Index | 一頁，一棵 tree | app config 的標題 |
| Open a node of the tree | Index | 每個有子項的 node 一個 toggle | `▸` 與 `▾` |
| Run a task | Index | 每個 task 的 node 一個按鈕 | `Run` |
| Run a blocked task all the same | Index | 每個 blocked task 的 node 一個按鈕 | `Run anyway` |
| Run one action | Index | 每個 action 的 node 一個按鈕，但當 task 唯一的 action 不展開時，那個 action 沒有 | `Run` |
| Send a line of input | Index | 每個執行中 target 的 node 之下一個文字欄位與一個按鈕 | `Send` |

按鈕 `Expand all` 與 `Collapse all`，以及每個 node 的按鈕 `Log`，不在表中。
它們只改變你看到頁面的哪一部分，拿掉它們後每項檢查仍然正確。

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
- **只有 `findPython` 選擇 interpreter。**
  若有第二個位置選擇 interpreter，頁面執行的 Python 會與 task 的 action 不同。
- **只有 `dbFileFor` 產生 run database 的路徑。**
  這樣每個資料庫一個 process 的規則就只在一個位置。
- **progress 只來自第四個 pipe，絕不在輸出中。**
  所以 task 寫出的任何東西都不會看起來像 progress，而 action 的 process 拿不到這個 pipe。
- **Python child 的每次執行都透過 doit 的 Python 介面取得 doit，而不是透過 `doit` 命令。**
  所以由一個 interpreter 決定執行哪個 doit。
- **程式碼中沒有 workspace、dodo file 或 port。**
  app 只從 app config 知道它們每一個。

## 4.2 Implementation Guidelines and Tools

- Node 22 或之後的版本，Python 3.10 或之後的版本。
- **Node 與 Python 只用標準函式庫。**
  不 `npm install`、不 `pip install`、不用 CDN，也不用頁面打開時才下載的字型。
  app 必須能在一台沒有安裝任何套件的電腦上執行。
- workspace venv 的 Python 有 doit 0.37。
  task run 用 `doit.doit_cmd.DoitMain` 搭配 `doit.cmd_base.ModuleTaskLoader`。
  action run 用 `DoitMain` 搭配 `doit.cmd_base.TaskLoader2` 與 `doit.task.dict_to_task`。
  progress 包住 `Task.execute(stream)` 與每個 action 的 `execute(out, err)`，並依 `doit.exceptions.BaseFail` 給出 verdict。
  改了其中之一的 doit 版本，會讓執行或它們的 progress 停下。
- 伺服器使用 CommonJS module，頁面是一個帶有自己 style 與 script 的 HTML 檔案。
- 伺服器用 `node:http`，由 app 送出 `public/` 的檔案。
  以前，app 用 package `express` 處理路由、JSON body 與 `public/` 的檔案。
  那個 package 在每份複本中都需要 `npm install`，所以現在由 app 自己做這三件事。
- unit test 用 `node:test` 與 `node:assert`，以 `node --test tests/app.test.js tests/server.test.js` 執行。
  執行 task 的測試需要 `PATH` 上有一個帶 `doit` package 的 Python。
  沒有它時，這些測試不執行，每一個都給出原因。
  這些測試從 `app.config.json` 讀 port，不改變它。
- app config、run record 與每個 frame 都是 UTF-8 的 JSON。

## 4.3 Safety and Robustness

- **命令列上不放任何機密。**
  其他每一個行程都能讀到行程清單，所以密碼只經由 `stdin` 送到 Python。
- **2.9 的 guard 在 Python kernel 內部再強制執行一次。**
  否則只要有一條路由沒有做檢查，server 就會把 request 送往它後方的網路。
- **每一個抵達頁面的值都要經過跳脫，兩種引號都包括在內。**
  否則來自 request 或檔案的值，會在頁面上被當成 markup 執行。
- **頁面把 task 的每個值以文字放進頁面，絕不放進 markup 的 attribute。**
  `escapeHtml` 不改變引號字元，所以它只對文字安全。
- **無法啟動的 child process 只回答一次。**
  `error` 與 `close` 都會來，第二個不得寫入第一個已結束的回答。
- **關閉的連線會停止它的 child process。**
  否則頁面關閉後執行仍繼續，沒有人讀它的輸出。
- **Record 把 run record 寫到一個暫存檔，再改那個檔案的名稱。**
  否則寫入中途停下會留下不是 JSON 的 run record，每個 prerequisite 都沒有執行紀錄。
- **伺服器必須留在這台電腦上。**
  每個 task 以 user 對所有檔案的存取權執行，所以 app 在網路上不安全。
- **不要為了讓一個改變能運作而放寬 guard。**
  被 guard 擋下的改變就是錯誤的改變。

## 4.4 Platform Traps

只收錄產生過「有人以為正確、實際上卻不正確」結果的問題：

- **doit 只保存一個資料庫，而它的資料庫一次只讓一個 process 使用。**
  在另一個 task 執行期間啟動的 task，帶著 `DatabaseException: [Errno 35] Resource temporarily unavailable` 停下。
  action 又啟動 doit 的 task 也以同樣方式停下。
  現在每個 task 與每次 action run 都有自己的資料庫檔案，而 nested call 用它自己目錄的預設資料庫。
- **`ModuleTaskLoader` 讀每個 task 函式的原始碼行，用來排定 task 的順序。**
  action runner 在 `-c` 中建立的 task 函式沒有原始碼行。
  所以 action run 用 `TaskLoader2`，即 doit 提供的自訂 loader。
- **stdout 是 pipe 時，Python 以區塊寫出輸出。**
  nested doit 的那一行 `.  {task}` 於是在 task 下次寫出時才來，而不是在它開始時。
  現在兩個 runner 都以 `-u` 啟動，每個 child process 都得到 `PYTHONUNBUFFERED=1`，nested doit 也得到它。

## 4.5 Verification Obligations

本文件寫出的每一條規則、人如何證明這條規則正確，以及由誰證明。
3.3 的每一個 component 都至少在一列中。
這是必要的，因為沒有任何一列證明的 component，沒有人能證明它正確運作。
要證明一條規則正確，人必須看到 app 做出這條規則所說的操作。
只讀過必須做出這個操作的程式碼是不夠的。

| Claim | Rule | Proven by | Performed by |
|---|---|---|---|
| Server 在一支程式 require `server.js` 或 `app.js` 時不啟動任何東西，而在它執行時以它的啟動行在 `port` 上 listen | 2.10, 4.1 | `requiring server.js starts nothing`；`node server.js listens on the port of app.config.json and answers /healthz` | unit test，2026-12-13：通過 |
| App 透過 `createApp` 不帶 port 的 handler，從 app config 回答 `GET /api/dodo-files` 與 `GET /api/app` | 2.9, 2.10 | `createApp returns a handler that answers /api/app and /api/dodo-files with no port bound` | unit test，2026-12-13：通過 |
| App 以它找到的 port、dodo file 與 Python 回答 `GET /healthz` | 2.9 | `/healthz answers what the app resolved: the port, the dodo files and the Python` | unit test，2026-12-13：通過 |
| App 不做改變地使用 app config 的 `python`，`null` 時用 `PATH` 的 Python；來自 app config、位於 venv 中的 Python 把它的目錄排在每個 child process 的 `PATH` 最前面 | 2.6, 2.7 | `python null finds python3 or python on PATH`；`python of the app config, relative to the app directory, is the Python of the runs, and its venv goes first on PATH`；`a python of the app config that is not there is used as it is, and the list gives its error` | unit test，2026-12-13：通過 |
| App 只送出 `public/` 的檔案，以 404 拒絕其他每個路徑 | 2.9 | `/ and /index.html answer the page from public/, and a path outside it is not there` | unit test，2026-12-13：通過 |
| App 以狀態 400 拒絕 guard 不接受的 task 名稱、index 與 dodo file | 2.9 Task name, Action index, Dodo file | `the guards refuse a task name, an index and a dodo file with 400` | unit test，2026-12-13：通過；這個測試沒有顯示不啟動任何 child process |
| Dodo parser 給出每個 task 與每個 action、`kind`、`text` 與 `invokes`，App 依 app config 的順序只保留 offered task | 2.5, 2.9 | `the list gives the offered tasks in the order of the app config, with kind, text and invokes, and runs no action` | unit test，2026-12-13：通過 |
| 無法 import 的 dodo file 給出狀態 500 與 Python 的 stderr，列出 task 不啟動任何 task | 2.9, 2.11 | `a dodo file that does not import gives 500 with the stderr of Python`；列出 task 的測試，其中寫檔案的 action 沒有執行 | unit test，2026-12-13：通過 |
| Task runner 以 stream 送出 `stdout`、依 doit 順序的 `progress` frame，以及一個帶 `Pass` 或 `Fail` 的 `done` | 2.9, 2.8 | `a task run streams stdout, progress and one done, and writes the run record`；`a task that fails ends with Fail, and the run record says fail` | unit test，2026-12-13：通過 |
| Action runner 只執行 action `{n}`，task 沒有的 index 以一個 `stderr` frame 與 `Fail` 結束 | 2.9 | `an action run runs only action n, and writes no run record` | unit test，2026-12-13：通過 |
| App 以 409 與原因拒絕帶有未滿足 prerequisite 的 task run，對 2.7 的每個原因皆然，而 `force=1` 會執行它 | 2.7, 2.9 Prerequisites | `a task run with a prerequisite that has no run on record is refused with 409`；`each cause of a prerequisite that is not met gives its reason`；`the newer record of a peer app counts`；`force=1 runs a task whose prerequisite is not met` | unit test，2026-12-13：通過；原因 `is still running` 沒有測試 |
| task run 把它的 task、dependency 與 nested call 的 task 寫進 run record，action run 不寫任何一筆 | 2.4, 2.5 | `a task run writes the tasks of a nested doit call into the run record`；`an action run runs only action n, and writes no run record` | unit test，2026-12-13：通過；task 的 dependency 沒有測試 |
| app 啟動時為 `running` 的 task 變成 `fail` 與 `interrupted` | 2.4 Re-entering midway | `a task that is running when the app prepares becomes fail and interrupted` | unit test，2026-12-13：通過 |
| 同時啟動的兩次執行各得到一個 verdict，各用不同的資料庫檔案，沒有一次給出 `DatabaseException` | 2.11, 4.4 | `two runs started together each get a verdict and a database file of their own` | unit test，2026-12-13：通過 |
| 一行輸入送到一個在等待的 task，而對沒有在執行的 task 做同樣的呼叫得到 404 | 2.9 | `a line of input gets to a task that waits for it`；`input for a task that does not run gets 404` | unit test，2026-12-13：通過 |
| 關閉的連線停止它那次執行的 child process | 2.4 Stopping midway, 4.3 | `a closed connection stops the child process of its run` | unit test，2026-12-13：通過 |
| Index 顯示 tree、每個 run target 在它每個 node 上的狀態、帶 Run anyway 的 `Blocked`，以及到來中的輸出 | 2.8 | 用試用的 app config 與一個測試用 dodo file 的頁面：`Listed`、`Blocked`、Run anyway、`Pass`、`Fail`，以及帶輸入列的 `Running` | 瀏覽器，2026-12-13 |
| Index 在執行走到時顯示這次執行之下的每個 target，也包括經由 nested call 的 | 2.8 | 在一個測試用 dodo file 上，執行一個有 dependency 的 task，以及執行一個 action 是 nested call 的 task | 瀏覽器，2026-12-13 |
| 頁面把 task 的輸出以文字放進頁面 | 2.11, 4.3 | 一個寫出 `<b id=injected>bold</b>` 的 task：log 顯示這段文字，而 `document.getElementById('injected')` 給出 `null` | 瀏覽器，2026-12-13 |
| 由 hub 掛在 prefix 之下時，頁面能載入，並經由 prefix 送出每個 request | 2.10, 4.1 | `a hub that strips its prefix serves the page and the API below it`；`every address that the page uses is relative to the page` | unit test，2026-12-13：通過 |
| Build app 從區塊 `dodoCtl` 寫出 `app.config.json`，且不碰 `node_modules/` 與 `.doit-db/` | 3.3, 2.4 | — | *not verified*：讀了 `build/build_app.py` |

**標為 not verified 的列**，是人或 agent 必須撰寫的檢查。
以 `unittest` 寫的 unit test 可以在一個測試用 workspace 上以 `--dry-run` 執行 `build/build_app.py`。
`node:test` 的 unit test 在它們自己的暫存目錄上準備 app，帶一個測試用 task 的 dodo file。
所以它們不寫 app 目錄的 run record。
頁面的狀態需要瀏覽器，在另一個 port 上的 app 複本上。

## 4.6 Defects

app 做了第 2 章說它不該做之操作的每一處。
每一處都寫出有人看到它的位置，以及它造成的問題：

- **伺服器決定 app 的邏輯。**
  `app.js` 保留 offered task、判斷每個 prerequisite，並寫 run record，違反 3.3。
  Python child 是 `app.js` 中的文字，不是檔案，所以沒有 Python 的 unit test 能呼叫它們。
- **2.9 的 guard 只在伺服器中。**
  Python child 取得伺服器檢查過的值，不再檢查 task 名稱或 dodo file，違反 4.3。
- **app 不檢查 app config 的 schema。**
  沒有 `port` 時，伺服器在作業系統選的 port 上接收 request，違反 2.6。
  app 對 `title`、`doDoFiles` 與 `peerApps` 使用 2.7 的預設值，且不給訊息。
- **伺服器在所有網路介面上接收 request。**
  `server.js` 沒有給 `listen` host，違反 4.3，網路上的另一台電腦可以執行 task。
- **每次執行都在它 run target 的每個 node 上顯示輸入列。**
  頁面無法知道一個 task 是否讀 stdin。
  這是 2026-10-07 在試探用的 dodo file 上看到的。
- **關閉頁面會停止一次執行的 child process，但不會停止它的 action 啟動的 process。**
  它們繼續到結束，沒有人讀它們的輸出。
  這是 2026-10-07 以試探用的 action `sleep 6` 看到的，task run 與 action run 都是。
- **使用同一個 app 目錄的兩個 app process，各自在記憶體中保存一份 run record。**
  例如 app 自己的伺服器，以及掛載同一個目錄的 hub。
  每個 process 都寫出它整份複本，且不先重新讀這個檔案。
  所以一次寫入會抹掉另一個 process 寫的那幾筆，而通過了的 prerequisite 會顯示 `has no run on record`。
  每個 app 目錄一個 process 可避免這個結果，而每次寫入前先讀檔案則可消除它。
- **頁面的 script 說它不讀 query parameter `file`，但它會讀。**
  `public/index.html` 中 `currentFile` 上方的註解不正確，2.7 給出程式碼的運作方式。
- **Build app 複製 `package.json` 與 `package-lock.json`，並要求 `serverPort`。**
  因為這兩個檔案不存在，`build/build_app.py` 以 `missing component` 停止，違反 3.5。
  它們存在時，它寫出一個有 `serverPort` 而沒有 `port` 的 app config，違反 2.6。
  它也保留 app 現在不用的 `node_modules/`。
