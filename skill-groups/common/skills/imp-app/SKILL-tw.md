---
name: imp-app
description: >-
  從一段散文建出一個本機的 web app 或 dashboard——一個 Node 伺服器，
  真正的工作由一個 Python kernel 完成，兩邊都只用標準函式庫，並由單一一份 `app.config.json` 設定——
  再帶著它走完七個 command：
  `vibe` 直接從散文建造與修改這個 app；`reverse` 從原始碼與活著的頁面推導出它的文件——
  一份 RSDC design pair 與一份 wireframe pair，各有英文與繁體中文；`update` 只改程式碼，讓使用者試用；
  `doc` 接著把這些改動寫進文件；`test` 先跑 unit tests，再在瀏覽器裡驅動頁面；
  `start` 啟動這個 app 並說出它在哪裡；`deploy` 把它複製到它的 target list 裡的某個 target。順序是單向的：
  第一次 `reverse` 關上 `vibe`，第一次 `update` 或 `doc` 關上 `reverse`。
  `reverse` 與 `doc`（只在 macOS 與 Linux 上）畫出 C4 model，並留下 Structurizr local 在跑。每個 app 保有一份 MD report、
  一個 Checkpoint Dir 與一份 run record，都由每一個 command 往後追加，
  另外還有 app dir 裡的 lifecycle record `.imp-app.json`，由它強制這個順序。
---

本文件為 [SKILL.md](skill-groups/common/skills/imp-app/SKILL.md) 的繁體中文版；真正會執行的是 SKILL.md，任一份改了某節，另一份必須在同一次執行中、以相同編號一起改。

# TERMINOLOGY

每個 skill 都以相同的定義使用這些 term。

- **`run step N`** — 放在 prompt 結尾、用來識別某一個 step 的選擇子。
- **Run Number** — 一次執行的編號，`{yymmdd}.{N}`。
  `{N}` 是這個 skill 在那一天執行的序號，從 1 開始。
- **Working Dir** — 一次執行所用的目錄，存放這次執行所有的 working data：它的 step file、資料檔與暫存檔。
  這個 skill 的 Working Dir 是 Checkpoint Dir，**CONFIGURATION** 列出它。
  skill 不移除它。
- **Checkpoint Dir** — 位於 workspace 根目錄 `checkpoints\` 的 Working Dir。
- **Step file** — Working Dir 裡的 `step_{N}.yaml`。
  每個 step 都把它的輸出寫在那裡。
  因此，後續的 step 讀取這些輸出，而不必再算一次。
- **Run record** — 記錄一次執行中每個 step 所用時間與 model 的檔案。
  分析一個 skill 的效率時會用到它。
- **Handoff file** — 一次執行為另一個 skill 產生的檔案，放在 `handoff\`。
- **MD report** — skill 寫進 wiki vault 的 Markdown 報告，放在以該 skill 命名的資料夾中。
  它在各節結果之上帶有標準表頭（Skill、Run record、Created、Updated、Prompt）。

# DEDICATED TERMINOLOGY

只有本 skill 使用的 term。

- **app dir** — prompt 在它第二行指名的目錄，例如 `artifacts\InvCov`，相對於 workspace 根目錄，位於 wiki vault 之外。
  它是這個 app 住的地方，而且從第一次 **vibe** 起，它就是那個 app 的**原始碼**，不是建置產物。
- **app name** — **app dir** 路徑的最後一段，去掉結尾的 `-app`，拼法完全照那個目錄怎麼寫（`artifacts\InvCov` 得到 `InvCov`，`artifacts\redfish-test-app` 得到 `redfish-test`）。
  它為 **MD report** 與 **design pair** 命名，而每一次執行的 `step_0.yaml` 都帶著它，於是 **session resolver** 找得到同一個 app 的那些執行。
- **command** — prompt 第三行的那個字：**vibe**、**reverse**、**update**、**doc**、**test**、**start** 或 **deploy**。
  一次執行剛好一個，而它決定哪一個 step 會執行。
- **lifecycle** — `vibe` → `reverse` → `update` 這個單向順序，之後 **update** 與 **doc** 輪流，一次一個 **cycle**，而 **test**、**start** 與 **deploy** 一旦有程式碼，在任何時點都可用。
- **cycle** — 下一次 **doc** 之前的那些 **update** 輪次，從上一次 **doc** 起，在第一次 **doc** 之前則從第一次 **update** 起：使用者用 **start** 試用每一輪，一再要求 **update**，直到改動是原本的意思，然後執行 **doc**。
- **lifecycle record** — `{appDir}\.imp-app.json`，承載 **phase**、一個 `history`（每一筆帶時間戳記），以及 **code hashes**。
  它住在 **app dir** 裡而不是住在 Checkpoint Dir 裡，因為 **lifecycle** 跨越多次執行，而一份每次執行各一份的檔案會忘記它。
  這個 app 從不讀它。
- **phase** — **lifecycle record** 承載的最後一個會改變狀態的 **command**：`vibe`、`reverse`、`update` 或 `doc`。
  **test**、**start** 與 **deploy** 什麼都不改，因此永遠不會改它。
- **adopted** — 第一個 **command** 對它執行時就已經有程式碼、卻沒有自己的 **lifecycle record** 的 **app dir**。
- **vibe** — 直接從散文建造與修改這個 app、中間不擺任何文件的那個 **command**。
- **reverse** — 結束這場 **vibe** coding 的那個 **command**：它讀這個 app 自己的原始碼與它正在跑的頁面，並從它們寫出 **app documents**。
- **update** — 只改一個已經有文件的 app 的程式碼、不改其他任何東西的那個 **command**：一個 **cycle** 的一輪。
  它要多少個 prompt 就重複多少次，而 **app documents** 一直落後於程式碼，直到 **doc**。
- **doc** — 把程式碼自 **code hashes** 記下以來改了什麼——一個 **cycle** 的那些 **update** 輪次，以及任何在這個 skill 之外做的手工編輯——寫進 **app documents**，然後重新記下 **code hashes** 的那個 **command**。
  它也接受一項沒有任何程式碼改動承載的文件改動。
- **test** — 追問這個 app 對不對的那個 **command**，分兩個半邊：先 **unit tests**，再 **UI test**。
- **start** — 啟動 **app dir** 裡已經有的東西、確認它有回應、說出它在哪裡，然後停下的那個 **command**。
  它是給想**用**這個 app 的讀者的。
- **deploy** — 把這個 app 送到某個 **target** 的那個 **command**。
- **the app** — 這個 skill 建造出來的東西：一個以 `node server.js` 啟動、自我完備的目錄，它真正的工作由 **python kernel** 完成，兩邊都只用標準函式庫。
- **fixed shape** — 這個 skill 寫出來的每一個 app 都有的那個版面，無論它的需求要求什麼。
  一個 **command** 改的是這個 app 做什麼，絕不是這個：
  - `server.js` 在根目錄，只用 Node 標準函式庫，它的 `listen` 擺在 `require.main === module` 後面，於是 require 這個檔案不會啟動任何東西。
  - `app.js` 在它旁邊——就是 **mountable handler**。
  - **python kernel** 在 `scripts\` 底下。
  - `public\`，存放伺服器按名稱提供的那個頁面：標記、樣式與行為分成各自的本地檔案，而且這個頁面送出的每一個位址都寫成**相對於它自己**——`./api/x` 與 `./app.css`，絕不是 `/api/x` 與 `/app.css`。
  - **app config** 在 `server.js` 旁邊。
  - 一條 `/healthz` 路由，回答這個 app 在啟動時解析出了什麼——它讀到的值、它找到的 **python kernel**、組裝的時間——而且不含任何機密。
  - **unit tests** 在 `tests\` 底下。
  - 一份 `start.cmd` 與一份 `README.txt`，於是這個資料夾對一個沒參與過這場對話的人也是跑得起來的。
- **python kernel** — `{appDir}\scripts\` 底下的 Python，只用標準函式庫，由伺服器衍生並轉送到頁面。
- **app config** — **app dir** 的 `server.js` 旁邊那份 `app.config.json`，也是這個 app **唯一**會讀的檔案。
  伺服器或 **python kernel** 否則就得向這個 skill 索取的每一個值都承載在這裡，這正是讓這個資料夾可以被複製到某個 **target** 並在那裡原封不動跑起來的原因。
- **mountable handler** — `server.js` 旁邊的 `app.js`，匯出 `createApp(options)` 並回傳伺服器原本會用來監聽的那個 `(req, res)` 函式。
  它是這個 app 被自己以外的東西提供服務的方式：一個 hub require 它、呼叫它一次，然後在自己的某條路徑底下替這個 app 回應。
  擁有一個通訊埠與回應請求是可以分開的，而只有前者才是關於擁有一個位址。
- **unit tests** — `{appDir}\tests\` 底下的測試，只用標準函式庫：**python kernel** 用 `unittest`，伺服器用 `node:test`。
  它們是這個 app 的一部分，不是這個 skill 的一部分，於是它們在什麼都沒安裝的機器上也跑得起來。
  只有兩種命名會被發現、其他都不會——`tests\test_*.py` 與 `tests\*.test.js`——因為一個沒有任何東西會去跑的測試檔案，讀起來跟一個通過了的測試檔案一模一樣。
- **UI test** — **test** 被判斷的那半邊：在一個真正的瀏覽器裡驅動這個頁面，並對照 **wireframe pair** 一個元素一個元素地讀它。
  抓取標記不算是一次。
- **playwright-cli** — 在真正的瀏覽器裡驅動頁面的 skill；它執行 `playwright-cli` 這個程式。
- **app documents** — **design pair** 與 **wireframe pair** 合起來，放在 `{appDir}\docs\` 底下。
  **reverse** 寫出它們、**doc** 修改它們，而且從第一次 **reverse** 起，是它們、而不是 prompt 的歷史，說出這個 app 必須是什麼。
- **design pair** — `{appDir}\docs\{app name}-RSDC.md` 與它的繁體中文 twin `{app name}-RSDC-tw.md`。
  依 **RSDC standard** 寫成，它們決定*這個 app 必須是什麼*。
- **RSDC** — Requirements、Specification、Design、Coding：一份 **design pair** 文件的四個部分，依這個順序。
- **wireframe pair** — `{appDir}\docs\Wireframe.md` 與它的繁體中文 twin `Wireframe-tw.md`。
  它們是這個頁面的元素清冊——每一個面板、控制項、表格欄位與 **visibility state**——是從**正在跑的**頁面讀下來的，而不是從標記寫出來的。
  這一對擁有那份清冊：其他任何地方都不再重述它。
- **visibility state** — 頁面上在某件事發生之前隱藏的部分，以及什麼讓它出現。
- **document templates** — 這個 skill 裡的 `assets\Wireframe-tmp.md`，以及 **gen-rsdc-app** 寫 **design pair** 所依的 design template `RSDC-App-tmp.md`。
  它們擁有一份 **app document** 的**形狀**——它帶著哪些編號的章節、每一節放什麼——於是相隔一年寫出文件的兩個 app 可以用同一種方式讀。
  step 指向它們，絕不重述那份章節清單。
- **RSDC standard** — **design pair** 所依循的章節職責規範：四個部分各自回答哪一個問題，以及各自不得向後取用什麼。
  **document templates** 帶的是它的形狀，它帶的是理由。
- **gen-rsdc-app** — **reverse** 用來從這個 app 的原始碼寫出 **design pair** 的 skill。
  它不改任何程式碼，只留下 **c4 skill** 的 Structurizr local 在跑，並交回它寫了什麼。
- **component** — 這個 app 裡一個可實作、且只有一項工作的部件：伺服器、**mountable handler**、某一個頁面、**python kernel** 的某一個進入點。
  這些 components 就是 **gen-rsdc-app** 讓 **c4 skill** 畫出的 C4 model 的 components。
- **verification obligation** — **design pair** 的 Coding 部分中，Verification Obligations 的一列：一個主張、它證明的規則、證明它的觀察與由誰來做——或標 *not verified*。
  這些列是這個 skill 對「已證明」唯一的定義。
- **prompt log** — 每一次 **vibe**、**update** 與 **doc** 的要求、它改了什麼、以及那次改動是怎麼被證明的，依序留下的記錄。
  它跨越多次執行留在 `{appDir}\docs\Prompts.md` 裡，而每一次執行的輪次也在那個 step 的 step file 裡——那是*為什麼*這個 app 長成這樣的歷史，而那是程式碼無法顯示的。
- **code files** — **app dir** 裡構成這個 app 的檔案：`server.js`、`app.js`、**app config**、`start.cmd`、`README.txt`，以及 `public\`、`scripts\` 與 `tests\` 底下的每一個檔案，但不含 Python 執行時留在那裡的 `__pycache__\`。
  **app documents**、**lifecycle record** 與這個 app 自己的資料都不是程式碼。
- **code hashes** — 每一個 **code file** 的 hash，連同時間，以及 **app dir** 在一個 git work tree 裡時的 commit，存放在 **lifecycle record** 裡：**app documents** 上一次跟上程式碼時，程式碼是什麼樣子。
- **repaint test** — 把一個陳述分派到兩對文件之一的規則：一個在頁面換顏色時仍然為真的陳述，屬於 **design pair**，是某個編號的章節被修改或新增；一個那時會不再為真的陳述，屬於 **wireframe pair**，跟它所描述的那些元素放在一起。
  所以這個 app 做什麼、一個值對讀者*意味*什麼、以及一項改動的代價是什麼，都是 **design pair**；顏色、hover、字體與這個頁面的元素清冊是 **wireframe pair**。
  「這個頁面顯示什麼」橫跨兩者，這正是為什麼那道測試是那個陳述的措辭、而不是它的主題。
- **target** — 這個 app 被送達的某個目的地，在 prompt 第四行指名，並透過 **target list** 解析。
  它是這個 app 在別處的一份副本，絕不是第二份原始碼。
- **target list** — **skill config** 的 `targets` **清單**：一筆項目對一個目的地，每一筆承載一個 `name`、程式碼**在那台機器上**要去的 `appDir`，以及那些在那裡為真、而在 **app dir** 裡為假的 **app config** 值。
  一個 **target** 就是這同一個 app 在別處，所以一筆項目只說出關於那個別處有什麼不同。
- **skill config** — 這個 skill 裡的 `assets\config.yaml`，承載 **target list**。
- **session resolver** — 這個 skill 的 `scripts\` 裡的 `resolve_session.py`。
  它在第一個 **command** 時為這個 app 取得 Run Number，並在之後每一次呼叫時重新開啟這個 app 的一次執行——使用者指名的那一次，否則就是最新的那一次——於是同一個 app 的兩次呼叫不可能落在不同的目錄裡。
- **test runner** — 這個 skill 的 `scripts\` 裡的 `run_tests.py`。
  它發現並執行 **unit tests**，並印出一份 JSON 結果。
  它是這個 skill 的工具，不是這個 app 的一部分。
- **deploy tool** — 這個 skill 的 `scripts\` 裡的 `deploy_app.py`。
  它透過 **target list** 解析一個 **target**，並把這個 app 送到它那裡。
- **code hasher** — 這個 skill 的 `scripts\` 裡的 `code_hashes.py`。
  它把 **code hashes** 記進 **lifecycle record**，並拿 **code files** 跟它們比對：自那時以來哪些被改了、哪些被新增、哪些被刪掉，以及 **app dir** 在 git 裡時的 diff。
- **RSDC Checker** — 共用的 `check_rsdc.py`：一個程式能對一份 **design pair** 做的那些檢查，以及加上 `--c4` 時，**design pair** 與這個 app 的 C4 model 的比對。
- **c4 skill** — 共用的 `c4` skill：它從一個 app 的原始碼畫出它的 C4 model，寫進 `{appDir}\docs\c4\`，並讓 Structurizr local 在它上面繼續跑。
- **server origin** — `http://127.0.0.1:{port}`，其中的通訊埠是 **app config** 的 `port`。
- **target origin** — 對一個 **target** 的同一件事：那個目的地自己的 **app config** 所承載的主機與通訊埠。

