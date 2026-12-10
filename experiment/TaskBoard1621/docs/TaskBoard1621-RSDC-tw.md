# TaskBoard1621 - RSDC

> [[RSDC-Standard]]  `2026-11-28`  `ff9f1b920853`
> [[data-types]]  `2026-11-26`  `8517344bb56a`
> [[RSDC-App-tmp]]  `2026-12-03`  `3f7421ea03c7`
> [[ASD-STE100_ISSUE9.pdf]]  `2026-12-03`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-03`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> 技術用字：browser、filter、history、icon、child process、header note、hub、JSON、kernel、Markdown、mermaid、model、port、row、stdin、stdout、subsection、task、task summary、technical word、timeout、workspace。

- **App**：TaskBoard1621 —— 一個頁面，把 workspace 的 task summary 中的每一個 task 顯示成一列，寫出它的編號、標題與 status。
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

- **The user** —— 在 workspace 中工作、必須快速看到所有 task 及其 status 的人。
- **Callers** —— 替 user 呼叫這個 app 的每一支程式或每一個頁面：使用者操作的頁面、AI agent，或一支 script。

## 1.2 Core Vision

user 打開一個頁面，就看到 workspace 的每一個 task 各成一列。
每一列寫出一個 task 的編號、標題與 status。
user 也能看到每一種 status 的 task 數量，並且可以只顯示一種 status 的 task。
app 照 task summary 給的樣子顯示 task，不修改任何 task。

## 1.3 Current Pain Points

現在 user 打開 task summary 這個 Markdown 檔，以文字閱讀它的表格。
app 在 user 的電腦上，把同樣的 task 顯示在一個頁面上。
app 不修改 task，也不顯示 task 檔的內容。

- **task summary 有不只一張表格。**
  user 必須找出列有所有 task 的那張表格，而且可能讀到只列出部分 task 的表格。
- **Markdown 表格的一列是一長串文字。**
  編號、標題與 status 夾在其他欄位之間，user 可能讀錯欄位。
- **status 只是一個 icon。**
  user 必須到檔案結尾的圖例中找出每一個 icon 的意思。
- **user 必須手動計算一種 status 的 task 數量。**
  所有 task 的表格有好幾百列，user 可能算錯。
- **一種 status 的 task 夾在其他 status 的 task 之間。**
  要找出尚未完成的 task，user 必須讀完所有的列。

## 1.4 System Goals

- **All the tasks, one row each** —— app 顯示所有 task 那張表格中的每一個 task，而且只顯示這些 task，每個 task 一列。
- **Status in words** —— 每一列寫出 status icon 及其名稱。
- **Status at a glance** —— user 看到每一種 status 的 task 數量，並且可以只顯示一種 status 的 task。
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
- **User** —— 1.1 所說的 user，也就是使用頁面的人。
- **Task** —— workspace 的一項工作，以它的編號識別，例如 `162` 或 `162.1`。
- **Status** —— task 的狀態，以一個 icon 表示：⬜、🔄、⏸、✅ 或 ⊘。
- **Refusal** —— 一個 outcome，給出一則訊息與一個錯誤代碼，而不給任何一列。

## 2.2 Artifact Types

app 使用的每一種資料：它的定義、它的用途，以及它必須有的內容。
資料分三種：

- **external input**，來自 app 外部的來源，在每一次呼叫之後仍然存在。
- **record**，由 app 寫入，在寫入它的那次呼叫之後仍保留。
- **one-run data**，只存在於一次執行之中，可以來自任何來源。
  對 app 來說，一次執行就是一次呼叫。

**External input**

- **App config** —— app 目錄中的檔案 `app.config.json`。
  它給出標題、host、port、執行 kernel 的 Python、task summary，以及一次呼叫的時間上限。
- **Task summary** —— app config 的欄位 `summaryFile` 所給的 Markdown 檔，路徑相對於 app 的目錄。
  它的 section `## 3. 所有 Task` 有一張表格，每個 task 一列，欄位有 `Task`、`Title` 與 `Status`。

**Record**

- app 不寫任何 record。

**One-run data**

- **The request** —— caller 在一次呼叫中送出的資料：要求取得 task，不帶其他資料。
- **The outcome** —— app 對那次呼叫的回答：各列的清單及其數量，或是一個 refusal。

## 2.3 System Context

