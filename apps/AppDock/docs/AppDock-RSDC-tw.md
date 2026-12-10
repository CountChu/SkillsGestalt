# AppDock - RSDC

> [[RSDC-Standard]]  `2026-11-28`  `ff9f1b920853`
> [[data-types]]  `2026-11-26`  `8517344bb56a`
> [[RSDC-App-tmp]]  `2026-12-01`  `55812fdf8fa3`
> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-26`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-26`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> 技術用字：body、browser、button、byte、child process、digit、dock、fixture、Forge、header note、host、hub、JSON、kernel、mermaid、model、mount、overview page、port、prefix、query parameter、queue、registration、registry、stdin、stdout、subsection、tab、technical word、timeout。

- **App**: AppDock —— 一支執行許多 dock 的程式：每個 Forge 註冊它的 dock 與 app，每個 dock 提供它的按鈕與 app。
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

- **The user** —— 在一台電腦上有幾個 workspace、每個 workspace 各有自己 app 的人。
  user 每天好幾次從一頁按鈕打開這些 app。
- **Callers** —— 替 user 呼叫這個 app 的每一支程式或每一個頁面：使用者操作的頁面、AI agent，或一支 script。
- **The Forge** —— user 的一個 workspace，有自己的 app，它告訴這個 app 它有哪些 app、放在哪裡。

## 1.2 Core Vision

user 打開一頁按鈕，每個按鈕打開一個 app。
user 不必先啟動每個 app，也不必為每個 workspace 各留一個伺服器。
每個 workspace 把它的 app 告訴同一支程式，由那支程式提供全部的 app。
user 重新開機後，同樣的按鈕與同樣的 app 都還在，沒有任何 workspace 必須再告訴一次它的 app。

## 1.3 Current Pain Points

現在每個 workspace 都有自己的 hub：一份同一支啟動程式的複本，有自己的 app 清單與自己的 port。
這個 app 接手這些 hub 的工作：一支程式保存所有 workspace 的清單，並提供它們的 app。
這個 app 不啟動也不停止某個 app 的伺服器，也不安裝 app。

- **每個 workspace 都有自己的一份 hub。**
  hub 一改，user 就得改每一份複本，而這些複本會變得不一樣。
- **兩個 workspace 可能用同一個 port，或把兩個 app 放在同一個位址。**
  user 只有在頁面打開錯的 app、或打不開時，才會看到這件事。
- **app 清單在 hub 的一個檔案裡。**
  要加一個 app，user 必須改那個檔案，再重新啟動 hub。
- **user 今天不用的 workspace 也讓它的 hub 開著。**
  user 開著的伺服器比 user 需要的多。

## 1.4 System Goals

- **One program for all the workspaces** —— 一支程式提供一台電腦上所有 workspace 的按鈕頁與 app。
- **A conflict is refused, not hidden** —— 當兩個 workspace 要用同一個 port 或同一個位址時，後到的那個得到一個 refusal，其中指名這兩個 workspace，而且什麼都不改變。
- **Registered one time, open after each start** —— workspace 只告訴一次它的 app，這個 app 每次啟動後都會再打開它們。
- **One bad app does not stop the others** —— 當某個 app 打不開時，頁面與其他 app 繼續運作。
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
- **User** —— 1.1 的 user，也就是打開 overview page 與各個 dock 頁面的人。
- **Forge** —— 1.1 的 Forge：送出其 dock 與 app 之 registration 的 caller。
  它的名稱是其 registration 路由路徑的最後一段。
- **Control port** —— app 自己的 port，提供 overview page 與 registration 路由。
- **Dock** —— app 為一個或多個 Forge 打開的 port。
  它提供一頁按鈕（dock 的每個 app 一個按鈕），以及 dock 的各個已 mount 的 app。
- **Overview page** —— control port 的頁面。
  它有兩個 mode：mode Docks，每個 dock 一列；以及 mode All apps，含所有 dock 的按鈕。
- **Mode** —— overview page 顯示的資料：mode Docks 或 mode All apps。
  頁面的位址決定 mode，所以 user 再次打開這個位址時，mode 保持不變。
  本文件用 view 這個字指 C4 model 的一張圖，所以 overview page 有的是 mode，而不是 view。
- **Mount** —— dock 自己提供的、位於其 link 路徑之下的一個 dock 的 app。
  dock 從每個 request 去掉這個路徑前綴，再把 request 交給 mounted app 的 request handler。
- **Link** —— 沒有 app 目錄的一個 dock 的 app。
  它的按鈕打開它的位址，dock 不為它提供任何東西。
- **Conflict** —— 一筆符合形狀、但無法與其他 Forge 的 registration 一起提供的 registration。
- **Refusal** —— 一個帶錯誤狀態、清單 `problems` 或清單 `conflicts` 的回答，而且 registry 沒有任何改變。

## 2.2 Artifact Types

app 使用的每一種資料：它的定義、它的用途，以及它必須有的內容。
資料分三種：

- **external input**，來自 app 外部的來源，在每一次呼叫之後仍然存在。
- **record**，由 app 寫入，在寫入它的那次呼叫之後仍保留。
- **one-run data**，只存在於一次執行之中，可以來自任何來源。
  對 app 來說，一次執行就是一次呼叫。

**External input**

- **App config** —— app 目錄中的檔案 `app.config.json`。
  它給出標題、control port、registry 的位置，以及可以啟動 Python 的命令。
- **Mounted app** —— 一筆 registration 指名的 app 目錄，其中有匯出 `createApp(options)` 的檔案 `app.js`。
  app 在打開該 app 的 dock 時讀取它，而且不改變它。

**Record**

- **Registry** —— 所有 Forge 的 registration，存在 app config 的 `registry` 所給的檔案中。
  app 每次啟動時讀取它，並在每次接受一筆 registration 或一次移除後完整寫入它。
  它不在 git 中，因為它給出的是一台電腦上的目錄。

**One-run data**

- **The request** —— caller 在一次呼叫中送出的資料：一個 Forge 的名稱，若是 registration 則還有它的 dock 與 app。
  對一個 dock 而言，request 是對某頁或對某個 mounted app 的 request。
- **The decision** —— app 為一個 request 給出的新 registry 與 dock 計畫，或一個 refusal。
- **The outcome** —— app 對該次呼叫的回答：Forge 的各個 dock 以及每個 mount 的狀態、一個 refusal，或一頁。

## 2.3 System Context

