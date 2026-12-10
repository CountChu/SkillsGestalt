---
name: c4
description: >-
  從一個 app 的原始碼畫出它的 C4 model，絕不從它的 RSDC 畫——people、external system、container、component、relationship、person 啟動的每個動作各一個 dynamic flow，以及部署，每個 element 都引用它所來自的檔案；原始碼與先前的執行都沒給部署時，詢問部署方式；以英文的 Structurizr DSL 把 workspace.dsl 寫進 app 的 docs/c4（skill 則是 references/c4）或 prompt 指名的目錄，id 取自原始碼，更新時保留每個 element 的名稱，並列出新增、刪除與改名的部分；以本機的 structurizr validate 與 inspect 檢查它，並從它的 JSON 匯出計算每個 view；把每個 view 以 mermaid 匯出到 views/；在背景開 Structurizr local，它會加上 workspace.json 與 .structurizr。只在 macOS 與 Linux 上執行。用來為一個 app，或為一個 skill 執行的程式，畫 C4 model、架構圖、system context、container、component、dynamic 或 deployment 圖，或 Structurizr 圖。
---

本文件為 [SKILL.md](SKILL.md) 的繁體中文版。
任一份改了某節，另一份必須在同一次執行中一起改。

# TERMINOLOGY

- **`run step N`** — 放在 prompt 結尾、用來識別某一個 step 的選擇子。
- **Run Number** — 一次執行的編號 `{yymmdd}.{N}`。
- **Working Dir** — 一次執行所用的目錄，存放這次執行所有的 working data：它的 step 檔、資料檔與暫存檔。
- **Checkpoint Dir** — 位於 workspace 根目錄 `checkpoints\` 的 Working Dir。
- **Step file** — Working Dir 中的 `step_{N}.yaml`。
- **Run record** — 記下一次執行的 prompt、AI model、時間與結果的檔案。

# DEDICATED TERMINOLOGY

- **app** — prompt 指名的目錄：一個 app 的根目錄，例如 `InvFinSight`，或一個 skill 的目錄，裡面有它的 `SKILL.md`。
  model 畫的是它的原始碼：對 skill 而言，是 skill 執行的程式，而不是它的 step。
- **C4 Dir** — 存放 **workspace.dsl** 與 **view files** 的目錄：prompt 在 **app** 之後指名的目錄；否則 app 中是 `docs\c4\`，skill 中是 `references\c4\`。
  另一個 skill 的 RSDC 不在 **app** 裡時，它就指名一個，讓 model 在 RSDC 旁邊。
  Structurizr local 也在那裡加上它的 `workspace.json` 與 `.structurizr\`。
- **workspace.dsl** — **C4 Dir** 中存放 C4 model 與它各個 view 的檔案，以 Structurizr DSL 寫成。
- **previous.dsl** — Working Dir 中 **workspace.dsl** 的副本：Step 0 找到時的樣子，在這次執行重寫它之前。
  第一次執行沒有它。
- **view files** — **C4 Dir** 中的目錄 `views\`：每個 view 一個 `structurizr-<key>.mmd`，也就是 `structurizr export -format mermaid` 寫出的 mermaid 圖。
  另一個 skill 把它們原封不動地嵌進 RSDC。
- **model.yaml** — Working Dir 中存放 C4 model 的檔案：Step 1 從 **app** 的原始碼讀出這個 C4 model，在寫任何 DSL 之前。
  每一項都有一個 `id`，即 **workspace.dsl** 使用的 identifier，以及一個 `source`，即它所來自的 app 檔案從 app 根目錄起的路徑；兩個以上的路徑以 `, ` 分隔。
  它的鍵是：
  - `system`：`id`、`name`、`description`、`source`。
  - `people` 與 `externals`：`id`、`name`、`description`、`source` 的清單；external system 也可以有 `technology`。
  - `containers`：`id`、`name`、`description`、`technology`、`store`（資料檔或資料庫為 true）、`source` 與 `components` 的清單，`components` 是 `id`、`name`、`description`、`technology`、`source` 的清單。
  - `relationships`：`from`、`to`、`phrase`、`technology`、`source` 的清單，其中 `from` 與 `to` 是階層式 identifier，例如 `invFinSight.scripts.fetchReport`。
  - `flows`：`key`、`title`、`action`、`source` 與 `steps` 的清單，`steps` 是 `from`、`to`、`phrase` 的清單。
  - `deployment`：`found`（true 或 false）；為 true 時，另有 `source` 與 `environments`，`environments` 是 `name` 與 `nodes` 的清單，每個 node 有 `name`、`description`、`technology`、`containers` 與 `children`。
- **previous run** — 本 skill 先前在同一個 **app** 與同一個 **C4 Dir** 上的一次執行，prompt 以它的 Run Number 指名。
  Step 1 可以從它的 **model.yaml** 開始，那份檔案是那次執行讀原始碼時由原始碼給出的。
- **code diff** — 一個檔案，內含 **app** 原始碼的 git diff：從 **previous run** 讀到的程式碼，到現在的程式碼。
  它由另一個 skill 產生，例如 imp-app，本 skill 只讀它。
- **structural change** — **code diff** 中可能改變 container、component 或 relationship 的變更：新增、刪除或改名一個檔案，或新增、刪除或改動一個 `import`、`require`、`fetch`、`spawn`，或其他對另一個 container 的呼叫、對檔案的讀取或寫入、或一個 process 的啟動。
- **c4-modeling-rules.md** — 本 skill 的 reference：app 的原始碼怎麼變成 C4 model，以及 **workspace.dsl** 怎麼寫。
- **check_dsl.py** — 一個 script，以本機的 structurizr 指令檢查 **workspace.dsl**，並拿它比對 **previous.dsl**。
- **finding** — `structurizr inspect` 的一行：一個等級、一條規則與一則訊息，例如 `ERROR | model.relationship.technology | …`。
- **changes** — **check_dsl.py** 找到的、相對於 **previous.dsl** 的變更：新增、刪除與改名的 element，以及新增與刪除的 relationship。
- **open_viewer.py** — 一個 script，在 Structurizr local 中開啟 **C4 Dir**。
- **gate.py** — 一個 script，這台電腦不合它的 rule doc `gate.md` 的規則時，在 Step 0 讓 run 停下。

# CONFIGURATION

- **check_dsl.py** — `{skillGroups.common}\skills\c4\scripts\check_dsl.py`。
- **open_viewer.py** — `{skillGroups.common}\skills\c4\scripts\open_viewer.py`。
- **gate.py** — `{skillGroups.common}\skills\c4\scripts\gate.py`。
- **c4-modeling-rules.md** — `{skillGroups.common}\skills\c4\references\c4-modeling-rules.md`。
- **structurizr** — `structurizr` 指令，以 Homebrew 的 `brew install structurizr` 安裝；它需要 Java。
- **process tools** — **open_viewer.py** 執行的 `ps` 與 `lsof`；macOS 內建，Linux 需要安裝 `lsof` 套件。
- **app** — prompt 指名的目錄，以及它的原始碼。
- **previous run** — `checkpoints\c4\{yymmdd}.{N}\`，prompt 在 `previous run: {yymmdd}.{N}` 這一行指名的那次執行的 Working Dir：它的 `step_0.yaml` 與它的 **model.yaml**。
- **code diff** — prompt 在 `diff: <path>` 這一行指名的檔案。

- **Working Dir** — Checkpoint Dir，`checkpoints\c4\{yymmdd}.{N}\`。
  它存放 step 檔、**model.yaml**、**previous.dsl**、附有每個 structurizr 指令輸出的 `check.json`，以及 `viewer.json` 與 `viewer.log`。

- **Run record** — `database\skill-runs\c4\{yymmdd}.{N}.yaml`。
- **save_step.py** — `{skillGroups.common}\scripts\save_step.py`。
- **workspace.dsl** — **C4 Dir** 中的 `workspace.dsl`。
- **view files** — **C4 Dir** 中的 `views\`。

# MUST FOLLOW

- 逐一執行 workflow 的每個 step，並顯示每個 step 的編號。
- **遵守 `run step N` 選擇子**：執行 Step N，然後停止。
- **本 skill 只在 macOS 與 Linux 上執行：照 `gate.md` 的規則 1，gate.py 在 Windows 上讓它停下。**
- **本 skill 不產出 MD report。**
  它的產物是 **workspace.dsl**、**view files**，以及 Structurizr local 顯示的圖。
- **save_step.py** 取得 Run Number、寫出 step file 並更新 run record，如 [save_step.md]({skillGroups.common}/scripts/save_step.md) 所說。
- 一次執行的 Working Dir，遵守 [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md)。
- **Working Dir 中的每一份檔案都只有一個寫入它的 step。**
  產生資料檔的 step 會寫出整份檔案，而且只有那個 step 會改動它。
  後續做出決定的 step，把決定寫進它自己的 step 檔。
  即使後續 step 的決定取代了那份檔案中的資料，這條規則也同樣適用。
- 如果不只一個 step 寫進同一份資料檔，第一個 step 再執行一次時，就會抹掉其他 step 的資料。
  例如，一次 `run step 1` 會把整份 **model.yaml** 重寫一次。
  這會抹掉所有後續 step 的結果，而且沒有任何訊息告訴你。
- **只讀 app 的原始碼。**
  不要讀 RSDC 或它的 twin，即使 app 有 RSDC 也一樣：RSDC 會嵌入 **view files**，從 RSDC 讀出的 model 只會把 RSDC 抄回 model 裡。
  唯一的例外是 **previous run** 的 **model.yaml**，這個例外與它的原因在 **c4-modeling-rules.md** 的「From the Source to a C4 Model」一節。
- **原始碼沒給的東西，一律不放進 model。**
  **model.yaml** 的每一項都有 `source`，也就是它所來自的 app 檔案，**workspace.dsl** 把它保留成每個 element 的 property `source`。
  背後沒有任何檔案的 element、relationship 或 deployment node，是被畫成事實的猜測。
- **描述、動詞片語、view 的標題與註解都用英文寫。**
- **更新時，保留使用者在已有的 workspace.dsl 中定下的東西：每個 element 的名稱，以及原始碼沒給部署時的部署。**
  element 的 id 取自原始碼，不會改變，而使用者可能已經給這個 element 取了 RSDC 用的名稱，或在先前的執行中給了部署。
- **只以本機的 structurizr 指令檢查 workspace.dsl。**
  不要把 DSL 送到遠端伺服器，例如 Structurizr MCP 伺服器：DSL 寫出一個 system 可能不公開的各個部分。
- **在 skill 停止之前，顯示 run record 的路徑。**
  只顯示路徑，不要顯示它的內容。
  把它寫成點一下就能開啟的 Markdown 連結，連結目標從 workspace 起算，以正斜線作為分隔符號：`[{yymmdd}.{N}.yaml](database/skill-runs/c4/{yymmdd}.{N}.yaml)`。
  不要寫成 inline code 或純文字。
  每一次執行都要這樣做，只有一個 step 的執行也一樣，例如 `run step 0`。

# Prompt Examples


## Prompt 1

```
/c4
../InvestForge/InvFinSight
```

## Prompt 2

```
/c4
../InvestForge/InvFinSight
run step 4
```

## Prompt 3

```
/c4
../InvestForge/.claude/skills/check-stop-price
```

## Prompt 4

```
/c4
apps/AppDock
apps/AppDock/docs/c4
```

## Prompt 5

```
幫 InvFinSight 畫 C4 圖，用 Structurizr 看
```

## Prompt 6

```
/c4
apps/AppDock
diff: checkpoints/imp-app/261201.2/code-diff-3.txt
previous run: 261203.3
```


# Workflow

## Step 0 - Warmup

- 找出 `{python}`，也就是 workspace 根目錄 `.venv` 的 Python。
  macOS 與 Linux 上它是 `.venv/bin/python`，Windows 上是 `.venv\Scripts\python.exe`。
  後面 step 的每個 script 都以 `{python}` 執行。
  每個指令都在新的 shell 裡執行，新的 shell 不會沿用另一個指令啟動的 `.venv`。
  workspace 沒有 `.venv` 時，停下來。
  請使用者照 `common` skill group 的 forge-setup.md 第 3 步建立它。

- 讀取 [config.yaml](config.yaml)，也就是 workspace 根目錄的設定檔，並找出這些值：
  - **`skillGroups`**：從群組名稱到其 skills 根目錄的對應表。
    本 skill 的目錄是 `{skillGroups.common}\skills\c4\`。
  - 把本 `SKILL.md` 中的每一個 `{skillGroups.common}`，換成你找到的值。
    指令中與每一個連結目標中也要這樣做。
  - 如果 `config.yaml` 不存在，或缺少必要的鍵，就停止，並請使用者提供。

- 執行 workflow 之前，確認下列 script 與檔案都在。
  - `{skillGroups.common}\skills\c4\scripts\check_dsl.py`
  - `{skillGroups.common}\skills\c4\scripts\open_viewer.py`
  - `{skillGroups.common}\skills\c4\scripts\gate.py`
  - `{skillGroups.common}\skills\c4\references\c4-modeling-rules.md`

- 執行 **gate.py**：`{python} {skillGroups.common}/skills/c4/scripts/gate.py`。
  它以 `2` 結束時，顯示它的 `[FAIL]` 行，並停止。
  確認 **process tools** 能運作：`lsof -v` 會印出版本。
  如果不能，停止，並請使用者安裝 `lsof` 套件。

- 確認 `structurizr` 指令能運作：`structurizr version` 會印出版本。
  如果不能，停止，並請使用者以 `brew install structurizr` 安裝它。
  不要為了看說明而執行 `structurizr local help` 或其他指令：`structurizr local` 會以下一個引數作為目錄，啟動一個伺服器。

- prompt 符合 **Prompt Examples** 中的某一個例子。
  解析它，並找出這些項目：
  - **app** 的路徑：一個目錄。
    Prompt 5 指名的是一個 app 而不是路徑：找出那個 app 的目錄，並請使用者確認路徑。
  - **C4 Dir** 的路徑，當 **app** 的下一行是一個目錄、而不是 `run step N` 選擇子時，如 Prompt 4。
  - **code diff** 的路徑，在 `diff: <path>` 這一行，以及 **previous run** 的 Run Number，在 `previous run: {yymmdd}.{N}` 這一行，當 prompt 有它們時，如 Prompt 6。
  - 一個 `run step N` 選擇子，當 prompt 有它時。

- 如果 **app** 不是一個目錄，告訴使用者，並停止。
  如果它有 `SKILL.md`，它就是一個 skill，prompt 沒有指名 **C4 Dir** 時，**C4 Dir** 是它的 `references\c4\`。
  如果沒有，prompt 沒有指名 **C4 Dir** 時，**C4 Dir** 是它的 `docs\c4\`。
  **C4 Dir** 不存在時，建立這個目錄。

- 以 **save_step.py** 取得 Run Number 並寫出 run record：`{python} {skillGroups.common}/scripts/save_step.py --skill c4 --new-run --prompt "<canonical skill invocation>" --model "<model>"`。

- 如果 **workspace.dsl** 在 **C4 Dir** 中，把它複製到 Working Dir，作為 **previous.dsl**。

- prompt 給了 **code diff** 與 **previous run** 時，確認這次執行可以從它們開始：**code diff** 是一個檔案，**previous run** 的 `step_0.yaml` 給的 `app` 與 `c4_dir` 和這次執行相同，而且它的 **model.yaml** 在。
  其中一項不成立，或 prompt 只給了兩者之一時，告訴使用者是哪一項，並兩者都不用：這次執行就建出整份 model。

- 保存 `step_0.yaml`，內含：`app`，**app** 的絕對路徑；`kind`，`app` 或 `skill`；`c4_dir`，**C4 Dir** 的絕對路徑；`workspace_file`，**workspace.dsl** 的絕對路徑；`previous`，**previous.dsl** 的絕對路徑，或 `null`；`code_diff`，**code diff** 的絕對路徑，或 `null`；`previous_run`，**previous run** 的 Run Number 與它的 **model.yaml** 的路徑，或 `null`，prompt 指名了一次這次執行不用的執行時附上原因；以及 `prompt`，canonical skill invocation。
  以 **save_step.py** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。


## Step 1 - Read the source into a model

- 讀取 `step_0.yaml`。
  讀取 **c4-modeling-rules.md** 的「From the Source to a C4 Model」一節。

- **建出整份 model，除非 previous run 與 code diff 讓你可以從 previous run 的 model 開始。**
  - `step_0.yaml` 給了 **code diff** 與 **previous run** 時，讀取 **code diff**。
    它沒有 **structural change** 時，讀取 **previous run** 的 **model.yaml**，並把 **code diff** 碰到的原始碼檔案，每個再整檔讀一次。
    那份 **model.yaml** 的每一項維持原樣，只改再讀一次的檔案讓它變錯的項：`source` 指名那個檔案的項、那個檔案做了其 step 的 flow，以及那個檔案不再相符的每個描述或動詞片語。
  - 否則，照那一節所說讀取 **app** 的原始碼，並從它建出整份 model：沒有 **code diff** 或沒有 **previous run** 時，或 **code diff** 有 **structural change** 時。
    **structural change** 可能改變 **code diff** 沒碰到的檔案的項，只有讀整份原始碼才找得到它們。

- 照 **c4-modeling-rules.md** 所說，給你寫的每一項它的 `source`、`id` 與 `name`，並寫出它的描述或動詞片語。

- 寫出整份 **model.yaml**，從 **previous run** 的 **model.yaml** 開始時也一樣：
  1. `system`、`people` 與 `externals`。
  2. `containers`：每個執行期與每個資料儲存各一個，連同 **c4-modeling-rules.md** 所說的 component。
  3. `relationships`：程式碼做的各次呼叫、讀取與寫入。
  4. `flows`：person 啟動的每個動作各一個 flow，連同它的各個 step，照 **c4-modeling-rules.md** 所說；沒有 flow 的動作寫進 step 檔的 `no_flow`。
     照 **c4-modeling-rules.md** 所說與另一個動作是同一個動作的動作，有那個動作的 flow，不寫進 `no_flow`。
  5. `deployment`：原始碼說了 app 在哪裡執行時，`found: true`，連同各個 environment 與它們的 node；否則 `found: false`。

- **model.yaml** 的每個字串都加上雙引號。
  沒有引號的字串，YAML 解析器會在 `{...}` 裡的逗號處與空格後的 `#` 處截斷它，而且不報錯。

