# C4 Modeling Rules

這些規則告訴 c4 skill 怎麼把一個 app 的原始碼讀成 C4 model，以及怎麼把這個 model 寫成 Structurizr DSL。
Step 1 讀「From the Source to a C4 Model」一節。
Step 2、Step 3 與 Step 4 讀「Writing the DSL」一節。

「Writing the DSL」的大部分規則來自 Hello World 2026 的 AI-Driven Architecture workshop 的 `AGENTS.md`。
只有那場 workshop 的 Lab 需要的規則不在這裡：它的 step 順序、它的 ADR 檔名，以及它的遠端 MCP 伺服器。

## Terminology

C4 model 與 Structurizr DSL 的名稱。
每一個也是 DSL 的關鍵字，或 Structurizr 顯示的類型，所以繁體中文 twin 保留它的英文。

- **person** — 使用 software system 的人，以 `person` 宣告。
- **software system** — 這個 app，或它呼叫、或呼叫它的 system，以 `softwareSystem` 宣告。
- **external system** — 這個 app 不擁有的 software system。
- **container** — software system 的一個執行期，或它的一個資料儲存，以 `container` 宣告。
- **component** — container 中只有一項工作的一個部分，以 `component` 宣告。
- **element** — 一個 person、software system、container、component 或 deployment node。
- **relationship** — 從一個 element 到另一個 element 的箭頭，以 `->` 宣告，帶一個動詞片語，technology 可有可無。
- **technology** — element 或 relationship 的執行期、格式或協定。
- **property** — element 上的一個 key 與一個值，在 `properties` 區塊中宣告；key `source` 給出 element 所來自的 app 檔案。
- **view** — model 的一張圖，在 `views` 區塊中以一個 key 與一個標題宣告。
- **dynamic view** — 依序顯示一個動作的各個 step 的 view，以 `dynamic` 宣告。
- **deployment environment** — software system 執行的一個地方，以 `deploymentEnvironment` 宣告。
- **deployment node** — deployment environment 中的一台電腦、一個執行期或一個資料夾，以 `deploymentNode` 宣告。
- **tag** — element 上的一個名稱，供 style 或 theme 選取，例如 `"External System"`。
- **theme** — 一個為各 tag 定顏色與形狀的檔案，DSL 以它的 URL 指名它。

## From the Source to a C4 Model

- **model 只來自 app 的原始碼。**
  讀它的進入點、設定檔、模組與頁面，有 README 時也讀 README。
  不要讀 RSDC 或它的 twin：RSDC 會嵌入這個 model 的 view，從 RSDC 讀出的 model 只會把 RSDC 抄回 model 裡。
  唯一的例外是 c4 skill 在同一個 app 上一次執行的 model.yaml：prompt 給的 code diff 沒有 structural change 時，Step 1 可以從它開始，然後把 code diff 碰到的每個檔案再整檔讀一次。
  那份 model.yaml 是原始碼給出的，而 code diff 碰到的檔案給出每一項變更：因此不改結構的變更，只需讀它改到的檔案，而不必讀整份原始碼。
  對 skill 而言，system 是它的 `SKILL.md` 執行的程式，不是它的 step：讀 `SKILL.md` 只是為了找出這些程式，以及執行它們的命令。
- **每一項都引用它所來自的檔案。**
  它的 `source` 是那個檔案從 app 根目錄起的路徑，C4 Dir 在另一個目錄時也一樣，例如 `scripts/fetch_report.py`，或以 `, ` 分隔的兩個以上的路徑。
  沒有任何檔案給出的項目，不在 model 中。
- **software system 就是這個 app。**
  它的名稱是 app 在 README、package 或設定中給自己的名稱，沒有的話就是它目錄的名稱。
  它的描述是說明 app 做什麼的一句話，它的 source 是 `.`，也就是 app 的根目錄。
