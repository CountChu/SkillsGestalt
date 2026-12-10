---
name: imp-dodo-ctl
description: >-
  imp-dodo-ctl 的繁體中文閱讀版。這份不會被執行：SKILL.md 才是會跑的那一份。
---

> **這份不執行。** 它是 [SKILL.md](SKILL.md) 的繁體中文翻譯，只供閱讀與審閱之用。
> 真正被執行的是 `SKILL.md`；任何變更都先寫在那裡，再在同一次執行中同步到這裡。
> 兩邊的標題（六個區段標題與每個 `## Step N - ` 標題）刻意保持英文原樣，
> 好讓兩份文件能並排對照，一眼看出有沒有漏掉什麼。

# TERMINOLOGY

在每一個 skill 裡都是同一個意思的詞。

- **`run step N`** — 放在 prompt 結尾、用來識別某一個 step 的選擇子。
- **Run Number** — 一次執行的編號 `{yymmdd}.{N}`。
  `{N}` 是這個 skill 在那一天的執行序號，從 1 開始。
- **Working Dir** — 一次執行所用的目錄，存放這次執行所有的 working data：它的 step 檔與暫存檔。
  這個 skill 的 Working Dir 是 Checkpoint Dir，由 **CONFIGURATION** 列出。
- **Checkpoint Dir** — 位於 workspace 根目錄 `checkpoints\` 的 Working Dir。
- **Step file** — Working Dir 中的 `step_{N}.yaml`。
- **Run record** — 記下一次執行的 prompt、AI model、時間與結果的檔案。
- **MD report** — skill 寫進工作區報告目錄的 Markdown 報告，放在以該 skill 命名的資料夾中。
- **no forward-reference** — 一個 step 絕不可依賴排在它後面的 step。
  為了控制流程而指名後面的 step 不算違反；借用該 step 的輸出才算。

# DEDICATED TERMINOLOGY

這個 skill 的領域專屬詞彙。
定義由 glossary 擁有——step 使用該詞，而不重述它的意思。

- **the app** — DodoCtl：一個以 `node server.js` 啟動的 Express server，服務一個列出某個 dodo 檔的任務並執行它們的頁面。
  每個 workspace 組裝自己的一份，名稱由 **skill config** 的 `dodoCtl.config.title` 給：InvestForge 的 InvForgeCtl、InvestTrade 的 InvTradeCtl、InvestFeed 的 InvFeedCtl。
  與這個工作區裡其他的 app 不同，它有安裝而來的相依套件；**design document** 的 4.3 節說明那樣的代價。
- **design document** — [references/DodoCtl-RSDC.md](references/DodoCtl-RSDC.md)。
  依 **RSDC** 標準撰寫，它決定*這個 app 必須是什麼*。
  這個 skill 決定*如何建造並證明它*。
- **RSDC** — Requirements、Specification、Design、Coding：**design document** 的四個編號部分。
- **wireframe** — [references/Wireframe.md](references/Wireframe.md)：頁面的元素清單——每個面板、控制項、卡片組成部分與狀態——讀自**執行中**的頁面，而不是照標記寫出來的。
- **component** — **the app** 的一個可實作單位，列在 **design document** 的 3.2 節。
  底下恰好有一個 step 擁有它。
- **contract** — 決定某個 **component** 必須做到什麼的 **design document** 章節；頁面的話再加上 **wireframe**。
- **acceptance** — 該 **component** 在 **design document** 4.4 節中的那一列。
  它是這個 skill 對「已證明」的唯一定義。
- **app dir** — app 執行所在的目錄，由 **skill config** 的 `dodoCtl.appDir` 指名。
  除了 **untouchable directories** 之外，它是 **build product**。
- **build product** — 這個 skill 的組裝會覆寫掉的檔案。
  在那裡做的編輯會在下一次組裝時消失，而且不留下任何 diff 說明失去了什麼。
- **untouchable directories** — **app dir** 裡的 `node_modules\` 與 `.doit-db\`。
  前者是安裝的結果，後者是 app 自己的執行狀態。
  組裝從不寫入這兩者，它們也都不是原始碼。
- **skill root** — `{skillGroups.common}\skills\imp-dodo-ctl\`，存放每個 **component**、**design document**、**wireframe** 與 **build_app.py**。
- **build_app.py** — assembler，**skill root** 下的 [build_app.py](build_app.py)。
  它讀 **skill config**，把各元件複製覆蓋到 **app dir**，並寫出 **app config**。
  它是這個 skill 自己的工具，不是 app 的一部分——app 從不組裝自己。
- **app config** — app dir 中與 `server.js` 並列的 `app.config.json`，攜帶埠，以及各個 dodo 檔與其任務清單。
  這個工作區裡另一個 app 也會讀它；2.2 節說明這帶來的限制。
- **skill config** — 工作區 [config.yaml](config.yaml) 的 `dodoCtl` 區塊，由 `gen_config.py` 從 `config.shared.yaml` 的 `dodoCtl` 區塊做出。
  它攜帶 `dodoCtl.appDir` 與 **app config keys**，是「app 會讀到的值」被寫下來的唯一地方。
  它放在工作區而不是 **skill root**，因為每個工作區都從這一個 skill 組裝自己的 app。
  要改它就改 `config.shared.yaml`，絕不改 `config.yaml`。
- **app config keys** — **skill config** 的 `dodoCtl.config` 區塊底下的各個 key。
  **build_app.py** 以**同名**把每一個複製進 **app config**；它不改名。
- **dodo file** — 一個由 `task_*` 函式組成的 Python 檔案，app 會列出並執行它。
  它是這個 app 的**輸入**，不是它的一部分，而且住在 **app dir** 之外。
- **probe dodo file** — 為了驗證而寫的 dodo 檔，帶著結果已知的簡單任務。
  它是「不啟動這個工作區的任務」也能到達某個執行狀態的方法。
- **the handler** — app 可掛載的進入點：呼叫一次 `createApp()` 即完成準備，回傳負責回應請求的函式，且不綁定任何埠。
  3.2 節的元件 7。
- **the deviations** — **design document** 的 4.3 節：這個 app 偏離工作區標準 app 形狀之處，每一項都連同代價一起記錄。

# CONFIGURATION

這個 skill 執行時所用的具體值。

- **skill root** — `{skillGroups.common}\skills\imp-dodo-ctl\`。
- **skill config** — 工作區根目錄 `config.yaml` 的 `dodoCtl` 區塊。
- **shared report rules** — `{skillGroups.common}\rules\report-md-rules.md` 與 `{skillGroups.common}\rules\run-data-rules.md`。
- **save_step.py** — `{skillGroups.common}/scripts/save_step.py`。

- **Working Dir** — Checkpoint Dir，`checkpoints\imp-dodo-ctl\{yymmdd}.{N}\`，存放 step 檔，以及驗證時做出的每一份 app 複本與每一個 **probe dodo file**。

- **Run record** — `database\skill-runs\imp-dodo-ctl\{yymmdd}.{N}.yaml`。
- **MD report** — `{reportDir}\imp-dodo-ctl\imp-dodo-ctl-{yymmdd}.{N}.md`，其中 Run Number 是 Working Dir 的 Run Number，`reportDir` 來自工作區的 [config.yaml](config.yaml)（在 Step 0 解析）——絕不可寫死報告目錄。
  它的 **Run record** 欄給出 run record 的路徑。

# MUST FOLLOW

- 必須逐步執行 workflow，並顯示每個 step 編號。
- 每個 step 必須自成一體。
  **No forward-reference.**
- 程式能以 deterministic 方式完成的 step，必須以 script 執行。
  需要閱讀、判斷或摘要的 step **不得**寫成 script——把它寫成自然語言指示，由 agent 直接執行。
- **遵守 `run step N` 選擇子**：執行 Step N 然後停止；絕不執行更後面的 step。
  `run step 0` 開始一次新的執行。
  N 大於 0 的 `run step N` 不取新的 Run Number：它接續這個 skill 最新的一次執行，也就是 `database\skill-runs\imp-dodo-ctl\` 中 Run Number 最大的那一次，從那次執行的 step 檔讀取所需的資料，並以 **save_step.py** 把它的 prompt 加進那次執行的 run record：Step N 的那次儲存也給出 `--prompt "<canonical skill invocation>" --model "<model>"`。
  這個 skill 還沒有任何一次執行時，就說明這點並停下。
- **design document 是正本。**
  當程式碼與設計不一致時，設計獲勝、程式碼要改——除非該不一致本身就是發現，那就說出來，並且先改設計。
- **設計變更首先是設計變更，而且兩種語言一起改。**
  被要求的行為要在同一次執行中，以相同的章節編號寫進 `DodoCtl-RSDC.md` 與 `DodoCtl-RSDC-tw.md`，然後任何元件才能動。
  兩份漂移掉的文件不再說明這個 app 是什麼；它們是在互相爭論。
  頁面的變更同時也是 **wireframe** 的變更，兩種語言一起，並重新掃描執行中的頁面——逐一元素讀自 live DOM，先到達每個狀態再寫下來。
- **這個 skill 不承載任何架構與任何 UI 細節。**
  app 必須是什麼在 **design document**；頁面包含什麼在 **wireframe**。
  step 指名它的 **contract** 與 **acceptance**，到此為止。
  在這裡重複一條規則、一個端點、一個欄位、一份檔案配置、一個面板或一個卡片組成部分，就是為已經有家的東西再抄一份，而兩者終將漂移。
- **step 的 Purpose 說的是它為何是一個 step，而不是它的元件在做什麼。**
  元件在做什麼是 **design document** 3.2 節的*單一職責*欄位。
  滑進去描述元件的 Purpose 就成了架構，而上一條規則禁止那件事。
- **絕不為了測試 UI 而啟動這個工作區的任務。**
  每一個設定中的任務都會做真正的事——爬取、報告、儀表板上傳——而其中一個會開啟一個應用程式並跑八組測試。
  要到達某個執行狀態，用一個跑在閒置埠上的 **probe dodo file**，絕不是對著真的東西按 Run。
  這是這個 app 的破壞性動作防線，而「就試一次看看」沒有任何一種版本在這條線之內。
- **絕不寫入 untouchable directories。**
  組裝讓 `node_modules\` 與 `.doit-db\` 維持原樣。
  前者重建要花一次安裝；後者是 app 自己的執行狀態，在執行中途摧毀它，會讓任務死於一個看起來像是 app bug 的資料庫錯誤。
- **編輯 skill root 底下的元件，絕不編輯 app dir。**
  app dir 是 **build product**；在那裡的編輯會在下一次組裝時消失，而且不留下任何 diff 說明失去了什麼。
- **絕不為了讓某個變更通過而放寬防護。**
  防護是 **design document** 的 4.2 節。
  若某個變更被其中一條擋住，那個變更就是錯的：說出來，並提出那個不會被擋住的版本。
  要注意這裡分量最重的是哪一條：列出一個 dodo 檔會**執行**它，所以設定中的 allow-list 正是擋在瀏覽器與任意程式碼之間的東西。
- **the deviations 要嘛慎重地移除，要嘛完全不動。**
  4.3 節記錄了這個 app 偏離工作區標準形狀之處，以及每一項偏離的代價。
  採用標準形狀是一個要單獨下的決定，事後並要重新證明這個 app——絕不是某個本來在做別的事的變更的副作用。
- **依 contract 建造，再對 acceptance 檢查。**
  動元件之前先讀指名的章節，照著實作，然後對 4.4 節裡它的那一列證明它——而不是對寫在這裡的某張檢查表。
- **對著執行中的 app 證明變更，而不是對著程式碼。**
  step 結束於「app 被啟動了、被改動的路徑被走過了、回來的東西被讀過並引用了」，而不是結束於「程式碼看起來沒問題」。
  對頁面而言，這表示要在其 script 執行後讀取 live DOM：一個頁面可以在每個請求上都回 200，卻仍然什麼都沒繪製出來。
- **讓目錄樹維持原狀。**
  複製 app 或寫 **probe dodo file** 的驗證，把複本與 probe 放進 Working Dir，並留在那裡：skill 不從 Working Dir 移除任何東西。
  在閒置埠上啟動了 server 的驗證，在本次執行結束前停止它。
  停止探測用 server 要**依埠**進行，絕不要依命令列樣式——`node server.js` 會匹配到這個工作區裡其他每一個 app，而把它們殺掉並不是使用者要求的事。
- **每個有所改動的 step，都要在結束前把它寫進 MD report**，以自己的 `### ` 區塊放在 `## Changes` 底下，好讓只跑單一 step 的執行也留下紀錄。
- MD report 的表頭與形狀，遵循 `{skillGroups.common}\rules\report-md-rules.md`。
- **save_step.py** 取得 Run Number、寫出 step file 並更新 run record，如 [save_step.md]({skillGroups.common}/scripts/save_step.md) 所說。
- 一次執行的 Working Dir，遵守 [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md)。
- **在 skill 結束之前，顯示 MD report 與 run record 的路徑**——只顯示這兩個路徑，絕不顯示其內容，並且兩者都以可點擊的 Markdown 連結呈現，絕不用 inline code 或純文字。
  - **MD report** 用 `.venv/bin/python3 {skillGroups.common}\scripts\obsidian_link.py {reportDir}\imp-dodo-ctl\imp-dodo-ctl-{yymmdd}.{N}.md --md` 印出的 Markdown 連結——工作區的根目錄是 Obsidian vault，所以連結會在 Obsidian 打開報告。
    script 寫出警告時，把警告給使用者看；script exit 1 時停下來，告訴使用者照 `common` skill group 的 forge-setup.md 的 step 8，把工作區的根目錄設成 Obsidian vault。
  - **run record** 用工作區相對、正斜線的目標連結（例如 `[{yymmdd}.{N}.yaml](database/skill-runs/imp-dodo-ctl/{yymmdd}.{N}.yaml)`）。
  - 每一次執行都要這麼做，包含像 `run step 0` 這樣的部分執行。

