---
name: check-skill
description: >-
  檢查被指名之 skill 的 SKILL.md 與 README.md：比對 SKILL 與 README 兩份 template、在該 skill 目錄下的每一份文字檔上比對 workspace 的 `config.yaml` 慣例、檢查它的 description 是否與其 workflow 實際所做的相符、它的行文是否使用自己定義的 term、它的指令、script 與 step 能否在 Windows、macOS、Linux 與任何 agent 上執行，以及它的 README.md 中的 Dataflow 是否畫出各個 step 實際讀寫的東西。prompt 以編號選取這六項 check（`1` 指整項 check，`1.3` 指單一條判準），否則由 picker 詢問。它逐項 check 回報，每個問題編號為 `<check>.<n>`，附上修正或以字母標示的選項，同時呈現在對話中與一個由本機 review server 提供的 review page 上，使用者在頁面上挑選 entry。它把 facts file、報告資料與該頁保留在 Working Dir，另有 run record 與 Skills Dashboard。它只為使用者挑選的 entry 編輯 checked skill，並把每一處變更同步到該 skill 的繁體中文 twin，再把它標為需要重新檢查。
---

本文件為 [SKILL.md](SKILL.md) 的繁體中文版。
任一份改了某節，另一份必須在同一次執行中一起改。

# TERMINOLOGY

- **Run Number** — 一次執行的編號 `{yymmdd}.{N}`。
- **Working Dir** — 一次執行所用的目錄，存放這次執行所有的 working data：它的 step 檔、資料檔與暫存檔。
- **Temp Dir** — 位於 workspace 根目錄 `temp\` 中的 Working Dir。
- **Checkpoint Dir** — 位於 workspace 根目錄 `checkpoints\` 中的 Working Dir。
- **Step file** — Working Dir 中的 `step_{N}.yaml`。
- **Run record** — 記下一次執行的 prompt、AI model、時間與結果的檔案。
- **MD report** — skill 寫進 workspace 的 report 目錄的 Markdown 報告，放在以該 skill 命名的資料夾中。

# DEDICATED TERMINOLOGY

- **`{yymmdd-hh}`** — 執行戳記：執行開始的日期與小時（例如 `260806-11`）。
- **checked skill** — 本次執行所檢視的 skill。
- **skill directory** — checked skill 自己的資料夾：它的 `SKILL.md` 與 `README.md`、它們的繁體中文 twin、它的 `scripts\`、它的 `references\`，以及它自己的 `config.yaml`。
- **check** — 六項可選檢視之一，在 **checking-criteria.md** 中帶編號：`1` `Template alignment`、`2` `Config conformance`、`3` `Description accuracy`、`4` `Terminology usage`、`5` `Cross-platform compatibility`、`6` `Dataflow`。
  一次執行套用其任意組合，並可以 `<check>.<n>` 編號把某一項縮到單一條判準。
- **checking-criteria.md** — 六項 check 所套用的判準：每一項 check 都遵循的規則，以及每一項各自的編號判準。
- **facts.yaml** — 掃描寫在本次執行 **Working Dir** 中的 YAML：每個 checked skill 一份 YAML 文件，只記事實、絕不記 verdict。
  它是每一項 check 的輸入：Step 3 給每項 check 它所讀的 fact group 或 fact。
- **lint.txt** — **lint_skill.py** 寫在本次執行 **Working Dir** 中的文字：每個 checked skill 的每條規則一行 `[PASS]`，或每個問題一行 `[FAIL]` 或 `[WARN]`，寫出檔案與行。
  它是檢查 1、2、4 與 5 的輸入：**checking-criteria.md** 說哪些 criteria 從它取得 finding。
- **fact group** — 某個 checked skill 之 facts-file 文件的一個頂層鍵：`template_shape`、`config_shape`、`dir_config_shape`、`leftovers`、`readme_shape`、`terminology`、`dataflow`。
- **region** — 某項事實被找到的 `SKILL.md` 區域：`frontmatter`、`prompt_examples` 或 `body`。
  來自 **skill directory** 其他位置的事實沒有 region，而 `readme_shape` 與 `dataflow` 事實屬於該 skill 的 `README.md`。
- **finding** — 一項釘在特定檔案與行號上的缺陷，並引述違規文字。
- **issue** — 違反契約的 finding：checked skill 沒有做到它的 template、它的 `config.yaml`、它自己的 description 或它自己的 glossary 所承諾的事，或是超出了必須接受它的那個 skill loader 的限制。
- **recommendation** — 照現況能運作、但偏離參考基準的 finding。
- **verdict** — 某一項 check 對某一個 checked skill 的結果：✅ 沒有 finding、⚠️ 只有 recommendation、❌ 至少一項 issue、➖ 不適用（對沒有 glossary 的 skill 所做的 check 4，以及對 `README.md` 中沒有 Dataflow 的 skill 所做的 check 6）。
- **entry** — 報告中帶編號的一個部分 `<check>.<n>`，承載一項 finding 以及解決它的變更；它要不是 **direct fix**，就是 **decision entry**。
  使用者在 **review.html** 上、或在對話中以編號指名 entry。
  它與判準編號形狀相同，但情境永遠不同：在 prompt 的 check 那一行上，`1.3` 是 check 1 的第 3 條判準；在回覆報告時，`1.3` 則是 check 1 的第 3 個 entry。
- **direct fix** — 只有一個明顯變更的 entry：先是它的 Problem，再是它的 Fix。
- **decision entry** — 由使用者決定如何解決的 entry：先是它的 Original 各行，再是它的 Problem，然後是以字母標示的各個選項。
- **option** — 解決某個 decision entry 的一種以字母標示的方式，`(a)`、`(b)` 依此類推，套用時與其 entry 一起指名（`1.3(a)`）。
- **checker defect** — `scan_skill.py` 或某項 check 自身指示中的誤報或盲點，而非 checked skill 的問題。
- **skills.md** — workspace 的 `dashboard\` 資料夾中那份不帶戳記的 `skills.md`：每個 skill group 一個 section，其中每個 checked skill 一列，每項 check 一格，格中是該 check 最新的 verdict 與計數，外加最後一次檢查它的日期（寫成 `yyyy-mm-dd`），以及它此後是否被編輯過。
  它是現況檢視，絕不是歷史紀錄。
- **needs check** — Step 6 在它編輯過的 skill 上所設的 dashboard 標記：那一列的各格描述的是該 skill 被編輯之前的樣子。
- **entries.json** — 以資料寫成的 Step 4 報告，位於 **Working Dir**，**make_review.py** 由它產生 **review.html**。
- **line reference** — **entries.json** 標示一行的寫法：`{{<file>:N}}`，**skill directory** 中某個檔案的第 N 行，路徑從該目錄算起，例如 `{{SKILL.md:44}}` 或 `{{scripts/scan_skill.py:120}}`。
  `N-M` 是一段範圍，`N,M` 是兩行以上。
- **review.html** — 以頁面呈現的報告，位於 **Working Dir**：每個 **checked skill** 一個分頁，每個 **entry** 一張卡片，下方是這些 entry 所引用的檔案，各自與它的繁體中文 twin 並排。
  點一下 **line reference**，就在那一行打開它的檔案。
- **choice** — 使用者在一個 entry 的卡片上設定的值：**direct fix** 是 `apply`，**decision entry** 是某個 **option** 的字母，或 `skip`，或 `?`——使用者對這個 entry 的疑問。
  沒有 choice 的 **direct fix** 預設為套用，它的卡片把 `apply` 標為預設。
  沒有 choice 的 **decision entry** 是待定的。
- **comment** — 使用者可以寫在一個 entry 的卡片上的文字，Step 6 套用那個 entry 之前會先讀它。
- **review-status.json** — 每個有 **choice** 或 **comment** 的 entry 的 choice 與 **comment**，位於 **Working Dir**。
- **make_review.py** — 檢查 **entries.json** 的 script：`build` 由它產生 **review.html**，`selections` 印出 **review-status.json** 的 choice。
- **review_server.js** — 本機的 server，服務 workspace 的每個 **review.html**，並寫 **review-status.json**；它需要 Node.js，而且執行結束後仍繼續運作。

# CONFIGURATION

- **AGENTS.md** — workspace 根目錄的 [AGENTS.md](AGENTS.md)。
- **checking-criteria.md** — [checking-criteria.md]({skillGroups.common}/skills/check-skill/references/checking-criteria.md)，位於 `{skillGroups.common}\skills\check-skill\references\` 之下。
- **scan_skill.py** — `{skillGroups.common}\skills\check-skill\scripts\scan_skill.py`。
- **lint_skill.py** — `{skillGroups.common}\skills\check-skill\scripts\lint_skill.py`。
- **update_dashboard.py** — `{skillGroups.common}\skills\check-skill\scripts\update_dashboard.py`。
- **SKILL-tmp.md** — `{skillGroups.common}\templates\SKILL-tmp.md`。
- **README-tmp.md** — `{skillGroups.common}\templates\README-tmp.md`。
- **DFD.md** — `{skillGroups.common}\references\DFD.md`。
- **data-types.md** — `{skillGroups.common}\references\data-types.md`。
- **depends_on.py** — `{skillGroups.common}\scripts\depends_on.py`，由 **scan_skill.py** 載入。
- **make_review.py** — `{skillGroups.common}\skills\check-skill\scripts\make_review.py`。
- **review_server.js** — `{skillGroups.common}\skills\check-skill\scripts\review_server.js`，位於 `http://127.0.0.1:8792/`。

