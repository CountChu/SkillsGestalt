# DodoCtl — RSDC

DodoCtl 的設計正本；DodoCtl 是一個 workspace 的 dodo 任務的控制介面。
每個 workspace 以它的設定給的名稱（2.2）組裝自己的一份：InvestForge 的 InvForgeCtl、InvestTrade 的 InvTradeCtl、InvestFeed 的 InvFeedCtl。
DodoCtl 起源於 InvCtl，也就是 InvestForge 的控制介面。
任何與本文件不符的實作，要改的都是實作。

本文件由一份手寫的 `RSDC.md` 成長而來；它原本放在 app 自己的目錄中，只有 Requirements 與 Specification。
其內容保留於下；1.4、2.3 以後、第 3 與第 4 部分則由原始碼推導而得，兩者不一致之處，以原始碼作為 app *實際*的樣子。

---

# 1 Requirements

## 1.1 The problem

`dodo.py` 與 `task.py` 承載這個 workspace 的自動化——爬取、報告、儀表板上傳、訊號產生。
要跑其中一個，得有終端機、正確的虛擬環境、正確的工作目錄，還得記得任務的名稱。
要看它跑得如何，得盯著 scrollback；而回應一個停下來等按鍵的任務，得再把那個終端機找回來。

缺的不是跑任務的方法，而是一種方法：看得到有哪些任務、
不必組命令列就能啟動一個，並在它執行時讀它的輸出。

## 1.2 Who has it

在一台機器上運作這個 workspace 的分析者。
server 綁定一個本機埠，它啟動的每個任務都以該使用者的身分、用該使用者的檔案系統執行。
沒有第二個使用者，而這個 app 沒有任何一部分可以安全地暴露到它所在的機器之外。

## 1.3 What this replaces

一個終端機、`source .venv/bin/activate`、`cd apps/Inv`，以及憑記憶打出的 `doit <task>`——連同每個長時間任務各開一個終端機的習慣。

## 1.4 Done

- UI 以一棵樹顯示一個 dodo 檔的任務，最上層依設定指名它們的順序排列。
- 任務的相依與 actions 是它的子節點。
  包含在另一個任務裡的任務——一個相依，或某個 action 以呼叫 `doit` 啟動的任務——會再展開成它自己的子節點，即使它位在另一個 dodo 檔裡。
- 每個任務、每個 action 都顯示一個狀態：idle、Running、**Pass** 或 **Fail**。
  一次執行進行中時，它底下的每個任務與 action 在執行到它時顯示為執行中，做完時顯示為成功或失敗。
- 啟動一個任務只需點一下，單獨啟動它的任何一個 action 也是——除了就是該任務全部內容的 action，任務自己的那一下就已經啟動它。
  輸出邊產生邊出現，而不是等到最後。
- 停下來等待輸入的任務，可以在頁面上回應，而日誌會跟著新的輸出。
- 頁面顯示一個 dodo 檔：它的位址指名的那個設定中的檔案，否則就是設定指名的第一個。
  其他設定中的檔案經由它到達：在它的某個任務啟動那個檔案的任務之處。
- 兩個任務可以同時執行，而它們的 run database 不會互相衝突。
- 任務可以指名必須先 pass 的任務，在它自己的檔案裡或在另一個檔案裡，甚至是另一個 DodoCtl 執行的檔案。
  在某個前置任務正在執行、上次失敗、今天還沒 pass、或在它的鏈上較上游的任務又 pass 之前就 pass 的任務上點 Run，會拒絕這次執行，說明是哪個前置任務、為什麼，並提供仍要執行的選項。

---

# 2 Specification

## 2.1 Starting the app

    cd apps/InvForgeCtl
    node server.js

它綁定 app config（2.2）中 `serverPort` 指名的埠——InvForgeCtl 是 **3200**——並印出

    {title} running at http://localhost:{serverPort}

要改埠，就是改設定再重啟。

必須能夠載入 app 而不啟動它：require 進入點檔案不會綁定任何東西。
只有在進入點檔案被直接執行時，server 才會啟動。

這個 app 需要先安裝它的相依套件（4.1）。
它無法從自己目錄的一份裸複本執行。

## 2.2 The app config

`app.config.json` 放在進入點檔案旁邊，是 app 讀取設定的**唯一**檔案。
它帶三個 key，以及兩個可省略的 key（2.12）：

```
{
  "title": "InvForgeCtl",
  "serverPort": 3200,
  "peerApps": ["../../../InvestTrade/apps/InvTradeCtl"],
  "doDoFiles": [
    { "path": "../Inv/dodo.py", "tasks": ["task_init", "task_d_0", "..."],
      "requires": { "task_d_6": [{ "file": "../../../InvestTrade/apps/control/dodo.py", "task": "task_d_6" }] } },
    { "path": "../Inv/task.py", "tasks": ["task_pull_news", "..."] }
  ]
}
```

- `title` 是這個 app 在它的 workspace 中的名稱——`InvForgeCtl`、`InvTradeCtl`、`InvFeedCtl`。
  頁面把它顯示在標題列與標題中（2.9），進入點檔案把它印在啟動訊息中（2.1）。
- `serverPort` 是進入點檔案綁定的埠（2.1）。
  handler 從不讀它。
- `path` 相對於 app 自己的目錄解析。
- 頁面的位址沒有指名設定中的檔案時，**第一個**項目是頁面的檔案（2.9），它也是未指名檔案之 request 的預設值。
  其他每個項目，在頁面的位址指名它時是頁面的檔案，否則只在樹包含了它的某個任務之處才會顯示。
- `tasks` 是一份 allow-list，**也是**一個排序：只有列在這裡的任務會被提供，而且它們依此處的順序出現，而不是依 dodo 檔定義它們的順序。
  列在這裡、但 dodo 檔並未定義的名稱，會被安靜地丟棄。
- 頁面要求的 `path` 若不在這份清單中，一律拒絕（2.4）。
- `requires` 可省略，放在某個項目上，指名該檔案某個任務的前置任務：任務的名稱（寫法同 `tasks`）對應到一份前置任務的清單。
  前置任務是同一個檔案的任務名稱，或是任何 dodo 檔的任務 `{ file, task }`，`file` 相對於 app 自己的目錄。
  2.12 說明前置任務的作用。
- `peerApps` 可省略，列出其他 DodoCtl app 的目錄，相對於 app 自己的目錄；除了這個 app 自己的，它們的 run record 也算數（2.12）。

這個檔案**在啟動時讀取一次**。
編輯它之後必須重啟。

這個 workspace 裡的另一個 app 也會讀這個檔案，從中取出 `doDoFiles` 來繪製任務資料流。
JSON 是合法的 YAML，所以 YAML 讀取器能原樣載入它；改掉某個 key 的名稱、或搬動這個檔案，會讓那個讀取器和這個 app 一起壞掉。

