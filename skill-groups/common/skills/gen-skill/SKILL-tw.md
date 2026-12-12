---
name: gen-skill
description: >-
  以 SKILL 與 README 兩份 template 建立一個新的 skill——從 prompt 解析 skill 名稱與描述，詢問 skill 產出哪些輸出、使用哪一個 Working Dir、是否要繁體中文 twin，把 SKILL template 複製進使用者確認的 skillGroups 根目錄，以它從 prompt 上方的對話推出的 workflow 取代每一個 placeholder，並為該 workflow 提到的每一個 script 或 reference 建立 stub。接著以 README template 寫出該 skill 的 README.md——它的 Dataflow、每個 step 的 Purpose、每個 step 用到的檔案、哪些檔案要一起改，以及它的 header quote 宣告的檔案，這些檔案的指紋由 depends_on.py 記錄。同名的 skill 只在使用者答應後才覆寫。使用者要了 twin 時，由 chinese skill 寫出 SKILL-tw.md 與 README-tw.md，它可能在 keep-English list 加入一個 term，並在使用者同意後 commit 這兩份 twin。最後，locate.py 確認 agent 找得到新 skill。每次執行都會寫出它的 run record。
---

本文件為 [SKILL.md](skill-groups/common/skills/gen-skill/SKILL.md) 的繁體中文版。
任一份改了某節，另一份必須在同一次執行中一起改。

# TERMINOLOGY