- **Working Dir** — Checkpoint Dir，`checkpoints\check-skill\{yymmdd}.{N}\`，存放 **facts.yaml**、**lint.txt**、**entries.json**、**review.html** 與 **review-status.json**。
  **review-status.json** 必須保留到 Step 6，而 Step 6 可能在 Step 4 之後的另一個 session 才做。
- **facts.yaml** — **Working Dir** 中的 `facts.yaml`。
- **lint.txt** — **Working Dir** 中的 `lint.txt`。
- **entries.json** — **Working Dir** 中的 `entries.json`。
- **review.html** — **Working Dir** 中的 `review.html`。
- **review-status.json** — **Working Dir** 中的 `review-status.json`。

- **Run record** — `database\skill-runs\check-skill\{yymmdd}.{N}.yaml`，位於 workspace 根目錄之下。
- **save_step.py** — `{skillGroups.common}\scripts\save_step.py`。
- **skills.md** — `dashboard\skills.md`，位於 workspace 根目錄之下。
- **Checked skill** — 每個 **checked skill** 的 **skill directory**，`{skillGroups[<group>]}\skills\<skill-name>\`。

# MUST FOLLOW

- 逐一執行 workflow 的每個 step，並顯示每個 step 的編號。
- **在使用者指名 entry 之前只做檢查。**
  Step 0-5 絕不修改 checked skill——不編輯、不改名、不重新排版、不自動修正，連空白字元的更動都不行。
  Step 6 只為使用者選定的那些 **entries**——在 **review.html** 上或以編號——修改它，其餘一概不動，而且只在他們選定之後才動手。
  修正再明顯，也仍是一個交給使用者選擇的 entry，絕不在沒被要求時自行套用。
- **本 skill 不產出 MD report。**
  它在對話中與 **review.html** 上回報，而它保留的檔案是 **skills.md** 與每次執行的 **Run record**。
  **step file**、**facts.yaml**、**lint.txt**、**entries.json**、**review.html** 與 **review-status.json** 位於本次執行的 **Working Dir**。
  每一個都只有一個寫入者：**save_step.py** 寫每個 **step file**，Step 2 寫 **facts.yaml** 與 **lint.txt**，Step 4 寫 **entries.json** 與 **review.html**，**review-status.json** 則由不是 step 的 **review_server.js** 寫。
  它開啟的其他每個檔案——每個 checked **skill directory** 中的每一份文字檔、SKILL 與 README 兩份 template、checked skill 的 header quote 宣告的檔案、checked skill 遵循、位在它之外的 reference（step 交出工作的 skill 的 `SKILL.md` 也在其中）、其他每一個 skill 的 `SKILL.md`（為了它定義的名稱）、`DFD.md`、`data-types.md`、`config.yaml`、`AGENTS.md`——都只讀不寫，唯一的例外是 Step 6 為被指名的 entry 所編輯的檔案。
- **skills.md 只合併寫入，絕不由單次執行整份重寫。**
  其形狀歸 `update_dashboard.py` 所有：本次執行沒有檢查的 skill 保留原樣的那一列，本次執行沒有套用的 check 保留它那一格，並標上最後一次套用它的那次執行的日期。
  縮小到某些 criterion 的 check 絕不取代完整 check 的結果：那一格保留該結果，並把縮小的結果當成它的附註。
  絕不手動編輯 dashboard——不是由 script 寫出的列，就是下一次執行讀不懂的列。
- **save_step.py** 取得 Run Number 並寫出 run record，如 [save_step.md]({skillGroups.common}/scripts/save_step.md) 所說。
- **Step 0 寫出 run record 之後，若某個 step 讓這次執行停下，那個 step 先執行 save_step.py，加上 `--stopped` 與原因。**
  沒有 step file 的 skill，save_step.py 只更新 run record。
- 一次執行的 Working Dir，遵守 [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md)。
- **在 skill 結束前，顯示 skills.md 與 run record 的路徑**——只顯示路徑，絕不顯示其內容，並呈現為可點擊的 Markdown 連結，絕不用 inline code 或純文字。
  - 用 `{python} {skillGroups.common}/scripts/obsidian_link.py dashboard/skills.md --md` 印出的 Markdown 連結連到 dashboard，因為 workspace 的根目錄是一個 Obsidian vault，這個連結會在 Obsidian 中開啟它，並顯示 script 寫出的任何警告；如果 script 以 1 結束，停下來，告訴使用者照 `common` skill group 的 forge-setup.md 的 step 8，把 workspace 的根目錄做成 Obsidian vault。
  - run record 則用從 workspace 起算、以正斜線分隔的目標連結（例如 `[{yymmdd}.{N}.yaml](database/skill-runs/check-skill/{yymmdd}.{N}.yaml)`）。
  - 每次執行都要這麼做，包含因為沒有 skill 可解析或沒有選取任何 check 而提前停下的執行——並在那時說明 dashboard 沒有被更新。
- **報告所引用的每一個檔案與行號都必須是可點擊的連結。**
  報告是在對話中閱讀的，而 checked skill 通常位於本 workspace 之外，因此只有絕對路徑的目標才能指向它。
  - 格式：`[<file>:<n>](<absolute-path>:<n>)`——例如 `[SKILL-tw.md:48](C:/Users/.../skill-groups/dedi-boot-times/skills/report-boot-times-html/SKILL-tw.md:48)`。
  - `<absolute-path>` 是該 finding 所在的檔案——checked skill 自己的 `SKILL.md` 或 `README.md`，或它們的 twin（Step 4 先引 twin），或該 finding 所指名的 script、reference 或 config 檔——透過 `skillGroups` 解析，全程以**正斜線**書寫。
    一個反斜線就會悄悄讓連結失效。
    路徑中含有空白時，以 `<…>` 包住目標。
  - 適用於每一行 Problem 與 Original，以及行文中引用的每一行。
    範圍以 `<file>:<n>-<m>` 作為文字，而目標指向 `<n>`，因為目標只能定址單一行。
  - 絕不把行號寫成純文字或 inline code，也絕不用一個連結涵蓋兩個不連續的行——各自分別引用。
  - **entries.json** 則以 **line reference** 標示每一行，由 **make_review.py** 轉成 **review.html** 上的連結。

# Prompt Examples


## Prompt 1

```
/check-skill
report-boot-times-html
```

## Prompt 2

```
/check-skill
report-pipeline, triage-test-case
1, 2, 3, 4
```

## Prompt 3

```
/check-skill
report-pipeline
1.3, 4
```


# Workflow

## Step 0 - Warmup

- 找出 `{python}`，也就是 workspace 根目錄的 `.venv` 裡的 Python。
  macOS 與 Linux 上它是 `.venv/bin/python`，Windows 上是 `.venv\Scripts\python.exe`。
  後面 step 的每個 script 都以 `{python}` 執行：掃描 script 會 import `PyYAML`。
  每個指令都在新的 shell 裡執行，新的 shell 不會沿用另一個指令啟動的 `.venv`。
  workspace 沒有 `.venv` 時，停下來。
  請使用者照 `common` skill group 的 forge-setup.md 第 3 步建立它。

- 讀取 [config.yaml](config.yaml)，也就是 workspace 根目錄的設定檔，並找出這些值：
  - **`skillGroups`**：從群組名稱到其 skills 根目錄的對應表。
    本 skill 能檢查的每個 skill 都在 `{skillGroups[<group>]}\skills\<skill-name>\SKILL.md`，本 skill 的目錄是 `{skillGroups.common}\skills\check-skill\`。
  - **`reportDir`** 與 **`llmWikiDir`**：MD report 的根目錄與 LLM wiki 的根目錄。
    它們是 config-conformance check 用來比對的值，因此能分辨出正確解析它們的 skill 與寫死 report 或 wiki 路徑的 skill。
  - 把本 `SKILL.md` 中的每一個 `{python}` 與 `{skillGroups.common}`，換成你找到的值。
    指令中與每一個連結目標中也要這樣做。
  - 如果 `config.yaml` 不存在，或缺少必要的鍵，就停止，並請使用者提供。

- 本 skill 不呼叫任何 Azure DevOps API，也不需要 `ADO_PAT`——它只讀取本機檔案。
  絕不索取憑證。

- 執行 workflow 之前，確認下列 script 與檔案都在。
  - `{skillGroups.common}\skills\check-skill\scripts\scan_skill.py`
  - `{skillGroups.common}\skills\check-skill\scripts\lint_skill.py`
  - `{skillGroups.common}\skills\check-skill\scripts\update_dashboard.py`
  - `{skillGroups.common}\skills\check-skill\scripts\make_review.py`
  - `{skillGroups.common}\skills\check-skill\scripts\review_server.js`
  - `{skillGroups.common}\skills\check-skill\references\checking-criteria.md`
  - `{skillGroups.common}\references\DFD.md`
  - `{skillGroups.common}\references\data-types.md`
  - `{skillGroups.common}\scripts\depends_on.py`

- 確認 SKILL-tmp.md 與 README-tmp.md 存在於 `{skillGroups.common}\templates\SKILL-tmp.md` 與 `{skillGroups.common}\templates\README-tmp.md`。
  它們是 alignment check 用來比對 skill 之 `SKILL.md` 與 `README.md` 的參考基準，因此若缺少任何一份就停止並告知使用者，而不是拿記憶中的形狀來比對。

- prompt 符合 **Prompt Examples** 中的某一個例子。
  解析它，並找出這些項目：
  - **Skill names**（必要）：一個或多個 skill 名稱，以逗號或空白分隔（例如 `report-pipeline, triage-test-case`）。
    逐一比對 `skillGroups` 根目錄解析；回報任何對不到 skill 的名稱並將其捨棄。
    本 skill 絕不提供 skill 清單供人挑選——一個裝著 workspace 內每個 skill 的清單，回答起來比直接打字還慢——因此當 prompt 未指名任何 skill 時，請要求使用者輸入 skill 名稱並等待回答。
  - **Check numbers**（選用）：skill 名稱之後的那一行，以逗號或空白分隔（例如 `1, 2, 3, 4`）。
    `1` 選取整項 check；`1.3` 只選取該 check 的第三條判準，其餘各條不列入本次執行。
    回報並捨棄超出 1-6 的編號，以及 **checking-criteria.md** 未定義的判準編號。
    當這一行不存在時，保留選取未決——由 Step 1 向使用者詢問。

- 如果缺少必要的輸入，請使用者提供。

- 在此**只讀一次**時鐘，並在整次執行中沿用該 `{yymmdd-hh}` 戳記。

- 以 **save_step.py** 取得 Run Number 並寫出 run record：`{python} {skillGroups.common}/scripts/save_step.py --skill check-skill --new-run --prompt "<canonical skill invocation>" --model "<model>"`。

- 顯示解析後的 `reportDir` 與 `llmWikiDir`、解析出的 skill 名稱與 check 編號、`{yymmdd-hh}` 戳記，以及 **Run Number**。

- 以 **save_step.py** 更新 run record。


## Step 1 - Resolve Skills and Select Checks

- 取 Step 0 解析出的 skill 名稱，確認每個都能解析到某個 `skillGroups` 根目錄下的 `<root>\skills\<skill-name>\SKILL.md`，並記錄其群組與其**絕對** `SKILL.md` 路徑——報告中的每一條行號連結，以及該 skill 在 **skills.md** 上的那一列，都由它組成。
  捨棄並回報任何無法解析的名稱。
  若沒有任何名稱可解析，停止並要求使用者指名一個 skill——絕不退回去檢查所有 skill。

- **以 Step 0 解析出的 check 編號作為要套用的 check。**
  `1` 把整項 check 納入範圍；`1.3` 只把那一條判準納入範圍，把 check 1 的其餘各條排除在本次執行之外；下方各 step 依此判定，報告也要明講。

- **只有當 Step 0 沒有解析到任何 check 編號時，才呈現 check picker**：問使用者一題多選題，讓使用者選擇要套用哪些 check。
  絕不沿用前一次執行的選擇：
  - 一個問題，`header: checks`，`question: Select the checks to apply`，`multiSelect: true`。
  - 六個選項，全部標為 recommended：
    - `1 Template alignment` — 該 skill 的 `SKILL.md` 與 `README.md` 是否遵循 `SKILL-tmp.md` 與 `README-tmp.md`？
    - `2 Config conformance` — 該 skill 是否遵循 workspace 的 `config.yaml`，而且從不叫 agent 改 `gen_config.py` 產生的那一份？
    - `3 Description accuracy` — 該 skill 的 `description` 是否與其 workflow 實際所做與所產出的相符？
    - `4 Terminology usage` — 每一節是否都使用該 skill 自己定義的 term，而不是重述或換句話說？
    - `5 Cross-platform compatibility` — 該 skill 要執行的指令與它的 script，是否在 Windows、macOS 與 Linux 上都能運作，或說明它假定的平台；它的 step 是否寫動作，而不是只有某個 agent 才有的工具，也不因為某個 agent 會自己做就省略動作？
    - `6 Dataflow` — 該 skill 之 `README.md` 中的 Dataflow 是否依 DFD.md，畫出它的各個 step 實際讀寫的東西？
  - 若使用者什麼都沒選，停止並說明沒有選取任何 check。

- 顯示解析後的選擇：
  - **Summary line**：有多少 skill 成功解析，以及選了哪些 check。
  - **Skills table**，欄位為 **Skill**、**Group**、**Path**。
  - **Notes**：每一個被捨棄的名稱；明確指名每一項**未**被選取的 check，因為沒跑過的 check 不等於一張健康證明；被縮小的 check 中所排除的每一條判準，同理也要指名。

- 以 **save_step.py** 更新 run record。


## Step 2 - Scan the Checked Skills

- 針對整批選擇執行一次 `scan_skill.py` script，把每個 **checked skill** 都傳進去。
  - `--skill`：一個 **checked skill** 的名稱；每個 skill 重複一次此旗標。
  - `--run-number`：Step 0 取得的 **Run Number**。
    script 把 **facts.yaml** 寫在該次執行的 **Working Dir**，位於 `config.yaml` 所給的 workspace 根目錄之下。
  - `--template`：Step 0 已確認的 SKILL-tmp.md 路徑。
    script 會從中讀出必要的標題，因此參考基準絕不是寫死在程式碼裡、記憶中的形狀。
  - `--readme-template`：Step 0 已確認的 README-tmp.md 路徑，以同樣的方式讀出 `README.md` 的標題。
  - `--depends-on`：`{skillGroups.common}\scripts\depends_on.py`，script 載入它，以 `depends_on.py check` 讀取的方式讀取每一份 `README.md` 的 header quote。
  - 範例：`{python} {skillGroups.common}/skills/check-skill/scripts/scan_skill.py --skill report-pipeline --skill triage-test-case --run-number {yymmdd}.{N} --template "{skillGroups.common}/templates/SKILL-tmp.md" --readme-template "{skillGroups.common}/templates/README-tmp.md" --depends-on "{skillGroups.common}/scripts/depends_on.py"`
  - script 把相對路徑視為從 workspace 根目錄起算，絕不從目前目錄起算，並把 `\` 與 `/` 同樣當作分隔字元。

- 該 script **只蒐集事實、絕不下判定**——它記錄每個檔案含有什麼，把每一項判斷留給各項 check：
  1. 在 `skillGroups` 根目錄下解析每個 skill 並讀取其 `SKILL.md`。
  2. 記錄 **template-shape** 事實：YAML frontmatter 是否可解析且帶有 `name` / `description`、`name` 是否等於目錄名稱、`name` 與 `description` 的字元數（`name_chars`、`description_chars`）以及 `name` 是否只含小寫字母、數字與連字號（`name_charset_ok`）、SKILL-tmp.md 自身所定義的頂層標題（`required_headings`，從 `--template` 檔案讀取，因此 template 一改參考基準就跟著改）、該 skill 具備其中哪些、缺少哪些（`missing_headings`）、既有的那些是否維持 template 的相對順序、找到的 `## Step N` 標題、是否從 0 開始連續、Step 0 是否命名為 `Warmup`、每一處指向後方的 step 參照——緊接在粗體名稱或 code span 之後的 `Step N`，若檔案也在別處把該名稱寫在一個 `Step N` 與斜體標題之前，例如 `**compile SOP** Step 2 *Draft*`，就是那份文件的 step，另列一份清單（`other_document_steps`）——以及 **Working Dir** 事實（`working_dir`）：`# CONFIGURATION` 中每一行 Working Dir、Temp Dir 或 Checkpoint Dir，連同其路徑所示的種類與縮排在它底下的行（`configuration_lines`、`kinds`、`continuation`），以及 body 在它之後的每一處 `Temp Dir` 或 `Checkpoint Dir` 名稱與每一個 `temp\` 或 `checkpoints\` 路徑（`names_after_configuration`、`paths_after_configuration`）、`# MUST FOLLOW` 或 `# CONFIGURATION` 在反引號裡給出的每個檔名，連同段落中寫出它的 step（`named_data_files`）、每個 step 寫出 save_step.py 的每一行，連同它是否給了 `--last` 或 `--stopped`（`step_saves`），以及文字中寫出 `Step N` 的每一支 skill 的 script，連同每一行這樣的文字與在段落中寫出這支 script、或寫出代表它的 glossary 粗體 term 的 step（`script_step_references`）。
  3. 記錄該 `SKILL.md` 的 **config-shape** 事實：每一個字面上的 `wiki\` / `wiki/` 與 `report\` / `report/` 路徑、每一個 `{reportDir}` / `{llmWikiDir}` / `{vaultName}` / `{skillGroups...}` placeholder 及 Step 0 是否解析它、每一個機器專屬的絕對路徑——磁碟代號、home 或 volume 目錄，例如 `/Users/<name>` 或 `/home/<name>`、以 `~/` 開頭的路徑，或是爬進這種目錄的 `../` 路徑——、每一個 UNC 分享路徑、每一個直接寫死而非透過 `skillGroups` 的 `skill-groups\...` 路徑，以及另列一份清單（`literal_group_links`）的、每一個把 skill group 根目錄寫死的 Markdown 連結，以及再另列一份清單（`twin_literal_group_links`）的、skill directory 下每個 `-tw.md` twin 的這種連結，附它所在的檔與它是不是 pairing line。
  4. 記錄 **dir-config-shape** 事實：對 **skill directory 下的每一份其他文字檔**——各個 script、各份 reference、繁體中文 twin、它自己的 `config.yaml`——蒐集同樣那組寫死路徑的事實，每一筆帶有所在檔案、該檔案的 `kind`（`script`、`reference`、`template`、`twin`、`skill config`、`doc`、`other`）、行號、該行是否為註解或 Python docstring（`commented`），以及該 skill 是否有自己的 `config.yaml`，在它的根目錄或它的 `assets\` 裡（`has_own_config`）。
     它也會列出被略過的檔案與原因——二進位檔、超過掃描大小上限者，或它不進入的目錄（`__pycache__`、`.git`、`.venv`、`node_modules`、`temp`）——讓沒人檢查過的檔案永遠不會被誤認為乾淨的檔案。
  5. 記錄 **leftovers**：任何 `{PLACEHOLDER}` token、任何已停用寫法的 placeholder（另列於 `old_placeholder_tokens`）、任何在磁碟上解析不到的 `skill-groups` 或 `{skillGroups.…}` 連結（後者先以 workspace 的 `config.yaml` 給的值取代名稱）、SKILL.md 指名、卻既不是該 skill 的 script（在它的 `scripts\` 底下，或直接在它的 **skill directory** 裡）也不在 skill group 或另一個 skill 的 `scripts\` 裡、名稱也不以 `__` 開頭（例如 `__init__.py`）的任何 `*.py`、SKILL.md 從未指名、又不是 test script（`test_*.py`）的任何該 skill 的 script，以及該 skill 仍是 stub、內容說它還沒寫的任何 script。
  6. 為每一項事實標上它所在的 region、它是否位於 inline code 區段之內（`backticked`）或 fenced 區塊之內（`fenced`），以及它所在的整行原文（`line_text`）——字面路徑在 `frontmatter` 與 `prompt_examples` 中是預期之內的、只有在 `body` 中才可疑，被反引號包住或被 fence 包住的 token 是正在被*展示*而非被遺留，而那一行原文就是 finding 要引述的內容。
     來自 `SKILL.md` 以外的事實，則以所在檔案與 `commented` 旗標取代 region。
     以同一份檔案中的同一個 token 出現在兩行為例，看這些欄位各自定了什麼：

     ```
     - `{SKILL_NAME}` -> the skill name parsed in Step 0.
       backticked: true  -> the step is describing the token. Not a leftover.

     - Replace {SKILL_NAME} with the parsed name.
       backticked: false -> the token really was left behind. A finding, which
                            quotes this whole line from line_text.
     ```
  7. 記錄 **terminology** 事實：該 skill 是否有 glossary 區段（任何名稱含 `TERMINOLOGY` 的 `#` 標題）、它定義的每個 term、glossary 之外每一行使用該 term 之處（照原樣、用複數形、字首換成另一種大小寫，或在標題中寫成每個字大寫開頭都算）、每一行改以其大小寫或形態變體出現之處、每一行直接使用其定義開頭那個檔名之處、每一個定義在 `CONFIGURATION` 標題下而非 glossary 中的 term，連同 glossary、`CONFIGURATION` 與 frontmatter 之外每一行直接使用其定義開頭那個路徑或檔名之處（`terms_defined_in_configuration`）、`# TERMINOLOGY` 的每個 term 連同 SKILL-tmp.md 給它的定義，如果 template 有給（`shared_terms`），以及檔案用了、卻沒有任何一行 `- **Name** —` 定義它的每一個名稱——兩個以上大寫開頭的字組成的名稱，或 SKILL-tmp.md 給每個 skill 定義的 term——連同用到它的每一行（`undefined_names`）。
     每一處使用都帶有第 6 項的 `backticked`、`fenced` 與 `line_text`；標籤加了反引號的 term 只在 inline code 或 fenced 區塊中比對；其他 term 的字以另一種大小寫出現在 code 裡時，是 code identifier，絕不算變體；引號裡每個字大寫開頭的 term 也不算，那是另一份文件的標題。
     沒有 glossary 的 skill 會得到 `has_glossary: false`，而其 `CONFIGURATION` 中的定義仍會被記錄。
     它也記錄 glossary 或 `CONFIGURATION` 裡、`skillGroups` 根目錄下另一個 skill 也定義的每一個名稱（不分大小寫），連同那個 skill、它的行號、它的定義，以及兩者的字是否相同（`cross_skill_terms`）；SKILL-tmp.md 定義的名稱、`CONFIGURATION` 裡只給路徑或連結的行，以及是檔名的名稱都不收。
  8. 記錄該 skill 之 `README.md` 的 **readme-shape** 事實：它是否有 `README.md`（`has_readme`），以及它與 `SKILL.md` 是否有繁體中文 twin；它的標題，以及 README-tmp.md 定義的 `#` 與 `##` 標題（`required_headings`，從 `--readme-template` 檔案讀出）中缺少哪些（`missing_headings`）、現有的是否保持 template 的順序；它的 header quote 宣告的每一項依賴，以及 `depends_on.py check` 給它的狀態——`UNCHANGED`、`CHANGED`、`NO_RECORD`、`NOTHING_CITED` 或 `MISSING`——以及 skill 其他每個 Markdown 檔的 header quote 的同樣資訊（`other_header_quotes`）；`SKILL.md` 連到、header quote 卻沒宣告的每一個 skill 外的檔，若有已宣告的檔提到它，附上那個檔（`unlisted_links`）；對照 Workflow，它的 `# Overview` 之表漏掉或名稱不符的每一個 step，以及表是否保持 step 的順序，連同 Overview 的清單指名而不在磁碟上的每個檔，以及清單漏掉的 `scripts/`、`references/` 與 `assets/` 的每個檔（`overview`）；它的 Step Purposes 漏掉、名稱不符或沒給 Purpose 的每一個 step，它的 Files Each Step Uses 之樹漏掉或名稱不符的每一個 step，連同樹上每個 step 自己執行的程式（`runs`），以及那一節回答「哪些 step 執行 script」那條規則的粗體句（`scripted_rule`）；其中的每一個 `{PLACEHOLDER}` token 與每一個已停用寫法的 placeholder（另列於 `old_placeholder_tokens`）；以及 `SKILL.md` 中放著應屬於 `README.md` 之內容——`# Dataflow` 或 `# Steps at a Glance` 標題、`- **Purpose**:` 行、介紹 Purpose 的那一段、回答「哪些 step 執行 script」那條規則的粗體句——或連到它的每一行。
  9. 記錄該 skill 之 `README.md` 中 `## Dataflow` 的 **dataflow** 事實，每一個行號都是那份檔案的行：它是否有 Dataflow（`has_dataflow`），以及其中有幾張 mermaid 圖；第一張圖中的每個節點及其所用的形狀、每一支箭頭及其是否為虛線、雙頭或藍色，以及圖後跟著幾行圖例；對照 Workflow，圖上漏掉或名稱不符的每一個 step；還有每一個被較後 step 覆寫的 record、每一個由好幾個 step 依序編輯的 record、每一份沒有任何東西提供的資料、每一支連接兩份資料的實線箭頭、每一次對較後 step 所寫之物的讀取，每一個在第一個寫入者之前的 step 讀到它原本樣子的 record，以及 Step 0 之後每一個在自己那一節用到本次執行的 Run Number（在 save_step.py 的存檔之外寫成 `{yymmdd}.{N}` 或 `--run`）、卻沒有任何實線箭頭從 Step 0 所寫的資料連到它的 step，連同 `SKILL.md` 中的那幾行（`run_number_reads_not_drawn`）。
  10. 記錄 **command** 的 fact：`SKILL.md` 或該 skill 的 Markdown reference 裡，每一個指令參數用單引號包住、裡面又有雙引號的地方，例如 `--json confirmed='["a", "b"]'`，附上它的檔案、行號，以及是否在 fence 內（`commands.quoted_arguments`）。
  11. 把 facts.yaml 寫在 `--run-number` 那次執行的 **Working Dir**——每個 skill 一份 YAML 文件——並將其絕對路徑與每個 skill 一列摘要印到 **stdout**。

