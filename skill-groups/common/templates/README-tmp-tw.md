# {SKILL_NAME}

> [DFD.md]({COMMON_PATH}/references/DFD.md)
> [md-style.md]({COMMON_PATH}/rules/md-style.md)
> [skill-writing.md]({COMMON_PATH}/rules/skill-writing.md)
> [report-md-rules.md]({COMMON_PATH}/rules/report-md-rules.md)
> [run-data-rules.md]({COMMON_PATH}/rules/run-data-rules.md)
> [SKILL-tmp.md]({COMMON_PATH}/templates/SKILL-tmp.md)
> [README-tmp.md]({COMMON_PATH}/templates/README-tmp.md)
> [chinese/SKILL.md]({COMMON_PATH}/skills/chinese/SKILL.md)
> [[ASD-STE100_ISSUE9.pdf]]  `2026-10-18`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-26`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：black、blue、box、cylinder、dotted arrow、double-edged box、external input、flag、hexagon、model、notation、one-run data、parallelogram、run record、step file、two-headed arrow。

這份 README.md 說明 {SKILL_NAME} skill 由哪些部分組成，以及它的 [SKILL.md](SKILL.md) 依賴哪些檔案。
skill 每次執行時，都會讀取整份 SKILL.md。
因此，執行時不需要的部分都放在這份 README.md。
SKILL.md 沒有連到這份 README.md 的連結，所以沒有任何一次執行會讀它。

修改本 skill 之前，先讀這份 README.md。
做完「When the Skill Is Changed」列出的每一項修改，再做那裡列出的檢查。
skill 的各個 step 怎麼寫，見 [skill-writing.md]({COMMON_PATH}/rules/skill-writing.md)。

圖中的路徑都用簡寫：`{SKILL_NAME}/` 指 `{SKILL_DIR}/`，`common/` 指 `{COMMON_DIR}/`。
{MORE_PATH_ABBREVIATIONS}

# Overview

{WHAT_THE_SKILL_DOES_AND_WHEN_TO_USE_IT}

[SKILL.md](SKILL.md) 的 Workflow 裡的每個 step，以它的標題為名。
表中也寫出每個 step 的工作，以及它讀與寫的資料：

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | {STEP_0_DOES} | config.yaml | step file：step_0.yaml |
| Step 1 - {STEP_1_TITLE} | {STEP_1_DOES} | {STEP_1_READS} | {STEP_1_WRITES} |
| Step 2 - {STEP_2_TITLE} | {STEP_2_DOES} | {STEP_2_READS} | {STEP_2_WRITES} |

除了 SKILL.md，skill 目錄裡各個 step 用到的檔：

- `{SKILL_FILE}` —— {WHAT_THE_FILE_IS_FOR}

「Step Purposes」寫出每個 step 的原因，「Files Each Step Uses」寫出每個 step 用到的每一個檔。

# When the Skill Runs

## Dataflow

本節說明一次執行如何把它的 prompt 變成它的輸出。
它畫出 [SKILL.md](SKILL.md) 中 Workflow 的每一個 step，以及每個 step 讀寫的資料。
它是以 [DFD.md]({COMMON_PATH}/references/DFD.md) 的畫法畫成的 DFD。
SKILL.md 的各個 step 寫明每個 step 讀寫哪些資料，這張圖則把這些資料畫出來。
因此，有不只一個 writer 的 record，以及沒有來源的資料，在圖上一眼就看得出來。
讀取後續 step 所寫資料的 step，也一樣看得出來。

每個 step 的名稱都和它的標題相同，連編號一起。
因此，讀文件的人或 agent 都知道一個方框指的是哪一個 step。
圖中只畫出 step 在執行時讀寫的資料。
step 只引用的文件不畫。

```mermaid
flowchart TB
    USER{{"User"}}
    PROMPT>"Prompt"]
    CONFIG[/"config.yaml"/]
    INPUT[/"{AN_INPUT_THE_SKILL_READS}"/]
    CK0[("Step file: step_0.yaml")]
    OUT1[("{STEP_1_OUTPUT}")]
    CK1[("Step file: step_1.yaml")]
    MD1[("MD report: {STEP_1_SECTION}")]
    CK2[("Step file: step_2.yaml")]
    MD2[("MD report: {STEP_2_SECTION}")]

    USER --> PROMPT
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    S0 --> CK0
    CK0 --> S1(["Step 1 - {STEP_1_TITLE}"])
    INPUT --> S1
    S1 --> OUT1
    S1 --> CK1
    S1 --> MD1
    OUT1 --> S2(["Step 2 - {STEP_2_TITLE}"])
    S2 --> CK2
    S2 --> MD2
    MD1 --> USER
    MD2 --> USER
    CK0 --> S2

    linkStyle 0,1,3,4,5,6,7,8,9,10,11 stroke:#2563eb,stroke-width:2.5px