使用 app 的人與程式，以及 app 連到的外部 system：`c4/workspace.dsl` 的 view `SystemContext`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["System Context View: AppDock"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>A person who opens the<br />overview page or a dock page<br />and chooses an app by its<br />button.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Forge</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A workspace that registers,<br />reads and removes its docks<br />and apps through the<br />registration API.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Mounted app</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>An app whose app.js AppDock<br />requires, and to which a dock<br />hands each request under the<br />path of its href.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that requires the<br />app.js of AppDock and serves<br />its control surface under a<br />path of its own.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff
    5("<div style='font-weight: bold'>AppDock</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Runs many docks in one<br />program: each Forge registers<br />its docks and apps over HTTP,<br />and each dock serves a page<br />of buttons and its mounted<br />apps.</div>")
    style 5 fill:#1168bd,stroke:#0b4884,color:#ffffff

    1-. "<div>Opens the overview page or a<br />dock page, and chooses an app</div><div style='font-size: 70%'></div>" .->5
    2-. "<div>Registers, reads and removes<br />its docks and apps</div><div style='font-size: 70%'>[HTTP, JSON]</div>" .->5
    4-. "<div>Requires app.js and calls<br />createApp</div><div style='font-size: 70%'>[Node.js require]</div>" .->5
    5-. "<div>Requires its app.js, calls<br />createApp and hands it each<br />request under its path</div><div style='font-size: 70%'>[Node.js require]</div>" .->3

  end
```

## 2.4 Dataflow

資料如何在 app 的活動之間移動。
本節寫出各個 stage，以及每個 stage 讀取與寫入的資料。
它也寫出每一份資料的寫入者，以及可以讀取它的 stage 與 role。
它也寫出資料所造成的順序。
一次呼叫依序有以下各 stage：

- **Relay** 在 control port 上取得一個 request、檢查它，並把 registration 或移除連同現有的 registration 交給 Decide。
- **Decide** 檢查 registration 的形狀、找出與其他 Forge 的每一個 conflict，並寫出 decision。
- **Apply** 寫入已接受之 decision 的 registry、打開與關閉計畫中的 dock，並準備每個 mount。
- **Serve** 回答 dock port 上的每一個 request：按鈕頁、dock 的健康狀態，或某個 mount。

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
| App config | external input | (user) | — | Relay, Apply |
| Mounted app | external input | (Forge) | — | Apply, Serve |
| request | one-run data | caller | — | Relay, Decide, Serve |
| Registry | record | Apply | decision | Relay, Apply |
| decision | one-run data | Decide | — | Relay, Apply |
| outcome | one-run data | Relay, Serve | — | caller, user |

app 外部的 role：caller 與 Forge 提供 request 並讀取 outcome。
user 讀取各頁，並可在 app 的兩次啟動之間修改 app config。
Forge 提供每個 mounted app 的目錄。

### Data Read/Write Rules

本節寫出表中的資料、表寫不出來的資訊。
對每一份資料，它說出這份資料適用在哪裡，以及寫入者是否整份寫入。
它也說出寫入者寫入之後資料是否保持不變，以及由哪個 stage 或 role 刪除它：

- **external input** 不以任何 stage 為寫入者，讀取它的每個 stage 都只讀不寫。
- **request 與 outcome** 只存在於該次呼叫之中。
  registry 保存已接受之 registration 的 dock 與 app，以及 app 接受它的時間。
  沒有其他項目保留它們，所以沒有項目刪除它們。
- **decision** 只在呼叫期間存在。
  Apply 完整使用它，或在它是 refusal 時不使用它。
- **registry** 由 Apply 完整寫入，先寫到暫存檔，再改名。
  所以寫入途中停止時，留下的是先前的 registry。
  Apply 在每次啟動時讀取它，並保留到下一個 decision。
  只有移除它的 Forge，才會把一筆 registration 從它移除。
  user 可以刪掉這個檔案，之後 app 啟動時就沒有任何 Forge。

### Order Imposed by the Data

- **Relay before Decide** —— Decide 讀取 Relay 交給它的 request，以及現有的 registration。
- **Decide before Apply** —— Apply 讀取 Decide 寫出的 decision。
- **Apply before Serve** —— Serve 只在 Apply 打開的 dock 上回答，並使用 Apply 準備好的 mount。
- 沒有任何 stage 讀取後面 stage 寫入的東西。

### Exception Paths

- **Ending with nothing written** —— Relay 的 guard 拒絕的 request 在 Relay 結束，registry 沒有任何改變。
  由 Decide 處理時，形狀有問題的 registration 得到狀態 400，有 conflict 的 registration 得到狀態 409。
  registry 與已打開的 dock 維持原狀。
  移除一個未註冊的 Forge 會得到狀態 404。
- **Stopping midway** —— 當另一支程式占用 dock 的 port 時，Apply 保留這筆 registration，並把該 dock 標為未打開。
  outcome 給出該 dock 的錯誤，其他 dock 照常打開。
  當某個 mount 無法準備好時，dock 不帶它而打開，對其路徑之下的 request 得到狀態 503。
  當某個 mounted app 在一個 request 期間失敗時，該 request 得到狀態 502，dock 繼續運作。
- **Re-entering midway** —— 每次啟動時，Apply 不需任何 request 就再打開 registry 的每一個 dock。
  未打開的 dock 會在下一個 decision 時再試一次。

## 2.5 Naming and Data Structures

app 如何為它寫出或讀取的資料命名，以及那些資料的結構。

- **The registration** —— 以 UTF-8 編碼的一個 JSON 物件，只有鍵 `docks` 與 `apps`。
- **The registry** —— 以 UTF-8 編碼的一個 JSON 物件，含 `version` 1 與 `forges`：從每個 Forge 的名稱對應到它的 registration 與 `registeredAt` 的對照。
- **The outcome** —— 以 UTF-8 編碼的一個 JSON 物件，`/api/` 之下每個路由的每個 outcome 都有欄位 `ok`。

Forge、dock 或 app 的名稱以字母或數字開頭。
它只含字母、數字、`_`、`.` 與 `-`，最多 64 個字元。
所以名稱不可能是一條路徑，路由中的 Forge 名稱也無法跳出該路由。

mount 的 link 的路徑，去掉查詢字串與最後的 `/`，就是該 mount 的前綴。
例如，link `/notes/?x=1` 給出前綴 `/notes`。

dock 的欄位：

| Field | Meaning |
|---|---|
| `title` | dock 頁面的標題 |
| `port` | dock 的 port，1 到 65535 的整數 |

app 的欄位：

| Field | Meaning |
|---|---|
| `dock` | 同一筆 registration 中某個 dock 的名稱 |
| `label` | 按鈕上的文字 |
| `href` | 按鈕打開的位址；若是 mount，則是以 `/` 開頭的路徑 |
| `appDir` | 某個 mounted app 目錄的絕對路徑；link 沒有 `appDir` |
| `note` | 按鈕上位址下方的選用文字 |

存放代碼標籤的欄位，以及每個欄位可以存放的所有代碼標籤：

| Field | Values |
|---|---|
| conflict 的 `kind` | `dock port`、`port shared`、`app in two docks`、`same mount path` |
| registry 的 `version` | `1` |

每個 conflict 也有 `message`：一句指名該 conflict 之 Forge、dock 與 app 的句子。
時間 `registeredAt` 為 UTC，採 ISO 8601，精確到秒。

## 2.6 Config Schemas

app 的設定檔必須有的欄位，以及欄位之間的限制。
app 只讀它自己的 `app.config.json`，不讀其他設定檔。
設定檔缺少某個欄位時，app 給出一則訊息，說這個欄位缺少。
app 不替這個欄位補上值。
當檔案不是 JSON 物件，或某欄位缺少或型別不正確時，app 不啟動。
此時它給出一則列出每個問題的訊息。

`app.config.json` 的欄位：

| Field | Meaning | Allowed values | What changing it costs |
|---|---|---|---|
| `title` | overview page 與 `/healthz` 的標題 | 文字 | 只改變人看到的名稱 |
| `port` | control port | 沒有任何 dock 使用的整數 | 每個 Forge 都必須把 registration 送到新的 port |
| `registry` | registry 的檔案，相對於 app 的目錄 | 一條路徑 | app 以新檔案中的 registration 啟動，或不帶任何 Forge 啟動 |
| `pythonCandidates` | 可以啟動 Python 的命令，依 app 嘗試的順序 | 一個或多個命令的清單 | 清單中沒有 Python 3 時，app 無法啟動 |
| `assembledAt` | app 組裝完成的日期，供 `/healthz` 使用 | 文字 | 只改變 `/healthz` 的值 |

## 2.7 Derivation Rules

app 如何得到它沒有直接看到的每一個值。

### The Python that runs the kernel

- app 使用 `pythonCandidates` 中第一個能啟動、且給出以 `Python 3.` 開頭之版本的命令。
- app 不得使用無法啟動的命令，也不得使用 Python 2。
- 當沒有任何命令給出 Python 3 時，app 不啟動，並給出一則列出這些命令的訊息。

### The control port

- 命令列有給 port 時，app 使用命令列的 port，否則使用 app config 的 `port`。

### The title and the port of a shared dock

- 兩個 Forge 可以註冊同一個 dock，用同一個 port。
  這時 dock 頁面顯示兩個 Forge 的按鈕。
- dock 的標題，是依 Forge 名稱排序後第一個 Forge 所給的標題。
  另一個 Forge 給的不同標題不算 conflict，dock 頁面也不顯示它。

### The prefix of a mount

- 前綴來自 app 的 `href` 的路徑，如 2.5 所述。
- 對不帶最後 `/` 之前綴的 request，得到狀態 308，轉到帶 `/` 的前綴，並保留其查詢字串。
  因此 mounted app 的相對位址會留在前綴之下。

## 2.8 Presentation Contract

本節說出 app 可以顯示的資料，以及可以看到它的人。
它也說出使用者必須能夠啟動哪些動作。
最後，它說出使用者看到的資料是否與 app 所做的操作一致。

**app 的輸出講清楚的事**

- **每個 dock 的狀態。**
  overview page 對已打開的 dock 顯示 `up`。
  對未打開的 dock，它顯示錯誤，例如它的 port 已被占用。
  若不這樣做，user 看不到按鈕，也不知道原因。
- **沒有打開的 mount。**
  overview page 顯示某個 dock 未 mount 成功的 mount 數量，以及每一個的前綴與錯誤。
  dock 頁面顯示這種 mount 的按鈕時，與其他按鈕一樣。
  所以 overview page 是唯一顯示原因的地方。
- **每個按鈕的位址與 Forge。**
  每個按鈕顯示它的標籤、它的位址、它的選用註記，以及註冊它的 Forge。
  位址或 port 不正確是最常見的問題，頁面不顯示位址時，user 找不出它。
- **一頁上所有 dock 的 app。**
  user 想要一次看到所有 dock 的 app，並從 overview page 打開每一個 app。
  在這個 mode 之前，user 要一次打開一個 dock 頁面，才找得到一個 app。
  mode All apps 為每個 dock 顯示一個部分，含它的標題、它的 port、它的狀態，以及它的 app 的按鈕。
  mount 的按鈕在其 dock 的 port 上打開該 mount。
  link 的按鈕打開該 link 的位址。
- **每個 app 的分頁。**
  user 從同一頁按鈕打開許多 app。
  在這次改動之前，按鈕在按鈕頁的分頁中打開它的 app。
  因此按鈕頁關閉了，user 要回到它，才能打開另一個 app。
  現在每個按鈕在另一個分頁中打開它的 app，按鈕頁保持開著。
  dock 的 link 與兩個 mode 的 link 留在該頁的分頁中，因為它們不打開 app。
- **每個 app 一個分頁。**
  user 再次選擇某個 app 的按鈕時，瀏覽器再次使用那個 app 的分頁。
  dock 頁面與 mode All apps 對同一個 app 使用同一個分頁。
  因此分頁的數目不會在每次選擇時增加。
  但瀏覽器會在那個分頁中再次打開該位址，因此 app 再次顯示它的第一頁。
  user 沒有選擇每次選擇都開新分頁，因為每個 app 一個分頁就夠了。
- **兩個 mode 的限制。**
  mode Docks 保持為預設，因為它在一個表格中顯示每個 dock 的狀態。
  mode Docks 不顯示任何 app。
  mode All apps 不顯示 dock 的名稱、Forge 清單，也不顯示 dock 的 app 數量。
  所以 user 要切換 mode，才看得到另一部分資料。
  mode 在位址中而不在 script 中，所以每次切換 mode 都是對 control port 多一個 request。
- **先前版本的 query parameter。**
  帶有先前版本之 query parameter `view` 的位址顯示 mode Docks，因為 app 只讀取 query parameter `mode`。
- **打不開 app 的按鈕。**
  在 mode All apps 中，未打開之 dock 的按鈕是灰色的，而且打不開。
  user 看得到這個 app，但在 dock 打開之前打不開它。
  未 mount 成功之 mount 的按鈕打開該 mount 的錯誤頁面，與 dock 頁面上一樣。
- **每個 conflict 的 Forge。**
  狀態 409 的 refusal 指名該 conflict 的每個 Forge、dock 與 app。
  若不這樣做，Forge 無從得知自己必須改哪一筆 registration。

**每一種呈現都要回答的問題**

1. *沒有結果時，使用者看到哪些資料？
   app 在哪裡顯示它沒有用到的項目數量？*
   沒有 Forge 時，兩個 mode 都顯示一行字，說明沒有註冊任何 Forge，以及 Forge 如何註冊。
   每個沒有 app 的 dock 都顯示它沒有 app，在 dock 頁面上與 mode All apps 中皆然。
   overview page 顯示 dock 的數量與 Forge 的數量。
   對每個 dock，它顯示未 mount 成功的 mount 數量。
2. *使用者能啟動哪些流程？
   使用者不能啟動的流程，原因是什麼？*
   user 必須能打開 overview page、從 port 打開一個 dock 頁面，並從按鈕打開一個 app。
   user 也可以切換 mode，並從 mode All apps 打開一個 app。
   user 無法從頁面註冊、修改或移除 Forge：只有 Forge 透過 registration 路由做這件事。
   這是刻意的設計，因為一筆 registration 會讓 app 從一個目錄載入程式碼。
3. *有人看到每一項擷取在使用者自己的環境中都正確運作了嗎？*
   app 不從其他地方取得資料。
   在這台電腦上，有人在瀏覽器中看到沒有 Forge 的 overview page，之後又看到有兩個測試 Forge 與四個 dock 的 overview page。
   此人也看到了一個 port 被占用的 dock、一個沒有 app 的 dock，以及一個沒有打開的 mount。
   在 app 位於另一個 port 的一份副本中，有人看到了有兩個測試 Forge 與四個 dock 的 mode All apps。
   mount 的按鈕打開了該 mount，而未打開之 dock 的按鈕沒有打開。

   在 app 的一份副本中，有人在 mode All apps 中選擇了按鈕 `Hello A` 兩次，然後在 dock 頁面上選擇它。
   瀏覽器為 `Hello A` 打開了一個分頁，並在每次選擇時再次使用它。
4. *如果有人也能從這個 app 以外的位置取得這些內容，app 會給出那個位址嗎？*
   有：每個 link 的按鈕打開該 link 的位址，而且每個按鈕都顯示那個位址。
5. *使用者把檢視範圍縮小之後，畫面上的數字與下一個動作的項目相符嗎？*
   沒有：user 無法在頁面上把清單縮小。
   mode All apps 顯示每個 dock 的每個 app。
6. *app 對一個動作的項目數量設了什麼上限？
   app 如何拒絕更大的數量，這個動作又是否可能在做完所有項目之前停止？*
   一筆 registration 包含一個 Forge 的 dock 與 app，本文在 1 MB 以內。
   更大的本文得到狀態 413，連線在回答之後關閉。
   一筆 registration 要嘛完整接受，要嘛完整拒絕。
   無法打開的 dock 或 mount 不會讓 registration 停下，如 2.4 的例外路徑所述。
7. *app 拒絕使用者的 request 之後，使用者必須做什麼動作？*
   Forge 讀取 `problems` 或 `conflicts`，修改自己的 registration 或另一個 Forge 的 registration，再送一次。
   對未打開的 dock，user 停掉占用該 port 的程式，或由 Forge 註冊另一個 port。
8. *在預設設定下，哪些人可以存取 app？
   存取範圍變大時，誰會知道？*
   app 只在 `127.0.0.1` 上接收 request，所以只有這台電腦上的人與程式。
   以不同的 host 啟動，會讓 overview page、`/healthz` 與每個 dock 對其他電腦開放。
   伺服器在啟動時寫出的幾行中會說明這一點，啟動它的人也知道。
   registration 路由不會因此開放：即使在這樣啟動之後，它們也只接受來自這台電腦的 request。

## 2.9 HTTP API

caller——頁面、AI agent、script——可以透過 HTTP 呼叫的每一條路由。
它也寫出每次呼叫執行 2.4 的哪些 stage。

caller 只透過這些路由、或 hub 所掛載的 handler 存取 app。
caller 不 import app 的其他模組，也不讀它內部的檔案。

在 control port 上：

- `GET /`、`GET /index.html`、`GET /app.css` —— 不執行任何 stage。
  - **Takes** —— 頁面可帶選用的 query parameter `mode`
  - **Answers** —— overview page 與它的樣式表。
    帶 `mode=apps` 時，頁面為 mode All apps。
    帶 `mode` 的其他任何值，或不帶 `mode` 時，頁面為 mode Docks。
    app 不讀取先前版本的 query parameter `view`，所以 `/?view=apps` 得到 mode Docks。
  - **Refuses** —— 其他每一個路徑，以狀態 404
- `GET /api/forges` —— 執行 Relay。
  - **Takes** —— 沒有資料
  - **Answers** —— `forges`（所有 Forge 的 registration）與 `docks`（每個 dock 與每個 mount 的狀態）
  - **Refuses** —— 透過 guard **Address** 與 **Origin**。
    不同的 method，以狀態 405
- `POST /api/forges/<forge>` —— 執行 Relay、Decide 與 Apply。
  - **Takes** —— 2.5 的 registration，以 `application/json` 送出
  - **Answers** —— 狀態 200 與 `docks`：Forge 的每個 dock 及其錯誤，以及該 Forge 每個 mount 的狀態
  - **Refuses** —— 透過下面的 guard：**Address**、**Forge name**、**Origin**、**Content type**、**Body**、**Shape** 與 **Conflicts**
- `DELETE /api/forges/<forge>` —— 執行 Relay、Decide 與 Apply。
  - **Takes** —— 沒有資料
  - **Answers** —— 狀態 200 與 `removed` `true`
  - **Refuses** —— 透過 guard **Address**、**Forge name** 與 **Origin**。
    未註冊的 Forge，以狀態 404
- `GET /api/forges/<forge>` —— 執行 Relay。
  - **Takes** —— 沒有資料
  - **Answers** —— 該 Forge 的 registration，以及它的 dock 的狀態
  - **Refuses** —— 透過 guard **Address**、**Forge name** 與 **Origin**。
    未註冊的 Forge，以狀態 404。
    Forge 路由上的其他 method，以狀態 405
- `GET /healthz` —— 不執行任何 stage。
  - **Takes** —— 沒有資料
  - **Answers** —— app 在啟動時找到的值
  - **Refuses** —— 不拒絕任何 request：回答不帶任何機密

在每個 dock port 上：

- `GET /`、`GET /index.html`、`GET /app.css` —— 執行 Serve。
  - **Takes** —— 沒有資料
  - **Answers** —— dock 頁面與它的樣式表
  - **Refuses** —— 不在任何前綴之下的其他每一個路徑，以狀態 404
- `<prefix>/` 及其之下的每一種 method —— 執行 Serve。
  - **Takes** —— mounted app 的 request
  - **Answers** —— mounted app 的回答；mounted app 收到的是去掉前綴的路徑
  - **Refuses** —— 未 mount 成功的 mount，以狀態 503 與錯誤。
    mounted app 失敗，以狀態 502。
    不帶最後 `/` 的路徑 `<prefix>`，以狀態 308，如 2.7 所述
- `GET /healthz` —— 執行 Serve。
  - **Takes** —— 沒有資料
  - **Answers** —— dock 的名稱、標題與 port、它的 Forge，以及每個 mount 的狀態
  - **Refuses** —— 不拒絕任何 request：回答不帶任何機密

**Guards**

- **Address** —— 接受來自這台電腦的 request：來自位址 `127.0.0.1`、`::1` 或 `::ffff:127.0.0.1`。
  以狀態 403 與問題 `the registration API takes requests only from this computer` 拒絕來自其他每一個位址的 request。
  這個 guard 也拒絕這台電腦送到自己網路位址的 request，因為那個 request 不是來自 `127.0.0.1`。
  它控制 `GET /api/forges`，以及 `/api/forges/` 之下每個路徑上的每個 method，並在其他每個 guard 之前執行。
- **Forge name** —— 接受 2.5 所述的名稱。
  以狀態 400 拒絕 `/api/forges/` 之下的其他路徑。
  它控制 Forge 的每一個路由。
- **Origin** —— 接受沒有 `Origin` 標頭的 request，或來源為 `http://127.0.0.1:<control port>` 或 `http://localhost:<control port>` 的 request。
  以狀態 403 拒絕其他每一個來源。
  它控制 `GET /api/forges` 與 Forge 的每一個路由。
- **Content type** —— 接受型別為 `application/json`（帶或不帶參數）的 `POST`。
  以狀態 403 拒絕其他每一種型別。
  它控制 `POST /api/forges/<forge>`。
- **Body** —— 接受 1 MB 以內、且是 JSON 的本文。
  以狀態 400 拒絕不是 JSON 的文字。
  以狀態 413、問題 `the body is larger than 1 MB` 與標頭 `connection: close` 拒絕更大的本文。
  app 在回答之前，把 16 MB 以內的本文讀到結尾，所以 caller 會得到回答。
  本文或它的 `Content-Length` 大於 16 MB 時，app 立即回答，caller 可能得不到回答。
  它控制 `POST /api/forges/<forge>`。
- **Shape** —— 接受具有 2.5 的欄位、沒有其他鍵、且有一個或多個 dock 的 registration。
  每個 dock 必須有標題，以及 1 到 65535 之間、不是 control port 的 port。
  每個 app 必須有同一筆 registration 中的 dock、一個標籤與一個位址。
  mount 必須有絕對路徑的 `appDir`，以及一個是路徑的位址，而且它的前綴不得是 `/`、`/index.html`、`/app.css` 或 `/healthz`。
  以狀態 400 與 `problems` 拒絕每一個問題；`problems` 是每個問題一句的清單。
  它控制 `POST /api/forges/<forge>`。
- **Conflicts** —— 以狀態 409 與 `conflicts`，拒絕與其他 Forge 的 registration 產生下列任一 conflict 的 registration：
  - `dock port` —— 一個 dock 名稱有兩個 port。
  - `port shared` —— 一個 port 給兩個 dock 名稱。
  - `app in two docks` —— 一個 `appDir` 在兩個 dock 中。
  - `same mount path` —— 一個 dock 的同一個前綴上有兩個 mount。

  取代同一個 Forge 先前 registration 的 registration，與那筆 registration 不算 conflict。
  它控制 `POST /api/forges/<forge>`。

## 2.10 Mountable Handler

一個 hub 如何提供這個 app：hub 啟動時，它 require `app.js`，並呼叫 `createApp(options)` 一次。

- `mountedAt` —— app 在其下接收 request 的路徑前綴。
  每一個 request 到達 handler 之前，hub 先從它去掉這個前綴。
- `port` —— control port，當它不是 app config 的 `port` 時。
  2.9 的 guard **Origin** 使用它。
- `host` —— dock 接收 request 的位址；缺少時為 `127.0.0.1`。
- `registry` —— 另一個 registry 檔案。
- `configPath` —— 另一個 `app.config.json`。

handler 讀取 `mountedAt` 只是為了把它寫進 log。
它依 hub 去掉前綴後剩下的路徑回答每一個 request。
guard **Address** 讀取 hub 所收到之連線的位址。
overview page 把每個 request 送到相對於自己的位址，所以頁面在任何前綴之下都能運作。

它給出 `(req, res)` handler，或一個給出那個 handler 的 promise。
那個 handler 像 app 自己的 server 一樣，提供 2.9 的路由，guard 也包括在內。
程式載入 `app.js` 時，app 的任何部分都不會啟動。
當 `createApp` 無法準備好時，它帶著錯誤停止，且不給出 handler。
這發生在 app config 違反 2.6、沒有任何 Python 3 啟動，或 registry 不正確時。
`createApp` 在給出 handler 之前就打開 registry 中的 dock，而 handler 有 `close()`，會關閉每個 dock。

## 2.11 Invariants

在每一個 stage、每一條路由都成立、沒有例外的規則：

- **refusal 不改變任何東西。**
  若被拒絕的 registration 改變了 registry 或某個 dock，Forge 會以為它先前的 registration 仍在使用，其實不是。
- **一筆 registration 只取代同一個 Forge 先前的 registration。**
  若它改變了另一個 Forge 的 registration，一個 workspace 就能移除另一個 workspace 的 app。
- **同一時間只做一次 registration 或移除。**
  若兩次同時進行，第二次會把 registry 寫在第一次之上，某個 Forge 的 registration 就會消失。
- **每次接受 decision 之後，registry 與已打開的 dock 一致。**
  若不一致，下次啟動時會打開 user 之前沒看過的 dock。
- **無法打開的一個 dock 或一個 mount，不會讓其他 dock 與 mount 停下。**
  若會，一個 workspace 的一個壞 app 就會關掉所有 workspace 的 app。

1.4 的目標，以及承載它們的規則：

| Goal | Carried by |
|---|---|
| One program for all the workspaces | 2.4 的 stage Apply 與 Serve，2.9 的 control port 路由與每個 dock 的路由 |
| A conflict is refused, not hidden | 2.9 的 Conflicts guard，上面的第一條規則 |
| Registered one time, open after each start | 2.2 Registry，2.4 Re-entering midway |
| One bad app does not stop the others | 2.4 Stopping midway，上面的最後一條規則 |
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

  subgraph diagram ["Container View: AppDock"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>A person who opens the<br />overview page or a dock page<br />and chooses an app by its<br />button.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Forge</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A workspace that registers,<br />reads and removes its docks<br />and apps through the<br />registration API.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Mounted app</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>An app whose app.js AppDock<br />requires, and to which a dock<br />hands each request under the<br />path of its href.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that requires the<br />app.js of AppDock and serves<br />its control surface under a<br />path of its own.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 5 ["AppDock"]
      style 5 fill:#ffffff,stroke:#0b4884,color:#0b4884

      10("<div style='font-weight: bold'>Python scripts</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python 3]</div><div style='font-size: 80%; margin-top:10px'>The registry kernel that the<br />server starts for each<br />request that reads or changes<br />the registry.</div>")
      style 10 fill:#438dd5,stroke:#2e6295,color:#ffffff
      12[("<div style='font-weight: bold'>App config</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The title, the control port,<br />the path of the registry and<br />the Python commands.</div>")]
      style 12 fill:#438dd5,stroke:#2e6295,color:#ffffff
      13[("<div style='font-weight: bold'>Registry</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The registrations of the<br />Forges, which the server<br />writes after each change and<br />reads at each start.</div>")]
      style 13 fill:#438dd5,stroke:#2e6295,color:#ffffff
      6("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML in a browser]</div><div style='font-size: 80%; margin-top:10px'>The overview page and the<br />dock pages in the browser,<br />with their style sheet.</div>")
      style 6 fill:#438dd5,stroke:#2e6295,color:#ffffff
      7("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>The process that serves the<br />control port and each dock<br />port, and mounts the apps.</div>")
      style 7 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    1-. "<div>Opens the overview page or a<br />dock page, and chooses an app</div><div style='font-size: 70%'></div>" .->6
    6-. "<div>Asks for a page, the style<br />sheet and a mounted app</div><div style='font-size: 70%'>[HTTP]</div>" .->7
    2-. "<div>Registers, reads and removes<br />its docks and apps</div><div style='font-size: 70%'>[HTTP, JSON]</div>" .->7
    4-. "<div>Requires app.js and calls<br />createApp</div><div style='font-size: 70%'>[Node.js require]</div>" .->7
    7-. "<div>Reads the title, the control<br />port, the registry path and<br />the Python commands</div><div style='font-size: 70%'>[File read]</div>" .->12
    7-. "<div>Sends a register, remove or<br />plan request and gets the<br />answer</div><div style='font-size: 70%'>[Process, JSON on stdin and stdout]</div>" .->10
    7-. "<div>Reads the registrations at<br />the start, and writes them<br />after each change</div><div style='font-size: 70%'>[File read and write]</div>" .->13
    7-. "<div>Requires its app.js, calls<br />createApp and hands it each<br />request under its path</div><div style='font-size: 70%'>[Node.js require]</div>" .->3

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

  subgraph diagram ["Component View: AppDock - Node server"]
    style diagram fill:#ffffff,stroke:#ffffff

    2("<div style='font-weight: bold'>Forge</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A workspace that registers,<br />reads and removes its docks<br />and apps through the<br />registration API.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Mounted app</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>An app whose app.js AppDock<br />requires, and to which a dock<br />hands each request under the<br />path of its href.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that requires the<br />app.js of AppDock and serves<br />its control surface under a<br />path of its own.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 5 ["AppDock"]
      style 5 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 7 ["Node server"]
        style 7 fill:#ffffff,stroke:#2e6295,color:#2e6295

        8("<div style='font-weight: bold'>Server</div><div style='font-size: 70%; margin-top: 0px'>[Component: JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Reads the command line, makes<br />the control surface and<br />listens on the control port.</div>")
        style 8 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
        9("<div style='font-weight: bold'>App</div><div style='font-size: 70%; margin-top: 0px'>[Component: JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Serves the overview page and<br />the registration API, writes<br />the registry, and opens the<br />dock ports with their mounts.</div>")
        style 9 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      10("<div style='font-weight: bold'>Python scripts</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python 3]</div><div style='font-size: 80%; margin-top:10px'>The registry kernel that the<br />server starts for each<br />request that reads or changes<br />the registry.</div>")
      style 10 fill:#438dd5,stroke:#2e6295,color:#ffffff
      12[("<div style='font-weight: bold'>App config</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The title, the control port,<br />the path of the registry and<br />the Python commands.</div>")]
      style 12 fill:#438dd5,stroke:#2e6295,color:#ffffff
      13[("<div style='font-weight: bold'>Registry</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The registrations of the<br />Forges, which the server<br />writes after each change and<br />reads at each start.</div>")]
      style 13 fill:#438dd5,stroke:#2e6295,color:#ffffff
      6("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML in a browser]</div><div style='font-size: 80%; margin-top:10px'>The overview page and the<br />dock pages in the browser,<br />with their style sheet.</div>")
      style 6 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    6-. "<div>Asks for a page, the style<br />sheet and a mounted app</div><div style='font-size: 70%'>[HTTP]</div>" .->9
    2-. "<div>Registers, reads and removes<br />its docks and apps</div><div style='font-size: 70%'>[HTTP, JSON]</div>" .->9
    4-. "<div>Requires app.js and calls<br />createApp</div><div style='font-size: 70%'>[Node.js require]</div>" .->9
    8-. "<div>Calls createApp and listens<br />with its handler</div><div style='font-size: 70%'>[Node.js require]</div>" .->9
    9-. "<div>Reads the title, the control<br />port, the registry path and<br />the Python commands</div><div style='font-size: 70%'>[File read]</div>" .->12
    9-. "<div>Sends a register, remove or<br />plan request and gets the<br />answer</div><div style='font-size: 70%'>[Process, JSON on stdin and stdout]</div>" .->10
    9-. "<div>Reads the registrations at<br />the start, and writes them<br />after each change</div><div style='font-size: 70%'>[File read and write]</div>" .->13
    9-. "<div>Requires its app.js, calls<br />createApp and hands it each<br />request under its path</div><div style='font-size: 70%'>[Node.js require]</div>" .->3

  end
```

### Python scripts

view `Components-scripts`。

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: AppDock - Python scripts"]
    style diagram fill:#ffffff,stroke:#ffffff

    subgraph 5 ["AppDock"]
      style 5 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 10 ["Python scripts"]
        style 10 fill:#ffffff,stroke:#2e6295,color:#2e6295

        11("<div style='font-weight: bold'>Registry kernel</div><div style='font-size: 70%; margin-top: 0px'>[Component: Python]</div><div style='font-size: 80%; margin-top:10px'>Checks the shape of a<br />registration, finds the<br />conflicts and gives the plan<br />of the docks.</div>")
        style 11 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      7("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>The process that serves the<br />control port and each dock<br />port, and mounts the apps.</div>")
      style 7 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    7-. "<div>Sends a register, remove or<br />plan request and gets the<br />answer</div><div style='font-size: 70%'>[Process, JSON on stdin and stdout]</div>" .->11

  end
```

## 3.3 Core Component Responsibilities

每個 component 一條，寫出它的檔案、它執行 2.4 的哪些 stage、它唯一的工作與它的邊界。
跨越邊界的一次修改，就是對兩個 component 的修改。
2.4 的每一個 stage 都由其中一個 component 執行。
若沒有任何 component 執行某個 stage，就沒有人為那項活動寫程式碼。

- **Server**，檔案 `server.js` —— 不做 2.4 的任何 stage，在 3.2 的 view `Components-node` 中。
  它的唯一任務：從命令列讀取 `--port` 與 `--host`，取得 App 的 handler，並在 control port 上 listen。
  它的邊界：它自己不提供任何路由，也不打開任何 dock。
  在這裡加的路由，是 hub 不會提供的路由。
- **App**，檔案 `app.js` —— 做 2.4 的 Relay、Apply 與 Serve，在 3.2 的 view `Components-node` 中。
  它的唯一任務：讀取 app config，並選出每個 request 的路由。
  它執行 guard Address、Forge name、Origin、Content type 與 Body。
  它也啟動 Registry kernel、寫入 registry、打開與關閉 dock，並把 mount 的每個 request 交給其 mounted app。
  它的邊界：它不對 registration 的形狀或 conflict 做任何決定。
  寫在這裡的 registration 規則，是 kernel 與它的單元測試看不到的規則。
- **Registry kernel**，檔案 `scripts/registry.py` —— 做 2.4 的 Decide，在 3.2 的 view `Components-scripts` 中。
  它的唯一任務：執行 guard Shape 與 Conflicts，並給出新的 registry 與 dock 計畫。
  它的邊界：它只讀 stdin、只寫 stdout。
  它不打開任何檔案、port 或 app 目錄：它檢查 `appDir` 是絕對路徑，而不檢查該目錄是否存在。

component 之間如何互動：Server 把 control port 的每個 request 交給 App 的 handler。
App 把一個 JSON request（含 registry 與 control port）送到 child process Registry kernel 的 stdin。
它從其 stdout 讀取一個 JSON decision。
接著 App 寫入該 decision 的 registry，並打開其計畫中的 dock。

**Node serves and spawns, and Python decides。**

伺服器選出路由，並檢查 caller 的位址與 Forge 的名稱。
它也檢查來源、本文的型別與大小，並解析 JSON。
它把 registration 原封不動送給 kernel。
kernel 對 registration 的形狀、每個 conflict，以及計畫中的 dock 與前綴做每一個決定。
伺服器只寫入 kernel 給的 registry，並打開計畫中的 dock。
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
| 打開 overview page | — |
| 打開一個 dock 頁面 | — |
| 從按鈕打開一個 app | `Dynamic-app-mount` |

overview page 與 dock 頁面由伺服器保存的資料產生，不呼叫其他 container。
link 的按鈕打開另一個位址，app 不為它做任何操作。

### Server

1. `main` 呼叫 `parseArgs`，再以命令列的 port 與 host 呼叫 `createApp`。
2. 當 `createApp` 帶錯誤停止時，`main` 寫出錯誤，process 以代碼 2 結束。
3. `main` 在 control port 上 listen，並寫出 Python、registry、每個 dock 及其狀態，以及 control port。
   當 port 已被占用時，process 以代碼 3 結束。
4. `listen` 之後，mounted app 未被攔截的錯誤會寫進 log，伺服器繼續運作。
5. `SIGINT` 與 `SIGTERM` 呼叫 handler 的 `close`，它關閉每個 dock，然後伺服器停止。

### App

1. `createApp` 呼叫 `readAppConfig`，再呼叫 `findPython`，再呼叫 `readRegistry`。
2. 它以動作 `plan` 呼叫 `kernelSync`，再由 `Docks.apply` 打開計畫中的每個 dock。
3. 對每個 request，handler 先依路徑、再依 method 選出路由。
   對 `/`，它讀取 query parameter `mode`，再由 `renderOverview` 產生 mode Docks 或 mode All apps。
   `renderAllApps` 為每個 dock 產生一個區段，`appAddress` 給出每個按鈕的位址。
   在 dock 頁面上與 mode All apps 中，`appTarget` 給出每個按鈕的分頁名稱。
   它不給錯誤 dock 的按鈕任何位址。
4. 對 `/api/forges` 與它之下的每個路徑，`fromThisComputer` 先以 `LOCAL` 的位址執行 guard Address。
   對 `GET /api/forges` 與 Forge 的每個路由，`refuseForeign` 執行 guard Origin 與 Content type。
   對 `POST`，`readBody` 把本文保留到 `BODY_LIMIT`，即 1 MB。
   超過 `BODY_LIMIT` 之後，它丟棄資料，並把本文讀到結尾，最多到 `DRAIN_LIMIT`，即 16 MB。
   本文或它的 `Content-Length` 大於 `DRAIN_LIMIT` 時，它立即停止。
   接著 `sendTooLarge` 以 `connection: close` 回答 413。
5. `serial` 把每次 registration 與每次移除放進同一個 queue。
   `change` 以動作 `register` 或 `remove` 呼叫 `kernel`，遇到 refusal 時不做任何改變就回傳。
6. 對已接受的 decision，`writeRegistry` 寫入暫存檔並改名，接著 `Docks.apply` 讓已打開的 dock 與計畫一致。
7. `Docks.apply` 關閉不在計畫中、或 port 不同的每個 dock。
   接著，對計畫中的每個 dock，它為每個有 `appDir` 的 app 呼叫 `prepareMount`。
8. `prepareMount` require `app.js`，對每個目錄與前綴呼叫該 mounted app 的 `createApp` 一次，並保留 handler。
   失敗會成為該 mount 的錯誤，dock 繼續運作。
9. `listen` 打開 dock 的 port，port 已被占用就成為該 dock 的錯誤。
   有錯誤的 dock 會在下一次 `Docks.apply` 時再試一次。
   每個 mount 的 handler 會一直保留到 app 停止。
   所以 mounted app 的程式碼改了之後，要到下次啟動才生效。
10. 在 dock port 上，`handlerFor` 呼叫 `matchMount`，它先嘗試最長的前綴。
    接著 `delegate` 去掉前綴，並呼叫該 mount 的 handler。
    否則它回答 dock 頁面、樣式表或 `/healthz`。

### Registry kernel

1. `main` 把 stdin 讀成 JSON，並呼叫 `handle`。
2. `handle` 呼叫 `check_registry`，再執行動作：`plan`、`remove` 或 `register`。
3. 對 `register`，`check_payload` 給出每個形狀問題，接著 `find_conflicts` 把新的 registry 與其他 Forge 的 registration 比對。
4. `plan` 給出每個 dock 一次，含依名稱排序的 Forge，以及由 `mount_prefix` 得出的每個 mount 的前綴。
5. `main` 把 decision 寫到 stdout。

## 3.5 Directory Structure

app 的檔案在檔案系統中的位置，以及把它們分層的規則。
根目錄的檔案啟動並提供 app。
`public/` 是各頁載入的樣式表。
`scripts/` 是 kernel，`tests/` 是單元測試，`docs/` 是文件。
各頁的標記在 `app.js` 中，不在 `public/` 中。

- `server.js` —— Server
- `app.js` —— App
- `app.config.json` —— 2.6 的 app config
- `public/app.css` —— overview page 與各個 dock 頁面的樣式表
- `scripts/registry.py` —— Registry kernel
- `tests/test_registry.py` —— Registry kernel 的單元測試
- `tests/app.test.js` —— Server 與 App 的單元測試，使用空閒的 port 與暫存的 registry
- `tests/fixtures/hello-a/app.js`、`tests/fixtures/hello-b/app.js`、`tests/fixtures/hello-c/app.js` —— 供單元測試使用的三個 mounted app
- `registry.local.json` —— 2.2 的 registry，不在 git 中
- `.gitignore` —— 讓 registry 與它的暫存檔不進 git
- `start.cmd` —— 在 Windows 上啟動 app
- `README.txt` —— 如何啟動 app、Forge 如何註冊，以及如何執行單元測試
- `docs/` —— 本文件、它的 twin、wireframe、request 的紀錄與 C4 model

**什麼可以搬動，搬動的代價是什麼。**
把其中一個檔案移出去會讓 app 壞掉，因為 App 從自己的目錄找它的檔案。
移動某個 mounted app 需要它的 Forge 送出新的 registration，因為 registry 給的是絕對目錄。
你可以把整個目錄複製到別處，不經修改就在那裡執行。
這是因為 app 只讀 2.6 的 `app.config.json`。
它以自己的目錄為基準算出每一個路徑。

## 3.6 Presentation Form

本節寫出 2.8 裡的每一條「使用者必須能夠……」，以及提供它的 component。
它也寫出它呈現給人的形式（控制項、頁面或捷徑），以及有幾個。
它也寫出使用者用來認得它的名稱。

| Capability | Component | Form | Name the user sees |
|---|---|---|---|
| 打開 overview page | App | 一頁，有兩個 mode：一個表格，或每個 dock 一個區段 | app config 的標題 |
| 切換 mode | App | dock 數量下方的一行，含兩個 link，目前的 mode 以粗體顯示且不是 link | `Docks` 與 `All apps` |
| 打開一個 dock 頁面 | App | 每個 dock 一個 link，在 mode Docks 的 Port 欄，以及 mode All apps 中每個 dock 的標題下方 | dock 的 port |
| 從按鈕打開一個 app | App | dock 頁面上，dock 的每個 app 一個按鈕；mode All apps 中，每個 dock 的每個 app 一個按鈕；每個 app 在它自己的一個分頁中打開 | app 的標籤 |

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
- **overview page 中 dock 的 link 是絕對位址，含 dock 的 host 與 port。**
  dock 是另一個 port，所以任何相對位址都打不開它。
  基於同樣的原因，mode All apps 中 mount 的按鈕是絕對位址，含其 dock 的 host 與 port。
  link 的按鈕保留該 link 的位址。
- **app 的每個按鈕的 `target` 是那個 app 的名稱，而不是 `_blank`。**
  對 mount，名稱是 `app`、其 dock 的 port 與它的路徑，例如 `app 9101/hello-a/`。
  對 link，名稱是 `app` 與該 link 的位址。
  dock 頁面與 mode All apps 必須為同一個 app 產生同一個名稱。
  否則兩個頁面會為同一個 app 打開兩個分頁。
  未打開之 dock 的按鈕、dock 的 link 與 mode 的 link 都沒有 `target`。
- **overview page 的位址決定 mode，而且頁面沒有 script。**
  由一個 link 切換 mode，所以頁面仍然只是 markup 與一個樣式表。
- **registration 的每一條規則只在 kernel 中。**
  若伺服器檢查 registration 的某個欄位，這兩處檢查會變得不一樣。
  而且 kernel 的單元測試看不到伺服器的規則。
- **程式碼與 app config 中都沒有任何 Forge、dock 或 port。**
  app 只從 registration 得知它們。
  若程式碼中有一個，Forge 就無法不改 app 而改變它。

## 4.2 Implementation Guidelines and Tools

- Node 22 或之後的版本，Python 3.10 或之後的版本。
- **Node 與 Python 只用標準函式庫。**
  不 `npm install`、不 `pip install`、不用 CDN，也不用頁面打開時才下載的字型。
  app 必須能在一台沒有安裝任何套件的電腦上執行。
- 伺服器使用 `'use strict'` 與 CommonJS 模組，並以 `require` 載入每個 mounted app。
- 每個 request、每個 decision 與 registry 都是 UTF-8 編碼的 JSON。
  kernel 把每個字元寫成字元本身，而不寫成跳脫序列。

## 4.3 Safety and Robustness

- **命令列上不放任何機密。**
  其他每一個行程都能讀到行程清單，所以密碼只經由 `stdin` 送到 Python。
- **2.9 的 guard 在 Python kernel 內部再強制執行一次。**
  否則只要有一條路由沒有做檢查，server 就會把 request 送往它後方的網路。
- **每一個抵達頁面的值都要經過跳脫，兩種引號都包括在內。**
  否則來自 request 或檔案的值，會在頁面上被當成 markup 執行。
- **一筆 registration 會載入程式碼，所以 registration 路由只接受來自這台電腦的 request。**
  以不同的 host 啟動，會讓 control port 對其他電腦開放。
  其他電腦上的程式不送 `Origin`，所以 guard Origin 擋不住它。
  沒有 guard Address 時，那個程式就能讓 app 從它選的目錄載入程式碼。
- **一筆 registration 會載入程式碼，所以 Forge 的路由只接受 JSON，且只接受 control port 的來源。**
  瀏覽器中的網頁可以把表單送到本機的 port。
  但它不能在未經該 port 同意的情況下，把 `application/json` 送到不同的來源。
  沒有 guard Origin 與 Content type 時，網頁就能讓 app 從它選的目錄載入程式碼。
- **一次只處理一筆 registration。**
  App 的 queue 讓兩個 Forge 不會同時寫入 registry。
- **registry 先寫到暫存檔，再改名。**
  若不這樣做，寫入途中停止會留下不是 JSON 的 registry，下次啟動就會停止。

## 4.4 Platform Traps

app 沒有任何這類問題。

## 4.5 Verification Obligations

本文件寫出的每一條規則、人如何證明這條規則正確，以及由誰證明。
3.3 的每一個 component 都至少在一列中。
這是必要的，因為沒有任何一列證明的 component，沒有人能證明它正確運作。
要證明一條規則正確，人必須看到 app 做出這條規則所說的操作。
只讀過必須做出這個操作的程式碼是不夠的。

| Claim | Rule | Proven by | Performed by |
|---|---|---|---|
| Registry kernel 讓兩個 Forge 以同一個 port 共用一個 dock，並保留第一個 Forge 的標題 | 2.7, 2.9 Conflicts | `tests/test_registry.py` 中的 `RegisterTest.test_two_forges_share_a_dock` | 單元測試 |
| 一筆 registration 只取代其 Forge 先前的 registration，一次移除只移除其 Forge | 2.11 | `RegisterTest.test_a_new_registration_replaces_the_old_one` 與 `RegisterTest.test_remove` | 單元測試 |
| Registry kernel 以 409 拒絕四種 conflict 中的每一種，且 conflict 不改變任何東西 | 2.9 Conflicts, 2.11 | `tests/test_registry.py` 中的 `ConflictTest`：五個測試 | 單元測試 |
| Registry kernel 以 400 拒絕每個形狀問題，每個問題一句 | 2.9 Shape, 2.5 | `tests/test_registry.py` 中的 `ShapeTest`：六個測試 | 單元測試 |
| Registry kernel 只讀 stdin、只寫 stdout，並拒絕不是 JSON 的文字 | 3.3, 2.5 | `ProcessTest.test_round_trip` 與 `ProcessTest.test_not_json` | 單元測試 |
| App 打開兩個 Forge 的 dock，每個 mount 以去掉前綴的路徑回答，不帶最後 `/` 的前綴得到 308 | 2.9, 2.7, 2.4 | `tests/app.test.js` 中的 `two Forges register two docks, and each mount answers`；在這台電腦上，dock 的 port 上的 `GET /hello-a/x` 由 mounted app 以路徑 `/x` 回答 | 單元測試；HTTP request |
| App 以 409 回答 conflict、指名 Forge，且不改變 registry 或任何 dock | 2.9 Conflicts, 2.11 | `tests/app.test.js` 中的 `a conflict answers 409, names it, and changes nothing` | 單元測試 |
| Server 與 App 在啟動後再打開 registry 的每個 dock | 2.4 Re-entering midway, 1.4 | `tests/app.test.js` 中的 `a restart opens each dock of the registry again` | 單元測試 |
| 一次移除會關閉沒有 app 剩下的 dock，第二次移除得到 404 | 2.9, 2.4 | `tests/app.test.js` 中的 `DELETE closes a dock that has no app left` | 單元測試 |
| port 被占用的 dock 會被註冊、標為未打開，並顯示在 overview page 上 | 2.4 Stopping midway, 2.8 | `tests/app.test.js` 中的 `a dock whose port is taken is registered and marked as not open`；瀏覽器中的 overview page 在該 dock 的列中顯示了它的錯誤 | 單元測試；在瀏覽器中使用頁面的人 |
| App 拒絕不同的型別、不同的來源、不是 JSON 的文字與不是名稱的名稱，且不寫入 registry | 2.9 Content type, Origin, Body, Forge name | `tests/app.test.js` 中的 `a registration is taken only as JSON from this machine` | 單元測試 |
| 沒有 `app.js` 的 mount 不會被 mount，它的路徑得到 503，dock 頁面繼續回答 | 2.4 Stopping midway, 2.8 | `tests/app.test.js` 中的 `an app with no app.js is not mounted, and the dock still answers`；瀏覽器中的 overview page 顯示了未 mount 成功的 mount，以及它的前綴與錯誤 | 單元測試；在瀏覽器中使用頁面的人 |
| 程式 require `app.js` 時 Server 不啟動任何東西，且 `createApp` 在未綁定 port 時回答 | 2.10, 4.1 | `createApp()` 在未綁定 port 時回答了 `/healthz` | HTTP request |
| overview page 顯示每個 dock 的狀態、未 mount 成功的 mount，以及沒有 Forge 時的那一行 | 2.8 | 瀏覽器中 1280 by 720 的 overview page，有兩個測試 Forge：綠色的 `up`、紅色的 `port 9103 is in use by a different program`、帶前綴與錯誤的 `1 app(s) not mounted`；沒有 Forge 時為 `No Forge is registered.` | 在瀏覽器中使用頁面的人 |
| dock 頁面的每個按鈕顯示它的標籤、位址、選用註記與 Forge，沒有 app 的 dock 顯示它的那一行 | 2.8 | 瀏覽器中 1280 by 720 的 dock 頁面：按鈕 `Hello A` 顯示 `/hello-a/`、`the first fixture` 與 `ProbeA`；空的 dock 顯示 `No app is in this dock.` | 在瀏覽器中使用頁面的人 |
| overview page 有兩個 mode：mode Docks 是預設，也是未知值與 `/?view=apps` 的 mode；mode All apps 顯示每個 dock 的每個 app | 2.8, 2.9 | `tests/app.test.js` 中的 `the overview page has two modes, and the mode apps shows each app of each dock`；在 app 的一份副本中，於 1280 by 720 的瀏覽器裡，有兩個測試 Forge：link `All apps` 打開了 `./?mode=apps`，按鈕 `Hello A` 在其 dock 的 port 上打開了該 mount，link `Docks` 打開了表格，`/?view=apps` 得到表格 | 單元測試；在瀏覽器中使用頁面的人 |
| 在 mode All apps 中，未打開之 dock 的按鈕不帶 link | 2.8 | `tests/app.test.js` 中的 `in the mode apps, the buttons of a dock that is not open do not link`；在 app 的一份副本中，於瀏覽器裡，port 被占用之 dock 的按鈕 `Hello B` 是灰色的、沒有位址，也沒有打開任何東西 | 單元測試；在瀏覽器中使用頁面的人 |
| app 的每個按鈕在它自己的一個分頁中打開它的 app，dock 頁面與 mode All apps 對同一個 app 使用同一個分頁，其他 link 留在該頁的分頁中 | 2.8, 4.1 | `tests/app.test.js` 中的 `an app button opens its app in a tab named for the app, the same on the dock page and in the mode apps`；在 app 的一份副本中，於 1280 by 720 的瀏覽器裡，有兩個測試 Forge：在 mode All apps 中選擇 `Hello A` 兩次、在 dock 頁面上選擇一次，`Hello A` 只有一個分頁 | 單元測試；在瀏覽器中使用頁面的人 |
| App 以狀態 413 與它的問題回答大於 1 MB 的本文，且不寫入 registry | 2.9 Body | `tests/app.test.js` 中的 `a body over 1 MB gets the answer 413, and nothing is registered`；在這台電腦上，1048673 位元組的本文得到狀態 413 與 `the body is larger than 1 MB` | 單元測試；HTTP request |
| App 以 403 拒絕來自不同位址、對 registration 路由的每個 method，overview 路由保持開放 | 2.9 Address, 2.8, 4.3 | `tests/app.test.js` 中的 `the registration API takes requests only from this computer`；在這台電腦上，以 host `0.0.0.0` 啟動時，從這台電腦的網路位址存取 `/api/forges` 得到 403，`/` 得到 200 | 單元測試；HTTP request |
| App 拒絕帶不同來源的 `GET /api/forges` | 2.9 Origin | `tests/app.test.js` 中的 `GET /api/forges checks the Origin`；在這台電腦上，來源 `https://evil.example` 得到 403，沒有來源時得到 200 | 單元測試；HTTP request |
| 在 request 期間失敗的 mounted app 得到 502，dock 繼續運作 | 2.4 Stopping midway | — | *not verified*：沒有任何 fixture 會在 request 期間失敗 |
| `app.config.json` 缺少欄位時得到訊息，app 不啟動 | 2.6 | — | *not verified*：`readAppConfig` 會指名每個問題，但沒有單元測試以有問題的檔案呼叫它 |

**標為 not verified 的列**，是人或 agent 必須撰寫的檢查。
fixture 可以在它的 handler 中帶錯誤停止。
接著單元測試可以檢查狀態 502，再檢查同一個 dock 另一個 mount 的狀態 200。
單元測試可以用沒有 `port` 的檔案呼叫 `readAppConfig`，預期得到問題 `port is missing`。

## 4.6 Defects

app 做了第 2 章說它不該做之操作的每一處。
每一處都寫出有人看到它的位置，以及它造成的問題。

app 沒有任何這類問題。