- 讀取 **Working Dir** 中的 **facts.yaml**，路徑就是 script 印出的那一個。
  每一項事實都帶有行號，因此針對它回報 finding 時要引述那一行。

- 對整個選擇執行一次 **lint_skill.py**，給它每個 **checked skill** 的名稱，把它印出的內容存成 **lint.txt**。
  - 例如：`{python} {skillGroups.common}/skills/check-skill/scripts/lint_skill.py report-pipeline triage-test-case > "checkpoints/check-skill/{yymmdd}.{N}/lint.txt"`
  - 它找到 `[FAIL]` 時 exit `1`：那是關於 **checked skill** 的 finding，不是這次執行失敗，所以繼續。
  - 它只對程式能判定的規則給出 verdict，每一行 `[FAIL]` 或 `[WARN]` 都寫出規則、檔案與行。

- 每個 skill 顯示一行：其群組、行數與 step 數量、缺少的標題、它是否有 `README.md` 以及其中缺少的標題，以及其 **skill directory** 中被掃描讀取與略過的檔案數量——並連同原因指名每一份被略過的檔案，因為沒被讀過的檔案並不算合規。

- 以 **save_step.py** 更新 run record。


## Step 3 - Apply the Selected Checks

- 依編號升冪走過 Step 1 納入範圍的每一項 check。
  每一項都是：讀它的輸入、判定、記錄，然後換下一項。
  未被選取的 check 要明講，並且不為它產生任何判定。

