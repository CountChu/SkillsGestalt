---
name: reduce-md
description: >-
  逐行標記一份 Markdown 檔的每一行能不能刪，附上已經給出它的地方與一個 confidence，並以兩個 command 刪掉使用者勾選的行。mark command 以一個 script 列出這些行與它們的 candidate source，請多個子 agent 一個 part 接一個 part 地標記這些行，並開啟一個 review page，讓使用者在上面勾選要刪的行，一個本機的 review server 保存勾選。接著 cut command 刪掉勾選的行，請 chinese skill 修改 twin，執行各項檢查，並只在使用者答應後 commit。每個 step 存一份 step file，run record 記下這次執行的每一個 command。它只標記文字行與清單行，從不標記標題、fenced block、表格、frontmatter 或 header quote。在 skill 的 SKILL.md 或 README.md 中，它不刪 template 也有的行。用它把一份 SKILL.md、一份 rule doc 或一份 README 變短，例如 /reduce-md imp-app/SKILL.md mark，再 /reduce-md imp-app/SKILL.md cut。
---

本文件為 [SKILL.md](SKILL.md) 的繁體中文版。
任一份改了某節，另一份必須在同一次執行中一起改。

# TERMINOLOGY

- **Run Number** — 一次執行的編號 `{yymmdd}.{N}`。
- **Working Dir** — 一次執行所用的目錄，存放這次執行所有的 working data：它的 step file、資料檔與暫存檔。
- **Checkpoint Dir** — 位於 workspace 根目錄 `checkpoints\` 中的 Working Dir。
- **Step file** — Working Dir 中的 `step_{N}.yaml`。
- **Run record** — 記錄一次執行的 prompt、AI model、時間與結果的檔案。

# DEDICATED TERMINOLOGY

- **target file** — prompt 指名的 Markdown 檔，寫成 `<skill>/<file>` 或 workspace 中的一個路徑。
- **twin** — **target file** 旁邊的 `-tw.md`，若有的話。
- **markable line** — **target file** 中是文字或清單項目的一行。
  空行、標題、fenced block 的一行、表格的一列、frontmatter 的一行與 header quote 的一行，都不是 markable line。
- **list item** — 清單中的一個項目，連同它下方縮排比它第一行更深的各行。
  **list item** 的第一行常以一句粗體句子開頭。
- **part** — 兩個標題之間約 120 行的一段，由一個子 agent 標記。
- **lines.json** — Working Dir 中的行清單：每一個 **markable line**，附上它的行號、文字、**list item** 與 **part**，以及 **target file** 指名的檔案。
- **template line** — skill 的 `SKILL.md` 或 `README.md` 中，它的 template `SKILL-tmp.md` 或 `README-tmp.md` 也有的 **markable line**。
  template 的 placeholder，例如 `{SKILL_NAME}`，可以對上任何文字。
- **line mark** — 一個 **markable line** 的結果：
  - `cut-restated`：一次執行會讀的某個地方已經給出相同的規則。
  - `cut-enforced`：有 script 或 hook 擋下這個錯誤，所以 agent 不可能做錯。
  - `cut-idle`：這一行不改變 agent 所做的事。
  - `keep-rule`：沒有其他地方給這次執行的規則。
  - `keep-reason`：幫助 agent 判斷邊界情況的理由。
  - `keep-example`：agent 需要的例子。
  - `fix-conflict`：這一行與另一行說的是兩件不同的事。
- **confidence** — 一個 **line mark** 有多確定：`high`、`medium` 或 `low`。
- **marks file** — Working Dir 中的 `marks-<n>.json`：**part** `<n>` 每一個 **markable line** 的 **line mark**，附上它的來源與 **confidence**。
- **review.html** — Working Dir 中的審查頁面：每一個 **markable line**，附上它的 **line mark**、來源與 **confidence**，以及每一個可以刪的行的勾選框。
- **review-status.json** — 使用者在 **review.html** 上設下的勾選，在 Working Dir 中。
- **command** — prompt 第 3 行的那個字：`mark` 或 `cut`。
- **`mark`** — 列出 **markable lines**、標記它們並做出 **review.html** 的 **command**。
- **`cut`** — 刪掉使用者在先前一次 `mark` 的 **review.html** 上勾選的行、請人修改 **twin**、執行檢查，並在使用者答應後 commit 的 **command**。

# CONFIGURATION

- **list_lines.py** — `{skillGroups.common}\skills\reduce-md\scripts\list_lines.py`。
- **make_review.py** — `{skillGroups.common}\skills\reduce-md\scripts\make_review.py`。
  `build` 從 **marks files** 做出 **review.html**，`selections` 顯示 **review-status.json** 中的勾選，`runs` 顯示一份 **target file** 的各次執行與它們的狀態。
- **review_server.js** — `{skillGroups.common}\skills\reduce-md\scripts\review_server.js`，在 port 8793。
  它在 `http://127.0.0.1:8793/` 提供 workspace 的每一個 **review.html**，並寫出 **review-status.json**。
