# Home - RSDC

> [[RSDC-Standard]]  `2026-11-28`  `ff9f1b920853`
> [[data-types]]  `2026-11-28`  `8517344bb56a`
> [[RSDC-App-tmp]]  `2026-11-28`  `7659efa1392b`
> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-28`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：absolute、anchor、attribute、bind、border、browser、browser tab、button、class、comment、console、dead count、delegate、double quote、element、element inventory、emit、escape、factory、failure、fetch、filesystem、filter、fragment、framework、global、grid、health、Home、host、hover、href、image、index、integer、invariant、kernel、launcher、lifecycle、loopback address、mountable、network share、origin、package、panel、parent、plain text、port、projected view、redirect、registry、rejection、relative、render、resolve、schema、scheme、secret、service、slash、strict mode、stylesheet、Stylesheet、throw、tick、timestamp、typeface、uncaught exception、unhandled rejection、web font。

- **App**: Home —— 一頁按鈕，reader 可能想用的每一個 app 各一顆。
  Home 也能在自己的位址之下，提供其中一些 app。
- **Started with**: `node server.js`
- **Authority**: 若 app 的程式碼與本文件不一致，就改程式碼。
  關於 hub 運作的新規則，先寫在本文件裡，不直接寫進程式碼。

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

- **A reader** —— 使用一組本機小型 app 的人。
  這個人不該需要知道每一個 app 各自在哪個 port 回應。
  reader 打開 hub 只是為了打開其中一個 app，而不是為了讀 hub 的頁面。
- **Callers** —— 替 reader 呼叫 app 的每一支程式或頁面：人使用的頁面、AI agent，或 script。

## 1.2 Core Vision

reader 只需要知道一個位址，而不是好幾個位址。
reader 打開 hub，就能從那裡前往每一個 app，不必知道這些 app 的 port。
本文件描述的是**一般意義上**的 hub：它的名稱、port、標題與按鈕，全都來自它的設定。
以下任何一節都不寫出特定的 hub、目錄、port、標題、標籤或網址。
這是因為指名了某一個 hub 的設計，描述的就只剩那一個 hub。

## 1.3 Current Pain Points

目前，人靠每個小型 app 自己的 host 與 port 前往它。
人在訊息裡傳送這些位址，或把它們記在一份連結清單裡。
hub 取代這份清單：它就是那唯一的位址，每個 app 都是它上面的一顆按鈕。
hub 不保留以檔案開啟的連結清單。
它也不保留每一組 app 各自一頁的做法。
這兩點都是設計上的決定。

- **每個 app 就只是一組 host 與 port。**
  人在訊息裡傳送這些位址，而只要一個 app 搬家，它的位址就變成錯的。
- **我們試過一個列出連結的 HTML 頁面，它沒有正確運作。**
  以 `file://` 開啟的頁面，無法當成 URL 交給另一個人。
  在伺服器以 `http` 送出的頁面上，每一顆 `file://` 按鈕都不能用，而頁面不會告訴你。
  因此同一份清單總是有這兩種錯誤之一，是哪一種取決於你怎麼打開它。
- **沒有任何部分說明一個 app 是做什麼的。**
  一個 port 號顯示不出兩個 app 的差別。
- **每個 app 都是另一個得有人先啟動的伺服器。**
  如果要前往這些 app 還得先啟動好幾個 process，那麼一個位址並沒有幫上忙。
  一顆指向沒人啟動的 port 的按鈕，看起來跟一顆指向已經搬家的 port 的按鈕一樣。
- **多一個 hub 就等於把第一個 hub 再抄一份。**
  每一個新的 hub 都有自己的頁面、自己的伺服器、自己的一套規則。
  於是修好其中一個 hub，修正並不會到達其他的 hub。

## 1.4 System Goals

- **一頁、一個位址** —— 一個頁面、一個位址，列出 reader 可能想用的每一個 app。
- **連結是設定，絕不是程式碼** —— 要加一顆按鈕，就加一行設定。
- **hub 本身也是設定** —— 程式碼裡沒有任何部分分得出兩個 hub 的差別。
- **按鈕不能用時，絕不宣稱它能用** —— 有一個例外，而它是設計上的決定。
  頁面無法打開的連結，看起來跟其他所有連結一樣，理由寫在規格裡。
- **什麼都不必安裝** —— hub 能在一台沒有人為它安裝任何程式的電腦上啟動。
  它的頁面不從其他任何地方載入檔案。
- **預設最小暴露** —— hub 只回應它所在的那台電腦，直到有人決定放寬存取範圍。
- **app 可以由 hub 親自提供** —— reader 能前往那個 app，不必另一個伺服器在跑。
  而且那個 app 仍然能獨自執行，所有功能都在。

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
- **Hub** —— 1.2 所說的 hub，在本章中的 role。
  它是本文件所描述的程式。
  它提供一頁按鈕，並能在它自己選定的路徑前綴之下提供一個 app。
- **Reader** —— 1.1 所說的 reader，在本章中的 role。
  reader 是在 hub 頁面前的那個人，藉由按鈕選擇一個 app。
- **Client** —— 不是頁面的 caller。
  它是一支 script 或一個 AI agent，向 hub 送出 request 來確認 hub 是否在執行，並讀取回答。
- **Assembler** —— 寫 hub 設定的人或 skill。
  它是搭建與更新 hub 的那個 skill，或手動編輯那個檔案的人。
- **Mount** —— 一個連結，指向 hub 在自己位址的某個路徑之下提供的 app。
  hub 不連到那個 app 自己的 port。
- **Mount prefix** —— mount 回應時所在的路徑。
  request 的路徑落在它之下時，這個 request 會交給 mounted app。
- **Mounted app** —— mount 所提供的 app。
  它是另一個 system，hub 載入它並把 request 交給它。
  它也能在自己的 port 上獨自執行。
- **Dead link** —— 頁面無法打開的連結。
  目前指的是位址以 `file://` 開頭的連結。
  瀏覽器會在以 `http` 送來的頁面上擋下它，而且不會告訴你。
- **Owner skill** —— 組裝 mounted app 的 skill。
  要組裝或修復那個 app 時，執行它。

## 2.2 Artifact Types

app 使用的每一種資料：它的定義、它的用途，以及它必須有的內容。
資料分三種：

- **external input**，來自 app 外部的來源，在每一次呼叫之後仍然存在。
- **record**，由 app 寫入，在寫入它的那次呼叫之後仍保留。
- **one-run data**，只存在於一次執行之中，可以來自任何來源。
  對 app 來說，一次執行就是一次呼叫。

Prepared mounts 是唯一的例外：它們在 hub 執行期間一直存在。

**External input**

- **App config** —— hub 的設定，位於 `server.js` 旁邊的 `app.config.json`。
  它有標題、hub 回應的 port、link list，以及 assembler 組裝 hub 的時間。
  link list 依序列出每一顆按鈕。
  每一顆按鈕都有一個標籤、一個位址、一段選填的說明，若是 mount，還有 mounted app 所在的地方。
  它由 assembler 寫入，hub 不寫它。
- **Mount module** —— mounted app 目錄裡的 `app.js`。
  它是 mounted app 的檔案，hub 載入它，以取得它要把 request 交給的 handler。
  它屬於 mounted app，由它的 owner skill 寫入。
  hub 只載入它。

**Record**

hub 不寫任何 record：它產生的資料，沒有一樣在產生它的那次呼叫之後還存在。

**One-run data**

- **The request** —— caller 在一次呼叫中送來的資料：一個 method 與一個路徑。
  它也包含 mounted app 的路由所接受的資料。
  hub 只讀路徑與它的 query。
- **The outcome** —— app 對那次呼叫的回答。
  它是 Hub page、樣式表、Health answer、Mounted answer、轉址、Mount failure page，或 Refusal。