# CONFIGURATION

本 skill 在一次執行中所使用的值。
底下每一條路徑都是這個 skill 的常數；關於正在處理的那個 app 的一切，都從 prompt 指名的 **app dir** 讀進來。

執行時讀取或執行的輸入與工具：

- **Workspace configuration** — workspace 根目錄的 [config.yaml](config.yaml)。
- **document templates** — `{skillGroups.common}\skills\gen-rsdc-app\assets\RSDC-App-tmp.md` 與 `{skillGroups.common}\skills\imp-app\assets\Wireframe-tmp.md`。
- **gen-rsdc-app** — `{skillGroups.common}\skills\gen-rsdc-app\SKILL.md`。
- **RSDC standard** — `{skillGroups.common}\references\RSDC-Standard.md`。
- **skill config** — `{skillGroups.common}\skills\imp-app\assets\config.yaml`。
- **session resolver** — `{skillGroups.common}\skills\imp-app\scripts\resolve_session.py`。
- **test runner** — `{skillGroups.common}\skills\imp-app\scripts\run_tests.py`。
- **deploy tool** — `{skillGroups.common}\skills\imp-app\scripts\deploy_app.py`。
- **code hasher** — `{skillGroups.common}\skills\imp-app\scripts\code_hashes.py`。
- **RSDC Checker** — `{skillGroups.common}\scripts\check_rsdc.py`。
- **c4 skill** — `{skillGroups.common}\skills\c4\SKILL.md`。
- **shared report rules** — `{skillGroups.common}\rules\report-md-rules.md` 與 `{skillGroups.common}\rules\run-data-rules.md`。
- **referenced notes** — 需求所指名的 wiki 筆記，在 `{wikiDir}\write-note\` 底下。
- **gen-rsdc-app handoff file** — `handoff\gen-rsdc-app\{yymmdd}.{N}.md`，由 **reverse** 讀回。
- **configs of other skills** — `skillGroups` 各根目錄底下每個 skill 的 config，第一次 **vibe** 會搜尋其中是否有對 **app dir** 的宣告。
- **Node** — `PATH` 上的 `node`，用來啟動 app。
- **playwright-cli** — `{skillGroups.external}\skills\playwright-cli\SKILL.md`。

一次執行的 working data，執行結束後沒有人、也沒有 skill 讀它：

- **Working Dir** — Checkpoint Dir，`checkpoints\imp-app\{yymmdd}.{N}\`，其中 `{yymmdd}.{N}` 是對那個 **app dir** 執行的**第一個** **command** 取得的 Run Number：step file、資料檔、探測、**playwright-cli** 存在 `.playwright-cli\` 的 snapshot、**RSDC Checker** 存在每次 **doc** 的 `doc-{K}\c4-export\` 裡的 C4 model export，以及 **app dir** 在其中 `{app}-copy-{K}\` 的那些拋棄式副本。

最後的輸出，人、另一個 skill 或之後的分析會讀它：

- **Run record** — `database\skill-runs\imp-app\{yymmdd}.{N}.yaml`，帶著同一個 Run Number。
- **MD report** — `{wikiDir}\imp-app\imp-app-{app}-{yymmdd}.{N}.md`，其中 `{app}` 是 **app name**，Run Number 是 Working Dir 的那一個，而 `wikiDir` 來自 workspace 的 [config.yaml](config.yaml)（在 Step 0 解析）——絕不把 wiki 根目錄寫死。
  它的 **Run record** 欄位給出 run record 的路徑。
- **lifecycle record** — `{appDir}\.imp-app.json`。
- **app documents** — `{appDir}\docs\`。
- **prompt log** — `{appDir}\docs\Prompts.md`。

# MUST FOLLOW

- **文件決定程式碼是什麼——從 `reverse` 起，在 cycle 與 cycle 之間。**
  **vibe** 是唯一被允許寫出沒有任何東西描述的程式碼的 **command**，因為在一開始還沒有東西可以描述，而那時寫出來的設計會是一份對猜測的描述。
  **reverse** 結束那件事，而在它之後，一項改動是一個 **cycle**：在它裡面，程式碼先行，使用者藉由試用這個 app 來判斷它；**doc** 把它收尾，從那時起文件再次做決定——與它們不一致的實作，才是該改的。
  **doc** 在寫設計之前，先寫一項改動是為了什麼、它的代價是什麼，以及一輪試過、使用者否決的每一個替代方案：一份只描述程式碼的設計是一份逐字稿，對下一位讀者一文不值。
- **lifecycle 只往一個方向走，而每一道門都在身後關上。**
  一旦 **lifecycle record** 承載了一筆 `reverse`，**vibe** 就對那個 **app dir** 永遠被拒絕；一旦它承載了一筆 `update` 或一筆 `doc`，**reverse** 也一併被拒絕。
  - **那件事的代價值得指名。**
    在第一次 **update** 之後，就沒有重新推導文件這條路了：每一次文件改動都由 **doc** 對著 **app dir** 自己的檔案手工做。
    那是刻意的——一份從原始碼重新推導出來的設計，會刪掉的恰恰是原始碼無法顯示的東西：一項被接受的代價、一個被否決的替代方案、一筆被記下的缺陷。
    **reverse** 可用的期間，剛好就是文件還沒有任何屬於自己的東西可以失去的那段期間。
- **如果程式碼在文件上一次跟上它之後動過了，在每一個 command 都說出來。**
  **code hasher** 拿 **code files** 跟 **code hashes** 比對：開著的 **cycle** 裡的一輪 **update** 是一個原因，在這個 skill 之外做的手工編輯是另一個。
  **doc** 把兩者都寫進文件；在它寫之前，文件描述的是一個已經不在那裡的 app。
- **每一份文件都是一對，而兩個半邊一起移動。**
  在 `{app name}-RSDC.md` 裡寫下或改過的一節，要在同一次執行中、以相同編號在 `{app name}-RSDC-tw.md` 裡寫下或改過；**wireframe pair** 帶著同一條規則。
  兩份漂移開的檔案不再說出這個 app 是什麼；它們是在為它爭論。
- **繁體中文 twin 的每一個標題都保留英文**——一個字元一個字元照它的來源怎麼寫——於是兩份可以並排閱讀，而審閱者一眼就能看出沒有東西漏掉。
  檔名、路徑、config 鍵、step file 欄位名稱與 glossary 用詞同樣保持原樣；被翻譯的是圍繞它們的散文。
- **app documents 絕不指名這個 skill、某個 command，或它的任何工具。**
  一份指向產生它的那套程序的設計，是循環定義的一半，而且不留下單一來源。
  一份文件在不指名它勝過誰的情況下陳述它自己的權威：*任何與本文件不一致的實作，該改的是實作*。
- **Node 提供服務並衍生行程；python kernel 做決定。**
  伺服器完全不解析領域。
  一個長出了領域規則的伺服器，是邊界擺錯了位置——去移動那條邊界，而不是把那個值穿過去。
- **這個 app 在沒有任何 skill 在場時必須照樣運作。**
  使用者例行做的每一件事都能從它的頁面到達，只用 Node 與 Python 標準函式庫——不 `npm install`、不 `pip install`、沒有套件、沒有 CDN、載入時不抓字型。
  skill 存在是為了建造與修改這個 app，不是為了操作它。
  - **skill config** 不隨這個 app 出發，所以一個在自己旁邊找不到 `config.yaml` 的 component 把那當成**正常，不是致命**：在 **app dir** 裡與在某個 **target** 上都沒有這份檔案，而它原本會讀到的每一個值，早就在 **app config** 裡或在它的命令列上了。
- **這個 app 是生產程式碼，無論它是怎麼被寫出來的。**
  命令列上不放機密——一份行程清單是每一個其他行程都讀得到的，所以密碼要嘛經由 **stdin** 到 Python，要嘛就不到。
  不拿瀏覽器給的主機、路徑或 URL 未經檢查就用：由這個 app 決定、並在 **python kernel** 裡再強制一次的白名單，才是讓伺服器不變成通往它背後網路的中繼的東西。
  把每一個到達頁面的值都轉義。
  **絕不為了讓某個 command 過關而放寬其中任何一條**——如果某道防護擋住了某個改動，那個改動就是錯的；把這件事說出來，並提出不是那樣的版本。
- **新的值屬於 app config；新的行為屬於 python kernel。**
  如果一項改動可以用加一個鍵而不是加一個分支來完成，就加那個鍵——那正是讓下一次改動根本不需要這個 skill 的東西。
- **每一個 app 都是可被 mount 的，而那件事的兩個半邊從第一版就寫進去。**
  兩個半邊都在 **fixed shape** 裡：`listen` 有防護的 `server.js` 與它旁邊的 **mountable handler**，以及頁面相對於自己的位址。
  一個由伺服器*產生*、深在好幾層路徑底下的頁面，會自己算回去，而不是假設自己在根目錄。
  - 這件事是擺在 **fixed shape** 裡、而不是等某個 hub 出現時才加上，因為**兩種失敗在閱讀中都看不見**。
    一個沒有防護的 `listen` 只有在這個檔案被 require 時才顯現；一個絕對位址只有在這個 app 被掛在某條路徑底下提供服務時才顯現——兩者都發生在別人開始依賴它的那一刻。
    事後改造一個 app 是一個下午、兩種語言的文件改動；一開始就寫對只要十幾行。
- **app dir 就是原始碼，裡面沒有任何東西是建置產物。**
  沒有任何 **command** 會從別的東西重新產生 **app dir**，而一次 **deploy** 是從它往外複製、絕不複製回它裡面。
  坐在某個 **target** 上的是副本；坐在 **app dir** 裡的才是這個 app。
- **在那個能抓到某項改動缺席的 unit test 存在之前，那項改動都還沒完成。**
  **vibe** 與 **update** 各自在與改動同一輪裡寫出它。
  一輪有改動而沒有測試的，記錄為**未證明**，不是完成。
- **`test` 有兩個半邊，而被檢查的那半邊不等於這個 step。**
  每一個 **unit test** 在一個沒有人用得下去的頁面上都會通過，那正是 **UI test** 存在的全部理由。
  一次只報告 unit 結果就停下的 **test** 並沒有做完。
  一次找到**零**個測試的執行就報告零——絕不報綠燈——而且每一個沒有任何測試提到過的原始檔都會被指名，每一個命名成兩個 runner 都不會發現的測試檔案也一樣。
- **UI test 是被驅動出來的，不是被讀出來的。**
  是在真正的瀏覽器裡的即時 DOM，不是標記檔案，而且 **wireframe pair** 記下的每一個 **visibility state** 都在被判斷之前先到達過。
  一個沒有人打開過的狀態是猜測，而一個狀態碼不是一種外觀。
- **`test`、`start` 與 `deploy` 不改 app dir 裡的任何東西。**
  前兩者之中任何一個發現缺陷時**指名它並停下**；修它是一次 **update**，或在 **vibe** 還開著時是一次 **vibe**。
  **deploy** 唯一寫進 **app dir** 的，是它自己那筆 **lifecycle record**。
- **`vibe`、`reverse`、`update` 與 `doc` 不留下一個正在跑的 app 伺服器。**
  寫與驗證是分開被要求的，因此一次疊代不必被收取一道沒有人現在想要的審閱的代價。
  所以這四者各自在結尾說出它**沒有**觀察到什麼，並指名 **test** 或 **start**。
- **一個 target 由 registry 指名，絕不由 prompt 裡的某條路徑指名。**
  prompt 裡的路徑是未經審閱、卻會抵達某個檔案系統的輸入——而那可能是別人的。
  **target list** 才是那份已審閱清單，而一個不在裡面的 target 是一次停下、說出要加什麼，不是一次猜測。
  **指名一個也不是選擇性的**：一次沒有指名任何 target 的 **deploy** 會被拒絕並列出那些名稱，而 `all` 才是要求每一個的方式。
  寫到別人的機器上不是預設。
- **一次執行一個 app dir。**
  這個 **command** 剛好套用在一個 **app dir** 上。
  一次執行絕不處理兩個，而且當 prompt 沒有指名任何一個時，絕不退而取「唯一的那個」——它會問。
- **絕不把某個 app 寫死。**
  任何 **app name**、**app dir** 路徑、通訊埠、標題、端點或 **target** 都不得出現在這個檔案裡、**document templates** 裡，或這個 skill 的工具裡。
  prompt 指名 **app dir**；**skill config** 指名 **targets**。
- **除了 `test` 與 `start`，每一個 command 都往 lifecycle record 追加。**
  **test** 與 **start** 不改 **app dir** 裡的任何東西，所以它們讓 **phase** 維持原樣，閘門也沒有它們的東西可讀。
  一個改了 **app dir** 卻沒有把自己記下的 **command**，會把 **phase** 留給下一次執行去猜，而上面那道閘門的可靠程度，就等於它讀到的東西的可靠程度。
- **一個 app 的每一份輸出都帶著同一個 Run Number**——每個 app 一份 Working Dir、一份 run record 與一份 **MD report**，由第一個 **command** 編號，並由之後每一個往後追加。
  **app dir** 本身**不帶編號**：它是當前的那個 app，而為它編號會在讀者預期只有一個資料夾的地方留下一長串 stale 副本。
- **MD report 每個 app 建立一次，此後都是往後追加。**
  **shared report rules** 裡的建立規則，在檔案已存在時會清掉表頭以下的一切；那條適用於一次*新的*執行，而這裡後來的一個 **command** 屬於*同一次*執行。
  所以在之後的呼叫裡，刷新表頭的 **Updated** 欄位並**追加**新的一節——絕不清掉本文，因為那是更早的那些 **command** 做了什麼的唯一記錄。
- **同一次執行後來的 command 延續這次執行。**
  它保留 Run Number、寫入自己的 `prompt`，並照 run-data-rules.md 對重新開始一次執行的 `run step N` 所說更新 run record。
  同一個 app 的新執行，只在使用者要求時才取得，方法是對 **session resolver** 加上 `--new`。
- **`reverse` 與 `doc` 只在 macOS 與 Linux 上跑。**
  兩者都讓 **c4 skill** 畫 C4 model，而它只在 macOS 與 Linux 上跑。
- 逐一執行 workflow 的每個 step，並顯示每個 step 的編號。
- **遵守 `run step N` 選擇子**：執行 Step N，然後停止。
  不要執行後續的 step。
- MD report 的表頭與形狀，遵守 [report-md-rules.md]({skillGroups.common}/rules/report-md-rules.md)。
- Run Number、step file、run record 與一次執行的 Working Dir，遵守 [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md)——每一次探測、每一份 **app dir** 的拋棄式副本與每一份被擷取下來的輸出，都放進 Working Dir。
- **design pair** 各章該寫什麼、不得向後取用什麼，遵守 **RSDC standard**，[RSDC-Standard.md]({skillGroups.common}/references/RSDC-Standard.md)；某段內容該放哪一章有爭議時，以它為準。
- **Working Dir 裡的每一份檔案都只有一個寫入它的 step。**
  產生資料檔的 step 會寫出整份檔案，而且只有那個 step 會改動它。
  後續做出決定的 step，把決定寫進它自己的 step 檔。
  它不在另一個 step 寫的檔案中新增、修改或刪除任何鍵。
  即使後續 step 的決定取代了那份檔案中的資料，這條規則也同樣適用。
- 如果不只一個 step 寫進同一份資料檔，第一個 step 再執行一次時，就會抹掉其他 step 的資料。
  例如，一次 parser 修正或一次 `run step 1`，都會把整份檔案重寫一次。
  這會抹掉所有後續 step 的結果，而且沒有任何訊息告訴你。
- **一個會重複的 command 的 step file，每次呼叫增長一筆。**
  `step_1.yaml`、`step_3.yaml`、`step_4.yaml`、`step_5.yaml`、`step_6.yaml` 與 `step_7.yaml` 各自承載一份清單，由它自己的 step 讀出、追加一筆、再寫回去；`step_0.yaml` 只承載目前這一次呼叫。
- **這個 skill 的資料檔放在 Working Dir 裡，而且沒有一份會被寫兩次。**
  `{K}` 比那裡已有的最大 `{K}` 多 1，於是同一次執行後來的 **command** 保留更早一次的檔案，而 step file 裡的那一筆指名它寫出的檔案。
  - `unit-tests-{K}.json` — **test runner** 的結果，在 Step 4 每次 **test** 一份，在 Step 7 每次 **doc** 一份。
  - `deploy-{target}-{K}.json` — Step 6 裡 **deploy tool** 的清單，每次 **deploy** 的每一個 **target** 一份。
  - `code-diff-{K}.txt` — Step 7 裡 **code hasher** 寫出的 git diff，一個在 git 裡的 **app dir** 每次 **doc** 一份。
  - `doc-{K}/c4-export/` — Step 7 裡 **RSDC Checker** 的 C4 model export，每次 **doc** 一份。
- **lifecycle record 與 prompt log 依設計留在 app dir 裡。**
  它們是這個 app 跨執行的記錄，不是一次執行的資料，所以 run-data-rules.md 裡讓執行資料遠離它的原始碼的那條規則不適用於它們。
- **在這個 skill 結束之前，顯示 server origin、app dir、MD report 與 run record**——只顯示那四樣，並把每一樣都渲染成可點擊的 Markdown 連結。
  **server origin** 是一個 `http://` URL，就以它自己作為連結，而且只由啟動過伺服器的那些 **command** 顯示——**test**、**start**，以及一次能在它的 **target** 上把這個 app 啟動起來的 **deploy**，那一次會在旁邊顯示 **target origin**；**vibe**、**reverse**、**update** 與 **doc** 省略它，因為它們沒有留下正在跑的 app 伺服器。
  MD report 住在 vault 裡、在這個 workspace 之外，所以用 `obsidian://open?vault={vaultName}&file=<vault-relative-path>` URI 連結它（例如 `[imp-app-InvCov-{yymmdd}.{N}.md](obsidian://open?vault={vaultName}&file=imp-app/imp-app-InvCov-{yymmdd}.{N}.md)`）；**app dir** 與 run record 保持相對於 workspace、使用正斜線的目標（例如 `[{yymmdd}.{N}.yaml](database/skill-runs/imp-app/{yymmdd}.{N}.yaml)`）。
  - 每一次執行都要這樣做，只有一個 step 的執行也一樣。
    MD report 檔不在時，例如 `run step 0` 之後，只顯示 **app dir** 與 run record 的路徑。
    執行在 **session resolver** 寫出 run record 之前就停下時，不顯示任何路徑，並告訴使用者停在哪裡。