- **apply_cuts.py** — `{skillGroups.common}\skills\reduce-md\scripts\apply_cuts.py`。
- **chinese/SKILL.md** — `{skillGroups.common}\skills\chinese\SKILL.md`。
- **run_skill_checks.py** — `{skillGroups.common}\scripts\run_skill_checks.py`。
- **commit_own.py** — `{skillGroups.common}\scripts\commit_own.py`。
- **check_md_style.py** — `{skillGroups.common}\scripts\check_md_style.py`。
- **tw-keep-english.md** — `{skillGroups.common}\references\tw-keep-english.md`。

- **Working Dir** — Checkpoint Dir，`checkpoints\reduce-md\{yymmdd}.{N}\`。

- **Run record** — `database\skill-runs\reduce-md\{yymmdd}.{N}.yaml`。
- **save_step.py** — `{skillGroups.common}\scripts\save_step.py`。

# MUST FOLLOW

- 逐一執行 workflow 的每個 step，並顯示每個 step 的編號。
- **save_step.py** 取得 Run Number、寫出 step file 並更新 run record，如 [save_step.md]({skillGroups.common}/scripts/save_step.md) 所說。
- **Step 0 寫出 run record 之後，若某個 step 讓這次執行停下，那個 step 先執行 save_step.py，加上 `--stopped` 與原因。**
  沒有 step file 的 skill，save_step.py 只更新 run record。
- 一次執行的 Working Dir，遵守 [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md)。
- **一次執行的資料檔是 lines.json、marks file 與 review.html，都在 Working Dir 中。**
  它們不是 step file。
- **Working Dir 中的每個檔案只有一個寫入它的 step。**
  做出某個資料檔的 step 寫出整份檔案，也只有那個 step 修改它。
  後續做出決定的 step，把決定寫進它自己的 step file。
  後續 step 的決定取代該檔案中的資料時，這條規則也適用。
  沒有一個 step 寫 **review-status.json**：只有 **review_server.js** 寫它。
- 若有多於一個 step 寫進同一份資料檔，第一個 step 再次執行時，會抹掉其他 step 的資料。
  例如，修正剖析器會再寫出整份檔案。
  這會抹掉所有後續 step 的結果，而且沒有訊息告訴你。
- **Step 0 到 3 不修改 target file 或它的 twin。**
  Step 4 只刪除使用者勾選的行，只有在使用者於對話中同意時才修改 `fix-conflict` 的一行，並且只為了檢查的 `[FAIL]` 修正其他行。
- **每一個 `cut-restated` 與 `cut-enforced` line mark 都以一份檔案與一行給出它的來源。**
  沒有來源的 **line mark** 是 `keep-rule`。
  只有人在規則改變時才讀的地方，例如執行不會讀的 rule doc，不算 `cut-restated` 的來源。
- **只在使用者答應後 commit，用 commit_own.py，而且只 commit 這次執行的檔案。**
- **在 skill 停止之前，顯示 run record 的路徑。**
  只顯示這個路徑，不要顯示它的內容。
  把這個路徑寫成點一下就能開啟的 Markdown 連結。
  不要寫成 inline code 或純文字。
  - 用從 workspace 起算的連結目標。
    以正斜線作為其中的分隔符號。
    例如：`[{yymmdd}.{N}.yaml](database/skill-runs/reduce-md/{yymmdd}.{N}.yaml)`。
  - 每一個 **command** 都要這樣做。
    若執行在寫出 run record 之前就停止，就不顯示路徑，並告訴使用者它停在哪裡。

# Prompt Examples


## Prompt 1

```
/reduce-md
imp-app/SKILL.md
mark
```

## Prompt 2

```
/reduce-md
imp-app/SKILL.md
cut
```

## Prompt 3

```
把 imp-app 的 SKILL.md 逐行看哪些可以刪，開 review page 給我勾
```

## Prompt 4

```
/reduce-md
imp-app/SKILL.md
cut
261213.2
```


# Workflow

**command 安排這次執行的路由。**
Step 0 永遠執行。
`mark` command 執行 Step 1 到 3，`cut` command 執行 Step 4。

## Step 0 - Warmup

- 找出 `{python}`，也就是 workspace 根目錄的 `.venv` 裡的 Python。
  macOS 與 Linux 上它是 `.venv/bin/python`，Windows 上是 `.venv\Scripts\python.exe`。
  後面 step 的每個 script 都以 `{python}` 執行。
  每個指令都在新的 shell 裡執行，新的 shell 不會沿用另一個指令啟動的 `.venv`。
  workspace 沒有 `.venv` 時，停下來。
  請使用者照 `common` skill group 的 forge-setup.md 第 3 步建立它。

- 讀取 [config.yaml](config.yaml)，也就是 workspace 根目錄的設定檔，並找出這個值：
  - **`skillGroups`**：從群組名稱到其 skills 根目錄的對應表。
    本 skill 的目錄是 `{skillGroups.common}\skills\reduce-md\`。
  - 把本 `SKILL.md` 中的每一個 `{skillGroups.common}`，換成你找到的值。
    指令中與每一個連結目標中也要這樣做。
  - 如果 `config.yaml` 不存在，或缺少某個必要的鍵，就停止，並請使用者提供。

- 執行 workflow 之前，確認下列 script 與檔案都在。
  - `{skillGroups.common}\skills\reduce-md\scripts\list_lines.py`
  - `{skillGroups.common}\skills\reduce-md\scripts\make_review.py`
  - `{skillGroups.common}\skills\reduce-md\scripts\review_server.js`
  - `{skillGroups.common}\skills\reduce-md\scripts\apply_cuts.py`

- prompt 符合 **Prompt Examples** 中的某一個例子。
  解析它，並找出這些項目：
  - **target file**：Prompt 1、Prompt 2 與 Prompt 4 的第 2 行，或 Prompt 3 指名的檔案。
    對 `<skill>/<file>`，使用 `skillGroups` 中第一個有它的群組的 `<root>\skills\<skill>\<file>`；否則，把它讀成從 workspace 根目錄起算的路徑。
    它必須是一份存在的 `.md` 檔，而且不是 `-tw.md` 檔。
    在之後的每個指令與 `step_0.yaml` 中，它的路徑都用 `/`：路徑中的 `\` 在 bash 與 zsh 會壞掉。
  - **command**：Prompt 1、Prompt 2 與 Prompt 4 的第 3 行。
    像 Prompt 3 這樣的 prompt，要 review page 時是 `mark`，要刪掉勾選的行時是 `cut`。
  - **Run Number**：`cut` 的 Prompt 4 第 4 行，若有的話。

- 若缺少必要的輸入，請使用者提供。

- 對 `mark`：
  - 找出 **target file** 的 **twin**，以及 **target file** 在某個 skill 中時，持有它的 skill。
  - 以 **save_step.py** 取得 Run Number 並寫出 run record：`{python} {skillGroups.common}/scripts/save_step.py --skill reduce-md --new-run --prompt "<canonical skill invocation>" --model "<model>"`。
  - 儲存 `step_0.yaml`，以 `target` 存 **target file**、以 `twin` 存它的 **twin**，並存它的 skill、canonical skill invocation 與 Run Number。
  - 以 **save_step.py** 更新 run record。

- 對 `cut`：
  - 以 **make_review.py** 找出 **target file** 的各次執行：`{python} {skillGroups.common}/skills/reduce-md/scripts/make_review.py runs --file <target file>`。
    它以 JSON 顯示這些執行，新的在前，每一次附上它的 `state`：`started`、`listed`、`marked`、`page made` 或 `cut`。
    停下來的 `cut` 不改變它那次執行的狀態。
  - 使用 prompt 第 4 行給的那次執行，否則用第一個狀態為 `page made` 的執行。
    那次執行的狀態必須是 `page made`：它有 **review.html**，而且沒有一次 `cut` 在其中完成。
  - 沒有相符的執行時，停下來，請使用者先執行 `mark` command，例如：
    `/reduce-md`、`<target file>` 與 `mark`，分成三行。
  - 不取得新的 Run Number，也不儲存 `step_0.yaml`。
    `cut` 接續它那次 `mark` 的執行，使用相同的 Run Number 與 Working Dir。
    從那次執行的 `step_0.yaml` 讀出 **twin** 與 skill。
  - 顯示 Run Number，並前往 Step 4。


## Step 1 - List the Lines

- 以 `--file` 與 `--run` 引數執行 **list_lines.py**。
  - 例如：`{python} {skillGroups.common}/skills/reduce-md/scripts/list_lines.py --file skill-groups/common/skills/imp-app/SKILL.md --run {yymmdd}.{N}`

- 這個 script：
  1. 找出每一個 **markable line**、它的 **list item**，以及它上方的標題。
  2. 在標題處把檔案分成多個 **parts**，每個 part 約 120 行，而且絕不在一個 **list item** 之中切開。
  3. 找出 **target file** 在連結或 inline code 中指名、而且存在的檔案。
  4. 為每一個 **template line** 寫出它對上的 template 行，寫成 `<template>:<line>`。
  5. 把結果存成 Working Dir 中的 **lines.json**，並顯示行數、**list item** 數、**part** 數與 **template line** 數。

- 儲存 `step_1.yaml`，內含 **markable lines** 與 **template lines** 的數目、各個 **parts** 及其第一行與最後一行，以及 **target file** 指名的檔案。

- 以 **save_step.py** 更新 run record。


## Step 2 - Mark the Lines

- 讀取 Step 1 存在 Working Dir 中的 **lines.json**。

- 為每一個 **part** 啟動一個子 agent，同時最多 8 個，並給每一個：
  - **target file**、**lines.json** 與它的 **part** 的編號；
  - 每一種 **line mark** 與 **confidence** 的定義，如 **DEDICATED TERMINOLOGY** 所給；
  - 它要寫的 **marks file** 的路徑，Working Dir 中的 `marks-<n>.json`。

- 這些規則適用於每一個子 agent：
  - 讀整份 **target file**，而不只是那個 **part**，因為規則常在某個 step 與 `# MUST FOLLOW` 之間重述。
  - 某一行指向 **target file** 指名的檔案時，讀那些檔案；說某個 script 擋下某個錯誤之前，先讀那個 script 的程式碼。
  - 給該 **part** 的每一個 **markable line** 一個 **line mark**，不給其他行 **line mark**。
  - 以 `<file>:<line>` 給每一個 `cut-restated` 與 `cut-enforced` **line mark** 它的來源。
    給 `fix-conflict` **line mark** 它不同意的那一行。
  - 某一行只有一半被重述時，給 `medium` 或 `low`，並在 note 中說明原因。
  - 一行定義了一個粗體 term，而 **target file** 的另一行還在用它時，給這一行 `keep-rule`：刪了它，那個 term 就沒有定義。
  - 標記 **template line** 和其他行一樣，並在 note 寫出它的 template 行：這個 **line mark** 告訴你 template 能不能刪掉這一行。
  - 把 **marks file** 寫成 `{"line": N, "mark": "...", "source": "...", "confidence": "...", "note": "..."}` 的 JSON 清單。
    不要修改其他檔案。
  - 每一個 note 都用繁體中文寫，因為使用者在 **review.html** 上讀它。
    路徑、**line mark**、程式碼與 [tw-keep-english.md]({skillGroups.common}/references/tw-keep-english.md) 的每一個 term 保留英文。