- **Inputs**，逐項 check。
  此處指名的每一個 fact group 與 fact 都來自 Step 2 寫在 **Working Dir** 的 **facts.yaml**：

  | # | Check | Input |
  |---|-------|-------|
  | 1 | Template alignment | 位於 `{skillGroups.common}\templates\SKILL-tmp.md` 與 `{skillGroups.common}\templates\README-tmp.md` 的兩份 template，外加 `template_shape`、`readme_shape`、`terminology` 與 `leftovers` fact group，以及供準則 1.8 使用的、照 template 寫檔的 skill 在 step 裡給的殘留 placeholder 規則，以及供準則 1.4、1.15、1.18、1.20、1.21、1.24 與 1.25 使用的、每個 **checked skill** 的**整份** `SKILL.md`，與供準則 1.15、1.18、1.20 與 1.21 使用的、每個 step 執行的每一支 script，以及供準則 1.4 與 1.21 使用的、step 或 `# MUST FOLLOW` 要 agent 遵循的每一份 reference |
  | 2 | Config conformance | workspace 的 [config.yaml](config.yaml)，外加 `config_shape` 與 `dir_config_shape` fact group、checked skill 自己的 `config.yaml`（如果有），以及判準 2.9 要讀的每個 **checked skill** 的**整份** `SKILL.md`，與它的 **skill directory** 裡 step 要 agent 遵循的每一份 reference |
  | 3 | Description accuracy | 每個 **checked skill** 的**整份** `SKILL.md`——它的 `description` 欄位、它的 `# MUST FOLLOW` 契約，以及每一個 step 區段——step 把 description 的某項主張交給它去做的每一個 reference 或 script，以及 `template_shape.frontmatter.description_chars` |
  | 4 | Terminology usage | `terminology` fact group、每個 **checked skill** 的**整份** `SKILL.md`——供準則 4.4、4.6 與 4.7 使用，因為重述的定義、glossary 重述的規則、同一個東西的另一個名稱、不含這個 term 的表格標頭或章節名稱，以及含小寫字的粗體名稱，都不在任何 fact 裡——以及 step 要 agent 遵循的每一份 reference，不論在它的 **skill directory** 裡或外、`# MUST FOLLOW` 的 Obey 行寫出名稱的每一個檔，與 step 交出工作的每個 skill 的 `SKILL.md`，供準則 4.4 使用。facts 顯示 `has_glossary: false` 的 skill 不在範圍內——它的 verdict 是 ➖ `no glossary — not applicable`，且不產生任何 finding，而不是替它捏造它從未主張過的 term；它缺少 glossary 是否為 issue，由準則 1.2 判斷 |
  | 5 | Cross-platform compatibility | 每個 **checked skill** 的**整份** `SKILL.md`、它的 **skill directory** 裡給 agent 一個指令去執行的每一份 reference，以及某個 step 執行的每一支 script：它 `scripts\` 底下的每一支、直接放在它的 **skill directory** 裡的每一支，以及 skill group 的 `scripts\` 裡、可由幾個 skill 共用的每一支——某個 step 要 agent 執行的指令、step 寫到的每個工具、每支 script 的子行程與平台專屬呼叫，以及它讀寫的路徑——還有供準則 5.6 與 5.7 使用的 workspace [AGENTS.md](AGENTS.md)，供準則 5.7 使用的 `template_shape.working_dir` 與每個 **checked skill** 的 `README.md` 的「When the Skill Is Changed」一節，以及供準則 5.9 使用的 `commands.quoted_arguments` |
  | 6 | Dataflow | `dataflow` fact group、[DFD.md]({skillGroups.common}/references/DFD.md)、[data-types.md]({skillGroups.common}/references/data-types.md)，以及每個 **checked skill** 的**整份** `SKILL.md` 與 `README.md`——每一個 step 區段，用來比對它讀寫的東西與 `README.md` 中 Dataflow 所畫的——以及供準則 6.5 使用、寫出某個 step 所用資料的每一支 script。facts 顯示 `has_dataflow: false` 的 skill 不在範圍內——它的 verdict 是 ➖ `no Dataflow — not applicable`；它缺少 `README.md` 或 Dataflow 是否為 issue，由準則 1.2 判斷 |

- 檢查 1、2、4 與 5 也要讀 **lint.txt**：**checking-criteria.md** 說某條 criterion 由 `lint_skill.py` 判定時，從它的那一行取得 finding，並引述它指名的檔案的那一行。

- 依 **checking-criteria.md** 判定每個 **checked skill**——先讀它的 `Rules that apply to every check` 一節，再讀當前所套用之 check 的那一節，且只限於 Step 1 納入範圍的那幾條判準。
  判定前兩節都要讀過；絕不憑記憶中的判準辦事。

- **為報告記錄每一項 finding**，逐項 check、逐個 skill：它的嚴重度——**issue** 或 **recommendation**——它違反的判準（`<check>.<criterion>`）、它的檔案與行號、取自 `line_text` 的整行違規原文、它為何違反契約或偏離基準，以及如何解決它。
  - 只有一個明顯變更的 finding 成為 **direct fix**；記錄那個變更，若是用字上的變更，連同替換文字一起記錄。
  - 有不只一種合理解決方式的 finding——通常是兩處彼此矛盾，必須由使用者說明哪一處為準——成為 **decision entry**；記錄它牽涉的每一行，以及每一個 **option**，連同該 option 會變更的行與檔案，以及它的代價。
  - check 3 的 finding 記錄 **checking-criteria.md** 的 check 3 一節要它引述的內容。

- **也要記錄每一項 check 查過而乾淨的部分**，供報告的 notes 使用——每一項都留下紀錄，而不是悄悄放過：
  - Check 1 — 通過的判準，以及每一個被該 check 判定為正當省略的 template 區段。
  - Check 2 — 通過的判準；每一個被判定為刻意為之的字面路徑，連同其 region——若來自 `SKILL.md` 以外則連同其檔案與類別——一併指名，讓刻意的字面路徑不會被誤認為未經審視的；以及掃描所略過的每一份檔案，因為沒被讀過的檔案並不算合規。
  - Check 3 — 通過的判準，以及每一項被記為 `unknown` 的主張，因為 workflow 既無法確認也無法否定的主張並不算通過。
  - Check 4 — 檢視了多少個 term、其中有多少被使用，以及每一個因為沒有 glossary 而被略過的 skill，明確指名，因為被略過的 skill 並不等於一致的 skill。
  - Check 5 — 通過的判準、每一個被判定為只是展示而非執行的指令，以及該 skill 所聲明的每一個平台，**checking-criteria.md** 的 check 5 一節不把它算成缺陷。
  - Check 6 — 通過的判準、比對了多少個 step、多少份資料與多少支箭頭，以及每一個因為沒有 Dataflow 而被略過的 skill，明確指名，因為被略過的 skill 並不等於合規的 skill。

- 在每一項 finding 之外，另行記錄判定過程中暴露出的每一個 **checker defect**，連同誤導它的那一行。

- 以 **save_step.py** 更新 run record。


## Step 4 - Report the Findings

- **在對話中回報**，然後把同一份報告寫成 **entries.json**，再由它產生 **review.html**。

- **呈現 Step 3 的 finding，不做任何新的判定。**
  撰寫時注意到的缺口，是那項本該抓到它的 check 的缺口——把它記為 **checker defect**，絕不記為新的 **entry**。

- **每個 checked skill 一個區段**，依 Step 1 解析它們的順序排列，開頭一行：該 skill、它的群組，以及它的整體 **verdict** 與總數。

- **在其中，每一項跑過的 check 一個子區段**，依編號順序，各自以 **verdict → notes → entries** 的順序排列：
  - **Verdict** — 該 check 對該區段之 **checked skill** 的 **verdict**。
    縮到部分判準的 check 要在旁邊指名那些判準，讓縮小後的通過絕不被讀成整項通過。
  - **Notes** — 一兩句不編號的句子，說明查了什麼、查過而乾淨的是什麼：通過的判準、檢視過的事實，以及 Step 3 為此 check 記錄的 notes。
    它們不佔編號。
  - **Direct fixes**，然後 **Needs your decision**——兩個標籤一律出現。
    空的那一個寫 **None**：這個空位本身就說明該 check 是乾淨的，而不是被略過。

- **每個 entry 以 `<check>.<n>` 編號：**
  - `<n>` 在每一項 check 中從 1 開始，絕不跨 check 延續——check 3 的第一個 entry 是 `3.1`。
  - direct fix 與 decision entry 共用同一組序號：direct fix 在前，decision entry 接續其後，因此任何 check 都不會出現兩個 `3.1`。
  - **None** 不佔編號。
  - 編號只在本報告中有效；重跑會重新編號，因此舊編號絕不指涉新報告中的 entry。
  - 當本次執行檢查了不只一個 skill 時，編號只在其 skill 的區段內唯一，使用者要兩者一起指名（`imp-app 1.1`）。

- **每個 entry 的標題寫成** `**<check>.<n> <the problem in one line>**`，後面接它的嚴重度，以及它違反的判準。

- **direct fix 的順序是 Problem → Fix：**
  - **Problem** — 以連結呈現它的檔案與行號、引述違規文字，並說明它為何違反契約或偏離基準。
  - **Fix** — 改什麼、改在哪些檔案；只要該變更是用字上的變更，就附上替換文字本身。

- **decision entry 的順序是 Original → Problem → Options**——原文排在最前面，因為使用者必須先看到該 skill 實際怎麼寫，才能選邊，而問題敘述裡的轉述不足以做到這一點：
  - **Original** — 這項決策牽涉的每一行，各自以連結呈現其檔案與行號，並在連結下方以區塊引言**完整**引述：從行首到行尾逐字照抄，只去掉行首縮排與條列符號。
    絕不節錄某一行，也絕不用 `…` 省略——被切斷的一行會失去這項選擇所取決的條件與範圍。
    表格列則整列引述。
  - **Problem** — 那些行為何互相矛盾，或這項選擇是在哪幾者之間。
  - **Options** — `(a)`、`(b)` 依此類推，各自說明它改什麼、動到哪些行與檔案，以及它的代價。
    然後是 **Best option**：你會選的那個 **option**，並以一句話說明其他為什麼比較差。

- **展開的篇幅要與決策相稱。**
  direct fix 維持兩三行；decision entry 值得完整處理。
  把簡單的 entry 灌水到跟複雜的一樣長，只會把複雜的那個淹沒。

- **對某個 skill 之 `SKILL.md` 或 `README.md` 的變更，也要指名那份檔案的繁體中文 twin**（如果它有的話）——twin 在同一次編輯中一起改，因此這項修正會動到兩份檔案。

- **用繁體中文寫報告；被引用的檔有 twin 時，一律以 twin 為主**——使用者讀的是 twin，以英文檔為主的報告會讓他每一行都得去看另一欄：
  - 引用 twin 的行，例如 `SKILL-tw.md:207`；**make_review.py** 會在旁邊顯示英文檔的對應行。
  - Problem 引述 twin 的句子，Original 列出 twin 的行。
  - 措辭的變更先給 twin 的新句子，再在「英文檔」這個標籤之後給英文檔的新句子。
  - 沒有 twin 的檔，例如 script，照原樣引用與引述，並用繁體中文說明。

- **Problem、Fix 與每個 option 的變更寫成條列**：每一點一行，以 `- ` 開頭，在上一點之下的點，`-` 前面多兩個空白——一段同時帶著三個原因與四處變更的文字，會把使用者要找的那一點淹沒。
  chat 中的報告用同樣的條列。

- 以一個 skill、一項 check 為例的形狀：

  ```
  ❌ imp-app (common) — 4 個 issue、8 個 recommendation，check 1–4

  ### 1 Template alignment — ❌

  1.1、1.2、1.5–1.8 與 1.10 通過：<看了什麼>。

  **Direct fixes**

  **1.1 沒有以 `/` 叫用的 Prompt Example** — issue，criterion 1.9
  - **Problem**：
    - [SKILL-tw.md:142](<absolute-path>:142)「<twin 的句子>」：<原因>。
  - **Fix**：
    - SKILL-tw.md:142 改成「<twin 的新句子>」。
    - 英文檔：SKILL.md:138 改成「<the new English sentence>」。

  **Needs your decision**

  **1.2 `# CONFIGURATION` 定義了 `app dir`，而不是給出它的值** — issue，criterion 1.3
  - **Original**：
    - [SKILL-tw.md:43](<absolute-path>:43)
      > <整行>
    - [SKILL-tw.md:97](<absolute-path>:97)
      > <整行>
  - **Problem**：
    - <這兩行為什麼衝突>。
  - **Options**：
    - (a) <變更>，改 SKILL-tw.md:97 與 SKILL.md:93；<代價>。
    - (b) <變更>，改 SKILL-tw.md:43 與 SKILL.md:39；<代價>。
  - **Best option**：(a)，<為什麼 (b) 較差>。
  ```

- **報告以下列內容作結，依此順序，此外別無他物：**
  1. **Root cause** — 只有當多項 check 中的 finding 源自同一個原因時才寫：指名該原因，以及它所牽動的 entry 編號。
     那些 entry 仍留在各自的 check 之下；絕不把它們搬到這裡。
  2. **Checker defects** — Step 3 記錄的每一個 **checker defect**，註明誤導掃描或該 check 的那一行。
  3. **Not selected** — 本次執行沒有套用的 check，以一行指名，因為沒跑過的 check 不等於乾淨的 check。
  4. **How to apply** — **review.html** 的連結：使用者在每張卡片上設定 **choice**，然後在對話中寫 `apply`；指名編號也仍然可以（例如 `fix 1.1 3.2`、`fix 1.2(a)`、`fix all of check 1`），在他們做其中一種之前什麼都不會改。

- 報告之後，以建立檔案的工具**寫 entries.json**：一個 JSON 物件，內容就是報告本身的文字。
  - `run`：**Run Number**；`skills`：每個 **checked skill** 一個物件，依 Step 1 解析的順序。
  - 每個 skill 有 `n`（它的編號，從 1 起）、`skill`、`group`、`dir`（它的 **skill directory** 的絕對路徑）、`verdict`、`totals`，以及 `checks`：只列有執行的 check，依編號順序。
  - 每項 check 有 `check`、`name`、`verdict`、`notes` 與 `entries`；每個 entry 有 `id`（`<check>.<n>`）、`severity`（`issue` 或 `recommendation`）、`criterion`（例如 `1.3`）、`title` 與 `problem`。
  - **direct fix** 另有 `fix`，沒有 `options`：有 `options` 的 entry 是 **decision entry**。
    **decision entry** 另有 `original`，每一行一個 `{"f": "<file>", "l": N}`，`<file>` 從 **skill directory** 算起；`options`，每個 **option** 一個 `{"letter", "change", "cost"}`；`best`，最好的 **option** 的字母；以及 `why`，一句話。
    **make_review.py** 會從檔案本身引用每一行 `original`，所以絕不要抄那一行。
  - `root_cause`、`checker_defects`（一個清單）與 `not_selected`：報告的結尾，或空值。
  - 每段文字中，以 **line reference** 引用一行；`**bold**` 與 `` `code` `` 照原樣保留。
    `problem`、`fix` 與 option 的 `change` 中，以 `- ` 開頭的一行是清單的一點，和報告一樣。
  - 也給每一筆 entry 它的 `plain`：用白話、以繁體中文寫給不認識這個 **checked skill** 的讀者的解釋，**review.html** 把它收在一個「白話解釋」按鈕底下。
    它有四個部分，各以一個 `####` 標題開頭：一句話說出這筆 entry 在說什麼；讀者需要的背景；問題在哪裡，有例子或表格比較清楚時就用；以及改法，對一筆 **decision entry** 則是它的 **options** 的表格，寫出每一個改什麼、代價是什麼、哪一個最好。
    另一筆 entry 改到同幾行時，再加第五個部分：套用時要注意什麼。
    裡面可以用表格、清單、粗體、inline code、fenced code block 與 **line references**；它是用別的話把 Step 3 的 finding 再說一次，不判斷任何新的事。