# Prompt Examples


## Prompt 1

```
/imp-dodo-ctl
add ../InvReport/dodo.py as another file
```

## Prompt 2

```
/imp-dodo-ctl
run step 11
```

## Prompt 3

```
/imp-dodo-ctl
The heading says "InvForgeCtl — nope.py" for a file that was refused.
Leave it on the previous file until the task list actually loads.
```


# Workflow

Step 1 到 Step 10 各自擁有一個 **component**。
它們的執行方式相同，共通的形狀在此說明一次，而不是在十個 step 裡各重複一遍：

1. **讀 contract** — step 指名的 **design document** 章節；若是頁面 step，再加上 **wireframe**。
   它決定該元件必須做到什麼。
2. **決定這個 step 跑不跑。**
   當變更觸及此元件、或此元件不存在、或它與其 contract 不一致時就跑。
   否則說明它被略過以及為什麼。
3. **若變更會改動 contract，先改 contract** — 兩種語言，同一章節編號 — 若是頁面，還要重新掃描執行中的頁面以更新 **wireframe**。
4. **建造或修改元件**，放在 **skill root** 底下，使其符合 contract。
5. **證明它**，對著該元件的 **acceptance**，在 app 執行中進行。
   引用回來的內容。
6. **記錄它**，寫進該 step 的 step 檔，並在 MD report 的 `## Changes` 底下以 `### ` 區塊呈現：
   讀了哪些 contract 章節、改了什麼、證明是什麼。