- 給使用者看 model 的表：每個 container 一列，附它的 technology、它的 component 與它的 `source`。
  在表下，顯示 people、external system、relationship 與 flow 的數目、原始碼是否給出部署，以及這個 step 是否從 **previous run** 的 **model.yaml** 開始。

- 保存 `step_1.yaml`，內含：`model`（**model.yaml** 的路徑）、`counts`（model 每個鍵的數目）、`no_flow`（每一個沒有 flow 的動作，附原因）、`merged`（每一個與另一個動作是同一個動作的動作，附它有的那個 flow）、`deployment_found`（true 或 false）、`based_on`（**previous run** 的 Run Number 與它的 **model.yaml** 的路徑，或這個 step 建出整份 model 時為 `null`）、`rebuild`（這個 step 建出整份 model 的原因：沒有 **code diff**、沒有 **previous run**，或每一個 **structural change**；或 `null`），以及 `files_read`（這個 step 讀過的每個原始碼檔案，從 **app** 根目錄起算）。
  以 **save_step.py** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。


## Step 2 - Write workspace.dsl

- 讀取 `step_0.yaml` 與 **model.yaml**。
  讀取 **c4-modeling-rules.md** 的「Writing the DSL」一節。

- 如果 **workspace.dsl** 在 **C4 Dir** 中，在重寫它之前讀取它：它每個 element 的 identifier 與名稱、這些 element 是否有 property `source`、它的 deployment environment，以及它的 software system 的 property `deployment`。
  照 **c4-modeling-rules.md** 的「Updating a Workspace File」所說保留它們。

