---
name: check-rsdc
description: >-
  對照 RSDC-Standard.md 與它的 RSDC template，檢查一份 RSDC——一個 app 或一個 skill 系統的設計文件。共用的 RSDC Checker 做程式能做的檢查——template 的形狀、讀寫表、C4 model 與它的圖、帶編號的 forward reference、第 1 章中程式碼的名稱、goals table 與繁體中文 twin。接著由 agent 讀 RSDC，做程式做不到的檢查——每條規則的結果、第 1 章與第 2 章的範圍、不帶編號的 forward reference，以及守住每個 goal 的規則。header quote 沒有給出 template 時，由使用者選一個。skill 在對話中與一個由本機 review server 提供的 review page 上呈現報告，使用者在頁面上選要套用的 entry。它在 Working Dir 中寫它的 working data，以及一份 run record。只有為使用者選定的 entry，它才修改 RSDC 與它的 twin，然後再執行一次 RSDC Checker。chinese skill 可能在 keep-English list 中加入一個 term。
---

本文件為 [SKILL.md](skill-groups/common/skills/check-rsdc/SKILL.md) 的繁體中文版。
任一份改了某節，另一份必須在同一次執行中一起改。

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-14`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-26`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：absolute、author、background、backslash、block quote、browser、card、checked RSDC、checker、chinese、choice、comma、comment、consequence、cost、decision entry、direct fix、element、entries file、finding、flag、forward reference、forward slash、inline-code span、issue、JSON、keep-English list、language、letter、line reference、map、model、natural language、Node.js、option、panel、parity、pending、port、PowerShell、probe、recommendation、relationship、requirement、review builder、review page、review server、RSDC Standard、selector、severity、shared、status file、tab、target。

# TERMINOLOGY

每個 skill 都以相同定義使用這些 term。

- **Run Number** — 一次執行的編號 `{yymmdd}.{N}`。
  `{N}` 是本 skill 在那一天的執行序號，從 1 開始。
- **Working Dir** — 一次執行的目錄，存放這次執行的所有 working data：它的資料檔與暫存檔。
  在本 skill 中，它是 Checkpoint Dir，由 **CONFIGURATION** 給出。
  skill 不移除它。