# Prompt Examples

## Prompt 1

```
/imp-app
artifacts/InvCov
vibe
Read InvDatabase/data and show each stock's coverage as one row.
Start it with node server.js. Do the real work in Python.
```

## Prompt 2

```
/imp-app
artifacts/InvCov
reverse
```

## Prompt 3

```
/imp-app
artifacts/InvCov
update
Add a 缺漏天數 column, and sort the table by it descending.
```

## Prompt 4

```
/imp-app
artifacts/InvCov
test
```

## Prompt 5

```
/imp-app
artifacts/InvCov
start
```

## Prompt 6

```
/imp-app
artifacts/InvCov
deploy
nuc-win
```

## Prompt 7

```
/imp-app
artifacts/InvCov
start
run step 0
```

## Prompt 8

```
/imp-app
artifacts/InvCov
doc
```

## Prompt 9

```
/imp-app
artifacts/InvCov
doc
Say in the Requirements why a day with no data counts as missing.
```

# Workflow

**command 安排這次執行的路由。**
Step 0 永遠執行，也是那道閘門被強制的地方。
Step 1 只為 **vibe** 執行、Step 2 為 **reverse**、Step 3 為 **update**、Step 4 為 **test**、Step 5 為 **start**、Step 6 為 **deploy**、Step 7 為 **doc**。

