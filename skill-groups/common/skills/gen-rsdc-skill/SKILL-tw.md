---
name: gen-rsdc-skill
description: >-
  為一個 skill 所執行的程式所構成的 system 撰寫 RSDC 設計文件，再讓該 skill 引用它。給定一個 target skill，它列出該 skill 各 step 所執行的程式，與使用者確定其中哪些構成 system、哪些留在 skill，讓 c4 skill 畫出這些程式的 C4 model 並與使用者定下其中的名稱，然後從它 assets 中的 RSDC template 開始，帶著 C4 model 的 view，依 RSDC-Standard.md，在該 skill 的 references 中寫出 <SystemName>-RSDC.md：RSDC 絕不提到該 skill，skill 只引用 RSDC 的 Specification，且只透過它的 CLI 接觸 system。它寫出的每份文件都由程式檢查——RSDC 本身與它對照 C4 model 的結果，以及 skill 對 RSDC 的引用。繁體中文 twin 由 chinese skill 撰寫。各 step 都不執行程式的 skill 會被拒絕。只有 c4 skill 的 Structurizr local 會留著在跑；一份 MD report 記下這次執行。觸發語：「write an RSDC for this skill」、「幫這個 skill 建 RSDC」。
---

本文件為 [SKILL.md](SKILL.md) 的繁體中文版。
任一份改了某節，另一份必須在同一次執行中一起改。

# TERMINOLOGY

每個 skill 都以相同的定義使用這些 term。

- **`run step N`** — 放在 prompt 結尾、用來識別某一個 step 的選擇子。
- **Run Number** — 一次執行的編號，`{yymmdd}.{N}`。
  `{N}` 是這個 skill 在那一天執行的序號，從 1 開始。
- **Working Dir** — 一次執行所用的目錄，存放這次執行所有的 working data：它的 step file、資料檔與暫存檔。
  在本 skill 中，它是 Checkpoint Dir，**CONFIGURATION** 列出它。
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
每一個定義都由 glossary 擁有——step 使用 term，而不重述它的意思。

- **target skill** — 本次執行為其撰寫設計的 skill，在 prompt 上以其目錄名稱或其 `SKILL.md` 的路徑指名。
- **Skill Source** — target skill 的 `SKILL.md`：它的指示，絕不是它所執行之程式的程式碼。
  這個名稱是 compile-skill 的，指它所編譯的檔案；沿用它，是為了讓本 skill 與 Source Scanner 用同一個名稱稱呼這個檔案。
  Step 10 編輯它；Step 11 修正它的引用，並在它裡面記下它所引用的 RSDC。
- **system** — target skill 為完成工作而執行的程式——Python script，以 deterministic 的方式執行、不用 LLM——由 Step 4 確定。
- **system name** — Step 4 給 system 的 PascalCase 名稱，例如 `StopPriceChecker`。
  RSDC pair 以它命名。
- **delimitation** — Step 4 的決定，經使用者確認：system、它的名稱、它的 stage、它各 component 的 role 名稱、它各類的資料，以及哪些留在 target skill。
  Step 4 把它存在 `step_4.yaml`，Step 7 從那裡讀回。
- **Answers** — 使用者在一次執行中，對各個 step 提問的回答：一個選擇、一個確認，或一處修正。
  它們是 one-run data：提問的 step 把回答所決定的事存進自己的 step file，而不存回答本身；重新執行那個 step 時會再問一次。
  只有對 delimitation 的修正會成為 RSDC 的內容；其餘的回答只決定提問的那個 step 怎麼做。
- **RSDC** — Skill Source 的 `references/` 中的 `<system name>-RSDC.md`：system 的設計。
- **RSDC twin** — RSDC 旁邊的 `<system name>-RSDC-tw.md`：同一份設計的繁體中文版，逐行對應。
  它由 `chinese` skill 撰寫。
  兩者合稱 **RSDC pair**。
- **upper document** — Skill Source，它引用 RSDC。
  RSDC 是 lower document，絕不提到 target skill（MUST FOLLOW）。
- **RSDC standard** — `RSDC-Standard.md`：每一份 RSDC 都必須包含的內容。
- **STE rules** — asd-ste skill 據以寫作的 ASD-STE100 Simplified Technical English 第 9 版摘要，不是這個 skill 自己的：RSDC 依循的用字、句子與段落規則，如 RSDC standard 所要求。
- **RSDC template** — 本 skill 的 `RSDC-Skill-System-tmp.md`，及其 twin `RSDC-Skill-System-tmp-tw.md`：每一份 RSDC 的形狀——依序排列的各章與各節標題、system 可以省略的節，以及每一份這類 RSDC 共有的表格與句子——而 twin 提供這些句子在 RSDC twin 中的寫法，`chinese` skill 透過 RSDC 在檔頭引用區連到 template 的那一行找到它：`> [[RSDC-Skill-System-tmp]]`。
  step 指向它，絕不重述節的清單。
- **stage** — dataflow 的一個活動，取 RSDC standard 中的意義。
  system 的 stage 在 RSDC 中命名；target skill 自己的 Dataflow 畫的則是它的 step（Step 10）。
- **step inventory** — Source Scanner 列出的 Skill Source 各 step，各附上它執行的程式。
  Step 3 把它存在 `step_3.yaml`。
- **target scripts and data** — target skill 的 script——step inventory 中的每一支程式，以及它們從 workspace 載入的每一個模組——以及它們的資料：程式讀取的輸入，和 target skill 最近幾次執行的輸出。
  RSDC 的事實從這裡讀出（Step 4 與 Step 7）；本 skill 從不寫它們。
- **Gate** — 本 skill 的 `gate.py`，照它的 rule doc `gate.md`，在 Step 0 記下 RSDC standard、RSDC template、Source Scanner 與 RSDC Checker 的 fingerprint，並在 Step 12 比對它們。
- **Source Scanner** — compile-skill 的 `scan_source.py`，驗證一份 `SKILL.md` 並印出它的 step inventory。
  本 skill 執行它，絕不編輯它。
- **RSDC Checker** — 共用的 `check_rsdc.py`，gen-rsdc-app 與 check-rsdc 也執行它：程式對照 RSDC standard 對 RSDC template、對 RSDC 本身、對 RSDC pair，以及對 Skill Source 引用 RSDC 之處所能做的檢查；它所檢查的形狀讀自 RSDC 的檔頭引用區所指名的 template。
  沒有任何檢查失敗時以 `0` 結束，有檢查失敗時以 `1` 結束，命令格式錯誤或檔案無法讀取時以 `2` 結束。
- **Dependency Checker** — 共用的 `depends_on.py`：在一份文件的檔頭引用區——開頭的 `>` 行，每一行連到它所依賴的一份文件，例如 `> [[StopPriceChecker-RSDC]]`——它在每個連結後面記下那份文件的指紋，記的是最後一次確認兩者一致時的樣子，之後說出哪些已經改過。
  Step 7 用它在 RSDC 裡記下 RSDC template，Step 11 用它在 Skill Source 裡記下 RSDC。
- **View Embedder** — 共用的 `embed_views.py`，gen-rsdc-app 也執行它：它把文件中 mermaid block 裡的每一行 `{VIEW:<key>}` 原樣換成 view 檔 `views/structurizr-<key>.mmd`，某個 placeholder 沒有 view 檔時就什麼都不寫。
- **SKILL twin** — target skill 的 `SKILL-tw.md`，若有的話。
  它由 `chinese` skill 撰寫。
- **Skill README** — target skill 的 `README.md`，在 Skill Source 旁邊：skill 中執行時不需要的部分，Dataflow 也在其中。
  Step 10 寫它的 `## Dataflow`；target skill 沒有它時，Step 10 照 README template 寫出整份。
- **README twin** — target skill 的 `README-tw.md`，若有的話。
  它由 `chinese` skill 撰寫。
