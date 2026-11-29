---
name: imp-home
description: >-
  在一個被指名的 target 裡，帶著一個 hub app 走完五個 command。一個 hub 是一個 Node 伺服器，提供單一一頁按鈕，它的 `app.config.json` 裡每有一個 link 就是一顆。`setup` 一次性地建立 target frame，並以 prompt 指名的 hub 為它播種；`gen` 依據這個 skill 的 references 裡的設計寫出這個 app——一份 RSDC 文件與一份 wireframe，各有它的繁體中文 twin——並把那些文件與它們的 C4 model 複製進 target；`update` 先改 target 裡的那份副本、後改程式碼；`test` 提供這個 hub、檢查它，並像讀者那樣讀它；`run` 啟動它，並在它有回應時停下；兩者都讓它繼續跑。`gen` 與 `update` 都不會提供它們寫出來的東西，`test` 與 `run` 都不改變任何事物；在 Windows 以外，改了程式結構的 `gen` 或 `update`，以及 model 落後時的 `update`，會重畫它，留下 Structurizr local 在跑。第一次 `update` 會永久關閉 `setup` 與 `gen`。一筆項目可以被 MOUNTED：hub 在它自己的路徑下提供它，由一筆 registry 條目指名。每次執行都寫一份 MD report、step file 與一份 run record。
---

本文件為 [SKILL.md](skill-groups/common/skills/imp-home/SKILL.md) 的繁體中文版；真正會執行的是 SKILL.md，任一份改了某節，另一份必須在同一次執行中、以相同編號一起改。

# TERMINOLOGY

每個 skill 都以相同的定義使用這些 term。

- **`run step N`** — 放在 prompt 結尾、用來識別某一個 step 的選擇子。
- **Run Number** — 一次執行的編號 `{yymmdd}.{N}`。
  `{N}` 是這個 skill 在那一天的執行序號，從 1 開始。
- **Working Dir** — 一次執行所用的目錄，存放這次執行所有的 working data：它的 step file、資料檔與暫存檔。
  這個 skill 的 Working Dir 是 Checkpoint Dir，**CONFIGURATION** 列出它。
  skill 不移除它。
- **Checkpoint Dir** — 位於 workspace 根目錄 `checkpoints\` 的 Working Dir。
- **Step file** — Working Dir 裡的 `step_{N}.yaml`。
  每個 step 都把它的輸出寫在那裡。
  因此，後續的 step 讀取這些輸出，而不必再算一次。
- **Run record** — 記下一次執行的 prompt、AI model、時間與結果的檔案。
  分析一個 skill 的效率時會用到它。
- **MD report** — skill 寫進 workspace 的 report 目錄的 Markdown 報告，放在以該 skill 命名的資料夾中。
  它在各節結果之上帶有標準表頭（Skill、Run record、Created、Updated、Prompt）。

# DEDICATED TERMINOLOGY

只有本 skill 使用的 term。
定義由 glossary 擁有——step 使用 term，而不是把它的意思重述一遍。

- **target** — prompt 在第二行指名的目錄，例如 `artifacts/bios-home`，相對於工作區根目錄。
  它是一個 hub 所在的地方，而從 **setup** 開始，它就是那個 hub 的**源頭**，不是一個 build product。
- **command** — prompt 第三行的那個字：**setup**、**gen**、**update**、**test** 或 **run**。
- **lifecycle** — 改動 **target** 的那些 **command** 的順序 `setup` → `gen` → `update`。
- **lifecycle record** — `{target}\.imp-home.json`，承載 **phase**、一份列出每一個記下自己的 **command** 及其時間戳的 `history`，以及 `modelLags`：**target model** 落後於程式碼時是 `true`。
  它住在 **target** 裡而不是某個 step file 裡，因為 **lifecycle** 橫跨多次工作階段，而一個每次執行專屬的檔案會把它忘掉。
  app 從不讀它。
- **phase** — **lifecycle record** 所承載的、最後一個改變狀態的 **command**：`setup`、`gen` 或 `update`。
- **setup** — 建立 **target frame** 的 **command**。
- **gen** — 為一個 **target** 產生它的 **target code**、**target documents** 與 **target model** 的 **command**。
- **update** — 修改一個已經產生出來的 **target** 的 **command**。
- **test** — 提供 **target**、檢查它、接著像讀者那樣讀它的 **command**。
- **run** — 啟動 **target** 裡已經有的東西、確認它有回應、說出它在哪裡，然後停下的 **command**。
- **hub name** — 一個 **target** 是從哪一筆 **seed entry** 播種而來。
- **seed** — 這個 skill 自己的 `server\` 與 `references\`。
- **seed documents** — **seed** 的 `references\Home-RSDC.md`、`Home-RSDC-tw.md`、`Wireframe.md` 與 `Wireframe-tw.md`。
  它們合起來就是 **gen** 據以產生的東西。
- **seed model** — **seed** 的 `references\c4\workspace.dsl` 與它的 `views\`：hub 的 C4 model，由 c4 skill 從 `server\` 畫出，`Home-RSDC.md` 嵌入它。
- **seed entry** — **skill config** 的 `homes.{hub name}` 區塊：port、標題，以及起始的 **link list**。
- **skill config** — 這個 skill 根目錄下的 `config.yaml`，承載 `homes` 與 **app registry**。
- **app registry** — **skill config** 的 `apps` 鍵：一個 **registry name** 對應到該 app 的 `appDir`、擁有它的 `skill`，以及它預設的 `label`、`href` 與 `note`。
- **mount source** — prompt 的 `mounts:` 那一行上的一個名稱，指 hub 要掛載的那個 app。
- **registry name** — **app registry** 條目的鍵。
  一個只組裝**一個** app 的 skill，以**它自己**為名；一個組裝**許多** app 的 skill——每指向一個目錄就造出一個不同的 app——沒有單一的 app dir 可以拿來命名，因此它的每一個 app 改以 **app 自己**為名。
  名稱屬於哪一種，不影響它如何被解析：兩者都抵達同一筆經過審閱的條目。
- **owner skill** — 一個 **mount** 或一筆 **app registry** 條目的 `skill`：當那個 app 需要被建置或修復時，該去跑的是誰。
  它寫在每一筆條目上，而不是從鍵推斷出來——因為一個「是 app 名稱」的鍵若被拿來推斷，會指名一個根本不存在的 skill。
- **target frame** — **setup** 所寫出來的東西：**target** 目錄、它的 `public\`、**app config**、`start.cmd`、`README.txt` 與 **lifecycle record**。
- **target code** — **target** 的 `server.js` 與 `public\app.css`，由 **gen** 寫出，之後由 **update** 修改。
- **target documents** — **target** 的 `docs\Home-RSDC.md`、`docs\Home-RSDC-tw.md`、`docs\Wireframe.md` 與 `docs\Wireframe-tw.md`：**gen** 留下的那份副本。
- **target model** — **target** 的 `docs\c4\workspace.dsl` 與它的 `views\`，在 **target documents** 旁邊：這個 hub 的 C4 model。
- **RSDC standard** — `Home-RSDC.md` 所依循的章節職責規則：四個部分各自回答哪個問題、各自不得向前觸及什麼。
- **app config** — **target** 的 `server.js` 旁邊那份 `app.config.json`：hub 讀的設定檔。
- **link entry** — **link list** 的一筆項目：一個 `label`、一個 `href`，以及選填的 `note`。
  頁面把它放在哪裡，由 **target documents** 說。
- **link list** — **app config** 的 `links`。
- **dead link** — 頁面無法 navigate 過去的一筆 **link entry**；哪些算，由 **target documents** 說。
- **mount** — 一筆帶有 `mount` 欄位的 **link entry**，這會讓 hub 親自提供那個 app，而不是連出去到它。
  它的 `href` 於是是一個位於 hub 自己 origin 上的路徑。
- **mount prefix** — 一個 **mount** 所回應的路徑，由 **target documents** 從它的 `href` 推導出來。
- **setup tool** — `setup_target.py`，這個 skill 自己的工具，寫出 **target frame**。
- **Gate** — `gate.py`，這個 skill 自己的 script：**target** 或 prompt 不合它的 rule doc `gate.md` 的規則時，在 Step 0 讓 run 停下；每個 **command** 的最後一個 step 也為 **seed** 再執行它一次。

# CONFIGURATION

本 skill 在一次執行中所使用的值。
底下每一條路徑都是這個 skill 的常數；關於正在處理的那個 hub 的一切，都是從 prompt 指名的那個 **target** 讀出來的。

執行時讀取或執行的輸入與工具：

- **Workspace configuration** — workspace 根目錄的 [config.yaml](config.yaml)。
- **seed** — `{skillGroups.common}\skills\imp-home\server\` 與 `{skillGroups.common}\skills\imp-home\references\`。
- **seed documents** — [Home-RSDC.md]({skillGroups.common}/skills/imp-home/references/Home-RSDC.md)、`Home-RSDC-tw.md`、[Wireframe.md]({skillGroups.common}/skills/imp-home/references/Wireframe.md) 與 `Wireframe-tw.md`。
- **seed model** — `{skillGroups.common}\skills\imp-home\references\c4\workspace.dsl` 與它旁邊的 `views\`。
- **c4 skill** — `{skillGroups.common}\skills\c4\SKILL.md`，重新畫出 **target model**，只在 macOS 與 Linux 上執行，並需要 `structurizr` 程式；**RSDC Checker** 讀 **target model** 時也需要它。
- **RSDC Checker** — `{skillGroups.common}\scripts\check_rsdc.py`，加上 `--c4` 時比對 **target documents** 與 **target model**。
- **setup tool** — `{skillGroups.common}\skills\imp-home\scripts\setup_target.py`。
- **Gate** — `{skillGroups.common}\skills\imp-home\scripts\gate.py`。
- **skill config** — `{skillGroups.common}\skills\imp-home\config.yaml`。
- **RSDC standard** — `{skillGroups.common}\references\RSDC-Standard.md`。
- **Run data rules** — `{skillGroups.common}\rules\run-data-rules.md`。
- **configs of other skills** — `skillGroups` 各根目錄底下每個 skill 的 config，**setup** 會搜尋其中是否有對 **target** 的宣告。
- **Node** — `PATH` 上的 `node`，用來啟動 hub。
- **server origin** — `http://127.0.0.1:{port}`，其中 port 是 **app config** 的 `port`。