- **Prepared mounts** —— hub 從啟動到停止都保留的、關於每個 mount 的資料。
  它是 mount prefix、標籤、目錄與 owner skill。
  它也包含 Mount module 回傳的 handler，或沒有 handler 的原因。
- **Hub page** —— reader 打開的頁面。
  它有標題、一行摘要，以及 link list 每一筆各一顆按鈕，依它的順序。
- **Health answer** —— hub 啟動時得到的值，給檢查 hub 是否在執行的 client。
  它有標題、連結的數量，以及 dead link 的數量。
  它也有每一個 mount 及 hub 是否已準備好它，以及 assembler 組裝 hub 的時間。
- **Delegated request** —— mounted app 收到的 request，它的 mount prefix 已經去掉。
- **Mounted answer** —— mounted app 對一個 Delegated request 的回答。
  hub 把它交給 caller，不讀它。
- **Mount failure page** —— hub 在無法準備好的 mount 的 mount prefix 上送出的頁面。
  它說明缺的是哪個 app、從哪個目錄缺席，以及由誰組裝它。
- **Refusal** —— 對 hub 不願或不能回答的 request 的回答：一個狀態碼，以及用文字寫出的原因。

## 2.3 System Context

使用 app 的人與程式，以及 app 連到的外部 system：`c4/workspace.dsl` 的 view `SystemContext`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["System Context View: Home"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>Reader</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>A person who opens the page<br />and chooses an app by its<br />button.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Client</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A script or an agent that<br />asks the hub whether it is<br />up.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Mounted app</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Another app whose app.js the<br />hub requires and hands every<br />request under its prefix.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>Home</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Serves one page of buttons,<br />one for each app, and serves<br />some of those apps under its<br />own address.</div>")
    style 4 fill:#1168bd,stroke:#0b4884,color:#ffffff

    1-. "<div>Opens the page and chooses an<br />app</div><div style='font-size: 70%'></div>" .->4
    2-. "<div>Asks whether the hub is up</div><div style='font-size: 70%'>[HTTP]</div>" .->4
    4-. "<div>Requires its app.js and hands<br />it each request under its<br />prefix</div><div style='font-size: 70%'>[Node.js require]</div>" .->3

  end
```

## 2.4 Dataflow

資料如何在 app 的活動之間移動。
本節寫出各個 stage，以及每個 stage 讀取與寫入的資料。
它也寫出每一份資料的寫入者，以及可以讀取它的 stage 與 role。
它也寫出資料所造成的順序。
hub 有以下各 stage：

- **Prepare the mounts** 在 hub 啟動時執行一次，載入 App config 裡每一個 mount 的 Mount module。
  接著它保留 Prepared mounts。
- **Delegate to a mount** 在 request 的路徑落在某個 mounted app 的 mount prefix 之下時，把這個 request 交給那個 app。
  它先去掉前綴。
  對 hub 無法準備好的 mount，由它給出回答，而不是那個 app。
- **Render the page** 以 App config 的 link list 產生 Hub page。
- **Report health** 以 Health answer 回答 client。

Prepare the mounts 在 hub 回答任何 request 之前執行一次。
之後每個 request 最多執行其他三個 stage 中的一個：它的路徑所選中的那一個。
hub 拒絕沒有任何 stage 接受的 request。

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
  只決定寫入者怎麼做的資料（例如 App config），不列在這一欄。
- **Read by** —— 讀取它的每個 stage 或 role。
  讀取一份 record 也寫入它的 stage 兩欄都有：它輪流修改這份 record。

| Data | Type | Written by | Made from | Read by |
|---|---|---|---|---|
| App config | external input | (assembler) | — | Prepare the mounts, Render the page, Report health |
| Mount module | external input | — | — | Prepare the mounts |
| request | one-run data | reader, client | — | Delegate to a mount, Render the page, Report health |
| Prepared mounts | one-run data | Prepare the mounts | — | Delegate to a mount, Report health |
| Delegated request | one-run data | Delegate to a mount | — | mounted app |
| Mounted answer | one-run data | mounted app | — | reader |
| Mount failure page | one-run data | Delegate to a mount | — | reader |
| Hub page | one-run data | Render the page | — | reader |
| Health answer | one-run data | Report health | — | client |
| Refusal | one-run data | Delegate to a mount, Render the page | — | reader, client |

app 外部的 role：reader、client、assembler 與 mounted app。
reader 提供 request，並讀取 Hub page、Mounted answer、Mount failure page 或 Refusal。
client 提供 request，並讀取 Health answer 或 Refusal。
assembler 手動寫入 App config。
mounted app 讀取 Delegated request，並提供 Mounted answer。
hub 不寫任何 record，所以沒有一列是 record。

### Data Read/Write Rules

本節寫出表中的資料、表寫不出來的資訊。
對每一份資料，它說出這份資料適用在哪裡，以及寫入者是否整份寫入。
它也說出寫入者寫入之後資料是否保持不變，以及由哪個 stage 或 role 刪除它：

- **external input** 不以任何 stage 為寫入者，讀取它的每個 stage 都只讀不寫。
- **The App config** —— Render the page 在它回答的每一個 request 都會讀取它。
  因此對 link list 的修改，在下一個 request 就會反映到 Hub page。
  檔案在那次 request 時違反它的 schema，hub 只拒絕那一次 request，並照常回應。
  只有 Prepare the mounts 讀取檔案裡的 mount。
  Report health 使用檔案的標題，只以 hub 啟動時得到的結果為準。
  因此你新增、移除或搬移的 mount，以及 Health answer 裡的標題，要等 hub 再次啟動才會改變。
- **The Mount module** —— Prepare the mounts 載入它一次。
  對它的修改，要等 hub 再次啟動才會反映到 hub。
- **The Prepared mounts** —— Prepare the mounts 在 hub 回答任何 request 之前寫入它們一次。
  hub 執行期間，它不再重寫它們。
  Delegate to a mount 與 Report health 只讀取它們。
  它們隨 process 一起消失。
- **request 與 outcome** 只存在於該次呼叫之中。
  沒有 record 保留它們，因為 hub 不寫任何 record。
  沒有其他項目保留它們，所以沒有項目刪除它們。
- **The Mounted answer** —— 它是 mounted app 的資料：hub 不讀它，也不改它。

### Order Imposed by the Data

- **Prepare the mounts 先於 Delegate to a mount** —— Prepared mounts。
  只有在 hub 準備好所有 mount 之後，request 才會抵達 mount。
  因此在任何 request 到來之前，hub 就已知道每一個它無法準備好的 mount。
- **Prepare the mounts 先於 Report health** —— Prepared mounts：Health answer 依 hub 準備每個 mount 時的結果顯示它。
- **mount prefix 先於 hub 自己的路由** —— 這不是來自資料，而是一條規則。
  request 的路徑落在某個 mount prefix 之下時，這個 request 交給 Delegate to a mount。
  路徑其餘的部分不同時也是一樣。
  因此它前綴之下的所有路徑，都屬於那個 mounted app。
- 沒有任何 stage 讀取後面 stage 寫入的東西。

### Exception Paths

- **Ending with nothing written** —— 每一次呼叫都以這種情況結束，因為 hub 不寫任何 record。
  不同的是 caller 得到的回答：
  - **不是路由** —— 不是 hub 的路由、也不落在任何 mount prefix 之下的路徑，hub 以 404 拒絕。
  - **少了結尾斜線的 mount prefix** —— 已準備好的 mount 的前綴，少了結尾的斜線。
    hub 以 308 轉址到加上斜線的同一路徑，並保留 query。
    它不把任何 request 交給 mount。
  - **hub 無法準備好的 mount** —— 它的前綴以 Mount failure page 回答，狀態碼 503。
    hub 與其他所有 mount 照常回應。
  - **樣式表不見了** —— hub 以 500 拒絕對它的 request，並指名缺少的檔案。
  - **hub 執行中 App config 壞掉** —— hub 以 500 拒絕對 Hub page 的 request，並指名每一個問題。
    其他所有路由照常回應。
- **Stopping midway** —— mounted app 在回答途中發生失敗。
  一次 throw，或它的 handler 交回的 promise 被 reject，會在它的前綴上得到 502 的回答，並指名那個 app。
  hub 與其他所有 mount 照常回應。
  如果 mounted app 在失敗發生之前已經開始回答，hub 只能關閉連線。

  hub 也會記錄不是從 handler 拿到的失敗，並繼續執行。
  例如之後某個 tick 上的 throw，或 handler 啟動了卻沒有交回的 promise。
  hub 不把這樣的失敗連到任何 mount，因為那個失敗所屬的 request，hub 早已回答完畢。
- **Re-entering midway** —— 沒有任何 stage 會在一次呼叫的中途再執行一次。
  每個 request 都從它的路徑開始，而 Prepared mounts 只在 hub 再次啟動時才會改變。

## 2.5 Naming and Data Structures

app 如何為它寫出或讀取的資料命名，以及那些資料的結構。

- **App config** —— `server.js` 旁邊的 `app.config.json`：UTF-8 的 JSON 物件。
- **Hub page** —— 對 `/` 與 `/index.html` 的回答：UTF-8 的 HTML，不含 script。
- **Health answer** —— 對 `/healthz` 的回答：UTF-8 的 JSON 物件。
- **Mount failure page** —— UTF-8 的 HTML，hub 在 mount prefix 上以 503 送出。
- **Refusal** —— UTF-8 的 plain text。

App config 的結構如下。
它的 schema 在下一節，說明每一個欄位必須包含的值。

```
appConfig = {title, port, links, assembledAt}
links     = [{label, href, note?, mount?}]
mount     = {appDir, skill?}
```

`assembledAt` 是 `yyyy-MM-dd HH:mm:ss`，也是 hub 唯一的 timestamp。
沒有其他任何東西記錄 assembler 是何時做出 hub 的。

Health answer 的欄位：

| Field | Meaning |
|---|---|
| `ok` | 永遠是 `true`：hub 有回答，就表示 hub 在執行 |
| `title` | hub 的標題，以 hub 啟動時得到的結果為準 |
| `links` | link list 的筆數 |
| `dead` | 其中是 dead link 的筆數 |
| `mounts` | 每個 mount 一個物件：`prefix`、`label`、`ok`（hub 是否已準備好它）與 `error`（hub 沒有準備好它時的原因） |
| `assembledAt` | App config 的 `assembledAt` |

## 2.6 Config Schemas

app 的設定檔必須有的欄位，以及欄位之間的限制。
app 只讀它自己的 `app.config.json`，不讀其他設定檔。
在以下情況，hub 在 listen 之前就停下：

- 檔案不存在，或它不是 JSON。
- 檔案沒有 `title`、`port`、`links` 或 `assembledAt`。
- 這些欄位中有一個型別不對。

接著 hub 指名每一個問題，並以結束碼 2 停下。
設定檔缺少某個欄位時，app 給出一則訊息，說這個欄位缺少。
app 不替這個欄位補上值。

命令列上的 `--title` 與 `--port`，取代檔案的 `title` 與 `port`。
`--host` 是讓 hub 綁定到 loopback 位址以外的唯一方式。
命令列上的值只用於一次執行：它不取代檔案缺少的欄位。
assembler 寫入這個檔案，並拒絕以下項目：

- 沒有 `label` 或 `href` 的 link entry
- `href` 不是這個 origin 上路徑的 mount
- 是 hub 自己的路由之一，或被兩個 mount 使用的 mount prefix。

`app.config.json` 的欄位：

| Field | Meaning | Allowed values | What changing it costs |
|---|---|---|---|
| `title` | Hub page 的標題，以及它在瀏覽器分頁上的名稱 | 任何文字；`--title` 會取代它 | 下一個對 Hub page 的 request；下一次啟動時的 Health answer |
| `port` | hub 回應的 port | 一個 port，整數；`--port` 會取代它 | hub 重新啟動 |
| `links` | link list：每一顆按鈕，依頁面顯示它們的順序 | 一份 link entry 的清單，每一筆都有 `label` 與 `href` | 下一個對 Hub page 的 request；mount 則是下一次啟動 |
| `links[].label` | 按鈕的標籤 | 不是空的文字 | 下一個對 Hub page 的 request |
| `links[].href` | 按鈕前往的地方，按鈕原樣顯示它；若是 mount，是這個 origin 上的一個路徑，也就是 mount prefix | 任何位址；若是 mount，是以 `/` 開頭、不是 hub 自己的路由之一、也不是另一個 mount 的前綴的路徑 | 下一個對 Hub page 的 request；mount 則是下一次啟動 |
| `links[].note` | 這個 app 的用途，頁面把它顯示在按鈕下方 | 文字；選填 | 下一個對 Hub page 的 request |
| `links[].mount.appDir` | mounted app 的目錄，它的 Mount module 所在的地方 | 絕對路徑 | hub 重新啟動 |
| `links[].mount.skill` | owner skill；有了它，失敗時就能說出該去找誰，而不只是缺了什麼 | 一個 skill 的名稱；選填 | hub 重新啟動 |
| `assembledAt` | assembler 組裝 hub 的時間 | 文字，格式為 `yyyy-MM-dd HH:mm:ss` | hub 重新啟動 |

**mount 指名的是它的 owner skill，不是它的位置。**
assembler 依一份經過人審查的 registry，寫入 mount 的 `appDir` 與 `skill`。
它以組裝那個 app 的東西的名字找到它們。
它不從要求當下才有人提供的路徑找它們。

提供路徑的人，必須知道那個路徑並保持它正確。
提供名字的人不必這麼做，因為一個 app 位在哪裡，是組裝它的那個東西的事。
要求當下才有人提供的路徑，是沒有人審查過的輸入，而它會抵達 filesystem。
assembler 拒絕不在 registry 裡的名字，並說明要加入哪一項。

registry 也帶著每個 app 的預設 label、href 與 note。
因此只要 mount 的名字，就足以產生一筆完整的 link entry。

**mount 是 hub 唯一會走出自己目錄去拿的東西。**
沒有 mount 的 hub，可以整個搬走。
有 mount 的 hub，只能連同它所掛載的那些目錄一起搬。
如果把每個 mounted app 複製進 hub，這些副本不會保持最新，也沒有任何訊息會告訴你。
一份不是最新的副本，遠比一個 resolve 不了的路徑難看出來。

## 2.7 Derivation Rules

app 如何得到它沒有直接看到的每一個值。

### A mount prefix

- mount 的 `href` 的路徑，去掉它的 query、fragment 與結尾斜線。
  它只有一個來源：按鈕上顯示的位址。
- 不是從 request 來的路徑，也不是單獨的 `/`。
- 不是這個 origin 上路徑的 `href`，得不到 mount prefix。
  這時 hub 不準備這個 mount，而 Health answer 會給出原因。

### The dead count

- `href` 的 scheme 是 `file` 的 link entry，hub 在 App config 裡計數它們。
- 不是一項檢查某個連結是否有回應的測試。
  hub 無法知道 reader 是怎麼來到這一頁的。
  而且同一份 link list 也可以直接從檔案打開，在那裡這樣的連結是可以用的。
- Health answer 與 assembler 會給出它，但 Hub page 不顯示它。

## 2.8 Presentation Contract

本節說出 app 可以顯示的資料，以及可以看到它的人。
它也說出使用者必須能夠啟動哪些動作。
最後，它說出使用者看到的資料是否與 app 所做的操作一致。

所有來到 hub 的人，都看得到它的全部。
hub 不辨識使用者是誰，而它只顯示它的設定。

本文件說明 hub 的運作，以及它告訴 reader 的資料。
它不說明 hub 看起來的樣子。
顏色、hover 狀態、border 或 typeface，是頁面各 element 的性質。
關於它的決定，跟著這些 element 一起做，而不是寫在本文件裡。
檢驗方式：把按鈕換成另一種顏色，如果有一句話因此變成錯的，它就不該寫在本文件裡。

**app 的輸出講清楚的事**

- **一個頁面：一個標題、一行摘要，以及依 link list 順序排列的按鈕。**
  沒有 panel、沒有 filter、沒有控制項：hub 唯一的運作就是打開 app。
- **每顆按鈕依序顯示它的標籤、原樣的位址，以及該筆有 note 時的那段說明。**
  頁面一律顯示位址。
  錯的 host 或 port 是 hub 唯一的失敗。
  reader 無法找出自己看不到的問題的原因。
- **按鈕恰恰就是 link list 的各筆，順序也相同。**
  頁面不新增、刪除、搬動或修改任何一顆按鈕。
  如果它這麼做，頁面與設定就不一致，而沒有任何部分說明哪一邊才對。
- **所有連結看起來都一樣：頁面不標示 dead link。**
  hub 無法知道 reader 是怎麼來到這一頁的。
  同一份 link list 也可以直接從檔案打開，在那裡那顆按鈕是可以用的。
  所以一個在某一頁正確的標示，在另一頁就是錯的。

  這會造成一個問題，我們接受它，而本文件說明它。
  點了 dead link 的 reader，得不到頁面，也得不到說明原因的訊息，還可能再點一次。
  hub 把這項資訊保留在不改變頁面外觀的地方。
  Health answer 計算 dead link 的數量，而 assembler 會指名它們。
- **頁面由 hub 在 request 到來時產生，不是在之前的某一步產生，也不是由瀏覽器裡的 script 產生。**
  因此頁面不帶 script，而設定的變更會在下一個 request 反映到頁面。
  否則 hub 送出的頁面與設定可能不一致。
- **一個 app 不在的 mount，是一顆能用的按鈕，通往一個說出正確原因的頁面。**
  這顆按鈕看起來與其他所有按鈕一樣。
  reader 打開它時，會看到 Mount failure page。
  那個頁面說明缺的是哪個 app、從哪個目錄缺席，以及由誰組裝它。
  因此 reader 在自己已經走到的地方得到原因。
  reader 不會在 grid 裡看到一顆不一樣的按鈕，也不必去找那個差異的原因。

**每一種呈現都要回答的問題**

1. *沒有結果時，使用者看到哪些資料？
   app 在哪裡顯示它沒有用到的項目數量？*
   link list 裡沒有任何一筆時，頁面會說設定裡沒有任何連結。
   它也會說明要把連結加到 link list。
   頁面顯示所有的項目：它顯示 dead link 的方式與其他所有連結一樣。
   Health answer 與 assembler 會給出 dead count。
2. *使用者能啟動哪些流程？
   使用者不能啟動的流程，原因是什麼？*
   reader 可以用按鈕打開 link list 上的每一個 app，mounted app 也包括在內。
   reader 也可以從 Mount failure page 回到 hub。
   頁面沒有其他運作的控制項，因為 hub 唯一的運作就是打開 app。

   只有 assembler 會新增、移除或搬動按鈕，或掛載一個 app。
   這是對 App config 的修改，而 reader 無法從頁面做這件事。
3. *有人看到每一項擷取在使用者自己的環境中都正確運作了嗎？*
   本文件沒有記錄任何一次 hub 的執行。
   hub 只取得它自己的設定，並在啟動時取得每一個 Mount module。
   hub 無法知道一個連結位址上的 app 是否有回應。
4. *如果有人也能從這個 app 以外的位置取得這些內容，app 會給出那個位址嗎？*
   是：每顆按鈕都原樣顯示它的位址，所以 reader 看得到每一個 app 位在哪裡。
   mounted app 也保有它自己的設計給它的 port。
5. *使用者把檢視範圍縮小之後，畫面上的數字與下一個動作的項目相符嗎？*
   沒有任何部分會縮小檢視範圍，也沒有任何一步作用在一組項目上。
6. *app 對一個動作的項目數量設了什麼上限？
   app 如何拒絕更大的數量，這個動作又是否可能在做完所有項目之前停止？*
   沒有任何一步作用在一組項目上，而 hub 不寫任何資料。
   所以沒有任何一步會在做完所有項目之前停下。
7. *app 拒絕使用者的 request 之後，使用者必須做什麼動作？*
   在 Mount failure page 上，執行它指名的 owner skill 來組裝那個 app。
   然後再次啟動 hub。
   mount 上的 502 表示 mounted app 在回答途中發生失敗。
   hub 與它的其他 mount 照常回應。
   404 表示這個位址不是 hub 的路由：回到 hub 的頁面，使用它的按鈕。
8. *在預設設定下，哪些人可以存取 app？
   存取範圍變大時，誰會知道？*
   只有 loopback 位址，`127.0.0.1`。
   `--host` 會放寬存取範圍。
   這時 hub 在啟動時，會告訴它 console 前的人：其他電腦可以存取 hub。
   mount 取得同樣的存取範圍：hub 的存取範圍放寬時，每一個 mounted app 的存取範圍也跟著放寬。

## 2.9 HTTP API

caller——頁面、AI agent、script——可以透過 HTTP 呼叫的每一條路由。
它也寫出每次呼叫執行 2.4 的哪些 stage。

caller 只透過這些路由存取 hub。
caller 不 import hub 的模組，也不讀它的檔案。

- `/`、`/index.html`，任何 method —— 執行 Render the page。
  - **Takes** —— 沒有資料
  - **Answers** —— Hub page
  - **Refuses** —— App config 在那次 request 時違反它的 schema 時，以 500 拒絕，並指名每一個問題
- `/app.css`，任何 method —— 不執行任何 stage。
  - **Takes** —— 沒有資料
  - **Answers** —— 樣式表，依它不會改變的名稱
  - **Refuses** —— 不拒絕任何 request，但檔案不見時，hub 以 500 拒絕 request
- `/healthz`，任何 method —— 執行 Report health。
  - **Takes** —— 沒有資料
  - **Answers** —— Health answer
  - **Refuses** —— 不拒絕任何 request：回答不帶任何機密
- 落在某個 mount prefix 之下的每一條路徑，任何 method —— 執行 Delegate to a mount。
  - **Takes** —— mounted app 的路由所接受的資料
  - **Answers** —— Mounted answer，或少了結尾斜線的前綴得到 308，或無法準備好的 mount 得到 Mount failure page 與 503
  - **Refuses** —— mounted app 在回答途中發生失敗時，以 502 拒絕，並指名那個 app
- 其他每一條路徑 —— 不執行任何 stage。
  - **Takes** —— 沒有資料
  - **Answers** —— 沒有資料
  - **Refuses** —— 所有 request，以 404

**Guards**

- **hub 自己的路由** —— `/`、`/index.html`、`/app.css` 與 `/healthz` 不能是 mount prefix。
  assembler 會拒絕這樣的 mount。
  Prepare the mounts 也會拒絕它。
  它把這個 mount 顯示為未準備好，並指名這個 mount 會擋住的路由。
  hub 的路由照常回應。
- **最長的前綴** —— 路徑落在兩個 mount prefix 之下的 request，交給較長的那一個前綴。
  因此掛在 `/a` 的 mount，不會拿走掛在 `/a/b` 的 app 的 request。
  路徑等於前綴本身、或是前綴後面接著 `/` 時，才算落在那個前綴之下。
  `/ab` 不算落在 `/a` 之下。
- **少了結尾斜線的前綴** —— 已準備好的 mount 的前綴，少了結尾的斜線。
  hub 以 308 轉址到加上斜線的同一路徑，並保留 query。
  hub 不把少了結尾斜線的前綴照原樣交給 mount。
  兩者在 reader 眼中看起來幾乎一樣，在瀏覽器眼中卻不同。
  頁面上的相對位址，在前者會對著上一層路徑 resolve，在後者則對著 mount resolve。
- **一個前綴、一個 mount** —— 如果 link list 裡排在前面的 mount 已有相同的 mount prefix，hub 會對後面的那一個拒絕這個前綴。
  它把後面的那個 mount 顯示為未準備好。
- **request 裡的路徑碰不到檔案系統** —— hub 依樣式表不會改變的名稱讀取它。
  它把 mount prefix 與設定裡的清單比對，而不從 request 拼出來。

## 2.10 Mountable Handler

一個 hub 如何提供這個 app：hub 啟動時，它 require `app.js`，並呼叫 `createApp(options)` 一次。
這個 hub 就是提供者，沒有任何 hub 掛載它。
所以本節從 hub 這一側陳述這份契約：hub 對它所掛載的每一個 app 要求的項目。

- `mountedAt` —— app 接收 request 時所在的 mount prefix。
  每一個 request 到達 handler 之前，hub 先從它去掉這個前綴。

它給出 `(req, res)` handler，或一個給出那個 handler 的 promise。
這個 handler 提供 mounted app 的路由，與 app 自己的伺服器一樣。
程式載入 `app.js` 時，app 的任何部分都不會啟動。

一個 app 符合以下兩個條件時，就是可掛載的。
這兩個條件都是 app 的責任，不是 hub 的：

1. **它匯出自己的 request handler。**
   它在自己的 `server.js` 旁邊有一個 `app.js`，匯出 `createApp(options)`。
   它是 factory 而不只是 handler，因為這樣的 app 可能需要先準備，才能回答。
   例如，有的 app 要從 network share 讀一份索引，有的 app 要讀一份 projected view。
   只有 handler 的話，就得在第一個 request 時做這件事。
   這樣啟動時的失敗，就會變成給最先到的人的一個壞掉的頁面。
2. **它發出的每一個位址，都相對於它自己的頁面。**
   位於 `/app.css` 的樣式表或對 `/api/data` 的呼叫，會對著 origin resolve，而不是對著 mount。
   所以在前綴之下，它會離開這個 app。
   `./app.css` 與 `./api/data` 則跟著頁面，到提供它的每一個地方。

它的 `server.js` 只保留在 port 上 listen 的部分，並加上一道防護。
有了這道防護，直接執行 `server.js` 時，它在自己的 port 上提供這個 app。
程式 require 它時，沒有任何部分會啟動。
這兩種執行方式給出的是同一個 app，不是它的副本。

hub 能檢查第一個條件，卻無法檢查第二個條件。
缺少的匯出，在 hub 準備 mount 時就看得到。
錯的絕對位址，則要到 reader 載入頁面、某個 request 落到 mount 之外時才看得到。
hub 不會讓第二個條件看起來是對的。
要由人檢查 mounted app 的頁面來證明它，而不是認定它是對的。

在以下情況，hub 無法準備一個 mount：

- 目錄裡沒有 `app.js`。
- `app.js` 沒有匯出 `createApp`。
- handler 不是函式。
- hub 準備 mount 時發生 throw 或 rejection。

這時 hub 不準備這個 mount：它的前綴以 Mount failure page 回答，而 Health answer 給出原因。
hub 與其他所有 mount 照常回應。

## 2.11 Invariants

在每一個 stage、每一條路由都成立、沒有例外的規則：

- **App config 是讓兩個 hub 不同的唯一東西。**
  hub 自己不帶任何標題、port、連結或位址：兩個 hub 是同一份程式碼讀兩個檔案。
  否則一個 hub 的名字寫進程式碼，會讓之後的每一個 hub 都成為第一個 hub 的副本。
- **hub 只讀自己的設定，只執行那份設定所掛載的 app。**
  它不呼叫任何 service、不開啟任何 network share，也不持有任何自己的資料。
  mounted app 做的是它自己的設計說它做的事。
  hub 不檢查它，而 mounted app 的規則也不是 hub 的規則。
- **request 不指名檔案，也不指名 mount。**
  caller 提供的任何字串，都碰不到 filesystem，也選不了目錄。
- **預設最小暴露。**
  hub 只回應 loopback 位址，直到有人在命令列上給出 host。
  hub 會對給出 host 的人說清楚每一個更寬的綁定。
  mount 取得同樣的存取範圍：hub 的存取範圍放寬時，每一個 mounted app 的存取範圍也跟著放寬。
- **port 已被佔用時，hub 停下，不去搶這個 port。**
  hub 以非零的結束碼停下，並說明原因。
  因此 reader 不必去找是兩個伺服器中的哪一個在回答。
- **一個目錄只有一樣東西寫。**
  一個 hub 的目錄只由一樣東西寫。
  如果有兩樣東西寫它，最後執行的那一個保留它的修改，而另一個的下一次執行又把這個修改蓋掉。
  沒有任何訊息會告訴你，因為兩邊都正常運作。
- **mounted app 的失敗留在它自己的 mount 之內。**
  好幾個 app 在同一個 process 裡時，一個失敗就能讓它們全部停下。
  所以 hub 在某個前綴上回答的失敗，不會讓 hub 或另一個 mount 停下。
  hub 也會記錄不是從 handler 拿到的失敗，並繼續執行。
  它不把那個失敗連到任何 mount，因為那個失敗所屬的 request，hub 早已回答完畢。

  這會造成一個問題，我們接受它，而本文件說明它。
  hub 在一個沒有任何部分接住的錯誤之後繼續執行時，無法確定它的狀態是正確的。
  這通常正是 process 在這種情況下會停下的原因。
  我們接受這個問題，因為 hub 不持有任何自己的資料。
  而且另一種做法更糟：那樣的話，一個 hub 只是代為提供的 app，就能讓 hub 提供的其他所有 app 停下。
- **mount 只會增加，對 hub 與對 app 都是如此。**
  沒有 mount 時，hub 就只是它的頁面與它自己的路由。
  被 hub 掛載的 app，在它自己的 port 上仍然照舊運作。

1.4 的目標，以及承載它們的規則：

| Goal | Carried by |
|---|---|
| 一頁、一個位址 | 2.8 一個頁面；2.9 Hub page |
| 連結是設定，絕不是程式碼 | 2.6 `links`；2.8 按鈕恰恰就是 link list 的各筆 |
| hub 本身也是設定 | 2.6；Invariants，App config 是讓兩個 hub 不同的唯一東西 |
| 按鈕不能用時，絕不宣稱它能用 | 2.7 The dead count；2.8 所有連結看起來都一樣、一個 app 不在的 mount |
| 什麼都不必安裝 | Invariants，hub 只讀自己的設定 |
| 預設最小暴露 | 2.8 問題 8；Invariants，預設最小暴露 |
| app 可以由 hub 親自提供 | 2.4 Delegate to a mount；2.9 Guards；2.10 Mountable Handler；Invariants，mounted app 的失敗留在它自己的 mount 之內、mount 只會增加，對 hub 與對 app 都是如此 |

# 3. Design — "How is the system structured?"

本章寫出讓 app 遵守第 2 章的設計。
它寫出 container 與 component，以及每個 component 如何完成它的工作。
它也寫出檔案的位置，以及每項 capability 呈現給使用者的形式。

## 3.1 Containers

app 的執行環境與資料檔，以及使用它們的人與程式：`c4/workspace.dsl` 的 view `Containers`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Container View: Home"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>Reader</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>A person who opens the page<br />and chooses an app by its<br />button.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Client</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A script or an agent that<br />asks the hub whether it is<br />up.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Mounted app</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Another app whose app.js the<br />hub requires and hands every<br />request under its prefix.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 4 ["Home"]
      style 4 fill:#ffffff,stroke:#0b4884,color:#0b4884

      5("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML in a browser]</div><div style='font-size: 80%; margin-top:10px'>The page of buttons in the<br />browser, with its style<br />sheet.</div>")
      style 5 fill:#438dd5,stroke:#2e6295,color:#ffffff
      6("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>The server that renders the<br />page, answers the health<br />check and delegates to the<br />mounts.</div>")
      style 6 fill:#438dd5,stroke:#2e6295,color:#ffffff
      8[("<div style='font-weight: bold'>App config</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The title, the port and the<br />link list of the hub.</div>")]
      style 8 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    5-. "<div>Asks for the page, the style<br />sheet and a mounted app</div><div style='font-size: 70%'>[HTTP]</div>" .->6
    2-. "<div>Asks whether the hub is up</div><div style='font-size: 70%'>[HTTP]</div>" .->6
    6-. "<div>Reads the title, the port and<br />the link list</div><div style='font-size: 70%'>[File read]</div>" .->8
    6-. "<div>Requires its app.js and hands<br />it each request under its<br />prefix</div><div style='font-size: 70%'>[Node.js require]</div>" .->3
    1-. "<div>Opens the page and chooses an<br />app</div><div style='font-size: 70%'></div>" .->5

  end
```

## 3.2 Components

每個有 component 的 container 的 component。
沒有 component 的 container 在這裡沒有 view，例如資料檔。

### Node server

view `Components-node`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: Home - Node server"]
    style diagram fill:#ffffff,stroke:#ffffff

    2("<div style='font-weight: bold'>Client</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A script or an agent that<br />asks the hub whether it is<br />up.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Mounted app</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Another app whose app.js the<br />hub requires and hands every<br />request under its prefix.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 4 ["Home"]
      style 4 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 6 ["Node server"]
        style 6 fill:#ffffff,stroke:#2e6295,color:#2e6295

        7("<div style='font-weight: bold'>Hub server</div><div style='font-size: 70%; margin-top: 0px'>[Component: JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Renders the page from the<br />link list, answers /healthz<br />and hands a mount prefix to<br />its app.</div>")
        style 7 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      5("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML in a browser]</div><div style='font-size: 80%; margin-top:10px'>The page of buttons in the<br />browser, with its style<br />sheet.</div>")
      style 5 fill:#438dd5,stroke:#2e6295,color:#ffffff
      8[("<div style='font-weight: bold'>App config</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The title, the port and the<br />link list of the hub.</div>")]
      style 8 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    5-. "<div>Asks for the page, the style<br />sheet and a mounted app</div><div style='font-size: 70%'>[HTTP]</div>" .->7
    2-. "<div>Asks whether the hub is up</div><div style='font-size: 70%'>[HTTP]</div>" .->7
    7-. "<div>Reads the title, the port and<br />the link list</div><div style='font-size: 70%'>[File read]</div>" .->8
    7-. "<div>Requires its app.js and hands<br />it each request under its<br />prefix</div><div style='font-size: 70%'>[Node.js require]</div>" .->3

  end
```

## 3.3 Core Component Responsibilities

每個 component 一條，寫出它的檔案、它執行 2.4 的哪些 stage、它唯一的工作與它的邊界。
跨越邊界的一次修改，就是對兩個 component 的修改。
2.4 的每一個 stage 都由其中一個 component 執行。
若沒有任何 component 執行某個 stage，就沒有人為那項活動寫程式碼。

- **Hub server**，檔案 `server.js` —— 執行 2.4 的四個 stage，畫在 3.2 的 view `Components-node` 中。
  這四個 stage 是 Prepare the mounts、Delegate to a mount、Render the page 與 Report health。
  它唯一的工作：從 App config 與 Prepared mounts 回答 2.9 的每一條路由。
  它也管理位址：它綁定到這個位址，並說明哪些電腦可以存取它。
  它的邊界：如果這個 component 做出關於頁面外觀的決定，就多了第二個得去改的地方。
  而且如果某條路由讀取 request 所指名的檔案，網路就能存取 filesystem。

component 如何互動：Hub server 產生 Hub page，頁面以相對於自己的位址載入 Stylesheet，也就是檔案 `public/app.css`。
瀏覽器對 Stylesheet 送出 request 時，Hub server 也會提供它。
Stylesheet 不是 component：它不執行任何 stage，只說明 Hub page 看起來的樣子。
如果 Stylesheet 裡的某條規則說明的是頁面的運作，而不是頁面的外觀，Hub server 不會遵守那條規則。
頁面不是第三個 component：它沒有自己的運作，是 Hub server 的輸出。
mounted app 也不是這個 system 的 component：它是另一個 system，由一個 mount 連到它。

**一切都由 Node 做，沒有 kernel。**

Hub server 選出每一個 request 的路由、以 link list 產生頁面、提供 Stylesheet，並給出 Health answer。
它也載入 mounted app，並把 request 交給它們。
它不啟動任何 process，也不對任何 app 的領域做任何決定。
換掉一個 mounted app，改變的是 reader 透過 hub 得到的 app，而不是 hub。

## 3.4 Execution Flow

3.3 的每一個 component 在運行時如何完成工作。
依序寫出它的 step，用程式碼給它們的名稱。
也寫出每一個分支、每一次重試與平行處理。
也寫出程式碼自己選擇、而非資料造成的每一個順序。
使用者能啟動的每一個流程，它的呼叫順序是 `c4/workspace.dsl` 的一個 dynamic view。
本節引用第 2 章的規則，不重述它們。

| Flow the user can start | Dynamic view |
|---|---|
| 開啟 link list 上的一個 app，包括掛載的 app | `Dynamic-server-mount` |
| 從 Mount failure page 回到 hub | `Dynamic-server-load` |

### Hub server

1. 每次有人啟動 `server.js`，`main` 就會執行。
   沒有任何程式 require 這個 hub，因為沒有任何 hub 掛載它（2.10）。
2. `resolveOptions` 透過 `parseArgs` 取得 `--port`、`--host` 與 `--title`。
   `readAppConfig` 讀取 `server.js` 旁邊的 `app.config.json`，並檢查 2.6 的每一個欄位。
   檔案違反 schema 時，它逐項回報每一個問題。
   接著 `main` 什麼都不啟動，process 以結束碼 2 停下（2.6）。
   否則 port 與標題用參數的，沒有參數時才用檔案的。
   host 用參數的，沒有參數時就是 loopback 位址（2.11）。
3. `prepareMounts` 執行 Prepare the mounts。
   對每一筆帶有 `mount` 的 link entry，`mountPrefix` 從它的 `href` 取出 mount prefix（2.7）。
   它拒絕缺少的前綴、是 hub 自己的路由之一的前綴，以及另一個 mount 已有的前綴（2.9，Guards）。
   接著它 require 目錄裡的 `app.js`，以 `mountedAt` 呼叫 `createApp`，並等待結果（2.10）。
   被拒絕或發生失敗時，它保留原因，那個 mount 維持未準備好。
4. hub 把 Prepared mounts 排序，前綴最長的排在最前面。
5. 對每一個 request，`matchMount` 找出路徑落在其前綴之下的那個 mount。
   它在 hub 檢查自己的路由之前做這件事（2.4，Order Imposed by the Data）。
6. `delegate` 對沒有 handler 的 mount，以 `renderMountFailure` 產生的 Mount failure page 回答。
   對少了結尾斜線的前綴，它以 308 回答。
   對其他所有 request，它去掉前綴、保留 query，並呼叫 handler。
   一次 throw，或 handler 交回的 promise 被 reject，會交給 `mountFailed`。
   `mountFailed` 以 502 回答，或在失敗發生之前回答已經開始時關閉連線（2.4，Exception Paths）。
7. `/` 與 `/index.html` 會再執行一次 `readAppConfig`。
   hub 以 `renderPage`，依它讀到的標題與 link list 回答它們。
   檔案有問題時，hub 以 500 回答 `describeProblems` 指名的問題（2.4，Exception Paths）。
   按鈕由 `renderButtons` 產生，它先把每一個值交給 `esc`。
8. hub 依不會改變的名稱，從 `public/` 讀取 `/app.css`。
   它依啟動時得到的值與 Prepared mounts 回答 `/healthz`，`dead` 由 `schemeOf` 計數（2.7）。
   其餘所有路徑一律以 404 回答。
9. port 已被佔用時，hub 會說明，process 以結束碼 3 停下（2.11）。
10. hub 開始 listen 之後，安裝記錄 uncaught exception 與 unhandled rejection 的 handler。
    這些 handler 讓 hub 繼續運作（2.11）。
    hub 開始 listen 之前，失敗會讓 hub 停下並由 hub 說明，因為那時還沒有任何部分需要保持運作。
11. 接著 hub 顯示標題、每一個連結與 dead count，以及每一個 mount 及 hub 是否已準備好它。
    它也顯示它所提供的位址，以及哪些電腦可以存取它（2.8，問題 8）。

## 3.5 Directory Structure

app 的檔案在檔案系統中的位置，以及把它們分層的規則。
hub 的檔案放在它的根目錄，以及 `public/` 與 `docs/` 之下。
Hub server 與它的設定在根目錄，瀏覽器載入的檔案在 `public/` 之下。
設計文件在 `docs/` 之下，hub 不讀它們。
hub 的設定放在伺服器旁邊，不在它上面。
所以目錄可以整個搬走，裡面的每一條路徑都仍然正確。

- `server.js` —— Hub server。
- `public/app.css` —— Stylesheet。
- `app.config.json` —— App config。
- `start.cmd` —— 一行的 launcher，在 Windows 上啟動 Hub server。
- `README.txt` —— hub 需要的東西，以及如何執行它。
- `docs/` —— 本設計文件與頁面的 element inventory，各附它的 twin。
- `docs/c4/` —— 本文件所嵌入之 view 的 C4 model：`workspace.dsl` 與 `views/`。

這個目錄也放著 assembler 對 hub 的 lifecycle 所保留的紀錄。
hub 不讀它。
mount 不在這裡增加任何檔案：mounted app 留在它的 owner skill 組裝它的地方，hub 從那裡載入它。
所以不論 hub 提供幾個 app，這個配置都成立。
每一個 hub 都是同一個配置。
兩個 hub 的差別，只在於它們的 `app.config.json`，以及它們各自的 `docs/` 從一開始至今的變化。

**什麼可以搬動，搬動的代價是什麼。**
有 mount 的 hub，只能連同它所掛載的那些目錄一起搬，因為每一個 `appDir` 都是絕對路徑（2.6）。
搬動一個 mounted app，它的 mount 就停止運作：在有人重新寫入它的 `appDir` 之前，hub 會把它顯示為未準備好。
沒有 mount 時，你可以把整個目錄複製到別處，不經修改就在那裡執行。
這是因為 app 只讀 2.6 的 `app.config.json`。
它以自己的目錄為基準算出每一個路徑。

## 3.6 Presentation Form

本節寫出 2.8 裡的每一條「使用者必須能夠……」，以及提供它的 component。
它也寫出它呈現給人的形式（控制項、頁面或捷徑），以及有幾個。
它也寫出使用者用來認得它的名稱。

| Capability | Component | Form | Name the user sees |
|---|---|---|---|
| 開啟 link list 上的一個 app，包括掛載的 app | Hub server | link list 的每一筆各一顆按鈕，依它的順序 | 那一筆的標籤 |
| 從一個不在的 mount 回到 hub | Hub server | Mount failure page 上的一個連結 | Back to，後面接著 hub 的標題 |

每一列都是 2.8 問題 2 的一個流程，而 reader 能啟動的每一個流程都有一列。
Health answer 是給 client 用的，在頁面上沒有入口。
新增或掛載一個 app 是 assembler 的事，也沒有入口。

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

- **由設定控制 hub：Hub server 與 Stylesheet 裡沒有任何 host、port、標題、位址或 hub 的名字。**
  程式碼無法知道它提供的是哪一個 hub，而這正是目的（2.11）。
- **輸入值沒有預設值：App config 缺少某個欄位時，hub 會說明這個欄位不存在。**
  hub 不補上任何值。
  否則一個沒有 port 的 hub，會在一個沒有人選過的 port 上回應。
  沒有任何訊息說明 hub 用了另一個值（2.6）。
- **hub 載入 mount，而不啟動它。**
  hub require mounted app 的 `app.js`，並呼叫它的 factory。
  它不啟動第二個 process，也不啟動那個 app 自己的伺服器。
  因此 hub 維持是一個 process、一個 port、一個要停止的東西（2.10）。
- **Hub page 發出的每一個位址，都相對於頁面：`./app.css`，不是 `/app.css`。**
  Mount failure page 是例外：它在前綴之下的任何深度都會回答。
  所以它以 `/` 連到 hub，並把樣式放在頁面裡。
  這是因為沒有任何一個指向 Stylesheet 的相對位址，在每一個深度都正確。
- **啟動時，失敗會讓 hub 停下並由 hub 說明；啟動之後，失敗則只留在局部。**
  不正確的 App config 會讓 hub 停下，並附上指名錯誤的訊息。
  已被佔用的 port 也會讓 hub 停下（2.6，2.11）。
  hub 開始 listen 之後，hub 無法準備好的 mount 只讓那個 mount 停下，並在它自己的前綴上說明。
  這是因為一個沒有人組裝的 app，不構成拿掉其他按鈕的理由。
- **兩份設計文件互不指名。**
  本文件與頁面的 element inventory，各自寫出自己的範圍。
  所以兩份文件可以依任何順序閱讀。
  其中一份的章節重新編號時，另一份仍然正確。

  如果一份文件裡的規則需要另一份文件裡的理由，就把那個理由完整寫出來。
  不要引用它。
  另一個檔案裡的章節編號，是一個會變成錯的連結，而沒有任何訊息會告訴你。

## 4.2 Implementation Guidelines and Tools

- Node `10` 或之後的版本：hub 需要全域的 `URL` 與 `async` 函式。
  hub 裡沒有任何地方指定版本，本文件也不記錄 hub 跑過的版本。
- **Node 只使用它的標準函式庫。**
  沒有 `npm install`、沒有 CDN、沒有 web font、沒有圖片，頁面裡也沒有 script。
  hub 必須能在一台沒有安裝任何 package 的電腦上執行。
- Hub server 只有 strict mode 下的函式，沒有 framework，也沒有 class。
  它以一段註解開頭。
  這段註解說明伺服器做出的決定，以及它交給 App config 去做的決定。
- hub 寫出的每一個頁面、檔案與 refusal 都是 UTF-8，在它的 `content-type` 裡註明這一點，並帶有 `cache-control: no-store`。
  hub 以 UTF-8 讀取 App config。

## 4.3 Safety and Robustness

- **hub 不接受任何 secret，不論在命令列上或其他任何地方。**
  其他每一個 process 都讀得到 process 清單，而 hub 沒有任何需要 secret 的資料。
- **每一個抵達頁面的值都要經過跳脫，兩種引號都包括在內。**
  hub 在一個值成為 markup 的地方，把 `&`、`<`、`>`、`"` 與 `'` 跳脫一次。
  它不因為一個值是設定，就認定它是安全的。
  一個值除了落在文字裡，也會落在 attribute 裡，而 hub 沒有跳脫它時，它就會從自己的 attribute 裡逃出來。
- **hub 依 Stylesheet 不會改變的名稱讀取它，並且不從 request 的路徑拼出任何路徑。**
  否則一個特製的路徑，就能抵達 App config 或文件（2.11）。
- **hub 把 mount prefix 與設定裡的清單比對，而不從 request 拼出來。**
  否則一個 request 就能選擇一個目錄（2.11）。
- **hub 接住 mounted app 的 throw、rejection 與未被接住的失敗。**
  否則一個 app 的失敗會讓 process 停下，連同其他所有 mount（2.11）。
- **hub 啟動時，會說明每一個綁定到 loopback 位址以外的位址。**
  啟動它的人因此知道，每一個 mounted app 都有同樣的存取範圍。

## 4.4 Platform Traps

只收錄產生過「有人以為正確、實際上卻不正確」結果的問題：

- **瀏覽器在以 `http` 送來的頁面上擋下 `file://` 連結，而且不會告訴你。**
  我們在一個由伺服器以 `http` 送出、列出連結的 HTML 頁面上遇到它。
  它的 `file://` 按鈕被人按下時沒有作用，看起來卻跟能用的按鈕一樣。
  hub 把這樣的連結顯示得跟其他所有連結一樣，並在 Health answer 裡計數（2.8）。
  它不在頁面上標示它，因為那個標示到了另一個頁面就是錯的。

## 4.5 Verification Obligations

本文件寫出的每一條規則、人如何證明這條規則正確，以及由誰證明。
3.3 的每一個 component 都至少在一列中。
這是必要的，因為沒有任何一列證明的 component，沒有人能證明它正確運作。
要證明一條規則正確，人必須看到 app 做出這條規則所說的操作。
只讀過必須做出這個操作的程式碼是不夠的。

| Claim | Rule | Proven by | Performed by |
|---|---|---|---|
| App config 缺少或壞掉時，hub 在 listen 之前就以結束碼 2 停下，並指名每一個問題；參數不取代檔案缺少的欄位 | 2.6 | 2026-11-02，複本以七個檔案啟動：沒有 `port`；沒有 `port`，但有 `--port`；沒有 `title`，但有 `--title`；沒有 `links` 也沒有 `assembledAt`；`port` 是文字而 `links` 不是清單；不是 JSON 的檔案；以及沒有檔案。每一次它都以結束碼 2 停下、指名每一個問題，而且沒有 listen。每一項測試在補上欄位的舊程式上都會失敗 | `test_hub.js`，由 `node` 在暫存目錄裡的一份 hub 複本上執行 |
| 對 App config 的修改在下一個 request 就會反映到頁面；hub 執行中檔案壞掉時，hub 只拒絕頁面 | 2.4；2.8 | 2026-11-02，測試在執行中的複本的檔案裡新增一個標題與一顆按鈕，下一個 request 頁面上就有。接著測試把檔案弄壞，再拿掉 `title`。hub 以 500 回答並指名問題，而 `/healthz` 照常回答。每一項測試在只讀一次檔案的舊程式上都會失敗 | `test_hub.js`，由 `node` 在暫存目錄裡的一份 hub 複本上執行 |
| 按鈕與 App config 一致 | 2.8 | 2026-11-02，頁面的 8 個 anchor 依序與 App config 的標籤與 href 一致 | `test_hub.js`，由 `node` 在暫存目錄裡的一份 hub 複本上執行 |
| 設定裡的文字不會變成 markup | 4.3 | 2026-11-02，一個標籤帶有 `<script>`、一個 href 帶有 double quote，而一段 note 帶有 `</a>` 與 `'`。頁面有 8 個 anchor、沒有 script，而 hub 跳脫了每一個值 | `test_hub.js`，由 `node` 在暫存目錄裡的一份 hub 複本上執行 |
| Hub page 具備它所有的部分，只載入 Stylesheet | 2.8；4.1 | 2026-11-02，頁面只參照它的按鈕與 `./app.css`，而且不含 script | `test_hub.js`，由 `node` 在暫存目錄裡的一份 hub 複本上執行 |
| dead count 在 Health answer 裡，不在頁面上 | 2.7；2.8 | 2026-11-02，`/healthz` 對那唯一一筆 `file://` 給出 `dead` 1，而頁面沒有標示它 | `test_hub.js`，由 `node` 在暫存目錄裡的一份 hub 複本上執行 |
| hub 從它自己的目錄執行 | 3.5 | 2026-11-02，複本從它自己的目錄啟動並回答 | `test_hub.js`，由 `node` 在暫存目錄裡的一份 hub 複本上執行 |
| Hub server 不是只給某一個 hub 用 | 2.11；4.1 | 2026-11-02，同一份原始碼提供第二份 App config，有它自己的標題與它唯一的按鈕 | `test_hub.js`，由 `node` 在暫存目錄裡的一份 hub 複本上執行 |
| mounted app 在它的前綴之下回答 | 2.9；2.10 | 2026-11-02，掛在 `/ok` 的 app 回答了 `/ok/`，收到的 `mountedAt` 是 `/ok` | `test_hub.js`，由 `node` 在暫存目錄裡的一份 hub 複本上執行 |
| hub 在 app 看到前綴之前就去掉它 | 2.9 | 2026-11-02，`/ok/a/b?q=1` 以 `/a/b?q=1` 抵達 app | `test_hub.js`，由 `node` 在暫存目錄裡的一份 hub 複本上執行 |
| 少了結尾斜線的前綴抵達的是 mount，而不是它的上一層 | 2.9 Guards | 2026-11-02，hub 從 `/ok?q=1` 以 308 轉址到 `/ok/?q=1` | `test_hub.js`，由 `node` 在暫存目錄裡的一份 hub 複本上執行 |
| 缺席的 mount 不會弄壞 hub | 2.10；2.11 | 2026-11-02，指向沒有 `app.js` 的目錄的 mount 以 503 回答並指名它的 owner skill，之後另一個 mount 照常回答 | `test_hub.js`，由 `node` 在暫存目錄裡的一份 hub 複本上執行 |
| mounted app 的 throw 留在它的 mount 之內 | 2.4；2.11 | 2026-11-02，造成 throw 的 handler 得到 502 的回答，之後 `/healthz` 與另一個 mount 照常回答 | `test_hub.js`，由 `node` 在暫存目錄裡的一份 hub 複本上執行 |
| mounted app 被 reject 的 promise 留在它的 mount 之內 | 2.4；2.11 | 2026-11-02，交回被 reject 的 promise 的 handler 得到 502 的回答，之後 `/healthz` 照常回答 | `test_hub.js`，由 `node` 在暫存目錄裡的一份 hub 複本上執行 |
| mounted app 在回答之後的 throw 不會讓 process 停下 | 2.11 | 2026-11-02，一個 handler 回答之後，又在之後的 tick 上造成 throw。process 繼續執行，`/healthz` 照常回答 | `test_hub.js`，由 `node` 在暫存目錄裡的一份 hub 複本上執行 |
| mounted app 沒有交回的 rejection 不會讓 process 停下 | 2.11 | 2026-11-02，一個 handler 回答之後，留下一個它沒有交回、被 reject 的 promise。process 繼續執行，`/healthz` 照常回答 | `test_hub.js`，由 `node` 在暫存目錄裡的一份 hub 複本上執行 |
| mounted app 不發出任何絕對位址 | 2.10 | — | *not verified*：hub 無法讓 app 遵守這一項，也沒有人讀過任何 mounted app 的頁面來找它 |

**標為 not verified 的列**，是人或 agent 必須撰寫的檢查。
程式可以找出絕對位址。
讀取 mounted app 提供出去的頁面，找出以 `/` 開頭的 `src`、`href` 與 fetch 路徑。
hub 無法讓 app 遵守這條規則，所以本文件在這裡檢查它，而不是認定它是對的。

## 4.6 Defects

app 做了第 2 章說它不該做之操作的每一處。
每一處都寫出有人看到它的位置，以及它造成的問題：

目前沒有已知缺陷。