- **Run Number** — 一次執行的編號 `{yymmdd}.{N}`。
- **Working Dir** — 一次執行所用的目錄，存放這次執行所有的 working data：它的 step 檔、資料檔與暫存檔。
- **Temp Dir** — 位於 workspace 根目錄 `temp\` 的 Working Dir。
- **Checkpoint Dir** — 位於 workspace 根目錄 `checkpoints\` 的 Working Dir。
- **Step file** — Working Dir 中的 `step_{N}.yaml`。
- **Run record** — 記下一次執行的 prompt、AI model、時間與結果的檔案。
- **MD report** — skill 寫進 workspace 的 report 目錄的 Markdown 報告，放在以該 skill 命名的資料夾中。

# DEDICATED TERMINOLOGY

- **SKILL-tmp.md** — Step 2 複製成新 skill 之 `SKILL.md` 的那個 template 檔案。
  它的 placeholder 就是 Step 3 要取代的對象，因此它的形狀就是每一份被產出的 `SKILL.md` 的起點。
- **README-tmp.md** — Step 5 複製成新 skill 之 `README.md` 的那個 template 檔案：skill 中執行時用不到、修改時才用得到的部分。
  它的 placeholder 就是 Step 5 要取代的對象。
- **placeholder** — 兩份 template 裡的 `{PLACEHOLDER}` token，站在真實值應該在的位置：大括號裡是一個大寫字母，再加上一個以上的大寫字母、數字或底線。
  `{PLACEHOLDER}` 這個名稱本身只用來談論 placeholder，從來不是一個 placeholder，而小寫的大括號，例如 `{skillGroups.common}`，是執行時才解析的值；`{N}`，例如 `{yymmdd}.{N}` 與 `step_{N}.yaml` 裡的，是 template 要留下的值的一部分。
- **Skill group** — 新 skill 要寫進哪個 `skillGroups` 鍵的根目錄。
- **new skill directory** — 本 skill 建立並填寫的那個目錄：新 skill 的 `SKILL.md`、它的 `README.md`，以及旁邊的任何輔助檔。
- **TW twins** — Step 6 請 `chinese` skill 寫在所產生之 `SKILL.md` 與 `README.md` 旁邊的 `SKILL-tw.md` 與 `README-tw.md`。
- **depends_on.py** — 共用的 `depends_on.py`：它讀取一個檔案的 header quote，為其宣告的檔案計算指紋，並記錄每一項的日期與指紋。
- **locate.py** — 共用的 `locate.py`：它從名稱，在 `skillGroups` 的各個 skill group 裡找出 skill 的 `SKILL.md`，就像 agent 找 skill 一樣。
- **stub** — Step 4 為新 skill 某個 step 提到的 script 或參考檔寫出的檔案，讓這份檔案在有人寫好它之前就已經存在。
  script 的 stub 以一段註解開頭，寫出執行它的 step，以及那個 step 說它做什麼，然後以一個錯誤結束，說明這個 script 還沒寫。
  參考檔的 stub 有一個標題，以及一行說明：哪個 step 讀它，那個 step 又從它讀什麼。

# CONFIGURATION

- **SKILL-tmp.md** — `{skillGroups.common}\templates\SKILL-tmp.md`。
- **README-tmp.md** — `{skillGroups.common}\templates\README-tmp.md`。
- **depends_on.py** — `{skillGroups.common}\scripts\depends_on.py`。
- **locate.py** — `{skillGroups.common}\scripts\locate.py`。
- **DFD.md** — `{skillGroups.common}\references\DFD.md`。
- **data-types.md** — `{skillGroups.common}\references\data-types.md`。
- **skill-writing.md** — `{skillGroups.common}\rules\skill-writing.md`。
- **chinese/SKILL.md** — `{skillGroups.common}\skills\chinese\SKILL.md`。

- **Run record** — `database\skill-runs\gen-skill\{yymmdd}.{N}.yaml`。
- **save_step.py** — `{skillGroups.common}\scripts\save_step.py`。
- **new skill directory** — `{skillGroups[<group>]}\skills\<skill-name>\`，其中 `<group>` 是 Step 0 選定的 **Skill group**。
- **TW twins** — `SKILL-tw.md` 與 `README-tw.md`，位於 **new skill directory** 之中。

# MUST FOLLOW

- 逐一執行 workflow 的每個 step，並顯示每個 step 的編號。
- **本 skill 沒有 `run step N` 選擇子——每一次執行都是完整的一趟。**
  每個 step 都餵給下一個，而且沒有一個是昂貴的，因此沒有值得續跑的對象。
  絕不替它發明一個 step 選擇子。
- **本 skill 既不產出 MD report，也不產出 step 檔。**
  它的產物是 **new skill directory**：Step 2 複製、Step 3 填寫的那份 `SKILL.md`、Step 4 在 `scripts\` 或 `references\` 建立的任何 **stub**、Step 5 寫出的 `README.md`，以及使用者在 Step 1 要求時的 **TW twins**。
  除此之外，每一次執行都寫出自己的 **Run record**。
- **save_step.py** 取得 Run Number 並寫出 run record，如 [save_step.md]({skillGroups.common}/scripts/save_step.md) 所說。
- Step 3 與 Step 5 怎麼寫新的 `SKILL.md` 與 `README.md`，遵守 [skill-writing.md]({skillGroups.common}/rules/skill-writing.md)。
- **在 skill 停止之前，顯示 run record 的路徑。**
  只顯示這個路徑，不要顯示它的內容。
  把這個路徑寫成點一下就能開啟的 Markdown 連結。
  不要寫成 inline code 或純文字。
  - 用從 workspace 起算的連結目標。
    以正斜線作為其中的分隔符號。
    例如：`[{yymmdd}.{N}.yaml](database/skill-runs/gen-skill/{yymmdd}.{N}.yaml)`。
  - 每一次執行都要這樣做，提早停止的執行也一樣。
- **所產生的 `SKILL.md` 絕不連到它的 `README.md`。**
  skill 每次執行都會載入整份 `SKILL.md`，一個連結會把執行引進一份不含任何執行所需內容的檔案。
- **新 skill 的 `SKILL.md` 與 `README.md` 不帶 template 的任何 STE 標記。**
  以 ASD-STE100 Simplified Technical English 寫成的 template，在 header quote 宣告 `[[ASD-STE100_ISSUE9.pdf]]` 與 `[[ste-custom]]`，並有一段 header note，說明它是 STE 檔並列出它的技術用字。
  Step 2 與 Step 5 從複製來的檔案拿掉這兩行 header quote 與整段 header note：本 skill 寫進新檔案的內容從不經過 STE 檢查，留著這些標記，就等於宣稱做過一次沒有人做過的檢查。
  Step 7 會再讀一次這四個新檔，刪掉留下的標記。
- **絕不手寫 header quote 中的日期或指紋。**
  **depends_on.py** 會在 Step 5 寫入它們，那時它所擔保的 `README.md` 已經寫好；手打的指紋，擔保的是一次沒有人做過的閱讀。
- **絕不手寫 TW twins：Step 6 把它們委派給 `chinese` skill，而 `hooks.md` 的規則 13 會擋下不是 chinese 寫的 twin。**

# Prompt Examples


## Prompt 1

```
/gen-skill
compare-builds
Compare two pipeline builds and report differences.
```

## Prompt 2

```
/gen-skill
Compare two pipeline builds and report differences.
example:
/compare-builds
https://dev.azure.com/contoso/Firmware/_build/results?buildId=1234567&view=results
https://dev.azure.com/contoso/Firmware/_build/results?buildId=1234500&view=results
```


# Workflow

## Step 0 - Warmup

- 找出 `{python}`，也就是 workspace 根目錄的 `.venv` 裡的 Python。
  macOS 與 Linux 上它是 `.venv/bin/python`，Windows 上是 `.venv\Scripts\python.exe`。
  後面 step 的每個 script 都以 `{python}` 執行：**depends_on.py** 與 **locate.py** 需要 `PyYAML`。
  每個指令都在新的 shell 裡執行，新的 shell 不會沿用另一個指令啟動的 `.venv`。
  workspace 沒有 `.venv` 時，停下來。
  請使用者照 `common` skill group 的 forge-setup.md 第 3 步建立它。

- 讀取 [config.yaml](config.yaml)，也就是 workspace 根目錄的設定檔，並找出這個值：
  - **`skillGroups`**：從群組名稱到其 skills 根目錄的對應表，例如 `common`、`dedi` 或 `external`。
    下方用到的每個 skills 根目錄都是 `{skillGroups[<group>]}\skills\`，而兩份 template 都在 `{skillGroups.common}\templates\` 之下。
    絕不寫死 `skill-groups\...`。
  - 把本 `SKILL.md` 中的每一個 `{skillGroups.common}`，換成你找到的值。
    指令中與每一個連結目標中也要這樣做。
  - 如果 `config.yaml` 不存在，或缺少 `skillGroups`，就停止，並請使用者提供。

- 執行 workflow 之前，確認下列檔案都在。
  缺了任何一個就停止，並說出它的名稱。
  - **SKILL-tmp.md** 與 **README-tmp.md**。
  - `{skillGroups.common}\references\DFD.md`——Step 5 畫 Dataflow 所依的畫法。
  - `{skillGroups.common}\references\data-types.md`——Step 5 給 Dataflow 各項資料的種類。
  - `{skillGroups.common}\rules\skill-writing.md`——Step 3 與 Step 5 寫作所依的規則。
  - `{skillGroups.common}\skills\gen-skill\references\run-step-n.md`——新 skill 保留 `run step N` 選擇子時，Step 3 加入的部分。
  - **depends_on.py** 與 **locate.py**。

- 解析 prompt，它通常符合 **Prompt Examples** 中的某一個例子：
  - **Prompt 1**：
    - **Skill name** = 第 2 行（例如 `compare-builds`）。
    - **Skill description** = 第 3 行。
  - **Prompt 2**：
    - **Skill description** = 第 2 行。
    - **Skill name** = `example:` 之後第一行的斜線指令名稱（例如 `/compare-builds` 取為 `compare-builds`）。
    - 其餘的範例行視為推斷 workflow steps 用的對話脈絡，而非 gen-skill 的輸入。

- 其他形狀的 prompt 給出 skill 名稱與描述時，把它們顯示給使用者，並請使用者確認。
- 若無法從 prompt 解析出 skill 名稱或描述，向使用者索取。
- skill 描述用英文寫：prompt 用別的語言給出描述時，把它翻成英文，並請使用者確認。

- 下列項目不從 prompt 解析：
  - **Skill group**：若 prompt 或它上方的對話指明了群組，就提議那個群組。
    否則依該 skill 是什麼提議一個：通用且與專案無關的 skill 放 `common`；只在某一個專案裡才講得通的 skill 放該專案的群組。
    `{skillGroups.common}` 在 workspace 之外時，像在 Forge 裡那樣，改為提議一個根目錄在 workspace 裡的群組；只有使用者指名 `common` 時才用它：那時它的根目錄在另一個 repository 裡。
    絕不提議 `external`——那個根目錄保留給匯入的第三方 skill。
    請使用者確認這個群組，或說出另一個鍵。
    若該群組不是 `skillGroups` 的鍵，就停下來：請使用者把它加進 `config.shared.yaml`（每一台電腦都用）或 `config.local.yaml`（只有這一台），再執行 `{skillGroups.common}/scripts/gen_config.py`，由它從這兩份檔案產生 `config.yaml`。
  - **Workflow steps**：從 prompt 上方的對話脈絡推斷。

- 檢查是否已有同名 skill 存在於任一 `skillGroups` 根目錄下（`{skillGroups[<group>]}\skills\<skill-name>\`）。
  若已存在，警告使用者並詢問是否覆寫。

- 保留 canonical skill invocation，放進 run record 的 `prompts`。

- 以 **save_step.py** 取得 Run Number 並寫出 run record：`{python} {skillGroups.common}/scripts/save_step.py --skill gen-skill --new-run --prompt "<canonical skill invocation>" --model "<model>"`。
  以 **save_step.py** 更新 run record。


## Step 1 - Ask the choices of the new skill

- 詢問使用者新 skill 產出下列哪些，並接受 `both`、`md`、`steps` 或 `none`：
  - 位於 `{reportDir}\<skill-name>\` 之下的一份 **MD report**。
  - 位於它的 **Working Dir** 裡的 **step 檔**。
  每個 skill 都寫一份 **run record**，所以不必問。

- 若會產出 MD report，詢問它的檔名樣式（例如 `run-pr-{prId}-{yymmdd}`）。
  檔名樣式需要一個隨輸入而不同的值，就像 `{prId}` 那樣：一次執行若發現它的報告檔已經存在，會清掉檔案原有的內容，所以同一天兩次執行若沒有這樣的值，只會留下第二份報告。
  若檔名樣式沒有這樣的值，就說明這一點並再問一次；使用者確認時，就保留這個樣式。

- 詢問新 skill 使用哪一個 **Working Dir**，並接受 `temp`、`checkpoints` 或 `none`：
  - `temp` → **Temp Dir**，`temp\<skill-name>\{yymmdd}.{N}\`。
  - `checkpoints` → **Checkpoint Dir**，`checkpoints\<skill-name>\{yymmdd}.{N}\`。
  - `none` → 該 skill 不寫 working data：沒有 step 檔、沒有資料檔，也沒有暫存檔。
  一次執行絕不同時使用兩者，因此它的 step 檔、資料檔與暫存檔全都放進這裡選定的那一個。
  只有在該 skill 不產出 step 檔、也不寫資料檔與暫存檔時才接受 `none`；否則再問一次。

- 新 skill 產出 step 檔時，詢問停下的執行能否以 `run step N` 選擇子從它的某一個 step 接續，並接受 `yes` 或 `no`。
  預設為 `no`——如此每一次執行都是完整的一趟，Step 0 不必找出一個指令所接續的那次執行。
  沒有 step 檔時不要問：`run step N` 從 step 檔讀取先前 step 的輸出。

- 詢問這個新 skill 是否也要 **TW twins**，並接受 `yes` 或 `no`。
  預設為 `no`——多一份 twin，日後每一次修改要動的範圍就加倍，因為任一份改了某節，另一份必須在同一次執行中一起改。
  這一題和輸出一起在這裡問，因為答案也決定 `README.md` 的內容：有 twin 的 skill 會把它們列在要一起改的檔案中，並宣告它所依賴的 `chinese` skill。

- 以 **save_step.py** 更新 run record。


## Step 2 - Copy SKILL-tmp.md

- 把 **SKILL-tmp.md** 複製到 **new skill directory** 的 `SKILL.md`，從複本拿掉 MUST FOLLOW 指明的 STE 標記，並顯示目的路徑。

- 以 **save_step.py** 更新 run record。


## Step 3 - Build SKILL.md

- 依 [skill-writing.md]({skillGroups.common}/rules/skill-writing.md) 寫作：每個 step 都自足，程式能以 deterministic 方式完成的 step 執行 script，而 `SKILL.md` 中不放任何執行時用不到的內容——不放 Dataflow 與 Purpose，它們在 Step 5 寫進 `README.md`，也不放連到那份 `README.md` 的連結。

- 把複製後檔案中的每一個 **placeholder** 全部取代掉：
  - `{SKILL_NAME}` → Step 0 解析出的 skill 名稱。
  - `{SKILL_DESCRIPTION}` → Step 0 解析出的 skill 描述。
  - `{SKILL_GROUP}` → Step 0 選定的 **Skill group**。
    **Skill group** 是 `common` 時，`{skillGroups.{SKILL_GROUP}}` 與 `{skillGroups.common}` 指同一個目錄：兩者都寫成 `{skillGroups.common}`，並在取代它們的那一項 Step 0 中只寫一次。
  - `{NATURAL_LANGUAGE_PROMPT}` → 一個實際可用的自然語言範例 prompt。
  - `{REPORT_FILENAME}` → Step 1 得到的 MD report 檔名樣式。

- 依 Step 1 的回答編輯 TERMINOLOGY：
  - 保留 Working Dir 這個 term 與 Step 1 選定的那一種的 term，並移除另一種。
    選 `none` 時三個都移除，Step file 這個 term 也移除。
  - Step 1 說沒有 MD report 時移除 MD report 這個 term。
  - 移除新 skill 用不到的其他每一個 term，例如沒有其他 skill 讀它的輸出時的 Handoff file 這個 term。

- 編輯 DEDICATED TERMINOLOGY：在 `{TERM_1}` 與 `{TERM_2}` 那兩行的位置，為新 skill 的 step 用到、它自己領域的每一個名詞寫出定義，例如 prompt 指名的輸入，一個一行；該 skill 沒有自己的 term 時，移除這一節。

- 依 Step 1 的回答編輯 CONFIGURATION：
  - 在 `{TOOL_1_FILE}` 那一行的位置，為兩個以上的 step 用到的每一個工具寫一行，例如 script、reference 或另一個 skill，寫成 `- **<file name>** — <path>`，並在那些 step 中使用這個粗體檔名；沒有工具被兩個以上的 step 用到時，移除那一行。
    名稱是工具的檔名，例如 **DFD.md** 或 **save_step.py**；另一個 skill 的 `SKILL.md` 連同它的 skill 目錄命名，例如 **chinese/SKILL.md**。
    寫出一個以上的檔案或一個目錄的那一行，例如 Working Dir 那一行，保留它自己的名稱。
    glossary 裡代表一個 script 或一個資料檔的 term，名稱也用檔名，例如 **gate.py** 或 **review.html**。
    若檔名也會指新 skill 的另一個檔、名稱是一個 role 或 component 的名稱，或新 skill 的 rule doc 或 script 的訊息也用這個名稱，名稱就保留自己的寫法。
    skill 讀取的其他每一個檔案，以及只有一個 step 執行的每一個 script，都在那個 step 中寫出它的路徑。
    Step 0 的檢查清單仍寫出每一個 script 的路徑，因為它檢查那個檔案在不在。
    skill 寫出的東西都不放在這裡，prompt 指名的輸入也不放：那個輸入由 glossary 定義，由 Step 0 解析。
  - 只保留 Step 1 回答的那一行 Working Dir，即 Temp Dir 那一行或 Checkpoint Dir 那一行，並移除另一行；選 `none` 時兩行都移除。
  - 沒有別的 skill 讀它的輸出就移除 Handoff file 那一行；Step 1 說沒有 MD report 時，移除 MD report 那一行。

- 依 Step 1 的回答編輯 MUST FOLLOW：
  - 保留說明該 skill 沒有 `run step N` 選擇子的那一項，除非 Step 1 對 `run step N` 回答了 yes。
  - Step 1 說沒有 MD report 時移除 report-md-rules 那一行，並讓顯示路徑那一行只顯示 run record。
  - 在資料檔那一行寫出一次執行的每一份資料檔；該 skill 不寫資料檔時移除那一行。
  - 沒有 Working Dir → 移除「每份檔案只有一個寫入者」那一項和緊接在後、說明其原因的那一項——沒有 Working Dir，它們就什麼也規範不到。
  - 每個 skill 都保留 save_step.py 那一行與顯示路徑那一行，因為每個 skill 都寫 run record；run-data-rules 那一行只在有 Working Dir 的 skill 保留。
    選 `none` 時，也從 save_step.py 那一行刪掉「writes the step files」：該 skill 不寫 step file。
    save_step.py 那一行之後，不要加 save_step.md 已經寫了的條文，例如 `result: stopped`、`stopped_at` 或系統時鐘：`lint_skill.py` rule 14 會讓它 FAIL。

- Step 1 對 `run step N` 回答 yes 時，依 `{skillGroups.common}\skills\gen-skill\references\run-step-n.md` 所說，把它的各部分加進 TERMINOLOGY、MUST FOLLOW、Prompt Examples 與 Step 0。
  它們提供這個選擇子，並告訴 Step 0 一個指令如何接續上一次執行：少了它們，Step N 的第一次 save 沒有 `--prompt` 也沒有 `--model`，run record 也就不會記下這個指令。

- 在 CONFIGURATION 之後，把這個目錄稱為 Working Dir，絕不稱為 Temp Dir 或 Checkpoint Dir；其中的檔案寫成 Working Dir 中的 `step_3.yaml`，而不寫完整路徑。

- 編輯 Prompt Examples：
  - 在 Prompt 1 中，於斜線指令之後寫出 Step 0 解析的每一個輸入，一行一個，附上範例值。

- 編輯 Step 0 - Warmup：
  - 若該 skill 沒有任何 step 執行 script，移除 `{python}` 那一條。
  - 在 `config.yaml` 那一條中，只保留該 skill 實際需要的鍵（Step 1 說沒有 MD report 時就拿掉 `reportDir`）。
  - 移除 scripts／files 檢查區段，或以該 skill 的 script 取代 `{SCRIPT_PATH_1}`。
  - 把 `{INPUT_1}` / `{INPUT_2}` 換成該 skill 從其 prompt 解析的輸入。
    每一個輸入，都要說明它在每一種 Prompt 範例裡的位置，自然語言的 Prompt 2 也算在內。
  - MD report 檔名樣式中 `{yymmdd}` 以外的每一個值，例如 `{prId}`，各加一項從輸入找出它，並在 `step_0.yaml` 那一項中列出這個值，由那一項存它。
    只有新加的那一項說明這個值是什麼；其他每一處，例如 CONFIGURATION 的 MD report 那一行，都只用它的名稱。
  - 若 Step 1 說沒有 step 檔，移除 `step_0.yaml` 那一行；保留 Run Number 與 run record 那兩行。

- 用 Step 0 推斷出的 workflow steps 取代 `{STEP_N_TITLE}` placeholder 區段——以及其中的每一個 placeholder，包含名稱不是 `{STEP_N_*}` 的那些（例如 `{SCRIPT_1_ACTION_1}`、`{ROW_1}`、`{COLUMN_1}`）。
  依需要增加或刪除 step 區段：執行 script 的 step 從 template 的 Step 1 改起，需要判斷的 step 從它的 Step 2 改起。
  那些區段中的固定句子，只在對新 step 成立時才保留，不成立就改寫。
  選 `none` 時，從這些節的每一個指令刪掉 `--run {yymmdd}.{N}`：沒有 Working Dir，script 就沒有 run 目錄可寫。
  只有在該 skill 產出 step 檔時才保留一個 step 的 `Save step_N.yaml` 那一行，只有在該 step 為 MD report 加一節時才保留它的 `Save the MD report file` 那一行；step 的 script 自己寫 step 檔時，在那一行的位置寫明這件事。
  第一個保留 `Save the MD report file` 那一行的 step，依 report-md-rules.md 建立 MD report 與它的表頭；在那個 step 裡寫明這一點。
  保留每一行以 save_step.py 更新 run record 的句子。

- 不要留下任何 **placeholder**——收尾前先掃過檔案，找出每一個 **placeholder**，不論在不在反引號裡。
  把 template 留下的每一個都取代掉。
  只留下新 skill 的某個 step 刻意顯示、放在 inline-code span 或 fenced block 裡的 token，例如一個也從 template 寫出檔案的 skill 裡的 `{SKILL_NAME}`。

- 顯示產生出來的 SKILL.md 內容，並逐一列出掃描留下的 token 和它的行號。

- 以 **save_step.py** 更新 run record。


## Step 4 - Create the stubs

- 若 Step 3 寫出的任何 step 會執行 script，就在 **new skill directory** 的 `scripts\` 之下為它建立一個 **stub**。
- 若 Step 3 寫出的任何 step 需要參考檔，就在 **new skill directory** 的 `references\` 之下為它建立一個 **stub**。
- 顯示已建立的檔案清單。

- 以 **save_step.py** 更新 run record。


## Step 5 - Build README.md

- 把 **README-tmp.md** 複製到 **new skill directory** 的 `README.md`，從複本拿掉 MUST FOLLOW 指明的 STE 標記，並依 [skill-writing.md]({skillGroups.common}/rules/skill-writing.md)，以 Step 3 寫出的 `SKILL.md`、Step 4 建立的檔案與 Step 1 的回答填寫它。
  它提到的每一個 step，名稱都與該 step 在 `SKILL.md` 中的標題完全相同、連編號一起。

- 取代開頭部分的 placeholder：
  - `{SKILL_NAME}` → Step 0 解析出的 skill 名稱。
  - `{SKILL_DIR}` → **new skill directory**，相對於 workspace，使用正斜線。
  - `{COMMON_DIR}` → `{skillGroups.common}`，相對於 workspace，使用正斜線。
  - `{COMMON_PATH}` → 從 **new skill directory** 到 `{skillGroups.common}` 的相對路徑，使用正斜線——`common` 群組中的 skill 為 `../..`。
  - `{skillGroups.common}` 在 workspace 之外時，兩者都寫 `{skillGroups.common}` 本身，也就是名稱而不是它的值：從 workspace 到它外面某個目錄的相對路徑，只在這台電腦上成立。
  - `{MORE_PATH_ABBREVIATIONS}` → 圖中用到的其他每一個簡寫各一行，例如一次執行所處理的檔案或 Working Dir；沒有的話就什麼也不寫。

- 保留 header quote 中適用於新 skill 的行，移除其餘的行：
  - 一律保留：`DFD.md`、`md-style.md`、`skill-writing.md`、`save_step.md`、`SKILL-tmp.md` 與 `README-tmp.md`。
  - 有 Working Dir 時保留 `run-data-rules.md`，因為 `SKILL.md` 的 MUST FOLLOW 保留它那一行。
  - 寫 MD report 時保留 `report-md-rules.md` 與 `obsidian_link.py`。
  - Step 1 的回答要了 **TW twins** 時，保留 `chinese/SKILL.md`。
  - **new skill directory** 之外、任何 step 會遵守、讀取或執行的其他每一個共用檔案，各加一行，例如共用的 script 或另一個 skill——寫成和 template 中各行一樣的路徑連結。
    `config.yaml`、prompt 指名的輸入與 `.venv` 的 Python 不加行：它們的變更，不是 skill 必須跟著改的變更。

- 沒有 **TW twins** 時，從複本中刪掉每一處提到 twin 的地方：fenced block 的樹中的 twin 那幾行、md-style 那一行的 `--twin` 說明、fenced block 的樹中的 SKILL-tw 分支與它的 `check_parity.py` 那一行，以及其他每一處 `SKILL-tw.md` 或 `README-tw.md` 的名稱。

- 選 `none` 時，新 skill 不寫 step 檔：在 Overview 的 step 表與 Files Each Step Uses 的樹中，Step 0 把值交給某個 step 之處，把 template 的每一個 step 檔，例如 `step_0.yaml`，換成解析出的輸入，其他地方則刪掉 step 檔。

- **Overview**：把 `{WHAT_THE_SKILL_DOES_AND_WHEN_TO_USE_IT}` 換成一段短文：這個 skill 做什麼、何時用。
  step 表每個 step 一列，名稱與它的標題完全相同，寫出這個 step 做什麼，以及它讀與寫的資料的名稱，與 Files Each Step Uses 的樹所列的相同。
  列出 **new skill directory** 中各 step 用到的 script 與 reference，每個用一行說明它的用途；沒有就拿掉這個清單。

- **Dataflow**：重畫 template 的圖，讓它畫的是新的 skill，而不是 template 的範例，畫法依 [DFD.md]({skillGroups.common}/references/DFD.md)，每項資料的種類依 [data-types.md]({skillGroups.common}/references/data-types.md)：每個 step 都是一個圓角方框，名稱與它的標題完全相同；每個 step 讀取的每一份輸入與寫出的每一個 record——prompt、`config.yaml`、讀取的每一份文件、Working Dir 中的每一份資料檔，以及每個 step 自己的 step 檔與在 MD report 中的那一節。
  也要畫出 step 只檢查在不在的每一份輸入，例如 prompt 指名的檔案，前提是沒有它時 step 會停下或改走別條路；Step 0 檢查的 skill 自己的 script 與 reference 不算這種輸入。
  從 `step_0.yaml` 畫一個箭頭到每一個用到 Step 0 存在其中之值的 step，例如 Run Number。
  進到「把這種值寫進 record」的 step 的箭頭是藍色，例如把 canonical skill invocation 寫進 MD report 表頭的那個 step；進到其他 step 的是黑色。
  Step 1 說該 skill 不產出的東西一併拿掉，重新為 `linkStyle` 中的藍色箭頭編號，並讓圖下方的圖例與圖現在所畫的一致。
  沒有箭頭從後續 step 所寫的資料進入某個 step 時，刪掉 template 中說圖也畫出這種 step 的那一句。
  選 `none` 時沒有 `step_0.yaml`：畫一個旗形 `Parsed inputs`，從 Step 0 指向每一個用到 Step 0 所解析的值的 step。
  在圖例中，把講 Step 0 的 step 檔的那一段改寫成講解析出的輸入；沒有藍色箭頭時，刪掉 `linkStyle` 與圖例中講藍色箭頭的每一段，並寫一行說所有箭頭都是黑色。

- **Step Purposes**：每個 step 一項，第一行是它的標題，縮排的下一行是它的 Purpose——一句話說明這個 step 為何要獨立存在、把它折進相鄰的 step 裡 skill 會損失什麼，絕不是這個 step 做了什麼的摘要。

- **Files Each Step Uses**：在那句粗體句中回答「哪些 step 執行 script」那條規則一次，說明哪些 step 執行 script、哪些不執行，以及原因。
  接著在 fenced block 的樹中，於每個 step 底下列出它讀取、檢查、執行——並在它底下列出該 script 讀寫什麼——以及寫出的檔案。

- **When the Skill Is Changed**：在 fenced block 的樹中列出與 `SKILL.md` 一起改的檔案（`⇄`）以及它遵守的規則（`─▶`）：它的 script 與參考檔，以及各 step 對它們的說法；規則的那幾行與上面保留的 header quote 一致。
  在 `outputs already written` 底下，指出先前的執行留下、而修改 skill 之後可能停在舊形狀的東西；沒有的話，移除那一支。
  把 `{SKILL_REGRESSION_CHECK}` 換成一次能證明 skill 修改後仍然可用的執行，或移除那一行。

- **Tracked Dependencies**：在 fenced block 的樹中，依同樣的順序列出 header quote 宣告的每一個檔案。

- 不要留下任何 **placeholder**——收尾前先掃過檔案，找出每一個 **placeholder**，不論在不在反引號裡。
  把 template 留下的每一個都取代掉。
  只留下新 skill 刻意顯示、放在 inline-code span 或 fenced block 裡的 token，並在下面顯示路徑時，逐一列出它們和行號。

- 以 **depends_on.py** 記錄 header quote，它會在每一行之後寫入日期與指紋：
  - 範例：`{python} {skillGroups.common}/scripts/depends_on.py record "<new skill directory>/README.md"`，其中 **new skill directory** 用絕對路徑：這支 script 從目前的目錄讀相對路徑，而不是從 workspace 根目錄。
  - header quote 用到 `{skillGroups.common}` 時，加上 `--config "<workspace root>/config.yaml"`，同樣用絕對路徑，script 從它讀出這個值。
  - 有一行指不到任何檔案時，它以 `2` 結束：修正那個連結，再記錄一次。

- 以可點擊的 Markdown 連結顯示 `README.md` 的路徑。

- 以 **save_step.py** 更新 run record。


## Step 6 - Create the TW twins

- 若 Step 1 的回答是 `no`，說明沒有寫出任何 twin，然後直接做這個 step 的最後一項。

- 若是 `yes`，就先對 **new skill directory** 的 `SKILL.md`、再對它的 `README.md` 執行 **chinese/SKILL.md** 的 skill，把各自的路徑交給它——例如 `/chinese {skillGroups[<group>]}/skills/<skill-name>/SKILL.md`。
  每一次執行都在來源檔旁邊寫出 **TW twins** 中的一份，讓每一個 heading、inline-code span、link target 與 placeholder token 都保留英文——`README.md` 的 header quote 也在其中——並以它自己的 parity check 收尾，接著提議把 twin 與它的來源一起 commit，只在使用者答應時才 commit，而且可能在 keep-English list 中加入一個 term；對 `SKILL.md` 的那一次執行，還會在 twin 的 frontmatter 下方加上 pairing line。

- 不要在這裡翻譯任何一份檔案，也不要在過程中編輯所產生的 `SKILL.md` 或 `README.md`——`chinese` skill 視其來源檔為唯讀。

- 以可點擊的 Markdown 連結顯示 **TW twins** 的路徑。

- 以 **save_step.py** 更新 run record。


## Step 7 - Make sure an agent finds the new skill

- 在 workspace 根目錄以新 skill 的名稱執行 **locate.py**：agent 就是用它找到 workspace 的 skill。
  - 範例：`{python} {skillGroups.common}/scripts/locate.py check-stop-price`
  - 若它印的不是 `skill <Skill group> <path of the new SKILL.md>`，就顯示它的輸出，然後停下來：**new skill directory** 已經完整，但 agent 找不到它，例如另一個 skill 或 chore 同名。

- 顯示它印出的那一行。

- 讀新的 `SKILL.md` 與 `README.md` 的開頭，以及 Step 1 的回答要了 **TW twins** 時 twin 的開頭：標題與它下面第一個標題之間的行。
  它們都不可以有 `[[ASD-STE100_ISSUE9.pdf]]`、`[[ste-custom]]`，或說這個檔以 STE 寫成的 header note，例如 `> This file is in ASD-STE100` 或 `> 本檔案以 ASD-STE100`。
  - 某個檔有的話，刪掉那些行，顯示那個檔與刪掉的行，再讀一次它的開頭。

- 以 **save_step.py** 更新 run record，加上 `--last`，因為這是最後一個 step。

- 以可點擊的 Markdown 連結顯示 run record 的路徑作為結尾。