- **container 是 app 的一個執行期，或它的一個資料儲存。**
  在同一個執行期中執行的程式碼合成一個 container：例如瀏覽器中的所有頁面、`server.js` 啟動的 Node process，或伺服器啟動的 Python process。
  執行期的 source 是它程式碼所在的資料夾，例如 `scripts/`；程式碼在 app 根目錄時，就是那些檔案。
  資料儲存是程式碼寫入的檔案或資料夾（不論在哪裡）、app 目錄中程式碼只讀取而由 person 編輯的檔案，或頁面寫入的瀏覽器儲存空間。
  它帶 tag `"Database"`：例如存資料的資料夾、紀錄檔、設定檔，或頁面的 local storage。
  資料儲存的 source 是程式碼給它的路徑，例如 `data/{key}.yaml` 或 `app.config.json`，或寫入瀏覽器儲存空間的那些檔案。
  container 的 technology 是它的執行期，例如 `Node.js`，或它的格式，例如 `YAML files`。
- **component 是 container 的一個模組。**
  模組是一個原始碼檔案，或一個頁面加上只有它載入的 script。
  兩個以上的頁面都載入的檔案，自成一個 component；樣式表或圖片不是 component。
  只有一個模組的 container，以那個模組作為它唯一的 component。
  component 的描述是它唯一的工作，它的 technology 是它的語言，例如 `Python`，它的 source 是它的一個或多個檔案，頁面排第一。
- **person 是原始碼服務或指名的人。**
  例如頁面或命令的使用者，以及編輯 app 只讀取的檔案的 person，前提是原始碼或 README 說有 person 編輯它。
- **external system 是 app 呼叫或讀取、或呼叫 app，而且 app 不擁有的 system。**
  在程式碼或它的設定給出的位址與路徑中找它們：程式碼擷取的網站、app 目錄外而 app 只讀取的使用者檔案、使用者的目錄、載入 app 模組的程式，或原始碼或 README 指名的、呼叫它 route 的 caller。
  它的 source 是給出它的位址、路徑或介面的檔案。
- **設定的 key 是 source 的一部分。**
  設定檔給出一個項目的位址或路徑時，它的 source 是那個檔案與那個 key，以 `#` 分隔，例如 `app.config.json#quotes.tpex.url`。
- **relationship 是程式碼做的一次呼叫、讀取或寫入。**
  在 import、HTTP 請求、程式碼啟動的 process、它開啟的檔案，以及它發出的網路請求中找它們。
  每個 relationship 都寫在最細的 element 之間：程式碼指名 component 時，就寫在 component 之間。
  Structurizr 依它們顯示 container 之間的 relationship。
  它的 source 是做這次呼叫、讀取或寫入的檔案。
- **dynamic view 是 person 啟動的一個動作。**
  動作是使用頁面的一個控制項（例如表單、按鈕或欄位），或打開一個頁面，條件是它呼叫伺服器，而伺服器為這次呼叫呼叫或啟動另一個 container、讀寫資料，或連到 external system。
  對 skill 而言，動作是它的 `SKILL.md` 執行的一個程式的命令。
  同一個 component 中做相同呼叫的兩個動作是同一個動作。
  它的控制項是容納這兩個動作的控制項的那個元素，例如它們的表單，而它的 view 的標題寫出每一個控制項，例如「Convert or Swap」。
  第一個 step 從 person 到動作開始的 container，接下來的 step 是動作的各次呼叫，依程式碼發出它們的順序。
  停留在自己頁面中的動作（例如只是重畫答案的一個選擇）沒有 dynamic view。
- **只有在原始碼說了 system 在哪裡執行時，部署才來自原始碼。**
  例如 Dockerfile、compose 檔、Kubernetes manifest、雲端 template，或在一台電腦上啟動 app 的啟動 script。
  原始碼沒說 system 在哪裡執行時，不要自己補上部署。