- 以 **make_review.py** 產生 **review.html**：`{python} {skillGroups.common}/skills/check-skill/scripts/make_review.py build --dir "checkpoints/check-skill/{yymmdd}.{N}"`。
  - 結束碼 `0`：頁面已寫好，script 印出它含有多少 entry 與 line reference。
  - 結束碼 `1`：**entries.json** 違反某條規則——**skill directory** 之外的檔案、不存在的行、順序錯亂的 entry 編號、`{{` 與 `}}` 之間不是 **line reference** 的文字、沒有 `why` 的 decision entry——每一項一行 `[FAIL]`；修正 **entries.json**，絕不改 checked skill，再執行一次，直到它以 `0` 結束。
  - 結束碼 `2`：某個檔案讀不到；說明這件事，報告就只留在對話中。

- **確認 review_server.js 在運作。**
  它服務啟動它的那個 workspace 根目錄底下的 `checkpoints/check-skill`，所以要從 workspace 根目錄啟動它。
  `node --version` 失敗時，說明這件事，並給出 **review.html** 的路徑來代替它的連結。
  - 詢問是否有一個在回應：`node {skillGroups.common}/skills/check-skill/scripts/review_server.js --probe`。
  - 結束碼 `0`：有一個在回應；確認它印出的根目錄是這個 workspace 的 `checkpoints/check-skill`，否則說明這件事，並以路徑代替連結。
  - 結束碼 `1`：沒有任何東西回應，因此在背景啟動一個，然後再問一次。
    在 macOS 與 Linux 上，執行 `nohup node {skillGroups.common}/skills/check-skill/scripts/review_server.js > /dev/null 2>&1 &`；在 PowerShell 中，執行 `Start-Process node -ArgumentList '{skillGroups.common}/skills/check-skill/scripts/review_server.js' -WindowStyle Hidden`。
  - 結束碼 `2`：另一個程式占用了 port 8792；說明這件事，並以路徑代替連結。