使用 app 的人與程式，以及 app 連到的外部 system：`c4/workspace.dsl` 的 view `SystemContext`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["System Context View: TaskBoard1621"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>Reads the tasks on the page.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Task summary</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The Markdown file of the<br />workspace that lists all the<br />tasks in a table.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that mounts the<br />request handler of the app<br />under a path of its own.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>TaskBoard1621</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Shows each task of the task<br />summary file of the workspace<br />as one row, with its number,<br />its title and its status.</div>")
    style 4 fill:#1168bd,stroke:#0b4884,color:#ffffff

    1-. "<div>Reads the tasks</div><div style='font-size: 70%'></div>" .->4
    4-. "<div>Reads the table of all the<br />tasks</div><div style='font-size: 70%'>[File read]</div>" .->2
    3-. "<div>Mounts the request handler</div><div style='font-size: 70%'>[JavaScript]</div>" .->4

  end
```

## 2.4 Dataflow

資料如何在 app 的活動之間移動。
本節寫出各個 stage，以及每個 stage 讀取與寫入的資料。
它也寫出每一份資料的寫入者，以及可以讀取它的 stage 與 role。
它也寫出資料所造成的順序。
一次呼叫依序有以下各 stage：

- **Relay** 取得 caller 的 request，把要求取得 task 的 request 連同 app config 的 task summary 交給 Decide。
- **Decide** 讀取 task summary，並寫出 outcome：各個 task 的列，或一個 refusal。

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
  只控制寫入者的資料（例如 app config）不在這一欄。
- **Read by** —— 讀取它的每個 stage 或 role。
  讀取一份 record 也寫入它的 stage 兩欄都有：它輪流修改這份 record。

| Data | Type | Written by | Made from | Read by |
|---|---|---|---|---|
| app config | external input | (user) | — | Relay |
| task summary | external input | (user) | — | Decide |
| request | one-run data | caller | — | Relay |
| outcome | one-run data | Decide | — | Relay, caller |

app 外部的 role：caller 提供 request 並讀取 outcome。
user 可以在 app 的兩次啟動之間手動修改 app config。
user 在 task 改變時修改 task summary，下一次呼叫就會讀到這個修改。

### Data Read/Write Rules

本節寫出表中的資料、表寫不出來的資訊。
對每一份資料，它說出這份資料適用在哪裡，以及寫入者是否整份寫入。
它也說出寫入者寫入之後資料是否保持不變，以及由哪個 stage 或 role 刪除它：

- **external input** 不以任何 stage 為寫入者，讀取它的每個 stage 都只讀不寫。
- **request 與 outcome** 只存在於該次呼叫之中。
  app 不保留它們的任何部分。
  沒有其他項目保留它們，所以沒有項目刪除它們。
- **app config** 在 app 啟動時讀取一次。
  修改它要到 app 再次啟動時才生效。
- **task summary** 在每一次呼叫時都重新讀取。
  所以對它的修改在下一次呼叫時就會顯示，不必重新啟動 app。

### Order Imposed by the Data

- **Relay 在 Decide 之前** —— Decide 讀取 Relay 依 app config 交給它的 task summary。
- 沒有任何 stage 讀取後面 stage 寫入的東西。

### Exception Paths

- **Ending with nothing written** —— 每一次呼叫結束時都沒有寫入任何東西，因為 app 不寫任何 record。
  task summary 無法讀取時，Decide 給出代碼 `no_summary` 的 refusal。
  task summary 沒有所有 task 的表格，或那張表格沒有任何 task 時，Decide 給出代碼 `no_tasks` 的 refusal。
- **Stopping midway** —— Decide 沒有在 app config 給定的時間內回答時，Relay 停止它。
  這時 caller 得到代碼 `kernel_failed` 的 refusal。
  app 啟動時沒有找到 Python 時，每一個要求取得 task 的 request 都得到狀態 503 與代碼 `no_python` 的 refusal。
- **Re-entering midway** —— 沒有任何 stage 單獨執行：每一次呼叫都重新執行 Relay 再執行 Decide，不使用前一次呼叫的任何資料。

## 2.5 Naming and Data Structures

app 如何為它寫出或讀取的資料命名，以及那些資料的結構。

- **The request** —— 一個不帶 body 的 `GET` request。
  Relay 交給 Decide 的是 UTF-8 的 JSON 物件 `{"op": "tasks"}`。
- **The outcome** —— UTF-8 的 JSON 物件，每一個 outcome 都有欄位 `ok`。

outcome 的欄位：

| Field | Meaning |
|---|---|
| `ok` | outcome 帶有各列時為 `true`，refusal 時為 `false` |
| `tasks` | 各列的清單，順序與所有 task 的表格相同 |
| `count` | 列的數量 |
| `counts` | 每一種 status 的列數，每種 status 一項，順序是各 status 在列中第一次出現的順序 |
| `error` | refusal 的代碼 |
| `message` | 給 user 的一句話，說明 app 為何拒絕這個 request |

每一列的欄位：

| Field | Meaning |
|---|---|
| `number` | task 的編號，取自欄位 `Task` 中的文字 `[[Task N]]` |
| `title` | 欄位 `Title` 的文字 |
| `status` | 欄位 `Status` 中的 status icon |
| `statusLabel` | status icon 的名稱 |

`counts` 每一項的欄位：

| Field | Meaning |
|---|---|
| `status` | status icon，與列中的相同 |
| `statusLabel` | status icon 的名稱 |
| `count` | 這個 status 的列數 |

存放代碼標籤的欄位，以及每個欄位可以存放的所有代碼標籤：

| Field | Values |
|---|---|
| `status` | `⬜`、`🔄`、`⏸`、`✅`、`⊘`，或是欄位沒有已知 icon 時該欄位的文字 |
| `statusLabel` | `尚未開始`、`進行中`、`等待中`、`完成`、`取消`、`未知` |
| `error` | `bad_op`、`no_summary`、`no_tasks`、`kernel_failed`、`no_python`、`method`、`not_found` |

## 2.6 Config Schemas

app 的設定檔必須有的欄位，以及欄位之間的限制。
app 只讀它自己的 `app.config.json`，不讀其他設定檔。
設定檔缺少某個欄位時，app 給出一則訊息，說這個欄位缺少。
app 不替這個欄位補上值。
設定檔不是有效的 JSON 時，app 不會啟動，Node 會顯示解析器的錯誤。

`app.config.json` 的欄位：

| Field | Meaning | Allowed values | What changing it costs |
|---|---|---|---|
| `title` | app 在 `/healthz` 中、以及 server 啟動時寫出的那一行中的名稱 | 文字 | 只改變人看到的名稱 |
| `host` | server 接收 request 的位址 | 一個 IP 位址；`127.0.0.1` 只讓這台電腦存取 | 不同的位址會讓更多電腦能夠存取 |
| `port` | server 的 port | 一個空閒的 port，1 到 65535 | 每一個書籤與每一個 hub 項目都必須改成新的 port |
| `python` | 執行 kernel 的 Python | `null`，表示依序找 `python3` 與 `python`，或一個 Python 3 的路徑 | 無法啟動的 Python 會讓每一個 request 都得到 `no_python` 的 refusal |
| `summaryFile` | task summary，路徑相對於 app 的目錄 | 一個 Markdown 檔的路徑 | 換成另一個檔案，就會顯示另一個 workspace 的 task |
| `kernelTimeoutMs` | 一次 Decide 呼叫可用的最長時間，以毫秒計 | 正整數 | 較小的值可能讓較慢的電腦以 `kernel_failed` 停止 |

## 2.7 Derivation Rules

app 如何得到它沒有直接看到的每一個值。

### The Python that runs the kernel

- 它不是 `null` 時，app 使用 2.6 的 `python`，因為那是 user 選的。
  否則它使用 `python3` 與 `python` 之中第一個能啟動並給出版本的那一個。
  這是因為一台電腦可能只有這兩個名稱的其中一個。
- app 不得使用無法啟動的 Python：路徑上一個無法啟動的名稱不是 Python。
- 沒有任何 Python 能啟動時，`/healthz` 給出 `"ok": false` 與 `"python": null`，而每一個要求取得 task 的 request 都得到代碼 `no_python` 的 refusal。

### The rows of the tasks

- Decide 只讀標題為 `## 3. 所有 Task` 的那一節。
  task summary 的其他表格只列出部分 task，而且同一個 task 可能出現在兩張表格中。
- 只有欄位 `Task` 含有文字 `[[Task N]]` 的列才是 task。
  該列的編號是 `N`，不帶樹狀符號，例如從 `└─ [[Task 162.1]]` 得到 `162.1`。
- 一列的 status 是它的欄位 `Status` 中第一個已知的 icon。
  欄位沒有已知 icon 時，status 就是該欄位的文字，名稱為 `未知`。

### The number of the tasks of each status

- Decide 計算每一種 status 的列數，各數量的總和就是列的數量。
- 沒有任何一列具有的 status 不會有項目。
  所以頁面只顯示 workspace 用到的 status。
- Decide 計算所有的列，頁面的 filter 不改變這些數量。
  這是因為這些數量說明 workspace 的狀態，而 filter 只選出 user 要讀的列。

## 2.8 Presentation Contract

本節說出 app 可以顯示的資料，以及可以看到它的人。
它也說出使用者必須能夠啟動哪些動作。
最後，它說出使用者看到的資料是否與 app 所做的操作一致。

**app 的輸出講清楚的事**

- **refusal 不是空的清單。**
  頁面顯示 refusal 的訊息，不顯示表格。
  若頁面顯示一張空表格，user 會以為 workspace 沒有任何 task。
- **列的數量。**
  頁面在表格下方寫出它顯示的 task 數量。
  user 可以拿這個數字與 task summary 比對。
  filter 只顯示部分的列時，這一行寫出顯示的列數與所有的列數。
  若這一行只寫出顯示的列數，user 會以為 workspace 的 task 比較少。
- **每一種 status 的數量是針對所有的 task。**
  頁面在表格上方寫出每一種 status 的 task 數量，filter 只顯示一種 status 時也一樣。

**每一種呈現都要回答的問題**

1. *沒有結果時，使用者看到哪些資料？
   app 在哪裡顯示它沒有用到的項目數量？*
   沒有結果時，頁面顯示 refusal 的訊息，不顯示表格。
   app 不計算其他表格的列數。
   那些表格中的每一個 task 也都在所有 task 的表格中。
2. *使用者能啟動哪些流程？
   使用者不能啟動的流程，原因是什麼？*
   user 必須能夠打開頁面，並看到每一個 task 各成一列。
   user 也必須看到每一種 status 的 task 數量，並且可以只顯示一種 status 的 task。
   沒有 user 不能啟動的流程。
3. *有人看到每一項擷取在使用者自己的環境中都正確運作了嗎？*
   app 讀取這台電腦上的一個檔案。
   對 task 路由的一次 request 給出 295 列，而所有 task 的表格有 295 列。
   沒有人在瀏覽器中看過這個頁面。
4. *如果有人也能從這個 app 以外的位置取得這些內容，app 會給出那個位址嗎？*
   頁面不給出 task summary 的路徑。
   `/healthz` 給出 app config 的欄位 `summaryFile`。
5. *使用者把檢視範圍縮小之後，畫面上的數字與下一個動作的項目相符嗎？*
   filter 會讓畫面變小，表格下方那一行寫出顯示的列數。
   頁面沒有下一步：user 只是閱讀這些列。
6. *app 對一個動作的項目數量設了什麼上限？
   app 如何拒絕更大的數量，這個動作又是否可能在做完所有項目之前停止？*
   app 對列的數量不設上限。
   只有在 Decide 沒有在 `kernelTimeoutMs` 內回答時，一個 step 才會在結束前停止，這時它不給出任何一列。
7. *app 拒絕使用者的 request 之後，使用者必須做什麼動作？*
   user 讀訊息，修正 task summary 或欄位 `summaryFile`，再重新打開頁面。
8. *在預設設定下，哪些人可以存取 app？
   存取範圍變大時，誰會知道？*
   `host` 為 `127.0.0.1` 時，只有使用這台電腦的人。
   只有當有人修改 `app.config.json` 中的 `host` 時，存取範圍才會變大，而那個人知道這件事。

## 2.9 HTTP API

caller——頁面、AI agent、script——可以透過 HTTP 呼叫的每一條路由。
它也寫出每次呼叫執行 2.4 的哪些 stage。

caller 只透過這些路由、或 hub 所掛載的 handler 存取 app。
caller 不 import app 的其他模組，也不讀它內部的檔案。

- `GET /`、`GET /index.html`、`GET /app.css`、`GET /page.js` —— 不執行任何 stage。
  - **Takes** —— 沒有資料
  - **Answers** —— 頁面、它的樣式表與它的 script
  - **Refuses** —— 其他每一個路徑，以狀態 404 與代碼 `not_found`
- `GET /api/tasks` —— 執行 Relay 與 Decide。
  - **Takes** —— 沒有資料
  - **Answers** —— 狀態 200 與 outcome：各列，或一個 refusal
  - **Refuses** —— 透過下面的 guard：**Fixed file**。
    其他 method，給出狀態 405 與代碼 `method`。
    沒有 Python，以狀態 503 與代碼 `no_python`
- `GET /healthz` —— 不執行任何 stage。
  - **Takes** —— 沒有資料
  - **Answers** —— app 啟動時找到的值，以及 task summary 是否存在
  - **Refuses** —— 不拒絕任何 request：回答不帶任何機密

**Guards**

- **Fixed file** —— 不接受 caller 給的任何路徑、檔名或 query。
  Decide 只讀 app config 的 `summaryFile` 所給的檔案。
  它管制 `GET /api/tasks`。

## 2.10 Mountable Handler

一個 hub 如何提供這個 app：hub 啟動時，它 require `app.js`，並呼叫 `createApp(options)` 一次。

- `mountedAt` —— app 在其下接收 request 的路徑前綴。
  每一個 request 到達 handler 之前，hub 先從它去掉這個前綴。
- `appDir` —— app 的目錄，handler 在那裡找到 `app.config.json`、頁面與 kernel。
  缺少它時，使用 `app.js` 所在的目錄。
- `config` —— `app.config.json` 的內容，在 hub 先前已讀過它時使用。
  缺少它時，handler 自己讀取這個檔案。

handler 不讀 `mountedAt`。
它依 hub 移除前綴之後剩下的路徑回答每一個 request。
頁面把每一個 request 送到相對於它自己的位址，所以頁面在任何前綴之下都能運作。

它給出 `(req, res)` handler，或一個給出那個 handler 的 promise。
那個 handler 像 app 自己的 server 一樣，提供 2.9 的路由，guard 也包括在內。
程式載入 `app.js` 時，app 的任何部分都不會啟動。
`app.config.json` 缺少或不是有效的 JSON 時，`createApp` 帶著錯誤停止，不給出 handler。

## 2.11 Invariants

在每一個 stage、每一條路由都成立、沒有例外的規則：

- **每一個 outcome 都有 `ok`，refusal 沒有 `tasks`。**
  若 refusal 帶有列，caller 可能把它們當成 workspace 的 task 顯示。
- **app 不寫任何檔案。**
  若它寫入檔案，就可能改到 user 保存的 task summary。
- **只有 app config 選擇 task summary。**
  若 caller 能給出路徑，app 就能顯示這台電腦上的任何檔案。

1.4 的目標，以及承載它們的規則：

| Goal | Carried by |
|---|---|
| All the tasks, one row each | 2.7 The rows of the tasks |
| Status in words | 2.5 `statusLabel`、2.7 The rows of the tasks |
| Status at a glance | 2.5 `counts`、2.7 The number of the tasks of each status、2.8 |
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

  subgraph diagram ["Container View: TaskBoard1621"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>Reads the tasks on the page.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Task summary</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The Markdown file of the<br />workspace that lists all the<br />tasks in a table.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that mounts the<br />request handler of the app<br />under a path of its own.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 4 ["TaskBoard1621"]
      style 4 fill:#ffffff,stroke:#0b4884,color:#0b4884

      10("<div style='font-weight: bold'>Python scripts</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python]</div><div style='font-size: 80%; margin-top:10px'>Reads the task summary file<br />and decides each row.</div>")
      style 10 fill:#438dd5,stroke:#2e6295,color:#ffffff
      12[("<div style='font-weight: bold'>App config</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The title, the host, the<br />port, the Python, the task<br />summary file and the time<br />limit of the app.</div>")]
      style 12 fill:#438dd5,stroke:#2e6295,color:#ffffff
      5("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML, CSS, JavaScript]</div><div style='font-size: 80%; margin-top:10px'>The page in the browser that<br />shows the tasks as a table.</div>")
      style 5 fill:#438dd5,stroke:#2e6295,color:#ffffff
      7("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>Serves the page and relays<br />each request for the tasks to<br />the Python kernel.</div>")
      style 7 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    1-. "<div>Reads the tasks</div><div style='font-size: 70%'></div>" .->5
    5-. "<div>Requests the tasks</div><div style='font-size: 70%'>[HTTP, JSON]</div>" .->7
    7-. "<div>Reads the settings</div><div style='font-size: 70%'>[JSON file]</div>" .->12
    7-. "<div>Starts the kernel for each<br />tasks request</div><div style='font-size: 70%'>[Child process, JSON on stdin]</div>" .->10
    10-. "<div>Reads the table of all the<br />tasks</div><div style='font-size: 70%'>[File read]</div>" .->2
    3-. "<div>Mounts the request handler</div><div style='font-size: 70%'>[JavaScript]</div>" .->7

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

  subgraph diagram ["Component View: TaskBoard1621 - Pages"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>Reads the tasks on the page.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff

    subgraph 4 ["TaskBoard1621"]
      style 4 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 5 ["Pages"]
        style 5 fill:#ffffff,stroke:#2e6295,color:#2e6295

        6("<div style='font-weight: bold'>Index</div><div style='font-size: 70%; margin-top: 0px'>[Component: HTML, JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Requests the tasks from the<br />server, shows the counts of<br />each status, filters the rows<br />by status, and shows each<br />task as one row or the<br />message.</div>")
        style 6 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      7("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>Serves the page and relays<br />each request for the tasks to<br />the Python kernel.</div>")
      style 7 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    1-. "<div>Reads the tasks</div><div style='font-size: 70%'></div>" .->6
    6-. "<div>Requests the tasks</div><div style='font-size: 70%'>[HTTP, JSON]</div>" .->7

  end
```

### Node server

view `Components-node`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: TaskBoard1621 - Node server"]
    style diagram fill:#ffffff,stroke:#ffffff

    3("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that mounts the<br />request handler of the app<br />under a path of its own.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 4 ["TaskBoard1621"]
      style 4 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 7 ["Node server"]
        style 7 fill:#ffffff,stroke:#2e6295,color:#2e6295

        8("<div style='font-weight: bold'>Server</div><div style='font-size: 70%; margin-top: 0px'>[Component: JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Listens on the host and the<br />port of the app config.</div>")
        style 8 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
        9("<div style='font-weight: bold'>App</div><div style='font-size: 70%; margin-top: 0px'>[Component: JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Answers each request: the<br />page, the health check and<br />the tasks.</div>")
        style 9 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      10("<div style='font-weight: bold'>Python scripts</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python]</div><div style='font-size: 80%; margin-top:10px'>Reads the task summary file<br />and decides each row.</div>")
      style 10 fill:#438dd5,stroke:#2e6295,color:#ffffff
      12[("<div style='font-weight: bold'>App config</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The title, the host, the<br />port, the Python, the task<br />summary file and the time<br />limit of the app.</div>")]
      style 12 fill:#438dd5,stroke:#2e6295,color:#ffffff
      5("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML, CSS, JavaScript]</div><div style='font-size: 80%; margin-top:10px'>The page in the browser that<br />shows the tasks as a table.</div>")
      style 5 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    5-. "<div>Requests the tasks</div><div style='font-size: 70%'>[HTTP, JSON]</div>" .->9
    8-. "<div>Creates the request handler</div><div style='font-size: 70%'>[JavaScript]</div>" .->9
    9-. "<div>Reads the settings</div><div style='font-size: 70%'>[JSON file]</div>" .->12
    9-. "<div>Starts the kernel for each<br />tasks request</div><div style='font-size: 70%'>[Child process, JSON on stdin]</div>" .->10
    3-. "<div>Mounts the request handler</div><div style='font-size: 70%'>[JavaScript]</div>" .->9

  end
```

### Python scripts

view `Components-scripts`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: TaskBoard1621 - Python scripts"]
    style diagram fill:#ffffff,stroke:#ffffff

    2("<div style='font-weight: bold'>Task summary</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The Markdown file of the<br />workspace that lists all the<br />tasks in a table.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 4 ["TaskBoard1621"]
      style 4 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 10 ["Python scripts"]
        style 10 fill:#ffffff,stroke:#2e6295,color:#2e6295

        11("<div style='font-weight: bold'>Tasks</div><div style='font-size: 70%; margin-top: 0px'>[Component: Python]</div><div style='font-size: 80%; margin-top:10px'>Answers one tasks request<br />from stdin with the rows of<br />the task summary file and the<br />counts of each status as JSON<br />on stdout.</div>")
        style 11 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      7("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>Serves the page and relays<br />each request for the tasks to<br />the Python kernel.</div>")
      style 7 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    7-. "<div>Starts the kernel for each<br />tasks request</div><div style='font-size: 70%'>[Child process, JSON on stdin]</div>" .->11
    11-. "<div>Reads the table of all the<br />tasks</div><div style='font-size: 70%'>[File read]</div>" .->2

  end
```

## 3.3 Core Component Responsibilities

每個 component 一條，寫出它的檔案、它執行 2.4 的哪些 stage、它唯一的工作與它的邊界。
跨越邊界的一次修改，就是對兩個 component 的修改。
2.4 的每一個 stage 都由其中一個 component 執行。
若沒有任何 component 執行某個 stage，就沒有人為那項活動寫程式碼。

- **Index**，the files `public/index.html` and `public/page.js` —— 不執行 2.4 的任何 stage，畫在 3.2 的 view `Components-public` 中。
  它唯一的工作：取得 `GET /api/tasks` 的 outcome，並顯示各數量、filter 與每一列，或 refusal 的訊息。
  它的邊界：它不知道 task summary 的任何規則。
  filter 只從它取得的列中選出列，它不計算任何 status 的數量。
  它自己加上的規則，就是其他 caller 得不到的規則。
- **Server**，檔案 `server.js` —— 不執行 2.4 的任何 stage，畫在 3.2 的 view `Components-node` 中。
  它唯一的工作：讀取 `app.config.json`，並以 App 的 handler 在它的 `host` 與 `port` 上監聽。
  它的邊界：它自己不提供任何路由。
  加在這裡的路由，就是 hub 不會提供的路由。
- **App**，檔案 `app.js` —— 執行 2.4 的 Relay，畫在 3.2 的 view `Components-node` 中。
  它唯一的工作：為每一個 request 選擇路由、提供頁面，並為每一個要求取得 task 的 request 啟動 Tasks。
  它的邊界：它不對 task 做任何決定。
  寫在這裡的 task 規則，就是另一個轉送者不會遵守的規則。
- **Tasks**，檔案 `scripts/tasks.py` —— 執行 2.4 的 Decide，畫在 3.2 的 view `Components-scripts` 中。
  它唯一的工作：讀取 task summary，找出所有 task 的表格，並為每一個 task 做出一列。
  它也計算每一種 status 的列數。
  它的邊界：它只讀 stdin、它的環境變數與 task summary，只寫 stdout。
  在這裡寫入檔案，會讓 app 能夠修改 task summary。

它們如何互動：Index 把一條路由的 request 送給 App，並取得它的回答。
App 在 child process Tasks 的 stdin 上送出一個 JSON request，並把 task summary 的路徑放在它的環境變數中。
App 在它的 stdout 上讀取一個 JSON outcome。
Server 把它 port 上的 request 交給 App。

**Node serves and spawns, and Python decides。**

server 選擇路由，依 app config 找出 task summary 的路徑，只把操作送給 kernel。
kernel 對 section、列、編號與 status 做出每一個決定。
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
| 打開頁面，看到每一個 task 各成一列，以及每一種 status 的數量 | `Dynamic-index-load` |
| 只顯示一種 status 的 task | —：filter 留在頁面中，不呼叫任何路由 |

### Index

1. 頁面打開時，`page.js` 取得 `./api/tasks`。
2. `ok` 為 `true` 時，`render` 把 `counts` 的 `countsHtml` 寫入 `statusCounts`，並把 `statusOptions` 的每一種 status 做成一個選項放進 `statusFilter`。
   接著它顯示 `statusCounts`、`filterBar` 與表格 `tasks`，並呼叫 `renderRows`。
3. `ok` 不為 `true`，或 request 沒有得到回答時，`showMessage` 把訊息寫入 `message`，表格保持隱藏。
4. `renderRows` 依 `statusFilter` 的值，為 `filterRows` 保留的每一個 task 在 `rows` 中寫入一列。
   它把顯示的列數與所有列數的 `countText` 寫入 `count`。
5. `statusFilter` 改變時再呼叫一次 `renderRows`，不呼叫任何路由。
6. `escapeHtml` 在頁面寫入每一個值之前先跳脫它。

### Server

1. `start` 呼叫 `readConfig`，以 `createApp` 建立 HTTP server，再以 `port` 與 `host` 呼叫 `listen`。
2. 只有 Node 直接啟動 `server.js` 時，`start` 才會執行。

### App

1. `createApp` 讀取 config，呼叫 `findPython` 一次，依 app 目錄找出 `summaryFile` 的路徑，並記下它啟動的時間。
2. handler 依 method 與路徑選擇路由。
3. 對 `GET /api/tasks`，`runKernel` 啟動 Tasks，把 task summary 的路徑放在 `TASKBOARD_SUMMARY_FILE` 中，並在 stdin 上寫入 `{"op": "tasks"}`。
4. `runKernel` 在 `kernelTimeoutMs` 之後終止 child process。
5. 它把 stdout 解析為 JSON 並送出。
   stdout 不是 JSON 時，它送出 `kernel_failed` 的 refusal。

### Tasks

1. `main` 以 JSON 讀取 stdin，並從 `TASKBOARD_SUMMARY_FILE` 取得 task summary 的路徑。
2. `handle` 對不是 `tasks` 的操作給出 refusal，並讀取檔案。
3. `parse_summary` 找出 `## 3. 所有 Task` 這一節，讀取其表格的標題列，並略過分隔列。
4. 對每一列，它在欄位 `Task` 中找出 `[[Task N]]`，並對欄位 `Status` 呼叫 `status_of`。
5. `count_by_status` 計算每一種 status 的列數，`handle` 把結果放進 `counts`。
6. `main` 在 stdout 上寫出 outcome 或 refusal。

## 3.5 Directory Structure

app 的檔案在檔案系統中的位置，以及把它們分層的規則。
根目錄的檔案啟動並提供 app。
`public/` 是瀏覽器載入的內容。
`scripts/` 是 kernel。
`tests/` 是單元測試。
`docs/` 是文件。

- `server.js` —— Server
- `app.js` —— App
- `app.config.json` —— 2.6 的 app config
- `public/index.html`、`public/page.js` —— Index
- `public/app.css` —— 頁面的樣式表
- `scripts/tasks.py` —— Tasks
- `tests/test_tasks.py` —— Tasks 的單元測試
- `tests/server.test.js` —— Server 與 App 的單元測試
- `start.cmd` —— 在 Windows 上啟動 app
- `README.txt` —— 如何啟動 app，以及它的檔案
- `docs/` —— 本文件、它的 twin、wireframe、request 的歷史與 C4 model

**什麼可以搬動，搬動的代價是什麼。**
整個目錄可以移動。
把其中一個檔案移出去會讓 app 壞掉，因為 App 從它自己的目錄找到頁面、kernel 與設定。
目錄搬移時，`summaryFile` 必須跟著修改，因為它相對於 app 的目錄。
這是因為 app 只讀 2.6 的 `app.config.json`。
它以自己的目錄為基準算出每一個路徑。

## 3.6 Presentation Form

本節寫出 2.8 裡的每一條「使用者必須能夠……」，以及提供它的 component。
它也寫出它呈現給人的形式（控制項、頁面或捷徑），以及有幾個。
它也寫出使用者用來認得它的名稱。

| Capability | Component | Form | Name the user sees |
|---|---|---|---|
| 打開頁面，看到每一個 task 各成一列 | Index | 一個頁面，帶一張三欄的表格 | TaskBoard1621 |
| 看到每一種 status 的 task 數量 | Index | 表格上方的一份清單，每種 status 一項 | 每一種 status 的 icon 與名稱 |
| 只顯示一種 status 的 task | Index | 表格上方的一個下拉選單 | Status |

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
- **task summary 的每一條規則都只在 kernel 中。**
  若頁面或 server 也讀取 task summary，兩個讀取者就會變得不一致。

## 4.2 Implementation Guidelines and Tools

- Node 20 或之後的版本，Python `3.9` 或之後的版本。
- **Node 與 Python 只用標準函式庫。**
  不 `npm install`、不 `pip install`、不用 CDN，也不用頁面打開時才下載的字型。
  app 必須能在一台沒有安裝任何套件的電腦上執行。
- server 使用 `'use strict'` 與 CommonJS 模組。
- 每一個 request 與每一個 outcome 都是 UTF-8 的 JSON。
  kernel 把每一個 icon 與每一個名稱寫成字元，而不是跳脫序列。

## 4.3 Safety and Robustness

- **命令列上不放任何機密。**
  其他每一個行程都能讀到行程清單，所以密碼只經由 `stdin` 送到 Python。
- **2.9 的 guard 在 Python kernel 內部再強制執行一次。**
  kernel 只讀 server 放在它環境變數中的路徑，而 request 不帶任何路徑。
- **每一個抵達頁面的值都要經過跳脫，兩種引號都包括在內。**
  否則 task summary 中的標題會在頁面中被當成 markup 執行。
- **每一個回答都帶有 `Cache-Control: no-store` 與 `X-Content-Type-Options: nosniff`。**
  否則瀏覽器可能保留先前的 task 清單，或把 JSON 回答當成 script 讀取。

## 4.4 Platform Traps

The app has none.

## 4.5 Verification Obligations

本文件寫出的每一條規則、人如何證明這條規則正確，以及由誰證明。
3.3 的每一個 component 都至少在一列中。
這是必要的，因為沒有任何一列證明的 component，沒有人能證明它正確運作。
要證明一條規則正確，人必須看到 app 做出這條規則所說的操作。
只讀過必須做出這個操作的程式碼是不夠的。

| Claim | Rule | Proven by | Performed by |
|---|---|---|---|
| Tasks 只讀所有 task 的那一節，並給出每一列不帶樹狀符號的編號 | 2.7 The rows of the tasks、1.4 All the tasks, one row each | `tests/test_tasks.py` 中的 `test_reads_only_the_all_tasks_section` 與 `test_each_row_has_number_title_and_status`；頁面顯示 295 列，而所有 task 的表格有 295 列 | 單元測試；瀏覽器中的頁面 |
| Tasks 給出每一個 status icon 的名稱，未知的 icon 給 `未知` | 2.5、1.4 Status in words | `tests/test_tasks.py` 中的 `test_each_row_has_number_title_and_status` 與 `test_unknown_status_is_named_unknown` | 單元測試 |
| Tasks 計算每一種 status 的列數，各數量的總和就是列的數量 | 2.7 The number of the tasks of each status、1.4 Status at a glance | `tests/test_tasks.py` 中的 `CountByStatusTest`；頁面顯示 `✅ 完成：277`、`⬜ 尚未開始：12`、`🔄 進行中：1` 與 `⊘ 取消：5`，總和是 295 | 單元測試；瀏覽器中的頁面 |
| Tasks 對不存在的檔案與未知的操作給出 refusal | 2.4 Exception Paths | `tests/test_tasks.py` 中的 `test_missing_file_is_an_error_not_a_crash` 與 `test_unknown_op_is_refused` | 單元測試 |
| App 轉送 app config 所給的 task summary 的各列與各數量，並拒絕其他 method | 2.9 Fixed file、2.11 | `tests/server.test.js` 中的 `api/tasks relays the kernel rows for a summary file set by config` 與 `api/tasks refuses a POST and an unknown route is 404`；`GET /api/tasks` 給出 `"count": 295` | 單元測試；HTTP request |
| `/healthz` 給出 port、Python，以及 task summary 是否存在 | 2.9、2.7 | `tests/server.test.js` 中的 `healthz says what the app resolved`；`/healthz` 給出 `"summaryFound":true` | 單元測試；HTTP request |
| Server 被程式 require 時不啟動任何東西，App 在沒有綁定 port 時也能回答 | 2.10、4.1 | `tests/server.test.js` 中的 `requiring server.js starts nothing`；`createApp()` 在沒有綁定 port 時以狀態 200 回答 `/healthz` | 單元測試；HTTP request |
| Index 把每一個 request 送到相對於它自己的位址 | 4.1 | `tests/server.test.js` 中的 `the page uses addresses relative to itself`；頁面只從 server origin 載入 `app.css`、`page.js` 與 `./api/tasks` | 單元測試；瀏覽器中的頁面 |
| Index 把每一個 task 顯示成一列，並在 refusal 時顯示訊息、不顯示表格 | 2.8 | 頁面顯示 295 列；在沒有 task summary 的副本上，它顯示 `The task summary file cannot be read.`，沒有表格 | 瀏覽器中的頁面 |
| Index 只顯示所選 status 的列，那一行寫出顯示的列數與所有的列數 | 2.8、1.4 Status at a glance | `tests/server.test.js` 中的 `the filter keeps only the rows of the selected status, and the empty selection keeps all`；`⬜ 尚未開始` 顯示 12 列與 `顯示 12 個，共 295 個 task。`，`⊘ 取消` 顯示 5 列 | 單元測試；瀏覽器中的頁面 |
| Index 在表格上方顯示每一種 status 的數量並經過跳脫，filter 只顯示一種 status 時數量不變 | 2.8、4.3 | `tests/server.test.js` 中的 `the number of tasks of each status is shown above the table, escaped` | 單元測試；有 filter 時的數量為 *not verified* |
| `app.config.json` 缺少欄位時會得到一則訊息 | 2.6 | — | *not verified*：程式碼不檢查每一個欄位 |

**沒有 verified 的列**，是人或 agent 必須撰寫或執行的檢查。
人可以在 filter 中選一種 status，拿各數量與所有列的數量比對。
單元測試可以用沒有 `port` 的 config 呼叫 `createApp`，並檢查它給出錯誤。

## 4.6 Defects

app 做了第 2 章說它不該做之操作的每一處。
每一處都寫出有人看到它的位置，以及它造成的問題：

- **`app.config.json` 缺少欄位時沒有訊息（2.6）。**
  在 `app.js` 中，缺少的 `kernelTimeoutMs` 會變成 5000，不給任何訊息。
  缺少的 `summaryFile` 會變成 app 的目錄，於是每一個 request 都得到 refusal `no_summary`。
  在 `server.js` 中，缺少的 `port` 或 `host` 會以 `undefined` 傳給 `listen`。
  這時 server 會在電腦每一個位址的一個隨機 port 上監聽。
  user 看不到任何錯誤，而 app 可能對網路開放。
- **在頁面取得各列之前、以及 refusal 之後，數量的空清單仍會顯示（2.8）。**
  在 `public/app.css` 中，`#statusCounts { display: flex }` 取代了清單的 `hidden` 屬性。
  瀏覽器中的頁面在 refusal 的狀態下顯示了這份清單，清單中沒有任何項目。
  user 會在訊息上方看到一塊空白，但不會看到錯誤的數字。