## 2.3 Interpreter resolution

server 通常是從一個沒有啟用 workspace 虛擬環境的終端機啟動的，而在 macOS 上不存在單純的 `python`。
因此直譯器由 app 解析，而不是繼承而來：

- 存在時先搜尋 `../../.venv/bin`，也就是 app dir（例如 `apps/InvForgeCtl`）往上兩層的 workspace 虛擬環境，然後才是 `PATH` 的每一個項目。
- Python 取 `python3`，其次 `python`。
  它是 app 唯一會啟動的直譯器：
  每一次執行都經由這個 Python 自己的 `doit` 套件到達 doit（2.5），所以不解析任何 `doit` 執行檔。
- 都找不到時，直接沿用第一個候選名稱，讓失敗以頁面能顯示的 spawn 錯誤浮現（2.4、2.5），而不是安靜地用錯一個直譯器。

每個子行程都會拿到一份環境：`VIRTUAL_ENV` 已設定，且虛擬環境的 `bin` **前置**到 `PATH`，好讓任務自己的 actions 裡寫的 `python ...` 或 `doit -f ...` 解析到 server 所選的同一個環境。
每個子行程也都會拿到 `PYTHONUNBUFFERED=1`，不論有沒有虛擬環境，好讓任務啟動的每個 Python——包括巢狀的 `doit`——立刻寫出它的輸出；頁面由這些輸出讀出巢狀任務的開始（2.9）。

## 2.4 Listing the tasks

`GET /api/tasks?file={path}` 回傳一個 dodo 檔的任務。

dodo 檔不是被當成文字解析。
一個 Python 子行程把它當模組 import 進來，呼叫每一個 `task_*` 函式，並為每個任務印出一個 JSON 物件，攜帶其 `name`（去掉 `task_`）、`actions` 與 `task_dep`。
結果再依 2.2 的 `tasks` 清單過濾與排序。

`actions` 列出任務函式回傳的**每一個** action，依它自己的順序，所以一個 action 在清單中的位置就是 doit 給它的 index——也就是單獨執行那一個 action 時所指名的 index （2.5）。
每一個都是一個物件：

```
{ "kind": "cmd", "text": "doit -f task.py crawl_1",
  "invokes": { "file": "../Inv/task.py", "as": "task.py", "tasks": ["crawl_1"] } }
{ "kind": "python", "text": "upload_dashboard" }
```

- `kind` 對字串 action 為 `cmd`，對字串清單也是——doit 不經 shell 執行它，parser 把它接起來顯示。
  其他一切則為 `python`——一個 callable，或第一個元素是 callable 的 tuple。
  `text` 是那道命令，或 callable 的名稱。
- `invokes` 只出現在本身就是一次 `doit` 呼叫、別無其他的 `cmd` action 上：`doit` 這個字、可有可無的 `run`、可有可無的 `-f` 或 `--file` 加上一個檔案，然後是一個以上符合 2.5 的 pattern 的任務名稱。
  出現任何其他選項、任何 shell 運算子，或沒有任務名稱，這個 action 就不被辨認。
  那個檔案——沒給時為 `dodo.py`——以 dodo 檔自己的目錄為基準解析，那正是 doit 執行它的地方。
  - `file` 是該呼叫所解析到的檔案在設定中的 `path`（2.2）；該檔案不是設定中的檔案時為 `null`。
    比對由 server 以解析後的路徑進行；絕不為了查明而去讀那個檔案，所以未設定的檔案始終不被讀取（4.2）。
  - `as` 是 action 所寫的檔案；`tasks` 是它所呼叫的名稱，依原順序。
- 辨認一次呼叫，是為了顯示一個 action 包含了什麼（2.9）。
  它完全不改變 action 的執行方式（3.1）。

**import 一個 dodo 檔會執行它模組層級的程式碼。**
這正是能夠完全照 `doit` 所見的樣子回報 actions 與相依的原因，也是 dodo 檔屬於受信任輸入的原因——見 4.2。

各種 outcome：

| Condition | Answer |
|---|---|
| `file` 不是設定中的某個 `path` | `400` `{ error: "Invalid dodo file" }` |
| Python 無法被 spawn | `500` `{ error: "Cannot run {python}: {message}" }` |
| import 或呼叫失敗 | `500` `{ error: {stderr} }` |
| 子行程印出無法解析的輸出 | `500` `{ error: "Invalid JSON from parser" }` |
| 其他情況 | `200`，附上過濾並排序後的任務清單 |

上述每一種都恰好回應一次：失敗的 spawn 會發出 `error` **與** `close`，而後者絕不可寫入前者已經送出的回應。

## 2.5 Running a task

`POST /api/run/{task}?file={path}` 啟動一個任務並串流其輸出。
`POST /api/run/{task}?file={path}&action={n}` 則改為啟動它的其中一個 action。

- `{task}` 必須符合 `^[a-zA-Z0-9_-]+$`。
  這是讓任務名稱無法變成 shell 或參數注入的 guard，而且在任何東西被 spawn 之前就先檢查。
- 有給 `{n}` 時，它必須符合 `^[0-9]+$`。
  否則回應為 `400` `{ error: "Invalid action index" }`，同樣在任何東西被 spawn 之前。
- `file` 選擇 dodo 檔，驗證方式同 2.4。
- 執行整個任務時，在任何東西被 spawn 之前，先檢查 2.12 的前置任務。
  有一個不滿足時，回應為 `409` `{ error: "Prerequisites not met", unmet: [{ file, task, reason }] }`，什麼都不執行。
  `force=1` 略過這項檢查：這個 request 仍要執行該任務。
  單獨執行的 action 從不檢查。
- 執行整個任務時，解析出的 Python（2.3）在 dodo 檔自己的目錄裡 import 它——該目錄放在 `sys.path` 的最前面，正是 doit 自己的 loader 放它的位置——並透過 doit 的 API 執行該任務。
  `ModuleTaskLoader` 照命令列的方式載入該檔案的每一個任務，`--db-file`（2.7）指名資料庫，由 doit 執行該任務及其相依。
  在任何東西執行之前，每個載入的任務與它的每個 action 都會被包起來，讓它回報何時開始、如何結束（見下方的 `progress` frame）。
  這層包裝呼叫原本的函式，完全不改變它的執行方式。