**沒有任何 command 同時改動這個 app 又判斷它。**
**vibe**、**reverse**、**update** 與 **doc** 以磁碟上的檔案結束，並且不留下正在跑的 app 伺服器；**test** 與 **start** 什麼都不寫進 **app dir**，**deploy** 除了它那筆 **lifecycle record** 以外，也什麼都不寫進那裡。
那道切分正是讓一次疊代只付它所改動的代價的東西，也正是讓一次執行不會暗示它檢查了它從未看過的東西的東西。
代價是一次 **vibe** 或一次 **update** 可以在這個 app 事後從未被提供服務的情況下結束——這件事被說出來，而不是被藏起來，而這也是使用者在 **doc** 把每一次 **update** 寫下來之前，先用 **start** 試用它的原因。

## Step 0 - Warmup

- 找出 `{python}`，也就是 workspace 根目錄的 `.venv` 裡的 Python。
  macOS 與 Linux 上它是 `.venv/bin/python`，Windows 上是 `.venv\Scripts\python.exe`。
  後面 step 的每個 script 都以 `{python}` 執行：這個 skill 的工具需要 `PyYAML` 來讀一份 config。
  每個指令都在新的 shell 裡執行，新的 shell 不會沿用另一個指令啟動的 `.venv`。
  workspace 沒有 `.venv` 時，停下來。
  請使用者照 `common` skill group 的 forge-setup.md 第 3 步建立它。
  **Node** 必須在 `PATH` 上，**Python** 也必須；檢查 `node --version` 有回應，`python3 --version` 或 `python --version` 也有回應，並把它們記下來。
  沒有任何東西要 `npm install`。

