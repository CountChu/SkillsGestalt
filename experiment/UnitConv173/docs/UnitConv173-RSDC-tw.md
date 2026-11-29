# UnitConv173 - RSDC

> [[RSDC-Standard]]  `2026-11-28`  `ff9f1b920853`
> [[data-types]]  `2026-11-26`  `8517344bb56a`
> [[RSDC-App-tmp]]  `2026-11-27`  `7659efa1392b`
> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-26`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-26`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> 技術用字：absolute zero、browser、button、child process、decimal、factor、header note、hub、JSON、kernel、mermaid、model、port、significant digit、stdin、stdout、subsection、technical word、timeout。

- **App**: UnitConv173 —— 一個頁面，把一個值從一個 unit 換算成同一個 quantity 的另一個 unit：長度、重量或溫度。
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

- **The user** —— 必須把長度、重量或溫度從一個 unit 換成另一個 unit 的人，每天換算好幾次，而且要立刻得到正確的值。
- **Callers** —— 替 user 呼叫這個 app 的每一支程式或每一個頁面：使用者操作的頁面、AI agent，或一支 script。

## 1.2 Core Vision

user 輸入一個值，選好同一個 quantity 的兩個 unit，就得到換算後的值。
app 確保它顯示的每一個值都是正確的換算。
當這個值不是可能存在的量時，app 告訴 user 這一點，而且不顯示任何數字。

## 1.3 Current Pain Points

現在 user 在表格或網站上查換算係數，再手動計算這個值，或使用線上換算器。
app 在 user 的電腦上做這項工作，不連到任何其他網站。
app 不在兩個不同 quantity 的 unit 之間換算，也不在一次操作中換算一個以上的值。

- **表格中的係數可能不正確，或屬於另一個 unit。**
  user 不容易看出這個錯誤，於是用了不正確的值。
- **溫度換算不只是一次乘法。**
  user 手動計算時可能忘了位移量，而得到不正確的值。
- **線上換算器對 user 輸入的每一個值都顯示一個數字。**
  低於 absolute zero 的溫度不可能存在，但這種換算器仍可能為它顯示一個數字，user 便以為這個值是正確的。
- **要把值換算回去，user 必須再選一次兩個 unit。**
  每換算回去一次就要選兩次，而且 user 可能選錯 unit。

## 1.4 System Goals

- **Correct conversion** —— 對每一個值、以及同一個 quantity 的每一對 unit，app 給出這兩個 unit 的標準定義所給的值。
- **No number for an impossible temperature** —— 對低於 absolute zero 的溫度，app 給出一則說明這一點的訊息，而不給數字。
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
- **Quantity** —— app 換算的三種量測類型之一：長度、重量與溫度。
- **Unit** —— 一個 quantity 的一個 unit，以它的符號識別，例如 `m` 代表公尺，`C` 代表攝氏度。
- **Absolute zero** —— 可能存在的最低溫度：0 K、−273.15 °C 與 −459.67 °F。
- **Refusal** —— 一個 outcome，給出一則訊息與一個錯誤代碼，而不給換算後的值。

## 2.2 Artifact Types

app 使用的每一種資料：它的定義、它的用途，以及它必須有的內容。
資料分三種：

- **external input**，來自 app 外部的來源，在每一次呼叫之後仍然存在。
- **record**，由 app 寫入，在寫入它的那次呼叫之後仍保留。
- **one-run data**，只存在於一次執行之中，可以來自任何來源。
  對 app 來說，一次執行就是一次呼叫。

**External input**

- **App config** —— app 目錄中的檔案 `app.config.json`。
  它給出標題、host、port、執行 kernel 的 Python，以及一次呼叫的上限。

**Record**

- app 不寫任何 record。

**One-run data**

- **The request** —— caller 在一次呼叫中送出的資料：quantity、以文字表示的值、from unit 與 to unit，或是要求取得 quantity 及其 unit 的清單。
- **The outcome** —— app 對那次呼叫的回答：換算後的值加上一行顯示這次換算的文字，或是一個 refusal，或是 quantity 及其 unit 的清單。

## 2.3 System Context