- **id 來自原始碼，讓每次執行都給同一個項目同一個 id。**
  Structurizr local 依這些 id 保留每個 view 的版面，之後的執行也依 id 保留每個 element 的名稱。
  每個 id 都用 lowerCamelCase 寫：
  - software system：它的名稱，例如 `invFinSight`。
  - 執行期 container：它程式碼所在資料夾的名稱，例如 `public` 或 `scripts`，否則用它的執行期，例如 `node`。
  - 資料儲存：它不含副檔名的檔名，例如由 `data/magic-history.yaml` 得到 `magicHistory`；以某個值命名的檔案，用它們資料夾的名稱，例如由 `data/{key}.yaml` 得到 `data`；設定給出的路徑，用它所在物件的 key，例如由 `recordExport.file` 得到 `recordExport`；瀏覽器儲存空間用 `localStorage`。
  - component：它第一個檔案不含副檔名的名稱，例如由 `scripts/fetch_report.py` 得到 `fetchReport`，或由 `public/index.html` 得到 `index`。
  - external system：存放它位址或路徑的設定物件的 key，例如由 `quotes.tpex.url` 得到 `tpex`，否則用它 host 的第一段。
    載入 app 模組或呼叫它 route 的 external system，用原始碼給它的 role，例如 `host`。
  - person：原始碼給的 role，例如 `user` 或 `maintainer`。

  同一個 parent 的兩個項目得到同一個 id 時，在前面加上資料夾的名稱，例如 `scriptsConfig`。
- **element 的名稱來自原始碼，用英文。**
  - component：它第一個檔案不含副檔名的名稱，寫成字，例如 `Fetch report`。
  - 執行期 container：在其中執行的東西，例如 `Pages`、`Node server` 或 `Python scripts`。
  - 資料儲存：它的檔案、資料夾或設定 key 的名稱，寫成字，例如 `Magic history`、`Data` 或 `Record export`。
  - external system：程式碼或它的設定給它的英文名稱，例如 `MOPS`，否則用它的 id 寫成字。
  - person：它的 role，例如 `User`。

  描述與動詞片語用英文，各一句話。

## Writing the DSL

### Syntax

- 開頭的 `{` 放在宣告行的結尾，絕不自成一行。
- view 的 key 只含 `a-zA-Z0-9_-`。
- `autoLayout` 一定帶方向，例如 `autoLayout lr`。
- 用 `include *` 時，system context view 或 container view 只顯示與範圍內的 system 直接相連的 element。
  只經由 external system 才連到 system 的 person，需要 `include <person>`。
- 使用 `!identifiers hierarchical`，並以 `<system>.<container>` 指稱 container。
- 給 workspace `configuration { scope softwaresystem }`，因為它描述一個 software system。

### Content

- 每個 element 都有一句話的描述：person、software system、container、component 與 deployment node。
- 每個 container 與每個 component 都有 technology。
- 每個 person、software system、container 與 component 都有 key 為 `source` 的 `properties` 區塊，值是 model.yaml 中它那一項的 `source`：`properties { "source" "scripts/fetch_report.py" }`。
  deployment node 沒有。
- 使用者選擇不要 Deployment view 時，software system 還有值為 `none` 的 property `deployment`。
- relationship 寫成動詞片語。
  兩台機器之間，把協定放在最後一個加引號的字串中：`a -> b "Reads the settings" "HTTPS"`。
  絕不把協定放進動詞片語。
- 從 person 到 system 的 relationship 通常不帶協定。
  只有在協定能給出動詞片語給不了的資訊時才加。
  絕不只為了讓 `inspect` 的一項 finding 消失而補上協定。
- 描述、動詞片語、view 的標題與註解都用英文。
- 給 app 不擁有的每一個 system 加上 tag `"External System"`，字一模一樣。
- `styles` 區段為 tag `"External System"` 寫一個條目：`background #999999` 與 `color #ffffff`。
  model 有帶 tag `"Database"` 的 container 時，為它加一個條目：`shape cylinder`。
  其他所有顏色與形狀都由 theme 給出。