- 執行一個 action 時，解析出的 Python（2.3）以同樣的方式 import dodo 檔、呼叫該任務的函式、取出它回傳結果中的第 `{n}` 個 action，再把只有這一個 action、名稱相同的任務透過 doit 自己的 API 交給 `doit`。
  這個任務帶著 dodo 檔的 `DOIT_CONFIG`、該任務自己的 `verbosity`，以及這個 action 自己的資料庫（2.7）。
  doit 執行這個 action 的方式，與它在整個任務裡執行時完全相同——字串經由 shell、在 dodo 檔的目錄下執行，callable 則直接呼叫——並由它決定 verdict。
  任務的其他部分一概不帶上：沒有 `task_dep`、沒有其他 action、沒有 up-to-date 檢查。
- action 是從 dodo 檔讀出來的，絕不取自 request：瀏覽器指名的是一個 index，不是一道命令（4.2）。
  任務沒有的 index，或檔案沒有定義的任務，會以一個指名它的 `stderr` frame 與一個 `Fail` 的 `done` 結束這次執行。

回應是一個事件串流——`text/event-stream`、`Cache-Control: no-cache`——每行攜帶一個 JSON frame：

| Frame | Meaning |
|---|---|
| `{ type: "stdout", text }` | 任務標準輸出的一段 |
| `{ type: "stderr", text }` | 它標準錯誤的一段 |
| `{ type: "progress", task, action?, state }` | 只在整個任務的執行中：該執行檔案裡的某個任務、或它的某個 action，已經開始（`state` 為 `start`）或已經結束（`pass` 或 `fail`） |
| `{ type: "procs", commands }` | 這次執行的子行程底下各個行程的命令列，大約每秒讀一次；只在有變化時送出 |
| `{ type: "done", status, code }` | 執行結束；結束碼為 0 時 `status` 為 `Pass`，否則為 `Fail` |

Python 以不緩衝的方式（`-u`）執行，所以 doit 自己的那幾行——`.  task`——寫出來時就會到達。

進度走的是子行程的第四條 pipe，絕不混在它的輸出裡，所以任務印出的任何東西都不會被當成進度。
server 逐行讀取那條 pipe，只有在 `task` 符合上述 pattern、`action`（若有）是整數，且 `state` 是那三者之一時，才保留該行；其他一律丟棄。
action 自己的行程不會繼承這條 pipe。
由 action 經巢狀 `doit` 呼叫所啟動的任務，在那次呼叫自己的行程裡執行，什麼都不回報；回報的只有發出那次呼叫的 action。

執行期間，server 大約每秒以 `ps` 讀一次行程清單，保留這次執行的子行程底下、任何深度的每個行程，並在這組行程改變時，把它們的命令列以 `procs` frame 送出。
這就是讓一個什麼都不印、也不啟動 `doit` 的 action 被看見的方式：doit 把每個字串 action 啟動成一個行程，其命令列就是該 action 自己的字。

串流在 `done` 之後由 server 關閉，且恰好只送出一個 `done`：spawn 錯誤會先發 `error` 再發 `close`，兩者之中只有第一個能結束串流。

用戶端斷線時，子行程會被 kill。
執行到一半被關掉的頁面，不會讓任務繼續執行。

**子行程 stderr 中的 `DatabaseException` 會被加註。**
app 會附上一行白話說明，指名發生衝突的資料庫檔案，並說明 `doit` 每個資料庫只允許一個行程。
之所以如此，是因為這個失敗原本難以閱讀，而它的成因——任務自己的 actions 裡巢狀的 `doit -f ...` 使用了預設資料庫——從頁面上看不出來。

## 2.6 Answering a task that waits

`POST /api/input/{task}` 帶 `{ "text": "..." }`，寫入執行中子行程的 stdin。
`POST /api/input/{task}?action={n}` 寫入單獨執行那一個 action 的子行程。

- `{task}` 的驗證方式同 2.5，`{n}` 也是。
- 該名稱沒有執行中的子行程時：`404` `{ error: "No running process for this task" }`。
- 沒有 `text` 時送出一個換行——這正是「press any key to continue」所要的。

執行中的子行程存放在一個以任務名稱為 key 的 map 中：整個任務是 `{task}`，單一 action 是 `{task}#{n}`。
有一個後果是寫明而不是藏起來的：**key 是任務名稱，不是某一次執行**，所以同一個任務、或同一個 action，無法同時執行兩次，否則第二個子行程會在那個 map 中取代第一個。
不同的任務同時執行互不干擾；一個任務與它自己的某個 action、或同一個任務的兩個 action 也是。
key 也不帶檔案，所以兩個設定中的檔案若定義了同名的任務，就會共用 key。

## 2.7 The run database

`doit` 把狀態存在一個資料庫檔案裡，而它的後端**同時只允許一個行程**。
第二個行程開啟同一個檔案時，會死於
`DatabaseException: [Errno 35] Resource temporarily unavailable`。

因此每個任務都拿到自己的資料庫檔案 `.doit-db/{dodo-basename}-{task}.db`，而每個單獨執行的 action 拿到另一個 `.doit-db/{dodo-basename}-{task}-action{n}.db`，兩者都建立在 app 目錄底下。
於是從頁面啟動的兩次執行永遠不會爭用——兩個任務、一個任務與它的某個 action，或兩個 action 皆然——任務的 actions 再次呼叫 `doit` 時也不會。
每有一個任務或 action 被執行過，這個目錄就多一個檔案。
它也放 run record `records.json`（2.12）。

由展開樹（2.9）而到達的任務，是以它自己的身分執行的：從它自己的檔案、用它自己的資料庫。
它不是經由包含它的那個 action 執行——那個 action 巢狀的 `doit` 呼叫，用的是它自己目錄下的預設資料庫（2.5）。

這份設定裡沒有任何任務使用 `file_dep` 或 `targets`，所以資料庫不持有值得在任務之間共用的狀態。
這正是拆開資料庫之所以安全的條件，也是在新增一個真的會用到它們的任務之前，該重新檢查的事。

`.doit-db/` 是**資料**，不是 build 產物。
它由 app 建立，組裝永不覆寫它。

## 2.8 Endpoints

| Request | Answer |
|---|---|
| `GET /` 與頁面的檔案 | 頁面，以靜態檔案服務 |
| `GET /api/dodo-files` | 2.2 的設定清單，原樣回傳 |
| `GET /api/app` | `{ "title": ... }`，即 2.2 的 `title` |
| `GET /api/tasks?file=` | 2.4 的任務清單 |
| `POST /api/run/{task}?file=&action=&force=` | 2.5 的事件串流，或前置任務不滿足時的 `409`（2.12）；`action` 與 `force` 可省略 |
| `POST /api/input/{task}?action=` | 2.6 的 stdin 寫入；`action` 可省略 |

## 2.9 The page

頁面的元素清單在 [Wireframe.md](Wireframe.md)；此處不重述。
本節固定的是它背後的行為。

- 頁面的檔案是 `path` 與 `file` query 參數完全相同的那個設定中的項目。
  其他任何值，或沒有這個參數，都得到設定中的第一個項目（2.2）。
