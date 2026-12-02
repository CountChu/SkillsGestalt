---
name: gen-rsdc-app
description: >-
  依一個本機 web app 自己的原始碼——一個以 `node server.js` 啟動、真正的工作由 Python kernel 完成的 app——
  照這個 skill 的 assets 裡的 design template，寫出它的 RSDC design pair：先寫英文文件，再由 chinese skill 在
  同一次執行裡寫出它的繁體中文 twin。prompt 指名 app dir、app name、這一對寫到哪裡，以及一份記錄當初提出了
  哪些要求的檔案，或 none。template 沒有跟上 RSDC standard 時它就停下；然後由 c4 skill 畫出這個 app 的 C4 model，
  使用者確認其中的人、外部 system、store 與 system 的名稱，這個 skill 再嵌入各個 view，每一句陳述都從程式碼做了什麼推導，而不是
  從被要求了什麼推導——每一項不一致都是一項 finding——由 RSDC Checker 對照 template 與 C4 model 檢查，twin 則由
  parity 檢查。它不改任何程式碼，只留下 c4 skill 的 Structurizr local 在跑，留下一份 run record，並在一份
  handoff file 裡交回 components、findings、缺陷與 verification obligations。
---

本文件為 [SKILL.md](skill-groups/common/skills/gen-rsdc-app/SKILL.md) 的繁體中文版；真正會執行的是 SKILL.md，任一份改了某節，另一份必須在同一次執行中、以相同編號一起改。

# TERMINOLOGY