- 照 **c4-modeling-rules.md** 所說，在 **C4 Dir** 中寫出 **workspace.dsl**：
  1. **workspace.dsl** 的 `workspace` 區塊帶有 system 的名稱，以及 `system` 的描述。
  2. `model` 區塊帶有 **model.yaml** 的每一項，以它的 `id` 作為 identifier，並帶有一個寫著它 `source` 的 `properties` 區塊。
     資料儲存的 container 帶 tag `"Database"`，每個 external system 帶 tag `"External System"`。
  3. 部署是 **model.yaml** 的那一個，或 **c4-modeling-rules.md** 的「Updating a Workspace File」保留的那一個；沒有部署時，由 Step 3 詢問。
  4. 各個 view 的順序、key 與標題，照 **c4-modeling-rules.md** 所給。
  5. 每一組 element 與 relationship 的上方，以 `//` 註解寫出這一組的名稱。

- 跑完 `run step 2` 之後，再跑一次 Step 4：本 step 寫出的 **workspace.dsl** 不含 Step 4 的修正。

- 保存 `step_2.yaml`，內含：`workspace_file`（它的絕對路徑）、`updated`（`step_0.yaml` 給出 **previous.dsl** 時為 true）、`kept_names`（名稱取自本 step 找到的 **workspace.dsl**、而且和 **model.yaml** 的名稱不同的每一個 element，附兩個名稱），以及 `views`（每個 view 的 key）。
  以 **save_step.py** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。