- 頁面的標題列是 2.2 的 `title`，標題顯示它與該檔案的 basename。
  標題只依設定清單設定，所以它從不寫出一個未設定的檔案（2.10）。
- 沒有檔案切換器。
  其他設定中的檔案，只在樹包含了它的某個任務之處才會出現。
- 任務繪成一棵**樹**。
  它的最上層就是 2.4 的任務清單，依該順序。
- 任務節點的子節點是它的相依，依 `task_dep` 的順序——doit 會在任務自己的 actions 之前執行它們——然後是它的 actions，依原順序。
  action 節點的子節點，是它的 `invokes` 所指名的任務（2.4）；沒有 `invokes` 的 action 是葉節點。
- 被包含的任務——一個相依，或某個 action 呼叫的任務——到它自己檔案的任務清單裡查找：相依查作用中的檔案，被呼叫的任務查 `invokes.file`。
  某個檔案的任務第一次被需要時，頁面才從 `/api/tasks` 取得該檔案的清單，並在頁面存在期間保留它。
  - 只有該清單有提供的任務，才繪成任務節點。
    清單沒有提供的任務，以及 `file` 為 `null` 的 `invokes` 底下的每一個任務，都繪成標示為未提供的葉節點，沒有 Run，而且那個檔案永遠不會被請求（2.2、4.2）。
  - 已經出現在自己祖先之中的任務，繪成標示為循環的葉節點，讓 dodo 檔中的遞迴不會變成頁面中的遞迴。
- 載入時，每個最上層任務都展開一層，顯示它的相依與 actions；每個被包含的任務都是收合的。
  節點的切換鈕負責展開與收合；收合只是隱藏子節點，不會丟棄它們。
  哪些節點是展開的，不會在重新整理後保留。
- 樹的上方，**Expand all** 會把每一個能展開的節點一路展開到底——被包含的任務也是，其檔案的清單在第一次需要時才取得——並停在葉節點，所以循環或未提供的任務會讓它停下。
  **Collapse all** 收合每一個節點，最上層也包含在內。
  兩者都不執行任何東西，也都不改變任何一次執行的狀態。
- 每個任務節點與每個 action 節點都能執行，而且各有自己的 Run、狀態、Log 與輸入列。
  任務節點執行整個任務（2.5）；action 節點執行那一個 action，在它的任務所在的檔案裡。
- 有一種 action 節點不能執行：是其任務**唯一的子節點**、且不能展開的 action。
  它只繪出自己的文字——沒有 Run、狀態、Log 或輸入列——因為單獨執行它，做的就是任務自己的 Run 所做的事。
  帶有相依的任務不屬於這種情況：單獨執行它的 action 會略過那些相依，所以那個 action 保留它的控制項。
- 一個 **run target** 是一個檔案、一個任務，以及（若為 action）它的 index。
  具有相同 run target 的每個節點顯示同一次執行——同樣的狀態、同樣的日誌內容、同樣顯示的輸入列、同樣停用的 Run——連執行開始之後才由展開繪出的節點也是。
  這讓一個 run target 在頁面上就是一次執行，正如 2.6 的 key 讓它在 server 上是一次執行。
- 啟動一次執行，會停用該 run target 每個節點的 Run、把它們的狀態設為 `Running`、清空它們的日誌、展開被點擊那個節點的日誌，並顯示它們的輸入列。
- `done` 把狀態設為 `Pass` 或 `Fail`、重新啟用 Run，並再次隱藏輸入列。
  每個日誌都維持原樣。
  request 被拒絕、或串流在沒有 `done` 的情況下結束的執行，以 `Fail` 結束，拒絕的內容寫進它的日誌。
- 因前置任務而被拒絕的整個任務的執行（2.12）不算失敗：它的 run target 的每個節點顯示 `Blocked`，它的日誌列出每個不滿足的前置任務與原因，Run 重新啟用。
  target 是 `Blocked` 時，它的每個任務節點顯示 **Run anyway**，以 `force=1` 啟動這次執行。
  action 節點沒有 Run anyway，因為單獨執行的 action 從不檢查。
- 一次執行會觸及它起始節點的**底下**。
  任務的執行會執行它的相依與它的 actions；呼叫 `doit` 的 action 會執行它指名的任務；而那些任務又依序執行各自底下的東西。
  頁面在執行到它們每一個時就顯示出來：
  - 一次執行開始時，它底下的每個 run target 都回到 idle——狀態 `—`、日誌清空——除非它正在各自執行中。
  - 整個任務的執行回報它底下的某個任務或 action 開始時（2.5），該 target 顯示 `Running`，Run 停用、沒有輸入列：這次執行的輸入經由它起始的那個節點送出。
    回報某一個結束時，該 target 顯示 `Pass` 或 `Fail`。
    不論狀態為何，位在某次執行底下的 target 都有一行指名那次執行的日誌。
  - action 所呼叫的任務，在巢狀 `doit` 呼叫自己的行程裡執行，而那個行程什麼都不回報，所以它跟著那個 action。
    action 開始時，它顯示 `Running`。
    action 成功時，該任務與它底下的一切都顯示 `Pass`。
    action 失敗時，它單獨呼叫的那個任務顯示 `Fail`；若它呼叫了好幾個，它們就回到 idle，因為頁面無法分辨是哪一個失敗。
    action 所呼叫的任務，也以同樣的方式跟著單獨執行的 action。
  - 巢狀呼叫底下正在執行什麼，由這次執行的輸出在到達時讀出。
    每個 `doit` 在它的某個任務開始時，都會單獨一行印出 `.  {task}`。
    對這樣的一行，頁面找一個經巢狀呼叫跟隨、正在執行的任務，從最深的開始，再找它的 actions 中第一個呼叫該任務的。
    那個 action 與它指名的任務顯示 `Running`。
    同一個任務在它之前、直到原本正在執行的那個為止的 actions，顯示 `Pass`，連同它們底下的一切，因為任務依序執行它的 actions。
    不啟動 `doit` 的 action 不會印出這樣的一行，所以它維持原本的狀態，直到這次執行結束。
  - `procs` frame（2.5）顯示這次執行底下任何位置正在執行的 actions。
    一行命令列與一個 action 相符，是指它的字（去掉引號後）就是那個 action 的字，只是 action 的第一個字只須是程式檔名的開頭；執行一個 script 的 Python，例如 `doit`，以那個 script 來讀。
    只比對這次執行底下、而且所屬任務正在執行的 actions——這次執行自己的任務，或已顯示 `Running` 的任務——所以尚未到達的任務裡相同的命令，不會被當成這個行程。
    相符的 action 顯示 `Running`，該任務在它之前的 actions 顯示 `Pass`，連同它們底下的一切。
    在兩次讀取之間就結束的 action 不會被看見；它照原本的方式得到 verdict。
  - 巢狀呼叫底下的失敗，由這次執行的輸出讀出。
    每個失敗的 `doit` 都會印出 `TaskFailed - taskid:{task}`（或 `TaskError - taskid:{task}`），接著印出 `Command failed: '{action}' returned {code}`，其中的 action 與 dodo 檔所寫的完全相同。
    一組這樣的行，指名一個失敗的任務，以及它失敗的那個 action。
    對某個 action 所呼叫、而且失敗的任務，頁面取任務是該任務、action 是它的 actions 之一的那一組。
    那個 action 顯示 `Fail`；它之前的 actions 顯示 `Pass`，連同它們底下的一切；它之後的 actions 維持 idle。
    失敗的 action 所呼叫的任務，也以同樣的方式讀：有一組行指名的那一個顯示 `Fail`，並再往下讀；沒有任何一組指名時，套用上一條規則。
    沒有相符的一組行的失敗任務——callable 的 action，或輸出沒有印出那一行——維持上一條規則，它底下的任何東西都不標示。
  - 這次執行以 `Pass` 結束時，底下任何還不是 `Pass` 的都設為 `Pass`。
    以 `Fail` 結束時，一切都保留所回報的狀態：失敗之前成功的維持 `Pass`，失敗的顯示 `Fail`，從未到達的維持 idle。