使用 app 的人與程式，以及 app 連到的外部 system：`c4/workspace.dsl` 的 view `SystemContext`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["System Context View: UnitConv173"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>Converts a value on the page.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that mounts the<br />request handler of the app<br />under a path of its own.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>UnitConv173</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Converts one value between<br />two units of length, of<br />weight or of temperature, and<br />refuses a temperature below<br />absolute zero.</div>")
    style 3 fill:#1168bd,stroke:#0b4884,color:#ffffff

    1-. "<div>Converts a value</div><div style='font-size: 70%'></div>" .->3
    2-. "<div>Mounts the request handler</div><div style='font-size: 70%'>[JavaScript]</div>" .->3

  end
```

## 2.4 Dataflow

資料如何在 app 的活動之間移動。
本節寫出各個 stage，以及每個 stage 讀取與寫入的資料。
它也寫出每一份資料的寫入者，以及可以讀取它的 stage 與 role。
它也寫出資料所造成的順序。
一次呼叫依序有以下各 stage：

- **Relay** 取得 caller 的 request，檢查它是大小在允許範圍內的 JSON 物件，再把 request 交給 Decide。
- **Decide** 檢查 quantity、unit 與值，並寫出 outcome：換算後的值、一個 refusal，或 unit 的清單。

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
| request | one-run data | caller | — | Relay, Decide |
| outcome | one-run data | Decide | — | Relay, caller |

app 外部的 role：caller 提供 request 並讀取 outcome。
user 可以在 app 的兩次啟動之間手動修改 app config。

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

### Order Imposed by the Data

- **Relay 在 Decide 之前** —— Decide 讀取 Relay 交給它的 request。
- 沒有任何 stage 讀取後面 stage 寫入的東西。

### Exception Paths

- **Ending with nothing written** —— 每一次呼叫結束時都沒有寫入任何東西，因為 app 不寫任何 record。
  不是 JSON 物件的 request 得到狀態 400 與代碼 `bad_request` 的 refusal，Decide 不執行。
  quantity 未知、unit 屬於另一個 quantity、值不是有限數字，或溫度低於 absolute zero 的 request，得到狀態 200 與 Decide 給的 refusal。
- **Stopping midway** —— Decide 沒有在 app config 給定的時間內回答時，Relay 停止它，caller 得到代碼 `kernel_failed` 的 refusal。
  app 啟動時沒有找到 Python 時，每一個要求 unit 或要求換算的 request 都得到狀態 503 與代碼 `no_python` 的 refusal。
- **Re-entering midway** —— 沒有任何 stage 單獨執行：每一次呼叫都重新執行 Relay 再執行 Decide，不使用前一次呼叫的任何資料。

## 2.5 Naming and Data Structures

app 如何為它寫出或讀取的資料命名，以及那些資料的結構。

- **The request** —— UTF-8 的 JSON 物件。
- **The outcome** —— UTF-8 的 JSON 物件，每一個 outcome 都有欄位 `ok`。

request 的欄位：

| Field | Meaning |
|---|---|
| `quantity` | 兩個 unit 的 quantity |
| `value` | 要換算的值，以文字表示：一個十進位數字，可帶正負號與指數 |
| `from` | 值的 unit |
| `to` | 換算後的值的 unit |

outcome 的欄位：

| Field | Meaning |
|---|---|
| `ok` | outcome 帶有換算後的值或 unit 清單時為 `true`，refusal 為 `false` |
| `quantity`, `from`, `to` | `ok` 為 `true` 時，request 的這幾個值 |
| `value` | request 的值，以數字表示 |
| `result` | 換算後的值，以數字表示；refusal 沒有這個欄位 |
| `text` | 一行文字，顯示值、它的 unit、換算後的值與它的 unit |
| `quantities` | quantity 的清單，每一個帶有它的 `id`、`label` 與 `units`，每一個 unit 帶有它的 `id` 與 `name` |
| `error` | refusal 的代碼 |
| `message` | 給 user 的一句話，說明 app 為何拒絕這個 request |

存放代碼標籤的欄位，以及每個欄位可以存放的所有代碼標籤：

| Field | Values |
|---|---|
| `quantity` | `length`、`weight`、`temperature` |
| `length` 的 `from`、`to` | `mm`、`cm`、`m`、`km`、`in`、`ft`、`yd`、`mi` |
| `weight` 的 `from`、`to` | `mg`、`g`、`kg`、`t`、`oz`、`lb` |
| `temperature` 的 `from`、`to` | `C`、`F`、`K` |
| `error` | `bad_request`、`bad_quantity`、`bad_unit`、`bad_value`、`below_absolute_zero`、`kernel_failed`、`no_python`、`too_large`、`method`、`not_found` |

app 對每一個換算後的值、以及 `text` 中的每一個值保留 12 位有效數字，並四捨五入到最接近的值。
因此，0.3 m 換成公尺是 `0.3`，10 cm 換成公尺是 `0.1`，不會出現只因數字的二進位形式而產生的位數。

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
| `python` | 執行 kernel 的 Python | `null` 表示依序尋找 `python3` 與 `python`，或是一個 Python 3 的路徑 | 無法啟動的 Python 會讓每一次換算都成為 `no_python` 的 refusal |
| `maxRequestBytes` | Relay 接受的最大 request 本文 | 以位元組計的正整數 | 較小的值會以 `too_large` 拒絕更多 request |
| `kernelTimeoutMs` | 一次 Decide 呼叫可用的最長時間，以毫秒計 | 正整數 | 較小的值可能讓較慢的電腦以 `kernel_failed` 停止 |

## 2.7 Derivation Rules

app 如何得到它沒有直接看到的每一個值。

### The Python that runs the kernel

- 它不是 `null` 時，app 使用 2.6 的 `python`，因為那是 user 選的。
  否則它使用 `python3` 與 `python` 之中第一個能啟動並給出版本的，因為一台電腦可能只有其中一個名稱。
- app 不得使用無法啟動的 Python：路徑上一個無法啟動的名稱不是 Python。
- 沒有任何 Python 能啟動時，`/healthz` 給出 `"ok": false` 與 `"python": null`，每一次換算都得到代碼 `no_python` 的 refusal。

## 2.8 Presentation Contract

本節說出 app 可以顯示的資料，以及可以看到它的人。
它也說出使用者必須能夠啟動哪些動作。
最後，它說出使用者看到的資料是否與 app 所做的操作一致。

**app 的輸出講清楚的事**

- **refusal 不是一個值。**
  頁面把 refusal 的訊息顯示在與換算後的值不同的區域，並移除先前換算後的值。
  如果頁面把 refusal 顯示成數字，或保留先前的值，user 就會使用一個 app 並未計算的值。
- **換算後的值的 unit。**
  outcome 的那一行寫出兩個值各自的 unit。
  如果沒有寫，user 可能用錯誤的 unit 讀這個值。
- **swap 會再換算一次。**
  swap 之後，頁面顯示交換後 unit 的 outcome，即使那個 outcome 是 refusal，例如 −300 °F 變成 −300 °C。
  如果頁面保留先前的值，user 就會用錯誤的 unit 讀這個值。

**每一種呈現都要回答的問題**

1. *沒有結果時，使用者看到哪些資料？
   app 在哪裡顯示它沒有用到的項目數量？*
   沒有結果時，頁面顯示 refusal 的訊息，不顯示數字。
   每一個 request 只有一個值，所以沒有 app 未使用的項目數量。
2. *使用者能啟動哪些流程？
   使用者不能啟動的流程，原因是什麼？*
   user 必須能夠打開頁面並看到 quantity 及其 unit，也必須能夠換算一個值。
   user 也必須能夠以一個動作交換 from unit 與 to unit，並得到同一個值在交換後 unit 中的換算。
   沒有 user 不能啟動的流程。
3. *有人看到每一項擷取在使用者自己的環境中都正確運作了嗎？*
   app 不從其他位置取得任何資料。
   unit 的清單來自 app 本身，有人在這台電腦的頁面上看過它。
4. *如果有人也能從這個 app 以外的位置取得這些內容，app 會給出那個位址嗎？*
   沒有：unit 與它們的係數是標準定義，app 不給出任何外部位址。
5. *使用者把檢視範圍縮小之後，畫面上的數字與下一個動作的項目相符嗎？*
   沒有：頁面沒有 user 可以縮小的檢視範圍。
6. *app 對一個動作的項目數量設了什麼上限？
   app 如何拒絕更大的數量，這個動作又是否可能在做完所有項目之前停止？*
   一個動作換算一個值。
   超過 40 個字元的值得到代碼 `bad_value` 的 refusal，大於 `maxRequestBytes` 的 request 本文得到狀態 413 與代碼 `too_large`。
   一個動作不會在結束前停下而只留下部分結果。
7. *app 拒絕使用者的 request 之後，使用者必須做什麼動作？*
   user 讀訊息，修改值或 unit，再換算一次。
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
- `GET /api/units` —— 執行 Relay 與 Decide。
  - **Takes** —— 沒有資料
  - **Answers** —— 帶有 `quantities` 的 outcome
  - **Refuses** —— 不同的 method，以狀態 405 與代碼 `method`。
    沒有 Python，以狀態 503 與代碼 `no_python`
- `POST /api/convert` —— 執行 Relay 與 Decide。
  - **Takes** —— 2.5 的 request，以 JSON 表示
  - **Answers** —— 狀態 200 與 outcome：換算後的值，或一個 refusal
  - **Refuses** —— 透過下面的 guard：**Body size**、**JSON object**、**Quantity and units**、**Value** 與 **Absolute zero**。
    不同的 method，以狀態 405 與代碼 `method`
- `GET /healthz` —— 不執行任何 stage。
  - **Takes** —— 沒有資料
  - **Answers** —— app 在啟動時找到的值
  - **Refuses** —— 不拒絕任何 request：回答不帶任何機密

**Guards**

- **Body size** —— 接受 `maxRequestBytes` 位元組以內的本文，剛好等於這個大小的本文也接受。
  以狀態 413 與代碼 `too_large` 拒絕更大的本文。
  它控制 `POST /api/convert`。
- **JSON object** —— 接受一個 JSON 物件的本文。
  以狀態 400 與代碼 `bad_request` 拒絕其他 JSON（例如陣列）以及不是 JSON 的文字。
  它控制 `POST /api/convert`。
- **Quantity and units** —— 只接受 2.5 的代碼標籤，以及同一個 quantity 的兩個 unit。
  以 `bad_quantity` 拒絕未知的 quantity，以 `bad_unit` 拒絕不屬於該 quantity 的 unit，兩者都是狀態 200。
  它控制 `POST /api/convert`。
- **Value** —— 接受 1 到 40 個字元、得出有限值的十進位數字。
  以 `bad_value` 與狀態 200 拒絕空值、不是數字的文字、`NaN`、無限大的值、超過 40 個字元的值，以及沒有有限結果的值。
  剛好 40 個字元的值會被接受。
  它控制 `POST /api/convert`。
- **Absolute zero** —— 對溫度，接受等於或大於該值 unit 中 absolute zero 的值：`C` 為 −273.15，`F` 為 −459.67，`K` 為 0。
  剛好等於 absolute zero 的值會被換算。
  它以 `below_absolute_zero`、狀態 200、一則說明該值低於 absolute zero 的訊息、且不帶 `result`，拒絕更小的值。
  它控制 `POST /api/convert`。

## 2.10 Mountable Handler

一個 hub 如何提供這個 app：hub 啟動時，它 require `app.js`，並呼叫 `createApp(options)` 一次。

- `mountedAt` —— app 在其下接收 request 的路徑前綴。
  每一個 request 到達 handler 之前，hub 先從它去掉這個前綴。
- `appDir` —— app 的目錄，handler 在那裡找到 `app.config.json`、頁面與 kernel。
  缺少它時，使用 `app.js` 所在的目錄。
- `config` —— `app.config.json` 的內容，在 hub 先前已讀過它時使用。
  缺少它時，handler 自己讀取這個檔案。

handler 不讀 `mountedAt`。
它依 hub 移除前綴之後留下的路徑回答每一個 request，而頁面把每一個 request 送往相對於頁面本身的位址，所以頁面在任何前綴之下都能運作。

它給出 `(req, res)` handler，或一個給出那個 handler 的 promise。
那個 handler 像 app 自己的 server 一樣，提供 2.9 的路由，guard 也包括在內。
程式載入 `app.js` 時，app 的任何部分都不會啟動。
`app.config.json` 缺少或不是有效的 JSON 時，`createApp` 帶著錯誤停止，不給出 handler。

## 2.11 Invariants

在每一個 stage、每一條路由都成立、沒有例外的規則：

- **每一個換算的 outcome 都有 `ok`，refusal 沒有 `result`。**
  如果 refusal 帶有數字，caller 可能把那個數字當成換算後的值顯示。
- **app 不寫任何檔案。**
  如果它寫檔案，把 app 複製到另一個目錄時，會帶走本文件沒有任何一節說明的資料。
- **不論 Relay 做了什麼，Decide 都重新做每一項檢查。**
  如果 Decide 依賴 Relay 做某項檢查，透過另一個轉送者呼叫 Decide 的 hub 就會得到沒有任何 guard 檢查過的值。

1.4 的目標，以及承載它們的規則：

| Goal | Carried by |
|---|---|
| Correct conversion | 2.5 的精確度、2.9 的 Quantity and units 與 Value guard |
| No number for an impossible temperature | 2.9 的 Absolute zero guard、上面的第一條規則 |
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

  subgraph diagram ["Container View: UnitConv173"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>Converts a value on the page.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that mounts the<br />request handler of the app<br />under a path of its own.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 3 ["UnitConv173"]
      style 3 fill:#ffffff,stroke:#0b4884,color:#0b4884

      11[("<div style='font-weight: bold'>App config</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The title, the host, the<br />port, the Python and the<br />limits of the app.</div>")]
      style 11 fill:#438dd5,stroke:#2e6295,color:#ffffff
      4("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML, CSS, JavaScript]</div><div style='font-size: 80%; margin-top:10px'>The page in the browser that<br />fills the unit lists and<br />shows each answer.</div>")
      style 4 fill:#438dd5,stroke:#2e6295,color:#ffffff
      6("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>Serves the page and relays<br />each request to the Python<br />kernel.</div>")
      style 6 fill:#438dd5,stroke:#2e6295,color:#ffffff
      9("<div style='font-weight: bold'>Python scripts</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python]</div><div style='font-size: 80%; margin-top:10px'>Holds every unit and factor,<br />and decides each conversion.</div>")
      style 9 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    1-. "<div>Converts a value</div><div style='font-size: 70%'></div>" .->4
    4-. "<div>Requests the units and each<br />conversion</div><div style='font-size: 70%'>[HTTP, JSON]</div>" .->6
    6-. "<div>Reads the settings</div><div style='font-size: 70%'>[JSON file]</div>" .->11
    6-. "<div>Starts the kernel for each<br />request</div><div style='font-size: 70%'>[Child process, JSON on stdin]</div>" .->9
    2-. "<div>Mounts the request handler</div><div style='font-size: 70%'>[JavaScript]</div>" .->6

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

  subgraph diagram ["Component View: UnitConv173 - Pages"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>Converts a value on the page.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff

    subgraph 3 ["UnitConv173"]
      style 3 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 4 ["Pages"]
        style 4 fill:#ffffff,stroke:#2e6295,color:#2e6295

        5("<div style='font-weight: bold'>Index</div><div style='font-size: 70%; margin-top: 0px'>[Component: HTML, JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Sends one conversion to the<br />server, swaps the two units,<br />and shows the result or the<br />message.</div>")
        style 5 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      6("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>Serves the page and relays<br />each request to the Python<br />kernel.</div>")
      style 6 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    1-. "<div>Converts a value</div><div style='font-size: 70%'></div>" .->5
    5-. "<div>Requests the units and each<br />conversion</div><div style='font-size: 70%'>[HTTP, JSON]</div>" .->6

  end
```

### Node server

view `Components-node`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: UnitConv173 - Node server"]
    style diagram fill:#ffffff,stroke:#ffffff

    2("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that mounts the<br />request handler of the app<br />under a path of its own.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 3 ["UnitConv173"]
      style 3 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 6 ["Node server"]
        style 6 fill:#ffffff,stroke:#2e6295,color:#2e6295

        7("<div style='font-weight: bold'>Server</div><div style='font-size: 70%; margin-top: 0px'>[Component: JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Listens on the host and the<br />port of the app config.</div>")
        style 7 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
        8("<div style='font-weight: bold'>App</div><div style='font-size: 70%; margin-top: 0px'>[Component: JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Answers each request: the<br />page, the health check, the<br />units and a conversion.</div>")
        style 8 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      11[("<div style='font-weight: bold'>App config</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The title, the host, the<br />port, the Python and the<br />limits of the app.</div>")]
      style 11 fill:#438dd5,stroke:#2e6295,color:#ffffff
      4("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML, CSS, JavaScript]</div><div style='font-size: 80%; margin-top:10px'>The page in the browser that<br />fills the unit lists and<br />shows each answer.</div>")
      style 4 fill:#438dd5,stroke:#2e6295,color:#ffffff
      9("<div style='font-weight: bold'>Python scripts</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python]</div><div style='font-size: 80%; margin-top:10px'>Holds every unit and factor,<br />and decides each conversion.</div>")
      style 9 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    4-. "<div>Requests the units and each<br />conversion</div><div style='font-size: 70%'>[HTTP, JSON]</div>" .->8
    7-. "<div>Creates the request handler</div><div style='font-size: 70%'>[JavaScript]</div>" .->8
    8-. "<div>Reads the settings</div><div style='font-size: 70%'>[JSON file]</div>" .->11
    8-. "<div>Starts the kernel for each<br />request</div><div style='font-size: 70%'>[Child process, JSON on stdin]</div>" .->9
    2-. "<div>Mounts the request handler</div><div style='font-size: 70%'>[JavaScript]</div>" .->8

  end
```

### Python scripts

view `Components-scripts`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: UnitConv173 - Python scripts"]
    style diagram fill:#ffffff,stroke:#ffffff

    subgraph 3 ["UnitConv173"]
      style 3 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 9 ["Python scripts"]
        style 9 fill:#ffffff,stroke:#2e6295,color:#2e6295

        10("<div style='font-weight: bold'>Convert</div><div style='font-size: 70%; margin-top: 0px'>[Component: Python]</div><div style='font-size: 80%; margin-top:10px'>Answers one units or convert<br />request from stdin with JSON<br />on stdout.</div>")
        style 10 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      6("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>Serves the page and relays<br />each request to the Python<br />kernel.</div>")
      style 6 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    6-. "<div>Starts the kernel for each<br />request</div><div style='font-size: 70%'>[Child process, JSON on stdin]</div>" .->10

  end
```

## 3.3 Core Component Responsibilities

每個 component 一條，寫出它的檔案、它執行 2.4 的哪些 stage、它唯一的工作與它的邊界。
跨越邊界的一次修改，就是對兩個 component 的修改。
2.4 的每一個 stage 都由其中一個 component 執行。
若沒有任何 component 執行某個 stage，就沒有人為那項活動寫程式碼。

- **Index**，the files `public/index.html` and `public/page.js` —— 不執行 2.4 的任何 stage，畫在 3.2 的 view `Components-public` 中。
  它唯一的工作：依 `GET /api/units` 的 outcome 填入 quantity 與 unit 的清單，交換 from unit 與 to unit，送出一次換算，並顯示 outcome。
  它的邊界：它不知道任何 unit，也不知道任何係數。
  它自己加上的 unit，就是 Decide 會拒絕的 unit。
- **Server**，檔案 `server.js` —— 不執行 2.4 的任何 stage，畫在 3.2 的 view `Components-node` 中。
  它唯一的工作：讀取 `app.config.json`，並以 App 的 handler 在它的 `host` 與 `port` 上監聽。
  它的邊界：它自己不提供任何路由。
  加在這裡的路由，就是 hub 不會提供的路由。
- **App**，檔案 `app.js` —— 執行 2.4 的 Relay，畫在 3.2 的 view `Components-node` 中。
  它唯一的工作：為每一個 request 選擇路由、提供頁面、執行 Body size 與 JSON object 這兩道 guard，並為每一次要求 unit 或要求換算的呼叫啟動 Convert。
  它的邊界：它不對 unit 或值做任何決定。
  寫在這裡的 unit 規則，就是另一個轉送者不會遵守的規則。
- **Convert**，檔案 `scripts/convert.py` —— 執行 2.4 的 Decide，畫在 3.2 的 view `Components-scripts` 中。
  它唯一的工作：保存每一個 quantity、unit 與係數，執行 Quantity and units、Value 與 Absolute zero 這幾道 guard，並計算 outcome。
  它的邊界：它只讀 stdin、只寫 stdout。
  在這裡加上檔案或網路呼叫，會讓 app 不再只是一次計算。

它們如何互動：Index 把一條路由的 request 送給 App，並取得它的回答。
App 在 child process Convert 的 stdin 上送出一個 JSON request，並在它的 stdout 上讀取一個 JSON outcome。
Server 把它 port 上的 request 交給 App。

**Node serves and spawns, and Python decides。**

server 選擇路由，只檢查本文的大小以及它是否為 JSON 物件，並把 quantity、值與兩個 unit 原封不動地送給 kernel。
kernel 對 quantity、unit、值與 absolute zero 做出每一項決定。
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
| 打開頁面並看到 quantity 及其 unit | `Dynamic-index-load` |
| 換算一個值 | `Dynamic-index-form` |
| 交換兩個 unit 並再換算一次 | `Dynamic-index-form` |

### Index

1. `init` 取得 `./api/units`，把每一個 quantity 放進清單 `quantity`，再呼叫 `fillUnits`。
2. `fillUnits` 把所選 quantity 的 unit 放進清單 `from` 與 `to`，並在 `to` 中選第二個 unit。
3. 改變 `quantity` 會再呼叫一次 `fillUnits`，並隱藏結果與訊息。
   它不呼叫任何路由。
4. 送出表單會呼叫 `convert`，它把四個欄位 post 到 `./api/convert`。
5. 點按 `swap` 會呼叫 `swapSelections`，它交換 `from` 與 `to` 的值，再呼叫 `convert`。
6. `show` 先隱藏結果與訊息，再在 `ok` 為 `true` 時把 `text` 顯示在 `result` 中，否則把 `message` 顯示在 `message` 中。
   它以 `textContent` 寫入每一個值。

### Server

1. `start` 呼叫 `readConfig`，以 `createApp` 建立 HTTP server，再以 `port` 與 `host` 呼叫 `listen`。
2. 只有當 `server.js` 是主模組時，`start` 才會執行。

### App

1. `createApp` 讀取設定，呼叫 `findPython` 一次，並記下它啟動的時間。
2. handler 依 method 與路徑選擇路由。
3. 對 `POST /api/convert`，它收集本文、在 `maxRequestBytes` 處停止、解析 JSON，並建立一個只含 `op`、`quantity`、`value`、`from` 與 `to` 的新 request。
4. `runKernel` 啟動 Convert，把 request 寫到 stdin，並在 `kernelTimeoutMs` 之後結束這個 child process。
5. 它把 stdout 解析為 JSON 並送出。
   stdout 不是 JSON 時，它送出 `kernel_failed` 的 refusal。

### Convert

1. `main` 把 stdin 當作 JSON 讀取，並呼叫 `handle`。
2. `handle` 對 `op` `units` 呼叫 `units_catalog`，對 `op` `convert` 呼叫 `convert`。
3. `convert` 找到 quantity 與兩個 unit，接著 `parse_value` 以 `Decimal` 解析這個值。
4. 對溫度，它把值與該 unit 的 `ABSOLUTE_ZERO` 比較，再以 `to_kelvin` 與 `from_kelvin` 經由 kelvin 換算。
   對其他 quantity，它乘以 from unit 的係數，再除以 to unit 的係數。
5. `tidy` 保留 12 位有效數字，`main` 把 outcome 或 refusal 寫到 stdout。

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
- `scripts/convert.py` —— Convert
- `tests/test_convert.py` —— Convert 的單元測試
- `tests/server.test.js` —— Server 與 App 的單元測試
- `start.cmd` —— 在 Windows 上啟動 app
- `README.txt` —— 如何啟動 app，以及它的檔案
- `docs/` —— 本文件、它的 twin、wireframe、request 的紀錄與 C4 model

**什麼可以搬動，搬動的代價是什麼。**
整個目錄可以移動。
把其中一個檔案移出去會讓 app 壞掉，因為 App 從它自己的目錄找到頁面、kernel 與設定。
你可以把整個目錄複製到別處，不經修改就在那裡執行。
這是因為 app 只讀 2.6 的 `app.config.json`。
它以自己的目錄為基準算出每一個路徑。

## 3.6 Presentation Form

本節寫出 2.8 裡的每一條「使用者必須能夠……」，以及提供它的 component。
它也寫出它呈現給人的形式（控制項、頁面或捷徑），以及有幾個。
它也寫出使用者用來認得它的名稱。

| Capability | Component | Form | Name the user sees |
|---|---|---|---|
| 打開頁面並看到 quantity 及其 unit | Index | 一個頁面與三個清單 | Unit converter |
| 換算一個值 | Index | 一個表單與一個按鈕 | Convert |
| 交換兩個 unit 並再換算一次 | Index | 一個按鈕 | Swap |

quantity 的清單只選擇另外兩個清單顯示哪些 unit。
它不是一項能力：拿掉它、改為輸入同一個 quantity 的 unit，每一項檢查仍然正確。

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
- **`public/page.js` 把 `swapSelections` 與頁面分開，並在 Node 載入這個檔案時匯出它。**
  否則沒有任何單元測試能呼叫 swap，破壞它的修改只會在瀏覽器中顯現。
- **每一個 unit 與每一個係數都只在 kernel 中。**
  頁面從 `GET /api/units` 取得 unit。
  如果頁面或 server 有自己的清單，兩份清單會變得不同，頁面就會提供 kernel 拒絕的 unit。
- **kernel 以 `Decimal` 解析值，而不是以 `float`。**
  `float` 接受 `1_000` 與 `infinity` 這類文字。
  那樣 2.9 的 Value guard 就會接受它必須拒絕的值。

## 4.2 Implementation Guidelines and Tools

- Node 22 或之後的版本，Python 3.10 或之後的版本。
- **Node 與 Python 只用標準函式庫。**
  不 `npm install`、不 `pip install`、不用 CDN，也不用頁面打開時才下載的字型。
  app 必須能在一台沒有安裝任何套件的電腦上執行。
- kernel 使用 `from __future__ import annotations`，並在函式上加型別提示。
  server 使用 `'use strict'` 與 CommonJS 模組。
- 每一個 request 與每一個 outcome 都是 UTF-8 的 JSON。
  kernel 把 `°` 寫成字元，而不是跳脫序列。

## 4.3 Safety and Robustness

- **命令列上不放任何機密。**
  其他每一個行程都能讀到行程清單，所以密碼只經由 `stdin` 送到 Python。
- **2.9 的 guard 在 Python kernel 內部再強制執行一次。**
  否則只要有一條路由沒有做檢查，server 就會把 request 送往它後方的網路。
- **每一個抵達頁面的值都要經過跳脫，兩種引號都包括在內。**
  否則來自 request 或檔案的值，會在頁面上被當成 markup 執行。
- **server 只把一次換算的五個欄位送給 kernel。**
  如果它送出整個本文，caller 就能設定 `op`，啟動 kernel 中沒有任何路由提供的操作。
- **每一個回答都帶有 `Cache-Control: no-store` 與 `X-Content-Type-Options: nosniff`。**
  否則瀏覽器可能保留舊的 outcome，或把 JSON 回答當成 script 讀取。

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
| Convert 依 2.5 的係數換算長度與重量，保留 12 位有效數字 | 2.5、1.4 Correct conversion | `tests/test_convert.py` 中的 `LengthAndWeight`：1 mi 是 1.609344 km，1 lb 是 0.45359237 kg，10 cm 是 0.1 m | 單元測試 |
| Convert 經由 kelvin 換算溫度，absolute zero 本身也會被換算 | 2.9 Absolute zero | `tests/test_convert.py` 中的 `Temperature.test_boiling_water` 與 `Temperature.test_absolute_zero_itself_converts` | 單元測試 |
| 低於 absolute zero 的溫度得到 `below_absolute_zero` 的 refusal，且沒有 `result` | 2.9 Absolute zero、2.11 | `Temperature.test_below_absolute_zero_gets_a_message_not_a_number` 與 `test_refusal_answer_carries_no_number`；以 −300 °C 呼叫 `POST /api/convert`，回答 `"error":"below_absolute_zero"` 且沒有 `result` | 單元測試；HTTP request |
| Convert 拒絕未知的 quantity、屬於另一個 quantity 的 unit，以及每一個不是有限數字的值 | 2.9 Quantity and units、Value | `test_unit_of_another_quantity_is_refused`、`test_unknown_quantity_is_refused`、`test_bad_values_are_refused`、`test_overflow_is_refused` | 單元測試 |
| App 把換算與 unit 的 request 轉送給 Convert，並拒絕不是 JSON 或過大的本文 | 2.9 Body size、JSON object | `tests/server.test.js`：`a conversion is relayed to the kernel`、`units come from the kernel`、`a body that is not JSON is refused`、`a body that is too large is refused` | 單元測試 |
| `/healthz` 給出 port、Python 與 app 啟動的時間 | 2.9、2.7 | `tests/server.test.js` 中的 `healthz says what was resolved` | 單元測試 |
| 程式 require Server 時它不啟動任何東西，App 在沒有綁定 port 時也能回答 | 2.10、4.1 | `tests/server.test.js` 中的 `requiring server.js starts nothing`；`createApp()` 在沒有綁定 port 時以狀態 200 回答 `GET /healthz` | 單元測試；HTTP request |
| Index 把每一個 request 送往相對於頁面本身的位址 | 4.1 | `tests/server.test.js` 中的 `page addresses are relative to the page` | 單元測試 |
| Index 把 refusal 顯示在訊息區，不帶數字，並移除先前的結果 | 2.8 | 瀏覽器中的頁面：−300 °C 顯示了訊息並隱藏了結果 | 在瀏覽器中使用頁面的人 |
| Index 交換 from unit 與 to unit 並再換算一次，交換後的值被拒絕時也一樣 | 2.8 | `tests/server.test.js` 中的 `swapSelections swaps the from unit and the to unit` 與 `the page has a Swap button that converts again`；瀏覽器中的頁面：公尺到英尺之後按 Swap 顯示 `1 ft = 0.3048 m`，−300 °F 到 °C 按 Swap 顯示 refusal 並隱藏結果 | 單元測試；在瀏覽器中使用頁面的人 |
| 剛好 40 個字元的值會被接受，剛好 `maxRequestBytes` 位元組的本文也會被接受 | 2.9 Value、Body size | — | *not verified*：測試只檢查了 41 個字元與 5000 位元組 |
| `app.config.json` 缺少欄位時會得到訊息 | 2.6 | — | *not verified*：程式碼讀取每個欄位時都沒有檢查 |

**標為 not verified 的列**，是人或 agent 必須撰寫的檢查。
單元測試可以換算一個 40 個字元的值，並 post 一個剛好 `maxRequestBytes` 位元組的本文。
單元測試可以用沒有 `port` 的設定呼叫 `createApp`，並預期得到錯誤。

## 4.6 Defects

app 做了第 2 章說它不該做之操作的每一處。
每一處都寫出有人看到它的位置，以及它造成的問題：

- **`app.config.json` 缺少欄位時沒有訊息（2.6）。**
  在 `app.js` 中，缺少的 `maxRequestBytes` 變成 2048，缺少的 `kernelTimeoutMs` 變成 5000，都沒有訊息。
  在 `server.js` 中，缺少的 `port` 或 `host` 以 `undefined` 傳給 `listen`，server 便在這台電腦每一個位址的隨機 port 上監聽。
  user 看不到任何錯誤，而 app 可能對網路開放。
