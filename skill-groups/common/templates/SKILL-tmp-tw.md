---
name: {SKILL_NAME}
description: {SKILL_DESCRIPTION}
---

本文件為 [SKILL-tmp.md](skill-groups/common/templates/SKILL-tmp.md) 的繁體中文版。
任一份改了某節，另一份必須在同一次執行中一起改。

> [[ASD-STE100_ISSUE9.pdf]]  `2026-10-19`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-26`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：configuration file、folder、forward slash、map、model、parser、run record、run number、save、selector、step file、temp dir、writer step。

# TERMINOLOGY

- **`run step N`** — 放在 prompt 結尾、用來識別某一個 step 的選擇子。
- **Run Number** — 一次執行的編號 `{yymmdd}.{N}`。
- **Working Dir** — 一次執行所用的目錄，存放這次執行所有的 working data：它的 step 檔、資料檔與暫存檔。
- **Temp Dir** — 位於 workspace 根目錄 `temp\` 的 Working Dir。
- **Checkpoint Dir** — 位於 workspace 根目錄 `checkpoints\` 的 Working Dir。
- **Step file** — Working Dir 中的 `step_{N}.yaml`。
- **Run record** — 記下一次執行的 prompt、AI model、時間與結果的檔案。
- **Handoff file** — 一次執行為另一個 skill 產生的檔案，放在 `handoff\`。
- **MD report** — skill 寫進 workspace 的 report 目錄的 Markdown 報告，放在以該 skill 命名的資料夾中。

# DEDICATED TERMINOLOGY

- **{TERM_1}** — {TERM_1_DEFINITION}
- **{TERM_2}** — {TERM_2_DEFINITION}

# CONFIGURATION

- **{TOOL_1}** — `{TOOL_1_PATH}`。

- **Working Dir** — Temp Dir，`temp\{SKILL_NAME}\{yymmdd}.{N}\`。
- **Working Dir** — Checkpoint Dir，`checkpoints\{SKILL_NAME}\{yymmdd}.{N}\`。

- **Step saver** — `{skillGroups.common}\scripts\save_step.py`。
- **Handoff file** — `handoff\{SKILL_NAME}\{yymmdd}.{N}.md`。
- **MD report** — `{reportDir}\{SKILL_NAME}\{REPORT_FILENAME}.md`。

# MUST FOLLOW

- 逐一執行 workflow 的每個 step，並顯示每個 step 的編號。
- **遵守 `run step N` 選擇子**：執行 Step N，然後停止。
  `run step 0` 會開始一次新的執行。
  其他每一個 `run step N`，都接續本 skill 的上一次執行。
- MD report 的表頭與形狀，遵守 [report-md-rules.md]({skillGroups.common}/rules/report-md-rules.md)。
- **step saver** 取得 Run Number、寫出 step file 並更新 run record，如 [save_step.md]({skillGroups.common}/scripts/save_step.md) 所說。
- 一次執行的 Working Dir，遵守 [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md)。
- **一次執行的資料檔是 Working Dir 中的 `{STEP_1_OUTPUT}`。**
- **Working Dir 中的每一份檔案都只有一個寫入它的 step。**
  產生資料檔的 step 會寫出整份檔案，而且只有那個 step 會改動它。
  後續做出決定的 step，把決定寫進它自己的 step 檔。
  即使後續 step 的決定取代了那份檔案中的資料，這條規則也同樣適用。
- 如果不只一個 step 寫進同一份資料檔，第一個 step 再執行一次時，就會抹掉其他 step 的資料。
  例如，一次 parser 修正或一次 `run step 1`，都會把整份檔案重寫一次。
  這會抹掉所有後續 step 的結果，而且沒有任何訊息告訴你。
- **在 skill 停止之前，顯示 MD report 與 run record 的路徑。**
  只顯示這兩個路徑，不要顯示它們的內容。
  把這兩個路徑寫成點一下就能開啟的 Markdown 連結。
  - **MD report** 要顯示 `{python} {skillGroups.common}/scripts/obsidian_link.py {reportDir}/{SKILL_NAME}/{REPORT_FILENAME}.md --md` 印出的 Markdown 連結。
    如果 script 以 1 結束，停下來，告訴使用者把 workspace 的根目錄做成 Obsidian vault。
    `common` skill group 的 forge-setup.md 的 step 8 說明怎麼做。
  - **run record** 要用從 workspace 起算的連結目標。
    以正斜線作為其中的分隔符號。
    例如：`[{yymmdd}.{N}.yaml](database/skill-runs/{SKILL_NAME}/{yymmdd}.{N}.yaml)`。
  - 每一次執行都要這樣做，只有一個 step 的執行也一樣。
    MD report 檔還不存在時，例如在 `run step 0` 之後，只顯示 run record 的路徑。
    若這次執行在寫出 run record 之前就停下，不顯示任何路徑，並告訴使用者它停在哪裡。

# Prompt Examples


## Prompt 1

```
/{SKILL_NAME}
```

## Prompt 2

```
/{SKILL_NAME}
run step 0
```

## Prompt 3

```
{NATURAL_LANGUAGE_PROMPT}
```


# Workflow

## Step 0 - Warmup

- 找出 `{python}`，也就是 workspace 根目錄的 `.venv` 裡的 Python。
  macOS 與 Linux 上它是 `.venv/bin/python`，Windows 上是 `.venv\Scripts\python.exe`。
  後面 step 的每個 script 都以 `{python}` 執行。
  每個指令都在新的 shell 裡執行，新的 shell 不會沿用另一個指令啟動的 `.venv`。
  workspace 沒有 `.venv` 時，停下來。
  請使用者照 `common` skill group 的 forge-setup.md 第 3 步建立它。

- 讀取 [config.yaml](config.yaml)，也就是 workspace 根目錄的設定檔，並找出這些值：
  - **`reportDir`**：MD report 的根目錄，從 workspace 的根目錄起算。
  - **`skillGroups`**：從群組名稱到其 skills 根目錄的對應表。
  - 把本 `SKILL.md` 中的每一個 `{reportDir}`、`{skillGroups.common}` 與 `{skillGroups.{SKILL_GROUP}}`，換成你找到的值。
    指令中與每一個連結目標中也要這樣做。
  - 如果 `config.yaml` 不存在，或缺少必要的鍵，就停止，並請使用者提供。

- 執行 workflow 之前，確認下列 script 與檔案都在。
  - `{skillGroups.{SKILL_GROUP}}\skills\{SKILL_NAME}\scripts\{SCRIPT_PATH_1}`

- prompt 符合 **Prompt Examples** 中的某一個例子。
  解析它，並找出這些項目：
  - {INPUT_1}
  - {INPUT_2}

- 如果缺少必要的輸入，請使用者提供。

- 以 **step saver** 取得 Run Number 並寫出 run record：`{python} {skillGroups.common}/scripts/save_step.py --skill {SKILL_NAME} --new-run --prompt "<canonical skill invocation>" --model "<model>"`。

- 保存 `step_0.yaml`，內容為解析出的輸入、canonical skill invocation、Run Number，以及來自 `config.yaml` 的值。

- 以 **step saver** 更新 run record。


## Step 1 - {STEP_1_TITLE}

- 以 `{STEP_1_ARG_1}` 與 `--run` 引數執行 script `{SCRIPT_PATH_1}`。
  - 範例：`{python} {skillGroups.{SKILL_GROUP}}/skills/{SKILL_NAME}/scripts/{SCRIPT_PATH_1} {STEP_1_ARG_1} {STEP_1_ARG_1_VALUE} --run {yymmdd}.{N}`

- script 把結果以 `{STEP_1_OUTPUT}` 存進 Working Dir。

- 保存 `step_1.yaml`，內容為：{STEP_1_CHECKPOINT_FIELDS}。

- 保存 MD report 檔。
  在檔案末尾加上一個 **{STEP_1_SECTION}** 區段，並顯示它：
  - **{STEP_1_TABLE} table**，各列為：
    - **{ROW_1}**
    - **{ROW_2}**：{ROW_2_RENDER_RULE}

- 以 **step saver** 更新 run record。


## Step 2 - {STEP_2_TITLE}

- 讀取 Step 1 存在 Working Dir 的 `{STEP_1_OUTPUT}` 資料檔。
  以 {STEP_2_INPUT_KEY} 作為輸入。

- 這些規則適用於下列每一項指示：
  - {STEP_2_RULE_1}
  - {STEP_2_RULE_2}
  - 每一個決定都只根據你讀到的資料。
    如果無法從資料對 {STEP_2_AMBIGUOUS_CASE} 做出決定，就把它記為 `unknown`。
    然後說明原因，不要用估計值。

- 對每一個 {STEP_2_ITEM}：
  1. {STEP_2_INSTRUCTION_1}
  2. {STEP_2_INSTRUCTION_2}
  3. {STEP_2_INSTRUCTION_3}

- 把結果寫進 `step_2.yaml`，作為 `{STEP_2_OUTPUT_KEY}`。

- 保存 `step_2.yaml`，內容為：{STEP_2_CHECKPOINT_FIELDS}。

- 保存 MD report 檔。
  在檔案末尾加上一個 **{STEP_2_SECTION}** 區段，並顯示它：
  - **Summary line**：{STEP_2_SUMMARY}。
  - **{STEP_2_TABLE} table**，欄位為：
    - **{COLUMN_1}**
    - **{COLUMN_2}**：{COLUMN_2_RENDER_RULE}
  - **Notes**：{STEP_2_NOTES}

- 以 **step saver** 更新 run record，加上 `--last`，因為它是最後一個 step。