## Step 3 - Get the deployment

- 讀取 `step_0.yaml` 與 `step_1.yaml`。
  讀取 Step 2 寫出的 **workspace.dsl**，以及 **c4-modeling-rules.md** 的「Writing the DSL」一節。

- 如果 **workspace.dsl** 有 deployment environment，或它的 software system 有值為 `none` 的 property `deployment`，不要問使用者。
  `step_1.yaml` 給出 `deployment_found: true` 時，在 step 檔中寫 `deployment: source`；沒有給出時，寫 `deployment: kept`：**workspace.dsl** 保留了使用者先前給的部署。

- 否則，問使用者一個選擇題：app 在哪裡執行？
  給這些選項：
  - **一台電腦**：所有 container 都在使用者的電腦上執行。
  - **雲端**：Amazon Web Services、Microsoft Azure、Google Cloud Platform、Oracle Cloud Infrastructure 或 Kubernetes；接著問是哪一個，以及各個 container 怎麼放上去。
  - **不要 Deployment view**：**workspace.dsl** 沒有 deployment environment。
  寫下使用者說的，不多寫。

- 照 **c4-modeling-rules.md** 所說，把答案寫進 **workspace.dsl**：
  - **一台電腦**或**雲端**：deployment environment 連同它的 node，以及它的 Deployment view。
  - **不要 Deployment view**：**c4-modeling-rules.md** 為它給的 property `deployment`。
  不要把答案寫進 **model.yaml**，因為那個檔案是 Step 1 的檔案。