- **c4 skill** — 共用的 `c4` skill：它寫出一個 skill 所執行之程式的 **C4 model** 與 **view files**，並讓 Structurizr local 在上面一直跑著。
- **C4 Dir** — target skill 的 `references/c4/`，在 RSDC 旁邊，c4 skill 把 C4 model 寫在這裡。
- **C4 model** — C4 Dir 裡的 `workspace.dsl`：這些程式的人、外部 system、containers、components、關係與 view，每個元素都有它的 id 與 property `source`，也就是它來自的檔案。
- **view files** — C4 Dir 裡的 `views/structurizr-<key>.mmd`：C4 model 的每一個 view 一份 mermaid 圖，RSDC 原樣嵌入它們。
- **context names** — C4 model 的 view `SystemContext` 裡每一個人與每一個外部 system 的名稱，以及它的 view `Containers` 裡每一個 store 的名稱：Step 6 和使用者定下它們，RSDC 的 Terminology 與 Artifact Types 使用它們；讀寫表以這個名稱找到每一個 store。

# CONFIGURATION

本 skill 在一次執行中所使用的值。

執行時讀取或執行的輸入與工具：

- **Workspace configuration** — workspace 根目錄的 [config.yaml](config.yaml)。
- **RSDC standard** — `{skillGroups.common}/references/RSDC-Standard.md`。
- **STE rules** — `{skillGroups.common}/skills/asd-ste/references/ste-rules.md`。
- **RSDC template** — [RSDC-Skill-System-tmp.md](assets/RSDC-Skill-System-tmp.md) 及其 twin [RSDC-Skill-System-tmp-tw.md](assets/RSDC-Skill-System-tmp-tw.md)，位於 `{skillGroups.common}/skills/gen-rsdc-skill/assets/`。
- **Source Scanner** — `{skillGroups.common}/skills/compile-skill/scripts/scan_source.py`。
- **RSDC Checker** — `{skillGroups.common}/scripts/check_rsdc.py`。
- **Gate** — `{skillGroups.common}/skills/gen-rsdc-skill/scripts/gate.py`。
- **Dependency Checker** — `{skillGroups.common}/scripts/depends_on.py`。
- **View Embedder** — `{skillGroups.common}/scripts/embed_views.py`。
- **c4 skill** — `{skillGroups.common}/skills/c4/SKILL.md`。
- **structurizr** — `structurizr` 指令，c4 skill 也執行它；Step 6 執行它來重新 export 各個 view。
- **README template** — `{skillGroups.common}/templates/README-tmp.md`。
- **shared report rules** — `{skillGroups.common}/rules/report-md-rules.md` 與 `{skillGroups.common}/rules/run-data-rules.md`。
- **target scripts and data** — target skill 的 script 及其資料，Step 4 會整份讀過。

一次執行的 working data，執行結束後沒有人、也沒有 skill 讀它：