**Step 1 到 Step 10 都沒有 script。**
它們每一個都取決於「讀一份 contract 並據以判斷程式碼」，而 **MUST FOLLOW** 裡的規則說，這樣的 step 要寫成指示而不是程式。
Step 11 是例外：
組裝資料夾是 deterministic 的，所以它執行 **build_app.py**。

以上這些都不需要在 step 裡重述一遍。
底下每個 step 所增加的，只有一個 **Purpose**、它擁有的元件、它的 contract 章節，此外沒有別的。

**Purpose 說的是這個 step 為何是一個 step** — 把它併進隔壁 step 的話，這個 skill 會失去什麼。
它絕不說元件在做什麼：那是 **design document** 3.2 節的*單一職責*欄位，在這裡再抄一份只會與原本那份漂移。


## Step 0 - Warmup

- **Purpose**: 把 prompt 轉成計畫——哪些元件、對著哪些章節——並在任何一行程式碼移動之前，先把 contract 的變更定案。

- 先執行 `.venv`。
  **build_app.py** 需要它，而它也正是 app 自己的子行程會解析到的環境。

- 確認 Node 與 `doit` 可用（`node --version`、`doit --version`）。
  app 以這台機器上既有的版本為目標。

- 讀工作區根目錄的 [config.yaml](config.yaml)，並解析：
  - **`reportDir`**：MD report 的根目錄，從工作區根目錄算起——這個 skill 的報告放在 `{reportDir}\imp-dodo-ctl\` 底下。
  - **`skillGroups`**：群組名稱 -> skills 根目錄的對應表——**skill root** 是 `{skillGroups.common}\skills\imp-dodo-ctl\`，**shared report rules** 在 `{skillGroups.common}\rules\` 底下。
  - **`dodoCtl`**：**skill config**。
  - 在底下的 step 中（包含指令裡），凡出現 `{reportDir}` 或 `{skillGroups.common}` 之處，一律代入解析後的值。
  - 若 `config.yaml` 不存在、或缺少必要的 key，停下來詢問使用者。

- 讀 **skill config** 取得 `dodoCtl.appDir` 與 **app config keys**。
  app 會讀到的 key 屬於它，不屬於別處。
  工作區沒有 `dodoCtl` 區塊時，停下來，告訴使用者在 `config.shared.yaml` 加上一個，並執行 `gen_config.py`。

- 執行 workflow 前，先檢查下列檔案存在。
  - `{skillGroups.common}\skills\imp-dodo-ctl\build_app.py`
  - `{skillGroups.common}\skills\imp-dodo-ctl\references\DodoCtl-RSDC.md`
  - `{skillGroups.common}\skills\imp-dodo-ctl\references\Wireframe.md`

- prompt 會是上面 **Prompt Examples** 所示形式之一。
  解析出：
  - **the change** — app 必須有什麼不同，用使用者自己的話。
    只指名 app 卻沒有動詞的 prompt，是在問該改什麼，不是在要求重建。
  - **the step selector** — `run step N`，若有的話。

- 若缺少必要輸入，向使用者索取。

- 讀 **design document**；變更觸及頁面時，再讀 **wireframe**。
  然後說出這次變更觸及哪些 **components**、各自將對著 contract 的哪些章節建造。
  在任何東西移動之前先取得同意。

- 判斷這次變更是否改動 contract。
  若會，說出哪些章節要動，並在任何元件動之前，先以相同章節編號改好兩種語言的版本。
  只改變*建造方式*的變更不會改動任何章節。

- 說明這次變更是否觸及 **the deviations** 之一。
  若是，明白說出來，並在任何東西移動之前把它當成一個獨立的決定定案——它不會被一個本來在做別的事的變更順手帶著走。

- 儲存 canonical skill invocation，供後續 step 參考。

- 以 **save_step.py** 取得 Run Number 並寫出 run record：`.venv/bin/python3 {skillGroups.common}/scripts/save_step.py --skill imp-dodo-ctl --new-run --prompt "<canonical skill invocation>" --model "<model>"`。
  它印出 Run Number，並建立 Working Dir。

- 以 **save_step.py** 更新 run record，它也寫出 `step_0.yaml`：`--run <run_number> --step 0`，以 `--set` 與 `--json` 給出 `step`、`runNumber`、`workingDir`、`mdReport`、`change`、`componentsTouched`、`contractSections`、`contractChanged`、`deviationsTouched`、`appDir`、`appConfigKeys`。
  這個 step 不一定要建立 MD report 檔案，因為此時可能還沒有有意義的結果。


## Step 1 - The app config

- **Purpose**: 能推進設定的就推進設定。
  在這裡新增一個 dodo 檔或一個任務，就是一個後面所有 step 都不必再做的變更。

- **Component**：app config — **skill config** 的 `dodoCtl.config` 區塊，寫在 `config.shared.yaml`。

- **Contract**：**design document** 的 2.2 節（設定攜帶什麼、它的順序如何被使用、它拒絕什麼）與 3.2 節（邊界）。

- **Acceptance**：4.4 節的 *App config* 那一列。

- 這個 step 擁有兩件 contract 沒有涵蓋的事，因為它們關乎組裝而非關乎 app：
  - 新的 key 要放進 **skill config** 的 `dodoCtl.config` 區塊，該處的縮排正是「它會抵達 app」的宣告。
    在該區塊之外的 key，是這個 skill 讀而 app 永遠讀不到的。
  - 新的 key 要附上註解，說明它的用途以及更動它的代價——包含這份設定是在啟動時讀取一次，所以對它的每一次變更都需要重啟。

- 以 **save_step.py** 更新 run record，它也寫出 `step_1.yaml`：`--run <run_number> --step 1`，以 `--set` 與 `--json` 給出 `ran`、`contractSections`、`keysAdded`、`keysChanged`、`proof`。


## Step 2 - The interpreter resolver

- **Purpose**: app 裡其他每一樣東西都以它所決定的結果作為子行程執行，所以這裡答錯了會一直看不出來，直到某個任務以一個與該任務毫無關係的理由失敗為止。

- **Component**：interpreter resolver — `server\app.js` 的 `findExecutable` 與子行程環境。

- **Contract**：**design document** 的 2.3 節（搜尋順序、退路與子行程環境）與 3.2 節（讓其他每個元件都不去挑直譯器的邊界）。

- **Acceptance**：4.4 節的 *Interpreter resolver* 那一列。

- 以 **save_step.py** 更新 run record，它也寫出 `step_2.yaml`：`--run <run_number> --step 2`，以 `--set` 與 `--json` 給出 `ran`、`contractSections`、`changed`、`resolvedPython`、`resolvedDoit`、`proof`。


## Step 3 - The task parser

- **Purpose**: 它是唯一一個會伸手進 dodo 檔的元件，而且是靠執行它來做到——這讓它同時是這個 app 最有用的一招，也是防護一旦失效代價最高的地方。

- **Component**：task parser — `server\app.js` 的 `/api/tasks` 路由及其 Python 子行程。

- **Contract**：**design document** 的 2.4 節（回報什麼、一次呼叫可能的每一種結果）、2.2 節（它套用的過濾與排序）、4.2 節（防護），以及 3.2 節（讓它不去啟動任何東西的邊界）。

- **Acceptance**：4.4 節的 *Task parser* 那一列。
  注意它在正常路徑之外還要求什麼：一個未設定的檔案、一個 import 會失敗的檔案，以及失敗的 spawn 所檢驗的「只回應一次」規則。

- 以 **save_step.py** 更新 run record，它也寫出 `step_3.yaml`：`--run <run_number> --step 3`，以 `--set` 與 `--json` 給出 `ran`、`contractSections`、`changed`、`filesListed`、`outcomesChecked`、`proof`。


## Step 4 - The task runner

- **Purpose**: 它是那個會在使用者機器上啟動真正工作的元件，而它的 acceptance 是唯一真正操練到那道防線的地方。

- **Component**：task runner — `server\app.js` 的 `/api/run/:task` 路由。

- **Contract**：**design document** 的 2.5 節（frames、單一 `done`、斷線行為與資料庫加註）、4.2 節（名稱樣式與只回應一次規則），以及 3.2 節（它兩側的邊界）。

- **Acceptance**：4.4 節的 *Task runner* 那一列。
  兩種結論都由一次對著 **probe dodo file** 的真正執行產生——絕不是靠啟動這個工作區的任務。

- 以 **save_step.py** 更新 run record，它也寫出 `step_4.yaml`：`--run <run_number> --step 4`，以 `--set` 與 `--json` 給出 `ran`、`contractSections`、`changed`、`verdictsProved`、`probeDodoFile`、`proof`。


## Step 5 - The stdin relay

- **Purpose**: 它是唯一一條會寫進「別人啟動的行程」的路徑，所以「它可以寫進哪一個行程」這個問題，就是它的全部。

- **Component**：stdin relay — `server\app.js` 的 `/api/input/:task` 路由與執行中行程的 map。

- **Contract**：**design document** 的 2.6 節（payload、各種結果與以名稱為 key 的後果）、4.2 節（名稱樣式），以及 3.2 節（與 runner 之間的邊界）。

- **Acceptance**：4.4 節的 *Stdin relay* 那一列。

- 以 **save_step.py** 更新 run record，它也寫出 `step_5.yaml`：`--run <run_number> --step 5`，以 `--set` 與 `--json` 給出 `ran`、`contractSections`、`changed`、`outcomesChecked`、`proof`。


## Step 6 - The run database allocator

- **Purpose**: 它的存在源自 app 之外的一個限制——每個資料庫只能有一個行程——而它是唯一一個 acceptance 關乎「同時兩次執行」而非「一次執行」的元件。

- **Component**：run database allocator — `server\app.js` 的 `dbFileFor` 與資料庫目錄。

- **Contract**：**design document** 的 2.7 節（命名方式、它所回應的限制，以及拆開是安全的所依據的條件）與 3.2 節（與 runner 之間的邊界）。

- **Acceptance**：4.4 節的 *Run database allocator* 那一列。

- 每當新增一個任務時，重新檢查 2.7 節指名的那個條件：使用 `file_dep` 或 `targets` 的任務，正是「拆開資料庫不再安全」的那種情況。

- 以 **save_step.py** 更新 run record，它也寫出 `step_6.yaml`：`--run <run_number> --step 6`，以 `--set` 與 `--json` 給出 `ran`、`contractSections`、`changed`、`concurrentRunsProved`、`untouchablesIntact`、`proof`。


## Step 7 - The request handler

- **Purpose**: 「可掛載」的兩半在這裡交會，而兩者在閱讀程式碼時都看不出來——沒有防護的 bind 只有在檔案被 require 時才現形，從根寫起的位址只有在 app 被服務在某個路徑底下時才現形。
  它值得一個 acceptance 同時操練兩者的 step。

- **Component**：the handler — `server\app.js` 的 `createApp`。

- **Contract**：**design document** 的 2.11 節（掛載，以及準備階段解析哪些東西）、2.8 節（它回應的端點）、4.2 節（防護），以及 3.2 節（與它承載其路由的各元件之間、與 server entry 之間的邊界）。

- **Acceptance**：4.4 節的 *Request handler* 那一列。
  它要同時透過 handler 本身，以及透過一個把它掛在前綴底下的宿主來證明——一個導出了卻從未被呼叫過的進入點是一項聲稱，不是一個元件。

- 以 **save_step.py** 更新 run record，它也寫出 `step_7.yaml`：`--run <run_number> --step 7`，以 `--set` 與 `--json` 給出 `ran`、`contractSections`、`changed`、`portsBound`、`mountedUnderPrefix`、`proof`。


## Step 8 - The server entry

- **Purpose**: 它擁有那個不容他人擁有的東西——位址——而它的 acceptance 是唯一能抓到「該不監聽卻監聽了」的地方。

- **Component**：server entry — `server\server.js`。

- **Contract**：**design document** 的 2.1 節（啟動、啟動那一行、載入而不啟動）、2.2 節（它讀取的埠），以及 3.2 節（與 handler 之間的邊界）。

- **Acceptance**：4.4 節的 *Server entry* 那一列。

- 以 **save_step.py** 更新 run record，它也寫出 `step_8.yaml`：`--run <run_number> --step 8`，以 `--set` 與 `--json` 給出 `ran`、`contractSections`、`changed`、`startupLine`、`proof`。


## Step 9 - The page shell

- **Purpose**: 它是唯一一個「正確與否是關於瀏覽器、而不是關於行程」的元件，所以它靠掃描來證明，而不是靠呼叫。

- **Component**：page shell — `server\public\index.html` 的標記與樣式。

- **Contract**：[references/Wireframe.md](references/Wireframe.md)（頁面包含什麼）、**design document** 的 4.1 節（不載入任何外部資源），以及 3.2 節（與它共用一個檔案的行為之間的邊界）。

- **Acceptance**：4.4 節的 *Page shell* 那一列。

- 以 **save_step.py** 更新 run record，它也寫出 `step_9.yaml`：`--run <run_number> --step 9`，以 `--set` 與 `--json` 給出 `ran`、`contractSections`、`changed`、`wireframeRescanned`、`proof`。


## Step 10 - The page behaviour

- **Purpose**: 它的各個狀態只有把執行中的頁面逐一驅動進去才到得了，而其中兩個不執行點什麼根本到不了——這正是這個 step 擁有那個探測機制的理由。

- **Component**：page behaviour — `server\public\index.html` 的內嵌 script。

- **Contract**：**design document** 的 2.9 節（頁面如何處理每一種回應、值如何抵達它、它如何定址 server）、2.11 節（被服務在前綴底下）、2.10 節（它已經有的缺陷）、4.2 節（逸出規則），以及 [references/Wireframe.md](references/Wireframe.md) 的第 5 與第 6 節（各狀態）。

- **Acceptance**：4.4 節的 *Page behaviour* 那一列。
  每個狀態都要在執行中的 app 上到達，並讀自 live DOM；用推理而非打開得到的狀態，不算已證明。

- 以 **save_step.py** 更新 run record，它也寫出 `step_10.yaml`：`--run <run_number> --step 10`，以 `--set` 與 `--json` 給出 `ran`、`contractSections`、`changed`、`statesReached`、`probeDodoFile`、`proof`。


## Step 11 - Assemble and prove the folder

- **Purpose**: 證明組裝出來的資料夾就是剛才被證明過的那個 app，而且組裝不得碰的那兩個目錄與先前完全相同。

- **Component**：runnable folder — `server\package.json`、`server\gitignore`。
  若這次變更改動了啟動方式、可設定的項目、或必須安裝什麼，它們要在這個 step 結束前反映出來。

- **Contract**：**design document** 的 3.3 節（app 目錄結構）、4.1 節（相依），與 1.4 節（組裝後的資料夾必須做得到什麼）。

- **Acceptance**：4.4 節的 *Runnable folder* 那一列，外加 *Task parser*、*Task runner*、*Request handler*、*Server entry*、*Page shell* 與 *Page behaviour* 六列——但改從 **app dir** 而非 **skill root** 重跑一次。

- 從工作區根目錄執行 **build_app.py**，由它以 deterministic 方式負責組裝。
  - 例：`python {skillGroups.common}\skills\imp-dodo-ctl\build_app.py`
  - 可先加 `--dry-run`，在不寫入的情況下讀出它將寫入什麼。

- 該 script 會：
  1. 讀 **skill config**，並拒絕 `dodoCtl.config` 區塊中任何它無法攜帶的 key。
  2. 從 `dodoCtl.appDir` 解析出 **app dir**。
  3. 把每個 **component** 複製覆蓋到 app dir，並保持 **untouchable directories** 原封不動。
  4. 依 `dodoCtl.config` 區塊寫出 **app config**，每個 key 維持同名。
  5. 印出它寫了什麼、套用了哪些 key，以及它刻意沒有動什麼。

- 證明組裝重現了先前被證明過的東西：
  1. 把每個組裝後的檔案與 **skill root** 底下的對應元件做 diff——必須逐位元組相同。
  2. 確認 **app config** 以同名攜帶了 `dodoCtl.config` 區塊的每一個 key，且沒有自行發明任何 key。
  3. 以項目數與修改時間，確認 **untouchable directories** 與組裝執行前完全相同。
  4. 從 **app dir** 用 2.1 節指名的那一道指令啟動 app，確認它起得來。
  5. 走過這次變更觸及的路徑，並引用回來的內容。
  6. 確認 app dir 符合 3.3 節，且 **the deviations** 仍是 4.3 節所列的那兩項、不多不少——沒有經過決定就冒出來的第三項，是一次回歸。

- 在 (1) 出現位元組差異，代表 **build_app.py** 沒有重現先前被證明過的那個 app。
  那是 **build_app.py** 的缺陷，不是留待日後的備註。
  在 (3) 出現變化，代表組裝碰到了一次安裝或 app 自己的執行狀態，那更糟。

- 儲存 MD report 檔案。
  附加並顯示一個 **Assembly** 段落：
  - **Summary line**：這個 app 有什麼改變，以及啟動它的那一道指令。
  - **Components table**，欄位為：
    - **Component**：它在 **design document** 3.2 節中的名稱。
    - **Contract**：這次執行中它所依據建造的章節。
    - **Changed**：這次執行對它做了什麼，或 `—`。
  - **Verification table**，欄位為：
    - **Check**：執行了什麼。
    - **Result**：回來的內容，用引用而非用形容。
  - **Design**：**design document** 的哪些章節動了、兩種語言是否都動了，以及 **wireframe** 是否重新掃描——或說明兩者都沒變。
  - **Open**：這次變更揭露了、但沒有修掉的東西，包含它撞上的任何一項 **the deviations**。

- 以 **save_step.py** 更新 run record，它也寫出 `step_11.yaml`，加上 `--last`，因為它是最後一個 step：`--run <run_number> --step 11 --last`，以 `--set` 與 `--json` 給出 `appDir`、`filesWritten`、`configKeysApplied`、`diffClean`、`untouchablesIntact`、`deviations`、`proof`。
