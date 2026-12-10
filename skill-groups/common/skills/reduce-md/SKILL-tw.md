---
name: reduce-md
description: >-
  逐行標記一份 Markdown 檔的每一行能不能刪，附上已經給出它的地方與一個 confidence，並開啟一個 review page，讓使用者在上面勾選要刪的行。一個 script 列出這些行與它們的 candidate source，多個子 agent 一個 part 接一個 part 地標記這些行，一個本機的 review server 保存勾選。接著本 skill 刪掉勾選的行，請 chinese skill 修改 twin，執行各項檢查，並只在使用者答應後 commit。它只標記文字行與清單行，從不標記標題、fenced block、表格、frontmatter 或 header quote。在 skill 的 SKILL.md 或 README.md 中，它不刪 template 也有的行。用它把一份 SKILL.md、一份 rule doc 或一份 README 變短，例如 /reduce-md imp-app/SKILL.md。
---

本文件為 [SKILL.md](skill-groups/common/skills/reduce-md/SKILL.md) 的繁體中文版。
任一份改了某節，另一份必須在同一次執行中一起改。

# TERMINOLOGY

- **`run step N`** — prompt 結尾的一個選擇子，指出一個 step。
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
- **item** — 一個清單項目，連同它下方縮排比它第一行更深的各行。
  **item** 的第一行常以一句粗體句子開頭。
- **part** — 兩個標題之間約 120 行的一段，由一個子 agent 標記。
- **candidate source** — 已經能給出某一行之規則的地方：同一份檔案中的一行，或 **target file** 指名的一份檔案，例如 rule doc 或 script。
- **lines.json** — Working Dir 中的行清單：每一個 **markable line**，附上它的行號、文字、**item** 與 **part**，以及 **target file** 指名的檔案。
- **template line** — skill 的 `SKILL.md` 或 `README.md` 中，它的 template `SKILL-tmp.md` 或 `README-tmp.md` 也有的 **markable line**。
  template 的 placeholder，例如 `{SKILL_NAME}`，可以對上任何文字。
- **mark** — 一個 **markable line** 的結果：
  - `cut-restated`：一次執行會讀的某個地方已經給出相同的規則。
  - `cut-enforced`：有 script 或 hook 擋下這個錯誤，所以 agent 不可能做錯。
  - `cut-idle`：這一行不改變 agent 所做的事。
  - `keep-rule`：沒有其他地方給這次執行的規則。
  - `keep-reason`：幫助 agent 判斷邊界情況的理由。
  - `keep-example`：agent 需要的例子。
  - `fix-conflict`：這一行與另一行說的是兩件不同的事。
- **confidence** — 一個 **mark** 有多確定：`high`、`medium` 或 `low`。
- **marks file** — Working Dir 中的 `marks-<n>.json`：**part** `<n>` 每一個 **markable line** 的 **mark**，附上它的來源與 **confidence**。
- **review.html** — Working Dir 中的審查頁面：每一個 **markable line**，附上它的 **mark**、來源與 **confidence**，以及每一個可以刪的行的勾選框。
- **review-status.json** — 使用者在 **review.html** 上設下的勾選，在 Working Dir 中。

# CONFIGURATION

- **list_lines.py** — `{skillGroups.common}\skills\reduce-md\scripts\list_lines.py`。
- **make_review.py** — `{skillGroups.common}\skills\reduce-md\scripts\make_review.py`。
  `build` 從 **marks files** 做出 **review.html**，`selections` 顯示 **review-status.json** 中的勾選。
- **review_server.js** — `{skillGroups.common}\skills\reduce-md\scripts\review_server.js`，在 port 8793。
  它在 `http://127.0.0.1:8793/` 提供 workspace 的每一個 **review.html**，並寫出 **review-status.json**。
- **apply_cuts.py** — `{skillGroups.common}\skills\reduce-md\scripts\apply_cuts.py`。
- **chinese/SKILL.md** — `{skillGroups.common}\skills\chinese\SKILL.md`。
- **run_skill_checks.py** — `{skillGroups.common}\scripts\run_skill_checks.py`。
- **commit_own.py** — `{skillGroups.common}\scripts\commit_own.py`。