- 保存 `step_3.yaml`，內含：`deployment`（`source`、`kept`、`one-computer`、`cloud` 或 `none`）、`cloud`（使用者的雲端，或 `null`），以及 `nodes`（使用者給的 environment 與 node，形狀同 **model.yaml** 的 `deployment`，或 `null`）。
  以 **save_step.py** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。


## Step 4 - Check workspace.dsl

- 讀取 `step_0.yaml`。

- 執行 **check_dsl.py**；`step_0.yaml` 給出 **previous.dsl** 時，加上 `--previous`：
  - 範例：`{python} {skillGroups.common}/skills/c4/scripts/check_dsl.py --dsl "<workspace_file>" --dir "checkpoints/c4/{yymmdd}.{N}" --previous "<previous>"`

- 這支 script：
  1. 在 **workspace.dsl** 自己的目錄中，對它執行 `structurizr validate`。
  2. DSL 有效時，執行 `structurizr inspect`，以及把 `structurizr export -format json` 匯出到 Working Dir 的 `export\`。
  3. 加上 `--previous` 時，也把 **previous.dsl** 匯出到 `previous-export\`，並比對兩個 model：這就是 **changes**。
  4. 在 Working Dir 寫出 `check.json`：`valid`、validate 的錯誤、每一項 **finding**、每個 view 與整個 model 的 element 與 relationship 數目、每個 view 的 element、`not_shown`：沒有任何 view 顯示的每一個 person、software system、container 與 component、`no_source`：沒有 property `source` 的每一個，以及 `diff`：**changes**，沒有 `--previous` 時是 `null`。
  5. 把每個指令的輸出保留在 Working Dir 的 `validate.txt`、`inspect.txt`、`export.txt` 與 `previous-export.txt`。
  DSL 無效時，它以 `1` 結束。

- 如果 script 以 `1` 結束，依 validate 的錯誤修正 **workspace.dsl**，再執行一次 script。
  最多這樣做三次。
  如果第三次之後 DSL 仍然無效，顯示錯誤，以 **save_step.py** 更新 run record，加上 `--stopped "<why>"`，並停止。

- 讀取 `check.json` 的每一項 **finding**，並決定怎麼處理：
  - **fix**：**model.yaml** 給出了缺少的值，例如一個描述或一個 technology。
    把它加進 **workspace.dsl**，再執行一次 script。
  - **keep**：**c4-modeling-rules.md** 稱為預期中的 finding，或原始碼沒給的值。
    不要為了讓 finding 消失而補上一個值。

- 讀取 `check.json` 中的 `no_source`。
  把 **model.yaml** 中的 `source` 加給其中的每一個 element，再執行一次 script：**workspace.dsl** 的每個 element 都有它的 source。

- 讀取 `check.json` 中的 `not_shown`。
  把其中每一個 element 寫成一個問題：**model.yaml** 有它，但沒有任何 view 顯示它。

- 保存 `step_4.yaml`，內含：`rounds`（script 執行的次數）、`valid`（true）、`findings`（每一項 **finding**，附 `fix` 或 `keep` 與原因）、`views`（`check.json` 中每個 view 的數目）、`not_shown`（沒有任何 view 顯示的 element），以及 `changes`（`check.json` 的 `diff`）。
  以 **save_step.py** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。


## Step 5 - Export the views

- 讀取 `step_0.yaml` 與 `step_4.yaml`。

- 刪除 **view files** 中的每一個 `.mmd` 檔，讓 **workspace.dsl** 不再有的 view 不留下檔案。
  用一個沒有 `.mmd` 檔時也不出錯的命令，例如第一次執行時：在 zsh 中，`rm -f views/*.mmd` 會以 `no matches found` 停下，串在它後面的命令也不會執行。
  - 範例：`mkdir -p views && find views -maxdepth 1 -name '*.mmd' -delete`，在 **workspace.dsl** 的目錄中

  然後在 **workspace.dsl** 自己的目錄中，對它執行 `structurizr export`：
  - 範例：`structurizr export -workspace workspace.dsl -format mermaid -output views`

- `step_4.yaml` 的每個 view 都有一個檔案，`structurizr-<key>.mmd`。
  如果少了一個檔案，顯示這個指令的輸出，以 **save_step.py** 更新 run record，加上 `--stopped "<why>"`，並停止。

- 保存 `step_5.yaml`，內含：`views_dir`（**view files** 的絕對路徑），以及 `files`（每個 view 的 key，附它的檔案）。
  以 **save_step.py** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。


## Step 6 - Open the diagrams

- 讀取 `step_0.yaml`、`step_2.yaml`、`step_3.yaml`、`step_4.yaml` 與 `step_5.yaml`。

- 執行 **open_viewer.py**：
  - 範例：`{python} {skillGroups.common}/skills/c4/scripts/open_viewer.py --c4-dir "<c4_dir>" --dir "checkpoints/c4/{yymmdd}.{N}"`
  - agent 能在背景執行時就在背景執行，因為伺服器需要大約 20 到 30 秒才啟動。

- 這支 script：
  1. 找出已經在服務 **C4 Dir** 的 Structurizr local，並使用它的 port。
  2. 如果沒有，找出 8080 到 8099 之間第一個空的 port，在背景對 **C4 Dir** 啟動 `structurizr local`，只供這台電腦使用。
  3. 等到伺服器回應，並在最後一行印出它的 URL。
  它在 Working Dir 寫出 `viewer.json`，伺服器在 120 秒內沒有回應時以 `1` 結束。

- 如果 script 以 `1` 結束，顯示 Working Dir 中 `viewer.log` 的最後幾行，並告訴使用者圖沒有開啟。

- 給使用者看：
  - **workspace.dsl** 的路徑，寫成 Markdown 連結。
  - 各個 view 的表：key、類型，以及取自 `step_4.yaml` 的 element 與 relationship 數目。
  - 取自 `step_4.yaml` 的 **changes**：新增、刪除與改名的 element，以及新增與刪除的 relationship；沒有 **previous.dsl** 時，說這是第一次執行。
  - `step_2.yaml` 的 `kept_names`，以及部署的來源：`step_3.yaml` 的 `deployment`。
  - 每一項 `keep` 的 **finding**，與它的原因。
  - 沒有任何 view 顯示的 element，如果有的話。
  - **view files** 的路徑，寫成 Markdown 連結。
  - Structurizr local 的 URL、它的伺服器的 PID，以及 `kill <pid>` 可以停止它。
  - Structurizr local 會在 **C4 Dir** 寫出 `workspace.json` 與 `.structurizr\`：`workspace.json` 保存使用者調整的版面，`.structurizr\` 是伺服器的索引。

- 保存 `step_6.yaml`，內含：取自 `viewer.json` 的 `url`、`port`、`pid` 與 `reused`。

- 以 **save_step.py** 更新 run record，加上 `--last`，因為它是最後一個 step。

- 最後以可點擊的 Markdown 連結顯示 run record 的路徑。