- 讀取 [config.yaml](config.yaml)，也就是 workspace 根目錄的設定檔，並找出這些值：
  - **`wikiDir`**：MD report 的根目錄。
    本 skill 的報告放進 `{wikiDir}\imp-app\`。
  - **`vaultName`**：`wikiDir` 路徑的最後一段，例如 `InvLlmWiki`。
    它是 Obsidian vault 的名稱，`obsidian://` 連結會用到它。
  - **`skillGroups`**：從群組名稱到其 skills 根目錄的對應表。
    本 skill 的目錄是 `{skillGroups.common}\skills\imp-app\`，**shared report rules** 在 `{skillGroups.common}\rules\` 中。
  - 把本 `SKILL.md` 中的每一個 `{python}`、`{wikiDir}`、`{vaultName}`、`{skillGroups.common}` 與 `{skillGroups.external}`，換成你找到的值。
    指令中與每一個連結目標中也要這樣做。
  - 如果 `config.yaml` 不存在，或缺少必要的鍵，就停止，並請使用者提供。
  - 只有 **test** 與 **reverse** 需要 `skillGroups.external`：它不在或是空的時，其他 **command** 照樣做。

- 這個 skill 不呼叫任何 API，也不需要自己的任何憑證。
  某個 **target** 可能需要一個才到得了；那屬於已經把它掛起來的那個東西與 **target list**，絕不屬於命令列。

- 執行 workflow 之前，確認下列 script 與檔案都在。
  - `{skillGroups.common}\skills\imp-app\scripts\resolve_session.py`
  - `{skillGroups.common}\skills\imp-app\scripts\run_tests.py`
  - `{skillGroups.common}\skills\imp-app\scripts\deploy_app.py`
  - `{skillGroups.common}\skills\imp-app\scripts\code_hashes.py`
  - `{skillGroups.common}\scripts\check_rsdc.py`
  - `{skillGroups.common}\skills\c4\SKILL.md`
  - `{skillGroups.common}\skills\gen-rsdc-app\SKILL.md`
  - `{skillGroups.common}\skills\gen-rsdc-app\assets\RSDC-App-tmp.md`
  - `{skillGroups.common}\skills\imp-app\assets\Wireframe-tmp.md`
  - `{skillGroups.common}\skills\imp-app\assets\config.yaml`
  - `{skillGroups.common}\references\RSDC-Standard.md`
  - `{skillGroups.common}\references\tw-keep-english.md`

- prompt 符合 **Prompt Examples** 中的某一個例子。
  **按位置**解析它，於是一行需求絕不會被誤當成一個參數：
  - **app dir** — 第二行，一條目錄路徑。
    沒有給就問；絕不自己挑一個。
  - **command** — 第三行：`vibe`、`reverse`、`update`、`doc`、`test`、`start` 或 `deploy`。
    任何其他字、或沒有字，都是一次停下，並依 **lifecycle** 順序列出這七個。
  - **target** — 只對 **deploy**，第四行：某一筆 **target list** 項目的 `name`，或用 `all` 表示每一筆。
    如果這一行缺了，就問並列出現有的名稱——指名不是選擇性的，所以絕不自己挑一個。
  - **requirements** — 對 **vibe**、**update** 與 **doc**，其餘每一行散文，以使用者自己的話**逐字**保留：每一行都是被要求的一件事，而每一行都會成為一筆 **prompt log**，改寫過就會失去那個要求。
    對 **doc**，它們是選擇性的，而每一行都是一項沒有任何程式碼改動承載的文件改動。
    對 **test**，其餘的散文行改為一個 **review focus**：要先看的東西。
    **reverse**、**start** 與 **deploy** 不接受任何一行，而它們其中之一上面出現散文，是一次停下、問的是原本想用哪一個 **command**。
  - **referenced notes** — 一行需求可能指名一份 wiki note（例如 `note-260824-Mo`）。
    在 `{wikiDir}\write-note\` 底下解析它，並在做任何其他事之前先讀它；它通常承載著散文只是點到為止的那些需求。
  - 結尾一個可選的 **`run step N`** 選擇器。

- 如果是 **test**，或是在 macOS 與 Linux 上的 **reverse**，而 `skillGroups.external` 不在或是空的，就停下，並請使用者在 `config.shared.yaml`（只給這台電腦用時，在 `config.local.yaml`）設定它；用 `npm install -g @playwright/cli@latest` 安裝程式，把那個套件的 `skills/playwright-cli/` 複製進那個根目錄的 `skills\`；再執行 `gen_config.py`；`npm root -g` 給出全域套件的目錄。

- 如果是 **test**，或是在 macOS 與 Linux 上的 **reverse**，檢查 **playwright-cli** skill 在那裡，而且照它的「Installation」一節，`playwright-cli` 這個程式有回應。
  缺了其中一樣就停下，並告訴使用者：用 `npm install -g @playwright/cli@latest` 安裝程式，再把那個套件的 `skills/playwright-cli/` 複製到 `{skillGroups.external}\skills\`，然後執行 `gen_config.py`，讓 `AGENTS.md` 的 skill 表列出它；`npm root -g` 給出全域套件的目錄。

- 從 **app dir** 推導出 **app name**，並在使用它們之中任何一個之前，把它與它所隱含的 **design pair** 檔名一起顯示出來；下面的 **session resolver** 給出 Working Dir 與 **MD report**。
  讓使用者可以覆寫它。

- **讀 lifecycle record 並強制那道閘門。**
  這是整個 **lifecycle** 所倚賴的那道檢查：
  - 如果 **lifecycle record** 在那裡就讀它，並從它取出 **phase** 與 `history`。
  - 一個有程式碼卻**沒有**記錄的 **app dir** 是 **adopted**：寫出記錄、以一筆指名現場發現了什麼的 `adopted` 為它的 `history` 開頭，並依磁碟上的東西設定 **phase**：已經有 **app documents** 就是 `reverse`，沒有就是 `vibe`。
    明白地說出這個 skill 並沒有寫出那裡的東西，所以關於 **fixed shape** 的任何事都不對它做假設。
  - 一個不存在、或是空的 **app dir**，只能是一次 **vibe**，別無其他。
    對它使用任何其他 **command** 都是一次停下，說出還沒有 app。
  - **vibe**：當 **phase** 不是 `vibe` 時就被拒絕——在一次 `reverse` 之後，或對一個原本就有 **app documents** 的 **adopted** app dir——說出這個 app 現在有文件了，而 **update** 才是它現在改動的方式。
  - **reverse**：需要程式碼。
    如果 `history` 裡任何地方出現 `update` 或 `doc` 就被拒絕——說出那些文件承載著原始碼無法顯示的決定，而重新推導它們會刪掉的恰恰是那些。
  - **update**：需要程式碼**與** **app documents**；如果文件不存在，說出要先執行 **reverse**。
  - **doc**：需要程式碼**與** **app documents**，和 **update** 一樣。
    **lifecycle record** 裡沒有 **code hashes** 時，就沒有 **cycle** 可寫：一次承載 **requirements** 的 **doc** 只寫那些，而一次不承載任何一行的 **doc** 是一次停下，說出第一次 **update** 會記下那些 hash。
  - 在 Windows 上的 **reverse** 與 **doc**：一次停下，說出 **c4 skill** 只在 macOS 與 Linux 上畫 C4 model。
  - **test**、**start**、**deploy**：需要程式碼。
    任何有程式碼的 **phase** 都可以。
    這三者從不因為 **lifecycle** 做過什麼而被拒絕——它們什麼都不改，所以沒有東西要那道閘門去保護。

- **拿程式碼跟 code hashes 比對**，無論是哪一個 **command**，只要 **app dir** 的 **lifecycle record** 承載著它們：每一個 **command** 都會說出文件何時落後於程式碼。
  - 例：`{python} {skillGroups.common}/skills/imp-app/scripts/code_hashes.py --app-dir artifacts/InvCov --compare`
  - 它印出自 **code hashes** 記下以來被改、被新增與被刪掉的 **code files**，以及文件是否落後於程式碼。
  - **對一個還沒有 code hashes 的 app 執行 `update` 時**，改用 `--record` 執行它，在任何東西改動之前：那開啟了這個 app 的第一個 **cycle**，而 **doc** 之後就是對著它找出改了什麼。

- **只對第一次 `vibe`**，檢查 **app dir** 的歸屬：在 `skillGroups` 的各個 skills 根目錄裡搜尋另一個 config 聲稱擁有同一個目錄的 skill。
  如果有，停下、報出兩位聲稱者，並問哪一個擁有它——兩個 skill 寫同一個目錄，正是一項改動在沒有任何 diff 的情況下消失的方式。

- 如果 **app dir** 有 **app config** 就讀它，取得通訊埠以及這個 app 從它解析出來的其他東西。
  檢查那個通訊埠是不是已經被占用：有回應通常表示更早一次執行的伺服器還活著，那沒問題——把這件事說出來，並且要嘛重用它、要嘛把它停掉，而不是再啟動一個綁不上去的第二個。

- **只對 `deploy`**，透過 **skill config** 的 **target list** 把 **target** 解析成它的目的地 `appDir` 與它自己的 **app config** 值；`all` 解析成每一筆項目，依這個檔案列出它們的順序。
  一個 registry 沒有承載的名稱，是一次停下並列出它有承載的那些名稱。

- 執行 **session resolver** 來解析這個 app 的執行，它以 deterministic 的方式擁有這件事，於是同一個 app 的兩次呼叫不可能落在不同的目錄裡。
  - 例：`{python} {skillGroups.common}/skills/imp-app/scripts/resolve_session.py --app InvCov --command vibe`
  - 它重新開啟這個 app 的一次執行——使用者指名、以 `--run {yymmdd}.{N}` 傳入的那一次，否則就是 `step_0.yaml` 帶著這個 **app name** 的**最新**那一次——並且只在完全沒有、或 `--new` 要求時，才取得一個新的 Run Number：對一個 **app dir** 的第一個 **command** 開啟這次執行，之後每一個都加入它，無論那是哪一個 **command**。
  - 新的 Run Number 依 run-data-rules.md 所說取得，而且 resolver 立刻寫出帶 `skill` 與 `run` 的 run record，於是另一次執行不可能拿到同一個編號。
  - 它找出這次執行所在的 workspace 的根目錄：`--workspace` 指名的目錄，否則就是從目前的目錄往上、`config.yaml` 含有 `skillGroups` 的最近一個目錄。
    它絕不從自己檔案所在的位置找出根目錄，因為一個 workspace 可以從另一個 workspace 就地讀取這個 skill。
    `--dry-run` 印出它會解析出什麼，而不寫任何東西。
  - 它印出一個 JSON 物件，承載 `workspace`、`app`、`run`、`checkpointDir`、`runRecord`、`mdReport`、`opened`（`created` 或 `reopened`）與 `runs`。
    如果 `workspace` 不是上面讀取其 `config.yaml` 的那個 workspace 根目錄，就停下，並說出它找到的是哪一個根目錄。
    這次執行接下來逐字使用那些路徑。

- 把這次的 canonical skill invocation 存起來，並把它寫成 run record 的 `prompt`。

- 儲存 `step_0.yaml`，內含解析出來的 `wikiDir`、`vaultName` 與 `skillGroups`、**app dir**（存成 `appDir`）、**app name**（存成 `app`，也就是 **session resolver** 用來找出這個 app 那些執行的欄位）、**command**、**target** 與它解析成什麼、從 **lifecycle record** 讀到的 **phase** 與 `history`、這個 app dir 是否為 **adopted**、閘門判定、程式碼比對結果與文件是否落後於程式碼（`codeComparison`、`documentsLag`）、通訊埠與它是否被占用、逐字的 **requirements**、**test** 的 **review focus**、**referenced notes**、Node 與 Python 版本、Run Number 與這次執行是被建立還是被重新開啟、輸出路徑，以及 step 選擇器。
  把這個 step 加進 run record。
  - **`step_0.yaml` 只承載這一次呼叫**，並會被下一次覆寫。
    逐次執行的歷史屬於 **lifecycle record** 與 **prompt log**，這正是為什麼兩者都住在 **app dir** 裡而不是住在這裡。

- 顯示 **app dir**、**command**、**phase**、那道閘門決定了什麼，以及 **app documents** 是否落後於程式碼。
  在這個 step 裡建立 MD report 檔案是選擇性的。

## Step 1 - Vibe-code the App

- **只為 `vibe` 這個 command 執行。**
  對任何其他 **command**，跳到那個 command 路由到的 step。

- 從 `step_0.yaml` 讀回 **app dir**、**requirements**、**phase** 與這個 app dir 是否為 **adopted**。

- **在對一個空 app dir 的第一輪**，用一段話說回這個 app 是為了什麼、它取代什麼、以及使用者會點什麼。
  在寫程式碼**之前**把那件事談定：之後的一切都建在它上面。
  在後面的一輪，先從 `{appDir}\docs\Prompts.md` 讀回 **prompt log**，於是這一輪從這個 app 已經是什麼開始。

- **把這個 app 寫成 fixed shape**，並從第一版就遵守 **MUST FOLLOW** 裡的生產程式碼規則，而不是當成事後的清理。
  一個 **adopted** app dir 是隨著需求觸及每個部分而一輪一輪被帶到 **fixed shape** 的，而還不在那個形狀裡的東西要被指名，而不是被假設。

- 對每一行需求，依序：
  1. **Locate.**
     指名這項改動觸及哪些檔案，並說出為什麼是那些而不是其他。
     一項同時觸及伺服器*與* **python kernel** 的改動，通常表示它們之間那條邊界擺錯了位置。
  2. **Change.**
     做那次編輯，讓 **fixed shape** 保持完整。
  3. **Test.**
     在同一輪裡，寫出或擴充那個能抓到這項改動缺席的 **unit test**。
  4. **Prove.**
     啟動這個 app、走一遍被改動的路徑、讀回來的東西，並引用它。
     **也證明第二個進入點**——require `app.js`、呼叫 `createApp()`，並在沒有綁任何通訊埠的情況下，透過它回傳的那個 handler 回應一個請求。
     一個從未被呼叫過的 **mountable handler** 是一種聲稱。
     證明做完之後，停掉那個伺服器。
  5. **Record.**
     追加一筆指名 **vibe** 的 **prompt log**：逐字的需求、被觸及的檔案、寫出的測試、那份證明，以及這項改動揭露出來、卻沒有人問過的任何東西。

- **往這份輪次清單追加；絕不覆寫它。**
  `step_1.yaml` 承載一份 `rounds` 清單，每次呼叫增長一筆。
  讀它、追加、寫回去——一輪如果替換掉這份清單，就從 step file 抹掉了這次執行更早的那些輪。

- **也把這一輪追加進 `{appDir}\docs\Prompts.md`**，接在已有的輪次之後，不從 `step_1.yaml` 重寫整個檔：用 `--new` 開的新 run 從空的 `step_1.yaml` 開始，而 Prompts.md 是唯一保存先前 run 之輪次的檔案。
  它是 `docs\` 裡唯一在 **reverse** 之前就存在的部分，而它就是這個 app 為什麼長成這樣。

- **往 lifecycle record 追加**：一筆帶時間戳記的 `vibe`，以及 **phase** `vibe`。

- **說出接下來是什麼，以及什麼還沒發生。**
  還沒有 **app documents**，而那是刻意的。
  更多 **vibe** 輪次，或在這個 app 對了的時候用 **reverse**；要看它就用 **test** 或 **start**，而這個 **command** 並沒有留下任何正在跑的東西。

- 儲存 `step_1.yaml`，內含：`appDir`、`entry`、`serverPort`、`fixedShapeFiles`、`pythonKernel`、`pageFiles`、`appConfigKeys`、`unitTests`、`rounds`（追加一筆，承載 `n`、`requirement`、`filesTouched`、`test`、`proof`、`notes`）、`roundCount` 與 `openIssues`。

- 把這個 step 加進 run record，並寫出 `result: completed`，因為它是這個 **command** 的最後一個 step。

- 保存 MD report 檔。
  往一節 **Vibe** 追加（或建立它）：
  - **Summary line**：這個 app 是為了什麼、啟動它的那一道指令，以及它經過了幾輪。
  - **Rounds table**，每輪一列，欄位為：
    - **#**：輪次編號。
    - **Asked**：那行需求，壓成一行——把任何 `\|` 轉義，於是一條被引用的路徑不會把這一列切開。
    - **Changed**：被觸及的檔案。
    - **Unit test**：寫出或擴充的那個 unit test，或 `none` 加上為什麼。
    - **Proof**：跑了什麼、回來了什麼，引用而不是形容。
  - **Open**：需求要求了、而這個 app 還做不到的東西。

## Step 2 - Reverse-engineer the Documents

- **只為 `reverse` 這個 command 執行。**
  對任何其他 **command**，跳到那個 command 路由到的 step。

- 從 `step_0.yaml` 讀回 **app dir** 與 **app name**，並從 `{appDir}\docs\Prompts.md` 讀 **prompt log**。
  沒有 `{appDir}\docs\Prompts.md` 時——一個從沒有過 **vibe** 輪次的 **adopted** app dir——就沒有 **prompt log**；把這件事說出來——設計就只從原始碼推導。

- **用 gen-rsdc-app 寫出 design pair。**
  對 **app dir** 執行它，指名 **app name**、以 `{appDir}\docs` 作為這一對寫到哪裡，以及 **prompt log**——沒有 **prompt log** 時則是 `none`：

  ```
  /gen-rsdc-app
  {appDir}
  {app name}
  {appDir}/docs
  {appDir}/docs/Prompts.md
  ```

  - 它在寫出任何東西之前停下時，這個 **command** 也跟著停下：把這件事說出來，並顯示它回報的原因。
  - 閘門讓它整份取代 `{appDir}\docs\` 裡已經有的 **design pair**，只到第一次 **update** 或 **doc** 為止。
  - 依 [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) 所說，讀 **gen-rsdc-app handoff file**。
    從這份 handoff file 讀回 **gen-rsdc-app** 交回的東西——**components**、發現、缺陷、**verification obligations**、它檢查英文半邊的結果、`chinese` skill 對 twin 的回報，以及它留下在跑的 Structurizr local 的 URL 與 PID——供下面的 step file 與報告使用。
  - 把 **gen-rsdc-app** 與它所執行的 skill 問的每一個問題都轉給使用者；不論使用者是否同意 commit **design pair**，這個 **command** 都繼續往下做。

- **把正在跑的頁面掃描進 wireframe pair**——`{appDir}\docs\Wireframe.md` 與 `Wireframe-tw.md`，兩份在同一次執行裡，依 `Wireframe-tmp.md` 承載的形狀：
  - 啟動這個 app、用 **playwright-cli** skill 在瀏覽器裡打開它的頁面，並照 `Wireframe-tmp.md` 寫出兩個半邊。
  - 在 Working Dir 裡執行 **playwright-cli**，讓它存在 `.playwright-cli\` 的 snapshot 跟著這次執行；判定所依據的每一份 snapshot，用 `--filename` 存在那裡。
  - 掃描做完之後，停掉那個伺服器。

- **往 lifecycle record 追加**：一筆帶時間戳記的 `reverse`，以及 **phase** `reverse`。
  如果這是第一次，明白地說出 **vibe** 現在對這個 **app dir** 關上了，而從這裡起 **update** 才是它改動的方式。

- **說出接下來是什麼，以及什麼還沒發生。**
  這個 **command** 寫了文件、沒有改任何程式碼，而且沒有留下正在跑的 app 伺服器。
  它只留下 **gen-rsdc-app** 讓 **c4 skill** 在 C4 model 上打開的 Structurizr local：從 handoff file 顯示它的 URL 與它的伺服器的 PID，並說 `kill <pid>` 會停掉它。
  下一個 **command** 是 **test**，或是用 **update** 開始第一個 **cycle**。

- 儲存 `step_2.yaml`，內含：`components`、`designPair`、`wireframePair`、`sectionsWritten`、`wireframeScan`（這個頁面是怎麼被到達的、以及哪些 **visibility state** 被打開過）、`findings`（原始碼與 **prompt log** 之間每一項不一致）、`defects`、`verificationObligations`、`structurizr`（留下在跑的 Structurizr local 的 URL 與 PID）與被追加的 **lifecycle record**。

- 把這個 step 加進 run record，並寫出 `result: completed`，因為它是這個 **command** 的最後一個 step。

- 保存 MD report 檔。
  在檔案末尾加上一個 **Reverse** 區段，並顯示它：
  - **Summary line**：寫出的那四份文件、它們指名了幾個 **components**、這次掃描產出了幾項發現與幾項缺陷、沒有任何程式碼改動，以及留下在跑的 Structurizr local 的 URL 與 PID。
  - **Documents line**：**design pair** 與 **wireframe pair** 作為四個連結，附上每一對的兩個半邊是以哪些章節計數比對過的。
  - **Components table**，欄位為：
    - **Component**：它在 design pair 裡的名字。
    - **File**：它的原始碼在 **app dir** 裡住在哪裡。
    - **Obligations**：提到它的那些 **verification obligations** 的主張，尚未證明的每一項標 *not verified*。
  - **Findings table**，欄位為：
    - **Asked for**：那筆 **prompt log**，沒有 **prompt log** 時則是 `—`。
    - **What the code does**
    - **Recorded as**：現在承載它的那一節。

## Step 3 - Update the Code

- **只為 `update` 這個 command 執行。**
  對任何其他 **command**，跳到那個 command 路由到的 step。

- 從 `step_0.yaml` 讀回 **app dir**、**requirements** 與程式碼比對結果，並在改動任何東西之前先讀 **app documents**：它們說出這個 app 現在是什麼、它的程式碼在哪裡。
  在同一個 **cycle** 後來的一輪，先讀 `{appDir}\docs\Prompts.md` 裡 **prompt log** 中這個 **cycle** 更早那些 **update** 輪次的記錄，於是這一輪從它們做過的事開始，它們可能跨越多次執行。

- **對每一行需求，先決定它會落在 app documents 的哪裡，而且什麼都不寫在那裡。**
  指名它會改到的 **design pair** 與 **wireframe pair** 的那些章節，依 **repaint test** 分派。
  一項在文件裡哪裡都放不進去的改動，也是一項不屬於程式碼的改動：把這件事說出來並詢問，而不是只把它寫進程式碼。
  現在就決定這件事，正是讓一個 **cycle** 不會建出 **doc** 無處可放的程式碼的東西。

- **然後改程式碼**，編輯 **app dir** 自己的檔案，並讓 **fixed shape** 保持完整。
  一個新的**值**進 **app config**；一個新的**行為**進 **python kernel**。
  不改任何一份 **app document**：使用者認為這項改動對了之後，**doc** 才寫它們。

- **在同一輪裡寫出或擴充那個能抓到這項改動缺席的 unit test**。

- **重新證明這項改動可能弄壞的東西**，用一個備用通訊埠、對著 Working Dir 裡 `{app}-copy-{K}\` 這份 **app dir** 的拋棄式副本，`{K}` 比那裡已有的最大值多 1——絕不用真正的通訊埠，也絕不對著 **app dir** 本身。
  重跑提到這項改動觸及之 **component** 的那些 **verification obligations**，以及它改過的那些檔案的 **unit tests**。
  每一次 **update** 都從 **app dir** 重新做出這份副本：這次執行先前的 **update** 留在那裡的副本留著，當作那一輪的證明。
  探測做完時，停掉那個伺服器；副本留在 Working Dir 裡。

- **往 lifecycle record 追加**：一筆帶時間戳記的 `update`，以及 **phase** `update`。
  如果這是第一次，明白地說出 **reverse** 現在對這個 **app dir** 關上了。

- **把這一輪追加進 prompt log**，在 `step_3.yaml` 裡與在 `{appDir}\docs\Prompts.md` 裡；Prompts.md 的那一筆指名 **update**，並承載 requirement、它的 `landing`、改了的檔案、test，以及探測與它們的結果。
  Prompts.md 的那一筆承載 `landing`，是因為 **doc** 從它開始，而一個 **cycle** 可以跨越只有 Prompts.md 跨得過的多次執行。
  當這一輪撤銷了這個 **cycle** 裡更早一輪所做的事，說出它撤銷了什麼、以及使用者為什麼否決它，需求給了使用者自己的話時，就用那些話。

- **說出接下來是什麼，並且精確說出上面那些探測證明了什麼、沒證明什麼。**
  它們是對著一份拋棄式副本跑的，所以它們證明的是這項改動沒有弄壞它們所涵蓋的東西——不是 **app dir** 提供得了服務，也不是這項改動就是使用者的意思。
  **app documents** 現在落後於程式碼。
  下一個 **command** 是 **start**，讓使用者試用這項改動；如果它不是原本的意思，就再一次 **update**；是的話，就 **doc**。

- 儲存 `step_3.yaml`，內含：`updates`（追加一筆，承載 `n`、`requirement`、`landing`、`filesChanged`、`test`、`probes`、`results`、`undoes`）、`updateCount` 與被追加的 **lifecycle record**。

- 把這個 step 加進 run record，並寫出 `result: completed`，因為它是這個 **command** 的最後一個 step。

- 保存 MD report 檔。
  往一節 **Update** 追加（或建立它）：
  - **Summary line**：這一輪承載了幾行需求、這次執行是否就是關上 **reverse** 的那一次、**app dir** 本身並沒有被提供服務過，以及 **app documents** 在 **doc** 之前都落後於程式碼。
  - **Changes table**，欄位為：
    - **Asked**：使用者自己的話。
    - **Lands in**：**doc** 會把它寫進的那兩對文件的哪些章節。
    - **Code**：它改了哪些 **code files**。
    - **Unit test**：寫出或擴充的那個 unit test。
    - **Proved by**：為它重跑的那次探測，或為什麼不需要。
    - **Undoes**：這個 **cycle** 裡更早一輪做過、而這一輪取代掉的東西，或 `—`。

## Step 4 - Test the App

- **只為 `test` 這個 command 執行。**
  沒有其他 **command** 會判斷這個 app。

- 從 `step_0.yaml` 讀回 **app dir**、通訊埠、任何 **review focus**，以及 Node 與 Python 版本。

- **這個 step 有兩個半邊，而它們依那個順序執行：先被檢查的，再被判斷的。**
  前者由 script 執行，而且是 deterministic 的；後者兩者都不是，而且做不到。
  **被檢查的那半邊通過不等於這個 step 通過**——每一個 **unit test** 在一個沒有人會想用的頁面上都會通過，那正是第二個半邊存在的全部理由。

### The checked half

- **執行 test runner**，它擁有發現與執行，於是一個測試不可能被無聲地跳過。
  - 例：`{python} {skillGroups.common}/skills/imp-app/scripts/run_tests.py --app-dir artifacts/InvCov --out "checkpoints/imp-app/{yymmdd}.{N}"`
  - 它發現 `{appDir}\tests\` 底下的 **unit tests**，用 `unittest` 那些對著 **python kernel** 跑、用 `node:test` 那些對著伺服器跑，並印出一份 JSON 結果，承載每個測試的結果、各項計數、每一個沒有任何測試提到過的原始檔，以及每一個命名成兩個 runner 都不會發現的測試檔案。
  - 它把那份結果存成 Working Dir 裡的 `unit-tests-{K}.json`，`{K}` 比那裡已有的最大值多 1，於是這次執行更早一次 **test** 的結果留著。
    相對的 `--app-dir` 或 `--out` 對著 workspace 根目錄解析，而不是對著目前的目錄。
    它找出這個根目錄的方式與 **session resolver** 相同，也接受同樣的 `--workspace`。
  - **當有測試失敗、或什麼都沒跑到時，它以非零離開。**
    那是這個 app 的判定，不是這個工具的故障：讀那份結果並繼續這個 step，而不是重跑它。
  - **一個沒有任何測試提到的檔案，是關於這些測試的事實，不是一項覆蓋率聲稱。**
    一個*確實*被提到的檔案是否真的被操作過是判斷，而這個 runner 刻意不斷言它——請自己把每一項結果對映到某個 **component**：找出 Proven by 或 Performed by 提到該測試的那一項 **verification obligation**，取那一列提到的 component。
- **零個測試就是零，絕不是綠燈。**
  一個 runner 找不到任何測試提到的原始檔，會在報告裡被指名為未被測試，而一次完全沒找到任何測試的執行是一次停下、說出要寫哪些測試——不是通過。
- **讀每一個失敗，並引用它說了什麼。**
  一個失敗是關於這個 app 的發現，不是關於這個 runner 的，而它在這裡被指名而不是被修掉：修它是一次 **update**，或在 **vibe** 還開著時是一次 **vibe**。

### The judged half

- **以背景行程啟動伺服器**並讓它繼續跑——它是一個伺服器，不是一支跑一次就結束的 script，而這半邊是在它有回應時開始，不是在那道指令回傳時。
  - 例：`node {appDir}/server.js`
  - 使用絕對路徑。
    這個 app 把每一條路徑都對著它自己的目錄解析，所以 **app dir** 是它唯一跑得起來的地方。
  - 如果那個通訊埠已經被占用，先把那個伺服器停掉，而不是啟動一個綁不上去的第二個。
- **在繼續之前確認伺服器有回應。**
  詢問 `{server origin}/healthz`，並記下它說它解析出了什麼。
- **在一個真正的瀏覽器裡、像一個使用者那樣驅動這個頁面**——**playwright-cli** skill 就是做法。
  一次只抓了 HTML 的 **UI test** 記錄為**沒有被執行過**：一個狀態碼不是一種外觀，而一份被抓下來的樣式表不等於一份讀起來順的樣式表。
  - 在 Working Dir 裡執行 **playwright-cli**，讓它存在 `.playwright-cli\` 的 snapshot 跟著這次執行；判定所依據的每一份 snapshot，用 `--filename` 存在那裡。
  - 先看 **review focus** 要求要看的東西，再看整個頁面。
  - 操作 **wireframe pair** 為之記下了 **visibility state** 的每一個互動，並在判斷它之前到達每一個狀態。
  - 用看的來確認，而不是靠相信某個計數：顯示出來的值就是 **python kernel** 回傳的那些、這個頁面載入的每一個位址都在 **server origin** 上、而且沒有任何東西是從它之外抓來的。
- **在相信一次探測報告了什麼之前，先追問它能證明什麼。**
  一次不可能失敗的檢查、或一次被瀏覽器替這個 app 悄悄滿足掉的檢查，讀起來跟一次通過了的檢查一模一樣——一次被自動跟隨的轉址、一個用錯大小寫讀到的標頭、一張渲染起來跟被篩選過的一模一樣的空表格。
- **對照 wireframe pair 核對這個頁面**，一個元素一個元素——它是一份規範性的清冊，所以它標記為必要的每一列都必須在這個頁面上：
  - 一個缺了 wireframe 要求的東西的頁面是一項缺陷。
    指名它；不要在這裡修它。
  - 一個帶著 wireframe 沒有列出的東西的頁面也是一項缺陷：要嘛那個元素該走，要嘛 wireframe 本來就該把它寫上。
    指名該改的是哪一端，然後放著。
  - **報告它並停下——這個 command 無法記錄它。**
    wireframe 是一份 **app document**，而在 **reverse** 之後，只有 **doc** 寫那些。
    所以在這裡發現的一項缺陷，會晚一個 **command** 才被寫下來——由一次修好這個頁面的 **update** 與收尾它那個 **cycle** 的 **doc**，或當錯的是 wireframe 時由一次 **doc** 單獨寫下——而這份報告必須承載足夠的東西，讓那件事不必再觀察一次就做得到。
- 不要修這個 app、不要重啟另一個伺服器，也不要編輯 **app dir** 裡的任何東西。

- 儲存 `step_4.yaml`，內含：`tests`（每次呼叫追加一筆，承載 **test runner** 寫出的 `unit-tests-{K}.json`、**server origin**、綁定的通訊埠與主機、行程 id、Node 與 Python 版本、`/healthz` 回應、unit test 各項計數與每一個失敗、這個頁面是在哪個瀏覽器裡被驅動的、到達過的每一個**可見狀態**、wireframe 核對、發現的那些缺陷、整體判定與建議的下一個 **command**）與 `testCount`。

- 把這個 step 加進 run record，並寫出 `result: completed`，因為它是這個 **command** 的最後一個 step。

- 保存 MD report 檔。
  往一節 **Test** 追加（或建立它）：
  - **Summary line**：幾個 **unit tests** 通過與失敗、幾個 **components** 一個都沒有、**UI test** 是在什麼裡被驅動的、產出了幾項缺陷，以及下一個是哪一個 **command**。
  - **Unit tests table**，欄位為：
    - **Test**：這個測試在 runner 報告裡的名字。
    - **Component**：它涵蓋哪一個 **component**，從 Proven by 或 Performed by 提到該測試的那一項 **verification obligation** 讀出來——這件事不是 runner 決定的。
    - **Result**：pass、fail 加上它說了什麼、`skip` 加上為什麼，或對一個沒有任何東西指名過的原始檔給 `no test mentions this file`。
  - **UI test table**，欄位為：
    - **Interaction**：對這個頁面做了什麼。
    - **Expected**：**wireframe pair** 或 **design pair** 說接下來應該怎樣。
    - **Observed**：這個頁面實際顯示了什麼，引用而不是形容。
    - **Verdict**
  - **Defects**：每一項、它是在哪裡被看到的、是否必須由一次 **update** 修好這個頁面，以及之後的 **doc** 必須改哪一份文件。
  - **Notes**：任何是看到而不是推斷出來的東西，以及任何 **app documents** 已經接受為代價而不是缺陷的東西，並如此指名，於是後來的讀者不會再把它翻出來。

## Step 5 - Start the App

- **只為 `start` 這個 command 執行。**

- 從 `step_0.yaml` 讀回 **app dir**、通訊埠、**app documents** 是否落後於程式碼，以及 Node 與 Python 版本。

- **以背景行程啟動伺服器**並讓它繼續跑。
  - 例：`node {appDir}/server.js`
  - 使用絕對路徑，理由就是這個 app 用那種方式解析它自己的路徑。
  - 如果那個通訊埠已經被占用，把這件事說出來，並且要嘛重用那個伺服器、要嘛把它停掉——絕不啟動一個綁不上去的第二個。

- **詢問 `{server origin}/healthz`、報出 server origin，然後停下。**
  這個 **command** 不打開頁面、不拿它跟任何東西比對，也不做出任何判定。
  如果 `/healthz` 沒有回應，說出它說了什麼、或說它什麼都沒說，然後就停在那裡——診斷它是一次 **test**。

- **如果 app documents 落後於程式碼，用一行說出來**：被啟動的這個 app 在 **doc** 之前都走在它的文件前面。
  別無其他——這項改動對不對，由使用者試用它來判斷。

- 儲存 `step_5.yaml`，內含：`starts`（追加一筆，承載 **server origin**、綁定的通訊埠與主機、行程 id、Node 與 Python 版本與 `/healthz` 回應）與 `startCount`。

- 把這個 step 加進 run record，並寫出 `result: completed`，因為它是這個 **command** 的最後一個 step。

- 保存 MD report 檔。
  往一節 **Start** 追加（或建立它）：**一行摘要，別無其他**——**server origin** 與 `/healthz` 報告了什麼。
  沒有表格、沒有判定，因為這個 **command** 什麼都沒看。

## Step 6 - Deploy the App to a Target

- **只為 `deploy` 這個 command 執行。**

- 從 `step_0.yaml` 讀回 **app dir**、**target** 與它解析成什麼，以及 **app documents** 是否落後於程式碼。

- **如果 phase 是 `vibe`，在送出之前把這件事說出來**：要出去的東西沒有 **app documents**，所以另一端沒有人能拿它去對照任何東西檢查。
  **如果 app documents 落後於程式碼，也把這件事說出來**：要出去的東西在 **doc** 之前都走在它的文件前面。
  兩者各是一個警告而不是一次拒絕——要不要出貨是使用者的決定，不是這個 skill 的。

- **先證明這個 app 在這裡跑得起來，再把它送到那裡。**
  啟動它、詢問 `{server origin}/healthz`，然後把它停掉。
  把一個在本地啟動不了的 app 送出去，是把同一個失敗送到一個更難除錯的地方。

- **執行 deploy tool**，它擁有那些複製，於是同一批檔案以同一種方式抵達每一個 **target**。
  - 例：`{python} {skillGroups.common}/skills/imp-app/scripts/deploy_app.py --app-dir artifacts/InvCov --target ftp-server --out "checkpoints/imp-app/{yymmdd}.{N}"`——`--target` 可以重複，而 `--all` 是每一個登記過的。
  - 它透過 **target list** 解析每一個 **target**、把程式碼複製到那筆項目的 `appDir`、用這個 target 的值蓋過 **app dir** 的值寫出那個目的地自己的 **app config**，並印出一份 JSON 清單，列出它寫了什麼、什麼本來就已經是最新的、以及它放著沒動什麼。
    它為每一個 target 在 Working Dir 裡存一份 `deploy-{target}-{K}.json`，`{K}` 比那個 target 在那裡已有的最大值多 1，於是更早一次 **deploy** 的清單留著。
    相對的 `--app-dir` 或 `--out` 對著 workspace 根目錄解析，而不是對著目前的目錄。
    它找出這個根目錄的方式與 **session resolver** 相同，也接受同樣的 `--workspace`。
  - **它送的是程式碼，而且只有程式碼**：`server.js`、`app.js`、`start.cmd`、`README.txt`、`public\` 與 `scripts\`，加上它寫出的那份 **app config**。
    **app dir** 的 `docs\`、`tests\` 與 **lifecycle record** 留在 **app dir** 裡——那是這個 app 的歷史與它的存證來源，所以一個在某個 **target** 上發現的故障是改在 **app dir** 裡重現、而不是在那裡重現，而那也是它該去的地方，因為修正無論如何都是在那裡寫的。
    一個 **target** 自己的 `data\`、`logs\` 與 `temp\` 是**那台機器的**——它下載的東西、它自己的執行印出來的東西——覆蓋它們會拿掉它為自己做過的工作。
  - **一個檔案在 target 上是最新的，條件是它的大小與它的修改時間都等於 app dir 的**，而只要有一項不同就複製它。
    兩者可以比較，只因為複製會把來源的時間帶過去，所以兩個值都來自**這台**機器的時鐘，而兩台機器的時鐘從不進入這個比較——那正是單純用「target 上那份比較舊」去測會搞錯的地方。
    測相等而不是測「較新」，也正是還能抓到一份被改寫成相同長度的來源、以及還能取代一次在 **target** 上做的手工編輯、而不是把它誤認為比 **app dir** 更新的東西的原因。
    `--force` 不管那個比較，把每一個檔案都複製。
  - **一個到不了的 target 不會擋住其他的。**
    每一個各自被報告，而離開碼說出是否有任何一個失敗了——一個今天沒有掛上的 share，不構成放棄那些掛上了的機器的理由。
  - **它絕不寫進 app dir**，也絕不從 prompt 取用目的地路徑。
  - **命令列上不放機密。**
    一個需要憑證的目的地，是由某個已經持有它的東西抵達的——一個掛載好的 share、一把 **target list** 指名的金鑰——絕不是由一個放在引數裡的密碼，因為這台機器上每一個其他行程都讀得到它。
  - **`--dry-run` 規劃並清列這次送達而不寫出任何東西**，那就是一筆新的 **target** 項目在被信任之前被檢查的方式。

- **然後確認抵達了什麼。**
  如果這個 app 可以從這裡在那個 **target** 上被啟動，就啟動它、詢問 `{target origin}/healthz`，並報出兩個 origin。
  如果不行，明白地說出這次送達是**只以那份清單與那次檔案比較**驗證的，而且在那裡**沒有任何東西被觀察到正在跑**——一個被複製過去的檔案不是一個正在跑的 app。
  只要有任何東西被寫出，就說出那個 **target** 上的伺服器必須重啟，因為 Node 不會重新載入 `server.js`。

- **往 lifecycle record 追加**：一筆帶時間戳記、並帶著它去到的那個 **target** 的 `deploy`。
  **phase** 不改變：一次 **deploy** 不改變關於這個 app 是什麼的任何事。

- 儲存 `step_6.yaml`，內含：`deploys`（每一個 **target** 追加一筆，承載它的 `name` 與目的地 `appDir`、**deploy tool** 寫出的 `deploy-{target}-{K}.json`、它是否到得了、**target origin**、寫出的那些檔案與大小、本來就已經最新的那些檔案、在那裡被放著沒動的東西、為那個目的地寫出的那些 **app config** 值與它們取代了 **app dir** 的哪些值、本地那份證明，以及抵達是怎麼被確認的）、`deployCount`、`phaseAtDeploy` 與被追加的 **lifecycle record**。

- 把這個 step 加進 run record，並寫出 `result: completed`，因為它是這個 **command** 的最後一個 step。

- 保存 MD report 檔。
  往一節 **Deploy** 追加（或建立它）：
  - **Summary line**：每一個 **target**、這個 app 現在坐在它上面的哪裡、寫出了幾個檔案與幾個本來就已經是最新的、在那裡是否被觀察到正在跑，以及它是從哪一個 **phase** 被部署出去的——包含那個警告，當那個 phase 是 `vibe` 時。
  - **Files table**，欄位為：
    - **File**：相對於目的地 `appDir` 的路徑。
    - **Size**
    - **State**：written、already current，或 failed 加上它說了什麼。
  - **Verification table**，欄位為：
    - **Check**：被詢問了什麼——本地那次啟動、那份清單、大小與時間的比較、遠端的 `/healthz`。
    - **Result**：回來了什麼，引用而不是形容，或 `not run` 加上為什麼。
  - **Notes**：**app dir** 的 **app config** 與為每一個 **target** 寫出的那一份之間有什麼不同、在那台機器上有什麼被放著沒動，以及那個目的地需要、而這個 **command** 沒有放進去的任何東西。

## Step 7 - Write the Documents

- **只為 `doc` 這個 command 執行。**
  對任何其他 **command**，跳到那個 command 路由到的 step。

- 從 `step_0.yaml` 讀回 **app dir**、**app name**、**requirements** 與程式碼比對結果。
  讀 **app documents**，以及 `{appDir}\docs\Prompts.md` 裡 **prompt log** 中這個 **cycle** 的那些 **update** 輪次的記錄，它們可能跨越多次執行。

- **找出自文件上一次跟上以來改了什麼。**
  以 `--compare` 與 `--diff` 執行 **code hasher**：
  - 例：`{python} {skillGroups.common}/skills/imp-app/scripts/code_hashes.py --app-dir artifacts/InvCov --compare --diff --out "checkpoints/imp-app/{yymmdd}.{N}"`
  - 它列出自 **code hashes** 記下以來被改、被新增或被刪掉的每一個 **code file**。
    當 **app dir** 在一個 git work tree 裡時，它也把 `code-diff-{K}.txt` 寫進 Working Dir：那些檔案自跟著 hash 記下的那個 commit 以來的 git diff。
    它把 git 沒有追蹤的每一個檔案另外列出，因為 git 無法 diff 它；把那個檔案整份讀過。
  - 還沒有 **code hashes** 時，沒有東西可以比對：只寫這次 **doc** 的 **requirements**。
  - 一個改了、而這個 **cycle** 沒有任何一輪 **update** 指名的檔案，是在這個 skill 之外做的手工編輯：指名它，並在把它寫進任何文件之前，先問使用者它是為了什麼。
  - 當沒有任何 **code file** 改動、而 prompt 也沒有給任何 **requirement** 時，說出文件已經描述了程式碼，在 run record 寫出 `result: stopped`，然後停下。

- **有 code file 改動時，在寫任何東西之前先執行 unit tests**，用 **test runner**：
  - 例：`{python} {skillGroups.common}/skills/imp-app/scripts/run_tests.py --app-dir artifacts/InvCov --out "checkpoints/imp-app/{yymmdd}.{N}"`
  - 一個失敗的測試表示這個 **cycle** 還沒完成：引用它說了什麼，在 run record 寫出 `result: stopped`，然後停下——修它是一次 **update**。

- **把每一項改動寫在它落下的地方**，在每一對的兩個半邊，用相同的編號：
  - 依 **repaint test** 分派每一個陳述，從那些 **update** 輪次指名的落點開始。
  - **先寫這項改動是為了什麼、它的代價是什麼**：那行需求；當這項改動移除了某樣東西時，這個 app 從此做不到什麼、以及為什麼那是值得的；以及一輪試過、使用者否決的每一個替代方案，取自 **prompt log**。
    然後再寫 specification 與 design。
    一個只說出某個函式做什麼的句子，是程式碼的一份逐字稿，告訴下一位讀者的沒有一樣是程式碼沒說的。
  - **兩份文件都不得指名另一份。**
    各自陳述自己的範圍；一條需要另一份的理由的規則，會在自己這邊、用自己的話把那個理由完整給出。
    另一份檔案裡的一個章節編號，是一條會在沒有人注意到的情況下腐爛的連結。
  - 這次 **doc** 的每一行 **requirement**——一項沒有任何程式碼改動承載的文件改動——用同樣的方式寫。

- **新增或修改那些 verification obligations**，凡是提到這些改動觸及之 **component** 的，涵蓋這項改動讓那個 component 新增、要被證明的東西：觀察來自那些 **update** 輪次的探測，以及剛剛跑過的 unit tests。

- **檢查程式碼與文件一致，兩個方向都查**：**code hasher** 列出的每一個 **code file** 都有文件裡的某個句子涵蓋它，而這次執行寫下的每一個句子都有做到它的程式碼。
  在文件裡補上落差；一個需要程式碼的落差是一次 **update**，所以指名它，然後放著。

- **再畫一次 C4 model，並拿 design pair 跟它比對。**
  - 對 **app dir** 執行 **c4 skill**：

    ```
    /c4
    {appDir}
    ```

  - 把 C4 model 的每一個 view 檔案，原封不動地重新嵌入 **design pair** 嵌入它的地方；沒有改的 view，照原樣嵌入。
  - 只對英文 RSDC 以 `--c4` 執行 **RSDC Checker**：同時給 `--tw` 時，它只檢查這一對，C4 的比對會略過，而且不出聲。
    給它 `--work-dir`，也就是這次執行的 Working Dir 裡這次 **doc** 的 `doc-{K}/`，`{K}` 比那裡已有的最大值多 1，它比對的 C4 model 的 export 留在其中的 `c4-export/`。
    - 例：`{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "artifacts/InvCov/docs/InvCov-RSDC.md" --c4 "artifacts/InvCov/docs/c4/workspace.dsl" --work-dir "checkpoints/imp-app/{yymmdd}.{N}/doc-{K}"`
    - 在文件裡補上這個 **cycle** 的改動所能解釋的每一個 `[FAIL]`，並指名其他的，那些是文件在它之前就帶著的。
  - 再以 `--tw` 與 `--keep` 執行一次 **RSDC Checker**，對照英文 RSDC 檢查 twin：
    - 例：`{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "artifacts/InvCov/docs/InvCov-RSDC.md" --tw "artifacts/InvCov/docs/InvCov-RSDC-tw.md" --keep "{skillGroups.common}/references/tw-keep-english.md"`
    - 在 twin 裡補上每一個 `[FAIL]`。

- **記下 code hashes**，用 **code hasher** 加 `--record`，而且只在文件寫好、檢查過之後的現在才做：一次較早停下的 **doc** 會留下舊的 hash，於是下一次 **doc** 仍然找得到每一項改動。
  - 例：`{python} {skillGroups.common}/skills/imp-app/scripts/code_hashes.py --app-dir artifacts/InvCov --record`

- **往 lifecycle record 追加**：一筆帶時間戳記的 `doc`，以及 **phase** `doc`。
  如果 **reverse** 還開著，明白地說出它現在對這個 **app dir** 關上了。

- **把這一輪追加進 prompt log**，在 `step_7.yaml` 裡與在 `{appDir}\docs\Prompts.md` 裡：一筆指名 **doc** 的記錄，含它涵蓋的那些 **update** 輪次與手工編輯、它寫的那些章節，以及逐字的每一行 **requirement**。

- **說出接下來是什麼，以及什麼還沒發生。**
  文件再次描述了程式碼，而下一項改動以 **update** 開啟一個新的 **cycle**。
  這個 **command** 沒有改任何 **code file**，也沒有留下正在跑的 app 伺服器。
  它留下 **c4 skill** 的 Structurizr local 在跑：顯示它的 URL 與它的伺服器的 PID，並說 `kill <pid>` 會停掉它。

- 儲存 `step_7.yaml`，內含：`docs`（追加一筆，承載 `n`、`rounds`、`handEdits`、`requirements`、`documentSections`、`costsRecorded`、`rejectedAlternatives`、`verificationObligations`、`unitTests`、`gaps`、`c4`、`rsdcCheck`（連同它給 **RSDC Checker** 的 `doc-{K}`）、`codeHashes`、`structurizr`）、`docCount` 與被追加的 **lifecycle record**。

- 把這個 step 加進 run record，並寫出 `result: completed`，因為它是這個 **command** 的最後一個 step。

- 保存 MD report 檔。
  往一節 **Doc** 追加（或建立它）：
  - **Summary line**：它涵蓋了幾個 **update** 輪次與手工編輯、它寫了每一對的幾個章節、**RSDC Checker** 的判定、沒有任何 **code file** 改動，以及留下在跑的 Structurizr local 的 URL 與 PID。
  - **Changes table**，欄位為：
    - **Change**：那個 **code file**，或使用者自己的話寫的那行 **requirement**。
    - **From**：那一輪 **update**、一次手工編輯，或這次 **doc**。
    - **Written into**：它被寫進的那兩對文件的章節。
    - **Cost or alternative**：它記下了什麼程式碼無法顯示的東西，或 `—`。