- **Working Dir** — Checkpoint Dir，`checkpoints\reduce-md\{yymmdd}.{N}\`。

- **Run record** — `database\skill-runs\reduce-md\{yymmdd}.{N}.yaml`。
- **save_step.py** — `{skillGroups.common}\scripts\save_step.py`。
- **target file** 與 **twin** — Step 4 修改的兩份檔案。

# MUST FOLLOW

- 逐一執行 workflow 的每個 step，並顯示每個 step 的編號。
- **遵守 `run step N` 選擇子**：執行 Step N，然後停止。
  `run step 0` 開始一次新的執行。
  其他每一個 `run step N` 都接續本 skill 的上一次執行。
- **save_step.py** 取得 Run Number、寫出 step file 並更新 run record，如 [save_step.md]({skillGroups.common}/scripts/save_step.md) 所說。
- 一次執行的 Working Dir，遵守 [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md)。
- **一次執行的資料檔是 lines.json、marks file 與 review.html，都在 Working Dir 中。**
  它們不是 step file。
- **Working Dir 中的每個檔案只有一個寫入它的 step。**
  做出某個資料檔的 step 寫出整份檔案，也只有那個 step 修改它。
  後續做出決定的 step，把決定寫進它自己的 step file。
  後續 step 的決定取代該檔案中的資料時，這條規則也適用。
  沒有一個 step 寫 **review-status.json**：只有 **review_server.js** 寫它。
- 若有多於一個 step 寫進同一份資料檔，第一個 step 再次執行時，會抹掉其他 step 的資料。
  例如，修正剖析器或一次 `run step 1` 會再寫出整份檔案。
  這會抹掉所有後續 step 的結果，而且沒有訊息告訴你。
- **Step 0 到 3 不修改 target file 或它的 twin。**
  Step 4 只刪除使用者勾選的行，而只有在使用者於對話中同意時，才修改 `fix-conflict` 的一行。
- **每一個 `cut-restated` 與 `cut-enforced` mark 都以一份檔案與一行給出它的來源。**
  沒有來源的 mark 是 `keep-rule`。
  只有人在規則改變時才讀的地方，例如執行不會讀的 rule doc，不算 `cut-restated` 的來源。
- **只在使用者答應後 commit，用 commit_own.py，而且只 commit 這次執行的檔案。**
- **在 skill 停止之前，顯示 run record 的路徑。**
  只顯示這個路徑，不要顯示它的內容。
  把這個路徑寫成點一下就能開啟的 Markdown 連結。
  不要寫成 inline code 或純文字。
  - 用從 workspace 起算的連結目標。
    以正斜線作為其中的分隔符號。
    例如：`[{yymmdd}.{N}.yaml](database/skill-runs/reduce-md/{yymmdd}.{N}.yaml)`。
  - 每一次執行都要這樣做，只執行一個 step 的執行也一樣。
    若執行在寫出 run record 之前就停止，就不顯示路徑，並告訴使用者它停在哪裡。

# Prompt Examples


## Prompt 1

```
/reduce-md
imp-app/SKILL.md
```

## Prompt 2

```
/reduce-md
imp-app/SKILL.md
run step 3
```

## Prompt 3

```
把 imp-app 的 SKILL.md 逐行看哪些可以刪，開 review page 給我勾
```


# Workflow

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
  - **target file**：Prompt 1 與 Prompt 2 的第 2 行，或 Prompt 3 指名的檔案。
    對 `<skill>/<file>`，使用 `skillGroups` 中第一個有它的群組的 `<root>\skills\<skill>\<file>`；否則，把它讀成從 workspace 根目錄起算的路徑。
    它必須是一份存在的 `.md` 檔，而且不是 `-tw.md` 檔。
  - **`run step N`**：Prompt 2 的最後一行，若有的話。

- 若缺少必要的輸入，請使用者提供。

- 找出 **target file** 的 **twin**，以及 **target file** 在某個 skill 中時，持有它的 skill。

- 以 **save_step.py** 取得 Run Number 並寫出 run record：`{python} {skillGroups.common}/scripts/save_step.py --skill reduce-md --new-run --prompt "<canonical skill invocation>" --model "<model>"`。

- 儲存 `step_0.yaml`，內含 **target file**、它的 **twin**、它的 skill、canonical skill invocation 與 Run Number。

- 以 **save_step.py** 更新 run record。


## Step 1 - List the Lines

- 以 `--file` 與 `--run` 引數執行 **list_lines.py**。
  - 例如：`{python} {skillGroups.common}/skills/reduce-md/scripts/list_lines.py --file skill-groups/common/skills/imp-app/SKILL.md --run {yymmdd}.{N}`

- 這個 script：
  1. 找出每一個 **markable line**、它的 **item**，以及它上方的標題。
  2. 在標題處把檔案分成多個 **parts**，每個 part 約 120 行，而且絕不在一個 **item** 之中切開。
  3. 找出 **target file** 在連結或 inline code 中指名、而且存在的檔案。
  4. 為每一個 **template line** 寫出它對上的 template 行，寫成 `<template>:<line>`。
  5. 把結果存成 Working Dir 中的 **lines.json**，並顯示行數、item 數、part 數與 **template line** 數。

- 儲存 `step_1.yaml`，內含 **markable lines** 與 **template lines** 的數目、各個 **parts** 及其第一行與最後一行，以及 **target file** 指名的檔案。

- 以 **save_step.py** 更新 run record。


## Step 2 - Mark the Lines

- 讀取 Step 1 存在 Working Dir 中的 **lines.json**。

- 為每一個 **part** 啟動一個子 agent，同時最多 8 個，並給每一個：
  - **target file**、**lines.json** 與它的 **part** 的編號；
  - 每一種 **mark** 與 **confidence** 的定義，如 **DEDICATED TERMINOLOGY** 所給；
  - 它要寫的 **marks file** 的路徑，Working Dir 中的 `marks-<n>.json`。

- 這些規則適用於每一個子 agent：
  - 讀整份 **target file**，而不只是那個 **part**，因為規則常在某個 step 與 `# MUST FOLLOW` 之間重述。
  - 某一行指向 **target file** 指名的檔案時，讀那些檔案；說某個 script 擋下某個錯誤之前，先讀那個 script 的程式碼。
  - 給該 **part** 的每一個 **markable line** 一個 **mark**，不給其他行 mark。
  - 以 `<file>:<line>` 給每一個 `cut-restated` 與 `cut-enforced` mark 它的來源。
    給 `fix-conflict` mark 它不同意的那一行。
  - 某一行只有一半被重述時，給 `medium` 或 `low`，並在 note 中說明原因。
  - 一行定義了一個粗體 term，而 **target file** 的另一行還在用它時，給這一行 `keep-rule`：刪了它，那個 term 就沒有定義。
  - 標記 **template line** 和其他行一樣，並在 note 寫出它的 template 行：這個 mark 告訴你 template 能不能刪掉這一行。
  - 把 **marks file** 寫成 `{"line": N, "mark": "...", "source": "...", "confidence": "...", "note": "..."}` 的 JSON 清單。
    不要修改其他檔案。
  - 每一個 note 都用繁體中文寫，因為使用者在 **review.html** 上讀它。
    路徑、**mark**、程式碼與 [tw-keep-english.md]({skillGroups.common}/references/tw-keep-english.md) 的每一個 term 保留英文。