- 每個子 agent 停止時，確認它的 **marks file** 存在。
  對沒有 **marks file** 的 part，再啟動一次它的子 agent。

- 儲存 `step_2.yaml`，內含各個 **marks files** 與每一種 **line mark** 的數目。

- 以 **save_step.py** 更新 run record。


## Step 3 - Make the Review Page

- 以 **make_review.py** 做出 **review.html**：`{python} {skillGroups.common}/skills/reduce-md/scripts/make_review.py build --run {yymmdd}.{N}`。
  - 結束碼 `0`：它寫出了頁面，並顯示每一種 **line mark** 的數目。
  - 結束碼 `1`：某個 **marks file** 沒有給它的 **part** 的每一個 **markable line** 一個正確的 **line mark**，**make_review.py** 為每個問題顯示一行 `[FAIL]`。
    把這些問題交給該 **part** 的子 agent，並再執行這個指令，直到它的結束碼是 `0`。
  - 結束碼 `2`：**make_review.py** 無法讀取某個檔案。
    顯示錯誤，然後停止。

- **review.html** 勾選每一個 `high` **confidence** 的 `cut-*` 行，不勾選 `medium` **confidence** 的 `cut-*` 行。
  使用者不能勾選 `low` **confidence** 的行或 `keep-*` 行。
  勾選一個 **list item** 的第一行，也會勾選它下方的各行。
  使用者不能勾選 **template line**，也不能勾選下方有 **template line** 的 **list item** 的第一行，因為這一行要先從 template 刪，再從每個 skill 刪。
  頁面在頂端列出每一個 `cut-*` 的 **template line**，附上它的 template 行。
  一個 **list item** 的下方有 `fix-conflict` 行或 `keep-*` 行時，使用者不能勾選它的第一行，因為勾選它會刪掉那一行。
  一個 `cut-restated` 或 `cut-enforced` 行在 **target file** 中的每一個出處，以及那些出處的每一個出處，都被這次刪除帶走時，它就失去它的規則；在另一個檔案中的出處算是留下。
  頁面一開始不勾選這種行：在它的各行中，留下之後剩下最少這種行的那一行留下，接著是 `# MUST FOLLOW` 中的那一行，沒有時是 TERMINOLOGY 一節中的那一行，再沒有時是前面的那一行。
  使用者勾選出這種行時，頁面把它的各行標成紅色，並在頂端列出它們。
  它把每一個 `fix-conflict` 行列在一份自己的清單中，附上它不同意的那一行。
  點一行的行號，或點一個 `<file>:<line>` 來源，會在頁面底部的面板中顯示那個檔，並跳到那一行。