一次執行的 working data，執行結束後沒有人、也沒有 skill 讀它：

- **Working Dir** — Checkpoint Dir，`checkpoints\imp-home\{yymmdd}.{N}\`：step file、探測、Step 3 在其中 `target-copy\` 的拋棄式 **target** 副本，`test_hub.js` 在其中 `test-hub\` 的 hub 複本，以及 **RSDC Checker** 存在其中 `c4-check\` 的 **target model** 匯出檔。

最後的輸出，人、另一個 skill 或之後的分析會讀它：

- **Run record** — `database\skill-runs\imp-home\{yymmdd}.{N}.yaml`。
- **Step saver** — `{skillGroups.common}\scripts\save_step.py`。
- **MD report** — `{reportDir}\imp-home\imp-home-{hub}-{command}-{yymmdd}.{N}.md`，帶著 **hub name**、**command** 與 Run Number，其中 `reportDir` 來自工作區的 [config.yaml](config.yaml)（在 Step 0 解析）——絕不把 report 目錄寫死。
- **target** — 來自 prompt 第二行，相對於工作區根目錄。
  它位於 report 目錄之外。
- **lifecycle record** — `{target}\.imp-home.json`。
- **target documents** — `{target}\docs\`。
- **target model** — `{target}\docs\c4\`。

# MUST FOLLOW

- **設計決定程式碼是什麼，而不是反過來。**
  **gen** 依據 **seed documents** 產生 **target code**，而 **update** 先改 **target documents**、後改 **target code**。
  任何時候都不會先寫程式碼、事後再描述它——那樣產出的設計是逐字稿，對下一位讀者毫無價值。
  唯一的例外是 **target model**，因為它是從程式碼畫出的圖：改了結構的 **gen** 或 **update** 在寫完程式碼之後重畫它，而它所依據的設計仍是先寫的。
- **`gen` 要在同一次執行裡，把它據以產生的那些文件，以及它們嵌入的 **seed model**，複製進 target。**
  沒有設計相伴的程式碼，是沒有人能核對的程式碼；而只留在 seed 裡的設計，會變成之後每一個 hub 都靜默共用的東西。
  如果那次複製沒有發生，那次 **gen** 就沒有完成。
- **lifecycle 是單向的，而第一次 `update` 會把門在身後關上：`gate.md` 的規則 1。**
- **`update` 會重讀比程式碼還舊的文件：`gate.md` 的規則 2。**
- **每一份文件都是一對，兩半一起動。**
  `Home-RSDC.md` 裡改了某一節，`Home-RSDC-tw.md` 就在同一次執行中、以同一個編號一起改；wireframe 那一對適用同一條規則。
  Step 3 以 **RSDC Checker** 的 `--tw` 檢查 `Home-RSDC.md`，如 `check_rsdc.md` 的規則 7 到 13 所說，並以 `check_parity.py` 檢查 wireframe 那一對。
- **`setup` 每個 target 只跑一次：`gate.md` 的規則 1。**
- **`test` 與 `run` 都不改變任何東西。**
  兩者中任一個發現缺陷時，都是指名那個缺陷然後停下；修它是一次 **gen** 或一次 **update**，看 **phase** 允許哪一個。
- **`gen` 與 `update` 不提供它們寫出來的東西。**
  寫與驗證是分開被要求的，因此一次疊代不必被收取一道沒有人現在想要的審閱的代價。
  因此這兩個 **command** 都要在結尾說出這個 hub **尚未**被執行過，並指名 **test**。
  - **它的代價值得說出來，而且兩者並不相同。**
    一次 **update** 仍然帶著 Step 3 自己的重新證明，在一份拋棄式副本上、用一個備用 port。
    一次 **gen** 什麼都沒帶：它結束時寫出了一個從來沒被啟動過的 `server.js`。
    要明白地說出來，而不是讓一份看起來乾淨的報告暗示了相反的事。
- **setup tool 只屬於 `setup`。**
  其他任何 **command** 都不得呼叫它。
  它會重新寫出 **target frame**，所以之後再呼叫它，會把這個 **target** 已經長成的樣子整個抹掉。
- **target 擁有它的程式碼與它的設計；seed 只是一個起點：`gate.md` 的規則 3。**
  **setup** 之後沒有任何 **command** 會修改 **seed**，而兩個 hub 被允許分岔——那正是讓它們成為兩個 hub、而不是同一個被渲染兩次的原因。
  代價是被接受的：日後對 **seed documents** 的修正不會抵達任何已經產生出來的 target。
- **絕不把某個 hub 寫死。**
  任何 **hub name**、target 路徑、port、標題、標籤或網址，都不得出現在本檔案、**seed** 或 **setup tool** 裡。
  prompt 指名 target，**skill config** 為它提供種子。
- **每次執行一個 target。**
  **command** 恰好套用在一個 **target** 上。
  一次執行絕不處理兩個，而且在 prompt 沒有指名時，也絕不退回去用「唯一的那一個」——它會問。
- **hub name 說的是這個 target 從什麼播種而來，不是它叫什麼。**
  **setup** 從 prompt 取得它並寫進 **lifecycle record**；**target** 目錄可以叫任何名字。
  因此兩個 target 可以從同一筆 **seed entry** 播種。
  `gate.md` 的規則 4 在 Step 0 檢查它，並給出 WARN。
- **每一個改動了 target 的 command 都要往 lifecycle record 追加一筆。**
  一個改動了 **target** 卻沒有把自己記下來的 **command**，會讓下一次執行去猜 **phase**，而上面那道閘門，好壞完全取決於它讀到什麼。
- **一個 mount 由一筆 registry 條目指名，絕不由打進 prompt 裡的一條路徑指名。**
  prompt 裡的路徑是一段會抵達檔案系統的、未經審閱的輸入；**app registry** 才是那份經過審閱的清單，而一個不在其中的 **mount source** 是一次停下、並說出該補什麼，不是一次猜測。
- **這個 skill 不啟動別的東西，也不修好別的東西。**
  唯一的例外是 **gen** 或 **update** 讓 **c4 skill** 重新畫出 **target model** 時，c4 skill 留下在跑的 Structurizr local。
  一顆目的地掛掉的按鈕，屬於擁有那個目的地的 skill。
  指名它，然後停下來。
  讓一個 app 變得可掛載，是它的 **owner skill** 的工作——如果缺了 `app.js`，就指名那個 **owner skill**，並停下來。
- 逐一執行 workflow 的每個 step，並顯示每個 step 的編號。
- **遵守 `run step N` 選擇子**：執行 Step N，然後停止。
  `run step 0` 開始一次新的執行。
  其他每一個 `run step N` 接續這個 skill 的上一次執行：使用它的 Run Number、Working Dir 與 run record，並從各 step file 讀先前 step 的輸出。
  prompt 若也寫了 **target** 或 **command**，它們必須與上一次執行的 `step_0.yaml` 相同：`gate.md` 的規則 5。
  不要執行後續的 step。
  它與 **run** 這個 command 不同——只有 `run step` 後面接一個數字才是選擇子，一個 prompt 可以同時帶有兩者。
- MD report 的表頭與形狀，遵守 [report-md-rules.md]({skillGroups.common}/rules/report-md-rules.md)。
- **step saver** 取得 Run Number、寫出 step file 並更新 run record，如 [save_step.md]({skillGroups.common}/scripts/save_step.md) 所說。
- 一次執行的 Working Dir，遵守 [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md)；Working Dir 放什麼，由 **CONFIGURATION** 列出。
  被閘門拒絕的執行停在 `step_0`，run record 依 run-data-rules.md 所說記下它。
- hub 與它的頁面的一切，遵守 **target documents**——**gen** 時是它據以產生的 **seed documents**；偏離它們的 **change request** 也寫進 **target documents**，如 Step 2 與 Step 3 所說。
- **在這個 skill 結束之前，顯示 server origin、target、MD report 與 run record**——只顯示這四個，並各自渲染成可點擊的 Markdown 連結。
  MD report 檔不在時，例如 `run step 0` 之後或閘門拒絕之後，不顯示 MD report。
  執行在寫出 run record 之前就停下時，不顯示任何路徑，並告訴使用者它停在哪裡。
  **server origin** 是一個 `http://` 網址，就以它自己連結，而且只由 **test** 與 **run** 這兩個會啟動伺服器的 **command** 顯示；**setup**、**gen** 與 **update** 則省略它，因為它們沒有留下 hub 的伺服器在執行。
  用 `{python} {skillGroups.common}/scripts/obsidian_link.py {reportDir}/imp-home/imp-home-{hub}-{command}-{yymmdd}.{N}.md --md` 印出的 Markdown 連結連到 MD report，因為工作區的根目錄是一個 Obsidian vault，這個連結會在 Obsidian 中開啟它，並顯示 script 寫出的任何警告；如果 script 以 1 結束，停下來，告訴使用者照 `common` skill group 的 forge-setup.md 的 step 8，把 workspace 的根目錄做成 Obsidian vault；**target** 與 run record 則維持工作區相對、使用正斜線的目標（例如 `[{yymmdd}.{N}.yaml](database/skill-runs/imp-home/{yymmdd}.{N}.yaml)`）。
  - 每一次執行都要這樣做，只有一個 step 的執行也一樣。