- 以可點擊的 Markdown 連結顯示 **review.html** 的連結 `http://127.0.0.1:8792/{yymmdd}.{N}/`，沒有 **review_server.js** 運作時則顯示它的路徑。
  agent 有瀏覽器面板時，也在那裡開啟這個連結。

- 以 **save_step.py** 更新 run record。


## Step 5 - Update skills.md

- **每一次執行都要跑本 step**，包含每個 checked skill 都回報乾淨的那一次。
  乾淨的一列正是「前一次執行的那些 finding 已經不在了」的證據，因此略過它，會讓一個已修好的 skill 看起來仍是壞的。

- 針對每個 checked skill 各執行一次 `update_dashboard.py` script。
  - `--dashboard`：**CONFIGURATION** 之下所給的 **skills.md** 路徑。
  - `--run`：本次執行的 `{yymmdd-hh}` 戳記。
    script 只記錄它的日期，寫成 `yyyy-mm-dd`。
  - `--skill`、`--group`、`--path`：該 skill、它的群組與它的絕對 `SKILL.md` 路徑，皆依 Step 1 所解析。
    群組決定那一列歸在哪個 section 底下。
  - `--result`：每一項跑過的 check 各一次，依 Step 3 的計數寫成 `<check>:<issues>:<recommendations>`；縮到部分判準的 check 則寫成 `<check>:<issues>:<recommendations>:<criteria>`，判準之間以 `+` 相連（例如 `1:0:1:1.3+1.5`）；沒有 glossary 的 skill 則寫成 `4:na`，沒有 Dataflow 的 skill 則寫成 `6:na`。
  - 範例：`{python} {skillGroups.common}/skills/check-skill/scripts/update_dashboard.py --dashboard dashboard/skills.md --run {yymmdd-hh} --skill report-pipeline --group dedi-triage-pipeline --path "<absolute SKILL.md path>" --result 1:1:5 --result 2:0:0 --result 3:0:2 --result 4:na`