- **確認 review_server.js 在執行。**
  它提供啟動它時所在的 workspace 根目錄之下 `checkpoints/reduce-md` 中的每一個 **review.html**。
  `node --version` 無法運作時，告訴使用者，並給出 review.html 的路徑，而不是它的連結。
  - 找出 review_server.js 是否在執行：`node {skillGroups.common}/skills/reduce-md/scripts/review_server.js --probe`。
  - 結束碼 `0`：review_server.js 在執行。
    確認它顯示的根目錄是本 workspace 的 `checkpoints/reduce-md`。
    若不是，告訴使用者，並給出 review.html 的路徑，而不是它的連結。
  - 結束碼 `1`：port 8793 上沒有程式。
    在背景啟動 review_server.js，然後再做一次 probe。
    在 macOS 與 Linux 上，執行 `nohup node {skillGroups.common}/skills/reduce-md/scripts/review_server.js > /dev/null 2>&1 &`。
    在 PowerShell 中，執行 `Start-Process node -ArgumentList '{skillGroups.common}/skills/reduce-md/scripts/review_server.js' -WindowStyle Hidden`。
  - 結束碼 `2`：另一個程式使用 port 8793。
    告訴使用者，並給出 review.html 的路徑，而不是它的連結。

- 以 Markdown 連結顯示 review.html 的連結 `http://127.0.0.1:8793/{yymmdd}.{N}/`，沒有 review_server.js 在執行時則顯示它的路徑。
  agent 有瀏覽器面板時，也在那裡開啟這個連結。