### Updating a Workspace File

- workspace.dsl 已經存在時，它有的 id 的 element，保留它在那裡的名稱。
  使用者可能已經給這個 element 取了 RSDC 用的名稱，讓 RSDC 和它嵌入的 view 一致。
- 原始碼沒給部署時，已有的 workspace.dsl 的 deployment environment 留下，它的 software system 的 property `deployment` 也留下：那是使用者在先前的執行中給的。
- workspace.dsl 的 element 沒有 property `source` 時，是舊版 c4 從 RSDC 畫了它：它的部署不留下，因為它以原始碼不給的 id 指稱各個 container。
- 其餘全部再從 model.yaml 來：描述、technology、source、relationship 與 view。
- `check_dsl.py --previous` 列出改了什麼：新增、刪除與改名的 element，以及新增與刪除的 relationship。

### Themes

- 只以 raw GitHub URL 指稱 theme。
  絕不使用 `theme default` 或光禿禿的 theme 名稱，因為它們無法解析。
  絕不寫 theme 檔案。
- 預設的 theme 是 `https://raw.githubusercontent.com/structurizr/themes/master/default/theme.json`。
- 雲端上的部署使用 `themes <default theme URL> <cloud theme URL>`。
  雲端 theme 的 URL 是 `https://raw.githubusercontent.com/structurizr/structurizr/v2026.09.19/structurizr-themes/<directory>/theme.json`。
  `<directory>` 是 `amazon-web-services-2025.07`、`microsoft-azure-2025.11`、`google-cloud-platform-2025.09`、`oracle-cloud-infrastructure-2023.04` 或 `kubernetes`。
  使用 release tag，絕不用 `main`。

### Views

- 依這個順序、以這些 key 寫 view：
  - `SystemContext`：software system 的 system context view。
  - `Containers`：software system 的 container view。
  - `Components-<container>`：每個有 component 的 container 的 component view，帶 container 的 id，例如 `Components-scripts`。
  - `Dynamic-<component>-<action>`：每個動作的 dynamic view，帶動作開始的 component 的 id，以及它在頁面中控制項的 id，或打開頁面時的 `load`，例如 `Dynamic-index-fetchForm`。
  - `Deployment-<environment>`：每個 deployment environment 的 deployment view。
- dynamic view 以 software system 為範圍，所以每個 step 都在兩個 container 之間，或在一個 container 與一個 person 或 external system 之間。
  每一個 step 都是 model 有的 relationship，或 Structurizr 依 component 之間的 relationship 顯示的 relationship。
  同一個 container 中兩個 component 之間的呼叫，不是 step。
- 在 deployment view 中，container 之間的 relationship 來自 model。
  不要在 deployment node 之間再寫一次。
  只寫 model 沒有的 relationship。
- 在雲端上，給每個 deployment node 加上雲端 theme 一模一樣的 tag，例如 `Amazon Web Services - Region` 或 `Amazon Web Services - Fargate`。

### Before the Run Ends

- `validate` 給出 `OK`，而且這次執行說出 `inspect` 的每一項 finding。
- `inspect` 對從 person 到 system、container 或 component、沒有 technology 的 relationship 所報的 finding，是預期中的。
  說出它，並讓那個 relationship 維持原樣。
- software system 有 container 但沒有 documentation 的 finding，也是預期中的：RSDC 記錄這個 app，而這個 model 不讀它。
  說出它，不要加 `!docs`。
- software system 有 container 但沒有 decisions 的 finding，也是預期中的：本 skill 不寫 ADR。
  說出它，不要加 `!adrs`。
- 每個 person、software system、container 與 component 都有它的 source：`check_dsl.py` 把沒有的列為 `no_source`。
- 從 workspace 的匯出計算每個 view 的 element 與 relationship 數目，不要估計。