# Prompt Examples

## Prompt 1

```
/imp-home
artifacts/bios-home
setup
bios-home
mounts: imp-bios-logs, imp-bios-logs-search, imp-boot-times
```

## Prompt 2

```
/imp-home
artifacts/bios-home
gen
use black buttons.
```

## Prompt 3

```
/imp-home
artifacts/bios-home
update
use blue buttons, each button display only title.
```

## Prompt 4

```
/imp-home
InvHome
update
mounts: InvDataflow
```

`InvDataflow` 是第二種 **registry name**：這個 app 是由 `imp-app` 組裝的，而 `imp-app` 每被指向一個目錄就造出一個不同的 app，因此沒有單一的 app dir 可以拿來命名。
該條目帶有 `skill: imp-app`，而那正是當那個 app 還沒有 `app.js` 時，hub 會回報的內容。

## Prompt 5

```
/imp-home
artifacts/bios-home
test
```

## Prompt 6

```
/imp-home
artifacts/bios-home
run
```

## Prompt 7

```
/imp-home
artifacts/bios-home
test
run step 4
```

# Workflow

**command 決定這次執行怎麼走。**
沒有 `run step N` 時，Step 0 永遠執行，也是那道閘門被執行的地方。
Step 1 只在 **setup** 時執行，Step 2 在 **gen**，Step 3 在 **update**；Step 4 只在 **test** 與 **run** 時執行。