- 請使用者勾選要刪的行，然後執行 `cut` command。
  把這個指令顯示成三行的區塊：`/reduce-md`、prompt 所給的 **target file**，以及 `cut`。

- 儲存 `step_3.yaml`，內含 **review.html** 的路徑與它的連結。

- 以 **save_step.py** 更新 run record，加上 `--last`，因為這是 `mark` command 的最後一個 step。
  `mark` command 在這裡結束，它不是讓這次執行停下。

- 以 Markdown 連結顯示 run record 的路徑。


## Step 4 - Cut the Lines and Commit

- 只有 `cut` command 才做這個 step。

- 以 **make_review.py** 顯示 **review-status.json** 中的勾選：`{python} {skillGroups.common}/skills/reduce-md/scripts/make_review.py selections --run {yymmdd}.{N}`。
  它顯示每一個勾選的行、每一個 `fix-conflict` 行，以及要刪的行數。
  它也顯示它略過的每一個勾選與其原因、這次刪除會帶走其規則的每一行，以及 **apply_cuts.py** 重新編號的每一個編號項目。

- 以 **apply_cuts.py** 刪除勾選的行：`{python} {skillGroups.common}/skills/reduce-md/scripts/apply_cuts.py --run {yymmdd}.{N}`。
  - 它從 **target file** 刪除每一個勾選的行，以及每一個勾選的 **list item** 第一行下方的每一行。
  - 它拒絕不是 **markable line** 的行，以及在 Step 1 之後改過的行，這時它什麼都不改。
    這時以 `--stopped` 停下，並請使用者對 **target file** 再執行一次 `mark` command。
  - 它拒絕會帶走某一行規則的刪除，如 Step 3 所說，這時它什麼都不改。
    請使用者在 **review.html** 上對每一組取消一個勾選，再執行一次。
  - 它把刪掉一個項目之後、同一份清單中留下的編號項目重新編號。
  - 它不刪使用者不能勾選的行，例如 **template line**。
  - 它顯示它刪除的行。