- 該 script：
  1. dashboard 還不存在時連同表頭一起建立它，否則讀回它的表格。
  2. 以本次執行套用的 check 取代該 skill 對應的各格，並且**對本次執行未選取的 check 不記錄任何東西**——那一格保留先前的結果，並標上產生它的那次執行的日期，因為沒跑過的 check 並不是「它的 finding 已經不在了」的證據。
     縮小到某些 criterion 的 check 也不取代持有完整 check 結果的那一格：那一格保留該結果，縮小的結果以附註接在後面，例如 `❌ 5 · 1 (4.8: ✅ 0 · 0 2026-12-04)`，直到完整的 check 把兩者都取代。
  3. 把該列的 **Checked** 設為它最新一次完整 check 的日期，所以只有縮小的 check 的執行不會改它，也不會為還沒有列的 skill 加一列；把該 skill 連結到它的 `SKILL.md`，並依各格重新計算該列的整體 verdict。
  4. 只有當本次執行完整地重新套用了該列所持有的每一項 check 時，才清除該列的 **needs check** 標記。
  5. 其他每個 skill 的列都不動，把每一列歸到它的 group 的 section 底下——section 依 group 排序、列依 skill 排序——並刷新表頭的 **Updated** 欄位。
  6. 把它變更的每一格印成 `old -> new`。