- **Working Dir** — Checkpoint Dir，`checkpoints\gen-rsdc-skill\{yymmdd}.{N}\`，每個 step 在其中各有一份 step file，Step 9 的 **RSDC Checker** 也把 **C4 model** 的 export 存在其中的 `c4-export\`，並把它的 STE 檢查對 RSDC 印出的內容存在 `ste\`；`run step N` 使用 Step 0 為它找到的那次執行的 Working Dir。

最後的輸出，人、另一個 skill 或之後的分析會讀它：

- **Run record** — `database\skill-runs\gen-rsdc-skill\{yymmdd}.{N}.yaml`，與 Working Dir 帶有相同的 Run Number。
- **Step saver** — `{skillGroups.common}\scripts\save_step.py`。
- **MD report** — `{reportDir}/gen-rsdc-skill/gen-rsdc-skill-{target}-{yymmdd}.{N}.md`，只由 Step 12 寫入，其中 `{target}` 是 target skill 的目錄名稱，`{yymmdd}.{N}` 是 Run Number，而 `reportDir` 來自 workspace 的 [config.yaml](config.yaml)（於 Step 0 解析）——絕不寫死 report 目錄。
- **Skill Source** — `{skillGroups[<group>]}/skills/<skill-name>/SKILL.md`，於 Step 1 解析。
- **Skill README** — Skill Source 旁邊的 `README.md`，於 Step 1 解析。
- **RSDC** — Skill Source 的 `references/` 中的 `<system name>-RSDC.md`。
- **C4 model** 與 **view files** — target skill 的 `references/c4/workspace.dsl` 與 `references/c4/views/`，由 c4 skill 寫出，Step 6 在其中改名稱、移除 component。

# MUST FOLLOW

- 逐一執行 workflow 的每個 step，並顯示每個 step 的編號。
- **遵守 `run step N` 選擇子**：先執行 Step 0、Step 1 與 Step 2——每次執行都需要 Step 0 設定好的執行、Step 1 找到的檔案與 Step 2 所做的檢查——若 Step N 在它們之後，再執行 Step N，然後執行寫出 MD report 的 Step 12，再停止；絕不執行其他 step。
  Step N 從 Step 0 找到的那次執行的 Working Dir 中，讀回每一個較早 step 的 step file 裡的輸出；執行經過的每一個 step 改寫自己的 `step_{N}.yaml`，並更新那次執行的 run record，其他 step 的 step file 保持原樣，而 Step 12 只更新執行過的那些 step 的節。
- **除了它的 step file、run record 與 MD report，本 skill 只寫 RSDC、Skill Source 與 Skill README，以及 C4 model 裡 Step 6 改的東西**——此外什麼都不寫，也不寫任何繁體中文。
  它所執行的 c4 skill 寫出 C4 Dir，並在上面打開 Structurizr local，它一直跑到使用者停掉它為止；這是本 skill 唯一留下在跑的東西。
  RSDC twin、SKILL twin 與 README twin 由 `chinese` skill 撰寫，絕不由本 skill 撰寫；改動了 RSDC、Skill Source 或 Skill README 的執行，會讓旁邊的 twin 過時，而 MD report 會說明這點。
  commit 時，一份改了的 twin 若在它上次 commit 之後沒有任何 `chinese` skill 的 run 寫過它，hook 的規則 13 就擋下它。
- **每一個 view 都照它的 view file 原樣嵌入。**
  手畫或手改的圖是 C4 model 的第二份副本，會和程式碼漸行漸遠；名稱要在 C4 model 裡改，再重新 export 各個 view。
- MD report 的表頭與形狀，遵守 [report-md-rules.md]({skillGroups.common}/rules/report-md-rules.md)。
- **step saver** 取得 Run Number、寫出 step file 並更新 run record，如 [save_step.md]({skillGroups.common}/scripts/save_step.md) 所說。
- 一次執行的 Working Dir，遵守 [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md)。
- **`step_{N}.yaml` 恰好只有一個寫入者：Step N。**
  其他 step 絕不在其中新增、修改或刪除任何東西，即使是為了取代它也不行；後續得出結論的 step，把結論寫進自己的檔案。
- 如果不只一個 step 寫進同一份資料檔，第一個 step 再執行一次時，就會抹掉其他 step 的資料。
  例如，一次 `run step 1` 會把整份檔案重寫一次。
  這會抹掉所有後續 step 的結果，而且沒有任何訊息告訴你。
- **讓本 skill 停止的 step，要先保存自己的 `step_{N}.yaml`，以 `stopped` 說明它為什麼停止，而 Step 12 仍然會執行**——前提是 Step 0 已經解析出 Working Dir——讓 MD report 說出這次執行停在哪裡、為什麼停。
  停止時報告裡一個字都沒有的執行，讀起來就像從未執行過。
- **RSDC 是什麼，由 RSDC standard 與 RSDC template 決定；怎麼寫，由本文件決定。**
  每一次撰寫或審閱 RSDC 的執行，都要完整讀過 standard 與 template，絕不憑前一次執行的記憶。
  step 指名它所依循的 standard 部分，而不重述內容——複製進本文件的規則是第二份副本，兩者終將偏離。
- **RSDC 用 STE 寫，如 RSDC standard 所要求。**
  這個 skill 加進 RSDC 或在其中改動的每一句都依 **STE rules** 寫；原樣照抄自 RSDC template 的一行會通過 STE 檢查，照 template 的寫法保留，連同它給出的用字警告。
  填入了 placeholder 的一行，是這個 skill 寫的一行。
- **執行期間絕不編輯 RSDC standard、RSDC template、Source Scanner 或 RSDC Checker**，更絕不為了讓檢查通過而改：照 `gate.md`，Step 12 執行 **Gate**。
  看似有誤的檢查回報給使用者，在另一項獨立的變更中解決。
- **絕不改變 target skill 或其程式的行為。**
  本 skill 寫的是文件。
  行為有誤的程式，或與程式矛盾的 Skill Source step，都回報給使用者，由使用者決定是否修正——而修正是一項獨立的變更，不是撰寫設計的副作用。
- **兩份文件之間的依賴是單向的。**
  Skill Source 是 upper document：它引用 RSDC，而 RSDC 絕不提到 target skill——不提它的名稱、它的 step、它的 `SKILL.md`、它的目錄、它的 MD report、它的 step file、它的 agent。
  只拿到 RSDC 的 agent，必須仍然能執行 system；提到自己 caller 的設計，就不再能獨立成立，而 skill 的某個 step 一改名，它就無聲地失真。
- **RSDC 在第 2 章定義 skill 所依賴的每一個名稱**：它執行的程式及其參數（CLI）、它給的 request、它讀回的 record，以及它讓其保持一致的常數（Rule Constants）。
  Step 11 以 `--skill` 執行 **RSDC Checker**：第 2 章沒有給出的每個程式與 flag，`check_rsdc.md` 的規則 3 給出 WARN。
- **skill 只引用 RSDC 的第 1、2 章。**
  Step 11 時，`check_rsdc.md` 的規則 15 擋下對第 3 或第 4 章的引用。
  當某個 step 需要第 3 或第 4 章裡的東西，那東西就是一項契約——它要移到第 2 章，step 改在那裡引用它。
  這適用於執行自己 system 的 skill；工作是撰寫那些程式本身的 skill，要讀它們的 Design，那不是本 skill 處理的對象。
- **命令列是 skill 與 system 之間唯一的介面。**
  skill 以 `{python} <program> <arguments>` 執行每一支程式，讀回它的 exit status、印出的各行與寫出的 record；它絕不 import 程式來呼叫它的函式。
  import 會把 skill 綁在 system 的內部，而重構可以在一個參數都不改的情況下重新安排內部——讓 skill 在沒有任何錯誤訊息的情況下壞掉。
- **程式放在哪裡，由 skill 決定**，寫在它的 CONFIGURATION 與 Directory Structure——所以 RSDC 沒有 Directory Structure 一節，這是本 skill 唯一偏離 RSDC standard 之處。
  含有目錄樹的 RSDC 會提到 skill 的目錄，而且 skill 一搬動就過時。
- **在 skill 停止之前，顯示 MD report、run record、RSDC、Skill Source 與 Skill README 的路徑。**
  只顯示這些路徑，不要顯示它們的內容。
  把這些路徑寫成點一下就能開啟的 Markdown 連結。
  不要寫成 inline code 或純文字。
  - **MD report** 要顯示 `{python} {skillGroups.common}/scripts/obsidian_link.py {reportDir}/gen-rsdc-skill/gen-rsdc-skill-{target}-{yymmdd}.{N}.md --md` 印出的 Markdown 連結。
    這個連結在 Obsidian 中開啟報告，因為 workspace 的根目錄是一個 Obsidian vault。
    如果 script 寫出警告，把警告顯示給使用者。
    如果 script 以 1 結束，停下來，告訴使用者把 workspace 的根目錄做成 Obsidian vault。
    `common` skill group 的 forge-setup.md 的 step 8 說明怎麼做。
  - **run record** 要用從 workspace 起算的連結目標。
    以正斜線作為其中的分隔符號。
    例如：`[261009.1.yaml](database/skill-runs/gen-rsdc-skill/261009.1.yaml)`。
  - 每一次執行都要這樣做，只有一個 step 的執行也一樣。

# Prompt Examples


## Prompt 1

```
/gen-rsdc-skill
check-stop-price
```

## Prompt 2

```
/gen-rsdc-skill
check-stop-price
run step 11
```

## Prompt 3

```
幫 check-stop-price 寫一份 RSDC，並讓這個 skill 引用它
```


# Workflow

## Step 0 - Warmup

- 找出 `{python}`，也就是 workspace 根目錄的 `.venv` 裡的 Python。
  macOS 與 Linux 上它是 `.venv/bin/python`，Windows 上是 `.venv\Scripts\python.exe`。
  後面 step 的每個 script 都以 `{python}` 執行：Source Scanner 會 import `PyYAML`。
  用 `{python} -c "import yaml"` 確認它在；若缺少，就停止並指出缺了什麼。
  每個指令都在新的 shell 裡執行，新的 shell 不會沿用另一個指令啟動的 `.venv`。
  workspace 沒有 `.venv` 時，停下來。
  請使用者照 `common` skill group 的 forge-setup.md 第 3 步建立它。

- 讀取 [config.yaml](config.yaml)，也就是 workspace 根目錄的設定檔，並找出這些值：
  - **`reportDir`**：MD report 的根目錄，從 workspace 的根目錄起算。
    本 skill 的報告放進 `{reportDir}/gen-rsdc-skill/`。
  - **`skillGroups`**：從群組名稱到其 skills 根目錄的對應表。
    沒有路徑的 skill 名稱是 `{skillGroups[<group>]}/skills/<skill-name>/SKILL.md`，本 skill 的目錄是 `{skillGroups.common}/skills/gen-rsdc-skill/`。
    以 `~` 開頭的根目錄位於家目錄之下。
  - 把本 `SKILL.md` 中的每一個 `{python}`、`{reportDir}`、`{skillGroups.common}` 與 `{skillGroups[<group>]}`，換成你找到的值。
    指令中與每一個連結目標中也要這樣做。
  - 如果 `config.yaml` 不存在，或缺少必要的鍵，就停止，並請使用者提供。

- 本 skill 不呼叫任何 API，也不需要憑證。
  絕不為此提示使用者輸入。

- 執行 workflow 之前，確認下列 script 與檔案都在。
  - `{skillGroups.common}/references/RSDC-Standard.md`
  - `{skillGroups.common}/references/data-types.md`
  - `{skillGroups.common}/skills/asd-ste/references/ste-rules.md`
  - `{skillGroups.common}/templates/README-tmp.md`
  - `{skillGroups.common}/skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md`
  - `{skillGroups.common}/skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp-tw.md`
  - `{skillGroups.common}/scripts/check_rsdc.py`
  - `{skillGroups.common}/skills/compile-skill/scripts/scan_source.py`
  - `{skillGroups.common}/skills/c4/SKILL.md`

- prompt 符合 **Prompt Examples** 中的某一個例子。
  解析它，並找出這些項目：
  - **target skill**（必要）：`/gen-rsdc-skill` 之後的第一個詞，在同一行或下一行；或是白話 prompt 所指名的 skill——可以是裸的 skill 名稱，也可以是以 `SKILL.md` 結尾的路徑。
  - **`run step N`**（選用）：結尾的 step 選擇子。

- 若缺少 target skill，請使用者輸入它的名稱或路徑，並等待回答。

- 保存 canonical skill invocation，讓 run record 的 `prompts` 記下它。

- 找出這次執行、它的 Working Dir 與它的 MD report：
  - **完整執行**以 **step saver** 取得 Run Number 並寫出 run record：`{python} {skillGroups.common}/scripts/save_step.py --skill gen-rsdc-skill --new-run --prompt "<canonical skill invocation>" --model "<model>"`。
    它的 Working Dir 是 `checkpoints\gen-rsdc-skill\{yymmdd}.{N}\`，它的 MD report 的路徑帶著 target skill 與同一個 Run Number；這個檔案由 Step 12 寫出。
  - **`run step N`** 不取得自己的 Run Number：它取用 `checkpoints\gen-rsdc-skill\` 中 `step_0.yaml` 指名同一個 target skill、Run Number 最大的那次執行，並使用那次執行的 Working Dir 與 MD report。
    它依 run-data-rules.md 以 **step saver** 更新那次執行的 run record，它的第一次存檔給出 `--prompt` 與 `--model`。
  - 若 `run step N` 找不到這樣的執行，說明這點並停止：Step N 要讀回較早的執行所保存的東西，而還沒有任何執行保存過。
    停止之前，它照完整執行的做法取得 Run Number 並寫出 run record，讓 Step 12 能說明這次執行為什麼停止。

- 執行 **Gate**：`{python} {skillGroups.common}/skills/gen-rsdc-skill/scripts/gate.py --record`。
  留下它印出的 JSON，給 `fingerprints` 用。

- 保存 `step_0.yaml`，內容為：
  - `runNumber`
  - `targetSkill`
  - `runStep`：N；完整執行時為 `null`。
  - `checkpointDir`
  - `mdReport`
  - `fingerprints`：**Gate** 的 JSON。

- 以 **step saver** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。

- `step_0.yaml` 記的是它那次執行最近一次的叫用：`run step N` 會再寫一次。

- 顯示 target skill、這次是完整執行還是 `run step N`、Run Number，以及 Working Dir。


## Step 1 - Locate the Skill Source and Its RSDC

- 每一次執行都會經過這個 step，`run step N` 也一樣（MUST FOLLOW）。

- 從 `step_0.yaml` 讀回 target skill，並據以解析出 Skill Source：以 `SKILL.md` 結尾的路徑照原樣採用；裸的 skill 名稱則在每個 `skillGroups` 根目錄下以 `<root>/skills/<name>/SKILL.md` 尋找。
  在不只一個根目錄下都找到的名稱是有歧義的：列出所有相符項並詢問是哪一個，絕不挑第一個。

- 確認 Skill Source 存在，且其 YAML frontmatter 能解析出 `name` 鍵。
  不符合的檔案就不是 `SKILL.md`：停止，並說明是哪一項檢查失敗。

- 在 Skill Source 的 `references/` 中尋找 RSDC——不帶 `-tw` 的 `*-RSDC.md`：
  - **一份**：說明這點並顯示它。
    要不要改寫它，在 Step 7 對照著 delimitation 再問——不在 system 都還沒確定之前問。
  - **不只一份**：列出它們，並詢問本次執行針對的是哪一個 system。
  - **沒有**：若是 N 為 7 以上的 `run step N`，就沒有可以據以工作的東西——說明這點並停止。

- 說明 Skill Source 旁邊是否有 SKILL twin、Skill README 與 README twin，以及 RSDC 旁邊是否有 RSDC twin。

- 保存 `step_1.yaml`，內容為：
  - `skillSource`
  - `rsdc`：它的路徑；尚無時為 `null`。
  - `skillTwin`：是否存在。
  - `skillReadme`：它的路徑，沒有時為 `null`。
  - `readmeTwin`：是否存在。
  - `rsdcTwin`：是否存在。

- 以 **step saver** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。

- `step_1.yaml` 和 `step_0.yaml` 一樣，記的是它那次執行最近一次的叫用：`run step N` 會再寫一次。

- 顯示解析後的 Skill Source 路徑、RSDC 路徑（或說明尚無），以及 SKILL twin、Skill README、README twin 與 RSDC twin 是否存在。


## Step 2 - Check the RSDC Template Against the Standard

- 每一次執行都會經過這個 step，`run step N` 也一樣（MUST FOLLOW）。

- 對 RSDC standard 執行 **RSDC Checker**。
  它讀取 standard 檔頭引用區開頭的 Version 行所寫的版本，以及 RSDC template 與它的 twin 在指名 standard 之處所記下的版本；檢查這兩份也以同樣的方式寫出自己的版本；並把它們在每個連到 standard 的連結後面記下的指紋——檔頭引用區的 `> [[RSDC-Standard]]` 與 `> [[data-types]]`——與該檔案現在的內容比對。
  - 範例：`{python} {skillGroups.common}/scripts/check_rsdc.py --standard "{skillGroups.common}/references/RSDC-Standard.md"`

- 依它的 exit status 處理：
  - `0`：RSDC template 與它的 twin 記下的就是 standard 的版本，所記的指紋也就是它現在的內容；繼續。
  - `1`：有一個版本或指紋不同。
    **在此停止本 skill**，在任何較後的 step 讀取或寫出任何東西之前。
    說出它印出的內容，並說明 RSDC template 及其 twin——以及 RSDC Checker 與本文件，當這次變更涉及它們所檢查或所寫的內容時——要先依 RSDC standard 的「Changes in This Version」跟上它（內容在同一個版本之內改過時，依它的 git 歷史），再更新它們的版本，並用 **Dependency Checker** 重新記錄它們連到 standard 的連結，作為一項獨立的變更（MUST FOLLOW）。
  - `2`：某個檔案不存在、沒有記下版本、沒有連到 standard，或某個連到 standard 的連結後面沒有記下指紋。
    回報它印出的內容，然後停止。

- 保存 `step_2.yaml`，內容為：
  - `standardVersion`
  - `templateVersion`
  - `twinVersion`
  - `pins`：template 所連到的每一個 standard 檔案，template 與它的 twin 記下的指紋，以及該檔案現在的指紋
  - `exitStatus`

- 以 **step saver** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。

- 顯示三個版本與每個檔案的指紋（記下的與現在的），以及它們是否一致。


## Step 3 - Scan the Skill Source

- 對 Skill Source 執行 **Source Scanner**。
  - 範例：`{python} {skillGroups.common}/skills/compile-skill/scripts/scan_source.py --file "{skillGroups[<group>]}/skills/check-stop-price/SKILL.md"`

- 依它的 exit status 處理：
  - `0`：繼續。
  - `2`：Skill Source 沒有可讓它的 Dataflow 畫出的 step，而引用 RSDC 的 skill，在那裡畫的正是它的 step。
    **在此停止本 skill**：回報它印出的原因，不寫出任何文件——先在另一項獨立的變更中修好那個 skill。
  - `64`：修正命令或路徑，再執行一次。

- 若 step inventory 中沒有任何 step 執行程式，**在此停止本 skill**：system 就是 skill 所執行的程式，所以 target skill 沒有 system，也不為它撰寫 RSDC。
  說明這點，不寫出任何文件。

- 保存 `step_3.yaml`，內容為：
  - `exitStatus`
  - `stepInventory`：每個 step 的編號與標題，以及它執行的程式，並標明每支程式是否位於 target skill 的目錄內。

- 以 **step saver** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。

- 以一張欄位為 **Step**、**Title** 與 **Programs** 的表格顯示 step inventory，並標明每支程式是否位於 target skill 的目錄內。


## Step 4 - Delimit the System

- 從 `step_3.yaml` 讀回 step inventory。

- 完整讀過：
  - Skill Source；
  - target scripts and data。
    RSDC 描述的是程式做了什麼，而只有 target scripts and data 能顯示這點：Skill Source 寫了、程式碼卻沒有遵守的規則，是一項不一致，不是事實。

- 決定 delimitation 的規則：
  - **system 是 skill 為完成工作而執行的程式**——deterministic、不用 LLM、不花 token。
    需要閱讀或判斷的都留在 skill：閱讀散文、決定散文寫的規則是什麼意思、撰寫 MD report。
    會讀散文的 system 所做的判斷，沒有人能重現，而且它每次執行都要花 token。
  - **只服務 skill 自身簿記的程式留在 skill**，即使它是程式。
    為 skill 所讀的文件取 fingerprint、讓 skill 知道何時必須花 token 去讀它們的程式，屬於 skill，不屬於 system。
  - **散文中的規則以副本的形式進入 system。**
    當 system 需要寫在散文中的值——計畫的下限、一份風格清單——程式以具名常數攜帶它們，RSDC 為它們取一個定義好的名稱（StopPriceChecker-RSDC 稱之為 Rule Copies）。
    system 只讀副本；散文文件在 RSDC 中只作為每一份副本被引用的出處出現。
    讓副本保持一致是 skill 的事：散文改變時它才讀散文，其他時候都不讀。
  - **命名。**
    system name 是 PascalCase 的名詞片語，說出 system 做什麼，例如 `StopPriceChecker`；skill 稱 RSDC pair 為 `<system name>-RSDC`，因為「design document」這種泛稱，一旦 skill 引用兩份，就說不出指的是哪一份。
    stage 以它的活動命名——Judge、Back-solve——絕不以它的程式命名。
    component 是 C4 model 畫出的一支程式或一個 module，一個 component 可以執行不只一個 stage；只有 system 有不只一支程式時，它才有 role 名稱，例如 Holding Judge。
    讀寫表寫成同一列的多份輸入，要給一個群組名稱，例如 holding data。
    來源文件自己的 term 維持它的寫法，例如 `SP 下限`；為它取的英文名稱，在括號中帶一次原詞。
  - **skill 與它的程式可能不一致。**
    Skill Source 說程式做了它們沒做的事時，RSDC 描述的是程式，而不一致之處回報給使用者；兩邊都不為了掩蓋它而改。

- 決定 **delimitation**：
  1. 構成 system 的程式與模組，以及留在 target skill 的那些，各附理由；以及 system 的每一個模組，是否有 system 之外的東西載入它——這決定由 2.9 指名它，還是只由 3.1 指名。
  2. system name，以及隨之而定的 RSDC pair 檔名。
  3. 各個 stage，依序排列，各以其活動命名，並附上執行它的 component——C4 model 的一支程式或一個 module——以及 system 有不只一支程式時該 component 的 role 名稱。
  4. 輸入——依 Dataflow 將會畫出的方式分組；record；request 與 outcome；system 外部的 role。
  5. 若程式以副本形式攜帶某些散文文件的規則，列出那些文件，以及存放副本的常數。
  6. 留在 target skill 的部分：它的閱讀與判斷、它的 MD report 及該報告的契約、它的 step file，以及它把檔案放在哪裡。
  7. Skill Source 與程式之間的每一處不一致，附上雙方的檔案與行號。

- 以一張 **Delimitation table** 顯示 delimitation，欄位為 **Item**、**Decision** 與 **Why**，其後列出各處不一致。
  然後請使用者確認或更正，並依 **Answers** 定下 delimitation。
  確認之前什麼都不寫；套用更正後，再顯示一次這張表。

- 保存 `step_4.yaml`，內容為：
  - `delimitation`：確認後的七項決定。
  - `corrections`：使用者在確認前做的更正。
  - `disagreements`

- 以 **step saver** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。


## Step 5 - Have c4 Draw the C4 Model

- 從 `step_1.yaml` 讀回 Skill Source：c4 skill 讀放著它的那個目錄。

- 對 Skill Source 的目錄執行 **c4 skill**，把路徑交給它：

  ```
  /c4
  {skillGroups[<group>]}/skills/check-stop-price
  ```

  - 它在 C4 Dir 裡寫出 C4 model 與 view files，並顯示 Structurizr local 的 URL 與它的伺服器的 PID；伺服器一直跑到使用者停掉它為止。
  - 把它問的每一個問題轉給使用者。
- c4 skill 執行時，不改 C4 model 或 view files。
  它在最後一個 step 之前停下時，**就在這裡停止 skill**，並說出它回報了什麼。

- 存下 `step_5.yaml`，內容為：
  - `c4Run`：c4 skill 那次執行的 Run Number，以及它的 run record 的路徑。
  - `c4Model`：它的路徑。
  - `viewFiles`：它們的目錄。
  - `views`：它 export 的每個 view 的 key 與檔案。
  - `deployment`：deployment 從哪裡來。
  - `structurizr`：Structurizr local 的 URL 與它的伺服器的 PID，或它沒有打開這件事。

- 以 **step saver** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。

- 顯示 C4 model 的路徑、view 的數量，以及 Structurizr local 的 URL 與 PID。


## Step 6 - Match the Context Names

- 從 `step_4.yaml` 讀回 delimitation，從 `step_5.yaml` 讀回 C4 model。

- 讀 C4 model：view `SystemContext` 畫出的每一個人與每一個外部 system，以及 view `Containers` 畫出的每一個 store，連同它的 id、名稱與 `source`；以及每一個 component，連同它的 `source`。

- 如果 `step_1.yaml` 給出的 RSDC 已經存在，讀它的 Terminology 與 Artifact Types 給每一個人、每一個外部 system 與每一個 store 的名稱。
  只讀這些名稱：RSDC 其餘的部分由 Step 7 重新寫出。

- 顯示一張 **Names table**，每一個人、每一個外部 system 與每一個 store 一列：它的 id、它在 C4 model 裡的名稱、它在 delimitation 裡的名稱——system 之外的 role 或一份輸入——或 `—`、它在 RSDC 裡的名稱或 `—`，以及它的 `source`。
  然後請使用者保留 C4 model 的每一個名稱，或給一個不同的名稱；名稱不同時，把每一個都列出來讓使用者選。

- c4 skill 畫出 target skill 執行的每一支程式，而 delimitation 可能把其中一些留給 skill。
  顯示 `source` 是 delimitation 留給 target skill 之程式或模組的每一個 component，並請使用者確認把它從 C4 model 移除。
  說明 c4 skill 下一次執行會再畫出它，而這個 step 會再移除它。

- 改 C4 model：
  - 給 software system 取 delimitation 的 system name，以及一段不指名 target skill 的 description。
    c4 skill 以 skill 的目錄為 software system 命名，而每一個 view 都嵌入這個名稱，所以嵌入它們的 RSDC 會指名 target skill（MUST FOLLOW）。
    不要問使用者：system name 已在 Step 4 確認。
  - 也把 `workspace` 與每一個 view 的標題改成 system name，取代 target skill 的名稱。
    保留每一個 id 與每一個 view key：每一個 view 的版面與 c4 skill 的下一次 run 都靠它們找到元素。
  - 使用者改的每一個名稱，只改那個元素的名稱：保留它的 id、description 與 `source`。
    c4 skill 更新 model 時保留每個元素的名稱，所以下一次執行也保留這個名稱。
  - 使用者確認的每一個 component，移除它與提到它的每一條關係。
  - 然後在 C4 Dir 裡驗證 C4 model、移除 view files 裡的每一個 `.mmd` 檔，並照 c4 skill 的方式重新 export 各個 view：
    - 範例：`structurizr validate -workspace workspace.dsl`
    - 範例：`structurizr export -workspace workspace.dsl -format mermaid -output views`
  - 驗證失敗時，把 C4 model 改回 Step 5 留下的樣子，顯示錯誤，並**就在這裡停止 skill**。
  - software system 已經是 system name，而且使用者沒有改任何名稱、也沒有移除任何 component 時，不寫任何東西進 C4 Dir。

- 存下 `step_6.yaml`，內容為：
  - `contextNames`：每一個人、外部 system 與 store，連同它的 id、Step 5 留下的 C4 model 名稱、它在 delimitation 與 RSDC 裡的名稱或 `null`、使用者定下的名稱，以及它有沒有改。
  - `systemName`：software system 原本的名稱與給它的 system name，或它本來就是這個名稱。
  - `removed`：移除的每一個 component，連同它的 id 與 `source`。
  - `exported`：各個 view 重新 export 時為 true。

- 以 **step saver** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。

- 顯示定下的名稱、移除的 components，以及各個 view 有沒有重新 export。


## Step 7 - Write the RSDC

- 從 `step_4.yaml` 讀回 delimitation，從 `step_5.yaml` 讀回 C4 model 與 view files，從 `step_6.yaml` 讀回 context names。

- 完整讀過 RSDC standard、RSDC template 與 **STE rules**。

- 若 RSDC 已存在，顯示它的路徑與行數，並在 Delimitation table 就在眼前時詢問是否改寫——讓使用者回答時知道取代它的會是什麼。
  拒絕就結束這次執行，不寫出 RSDC。
  改寫會取代整個檔案。

- 在 Skill Source 的 `references/` 中寫出 RSDC，從 RSDC template 開始：
  - 形狀是 template 的：複製它、填滿每一個 `{PLACEHOLDER}`、照 template 所說刪除 template 區塊及其他以 `>` 開頭的行（並緊接在 `> [[data-types]]` 之下加上連到 RSDC template 本身的連結 `> [[RSDC-Skill-System-tmp]]`）、system 有幾個 stage、record 或程式就把對應的區塊重複幾次，並且只省略標為 **Optional** 的節，其後各節的編號依序遞補。
    template 有的每一節都要寫、依它的順序，它沒有的節一節都不寫：在一份 RSDC 中自創的節，下一份不會有；被略過的節，讀者會去找。
  - 每一節寫什麼，由 RSDC standard 決定，並參考 template 在各節底下的指示。
  - 每一個名稱都逐字取自 delimitation，而每一個人與每一個外部 system 都照 Step 6 定下的名稱命名，在 Terminology 與 Artifact Types 裡：view `SystemContext` 顯示的就是這些名稱。
  - 每一個 view 都從 view files 裡它的檔案原樣嵌入，放在 template 給它的 mermaid block 裡：view `SystemContext` 放在 System Context，view `Containers` 放在 Containers，Components 裡每一個有 components 的 container 一個小節，嵌入它的每一個 Component view。
    每一個 mermaid block 只寫 `{VIEW:<key>}` 這一行，代表 view `views/structurizr-<key>.mmd`；檔案寫好之後，由 **View Embedder** 放進 view 檔。
    不要畫圖，也不要改圖。
  - Core Component Responsibilities 裡，給每一個 component 它在 C4 model 的 `source` 所寫的檔案，以及畫出它的 Component view；Execution Flow 裡，給 CLI 的每一個 command 它在 C4 model 的 dynamic view 的 key。
  - 不是取自 template 的每一句都依 **STE rules** 寫，並照 template 所說填寫 header note。
    你填入 placeholder 的一行也依 **STE rules** 寫，一行一句。
    `Technical words:` 行只列 RSDC 用到的技術用語，取代 template 自己的那些。
  - 每一項事實都來自 target scripts and data：所陳述的每個行為都是在程式碼中讀到的，而每一條標為已觀察的 Verification Obligation，都指名它在哪幾次執行、多少筆資料上被觀察到——在此刻依 Step 4 讀過的輸出實際計數。

- 適用於本 step 所寫一切內容的規則：
  - 絕不提到 target skill、它的 step 或它的路徑（MUST FOLLOW）。
  - 第 1 章用白話寫——不寫檔案、程式、artifact，也不寫第 2 章的 term：2.1 稱為 Rule Copies 的東西，第 1 章寫成「計畫規則的副本」。
    提早借用的 term 是前向引用，第 1 章就不再能獨立閱讀。
  - target scripts and data 都無法確定的事實，在 RSDC 中如實說明——寫成已知缺口，或標為 *not verified* 的主張——而不是去猜。

- 以 UTF-8、不帶 byte-order mark 的格式，用建立檔案的工具寫出檔案。

- 用 **View Embedder**，從 C4 Dir 的 view files 把每一個 view 放進 RSDC：
  - 範例：`{python} {skillGroups.common}/scripts/embed_views.py --doc "{skillGroups[<group>]}/skills/check-stop-price/references/StopPriceChecker-RSDC.md" --views "{skillGroups[<group>]}/skills/check-stop-price/references/c4/views"`
  - 它以 1 結束時，什麼都沒寫：修正它在 RSDC 中指出的每一個 placeholder，再執行一次。

- 用 **Dependency Checker** 在 RSDC 的檔頭引用區、RSDC template 那一行記下它，並傳入 workspace 的 `config.yaml`：放在另一個 workspace 的 RSDC 要靠它才找得到 template。
  `chinese` skill 透過那一行，把 RSDC 與 template 共有的每一個句子從 template 的 twin 照抄過來；之後的檢查也能看出 template 是否改過。
  用同樣的方式記下 `[[ASD-STE100_ISSUE9.pdf]]` 與 `[[ste-custom]]`，每個連結一條指令，因為 `--target` 只收一個連結。
  - Example: `{python} {skillGroups.common}/scripts/depends_on.py record "{skillGroups[<group>]}/skills/check-stop-price/references/StopPriceChecker-RSDC.md" --target "[[RSDC-Skill-System-tmp]]" --config config.yaml`

- 保存 `step_7.yaml`，內容為：
  - `rsdc`：它的路徑。
  - `lines`
  - `outcome`：本次執行寫出第一份 RSDC 時為 `new`，取代既有的一份時為 `rewritten`，使用者保留既有的一份時為 `refused`。
  - `templateRecorded`：記在 RSDC template 連結後面的指紋與日期——使用者保留既有的 RSDC 時沒有這一項。
  - `views`：嵌入的每個 view 的 key，連同它的那一節——使用者保留既有的 RSDC 時沒有這一項。

- 以 **step saver** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。

- 顯示 RSDC 的路徑與行數、它是新寫的、改寫的還是保留原樣，以及記下的 template 指紋。


## Step 8 - Review the RSDC

- 逐節閱讀 RSDC，收集：
  - 每一處重複，分為三類：**A**，同一條規則出現在三處以上——保留在擁有它的那一節（每個 stage 都必須遵守時，就是 Invariants），其他各處引用它或刪除；**B**，兩份幾乎逐字相同的副本——只留一份；**C**，小重複——同一個定義或理由寫了兩次、綁定今天數值的例子。
    RSDC standard 要求回指的內容——目標表、能力表、驗證表、願景對目標——不算重複；
  - 每一條沒有寫出違反它會壞掉什麼的規則；
  - 1.4 中每一個在目標表那一列沒有指名任何真正承載它之規則的目標；
  - 第 2 章中每一條規定某物長什麼樣子、而不是它必須做什麼的規則——這是 RSDC standard 的判準；
  - 每一處矛盾。

- 每一類——A、B、C 與矛盾——各以一份編號清單顯示發現，每一項都指名所在章節與建議的修改。
  然後詢問要套用哪些，可依類別或依編號指定，並建議 A 與 B，再套用 **Answers** 指名的那些。
  矛盾是缺陷，無論如何都要修正。

- 把選定的修改套用到 RSDC。
  修改若搬動了一條規則，連同它的每一處引用、它在目標表的那一列，以及它在 Verification Obligations 的那一列，一起更新。

- 保存 `step_8.yaml`，內容為：
  - `findings`：每一類的編號項目，各附它指名的章節與建議的修改。
  - `applied`：使用者選定的項目，以及每一處矛盾。
  - `lines`

- 以 **step saver** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。

- 顯示做了幾處修改，以及新的行數。


## Step 9 - Check the RSDC

- 對 RSDC 執行 **RSDC Checker**，並給它 target skill 的名稱與 C4 model。
  加上 `--c4` 時，它也拿 C4 model 比對各個 component 的檔案與 view，以及 Execution Flow 的 dynamic view。
  加上 `--work-dir` 時，它比對的 C4 model 的 export 留在 Working Dir 的 `c4-export/`。
  它從 RSDC 的檔頭引用區所指名的 template 讀取形狀——也就是 Step 7 記下的那個連結。
  - 範例：`{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "{skillGroups[<group>]}/skills/check-stop-price/references/StopPriceChecker-RSDC.md" --skill-name check-stop-price --c4 "{skillGroups[<group>]}/skills/check-stop-price/references/c4/workspace.dsl" --work-dir "checkpoints/gen-rsdc-skill/{yymmdd}.{N}"`

- 它為每一項檢查印出一行——`[PASS]`、`[FAIL]` 或 `[WARN]`——最後印出 verdict。

- 依它的 exit status 處理：
  - `0`：繼續。
  - `1`：針對每一個 `[FAIL]` 修正 RSDC，再執行一次本 step，直到通過為止。
  - `2`：修正命令或路徑，再執行一次。

- 讀過每一個 `[WARN]`：真正的缺陷就修正；誤報就保留，並說明保留的理由。

- **把 RSDC 改成 STE**，依據 **RSDC Checker** 的 STE 檢查印在 Working Dir 的 `ste/<system name>-RSDC.txt` 裡的內容：
  - 為那個檔裡的每一個 `[FAIL]` 修正 RSDC。
  - 把每一個未核准的字換成那個檔給的核准字；那個字不合用時，就把句子重寫。
  - 只照 **STE rules** 允許的方式把字放進 `Technical words:` 行。
  - 原樣照抄自 RSDC template 的每一行保持原樣，連同它的用字警告。
  - 再執行一次這個 step，直到 STE 檢查通過：STE 檢查的 `[FAIL]` 會讓 **RSDC Checker** 失敗，所以一個都不留。
    只有用字警告可以留下，並附上原因：例如一個沒有同義核准字的字。

- 保存 `step_9.yaml`，內容為：
  - `verdict`
  - `runs`：checker 執行了幾次，直到 RSDC 的檢查通過為止，STE 檢查也在其中。
  - `warningsLeft`：每一個都附上保留的理由。
  - `ste`：STE 檢查的 verdict。
  - `steLeft`：這個 skill 寫的一行裡留下的每一個用字警告，連同它的行號與原因。

- 以 **step saver** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。

- 顯示 verdict 那一行、每一個保留下來的警告與保留的理由，以及 STE 的 verdict 與留下的每一個 STE 用字警告。


## Step 10 - Make the Skill Cite the RSDC

- 讀過完整的 Skill Source、Skill README（若存在）、RSDC 的第 1、2 章，以及 README template `{skillGroups.common}/templates/README-tmp.md`。

- 逐部分編輯 Skill Source。
  system 現在擁有的一切都從它移除，改為引用；skill 保留的，只寫一次：
  - **description**：用一句話指名 system 與 `<system name>-RSDC`，不寫任何規則值——數值改變時沒有東西會更新 description，所以寫在那裡的數值會過時。
  - **檔頭引用區**：frontmatter 正下方的一行 `> [[<system name>-RSDC]]`，宣告 skill 依賴 RSDC——Step 11 會在它後面記下 RSDC 的指紋。
  - **DEDICATED TERMINOLOGY**：`<system name>-RSDC`——skill `references/` 中的 RSDC pair，以及它規範什麼；`<system name>`——system，它的程式不花 token；RSDC——它的四章，以編號加標題引用：`§2.8 *Presentation Contract*`；子節則以它自己的標題引用：`§2.7 *The Verdict*`；stage——system 的活動，名稱見 `§2.4 *Dataflow*`；skill 自己的 Dataflow 畫的是 step，不是 stage；以及 RSDC 定義的每一個領域 term，用一句話加上它出自的章節，絕不多寫——重述會偏離。
  - **CONFIGURATION**：RSDC 的連結，以及旁邊的 twin 存在時它的連結——連到尚未寫出之 twin 的連結，會讓 Step 11 的 script 判為失敗；C4 model `references/c4/workspace.dsl` 的連結；每一支程式的路徑；交給程式的每一個位置。
  - **Directory Structure**，放在 CONFIGURATION 之後的一節 `# Directory Structure`：skill 的檔案、程式、RSDC（有 twin 時連同它）、C4 Dir 與它的 `workspace.dsl`、`views/`，以及一次執行的資料所構成的目錄樹，每個路徑都照 CONFIGURATION 的寫法，並對有作用的配置附上說明。
  - **MUST FOLLOW** 增加四條規則：token 在 skill 裡花，絕不在 system 裡花——程式做的事，絕不靠閱讀來做；`<system name>-RSDC` 是 system 的正本——step 指名它所依據的章節，兩者不一致時以 RSDC 為準，並回報這個不一致，而不是在執行中自行解決；執行期間絕不編輯 `<system name>-RSDC`——對 system 的變更，要刻意地改在這一對文件的兩半、同一個節號之下；以及 `<system name>-RSDC` 絕不提到這個 skill——skill 所依賴的名稱定義在它的第 2 章，skill 不引用它的第 3、4 章，程式放在哪裡寫在 CONFIGURATION 與 Directory Structure。
  - **Dataflow**：絕不是 Skill Source 的一節，因為每次執行都會讀它的全部，而執行不需要 Dataflow。
    它是 Skill README 的 `## Dataflow`，Skill Source 若還有 `# Dataflow`，就搬到那裡。
    畫法照 README template 的 `## Dataflow`：一張圖畫出 Workflow 的各個 step 與每個 step 讀寫的資料，附上圖例，旁邊不加表格或說明——各個 step 已經寫明自己讀寫什麼。
    執行 system 程式的 step 畫成雙邊框 `[["…"]]`，也就是 [DFD.md]({skillGroups.common}/references/DFD.md) 給的形狀，絕不展開：它的內部屬於 system，由圖例引用 `§2.4 *Dataflow*`——在這裡重畫，就成了 RSDC 的 Dataflow 的第二份副本，兩者會偏離。
    它的箭頭是 step 交給程式的東西、程式寫出的 record，以及 step 自己的 step file：程式只寫它的 record，step 只寫它的 step file。
  - **Report Contract**，當 skill 會寫 MD report 時，放一節 `# Report Contract`，其下有 `## Presentation Contract` 與 `## Presentation Form`。
    報告屬於 skill，所以它的契約放在這裡，不放在 RSDC；它要講清楚 RSDC 的 Presentation Contract 所要求的每一件事，而寫報告的 step 讀的是這份契約，不是 RSDC。
  - **Workflow**：執行程式的 step 寫出完整的命令——`{python} <program>` 加上 CLI 規定的每一個參數——以及每一種 exit status 要怎麼處理。

- target skill 沒有 Skill README 時，照 README template 寫出它：它的 Dataflow、Step Purposes、Files Each Step Uses、When the Skill Is Changed 與 Tracked Dependencies。
  把 Skill Source 中執行時不需要的每一部分搬進去——`# Dataflow` 或 `# Steps at a Glance` 一節、step 的 Purpose、介紹 Purpose 的那一段，以及回答 scripted-versus-not 規則的粗體句——並從 Skill Source 刪掉。
  然後以 **Dependency Checker** 記錄它的檔頭引用區。
  - 範例：`{python} {skillGroups.common}/scripts/depends_on.py record "{skillGroups[<group>]}/skills/check-stop-price/README.md"`

- Skill README 已存在時，只改它的 `## Dataflow`。

- 下列規則適用於每一處編輯：
  - 只引用 RSDC 第 1、2 章的內容，以編號加上標題引用——`§2.7 *Derivation Rules*`；子節則以它自己的標題引用——`§2.7 *The Verdict*`。
  - 保持 target skill 的行為不變：同樣的 step、命令、輸出與順序。
    在此發現的 Skill Source 與程式之間的矛盾，在因它而改動任何東西之前，先讓使用者看到。
  - 保留 Skill Source 自己的慣例：它 glossary 的形式、它的路徑寫法、它共用各節的措辭。

- 然後逐節審閱 Skill Source 的重複內容，依 Step 8 的做法分成 A、B、C 三類——一個 step 必須單獨閱讀的契約，例如 Report Contract，不算重複：顯示發現、詢問要套用哪些，然後套用 **Answers** 指名的那些。

- 保存 `step_10.yaml`，內容為：
  - `changes`：Skill Source 與 Skill README 每一部分改了什麼。
  - `readmeWritten`：本 step 整份寫出 Skill README 時為 true。
  - `findings`：重複內容的發現。
  - `applied`：已套用的發現。

- 以 **step saver** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。

- 顯示 Skill Source 與 Skill README 的路徑，並逐部分列出改了什麼。


## Step 11 - Check the Skill's Citations

- 照 Step 3 的做法，對 Skill Source 執行 **Source Scanner**。
  它必須以 `0` 結束。
  它的 step inventory 還必須列出 `step_3.yaml` 中 step inventory 的那些 step；未經使用者同意而改變的 step，要改回來。

- 對 RSDC 與 Skill Source 執行 **RSDC Checker**。
  它從 Skill Source 旁邊的 Skill README 讀 skill 的 Dataflow，Skill Source 若還有 `# Dataflow` 就判為失敗。
  - 範例：`{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "{skillGroups[<group>]}/skills/check-stop-price/references/StopPriceChecker-RSDC.md" --skill "{skillGroups[<group>]}/skills/check-stop-price/SKILL.md"`

- 依它的 exit status 處理：
  - `0`：用 **Dependency Checker** 在 Skill Source 檔頭引用區裡 RSDC 的那一行記下 RSDC——記的是 skill 所引用的那幾節現在的樣子——讓之後的檢查分辨得出其中哪一節改過；然後繼續。
    - 範例：`{python} {skillGroups.common}/scripts/depends_on.py record "{skillGroups[<group>]}/skills/check-stop-price/SKILL.md" --target "[[StopPriceChecker-RSDC]]" --cited`
  - `1`：針對每一個 `[FAIL]` 修正 Skill Source 或 Skill README，再執行一次本 step，直到通過為止。
    若 skill 需要的名稱 RSDC 沒有定義，就是 RSDC 缺了一項契約：把它加進 RSDC 的第 2 章，並也再執行一次 Step 9 的 script。
  - `2`：修正命令或路徑，再執行一次。

- 保存 `step_11.yaml`，內容為：
  - `scannerVerdict`
  - `inventoryMatches`
  - `checkerVerdict`
  - `runs`
  - `contractsAdded`：加進 RSDC 第 2 章的名稱（若有）。
  - `dependencyRecorded`：記進 Skill Source 的指紋，以及日期。

- 以 **step saver** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。

- 顯示兩個 verdict、記下的指紋，以及加進去的契約（若有）。


## Step 12 - Write the MD Report

- 每一次執行都以這個 step 結束，`run step N` 與被某個 step 停止的執行也一樣（MUST FOLLOW），前提是 Step 0 已經找到這次執行。

- 執行 **Gate**：`{python} {skillGroups.common}/skills/gen-rsdc-skill/scripts/gate.py --compare <Working Dir>/step_0.yaml`。
  它以 `2` 結束時，把每一行 `[FAIL]` 寫進 MD report 的 **Run** 一節，並顯示給使用者。

- **完整執行**讀取 Working Dir 中的每一份 `step_{N}.yaml`，並整份寫出 MD report。

- **`run step N`** 讀取這次叫用所執行之 step 的 step file——Step 0、1、2 與 N——以及那次執行的 MD report。
  它只更新那些 step 的節與 **Twins** 一節，其他每一節以及表頭的 Created 與 Prompt 都保持原樣。
  run record 的 `prompts` 說明這次執行有哪幾次叫用。
  若 MD report 不存在，就照完整執行的做法整份寫出。

- MD report 依 [report-md-rules.md]({skillGroups.common}/rules/report-md-rules.md) 寫出，標題為 `RSDC for <target skill>`：表頭以 run record 的路徑作為它的 Checkpoint、以 run record 的 `prompts` 第一項的 `prompt` 作為它的 Prompt；其後依 step 的順序，每一份 step file 一節，每一節只依據那一份檔案寫出，最後一節講 twin：
  - **Run**（`step_0.yaml`）：target skill、這次是完整執行還是 `run step N`、Run Number，以及 Working Dir。
  - **Target Skill**（`step_1.yaml`）：Skill Source 路徑、RSDC 路徑（或說明尚無），以及 SKILL twin、Skill README、README twin 與 RSDC twin 是否存在。
  - **Template and Standard**（`step_2.yaml`）：三個版本與每個檔案的指紋（記下的與現在的），以及它們是否一致。
  - **Step Inventory**（`step_3.yaml`）：一張欄位為 **Step**、**Title** 與 **Programs** 的表格，並標明每支程式是否位於 target skill 的目錄內。
  - **Delimitation**（`step_4.yaml`）：確認後的 Delimitation table，其後列出各處不一致。
  - **C4 Model**（`step_5.yaml`）：C4 model 的路徑、c4 skill 那次執行的 Run Number、deployment 從哪裡來、各個 view，以及 Structurizr local 的 URL 與 PID，連同會停掉它的 `kill <pid>`，Windows 上則是 `Stop-Process -Id <pid>`。
  - **Context Names**（`step_6.yaml`）：定下的 Names table、給 software system 的名稱、移除的 components，以及各個 view 有沒有重新 export。
  - **RSDC**（`step_7.yaml`）：它的路徑與行數、它是新寫的、改寫的，還是保留原樣，以及嵌入的 view。
  - **Review**（`step_8.yaml`）：每一類各一份編號清單列出發現，每一項標明是否已套用，以及新的行數。
  - **RSDC Check**（`step_9.yaml`）：verdict 那一行、每一個保留下來的警告與保留的理由，以及 STE 的 verdict 與留下的每一個 STE 用字警告、它的行號與原因。
  - **Skill Source**（`step_10.yaml`）：它的路徑與 Skill README 的路徑、Skill README 是否整份寫出、逐部分改了什麼，以及重複內容的發現，每一項標明是否已套用。
  - **Citation Check**（`step_11.yaml`）：兩個 verdict、記下的指紋，以及加進去的契約（若有）。
  - **Twins**：`step_1.yaml` 找到的每一份 twin，以及本次執行是否改動了它所翻譯的文件——RSDC twin 對應 RSDC，SKILL twin 對應 Skill Source，README twin 對應 Skill README——改動了就讓它過時，由 `chinese` skill 更新。

- 檔案中有 `stopped` 的 step，仍然有它的一節，並說明原因；Working Dir 中沒有檔案的 step，就沒有它的一節。

- 保存 `step_12.yaml`，內容為：
  - `mdReport`：它的路徑。
  - `sections`：寫出或更新的各節。

- 以 **step saver** 更新 run record，加上 `--last`；有 step 讓本 skill 停止時，改加 `--stopped "<why>"`。

- 以 MD report、run record、RSDC、Skill Source 與 Skill README 的路徑作為可點擊的 Markdown 連結作結（MUST FOLLOW），指名本次執行讓哪些 twin 過時了，並給出留下在跑的 Structurizr local 的 URL 與 PID。