- 對每一個 `fix-conflict` 行，顯示這兩行，並詢問使用者要改哪一行、怎麼改。
  只依使用者所說修改 **target file**。

- **target file** 有 **twin** 時，對 **target file** 做 **chinese/SKILL.md** 的各個 step，讓 twin 也少掉同樣的行。

- 執行 **target file** 的檢查：
  - 它在某個 skill 中時：`{python} {skillGroups.common}/scripts/run_skill_checks.py <skill>`。
  - 它不在 skill 中時：`{python} {skillGroups.common}/scripts/check_md_style.py <target file>`。
  - 顯示每一行 `[FAIL]`，並修正 **target file** 或 **twin**，直到不留任何 `[FAIL]`。

- 詢問使用者是否要 commit **target file** 與 **twin**。
  答應時，以 **commit_own.py** commit 它們，使用使用者給的 subject。

- 儲存 `step_4.yaml`，內含刪除的行、修改過的 `fix-conflict` 行、檢查的結果與 commit。

- 以 **save_step.py** 更新 run record，加上 `--prompt`、`--model` 與 `--last`，因為這是 `cut` command 的第一次儲存，也是它的最後一個 step。
  run record 的 `prompts` 多一個項目，如 [save_step.md]({skillGroups.common}/scripts/save_step.md) 的規則 4、11 與 12 所說。
  Step 4 停下來時，它加上 `--stopped` 的那次儲存就是它的第一次儲存，也要加上 `--prompt` 與 `--model`。

- 以 Markdown 連結顯示 run record 的路徑。