- 每個子 agent 停止時，確認它的 **marks file** 存在。
  對沒有 **marks file** 的 part，再啟動一次它的子 agent。

- 儲存 `step_2.yaml`，內含各個 **marks files** 與每一種 **mark** 的數目。

- 以 **save_step.py** 更新 run record。


## Step 3 - Review the Marks

- 以 **make_review.py** 做出 **review.html**：`{python} {skillGroups.common}/skills/reduce-md/scripts/make_review.py build --run {yymmdd}.{N}`。
  - 結束碼 `0`：它寫出了頁面，並顯示每一種 **mark** 的數目。
  - 結束碼 `1`：某個 **marks file** 沒有給它的 **part** 的每一個 **markable line** 一個正確的 **mark**，**make_review.py** 為每個問題顯示一行 `[FAIL]`。
    把這些問題交給該 **part** 的子 agent，並再執行這個指令，直到它的結束碼是 `0`。
  - 結束碼 `2`：**make_review.py** 無法讀取某個檔案。
    顯示錯誤，然後停止。

- **review.html** 勾選每一個 `high` **confidence** 的 `cut-*` 行，不勾選 `medium` **confidence** 的 `cut-*` 行。
  使用者不能勾選 `low` **confidence** 的行或 `keep-*` 行。
  勾選一個 **item** 的第一行，也會勾選它下方的各行。
  使用者不能勾選 **template line**，也不能勾選下方有 **template line** 的 **item** 的第一行，因為這一行要先從 template 刪，再從每個 skill 刪。
  頁面在頂端列出每一個 `cut-*` 的 **template line**，附上它的 template 行。
  一個 **item** 的下方有 `fix-conflict` 行或 `keep-*` 行時，使用者不能勾選它的第一行，因為勾選它會刪掉那一行。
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