- 逐個 skill 顯示其呼叫所變更的各格，寫成 `old -> new`，讓使用者看到 dashboard 動了、以及怎麼動的。
  只有當某一格從先前某次執行留下的值降下來時，才說某項 finding 已經不在了——那個下降才是證據，單憑本次執行則不是。

- 以 **save_step.py** 更新 run record，加上 `--last`。


## Step 6 - Apply the Named Entries

- **只有當使用者回覆報告時才執行**——在 **review.html** 上設定 choice 之後寫 `apply`，或指名 entry。
  使用者沒有回覆報告的那次執行，在 Step 5 就已完成。

- **本 session 沒有跑那次執行的 Step 0–5 時**，從使用者的回答取它的 **Run Number**——**review.html** 的連結帶著它——沒有就問使用者；並照 Step 0 找出 `{python}` 與 `{skillGroups.common}`：`{python}` 在 `.venv` 裡，`{skillGroups.common}` 在 [config.yaml](config.yaml) 裡。

- **收到 `apply` 時，讀 review-status.json 的 choice**：`{python} {skillGroups.common}/skills/check-skill/scripts/make_review.py selections --dir "checkpoints/check-skill/{yymmdd}.{N}"`。
  - 它印出每個有 **choice** 或 **comment** 的 entry，以及每個沒有 choice、以 `apply (default)` 印出的 **direct fix**。
    接著印出下面那種形式的選取行（例如 `fix 1.1, 4.3(a)`），它也列出那些 direct fix，再印出標為 `?` 的 entry，以及有多少是待定的。
  - 使用者在對話中指名的編號優先於 **review-status.json**：說出兩者不同之處。
  - 說出將要套用哪些 entry，然後套用，不再詢問。
  - 標為 `?` 的每個 entry，在對話中回答，不套用它。
  - 讀每個被選定 entry 的 **comment**；comment 要求 entry 沒有給出的變更時，在套用那個 entry 之前先問使用者。

- **依報告的編號讀取所選項目**——`fix 1.1 3.2`、像 `1.1-1.3` 這樣的範圍、`all of check 3`，或 `all`：
  - **decision entry** 需要它的 **option**（`1.2(a)`）；只指名 entry 卻沒有 option 時，詢問要哪一個，絕不替使用者挑。
  - 當本次執行檢查了不只一個 skill 時，編號需要連同它的 skill 一起指名（`imp-app 1.1`）。
  - 報告中沒有的編號，或可能指兩個 entry 的編號，都是要問使用者的問題，絕不猜測。

- **依指名的順序逐一套用 entry**，每套用一項就回報一項：改了什麼、在哪些檔案、在哪幾行，並以連結呈現。

- 下列規則適用於每一個 entry：
  - **只改該 entry 指名的內容，其餘一概不動。**
    編輯時注意到的問題要回報、不要修正——它還沒被判定過，而判定它的是下一次執行。
  - **在同一個 step 中把每一處變更同步到被改之檔案的繁體中文 twin**——`SKILL.md` 同步到 `SKILL-tw.md`，`README.md` 同步到 `README-tw.md`——放在相同的標題之下，並讓每一個標題、glossary term、inline-code 區段、fenced 區塊與連結目標都保持英文。
    帶有 `-tw` twin 的 reference 檔案被改動時，也以同樣的方式與它的 twin 一起改。
  - **傳遞改名**——term、檔案、標題或 script 旗標的改名——到 **skill directory** 中指名它的每一處：glossary、每一個 step、各份 twin、每個 script 的說明文字，以及 `README.md` 的 Dataflow、Step Purposes 與 Files Each Step Uses，它們以每個 step 的標題指名它。
  - **當某項變更改動了一個數值或一條定義時，找出該 skill 中重述它的每一個其他句子**——行文常會複述表格的數字或 glossary 條目——並一併修改，讓這項修正不會自己開出一道新的偏離。
  - **當某項變更引入或改寫了一個 term 時，在同一次編輯中更新它的 glossary 條目**，並在行文指名它之處都使用該 term——以粗體呈現，拼法與 glossary 相同。
  - **絕不編輯 skill directory 之外的東西。**
    **checker defect** 只有在使用者另外要求時，才在 check-skill 本身中修正。

- **套用完最後一個 entry 之後，在 dashboard 上設定該 skill 的 needs check 標記**，讓它那一列不會被誤認為是對已編輯之 skill 的檢查結果：
  - 範例：`{python} {skillGroups.common}/skills/check-skill/scripts/update_dashboard.py --dashboard dashboard/skills.md --skill imp-app --mark-modified`

- 以 **save_step.py** 更新使用者所回覆之報告的那次執行的 run record，並在其中加上 `--last`。
  它的 `result` 維持 `completed`，如 [save_step.md]({skillGroups.common}/scripts/save_step.md) 的 rule 12 所說。

- 最後列出已套用的 entry、任何被略過的 entry 及原因，並說明對該 skill 重跑 `/check-skill` 才能確認這些修正。