- 底下有什麼，是由任務清單（2.4）推算出來的，而不是由已繪出的節點，所以之後才繪出的節點也會顯示它，樹中任何位置、同一個 run target 的每個節點也是。
  只會沿著設定中檔案裡有提供的任務往下走，每個只走一次。
  往下帶的 `Pass` 代表它們每一個都執行過且成功，這只在沒有任何任務能被當成 up to date 而略過時才成立——也就是 2.7 所指的條件。
- 輸出隨到達隨附加，且每次都把該 run target 的每個日誌捲到底，所以執行中的節點顯示它最新的一行。
- 頁面送出的每個位址都以相對於頁面的方式寫成——`./api/...`，絕不是 `/api/...`——所以頁面無論被服務在哪裡都能用（2.11）。
- 來自任務的每一個值——它的名稱、它的 actions、它的輸出——在抵達頁面前都會被逸出。
  任務輸出是任意程式的輸出，也就照這樣對待。

## 2.10 Known defects

之所以記錄，是因為掃描發現了它們，而不是因為它們是想要的：

2. **每一次執行都會顯示輸入列**，在其 run target 的每個節點上（2.9），而不只是在要求輸入的任務上，因為沒有任何東西能分辨會讀 stdin 的任務與不會讀的任務。
3. **關掉的頁面會留下 action 自己的行程繼續執行。**
   用戶端斷線時，子行程如 2.5 所說被 kill——`doit`，或單一 action 執行時的那個 Python——但 action 所啟動的行程不會。
   shell 以及它所執行的東西成了孤兒，一路跑到結束，沒有人讀它們的輸出，所以「執行到一半被關掉的頁面，不會讓任務繼續執行」只對子行程本身成立。
   2026-10-07 以一個 `sleep 6` 的探測 action 發現，整個任務與單一 action 皆然。

編號保留不動，讓指向某一項的引用維持正確。
有兩個缺陷已經不在了，都是在 2026-10-07：

- **1，未設定的 `file` 被寫進標題。**
  標題是由 `file` query 參數、在發出任務 request 之前就設定的，於是一個被拒絕的檔案被宣告得像是已經打開了一樣。
  它在 2026-10-07 隨著檔案切換器一起消失。
  從 2026-12-04 起，頁面又從自己的位址取得檔案，但只接受完全相同的設定中的 `path`，所以一個被拒絕的檔案從不被寫出（2.9）。
- **一個死掉的 `EventSource`**，在真正串流執行的 `fetch` 之前，於執行路徑中被建立又被關閉，由第一次掃描找到。
  它在執行路徑為了樹而改寫時消失。

## 2.11 Mounting

app 發布一個可以被自己 server 以外的東西呼叫的 handler：
`createApp(options)` 把 app 準備一次，並回傳回應 request 的函式，不綁定任何埠。
app 會讀的一切——設定、直譯器路徑、run database 目錄——都在準備時解析，讀不到的設定就在那裡拒絕，而不是等到某個人的第一個 request。

`options.root` 指名 app 準備所依據的目錄，預設為放 handler 的目錄。
在任何東西被接到它後面之前，它會先被解析成絕對路徑：
設定、dodo 檔路徑、虛擬環境與 `.doit-db/` 全都由它推導而來，否則一個相對值會讓它們對著 caller 當下剛好所在的目錄解析。
`options.configPath` 覆寫讀取設定的位置。

handler 回應的是相對於自己掛載點的路徑。
把它服務在某個前綴底下的宿主，交給它的 request 要先去掉那個前綴——Express 的 `use(prefix, handler)` 正是這麼做的。
由於頁面以相對於自己的方式定址 server（2.9），同一個頁面在 `/` 與任何這樣的前綴底下都能用。
對前綴本身、但沒有結尾斜線的 request，會被導向補上斜線，因此頁面的相對位址會解析到前綴底下，而不是它的旁邊。

進入點檔案是唯一會綁定埠的東西，而且只在被直接執行時才綁定。

## 2.12 Prerequisites and the run record

任務可以要求其他任務先 pass（2.2）。
app 從它的 **run record** `.doit-db/records.json`，以及 `peerApps` 指名的 app 的 run record，得知它們是否 pass 了。

run record 每個任務一筆，以任務的 dodo 檔的絕對路徑與任務名稱為 key：
它的 `status`——`running`、`pass` 或 `fail`——上次開始的時間（`start`）、上次結束的時間（`end`）與上次 pass 的時間（`lastPass`），都是 ISO 時間。

- 只有從頁面啟動的整個任務的執行會寫它。
  被點擊的任務在它的子行程被 spawn 時標成 running。
  執行的進度（2.5）回報的、執行所在檔案的每個任務，相依也算在內，都照進度所說的標記。
- action 經由設定中檔案的巢狀 `doit` 呼叫而到達的任務不回報進度，所以它跟著那個 action，和頁面上一樣（2.9）：它，以及它底下設定中檔案的每個任務，在 action 開始時標成 running，在 action 結束時得到 action 的 verdict。
  這需要的任務清單以 2.4 的 parser 讀取，也就是頁面要求的同一份清單。
- 在 `done` 時，這次執行標成 running、卻沒有任何東西讓它結束的任務，得到這次執行的 verdict。
- 單獨執行的 action 什麼都不寫，從終端機執行的 `doit` 也不寫。
- app 準備時，自己的 record 中仍是 `running` 的項目，是 app 沒看到結束的執行：它變成 `fail`，並標成 `interrupted`。
- app 只寫自己的 record，先寫到暫存檔再改名蓋過它；每次檢查時都重新讀 peer 的 record。