**沒有任何一個 command 同時既寫入又提供服務。**
**setup**、**gen** 與 **update** 結束時留下的是磁碟上的檔案，什麼都不啟動；**test** 與 **run** 啟動一個伺服器，什麼都不寫。
那個切分正是讓一次疊代只付出它所改動的成本的原因，也正是讓一次執行不會暗示它檢查了某個它從未看過的東西的原因。
代價是一次 **gen** 可以在它的 `server.js` 從未被啟動過的情況下就結束——這是被說出來的，不是被藏起來的。

## Step 0 - Warmup

- 找出 `{python}`，也就是 workspace 根目錄的 `.venv` 裡的 Python。
  macOS 與 Linux 上它是 `.venv/bin/python`，Windows 上是 `.venv\Scripts\python.exe`。
  後面 step 的每個 script 都以 `{python}` 執行：**setup tool** 需要 `PyYAML`。
  每個指令都在新的 shell 裡執行，新的 shell 不會沿用另一個指令啟動的 `.venv`。
  workspace 沒有 `.venv` 時，停下來。
  請使用者照 `common` skill group 的 forge-setup.md 第 3 步建立它。
  app 本身完全不需要 Python。
  **Node** 必須在 `PATH` 上；確認 `node --version` 有回應。
  沒有任何東西需要 `npm install`。