- **Checkpoint Dir** — 位於 workspace 根目錄 `checkpoints\` 中的 Working Dir。
- **Run record** — 記下一次執行的 prompt、AI model、時間與結果的檔案。
  分析 skill 的效率時會用到它。

# DEDICATED TERMINOLOGY

只有本 skill 使用的 term。

- **RSDC** — 分為 Requirements、Specification、Design 與 Coding 四章、遵守 **RSDC Standard** 的設計文件。
  它是一個 app 或一個 skill 系統的 `X-RSDC.md`。
- **checked RSDC** — 本次執行所檢視的 **RSDC**。
- **twin** — **checked RSDC** 旁邊的 `X-RSDC-tw.md`：它的繁體中文版，逐行對應。
  **checked RSDC** 可能沒有 twin。
- **RSDC Standard** — `RSDC-Standard.md`：四章各自的 responsibility，以及每份 RSDC 都遵守的規則。
  **規則由它 own。**
  本 skill 只套用規則。
  因此，新增或修改一條規則，改的是那份檔案，而不是某個 step。
- **RSDC template** — 有人寫一份 RSDC 時所用的 template：**app template** 或 **skill template**。
  形狀由它 own。
  形狀是：
  - 標題。
  - 章與節的標題，以及它們的順序。
  - 系統的 RSDC 不一定要有的節。
- **app template** — `gen-rsdc-app` skill 的 `RSDC-App-tmp.md`，用於 app 的 RSDC。
- **skill template** — `gen-rsdc-skill` skill 的 `RSDC-Skill-System-tmp.md`，用於 skill 系統的 RSDC。
- **RSDC Checker** — 共用的 `check_rsdc.py`：程式能對 RSDC 做的檢查。
- **checker output** — **RSDC Checker** 一次執行所顯示的文字，執行會把它存在 **Working Dir** 中。
- **check** — 本 skill 的八項測試之一：
  `1` `Template shape and tables`、`2` `Forward references`、`3` `Requirements boundary`、`4` `Rule consequences`、`5` `Specification scope`、`6` `Goals and rules`、`7` `Twin parity`、`8` `STE`。
  每次執行都套用全部八項。
- **finding** — 一個位於某個檔案某一行的缺陷，附上那一行的文字。
  在某一行上找不到的缺陷不算 finding，報告也不顯示它。
- **issue** — 不遵守 **RSDC Standard** 某條規則、**RSDC template** 的形狀或 **twin** 定義的 finding。
- **recommendation** — 遵守了規則、但讓 RSDC 比較不容易讀或不容易保持正確的 finding。
  作者可以選擇不套用。
- **verdict** — 某一項 check 對某一份 **checked RSDC** 的結果：✅ 沒有 finding、⚠️ 只有 recommendation、❌ 一項以上的 issue、➖ 不適用。
- **entry** — 報告中帶編號的一個部分 `<check>.<n>`，有一項 **finding** 以及修正它的變更。
  它是 **direct fix** 或 **decision entry**。
  使用者在 **review page** 上、或在對話中以編號選定 entry。
  一個編號只在顯示它的那份報告中才指得到一個 entry。
- **direct fix** — 只有一個明確變更的 entry：先是它的 Problem，再是它的 Fix。
- **decision entry** — 使用者必須做決定的 entry：先是它的 Original 各行，再是它的 Problem，然後是它的各個 **option**。
- **option** — 修正某個 decision entry 的一個以字母標示的 alternative，`(a)`、`(b)` 及其後的字母，使用者會與其 entry 一起寫出（`4.2(a)`）。
- **checker defect** — **RSDC Checker** 錯誤的結果，或它找不到的缺陷。
  它不是 **checked RSDC** 的缺陷。
  它不是 entry，也不計入任何計數。
- **entries file** — **Working Dir** 中的 `entries.json`：以資料寫成的 Step 4 報告，**review builder** 由它產生 **review page**。
- **line reference** — **entries file** 標示一行的寫法：`{{en:N}}` 是 **checked RSDC** 的第 N 行，`{{tw:N}}` 是它的 **twin** 的第 N 行。
  `N-M` 是一段範圍的行，`N,M` 是兩行以上。
- **review page** — **Working Dir** 中的 `review.html`：每個 entry 一張卡片，**checked RSDC** 與它的 **twin** 並排。
  點一下 line reference，就在兩份檔案中顯示那一行。
  每份 **checked RSDC** 有一個分頁。
- **choice** — 使用者在一個 entry 的卡片上設定的選擇。
  direct fix 是 `apply`，decision entry 是某個 **option** 的字母，或 `skip`、`?`。
  `?` 是使用者對這個 entry 的疑問。
  沒有 choice 的 entry 是待定的。
- **comment** — 使用者可以寫在一個 entry 的卡片上的文字。
  Step 5 套用那個 entry 之前會先讀它。
- **status file** — **Working Dir** 中的 `review-status.json`：每個有 choice 或 **comment** 的 entry 的 choice 與 **comment**。
- **review builder** — 本 skill 的 `make_review.py`。
  `build` 由 **entries file** 產生 **review page**，`selections` 顯示 **status file** 的 choice。
- **review server** — 本 skill 的 `review_server.js`：它在 `http://127.0.0.1:8791/` 提供 workspace 的每個 **review page**，並寫 **status file**。
  它需要 Node.js，而且執行結束後它仍繼續運作。

# CONFIGURATION

本 skill 在一次執行中使用的值。

執行時讀取或執行的輸入與工具：

- **Workspace configuration** — workspace 根目錄的 [config.yaml](config.yaml)。
- **RSDC Checker** — `{skillGroups.common}\scripts\check_rsdc.py`。
- **RSDC Standard** — `{skillGroups.common}\references\RSDC-Standard.md`。
- **app template** — `{skillGroups.common}\skills\gen-rsdc-app\assets\RSDC-App-tmp.md`，以及它旁邊的 twin `RSDC-App-tmp-tw.md`。
- **skill template** — `{skillGroups.common}\skills\gen-rsdc-skill\assets\RSDC-Skill-System-tmp.md`，以及它旁邊的 twin `RSDC-Skill-System-tmp-tw.md`。
- **keep-English list** — `{skillGroups.common}\references\tw-keep-english.md`，**RSDC Checker** 檢查 **twin** 時會讀它。
- **chinese skill** — `{skillGroups.common}\skills\chinese\SKILL.md`，Step 5 執行它來修改 **twin**。
- **review builder** — `{skillGroups.common}\skills\check-rsdc\scripts\make_review.py`。
- **review server** — `{skillGroups.common}\skills\check-rsdc\scripts\review_server.js`，使用 port 8791。
- **Run data rules** — `{skillGroups.common}\rules\run-data-rules.md`。

一次執行的 working data，執行結束後沒有人、也沒有 skill 會讀：