前置任務以它的 key 在這個 app 與 peer 的 record 中最新的項目來檢查，以 `start` 與 `end` 中較晚的那個判定新舊。
那個項目有下列情形時，前置任務**不滿足**：
- 不存在（`has no run on record`），
- 是 `running`（`is still running, since …`），
- 是 `interrupted`（`did not finish - the app stopped while it ran, from …`），
- 是 `fail`（`failed at …`），
- 上次 pass 在今天本地時間午夜之前（`last passed at …, before today`），或
- 已過時（`is out of date: {task} last passed at …, before its prerequisite {prerequisite} passed at …`）。

當前置任務的鏈上較上游的某個任務，在要求它的任務之後 pass 時，前置任務就已過時。
鏈經由這個 app 自己設定的 `requires` 往上走：從前置任務開始，以 `lastPass` 比較它的每個前置任務，並從每個不比它新的前置任務繼續往上走。
原因指名的是第一個前置任務在要求它的任務之後 pass 的環節。
這個 app 沒有設定的檔案的任務，在這裡沒有 `requires`，鏈就到此為止；遇到第二次的任務也讓鏈結束，所以 `requires` 中的循環會停止。
沒有 `lastPass` 的任務，不會讓它下游的任務過時。

原因中的時間是本地時間，`YYYY-MM-DD HH:MM`。
既不是名稱、也不是 `{ file, task }` 的前置任務，也算不滿足。

只檢查被點擊的任務。
它在底下執行的任務——相依，或巢狀呼叫的任務——不檢查。

前置任務的檔案只是 record 的 key：它從不被讀取、列出或執行（4.2）。

---

# 3 Design

## 3.1 Shape

一個會 spawn Python 的 Express server。
server 擁有行程生命週期、串流與驗證；它不知道任務在做什麼。
關於自動化本身的一切都在 dodo 檔裡，而那些檔案是 app 的輸入，不是它的一部分。

這個 app 是 `doit` 的控制面，且刻意不是它的重新實作：它從不判斷任務是否為最新、從不排序任務，也從不自己執行任何 action。
它啟動 `doit`，並轉送回來的東西——單一 action 與整個任務都一樣，因為單獨執行的 action 仍然是一個由 doit 執行的任務（2.5）。
為了回報一次執行進行到哪裡，它在自己啟動的行程裡，把 doit 載入的每個任務與 action 包起來，記下它何時開始、如何結束。
這層包裝呼叫原本的函式，完全不改變它的執行方式。

它只以一種方式讀 action，而且只為了顯示：parser 會辨認本身就是一次 `doit` 呼叫的 action，讓頁面能顯示它所啟動的任務（2.4、2.9）。
這種讀法完全不改變 action 的執行方式。

## 3.2 Components

| # | Component | File | One job |
|---|---|---|---|
| 1 | App config | `app.config.json` | 指名 dodo 檔，以及每個檔案提供哪些任務、以什麼順序。 |
| 2 | Interpreter resolver | `app.js` — `findExecutable`、`childEnv` | 決定每個子行程執行哪一個 Python——因而是哪一個 doit——以及它執行時所處的環境。 |
| 3 | Task parser | `app.js` — `GET /api/tasks` 及其 Python 子行程 | 照 `doit` 所見的樣子，回報一個 dodo 檔定義的任務——每一個 action，以及某個 action 呼叫 `doit` 所啟動的任務。 |
| 4 | Task runner | `app.js` — `POST /api/run/:task`，run record | 啟動一個任務、或它的其中一個 action，並把它的輸出——以及任務的進度——串流到一個完成的 verdict；記錄整個任務的執行到達了什麼，並拒絕前置任務不滿足的任務。 |
| 5 | Stdin relay | `app.js` — `POST /api/input/:task`、`runningProcesses` | 把一次按鍵送給正在等待按鍵的任務。 |
| 6 | Run database allocator | `app.js` — `dbFileFor`、`.doit-db` | 給每個任務、以及每個單獨執行的 action 一個自己的資料庫，讓並行的執行永不爭用。 |
| 7 | Request handler | `app.js` — `createApp` | 把 app 準備一次並回應它的 request，不綁定任何埠。 |
| 8 | Server entry | `server.js` | 擁有位址。 |
| 9 | Page shell | `public/index.html` — 標記與樣式 | 頁面的結構與外觀。 |
| 10 | Page behaviour | `public/index.html` — 內嵌 script | 載入任務樹、依需要展開它，並驅動一個 run target 的每個節點走過它的各個狀態。 |
| 11 | Runnable folder | `package.json`、`.gitignore` | 讓寫它時不在場的人也能安裝並啟動這個資料夾。 |

**邊界，以及跨過去會壞掉什麼：**

- **2 ↔ 3、4。**
  只有 resolver 決定直譯器路徑。
  第二個地方也去挑一個，正是頁面最後跑的 Python 與任務自己 actions 的 Python 不同的成因。
- **3 ↔ 4。**
  parser 只回報；runner 才動作。
  parser 絕不可啟動 `doit`，否則列出一個檔案就會產生副作用。
  runner 所執行的 action 是它自己從 dodo 檔讀出來的；它絕不從 parser 的回應或 request 中取得 action。
- **4 ↔ 5。**
  runner 擁有子行程的生命週期；relay 只寫入 runner 正持有的子行程。
  一個能夠啟動東西的 relay，背後將沒有任何驗證。
- **4 ↔ 6。**
  runner 要一個資料庫路徑，而不自己組一個。
  「每個資料庫只能有一個行程」這條規則（2.7）只在一個地方。
- **7 ↔ 8。**
  handler 不綁定任何東西；進入點擁有位址。
  這正是 2.11 成立的前提，而它在閱讀時看不出來——沒有防護的 bind 只有在檔案被別的東西 require 時才會現形。
- **9 ↔ 10。**
  shell 不持有任何任務資料；每個節點都在執行期由 API 建出來。

component 9 與 10 共用一個檔案——`public/index.html` 同時承載標記、樣式與 script。
這件事記錄在 4.3 作為一項偏離，而不是被當成一種設計：它們是兩個各有單一職責的 component，單一檔案只是它們碰巧所在的地方。

## 3.3 App dir layout

    apps/InvForgeCtl/
      server.js            component 8
      app.js               components 2–7   — at the root, beside server.js app.config.json      component 1   — written at assembly from the configured values package.json         component 11 package-lock.json    component 11  — the resolved dependency tree .gitignore           component 11 public/
        index.html         components 9, 10
      node_modules/        installed, not source; never assembled, never committed .doit-db/            data written by the app, records.json included; never assembled, never committed