- 讀取 [config.yaml](config.yaml)，也就是 workspace 根目錄的設定檔，並找出這些值：
  - **`reportDir`**：MD report 的根目錄，從工作區的根目錄起算。
    本 skill 的報告放進 `{reportDir}\imp-home\`。
  - **`skillGroups`**：從群組名稱到其 skills 根目錄的對應表。
    本 skill 的目錄是 `{skillGroups.common}\skills\imp-home\`。
  - 把本 `SKILL.md` 中的每一個 `{python}`、`{reportDir}` 與 `{skillGroups.common}`，換成你找到的值。
    指令中與每一個連結目標中也要這樣做。
  - 如果 `config.yaml` 不存在，或缺少必要的鍵，就停止，並請使用者提供。

- 執行 workflow 之前，確認下列檔案都在本 skill 的目錄裡；缺了就停下，並說出缺哪一個：
  - **setup tool**
  - `{skillGroups.common}\skills\imp-home\scripts\test_hub.js`
  - **seed documents** 與 **seed model**

- 以 **step saver** 取得 Run Number 並寫出 run record：`{python} {skillGroups.common}/scripts/save_step.py --skill imp-home --new-run --prompt "<canonical skill invocation>" --model "<model>"`。
  它排在底下的閘門之前，所以被閘門拒絕的執行也會留下它的 run record。

- 這個 skill 不呼叫任何 API，也不需要任何一種憑證。

- prompt 符合 **Prompt Examples** 中的某一個例子。
  解析它，並找出這些項目：
  - **target**。
    如果一個都沒給就問；絕不自己挑一個。
  - **command**。
    任何不是 **command** 的字、或什麼都沒有，都是一次停下，並列出這五個 **command**。
  - **hub name** — 只在 **setup** 時，第四行。
  - **mount sources** — 選填，以逗號分隔。
  - **change requests** — 對 **gen** 與 **update** 而言，其餘每一行散文，每一行都是使用者所要求的一項改動。
    對 **test** 而言，其餘的散文行則是一項 **review focus**：要先去看的東西。
    **run** 不接受任何散文，而一次 **run** 帶著散文是一次停下，詢問是不是本來要 **test**。
  - 選填的 **`run step N`**。

- **執行 Gate**：`{python} {skillGroups.common}/skills/imp-home/scripts/gate.py --target <target> --command <command>`，prompt 有 `run step N` 時加上 `--run-step N`。
  整個 **lifecycle** 就靠這道檢查撐住。
  - 它以 `2` 結束時，顯示每一行 `[FAIL]`，並停下。
  - 顯示每一行 `[WARN]`，並繼續。
  - 留下它的規則 3 的 `[PASS]` 行給出的 fingerprint，給 `seedFingerprint` 用。
  - 如果 **lifecycle record** 在那裡就讀它，並從中取出 **phase**、`history` 與 `modelLags`；沒有 `modelLags` 的 record 算作 `false`。
  - 對一個已經有檔案、只是沒有 record 的 **target** 跑 **setup**，會重寫它的 **app config**、`start.cmd` 與 `README.txt`：閘門要求先跑 **setup** 時，都要說明這一點。

- **定案 hub name**，它的來源依 **command** 而不同：
  - **setup**：prompt 的第四行。
    如果它不在，就問——絕不退回去用 **target** 的最後一段路徑，因為那會從一筆沒有人選過的項目播種，而這個錯誤只會在後來以錯的 port 或錯的標題現形。
  - **gen**、**update**、**test**、**run**：**lifecycle record** 的 `hub` 欄位，也就是 **setup** 寫下它的地方。
    一份沒有這個欄位的 record 早於它存在；說出來並詢問這個 **target** 是從哪一筆 **seed entry** 來的，而不是用猜的。

- **只在 `setup` 時**，解析 **hub name** 的 **seed entry**。
  一個不是 `homes` 之鍵的 **hub name** 是一次停下，並列出哪些是。
  接著把每一個 **mount source** 透過 **app registry** 解析成一筆完整的 **link entry**，依 prompt 給出的順序；一個不是 **registry name** 的名稱是一次停下，並指名該補什麼。

- **對其他每一個 command**，讀取 **target** 裡的 **app config**，取得 port 與目前的 **link list**。
  此時一行 `mounts:` 就是一項 change request，以同樣的方式透過 **app registry** 解析。

- 對已解析的 **link list** 裡的每一個 **mount**，檢查它的 `appDir` 裡是否有 `app.js`。
  記下哪些有、哪些沒有——沒有的那一個，是它的 **owner skill** 還沒被執行，不是這裡的錯。

- **只在 `setup` 時**，檢查 **target** 的擁有權：在 **configs of other skills** 裡，搜尋是否有一份也宣稱擁有同一個目錄。
  如果有，就停下來、回報這兩個宣稱者，並問哪一個才是擁有者。

- 檢查 port 是否已經被佔用。
  有回應通常表示先前某次執行的伺服器還活著，這沒問題——說出來，並存下它已被佔用，讓 **test** 與 **run** 先把它停掉。

- 從 **hub name**、**command** 與 Run Number 推導出 MD report 的路徑。

- 儲存 `step_0.yaml`，內容包含：解析出來的 `{python}`、`reportDir` 與 `skillGroups.common`、**target**、**hub name** 及它從哪裡來、**setup** 時的 **seed entry**、**command**、從 **lifecycle record** 讀到的 **phase**、`history` 與 `modelLags`、閘門的判定、`seedFingerprint`、port 以及它是否被佔用、**link list** 與它的數量、每一個 **mount source** 與它解析成了什麼、哪些 mount 帶有 `app.js`、任何 **change requests** 或 **review focus**、Node 版本、Run Number、輸出路徑，以及 step 選擇子。
  以 **step saver** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。

- 顯示 **target**、**command**、**phase**，以及閘門判定了什麼。
  這個 step 裡建立 MD report 檔案是選擇性的。

## Step 1 - Setup the Target

- **只在 `setup` 這個 command 時執行。**
  對其他任何 **command**，直接跳到那個 command 所導向的 step。

- 從 `step_0.yaml`，把 **target**、**hub name**、**seed entry**、已解析的 **link list** 與每一個 **mount source** 讀回來。

- **執行 setup tool** 來寫出 **target frame**：
  - 每一個 **mount source** 傳一個 `--mount`，照 prompt 給的順序；這個工具透過 **app registry** 解析它，拒絕不在其中的名字，**seed entry** 已經掛載的就不再加。
  - 例如：`{python} {skillGroups.common}/skills/imp-home/scripts/setup_target.py --hub {hub name} --target {target} --mount {mount source}`
  - 它寫出的 **lifecycle record** 帶著 **phase** `setup`。
  - **它不寫 `server.js`。**
    一個 frame 不是一個 app；把 app 做出來是 **gen** 的事。
  - 它會拒絕一個缺漏的、空的、或帶著沒有 `label` 或沒有 `href` 之項目的 **link list**——一顆空白按鈕看起來像是應該要能用的東西。
    它會拒絕一個沒有 `appDir` 的 **mount**、一個 `href` 不是這個 origin 上之路徑的、一個會遮蔽 hub 自己某條路由的，或是兩個宣稱同一個 **mount prefix** 的。
  - 一個 `appDir` 裡沒有 `app.js` 的 **mount** 是**被回報，不是被拒絕**：那個 app 的 **owner skill** 還沒有跑過。

- **說出接下來是什麼**：**target** 現在有了一個 frame，而且沒有任何東西可以執行。
  下一個 **command** 是 **gen**。

- 儲存 `step_1.yaml`，內容包含：寫出的檔案與它們的大小、帶過去的 **link list**、每一個 **mount** 的就緒狀態，以及寫出的 **lifecycle record**。

- 執行 **Gate**：`{python} {skillGroups.common}/skills/imp-home/scripts/gate.py --compare <Working Dir>/step_0.yaml`。
  它以 `2` 結束時，把它的 `[FAIL]` 行寫進 MD report，並顯示給使用者。

- 以 **step saver** 更新 run record，加上 `--last`，因為它是 **setup** 的最後一個 step。

- 保存 MD report 檔。
  在檔案末尾加上一個 **Setup** 區段，並顯示它：寫出的 frame 與大小、帶過去的按鈕、任何被回報為尚未就緒的 mount，以及現在被記錄下來的 **phase**。

## Step 2 - Generate the App

- **只在 `gen` 這個 command 時執行。**
  對其他任何 **command**，直接跳到那個 command 所導向的 step。

- 從 `step_0.yaml`，把 **target**、**change requests** 與 **link list** 讀回來。

- **先讀 seed documents，並依據它們產生。**
  它們是規格，不是背景讀物：
  - `Home-RSDC.md` — §2.8 *Presentation Contract* 是頁面承載什麼、按鈕從哪裡來，§2.6 *Config Schemas* 是它讀的 **app config**，§2.7 *Derivation Rules* 是 **dead link** 的數量與 **mount prefix**，§2.9 *HTTP API* 是路由，§2.10 *Mountable Handler* 是一個 **mount** 需要什麼，§2.11 *Invariants* 是那些不變量；它的 Design 與 Coding 兩章，則是 component、配置、跳脫，以及程式碼怎麼寫。
  - `Wireframe.md` — §1 是頁面的結構、§2 是每顆按鈕必須承載的元素、§3 是那些不是 hub 頁面的頁面、§5 是頁面不得包含什麼。
  - 當一項 **change request** 與某份 **seed document** 衝突時，**對這個 target** 而言以那項要求為準——但要明白說出來，並在下面複製文件時把這個差異寫進 **target documents**。
    一個在它被產生的當天，程式碼與設計就彼此矛盾的 hub，事後沒有人核對得了。

- **寫出 target code** — `{target}\server.js` 與 `{target}\public\app.css` — 使其滿足上述文件與每一項 **change request**。
  之後的 **gen** 是針對同一批文件重新產生，而不是繞著上一次的結果打補丁。

- **接著把 seed documents 複製進 target**，成為 `{target}\docs\`：
  - 四份全部、兩種語言、在同一次執行裡——這正是讓 **target** 自我描述的東西。
  - 凡是這次 **gen** 偏離了某份 **seed document** 的地方，就修改那份副本，讓它描述的是**這個** hub，編號相同，並寫出那個偏離的代價。
  - 從這裡開始，那些副本就是 **target documents**，而 **seed documents** 對這個 hub 不再具有權威性。

- **接著把 seed model 複製進 target**，成為 `{target}\docs\c4\`：`workspace.dsl` 與 `views\`，不複製 `workspace.json` 或 `.structurizr\`，那是 Structurizr local 為一位檢視者寫的。
  這樣 **target documents** 嵌入的 view 就在它們旁邊，成為 `c4/workspace.dsl`，而其中每一個 `source` 都是從 **target** 根目錄起算的路徑，**target** 的目錄結構和 **seed** 的 `server\` 相同。
  - 凡是這次 **gen** 在程式結構上偏離了 seed——新增或拿掉一個檔、一個 store 或一個它連到的 system——就對 **target** 執行 **c4 skill**，並把它的 view 重新嵌入 **target documents**：

    ```
    /c4
    {target}
    ```

  - 只改了文字、按鈕或值的偏離，**target model** 保持原樣。
  - 程式結構的偏離要執行 **c4 skill** 時，在 Windows 上不執行它；在 macOS 或 Linux 上它停下時（例如少了 `structurizr` 程式），也照這樣處理：**target model** 保持原樣，`step_2.yaml` 的 `c4` 記下原因，**lifecycle record** 的 `modelLags` 設為 `true`，報告說明 **target model** 與 **target documents** 嵌入的 view 落後於程式碼，直到在 macOS 或 Linux 上的一次 **update** 重畫它。

- **往 lifecycle record 追加一筆**：一筆帶時間戳的 `gen`，並把 **phase** 設為 `gen`；上面沒有把 `modelLags` 設為 `true` 時，把它設為 `false`，因為 **target model** 這時是 **seed model**，或是 **c4 skill** 剛畫的那一份。

- **說出接下來是什麼，以及什麼沒有發生。**
  這個 **command** 寫出了一個 `server.js`，並沒有啟動它，所以這裡沒有任何東西是在執行狀態下被觀察過的。
  下一個 **command** 是 **test**，或者用 **run** 單純把它開起來。

- 儲存 `step_2.yaml`，內容包含：每一項 **change request**、據以產生的那些 seed 文件章節、寫出的程式碼檔案、複製過去的文件、記錄下來的每一項偏離、`c4`（**c4 skill** 有沒有重新畫出 **target model**，以及原因），以及追加的 **lifecycle record**。

- 執行 **Gate**：`{python} {skillGroups.common}/skills/imp-home/scripts/gate.py --compare <Working Dir>/step_0.yaml`。
  它以 `2` 結束時，把它的 `[FAIL]` 行寫進 MD report，並顯示給使用者。

- 以 **step saver** 更新 run record，加上 `--last`，因為它是 **gen** 的最後一個 step。

- 保存 MD report 檔。
  在檔案末尾加上一個 **Gen** 區段，並顯示它：
  - **Summary line**：寫出的程式碼、複製過去的文件、記錄了幾項對 seed 的偏離，以及這個 hub 尚未被執行過。
  - **Departures table**，欄位為：
    - **Change request**：使用者自己的原話。
    - **What the seed documents say**
    - **Recorded as**：現在承載它的那一節 **target documents**。

## Step 3 - Update the Target

- **只在 `update` 這個 command 時執行。**
  對其他任何 **command**，直接跳到那個 command 所導向的 step。

- 從 `step_0.yaml`，把 **target**、**change requests**、**link list** 與 `modelLags` 讀回來。

- **對每一項 change request，先決定它落在 target documents 的哪裡**，然後把它寫在那裡：
  - **照 target documents 自己說的範圍來分**：`docs\Home-RSDC.md` 的 §2.8 *Presentation Contract* 與 `docs\Wireframe.md` 的開頭，說哪一種句子屬於哪一份。
  - 一項在文件裡完全放不進去的改動，就是一項在程式碼裡同樣放不進去的改動。
    說出來並詢問，而不是只把它寫進程式碼。
  - **在這一次執行裡把每一對的兩半都寫好**，編號相同。
  - 依 **RSDC standard** 檢查每一個改過的章節，改正它不允許的地方。
  - **對一項移除了什麼的改動，在文件裡寫出它的代價**：這個 hub 從此不能再做什麼，以及那為什麼值得。
  - **照兩份設計文件自己的規則，不讓一份提到另一份。**

- **接著把 target code 改成與之相符**，修改 **target** 自己的檔案：
  - 行為與外觀改 `server.js` 與 `public\app.css`，**link list**、port 或標題改 **app config**。
  - **絕不呼叫 setup tool**，也絕不修改 **seed**。
  - 一項 `mounts:` change request 會被套用到 **link list** 上，透過 **app registry** 解析，每一個解析出來的 `appDir` 先把其中的 `\` 換成 `/`，再以絕對路徑寫入，並在它旁邊寫上該條目的 **owner skill**——hub 會在一個 mount 準備失敗時所提供的頁面上顯示那個擁有者，而少了它，一個備不起來的 mount 就說不出該去跑誰。

- **接著，凡是這次 update 改了程式結構的地方，重新畫出 target model**——新增或拿掉一個檔、一個 store 或一個它連到的 system——或從 `step_0.yaml` 讀回的 `modelLags` 是 `true` 時：
  - 對 **target** 執行 **c4 skill**，並把它的 view 重新嵌入 **target documents**：

    ```
    /c4
    {target}
    ```

  - 然後只對 **target documents** 的 `docs\Home-RSDC.md` 以 `--c4` 執行 **RSDC Checker**，`--work-dir` 是 Working Dir 裡的 `c4-check\`。
    - 例如：`{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "{target}/docs/Home-RSDC.md" --c4 "{target}/docs/c4/workspace.dsl" --work-dir "checkpoints/imp-home/{yymmdd}.{N}/c4-check"`
    - 同一次執行中再跑一次，它會清掉 `c4-check\` 裡前一次的匯出檔，再重寫。
  - 一行 `[FAIL]` 就是 **target documents** 與從 **target code** 畫出的 **target model** 不一致的一處。
    改正這次 update 弄錯的那一半，再執行一次 checker，直到它沒有任何一行 `[FAIL]`；然後把 **lifecycle record** 的 `modelLags` 設為 `false`。
  - checker 以 `[WARN]` 說比對被略過時，不算通過：`step_3.yaml` 的 `rsdcCheck` 記為略過，並寫出原因。
  - 只碰到文字、按鈕或值、而且 `modelLags` 是 `false` 的改動，**target model** 保持原樣，checker 也不執行；在報告裡說明。
  - 程式結構的改動、或為 `true` 的 `modelLags` 要執行 **c4 skill** 時，在 Windows 上既不執行它也不執行 checker；在 macOS 或 Linux 上它停下時（例如少了 `structurizr` 程式），也不執行 checker：**target model** 保持原樣，`step_3.yaml` 的 `c4` 記下原因，**lifecycle record** 的 `modelLags` 設為 `true`，報告說明 **target model** 與 **target documents** 嵌入的 view 落後於程式碼，直到在 macOS 或 Linux 上的一次 **update** 重畫它。

- **接著檢查這次 update 改過的 target documents 的 twin**：
  - 對 `docs\Home-RSDC.md` 與 `docs\Home-RSDC-tw.md` 執行帶 `--tw` 與 `--keep` 的 **RSDC Checker**，把它印出的內容存成 Working Dir 中的 `rsdc-check-tw.txt`。
    - 例如：`{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "{target}/docs/Home-RSDC.md" --tw "{target}/docs/Home-RSDC-tw.md" --keep "{skillGroups.common}/references/tw-keep-english.md"`
  - 對 `docs\Wireframe.md` 與 `docs\Wireframe-tw.md` 執行 chinese skill 的 `check_parity.py`，把它印出的內容存成 Working Dir 中的 `parity-wireframe.txt`。
    - 例如：`{python} {skillGroups.common}/skills/chinese/scripts/check_parity.py --en "{target}/docs/Wireframe.md" --tw "{target}/docs/Wireframe-tw.md"`
  - 對每個 `[FAIL]` 改正 twin，用和英文那一半相同的編號，再執行一次檢查，直到它不再給出 `[FAIL]` 行。

- **把這次改動可能弄壞的東西重新證明一次**，在一個備用 port 上、針對一份拋棄式的 **target** 副本——絕不用真正的 port、也絕不用 **target** 本身。
  把這份副本放在 Working Dir 裡的 `target-copy\`；探測結束時它仍留在那裡。
  **target documents** 的 Verification Obligations 列出了那些義務；重跑這次改動可能碰到的那幾項：
  - 如果有任何東西碰到了 label、href 或 note 抵達 markup 的方式，就重測跳脫。
  - 如果有任何東西碰到了路由，就重測掛載——包含一條**巢狀**路徑、一個裸 prefix、一次 throw、一次 rejection、一個**漏網的**非同步失敗，以及一個沒有 `app.js` 的 mount。
  - 指名 `test_hub.js` 的義務，以 `node {skillGroups.common}/skills/imp-home/scripts/test_hub.js --run {yymmdd}.{N} checkpoints/imp-home/{yymmdd}.{N}/target-copy` 重跑，帶入這次執行的 Run Number；它把 hub 複本放在 Working Dir 裡的 `test-hub\`。
    同一次執行中再跑一次，它會重寫 `test-hub\`，前一次的複本就不見了。

- **往 lifecycle record 追加一筆**：一筆帶時間戳的 `update`，並把 **phase** 設為 `update`。
  如果這是第一筆，就明白說出 **setup** 與 **gen** 現在對這個 **target** 已經關閉。

- **說出接下來是什麼，並且精確地說出上面那些探測證明了什麼、沒證明什麼。**
  它們是對著一份拋棄式副本跑的，所以它們證明的是這項改動沒有弄壞它們所涵蓋的那些東西——不是證明了 **target** 能提供服務。
  下一個 **command** 是 **test**，或者用 **run** 單純把它開起來。

- 儲存 `step_3.yaml`，內容包含：每一項 **change request**、它改動的文件章節、它改動的程式碼檔案、`c4`（**c4 skill** 有沒有重新畫出 **target model**，以及原因）、`rsdcCheck`（**RSDC Checker** 的引數與它通過、失敗的數目，或 `—`）、重跑的探測與它們的結果，以及追加的 **lifecycle record**。

- 執行 **Gate**：`{python} {skillGroups.common}/skills/imp-home/scripts/gate.py --compare <Working Dir>/step_0.yaml`。
  它以 `2` 結束時，把它的 `[FAIL]` 行寫進 MD report，並顯示給使用者。

- 以 **step saver** 更新 run record，加上 `--last`，因為它是 **update** 的最後一個 step。

- 保存 MD report 檔。
  在檔案末尾加上一個 **Update** 區段，並顯示它：
  - **Summary line**：有幾項 change request、這次執行是不是那一次關閉了先前那些 command 的執行、**target model** 有沒有重新畫出以及 **RSDC Checker** 給了什麼，以及 **target** 本身尚未被提供過。
  - **Changes table**，欄位為：
    - **Change request**：使用者自己的原話。
    - **Document**：它被寫進那一對文件的哪一節。
    - **Code**：它接著改動了哪些 target 檔案。
    - **Proved by**：為它重跑的那個探測，或是為什麼不需要。

## Step 4 - Serve and Review the Target

- **只在 `test` 與 `run` 這兩個 command 時執行。**
  沒有別的 **command** 會啟動伺服器。

- **`test` 跑完整個 step；`run` 在伺服器一有回應時就停下。**
  一次 **run** 啟動它、詢問 `/healthz`、報出 **server origin**，然後結束——它不拿頁面去跟 **app config** 比對，也完全不去看那個頁面。
  這就是這兩個 **command** 的全部差別：**test** 是為了知道這個 hub 是不是對的，**run** 是為了使用它。
  一次以「對頁面下判斷」作結的 **run**，已經悄悄變成了一次 **test**，而那比兩者中任何一個都更糟，因為 caller 要的既不是前者也不是後者。

- **對 `test` 而言，這個 step 有兩半，而且依這個順序執行：先是被檢查的，後是被判斷的。**
  前者由 script 執行，而且是 deterministic 的；後者兩者皆非，也無法被弄成那樣。
  **被檢查的那一半通過，不等於這個 step 通過**——在一個沒有人會想用的頁面上，那一半裡的每一項檢查都會通過，而這正是被判斷的那一半存在的全部理由。
  一次只回報前半就停下的 **test**，並沒有完成這個 step。

- 從 `step_0.yaml`，把 **target**、**command**、**phase**、port 與它是否被佔用、Node 版本，以及 **review focus** 讀回來。

### The checked half

- **把伺服器當成背景行程啟動**，並讓它繼續跑——它是一個伺服器，不是一支一次性 script，而這一半是在它有回應時結束，不是在指令返回時結束。
  - 例如：`node {target}/server.js`
  - 使用絕對路徑。
    hub 會把每一條路徑都相對於它自己的目錄解析，因此 **target** 是它唯一能執行的地方。
  - 如果 port 先前已被佔用，先把那個伺服器停掉，而不是再啟動一個根本綁不上去的。

- **繼續之前先確認伺服器有回應。**
  詢問 `{server origin}/healthz`，它會回傳標題、連結數量、其中有多少是 **dead links**、每一個 **mount** 與它的狀態，以及組裝時間。
  **一次 `run` 到這裡就結束**，報出 **server origin** 與 `/healthz` 說了什麼。

- **拿 app config 去核對所提供的頁面，而不是拿原始碼去核對。**
  抓取 `/` 並把它的 anchor 與 **app config** 的 label 與 href 逐一依序比對；再照 **target documents** 對所提供頁面的其他規則核對它，例如它可以載入什麼、按鈕長什麼樣子。
  對每一個 **mount**，也詢問它的 prefix，並記下回應了什麼。

- **在相信一個探測回報了什麼之前，先問它究竟能證明什麼。**
  一個根本不可能失敗的檢查，或是一個被函式庫悄悄替 hub 滿足掉的檢查，讀起來跟一個通過了的檢查一模一樣——被自動跟隨的轉址、只在根路徑上被詢問過的 mount、用錯大小寫讀到的標頭。
  凡是設計指明了一項證明需要什麼，就照做：prefix 剝除要用一條 **nested** 路徑，轉址本身要看它自己，而不是看它導向了什麼。

### The judged half

- 這一半不用 script。
  打開頁面，像讀者那樣看它。
  這一半是判斷。

- 用看的去確認，而不是信任剛剛蒐集到的那些數字：按鈕就是依序排列的 **link list**；每一個網址逐字讀起來都正確；頁面載入什麼、按鈕長什麼樣子，都合乎 **target documents** 的要求。

- **看 prompt 要求看的東西，然後再看整個頁面。**
  外觀是由頁面來回答的，絕不是由一個狀態碼來回答——一份被抓取到的樣式表，不等於一份讀起來好看的樣式表。
  在某件事是推論出來、而不是親眼看到時，明白說出來。

- **拿頁面逐一元素去核對 target documents 的 wireframe**，照它自己標為必要的每一列：
  - 頁面缺少 wireframe 所要求的東西，是一個缺陷。
    指名它；不要在這裡修它。
  - 頁面帶著 wireframe 沒有列出的東西，同樣是一個缺陷：要嘛那個元素該拿掉，要嘛 wireframe 早該把它寫進去。
    指明是哪一種，然後放著。
  - **回報它然後停下——這個 **command** 記不了它。**
    wireframe 自己的缺陷區段是一份 **target document**，而只有 **update** 會寫那些。
    所以在這裡發現的缺陷，會晚一個 **command** 才被寫下來，由下一個跑 **update** 的人寫。
    那是 **test** 什麼都不改變的代價，而報告必須帶足夠的東西，讓那一次 **update** 不必重新觀察任何事情就能寫出來。

- **說出讀者在每一顆按鈕上會遇到什麼**——包含這個 skill 不探測任何東西，所以一顆指向已停止 app 的按鈕，看起來跟一顆指向執行中 app 的按鈕一模一樣；以及 **target documents** 說一個 **dead link** 怎麼呈現。
  替每一個 **mount** 指名 **app config** 為它記載的 **owner skill**；其他按鈕的目的地沒有記錄擁有者，就說沒有記錄，不要猜。

- **一個 mount 是這個 skill 唯一能為之發言的目的地。**
  它的狀態是在啟動時讀到的，所以逐一說出它有沒有起來；對於沒起來的那一個，指名它的 app dir 與它的 **owner skill**——然後停下來，因為讓它變得可掛載是那個 skill 的工作。

- 不要修好一個目的地、不要重啟另一個伺服器，也不要修改另一個 skill 的產出。

- 儲存 `step_4.yaml`。
  **一次 `test` 記下** **server origin**、綁定的 port 與 host、行程 id、Node 版本、`/healthz` 的回應、anchor 比對結果、每一個 **mount** 的狀態、被審視過的按鈕、**dead link** 的數量、看了什麼以及它顯示了什麼、wireframe 對帳結果、整體狀態，以及建議的下一個 **command**。
  **一次 `run` 只記下其中前五項**——origin、port 與 host、行程 id、Node 版本、`/healthz`——因為它別的什麼都沒看到。

- 執行 **Gate**：`{python} {skillGroups.common}/skills/imp-home/scripts/gate.py --compare <Working Dir>/step_0.yaml`。
  它以 `2` 結束時，把它的 `[FAIL]` 行寫進 MD report，並顯示給使用者。

- 以 **step saver** 更新 run record，加上 `--last`，因為它是 **test** 或 **run** 的最後一個 step。

- 保存 MD report 檔。
  對一次 **test**，在檔案末尾加上一個 **Serve and Review** 區段並顯示它；對一次 **run**，則是 **Serve** 區段。
  - **一次 `test` 的區段承載下面那些表格與判定。**
  - **一次 `run` 的區段只有一行 summary，沒有別的**：**server origin**、有幾顆按鈕、有幾個是 **dead links**，以及有幾個 **mounts** 起來了——這些全都是從 `/healthz` 讀來的，而不是從頁面。
    它不帶表格、也不帶判定，因為它什麼都沒看。
  - **Summary line**：**server origin**、有幾顆按鈕、有幾個是 **dead links**、有幾個 **mounts** 起來了、這個 hub 就目前這樣是否可用，以及 **phase** 說接下來是哪一個 **command**。
  - **Buttons table**，欄位為：
    - **Label**
    - **Href**：逐字照登，就跟 **app config** 所承載的一模一樣。
    - **Note**
    - **State**：已渲染、**dead link**，或是 **mount** 加上它的 prefix 回應了什麼。
  - **Mounts table**，欄位為：
    - **Prefix**
    - **App dir**
    - **Owner skill**：**app config** 為它記載的那一個。
    - **Answered**：從那個 prefix 回來的東西。
  - **Per-button notes**：讀者在每一個目的地會遇到什麼，以及 mount 的 **owner skill**，或沒有記錄擁有者。
  - **Notes**：wireframe 對帳結果、關於這次執行改了什麼是親眼看到而非推論出來的部分，以及任何 **target documents** 視之為代價而非缺陷的東西，都以「代價」指名，好讓後來的讀者不會又把它重新翻出來。