- 請使用者勾選要刪的行，並在對話中寫 `done`。

- 儲存 `step_3.yaml`，內含 **review.html** 的路徑與它的連結。

- 以 **save_step.py** 更新 run record。


## Step 4 - Cut the Lines

- 只有在使用者寫 `done`，或執行 `run step 4` 時，才做這個 step。

- 以 **make_review.py** 顯示 **review-status.json** 中的勾選：`{python} {skillGroups.common}/skills/reduce-md/scripts/make_review.py selections --run {yymmdd}.{N}`。
  它顯示每一個勾選的行、每一個 `fix-conflict` 行，以及要刪的行數。
  它也顯示它略過的每一個勾選與其原因、這次刪除會帶走其規則的每一行，以及 **apply_cuts.py** 重新編號的每一個編號項目。

- 以 **apply_cuts.py** 刪除勾選的行：`{python} {skillGroups.common}/skills/reduce-md/scripts/apply_cuts.py --run {yymmdd}.{N}`。
  - 它從 **target file** 刪除每一個勾選的行，以及每一個勾選的 **item** 第一行下方的每一行。
  - 它拒絕不是 **markable line** 的行，以及在 Step 1 之後改過的行，這時它什麼都不改。
  - 它拒絕會帶走某一行規則的刪除，如 Step 3 所說，這時它什麼都不改。
    請使用者在 **review.html** 上對每一組取消一個勾選，再執行一次。
  - 它把刪掉一個項目之後、同一份清單中留下的編號項目重新編號。
  - 它不刪使用者不能勾選的行，例如 **template line**。
  - 它顯示它刪除的行。

- 對每一個 `fix-conflict` 行，顯示這兩行，並詢問使用者要改哪一行、怎麼改。
  只依使用者所說修改 **target file**。

- **target file** 有 **twin** 時，對 **target file** 做 **chinese/SKILL.md** 的各個 step。
  它只修改有改變的章節，並比對這兩份檔案。

- 執行 **target file** 的檢查：
  - 它在某個 skill 中時：`{python} {skillGroups.common}/scripts/run_skill_checks.py <skill>`。
  - 它不在 skill 中時：`{python} {skillGroups.common}/scripts/check_md_style.py <target file>`。
  - 顯示每一行 `[FAIL]`，並修正 **target file** 或 **twin**，直到不留任何 `[FAIL]`。

- 詢問使用者是否要 commit **target file** 與 **twin**。
  答應時，以 **commit_own.py** commit 它們，使用使用者給的 subject。

- 儲存 `step_4.yaml`，內含刪除的行、修改過的 `fix-conflict` 行、檢查的結果與 commit。

- 以 **save_step.py** 更新 run record，加上 `--last`，因為這是最後一個 step。

- 以 Markdown 連結顯示 run record 的路徑。