`node_modules/` 與 `.doit-db/` 是組裝必須完全不碰的兩個目錄。
前者是安裝的結果，後者是 app 自己的狀態。

---

# 4 Coding

## 4.1 Dependencies

Node：`express ^4.21.0`，外加內建的 `child_process`、`path` 與 `fs`。
設定是 JSON，以內建的解析器解析。
Python：所解析出的直譯器提供的一切，再加上 `doit`，全部來自 workspace 的虛擬環境。

每一次執行都經由 doit 的 Python API 到達 doit（2.5）。
整個任務使用 `doit.doit_cmd.DoitMain`，加上作用於 dodo 模組的 `doit.cmd_base.ModuleTaskLoader`；單一 action 使用 `DoitMain` 加上 doit 文件所載的自訂 loader：`doit.cmd_base.TaskLoader2` 與 `doit.task.dict_to_task`。
進度包裝 `Task.execute(stream)` 與每個 action 的 `execute(out, err)`，並以 `doit.exceptions.BaseFail` 判定結果。
doit 0.37 提供以上全部。
若某個 doit 版本改動了其中任何一個，執行或其進度就會壞掉，而這一段就是該去查看的地方。
`ModuleTaskLoader` 不用於單一 action：它靠讀取每個任務產生函式的原始碼行來排序任務，而執行期才產生的函式沒有原始碼行。

因此這個 app 在執行前需要 `npm install`。
這偏離了這個 workspace 裡其他的 app，記錄於 4.3。

頁面不載入任何外部的東西：沒有 CDN、載入時不抓字型、沒有來自其他 origin 的 script 或樣式表。
它需要的一切都在它那一個檔案裡。

## 4.2 Guards

1. **任務名稱必須符合 `^[a-zA-Z0-9_-]+$`**，在任何 spawn 之前檢查，在執行與輸入兩個端點上都是。
   它讓瀏覽器提供的名稱無法變成參數或 shell 片段。
2. **`file` 必須是設定中的某個 `path` 值**，以整個字串比對。
   路徑絕不會先由瀏覽器送來的東西解析出來、然後就被信任。
3. **抵達頁面的每一個值都會被逸出**，包含任務輸出，而那是任意的程式輸出。
4. **spawn 失敗只回應一次。**
   `error` 後面跟著 `close`，而後者絕不可寫入前者已經結束的回應。
5. **斷線的用戶端會 kill 掉它的子行程。**
   否則，一次執行只會因意外而比它的頁面活得久。
6. **dodo 檔是受信任的輸入；瀏覽器不是。**
   列出一個檔案會 import 並執行它（2.4），所以 2.2 的 allow-list 正是擋在瀏覽器與任意程式碼之間的東西——這也是為什麼這個 guard 是設定中的清單，而不是一個路徑檢查。
7. **server 綁定一個本機埠，而且必須維持在本機。**
   每個任務都以使用者的完整檔案系統權限執行；這個 app 不可以安全地暴露到機器之外。

8. **require 進入點檔案不會綁定任何埠**（2.1、2.11）。
   只有在進入點檔案被直接執行時才會綁定埠。
9. **頁面送出的每個位址都相對於頁面**——`./api/...`，絕不是 `/api/...`（2.9）。
   從根寫起的位址只在 app 被服務在某個路徑底下時才會失敗，而那一刻正是別的東西已經開始依賴它的時候。
10. **action index 必須符合 `^[0-9]+$`**，在任何 spawn 之前檢查，在執行與輸入兩個端點上都是；而且**它所指名的 action 是從 dodo 檔讀出來的**，絕不取自 request（2.5）。
    瀏覽器選的是執行哪一個 action，永遠不是它執行什麼。
11. **進度只從 runner 自己的 pipe 讀取，並逐行驗證**（2.5）。
    任務不符合 guard 1 的 pattern、action 不是整數、或狀態不明的行，一律丟棄。
    任務印出的任何東西都不會被當成進度，而 actions 自己的行程不會繼承這條 pipe。
12. **前置任務的檔案是 key，從不是輸入**（2.12）。
    它只在 run record 中查找，從不被讀取、列出或執行，所以 `requires` 可以指名未設定的檔案，而不必放寬 guard 6。
    peer 的 record 被當成資料讀取，從不寫入。

以上沒有任何一條會為了讓某個變更可行而被放寬。
被其中一條擋住的變更，就是錯的變更。

## 4.3 Deviations from the workspace's app standard

這個 workspace 裡其他被組裝出來的 app，都是只用標準函式庫的 Node server：發布一個可掛載的 handler、把 bind 放在直接啟動檢查後面、以相對於頁面的方式定址 server，並把每個設定值放在設定檔裡。
DodoCtl 起源於 InvCtl，早於那個形狀。
在它仍然偏離之處，偏離刻意記錄於此，而不是被移除：每一項都是與把 app 寫成文件分開的一個決定。

| # | Deviation | Consequence |
|---|---|---|
| 1 | 相依於 `express`；帶著 `node_modules/` | 資料夾無法從一份裸複本執行；它得先安裝。 |
| 2 | 標記、樣式與行為共用一個檔案 | component 9 與 10 無法各自獨立地被修改。 |

以上每一項都是真實的限制，不是品味問題；每一項也正是採用標準形狀所需付出的代價。
它們都不影響這個 app 今天做的事。

先前的三項偏離，已於 2026-09-16 作為同一個決定移除：app 現在發布一個可掛載的 handler（2.11），它的 bind 有防護，require 進入點檔案不會啟動任何東西（2.1），而且它的頁面以相對於自己的方式定址 server（2.9）。
三者一起處理，是因為少了另外兩項，任何一項都只是可掛載的一部分。

同一天稍後，app config 改為 `app.config.json`，又移除了兩項：埠從原始碼裡的常數移進設定（2.1、2.2），而 `js-yaml` 被拿掉，因為已經沒有任何東西讀 YAML（4.1）。
`express` 仍然保留。

## 4.4 Per-component verification

3.2 的每個 component 一列。
這張表是本設計對「已證明」的唯一定義。