```

圖的讀法：

- 平行四邊形是 external input，旗形是 one-run data，圓柱是 record。
  這些 record 是每個 step 的 step 檔，以及 MD report 中每個 step 的一節。
  Working Dir 中的每個資料檔也是 record。
  每個 step 也把它的時間與 AI model 加進 run record，圖中不畫這個 record。
  圓角方框是 step。
- 雙邊框是執行 RSDC 系統程式的 step。
  那個程式讀寫的資料，由那個系統的 RSDC 寫出。
- 六角形是 skill 外部的 role：使用者，提供 prompt 並閱讀 MD report。
- 實線箭頭沿著資料移動的方向搬移資料。
  雙頭箭頭是某個 step 既讀又寫的資料。
  虛線箭頭不搬移資料：它表示順序，或一項由人做的變更。
- 藍色箭頭搬移的資料會進入某個 record，或成為某個 record 的內容。
  其餘箭頭一律是黑色。
  只決定某個 step 如何運作的資料，箭頭是黑色，即使那個 step 會寫 record。
  例如 `config.yaml`。
  Step 0 解析 prompt 時取得的輸入，箭頭是藍色，因為 Step 0 把它們寫進自己的 step 檔。
- 從輸入進到 Step 1、從 Step 1 的輸出進到 Step 2 的箭頭是藍色。
  這兩個 step 都用那些資料做出自己的 record。
  step 只讀、不做成 record 的輸入，箭頭是黑色。
- Step 0 的 step 檔把這些輸入、canonical skill invocation、Run Number 與 `config.yaml` 的值交給後續的 step。
  因此，每一個用到它們的 step，都有一個從那份 step 檔出來的箭頭。
  進到 Step 1 的箭頭是藍色。
  Step 1 把 canonical skill invocation 與 run record 的路徑寫進 MD report 的 header。

## Step Purposes

每個 step，以它在 SKILL.md 中的標題為名，並附上它的 Purpose：要有這個 step 的原因。

- Step 0 - Warmup
  {STEP_0_PURPOSE}
- Step 1 - {STEP_1_TITLE}
  {STEP_1_PURPOSE}
- Step 2 - {STEP_2_TITLE}
  {STEP_2_PURPOSE}

## Files Each Step Uses

這份 README.md 只說明一次，這個 skill 如何遵守 skill-writing.md 的「scripted-versus-not」規則：
**{WHICH_STEPS_ARE_SCRIPTED} 執行 script，{WHICH_STEPS_ARE_NOT_SCRIPTED} 不執行**，因為 {WHY_THOSE_STEPS_NEED_JUDGMENT}。

```
Step 0 - Warmup
  reads   config.yaml
  checks  that these exist:
          {SKILL_NAME}/scripts/{SCRIPT_PATH_1}
  writes  the step file: step_0.yaml

Step 1 - {STEP_1_TITLE}
  reads   the step file: step_0.yaml
  runs    {SCRIPT_PATH_1}
          ├─ reads {AN_INPUT_THE_SKILL_READS}
          └─ writes {STEP_1_OUTPUT}
  writes  the step file: step_1.yaml
  writes  the MD report: {STEP_1_SECTION}

Step 2 - {STEP_2_TITLE}
  reads   the step file: step_0.yaml
  reads   {STEP_1_OUTPUT}
  writes  the step file: step_2.yaml
  writes  the MD report: {STEP_2_SECTION}
```

沒有任何一次執行會讀 SKILL-tw.md、這份 README.md 或 README-tw.md。

# When the Skill Is Changed

`⇄`：兩份檔案一起改。
`─▶`：一份檔案依賴另一份的規定或格式。

```
{SKILL_NAME}/SKILL.md
 ├─⇄ {SKILL_NAME}/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ {SKILL_NAME}/README.md and README-tw.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ {SKILL_NAME}/scripts/{SCRIPT_PATH_1}
 │     what Step 1 says the script does, its arguments and its output
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/report-md-rules.md: the MD report's header and shape
 ├─▶ common/rules/run-data-rules.md: the step files, the run record and the Working Dir of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

{SKILL_NAME}/README.md
 ├─⇄ {SKILL_NAME}/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ {OUTPUTS_ALREADY_WRITTEN}
```

改動之後，做適用於它的檢查：

- `run_skill_checks.py {SKILL_NAME}`：它沒有 `[FAIL]` 行，而且你讀過每一個 `[WARN]`。
- `/check-skill {SKILL_NAME}`：每一項檢查都沒有問題，或你對每一個結果都做出決定。
- {SKILL_REGRESSION_CHECK}

# Tracked Dependencies

header quote 列出一個檔案所依賴的檔案。
`depends_on.py check` 指出其中哪些檔案在 `depends_on.py record` 記錄之後改過。
為了讓 SKILL.md 保持精簡，這份 README.md 列出 SKILL.md 在 skill 之外所依賴的檔案。

```
{SKILL_NAME}/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/report-md-rules.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/skills/chinese/SKILL.md
```

如果 `depends_on.py check` 把其中某個檔案顯示為 CHANGED，就讀它的改動。
讓 SKILL.md 與這份 README.md 跟它一致，再以 `depends_on.py record` 重新記錄。