- **Run Number** — 一次執行的編號，`{yymmdd}.{N}`。
- **Working Dir** — 一次執行所用的目錄，存放這次執行所有的 working data：它的 step file、資料檔與暫存檔。
- **Checkpoint Dir** — 位於 workspace 根目錄 `checkpoints\` 的 Working Dir。
- **Step file** — Working Dir 裡的 `step_{N}.yaml`。
- **Run record** — 記下一次執行的 prompt、AI model、時間與結果的檔案。
- **Handoff file** — 一次執行為另一個 skill 產生的檔案，放在 `handoff\`。

# DEDICATED TERMINOLOGY

glossary 擁有每一個定義——step 使用這個詞，而不重述它的意思。

- **MD report** — skill 寫進 wiki vault 的 Markdown 報告，放在以該 skill 命名的資料夾中。
- **the app** — 這個 skill 寫文件的對象：一個以 `node server.js` 啟動、自我完備的目錄，它真正的工作由 **python kernel** 完成，兩邊都只用標準函式庫。
  Node 提供服務並衍生行程；Python 做決定。
- **app dir** — prompt 第二行指名的目錄，放著 **the app** 的原始碼。
  這個 skill 讀它，而除了 **design pair**——在 **output dir** 位於它裡面時——以及 Step 2 在 **C4 model** 裡改的名稱之外，什麼都不寫進去；**c4 skill** 在它裡面寫 **C4 Dir**。
- **app name** — prompt 第三行給的名稱。
  它為 **design pair** 命名。
- **output dir** — prompt 第四行指名的目錄，**design pair** 寫在這裡。
- **requirements record** — prompt 第五行指名的檔案，或 `none`：當初對 **the app** 提出了哪些要求，用提出者自己的話，連同每一項要求改了什麼。
  它是這個 app 為什麼長成這樣的原因，而那是程式碼無法顯示的。
  設計從原始碼推導；這份記錄只提供 **findings**。
- **python kernel** — **app dir** 的 `scripts\` 底下的 Python，只用標準函式庫，由伺服器衍生並轉送到頁面。
- **mountable handler** — `server.js` 旁邊的 `app.js`，匯出 `createApp(options)` 並回傳伺服器原本會用來監聽的那個 `(req, res)` 函式。
- **app config** — `server.js` 旁邊那份 `app.config.json`，也是 **the app** 唯一會讀的檔案。
- **design pair** — `{output dir}\{app name}-RSDC.md` 與它的繁體中文 twin `{app name}-RSDC-tw.md`。
  依 **RSDC** 標準寫成，它們決定*這個 app 必須是什麼*。
  這個 skill 寫英文半邊；twin 由 **chinese skill** 依它寫出。
- **RSDC** — Requirements、Specification、Design、Coding：一份 **design pair** 文件的四個部分，依這個順序。
- **design template** — 這個 skill 裡的 `assets\RSDC-App-tmp.md`，以及它的 twin `assets\RSDC-App-tmp-tw.md`。
  它擁有一份 **design pair** 的**形狀**——它帶著哪些編號的章節、每一節放什麼——於是相隔一年寫出文件的兩個 app 可以用同一種方式讀。
  **design pair** 在檔頭引用區連到它：`> [[RSDC-App-tmp]]`，好讓 **chinese skill** 從 template 的 twin 照抄 twin 與它共有的每一個句子，template 日後改了也看得出來。
  step 指向它，絕不重述那份章節清單。
- **RSDC standard** — **design pair** 所依循的章節職責規範：四個部分各自回答哪一個問題，以及各自不得向後取用什麼。
  **design template** 帶的是它的形狀，它帶的是理由；當某段內容該放哪一章有爭議時，以它為準。
- **STE rules** — asd-ste skill 據以寫作的 ASD-STE100 Simplified Technical English 第 9 版摘要，不是這個 skill 自己的：英文半邊依循的用字、句子與段落規則，如 **RSDC standard** 所要求。
- **component** — **the app** 裡一個可實作、且只有一項工作的部件：伺服器、**mountable handler**、某一個頁面、**python kernel** 的某一個進入點。
  這些 components 就是 **C4 model** 的 components，每一個都帶著它來自的檔案；**design pair** 的 Design 部分說出每條邊界在哪裡，而每一個 component 都至少出現在一項 **verification obligation** 裡。
- **verification obligation** — **design pair** 的 Coding 部分中，Verification Obligations 的一列：一個主張、它證明的規則、證明它的觀察與由誰來做——或標 *not verified*，並寫明目前讀過了什麼。
  每一個 **component** 都至少出現在一列；對一個這樣寫成文件的 app，這些列是「已證明」唯一的定義。
- **finding** — **requirements record** 與程式碼實際做的事之間的一項不一致：一條被要求過、卻從來沒有落地的規則，或一個沒有人要求過的行為。
- **dependency checker** — 共用的 `depends_on.py`，不是這個 skill 自己的工具：它的 `check` 把一份文件在檔頭引用區每個連結後面記下的指紋，與所連檔案現在的內容比對；**design template** 就在那裡連到 **RSDC standard**，**design pair** 則在那裡連到 **design template**，由它的 `record` 記下。
- **RSDC Checker** — 共用的 `check_rsdc.py`，gen-rsdc-skill 與 check-rsdc 也執行它：它拿一份 RSDC 對照其檔頭引用區所指名的 template——對 **design pair** 而言就是 **design template**——每一項檢查印出 `[PASS]`、`[FAIL]` 或 `[WARN]`。
  警告標出的是只有讀者才能判定的事。
  這個 skill 只拿它檢查英文半邊；twin 由 **chinese skill** 的 parity check 證明。
- **View Embedder** — 共用的 `embed_views.py`，gen-rsdc-skill 也執行它：它把文件中 mermaid block 裡的每一行 `{VIEW:<key>}` 原樣換成 view 檔 `views\structurizr-<key>.mmd`，某個 placeholder 沒有 view 檔時就什麼都不寫。
- **chinese skill** — 共用的 `chinese` skill，不是這個 skill 自己的：它寫出英文半邊的繁體中文 twin，以它的 parity check 證明這份 twin，並提議 commit 這一對。
- **c4 skill** — 共用的 `c4` skill，不是這個 skill 自己的：它寫出一個 app 的 **C4 model** 與 **view files**，並讓 Structurizr local 在上面一直跑著。
- **C4 Dir** — `{app dir}\docs\c4\`，**c4 skill** 把 **the app** 的 C4 model 寫在這裡。
- **C4 model** — **C4 Dir** 裡的 `workspace.dsl`：**the app** 的人、外部 system、containers、components、關係與 view，每個元素都有它的 id 與 property `source`，也就是它來自的 app 檔案。
- **view files** — **C4 Dir** 裡的 `views\structurizr-<key>.mmd`：**C4 model** 的每一個 view 一份 mermaid 圖，**design pair** 原樣嵌入它們。
- **context names** — **C4 model** 的 view `SystemContext` 裡每一個人與每一個外部 system 的名稱，以及它的 view `Containers` 裡每一個 store 的名稱：Step 2 和使用者定下它們，**design pair** 的 Terminology 與 Artifact Types 使用它們；讀寫表以這個名稱找到每一個 store。

# CONFIGURATION

下面每一條路徑都是這個 skill 的常數；被寫文件的那個 app 的一切，都從 prompt 指名的東西讀取。

- **design template** — `{skillGroups.common}\skills\gen-rsdc-app\assets\RSDC-App-tmp.md`，它的 twin `RSDC-App-tmp-tw.md` 就在旁邊。
- **RSDC standard** — `{skillGroups.common}\references\RSDC-Standard.md`。
- **STE rules** — `{skillGroups.common}\skills\asd-ste\references\ste-rules.md`。
- **dependency checker** — `{skillGroups.common}\scripts\depends_on.py`。
- **RSDC Checker** — `{skillGroups.common}\scripts\check_rsdc.py`。
- **View Embedder** — `{skillGroups.common}\scripts\embed_views.py`。
- **chinese skill** — `{skillGroups.common}\skills\chinese\SKILL.md`。
- **c4 skill** — `{skillGroups.common}\skills\c4\SKILL.md`。
- **structurizr** — `structurizr` 指令，**c4 skill** 也執行它；Step 2 執行它來重新 export 各個 view。
- **app source** — prompt 指名的 **app dir** 的整份來源：`server.js`、`app.js`、`public\`、`scripts\`、**app config** 與 `tests\`。
- **requirements record** — prompt 指名的檔案，或 `none`。

- **Working Dir** — Checkpoint Dir，`checkpoints\gen-rsdc-app\{yymmdd}.{N}\`：step file、**RSDC Checker** 存在 `c4-export\` 的 **C4 model** export、它的 STE 檢查對英文半邊印在 `ste\` 的內容，以及 `rsdc-check-tw.txt`，也就是它對 twin 印出的內容。

- **Run record** — `database\skill-runs\gen-rsdc-app\{yymmdd}.{N}.yaml`。
- **Step saver** — `{skillGroups.common}\scripts\save_step.py`。
- **Handoff file** — `handoff\gen-rsdc-app\{yymmdd}.{N}.md`。
- **design pair** — `{output dir}\{app name}-RSDC.md` 與 `{output dir}\{app name}-RSDC-tw.md`。
- **C4 model** 與 **view files** — `{app dir}\docs\c4\workspace.dsl` 與 `{app dir}\docs\c4\views\`，由 **c4 skill** 寫出，Step 2 在其中改名稱。

# MUST FOLLOW

- 逐一執行 workflow 的每個 step，並顯示每個 step 的編號。
- **這個 skill 沒有 `run step N` 選擇器——每一次執行都是完整執行。**
  Step 3 從對原始碼的一次閱讀、以及 Step 2 定下的名稱寫出設計；單獨執行它，就是兩者都沒有就寫出設計。
- **step saver** 取得 Run Number、寫出 step file 並更新 run record，如 [save_step.md]({skillGroups.common}/scripts/save_step.md) 所說。
- 一次執行的 Working Dir，遵守 [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md)。
- **這個 skill 不產生 MD report。**
  它的產出是 **design pair**。
  一次執行發現了什麼——**components**、**findings**、缺陷與 **verification obligations**——在最後寫進 **handoff file** `handoff\gen-rsdc-app\{yymmdd}.{N}.md` 交回，讓執行它的一方記錄。
  最後一個 step 整份寫出它；執行這個 skill 的 skill 讀它。
- **這個 skill 停下之前，顯示 handoff file 與 run record 的路徑。**
  只顯示這兩個路徑，不顯示它們的內容。
  把它們寫成連結目標從 workspace 開始、以正斜線為分隔符號的 Markdown 連結，不寫成 inline code 或純文字。
  例如：`[{yymmdd}.{N}.md](handoff/gen-rsdc-app/{yymmdd}.{N}.md)` 與 `[{yymmdd}.{N}.yaml](database/skill-runs/gen-rsdc-app/{yymmdd}.{N}.yaml)`。
  在最後一個 step 之前停下的執行也這樣做：它顯示 run record，只有寫了 handoff file 時才顯示 handoff file。
- **每一份文件都是一對，而兩個半邊一起移動。**
  寫出 `{app name}-RSDC.md` 的那一次執行，會在同一次執行中讓 **chinese skill** 依它寫出 `{app name}-RSDC-tw.md`。
  兩份一旦分岔，就不再說出這個 app 是什麼；它們在爭論它。
- **英文半邊用 STE 寫，如 RSDC standard 所要求。**
  這個 skill 加上的每一句都依 **STE rules** 寫；原樣照抄自 **design template** 的一行會通過 STE 檢查，照 template 的寫法保留，連同它給出的用字警告。
  填入了 placeholder 的一行，是這個 skill 寫的一行。
- **絕不手寫 twin。**
  Step 4 把英文半邊交給 **chinese skill**，由它的 parity check 證明 twin；在這裡寫出的 twin 會跳過那項檢查。
- **design pair 絕不指名這個 skill、執行它的那一方，或任何工具。**
  Step 3 與 Step 4 帶 `--forbid` 跑 RSDC check，[check_rsdc.md]({skillGroups.common}/scripts/check_rsdc.md) 的規則 1 對找到的每個名稱給出 FAIL。
  一份文件在不指名它勝過誰的情況下陳述它自己的權威：*任何與本文件不一致的實作，該改的是實作*。
- **絕不把某個 app 寫死。**
  任何 **app name**、**app dir** 路徑、通訊埠、標題或端點都不得出現在這個檔案裡、**design template** 裡，或這個 skill 的工具裡。
  prompt 指名那個 app。
- **這個 skill 不改任何程式碼，只留下 c4 skill 的 Structurizr local 在跑。**
  它讀 **the app**；它從不啟動它，除了 **design pair**、Step 2 在 **C4 model** 裡改的名稱連同重新 export 的 **view files**，以及 [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) 的執行資料——step file、run record 與 **handoff file**——之外也不寫任何檔案。
  它所執行的 **c4 skill** 寫出 **C4 Dir**，並在上面打開 Structurizr local，它一直跑到使用者停掉它為止；它所執行的 **chinese skill** 可能在它的 keep-English list 裡加一個詞，而且只在得到同意時才 commit。
- **每一個 view 都照它的 view file 原樣嵌入。**
  手畫或手改的圖是 **C4 model** 的第二份副本，會和程式碼漸行漸遠；名稱要在 **C4 model** 裡改，再重新 export 各個 view。
- **output dir 裡已經有的 design pair 能不能被取代，由執行這個 skill 的一方決定。**
  這個 skill 會整份取代它，因為重新推導正是它存在的目的；一份後來被加進了原始碼無法顯示之決定的 design pair，不是可以拿它來重跑的對象。

# Prompt Examples

## Prompt 1

```
/gen-rsdc-app
artifacts/InvCov
InvCov
artifacts/InvCov/docs
artifacts/InvCov/docs/History.md
```

## Prompt 2

```
/gen-rsdc-app
artifacts/InvCov
InvCov
artifacts/InvCov/docs
none
```

## Prompt 3

```
Write the design pair of the app in artifacts/InvCov into its docs folder, from its source alone.
```

# Workflow

## Step 0 - Warmup

- 找出 `{python}`，也就是 workspace 根目錄的 `.venv` 裡的 Python。
  macOS 與 Linux 上它是 `.venv/bin/python`，Windows 上是 `.venv\Scripts\python.exe`。
  後面 step 的每個 script 都以 `{python}` 執行：**dependency checker** 需要 `PyYAML`。
  每個指令都在新的 shell 裡執行，新的 shell 不會沿用另一個指令啟動的 `.venv`。
  workspace 沒有 `.venv` 時，停下來。
  請使用者照 `common` skill group 的 forge-setup.md 第 3 步建立它。

- 讀取 [config.yaml](config.yaml)，也就是 workspace 根目錄的設定檔，並找出這個值：
  - **`skillGroups`**：從群組名稱到其 skills 根目錄的對應表。
    本 skill 的目錄是 `{skillGroups.common}\skills\gen-rsdc-app\`。
  - 把本 `SKILL.md` 中的每一個 `{python}` 與 `{skillGroups.common}`，換成你找到的值。
    指令中與每一個連結目標中也要這樣做。
  - 如果 `config.yaml` 不存在，或缺少 `skillGroups`，就停止，並請使用者提供。

- 執行 workflow 之前，確認下列檔案都在。
  - `{skillGroups.common}\skills\gen-rsdc-app\assets\RSDC-App-tmp.md`
  - `{skillGroups.common}\skills\gen-rsdc-app\assets\RSDC-App-tmp-tw.md`
  - `{skillGroups.common}\references\RSDC-Standard.md`
  - `{skillGroups.common}\references\data-types.md`
  - `{skillGroups.common}\skills\asd-ste\references\ste-rules.md`
  - `{skillGroups.common}\scripts\depends_on.py`
  - `{skillGroups.common}\scripts\check_rsdc.py`
  - `{skillGroups.common}\scripts\embed_views.py`
  - `{skillGroups.common}\scripts\save_step.py`
  - `{skillGroups.common}\skills\chinese\SKILL.md`
  - `{skillGroups.common}\skills\c4\SKILL.md`

- prompt 符合 **Prompt Examples** 中的某一個例子。
  **依位置**解析它：
  - **app dir**——第二行。
    一個沒有 `server.js` 的目錄，就停下來並說明沒有可以寫文件的 app。
  - **app name**——第三行。
  - **output dir**——第四行，還不存在時就建立它。
  - **requirements record**——第五行：一個檔案，或 `none`。
    指名的路徑不是檔案時就停下。
  - 少了某一行就問，絕不推測。

- 檢查 **design template** 有沒有跟上 **RSDC standard**：讀標準檔頭引用區開頭的 Version 行所寫的版本，以及 template 在指名標準之處所記下的版本；再對 **design template** 執行 **dependency checker** 的 `check`，它把每個連到標準的連結——`> [[RSDC-Standard]]` 與 `> [[data-types]]`——後面記下的指紋，與該檔案現在的內容比對：只比版本號，會漏掉在同一個版本之內做的修改。
  版本不同或有指紋改變時，在寫出任何東西之前停下。
  說出哪一項不同，並說明 `RSDC-App-tmp.md` 與它的閱讀版 `RSDC-App-tmp-tw.md` 要先跟上標準——依標準的「Changes in This Version」，內容在同一個版本之內改過時則依它的 git 歷史——再重新記下它們的版本與連到標準的連結，作為一項獨立的變更。
  依過時的形狀寫出的 **design pair**，遵循的是標準早已捨棄的規則；而一旦它帶有自己的決定，它就只能手動修正。
  - 範例：`{python} {skillGroups.common}/scripts/depends_on.py check "{skillGroups.common}/skills/gen-rsdc-app/assets/RSDC-App-tmp.md"`

- 顯示 **app dir**、**app name**、**output dir**、**requirements record** 或沒有它這件事，以及 template 檢查發現了什麼。

- 存下 canonical skill invocation，讓 run record 的 `prompts` 記下它。

- 以 **step saver** 取得 Run Number 並寫出 run record：`{python} {skillGroups.common}/scripts/save_step.py --skill gen-rsdc-app --new-run --prompt "<canonical skill invocation>" --model "<model>"`。

- 存下 `step_0.yaml`，內容為：**app dir**、**app name**、**output dir**、**requirements record** 或 `none`，以及 template 檢查發現了什麼。
  以 **step saver** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。

## Step 1 - Have c4 Draw the C4 Model

- 讀 `step_0.yaml`。

- 對 **app dir** 執行 **c4 skill**，把路徑交給它：

  ```
  /c4
  {app dir}
  ```

  - 它在 **C4 Dir** 裡寫出 **C4 model** 與 **view files**，並顯示 Structurizr local 的 URL 與它的伺服器的 PID；伺服器一直跑到使用者停掉它為止。
  - 把它問的每一個問題轉給 caller——或者，當執行這個 skill 的是另一個 skill 時，轉給它把問題轉交的那個人。

- **c4 skill** 執行時，不改 **C4 model** 或 **view files**。
  它在最後一個 step 之前停下時，這裡也停下：顯示它回報的東西，以 **step saver** 更新 run record，加上 `--stopped "<why>"`，並依 **MUST FOLLOW** 所說顯示 run record。

- 存下 `step_1.yaml`，內容為：**c4 skill** 那次執行的 Run Number 與它的 run record 的路徑；**C4 model** 與 **view files** 的路徑；它 export 的每個 view 的 key 與檔案；deployment 從哪裡來；以及 Structurizr local 的 URL 與它的伺服器的 PID，或它沒有打開這件事。
  以 **step saver** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。

## Step 2 - Match the Context Names

- 讀 `step_0.yaml` 與 `step_1.yaml`。

- 讀 **C4 model**：view `SystemContext` 畫出的每一個人與每一個外部 system，以及 view `Containers` 畫出的每一個 store，連同它的 id、名稱與 `source`；以及 software system，連同它的 id 與名稱。

- 如果 **output dir** 裡已經有這個 **app name** 的 **design pair**，讀它的 Terminology 與 Artifact Types 給每一個的名稱。
  只讀這些名稱：**design pair** 其餘的部分由 Step 3 重新推導。

- 給使用者看一張表，每一個人、每一個外部 system 與每一個 store 一列：它的 id、它在 **C4 model** 裡的名稱、已經存在的 **design pair** 的名稱或 `—`，以及它的 `source`。
  software system 加一列：它的 id、它在 **C4 model** 裡的名稱，以及 **app name**。
  然後請使用者保留 **C4 model** 的每一個名稱，或給一個不同的名稱；兩個名稱不同時，兩個都列出來讓使用者選。
  software system 的名稱不是 **app name** 時，先列出 **app name**：Step 3 嵌入的每一個 view 都顯示 software system 的名稱。
  回答屬於 caller——或者，當執行這個 skill 的是另一個 skill 時，屬於它把問題轉交的那個人。

- 使用者改的每一個名稱，只改 **C4 model** 裡那個元素的名稱：保留它的 id、description 與 `source`。
  使用者改了 software system 的名稱時，也在 `workspace` 名稱與每個含有舊名稱的 view 標題裡，把舊名稱換成新名稱。
  保留每一個 id 與每一個 view key：每個 view 的版面與 **c4 skill** 的下一次執行都靠它們找到元素。
  **c4 skill** 更新 model 時保留每個元素的名稱，所以下一次執行也保留這個名稱。
  然後在 **C4 Dir** 裡驗證 **C4 model**、移除 **view files** 裡的每一個 `.mmd` 檔，並照 **c4 skill** 的方式重新 export 各個 view：
  - 範例：`structurizr validate -workspace workspace.dsl`
  - 範例：`structurizr export -workspace workspace.dsl -format mermaid -output views`
  - 驗證失敗時，把名稱改回來，顯示它的錯誤，以 **step saver** 更新 run record，加上 `--stopped "<why>"`，並停下。
  - `step_1.yaml` 的每個 view 都重新有了它的檔案。
    少了一個檔案時，顯示 export 的輸出，以 **step saver** 更新 run record，加上 `--stopped "<why>"`，並停下。

- 使用者沒有改任何名稱時，不寫任何東西進 **C4 Dir**。

- 存下 `step_2.yaml`，內容為：**context names**，每一個都帶著它的 id、Step 1 留下的 **C4 model** 名稱、已經存在的 **design pair** 的名稱或 `null`、使用者定下的名稱，以及它有沒有改；`systemName`，Step 1 留下的 **C4 model** 裡 software system 的名稱、使用者定下的名稱，以及它有沒有改；以及 `exported`，各個 view 重新 export 時為 true。
  以 **step saver** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。

## Step 3 - Derive the Design Pair from the Source

- 讀 `step_0.yaml`、`step_1.yaml` 與 `step_2.yaml`。

- 沒有 **requirements record** 時，把這件事說出來，並只從原始碼工作。

- **從上到下讀完這個 app 的全部原始碼**：`server.js`、**mountable handler**（`app.js`）、`public\`、`scripts\`、**app config**、`tests\`。
  然後取 **C4 model** 的 **components**，每一個都帶著它的 `source`，並說出每條邊界在哪裡、以及跨過它會壞掉什麼。
  原始碼裡有一項工作、**C4 model** 卻沒有 component 的部件，是 **C4 model** 的缺陷：把它連同它的檔案寫下來，不要只在 **design pair** 裡加上這個 component。

- **從原始碼推導，不是從 requirements record 推導。**
  程式碼是這個 app *是*什麼；**requirements record** 是為什麼。
  兩者不一致時，**程式碼勝出**，而那個不一致本身就是一項值得寫下來的 **finding**——一條被要求過、卻從來沒有落地的規則，正是一份逆向推導出來的設計要抓的東西。

- 如果 **output dir** 裡已經有這個 **app name** 的 **design pair**，在寫之前把這件事說出來，附上它的路徑與行數：它的英文半邊會被整份取代，而它的 twin 會在同一次執行中跟著更新。

- **寫出 design pair 的英文半邊**——`{output dir}\{app name}-RSDC.md`：
  - **寫出 design template 承載的每一節，依它的順序，而它沒有的一節都不寫；它標為 Optional、而 app 沒有內容可寫的一節，照 design template 所說的寫。**
    **design template** 擁有那個形狀；在這裡憑空發明的一節，會是下一個 app 不會有的一節，而被跳過的一節，會是讀者會去找的一節。
  - **從 design template 取來的每一個句子，都照 template 的原文一字不改。**
    **chinese skill** 只有在兩者完全相同時，才把那一行視為與 template 共有，也只有那時才照抄 template 的 twin 對它的寫法；在這裡改寫過的一行會被重新翻譯，兩個 app 的 twin 就會把同一條規則寫成兩種說法。
  - **其他每一句都依 STE rules 寫，並照 design template 所說填寫 header note。**
    你填入 placeholder 的一行也依 **STE rules** 寫，一行一句。
    `Technical words:` 行只列這份文件用到的技術用語，取代 template 自己的那些。
  - **在檔頭引用區連到 design template，並記下它。**
    英文半邊在檔頭引用區、design template 所說的位置帶著 `> [[RSDC-App-tmp]]`；寫好之後，用 **dependency checker** 記下它，並傳入 workspace 的 `config.yaml`：放在另一個 workspace 的 design pair 要靠它才找得到 template。
    **chinese skill** 會把檔頭引用區原樣抄進 twin，並透過那一行找到 template 的 twin；template 日後改了，也會顯示為一項改動。
    用同樣的方式記下 `[[ASD-STE100_ISSUE9.pdf]]` 與 `[[ste-custom]]`，每個連結一條指令，因為 `--target` 只收一個連結。
    - 範例：`{python} {skillGroups.common}/scripts/depends_on.py record "{output dir}/{app name}-RSDC.md" --target "[[RSDC-App-tmp]]" --config config.yaml`
  - **每一個人與每一個外部 system 都照 Step 2 定下的名稱命名**，在 Terminology 與 Artifact Types 裡：view `SystemContext` 顯示的就是這些名稱。
  - **每一個 view 都從 view files 裡它的檔案原樣嵌入**，放在 **design template** 給它的 mermaid block 裡：view `SystemContext` 放在 System Context，view `Containers` 放在 Containers，Components 裡每一個有 components 的 container 一個小節，嵌入它的每一個 Component view。
    每一個 mermaid block 只寫 `{VIEW:<key>}` 這一行，代表 view `views\structurizr-<key>.mmd`；英文半邊寫好之後，由 **View Embedder** 放進 view 檔。
    不要畫圖，也不要改圖。
  - Core Component Responsibilities 裡，給每一個 component 它在 **C4 model** 的 `source` 所寫的檔案，以及畫出它的 Component view；Execution Flow 裡，給使用者能啟動的每一個流程它在 **C4 model** 的 dynamic view 的 key。
  - 在 Coding 部分為 Specification 的每條規則給一項 **verification obligation**，讓每一個 **component** 都至少出現在一項裡，尚未證明的主張標 *not verified*——這些列是這個 app 對「已證明」將會擁有的唯一定義，沒有任何一列提到的規則，就沒有任何東西會檢查它。
    只有執行中的頁面才能證明的主張，除非 **requirements record** 引用了有人在頁面上看到的東西，否則標 *not verified*：這個 skill 從來不啟動 app。
  - **Presentation contract 的八個問題，全部作答。**
    某個 app 完全可以正當地回答「沒有這回事」；留白的才是缺口，而其中「收窄檢視後，畫面上的計數與下一個動作的作用範圍是否一致」是最常答成「否」的那一題。
  - **填寫 capability coverage 表，並對它跑兩個方向的檢查。**
    有一列卻找不到對應規則，那個能力就是沒有人同意過的。
    **授予型**規則沒有對應的列，就是一條沒有入口的規則——但**約束型**規則本來就沒有入口，期待它有會產生誤報。
  - 存檔前拿 **RSDC standard** 核對寫好的各章：Requirements 裡沒有技術、Specification 裡除了 caller 使用的介面之外沒有 component、Design 裡沒有程式庫，也沒有任何一節向後取用。
  - 把 **requirements record** 顯示出是辛苦學到的每一條規則寫下來，**連同教會它的那次失敗**。
    一條附著理由的規則，能活過下一次重寫。
  - 守住 **MUST FOLLOW** 裡那條單向規則：文件在不指名這個 skill、執行它的那一方或任何工具的情況下陳述它們的權威。
    寫「這個 app 解析」而不是「那個工具寫了」。

- **把每一個 view 放進英文半邊**，用 **View Embedder**，從 **view files**：
  - 範例：`{python} {skillGroups.common}/scripts/embed_views.py --doc "{output dir}/{app name}-RSDC.md" --views "{app dir}/docs/c4/views"`
  - 它以 1 結束時，什麼都沒寫：修正它在英文半邊中指出的每一個 placeholder，再執行一次。
  - 它以 2 結束時，英文半邊或 **view files** 不在你給的路徑：修正路徑，再執行一次。

- **對英文半邊與 C4 model 執行 RSDC Checker**，並修正英文半邊，直到沒有任何一項檢查失敗。
  加上 `--c4` 時，它也拿英文半邊比對 **C4 model**，如 [check_rsdc.md]({skillGroups.common}/scripts/check_rsdc.md) 的規則 37 到 41 所說。
  加上 `--work-dir` 時，它比對的 **C4 model** 的 export 留在 Working Dir 的 `c4-export/`。
  讀每一則警告，要嘛修正英文半邊，要嘛讓那則警告留著並寫明理由。
  推導漏掉的東西——漏寫的一節、留下的 placeholder——在這裡被抓到，趕在英文半邊被翻譯之前。
  `--forbid` 給出 **design pair** 不可以有的每個名稱：本 skill、執行它的 skill，以及工具。
  - 範例：`{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "{output dir}/{app name}-RSDC.md" --c4 "{app dir}/docs/c4/workspace.dsl" --work-dir "checkpoints/gen-rsdc-app/{yymmdd}.{N}" --forbid gen-rsdc-app --forbid imp-app --forbid check_rsdc.py --forbid structurizr`

- **把英文半邊改成 STE**，依據 **RSDC Checker** 的 STE 檢查印在 Working Dir 的 `ste\{app name}-RSDC.txt` 裡的內容：
  - 為那個檔裡的每一個 `[FAIL]` 修正英文半邊。
  - 把每一個未核准的字換成那個檔給的核准字；那個字不合用時，就把句子重寫。
  - 只照 **STE rules** 允許的方式把字放進 `Technical words:` 行。
  - 原樣照抄自 **design template** 的每一行保持原樣，連同它的用字警告。
  - 再執行一次 **RSDC Checker**，直到 STE 檢查通過。
    只有用字警告可以留下，並附上原因：例如一個沒有同義核准字的字。

- 存下 `step_3.yaml`，內容為這個 step 發現的東西，在這次執行結束時交回：**components**，連同每一個的原始碼住在哪裡、以及提到它的主張；**findings**；每一項缺陷，連同記錄它的那一節；嵌入的每個 view 的 key，連同它的那一節；**RSDC Checker** 對英文半邊的 verdict，連同每一則留著的警告和它的理由；以及它的 STE 檢查的 verdict，連同 `steLeft`：留下的每一個 `[FAIL]`，以及這個 skill 寫的一行裡留下的每一個用字警告，連同它的行號與原因。
  以 **step saver** 更新 run record，它也以 `--set` 與 `--json` 寫出 `step_N.yaml`。

## Step 4 - Have chinese Write the Twin

- 對 Step 3 寫出的英文半邊執行 **chinese skill**，把路徑交給它：

  ```
  /chinese
  {output dir}\{app name}-RSDC.md
  ```

  - 它在旁邊寫出 `{app name}-RSDC-tw.md`，並回報它翻譯了整份 twin 還是只翻譯改了的部分，以及它的 parity 結果。
  - 把它問的每一個問題——要不要覆寫 twin、要不要 commit 這一對——轉給 caller，或者，當執行這個 skill 的是另一個 skill 時，轉給它把問題轉交的那個人；一起 commit 的一對，才讓下一次執行只翻譯改了的部分。

- 這裡什麼都不翻譯，**chinese skill** 執行時也不改英文半邊——它把它的來源當成唯讀。
  它回報的英文半邊缺陷，等它結束之後才修正，然後再執行一次 **chinese skill**。
  它在翻譯之前就回報這樣的缺陷時（例如它的 Step 1 碰到舊式的 placeholder），讓它停在那裡：修正英文半邊，對它再跑一次 Step 3 的 **RSDC Checker** 與 STE 檢查，然後再執行一次 **chinese skill**。
  把 Working Dir 的目錄 `englishFix-{K}` 當成 `--work-dir` 給 **RSDC Checker**，這樣它不會蓋掉 `step_3.yaml` 指向的 export 與 STE 輸出。
  - 範例：`{python} {skillGroups.common}/scripts/save_step.py --skill gen-rsdc-app --run {yymmdd}.{N} --next-k "englishFix-{K}/"` 給出 `{K}`。
  記下每一項修正與再跑一次的檢查的 verdict，在這一步最後存 `step_4.yaml` 時寫進它的 `englishFixes`；`step_3.yaml` 維持 Step 3 寫的樣子，因為每一個 step file 只放它自己那一步的輸出。
  在那之前不要用 `--append` 存 `englishFixes`：最後那次存檔會重寫 `step_4.yaml`，較早的項目就不見了。

- **拿 twin 對照英文半邊檢查**，在 **chinese skill** 結束之後，用 **RSDC Checker** 的 `--tw` 與 `--keep`：
  - 範例：`{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "{output dir}/{app name}-RSDC.md" --tw "{output dir}/{app name}-RSDC-tw.md" --keep "{skillGroups.common}/references/tw-keep-english.md" --forbid gen-rsdc-app --forbid imp-app --forbid check_rsdc.py --forbid structurizr`
  - 把它印出的東西存到 Working Dir 的 `rsdc-check-tw.txt`。
  - 透過 **chinese skill** 補上每一個 `[FAIL]`，絕不在 twin 裡手動改：起於英文半邊的錯，就在英文半邊改；翻譯的錯，就刪掉 twin，下一次執行 **chinese skill** 會整份建出它。
    然後再執行一次 **chinese skill** 與這項檢查，並把它問的要不要 commit 這一對的問題再交給 caller。
  - 讀每一個 `[WARN]`，並指名不是這次執行造成的每一個。
    這次執行造成的每一個，用 `/chinese {output dir}/{app name}-RSDC.md run step 3` 補上：它的 parity check 指出那些行，由 **chinese skill** 在 twin 裡修正，所以不會為了一個 warning 刪掉 twin。

- **交回寫了什麼**，讓執行這個 skill 的一方記錄。
  以這次執行的 Run Number 整份寫出 **handoff file** `handoff\gen-rsdc-app\{yymmdd}.{N}.md`；**c4 skill** 回報的東西從 `step_1.yaml` 讀，**context names** 從 `step_2.yaml` 讀，Step 3 發現的東西從 `step_3.yaml` 讀。
  這一步的 `englishFixes` 有項目時，**RSDC Checker** 與它的 STE 檢查的 verdict 從它的最後一項取，因為英文半邊在 Step 3 之後改過。
  它包含：
  - **design pair** 作為兩個連結，附上它的兩個半邊是以哪些章節計數比對過的；
  - **C4 model** 與 **view files** 作為兩個連結，附上 **c4 skill** 那次執行的 Run Number，以及 deployment 從哪裡來；
  - **context names**，使用者改了的每一個附上它在 **C4 model** 裡原本的名稱；
  - 一張 **Components** 表，欄位為 **Component**（它在 design pair 裡的名字）、**File**（它的原始碼在 **app dir** 裡住在哪裡）與 **Obligations**（提到它的那些 **verification obligations** 的主張，尚未證明的每一項標 *not verified*）；
  - 一張 **Findings** 表，欄位為 **Asked for**（那筆 **requirements record**，沒有時則是 `—`）、**What the code does** 與 **Recorded as**（現在承載它的那一節）；
  - 推導中發現的每一項缺陷，附上記錄它的那一節；
  - **RSDC Checker** 對英文半邊發現了什麼：它的 verdict，以及每一則留著的警告和它的理由；
  - 它的 STE 檢查對英文半邊發現了什麼：它的 verdict，以及留下的每一個用字警告，連同它的行號與原因；
  - **chinese skill** 回報了什麼：它翻譯了整份 twin 還是只翻譯改了的部分、它的 parity 結果，以及這一對有沒有被 commit；
  - 以及沒有任何程式碼改動，只留下 Structurizr local 在跑：它的 URL、它的伺服器的 PID，以及 `kill <pid>` 會停掉它，Windows 上則是 `Stop-Process -Id <pid>`。

- 存下 `step_4.yaml`，內容為：**chinese skill** 回報了什麼——它翻譯了整份 twin 還是只翻譯改了的部分、它的 parity 結果，以及這一對有沒有被 commit——以一個 `--json` 值給的 `englishFixes`，英文半邊的每一項修正與再跑一次的檢查的 verdict，或空的清單；`rsdc-check-tw.txt` 的路徑與其中 **RSDC Checker** 的 verdict，以及 **handoff file** 的路徑。

- 以 **step saver** 更新 run record，加上 `--last`，因為它是最後一個 step。

- 依 **MUST FOLLOW** 所說，顯示 **handoff file** 與 run record 的路徑。