| Component | Proved by |
|---|---|
| **App config** | 組裝後的 `app.config.json` 可解析為 JSON，並以這三個名稱攜帶 `title`、`serverPort` 與 `doDoFiles`。`GET /api/app` 回答 `title`。樹的最上層提供的任務，恰好是頁面的檔案的 `tasks` 清單所指名的那些，且依該順序；任何設定中檔案的被包含任務，只有在該檔案的清單指名它時才會被提供。清單中有、但 dodo 檔未定義的名稱，是不出現，而不是一個錯誤。`requires` 與 `peerApps` 存在時，原封不動地到達 app。改了檔案再重新整理頁面，在 server 重啟之前什麼都不會變。 |
| **Interpreter resolver** | workspace 虛擬環境存在時，解析出的 Python 是該環境裡的那一個，而每一次執行所用的 doit 就是這個 Python 自己的。一個任務自己的 action 呼叫 `python` 或 `doit` 時，解析到同一個環境。任務的 action 啟動的 Python 看得到 `PYTHONUNBUFFERED=1`。找不到可解析的直譯器時，失敗以錯誤的形式抵達頁面，而不是讓 server 掛掉。 |
| **Task parser** | 對每個設定中的檔案發 `GET /api/tasks`，回傳其任務，各自攜帶 `name`、`actions` 與 `task_dep`，並依 2.2 過濾與排序。每個 action 都依任務自己的順序列出，帶著它的 `kind` 與 `text`，callable 也包含在內。本身就是一次 `doit` 呼叫的 action 帶有 `invokes`，其中是它所解析到的檔案在設定中的 `path`，若該檔案未設定則為 `null`。未設定的 `file` 回傳 `400 Invalid dodo file`。import 失敗的檔案回傳 `500`，攜帶子行程的 stderr。列出一個檔案不會啟動任何任務。 |
| **Task runner** | 執行期間，`procs` frame 攜帶它底下兩層巢狀呼叫處某個行程的命令列，並在 `done` 之後不再送出。`POST /api/run/{task}` 串流 `stdout` frames，並以恰好一個 `done` 結束——結束碼為 0 的任務得到 `Pass`，否則得到 `Fail`，兩者各以一個 outcome 已知的任務驗證。不符合 2.5 的 pattern 的任務名稱回傳 `400`，且什麼都沒被 spawn。關閉用戶端會 kill 掉子行程。帶有 `DatabaseException` 的 stderr 會得到 2.5 的加註。帶 `action` 時只執行那一個 action：在一個各 action 印出可區分的行的探測任務上，只出現被選中那一個的行；callable action 能執行；會失敗的 action 以 `Fail` 結束；任務沒有的 index 以 `Fail` 結束，並有一個指名它的 `stderr` frame；不符合其 pattern 的 index 回傳 `400`，且什麼都沒被 spawn。整個任務的執行會為它所執行的每個任務與 action 串流 `progress` frames——先 `start`，再 `pass` 或 `fail`——依 doit 執行它們的順序，相依在前；失敗的 action 及其任務回報 `fail`，在它們之後的什麼都不再回報。寫入 progress pipe、但未通過驗證的行會被丟棄，而任務印出的輸出絕不被當成進度。doit 自己的 `.  task` 行在寫出時就會到達。以一個任務彼此要求的探測檔，對著互為 peer 的探測 app：前置任務沒有執行、正在執行、失敗、被中斷、在今天之前 pass、或因為鏈上往上兩個環節的任務又 pass 而過時的任務，回傳帶有該原因、指名該環節的 `409`，且什麼都沒被 spawn；離開到這個 app 沒有設定的檔案的鏈，或是循環的鏈，會結束；`force=1` 會執行它；前置任務 pass 之後，任務就會執行。整個任務的執行把它的任務、它的相依與巢狀呼叫的任務寫進 run record，失敗的巢狀呼叫也算在內；單獨執行的 action 不改變 record；一個 app 的任務，其前置任務經由它的 peer 的巢狀呼叫 pass 了，就會執行。 |
| **Stdin relay** | 等待輸入的任務在 `POST /api/input/{task}` 之後繼續，且其輸出在同一個串流中恢復。等待輸入的 action 執行，在 `POST /api/input/{task}?action={n}` 之後也是如此。對一個沒在執行的任務發同樣的呼叫，回傳 `404`。不符合其 pattern 的任務名稱或 index 回傳 `400`。 |
| **Run database allocator** | 一起啟動的兩個任務都跑到一個 verdict，且各自在 `.doit-db/` 底下寫自己的檔案。一起啟動的一個任務與它自己的某個 action 也是如此。沒有任何一個回報 `DatabaseException`。該目錄不因組裝而改變。 |
| **Request handler** | require `app.js` 並呼叫 `createApp()` 不會綁定任何埠，而它回傳的函式在沒有任何 server 監聽時回應 `GET /api/dodo-files`。以相對的 `root` 呼叫時，它讀到的設定與列出的任務，和以絕對路徑呼叫時相同。由 Express 宿主掛載在某個路徑前綴底下時，頁面從該前綴載入並繪出任務樹，每一個呼叫都經過該前綴。讀不到的設定會讓 `createApp()` 拋出錯誤。 |
| **Server entry** | `node server.js` 印出 2.1 的那一行，並在設定的 `serverPort` 上回應。require `server.js` 會返回，且沒有任何東西在監聽。 |
| **Page shell** | 頁面的元素符合 [Wireframe.md](Wireframe.md)——讀自執行中的頁面，不是讀自標記。頁面不請求任何外部資源。 |
| **Page behaviour** | [Wireframe.md](Wireframe.md) 的每個狀態都在執行中的 app 上到達，並讀自 live DOM：載入時的樹；展開的相依；展開的、從另一個檔案呼叫的任務；未提供的葉節點；循環；Expand all；Collapse all；日誌展開；執行中；Pass；Fail；單獨執行的 action；一次執行顯示在其 run target 的每個節點上；一次執行底下的每個 run target 在執行到它時顯示 `Running`、結束時顯示 `Pass` 或 `Fail`，並附上一行指名該次執行的日誌；經巢狀 `doit` 呼叫的任務跟著它的 action；兩層巢狀呼叫底下的葉 action 在執行時由行程清單顯示 `Running`，它之前的 actions 顯示 `Pass`；兩層巢狀呼叫底下的任務在執行時與呼叫它的 action 一起顯示 `Running`，它之前的 actions 顯示 `Pass`；兩層巢狀呼叫底下的失敗，在失敗的 action 與它之上的每個任務顯示 `Fail`，它之前的 actions 顯示 `Pass`；執行再次開始時底下一切回到 idle；失敗的執行從未到達的維持 idle；是其任務唯一子節點、只繪出文字的 action；因前置任務被拒絕、顯示 `Blocked` 的任務，其日誌有原因，並有 Run anyway，按下就會執行它；以及被忽略的 `file` query 參數。到達一個執行狀態，是對著一個為此目的而寫的 dodo 檔進行——絕不是啟動這個 workspace 的任務，因為那些會做真正的事。 |
| **Runnable folder** | 在組裝後目錄的一份複本裡執行 `npm install` 之後，`node server.js` 起得來並服務頁面。組裝後的目錄符合 3.3，且 `node_modules/` 與 `.doit-db/` 與組裝執行前完全相同。 |