- **Working Dir** — Checkpoint Dir `checkpoints\check-rsdc\{yymmdd}.{N}\`。
  它存放每份 **checked RSDC** 及其 **twin** 的 **checker output**、**entries file**、**review page** 與 **status file**。
  **status file** 必須保留到 Step 5，而 Step 5 可能在 Step 4 之外的另一個 session 開始。

最後的輸出，由人、另一個 skill 或後續分析讀取：

- **Run record** — `database\skill-runs\check-rsdc\{yymmdd}.{N}.yaml`。
- **Step saver** — `{skillGroups.common}\scripts\save_step.py`。
- **checked RSDC** 與它的 **twin** — prompt 給出的每個 `X-RSDC.md`，以及它旁邊的 `X-RSDC-tw.md`。

# MUST FOLLOW

- 一次執行 workflow 的一個 step，並顯示每個 step 的編號。
- **本 skill 沒有 `run step N` selector，每次執行都是完整的一次執行。**
  **RSDC Checker** 幾秒內就跑完，而 Step 3 的決定依賴整份文件。
  因此，沒有必要從某個 step 重新開始一次執行。
  不要替本 skill 加 step selector。
  Step 5 也不是 step selector：只有在使用者選定報告中的 entry 時才會執行。
- **在使用者選定 entry 之前只做檢查。**
  Step 0-4 不修改 **checked RSDC** 或它的 **twin**。
  **RSDC Checker** 在 Step 1 記下它們的 hash，在 Step 4 比對，如 [check_rsdc.md]({skillGroups.common}/scripts/check_rsdc.md) 的規則 2 所說。
  Step 5 只為使用者在 **review page** 上或以編號選定的 **entries** 修改它們。
  使用者也要選定每一個 **direct fix**。
- **本 skill 不產生 MD report，也不產生 step 檔。**
  它在對話中與 **review page** 上呈現報告。
  它在 **Working Dir** 中寫 **checker output**、**entries file** 與 **review page**，並寫 **Run record**。
  在 Step 5，它也寫 **checked RSDC** 與它的 **twin**。
  `lint_skill.py` 的 rule 13 在 README.md 沒有列出 step 寫的檔時給出 warning。
- **step saver** 取得 Run Number 並寫出 run record，如 [save_step.md]({skillGroups.common}/scripts/save_step.md) 所說。
- 一次執行的 Working Dir，遵守 [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md)。
- **Working Dir 中的每一份檔案都只有一個寫入它的 step。**
  Step 2 與 Step 5 各自寫自己的 **checker output**。
  Step 4 寫 **entries file**，並以 **review builder** 寫 **review page**。
  沒有任何 step 寫 **status file**：只有 **review server** 寫它。
  Step 5 每執行一次 **RSDC Checker** 就寫一份新檔，`checker-<n>-after.txt` 與 `checker-<n>-tw-after.txt`。
  因此，報告所給的輸出維持在報告讀到它時的樣子。
- 如果不只一個 step 寫進同一份資料檔，第一個 step 再執行一次時，就會抹掉其他 step 的資料。
  例如，一次 `run step 1` 會把整份檔案重寫一次。
  這會抹掉所有後續 step 的結果，而且沒有任何訊息告訴你。
- **只依據 RSDC 與 RSDC Standard 的文字做每一個決定。**
  不要讀 RSDC 所描述之系統的程式碼。
  本 skill 是拿文件比對 **RSDC Standard**，不是拿文件比對程式碼：拿它比對程式碼的是 `gen-rsdc-app` 與 `gen-rsdc-skill`。
- **skill 停止前，顯示 run record 的路徑。**
  只顯示路徑，不顯示其內容。
  把它寫成點一下就能開啟的 Markdown 連結。
  它的連結目標從 workspace 開始，並以正斜線為分隔符：`[{yymmdd}.{N}.yaml](database/skill-runs/check-rsdc/{yymmdd}.{N}.yaml)`。
  每次執行都要這樣做，在結束前停下的執行也一樣。
  若這次執行在寫出 run record 之前就停下，不顯示任何路徑，並告訴使用者它停在哪裡。
- **報告給出的每一個檔案與行，都必須是點一下就能開啟的連結。**
  **checked RSDC** 通常不在本 workspace 中，因此只有絕對路徑的連結目標才找得到它。
  - 格式：`[<file>:<n>](<absolute-path>:<n>)`，路徑中使用正斜線。
    反斜線會讓連結錯誤。
    路徑中有空格時，把目標包在 `<…>` 裡。
  - 每一個 Problem 與 Original 行，以及報告文字中給出的每一行，都要這樣做。
  - 在 **entries file** 中，每一行都以 **line reference** 標示，而不是連結。

# Prompt Examples


## Prompt 1

```
/check-rsdc
D:/Projects/InvestForge/InvFinSight/docs/InvFinSight-RSDC.md
```

## Prompt 2

```
/check-rsdc
D:/Projects/Audio/docs/Audio-RSDC.md, D:/Projects/Crawl/docs/Crawl-RSDC.md
```

## Prompt 3

```
Check that InvFinSight-RSDC.md obeys the RSDC standard, and find each forward reference in it.
```


# Workflow

## Step 0 - Warmup

- 找出 `{python}`，也就是 workspace 根目錄中 `.venv` 的 Python。
  在 macOS 與 Linux 上是 `.venv/bin/python`，在 Windows 上是 `.venv\Scripts\python.exe`。
  以 `{python}` 執行之後各 step 的每個 script：**RSDC Checker** 會載入共用的 `depends_on.py`，而 `depends_on.py` 需要 `PyYAML`。
  每個指令都在新的 shell 中執行，新的 shell 不會沿用另一個指令啟動的 `.venv`。
  如果 workspace 沒有 `.venv`，就停止。
  告訴使用者照 `common` skill group 中 forge-setup.md 的第 3 步建立它。

- 讀取 [config.yaml](config.yaml)，也就是 workspace 根目錄的設定檔，並找出這個值：
  - **`skillGroups`**：從 group 名稱對應到其 skill 根目錄的 map。
    本 skill 的目錄是 `{skillGroups.common}\skills\check-rsdc\`。
  - 把本 `SKILL.md` 中的每一個 `{skillGroups.common}`，換成你找到的值。
    指令中與每一個連結目標中也要這樣做。
  - 如果 `config.yaml` 不存在，或缺少必要的鍵，就停止，並請使用者補上。

- 本 skill 不呼叫任何 Azure DevOps API，也不需要 `ADO_PAT`：它只讀本機檔案。

- 執行 workflow 之前，確認下列檔案都在。
  缺了任何一個就停止，並說出它的名稱。
  - `{skillGroups.common}\scripts\check_rsdc.py`
  - `{skillGroups.common}\references\RSDC-Standard.md`
  - `{skillGroups.common}\skills\gen-rsdc-app\assets\RSDC-App-tmp.md`
  - `{skillGroups.common}\skills\gen-rsdc-skill\assets\RSDC-Skill-System-tmp.md`
  - `{skillGroups.common}\skills\check-rsdc\scripts\make_review.py`
  - `{skillGroups.common}\skills\check-rsdc\scripts\review_server.js`

- prompt 符合 **Prompt Examples** 中的某一個範例。
  解析它，找出這一項：
  - **RSDC paths**（必要）：一個或多個 `X-RSDC.md` 的路徑，以逗號或空白分隔。
    每個路徑是絕對路徑，或從 workspace 根目錄開始。
    自然語言的 prompt 可能只給檔名。
    這時請使用者給出完整路徑。
    依 prompt 中的順序，從 1 開始給每個路徑一個編號 `<n>`。

- 對每個路徑，確認檔案存在，而且檔名以 `-RSDC.md` 結尾。
  也確認它不是 twin，`-RSDC-tw.md`。
  顯示每個不正確的路徑，並且不檢查它。
  如果一個路徑都不剩，就停止，並請使用者提供一個。
  對每個剩下的路徑，記錄它旁邊有沒有 **twin**。

- 保存 canonical skill invocation，讓之後的 step 可以引用。

- 以 **step saver** 取得 Run Number 並寫出 run record：`{python} {skillGroups.common}/scripts/save_step.py --skill check-rsdc --new-run --prompt "<canonical skill invocation>" --model "<model>"`。
  建立 Working Dir。

- 顯示 Run Number，以及一張表，欄位為 **#**、**RSDC**（連到該檔案的連結）與 **Twin**（yes 或 no）。

- 以 **step saver** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。


## Step 1 - Resolve the RSDC Template

- 對每份 **checked RSDC**，讀它的 header quote：標題下方的 `>` 各行。
  - 如果有一行有連結 `[[RSDC-App-tmp]]`，它的 template 就是 **app template**。
  - 如果有一行有連結 `[[RSDC-Skill-System-tmp]]`，它的 template 就是 **skill template**。
  - 如果沒有任何一行有其中一個連結，就請使用者為這份 RSDC 選一個 template。
    可選的是 `app`（**app template**）與 `skill system`（**skill template**）。
    不要從 RSDC 的內容去選 template。
    template 錯了，check 1 就會把 RSDC 本來就正確地沒有的節當成缺少。
    記下 header quote 沒有給出 template，因為這是 check 1 的一項 finding。

- 顯示一張表，欄位為 **#**、**RSDC**、**Template** 與 **From**（`header quote` 或 `user`）。

- 對每份 **checked RSDC**，用 **RSDC Checker** 與 `--record-hash` 記下它與它的 **twin** 的 hash，存成 Working Dir 中的 `rsdc-hashes-<n>.json`。
  Step 4 會再比對一次：Step 5 之前的 step 不改這些檔。
  - 範例：`{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "<RSDC path>" --tw "<twin path>" --record-hash "checkpoints/check-rsdc/{yymmdd}.{N}/rsdc-hashes-<n>.json"`

- 以 **step saver** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。


## Step 2 - Run the RSDC Checker

- 對每份 **checked RSDC**，只在這份檔案上執行 **RSDC Checker**。
  把全部輸出連同 exit status 存成 Working Dir 中的 `checker-<n>.txt`。
  - `--rsdc`：**checked RSDC** 的路徑。
  - `--template`：Step 1 找到的 **RSDC template** 的路徑。
  - `--work-dir`：這次執行的 Working Dir，C4 model 的 export 留在它的 `c4-export/<RSDC name>/`。
  - 範例：`{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "<RSDC path>" --template "{skillGroups.common}/skills/gen-rsdc-app/assets/RSDC-App-tmp.md" --work-dir "checkpoints/check-rsdc/{yymmdd}.{N}"`

- 對每份有 **twin** 的 **checked RSDC**，在這兩份檔案上執行 **RSDC Checker**。
  把輸出存成 Working Dir 中的 `checker-<n>-tw.txt`。
  - `--tw`：**twin** 的路徑。
  - `--tw-template`：**RSDC template** 旁邊的 twin。
  - `--keep`：**keep-English list** 的路徑。
  - 範例：`{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "<RSDC path>" --tw "<twin path>" --template "<template path>" --tw-template "<template twin path>" --keep "{skillGroups.common}/references/tw-keep-english.md"`

- **RSDC Checker** 拿 **checked RSDC** 比對 **RSDC template** 的形狀、**RSDC Standard**、與它相鄰的 C4 model `c4/workspace.dsl`，加上 `--tw` 時也比對它的 **twin**。
  [check_rsdc.md]({skillGroups.common}/scripts/check_rsdc.md) 寫出它的每一條規則與結果。
  沒有 C4 model 或沒有 `structurizr` 指令時，它給出 `[WARN]`，不拿 RSDC 比對 model，如規則 42 所說。
  它執行 asd-ste skill 的 `check_ste.py --ste`，完整的輸出是 Working Dir 中的 `ste/<RSDC name>.txt`。
  它對每個條件給出一行 `[PASS]`、`[FAIL]` 或 `[WARN]`，附上造成它的那些行，最後一行是 `verdict: PASS` 或 `verdict: FAIL`。
  沒有一行的結果是 `[FAIL]` 時，exit status 是 `0`；有一行是這個結果時是 `1`；無法執行時是 `2`。

- 如果 exit status 是 `2`，表示指令或某個檔案不正確。
  這時顯示輸出，並且在 Step 3 不檢視這份 RSDC。

- 對每份 **checked RSDC** 顯示一行。
  這一行給出每份 **checker output** 的 `[PASS]`、`[FAIL]` 與 `[WARN]` 行數。
  它也給出連到每份 **checker output** 的連結。

- 以 **step saver** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。


## Step 3 - Apply the Checks

- **這個 step 沒有 script。**
  agent 必須讀文字，套用下表最後一欄的規則或測試。
  照下面的指示做，不要用 script。

- 做決定之前先讀 **RSDC Standard**：「Core Writing Principle: One-way Dependency」一節，以及每一章的那一節。
  重新讀一次這份檔案，不要用你之前讀過的版本。
  接著讀完整份 **checked RSDC**。

- 首先，拿 **checker output** 的每一行 `[FAIL]` 與 `[WARN]` 比對 RSDC。
  - 與 RSDC 文字相符的一行，成為下表中某項 check 的 **finding**。
  - 不相符的一行是 **checker defect**。
    例如，如果 RSDC Checker 找不到各章的標題，它就把每個引用都放在不屬於任何節的位置。
    這時它對每個 forward reference 給的 `[PASS]`，並不表示 RSDC 是正確的。
  - 如果某個 checker defect 讓某項 check 找不到它的 finding，就讀 RSDC 來做那項 check。
    並在報告中說明。

- 然後依編號順序套用每一項 check：

  | # | Check | How | The rule |
  |---|-------|-----|------|
  | 1 | Template shape and tables | **checker output** 中的形狀、讀寫表與 C4 model 的圖，以及沒有給出 template 的 header quote（Step 1） | **RSDC template** 的形狀，以及 **RSDC Standard** 的 System Context、Dataflow、Containers、Components 與 Core Component Responsibilities |
  | 2 | Forward references | 帶編號的引用看 **checker output**。不帶編號的 forward reference 要讀 RSDC，例如「refer to the section below」、「as later sections tell」，或本節使用了一個後面某節才給出的 term | No Forward Reference |
  | 3 | Requirements boundary | 第 1 章的 inline code、URL 路徑、檔名與旗標看 **checker output**；再讀第 1 章的每一句，套用最後一欄的規則 | **RSDC Standard** 第 1 章的第一條規則 |
  | 4 | Rule consequences | 讀第 2 章的每條規則，套用最後一欄的規則 | 「Every rule says what breaks when it is broken」 |
  | 5 | Specification scope | 讀第 2 章的每一句，套用最後一欄的測試 | **RSDC Standard** 第 2 章的測試 |
  | 6 | Goals and rules | goals table 看 **checker output**；再讀第 1 章的每個 goal，以及它那一列中的規則，套用最後一欄的規則 | 「Each system goal must have a related rule in chapter 2」，以及 goals table |
  | 7 | Twin parity | 這兩份檔案的 **checker output**；RSDC 沒有 **twin** 時為 ➖ | **twin** 的定義 |
  | 8 | STE | **checker output** 中的 STE 檢查：`check_ste.py --ste` 的 verdict、它的 `[FAIL]` 行與字的警告數；讀它指出的完整輸出 | 「Write the RSDC in STE」 |

- **為報告記下每一項 finding**，依 check 與 RSDC 分開：
  - 它的 severity，**issue** 或 **recommendation**。
  - 它的檔案與行號，以及完整的那一行。
  - 這一行不遵守規則的原因。
  - 修正它的變更。
- 把每一項 finding 記成一個 entry：
  - 只有一個明確變更的 finding 成為 **direct fix**。
    記下變更，若是用字的變更，附上新文字。
  - 有一種以上合理修正的 finding 成為 **decision entry**。
    例如，要修正一個 forward reference，可以把內容移進本節。
    或者，可以把本節移到另一節之前。
    記下它改到的每一行，以及每個 **option**，附上該 option 會改的行與代價。
  - 對英文 RSDC 的變更也會改到它的 **twin**：在同一個 entry 中列出 twin。

- **也記下每項 check 判定正確的結果**：
  - 你接受的 `[PASS]` 行。
  - check 4 讀了幾條規則，以及 check 6 讀了幾個 goal。
  - 每一項因 checker defect 而改以 RSDC 文字完成的 check。

- 把每一個 **checker defect** 記在與 finding 不同的地方。
  附上它造成的那一行 **checker output**。

- 以 **step saver** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。


## Step 4 - Report the Findings

- **報告與 entries file 由 agent 寫，不由任何 script 寫。**
  agent 必須把結果排成使用者能用的順序，程式做不到這件事。
  **review builder** 只檢查 **entries file**，並由它產生 **review page**。

- **在對話中呈現報告。**
  然後把同一份報告寫成 **entries file**，並由它產生 **review page**。

- **呈現 Step 3 的 finding，不要再做一次決定。**
  寫的時候看到缺少的部分，就是某項 check 缺少的部分。
  把它記為 **checker defect**，而不是新的 **entry**。

- **每份 checked RSDC 寫一節**，依 Step 0 的順序。
  每一節開頭一行寫出：這份 RSDC、它的 template，以及它整體的 **verdict** 與總數。

- **其中每項 check 寫一個小節**，依編號順序，內容為 **verdict → notes → entries**：
  - **Verdict**——這項 check 對這份 RSDC 的 **verdict**。
  - **Notes**——一兩句不帶編號的說明，講這項 check 檢視、判定為正確的部分。
  - **Direct fixes**，然後是 **Needs your decision**——兩個標籤一律列出。
    其中一個是空的時候，寫 **None**。

- **給每個 entry 編號 `<check>.<n>`：**
  - `<n>` 在每項 check 中都從 1 開始。
  - 每個 direct fix 排在前面，每個 decision entry 接續同一個序號。
  - 本次執行檢視了一份以上的 RSDC 時，使用者要寫出 RSDC 與編號（`#2 4.1`）。

- **每個 entry 的開頭**是 `**<check>.<n> <the problem in one line>**`，接著是它的 severity。

- **direct fix 的格式是 Problem → Fix：**
  - **Problem**——以連結列出它的檔案與行號、加引號的文字，以及它不遵守規則的原因。
  - **Fix**——在 RSDC 與它的 **twin** 中的變更；若是用字的變更，附上新文字。

- **decision entry 的格式是 Original → Problem → Options：**
  - **Original**——這個決定改到的每一行，以連結列出檔案與行號，並在下方以 block quote 引述完整的一行。
    不要截斷任何一行，也不要用 `…` 取代它的文字。
  - **Problem**——這些行不遵守規則的原因，或使用者必須從中選擇的各個 alternative。
  - **Options**——`(a)`、`(b)` 及其後的字母，每個都寫出它的變更、改到的行，以及它的代價。
    接著是 **Best option**：你選的 **option**，並用一句話說明其他 option 為何不如它。

- **用繁體中文寫報告。**
  RSDC 有 **twin** 時，每一行都以 **twin** 的行給出。
  引述 **twin** 的文字。
  **review page** 會在旁邊顯示 RSDC 的對應行。
  文字的變更先給 **twin** 的新文字。
  再在「英文檔」這個標籤之後給 RSDC 的新文字。

- **Problem、Fix 與每個 option 的變更，寫成清單，每行簡短。**
  每一行以 `- ` 開頭。
  位在另一行之下的行，`-` 前面多兩個空白。
  chat 中的報告用同樣的清單。

- **報告結尾只給下列各部分，依此順序：**
  1. **Root cause**——只有當一項以上 check 的 finding 來自同一個原因時才寫：寫出這個原因，以及它的 entry 編號。
  2. **Checker defects**——Step 3 記下的每一個 **checker defect**，附上它造成的那一行 **checker output**。
  3. **What to do next**——給出 **review page** 的連結，請使用者在每張卡片上設定 choice。
     然後使用者在對話中寫 `apply`。
     也告訴使用者，在對話中寫 entry 的編號同樣可以，例如 `2.1, 4.3(a)`。

- 報告之後，以寫檔案的工具在 **Working Dir** 中**寫 entries file**。
  它是一個 JSON 物件，文字與報告相同：
  - `run`：Run Number。
  - `rsdcs`：每份 **checked RSDC** 一個物件，依 Step 0 的順序，有下列 key：
    - `n`、`rsdc` 與 `twin`：它的編號，以及 RSDC 與它的 **twin** 的絕對路徑。
      RSDC 沒有 **twin** 時，`twin` 是 `null`。
    - `template`、`verdict` 與 `totals`：它的 template、它的 **verdict** 與總數。
    - `checks`：八項 check，依編號順序。
      每項 check 有 `check`、`name`、`verdict`、`notes` 與 `entries`。
  - 每個 entry 有 `id`（`<check>.<n>`）、`severity`（`issue` 或 `recommendation`）、`title` 與 `problem`。
    - direct fix 另有 `fix`，沒有 `options`：有 `options` 的 entry 是 decision entry。
    - decision entry 另有 `original`，每一行一個 `{"f": "en", "l": N}` 或 `{"f": "tw", "l": N}`。
      它也有 `options`，每個 **option** 一個 `{"letter", "change", "cost"}`。
      它也有 `best`，最好的 **option** 的字母，以及 `why`，用一句話說明原因。
    - **review builder** 從檔案顯示每一行 `original` 的完整文字，所以不要抄那一行。
  - `root_cause` 與 `checker_defects`：報告結尾的文字，或空值。
  - 每段文字中，每一行都以 **line reference** 標示：`{{en:N}}` 或 `{{tw:N}}`。
    `**bold**` 與 `` `code` `` 照原樣保留。
    `problem`、`fix` 與 option 的 `change` 中，以 `- ` 開頭的行組成一份清單。

- 以 **review builder** 產生 **review page**：`{python} {skillGroups.common}/skills/check-rsdc/scripts/make_review.py build --dir "checkpoints/check-rsdc/{yymmdd}.{N}"`。
  - 結束碼 `0`：它寫好了頁面，並顯示 entry 與 line reference 的數目。
  - 結束碼 `1`：**entries file** 不遵守它的規則，**review builder** 為每個問題顯示一行 `[FAIL]`。
    例如，`{{` 與 `}}` 之間不是 **line reference** 的文字就是一個問題。
    修正 **entries file**，不要改 RSDC，再執行一次指令，直到它以 `0` 結束。
  - 結束碼 `2`：**review builder** 讀不到某個檔案。
    顯示錯誤，只在對話中給出報告。

- **確認 review server 在運作。**
  它提供你啟動它的那個 workspace 根目錄底下 `checkpoints/check-rsdc` 的每個 **review page**。
  `node --version` 無法執行時，告訴使用者，並給出 review page 的路徑，而不是它的連結。
  - 查看是否有 review server 在運作：`node {skillGroups.common}/skills/check-rsdc/scripts/review_server.js --probe`。
  - 結束碼 `0`：有 review server 在運作。
    確認它顯示的根目錄是這個 workspace 的 `checkpoints/check-rsdc`。
    如果不是，告訴使用者，並給出 review page 的路徑，而不是它的連結。
  - 結束碼 `1`：port 8791 上沒有程式。
    在背景啟動一個 review server，然後再做一次 probe。
    在 macOS 與 Linux 上，執行 `nohup node {skillGroups.common}/skills/check-rsdc/scripts/review_server.js > /dev/null 2>&1 &`。
    在 PowerShell 中，執行 `Start-Process node -ArgumentList '{skillGroups.common}/skills/check-rsdc/scripts/review_server.js' -WindowStyle Hidden`。
  - 結束碼 `2`：另一個程式使用 port 8791。
    告訴使用者，並給出 review page 的路徑，而不是它的連結。

- 以 Markdown 連結顯示 review page 的連結 `http://127.0.0.1:8791/{yymmdd}.{N}/`，沒有 review server 運作時則顯示它的路徑。
  agent 有瀏覽器面板時，也在那裡開啟這個連結。

- 這個 step 結束之前，用 **RSDC Checker** 與 `--verify-hash`，把每份 **checked RSDC** 與它的 **twin** 和 Step 1 的紀錄比對。
  有檔改了，就停下，並說出哪個檔改了：Step 5 之前的 step 不改它。
  - 範例：`{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "<RSDC path>" --tw "<twin path>" --verify-hash "checkpoints/check-rsdc/{yymmdd}.{N}/rsdc-hashes-<n>.json"`

- 以 **step saver** 更新 run record，加上 `--last`。

- 以 Markdown 連結顯示 run record 的路徑。


## Step 5 - Apply the Selected Entries

- 只有在使用者於報告之後寫 `apply`，或給出 entry 編號時，才做這個 step。
  如果使用者沒有選定任何 entry，執行就在 Step 4 結束時停止。

- **找出選定的 entry。**
  - 以 **review builder** 顯示 **status file** 的 choice：`{python} {skillGroups.common}/skills/check-rsdc/scripts/make_review.py selections --dir "checkpoints/check-rsdc/{yymmdd}.{N}"`。
    它顯示每個有 choice 或 **comment** 的 entry、選取行（例如 `2.1, 4.3(a)`）、choice 為 `?` 的 entry，以及待定 entry 的數目。
  - 使用者在對話中給了編號時，用這些編號，而不是 **status file**。
    顯示編號與 **status file** 不同的每個 entry。
  - 顯示你要套用的 entry，然後套用它們。
    不要等使用者。
  - 每個 choice 為 `?` 的 entry，在對話中多說明它，不要套用。
  - 讀每個選定 entry 的 **comment**。
    如果 comment 給了不同的變更，告訴使用者。
    使用者同意之後，才套用那個 entry。

- 依每個被選定的 **entry**，以及使用者選的 **option**，修改 **checked RSDC**。
  不要改其他文字。
  如果使用者選了 decision entry 卻沒有選 option，請使用者選一個 option。

- **checked RSDC** 有 **twin** 時，對修改過的 RSDC 執行 **chinese** skill。
  chinese skill 只翻譯改過的行，並比對兩份檔案。
  不要手動修改 twin。

- 以 Step 2 的指令再執行一次 **RSDC Checker**。
  把輸出存成 Working Dir 中的 `checker-<n>-after.txt` 與 `checker-<n>-tw-after.txt`。
  顯示結果和 Step 2 的 **checker output** 不同的每一行。
  如果某個 entry 沒有修正它的 finding，告訴使用者。

- 顯示你套用的 entry，每一個附上改動的檔案與行。

- 以 **step saver** 更新 run record，加上 `--last`。

- 以 Markdown 連結顯示 run record 的路徑。
