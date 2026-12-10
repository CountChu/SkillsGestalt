# c4

> [DFD.md](../../references/DFD.md)  `2026-11-26`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-11-29`  `09d3f11aa502`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-29`  `3896781eec79`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-29`  `d13d8c3e4c77`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-12-04`  `cdadc8fef65a`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-12-04`  `b4b31ec19352`
> [chinese/SKILL.md](../../skills/chinese/SKILL.md)  `2026-12-04`  `1a962aeaf232`

修改本 skill 之前，先讀這份 README.md。
做完「When the Skill Is Changed」列出的每一項修改，再做那裡列出的檢查。

圖中的路徑都用簡寫：`c4/` 指 `skill-groups/common/skills/c4/`，`common/` 指 `skill-groups/common/`。
Working Dir 是 `checkpoints/c4/{yymmdd}.{N}/`，C4 Dir 是 prompt 在 app 之後指名的目錄；否則在 app 中是 `docs/c4/`，在 skill 中是 `references/c4/`。
本 skill 只能在 macOS 與 Linux 上執行：`open_viewer.py` 使用 `ps`、`lsof`，並為伺服器開一個 POSIX session。

# Overview

c4 skill 依 app 的原始碼畫出它的 C4 model，絕不依它的 RSDC。
app 或 skill 需要新的或改過的 `workspace.dsl` 時，使用它。
它以 Structurizr DSL 寫出 model、匯出它的 view，並在 Structurizr local 中打開。

[SKILL.md](SKILL.md) 的 Workflow 裡的每個 step，以它的標題為名。

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | 找出 app、workspace.dsl 與 previous run | config.yaml、workspace.dsl 、code diff、previous run 的 step_0.yaml | previous.dsl、step_0.yaml |
| Step 1 - Read the source into a model | 把 app 的原始碼讀成一個 model | c4-modeling-rules.md、app 的原始碼、code diff、previous run 的 model.yaml | model.yaml、step_1.yaml |
| Step 2 - Write workspace.dsl | 把 model 寫成 Structurizr DSL | model.yaml、c4-modeling-rules.md、workspace.dsl | workspace.dsl 、step_2.yaml |
| Step 3 - Get the deployment | 沒有來源提供 deployment 時詢問它 | step_1.yaml、workspace.dsl | workspace.dsl 、step_3.yaml |
| Step 4 - Check workspace.dsl | 依 model 檢查 workspace.dsl | model.yaml、workspace.dsl | workspace.dsl 、step_4.yaml |
| Step 5 - Export the views | 把每個 view 匯出成 mermaid | workspace.dsl | view、step_5.yaml |
| Step 6 - Open the diagrams | 在 Structurizr local 中打開圖 | step file | step_6.yaml |

除了 SKILL.md，skill 目錄裡各個 step 用到的檔：

- `scripts/check_dsl.py` —— workspace.dsl 的檢查
- `scripts/open_viewer.py` —— 啟動 Structurizr local 並打開圖
- `scripts/gate.py` —— 在 macOS 與 Linux 以外的 platform 上讓 run 停下
- `references/c4-modeling-rules.md` —— 把原始碼變成 C4 model 的規則

# When the Skill Runs

## Dataflow

它是以 [DFD.md](../../references/DFD.md) 的畫法畫成的 DFD。
讀取後續 step 所寫資料的 step，也一樣看得出來。

每個 step 的名稱都和它的標題相同，連編號一起。
因此，讀文件的人或 agent 都知道一個方框指的是哪一個 step。

```mermaid
flowchart TB
    USER{{"User"}}
    PROMPT>"Prompt"]
    CONFIG[/"config.yaml"/]
    APP[/"source of the app"/]
    RULES[/"c4-modeling-rules.md"/]
    CK0[("Step file: step_0.yaml")]
    PREV[("previous.dsl")]
    MODEL[("model.yaml")]
    CK1[("Step file: step_1.yaml")]
    ANSWER>"deployment answer"]
    CK2[("Step file: step_2.yaml")]
    DSL[("workspace.dsl")]
    CK3[("Step file: step_3.yaml")]
    CHECK[("check.json, *.txt, export/ and previous-export/")]
    CK4[("Step file: step_4.yaml")]
    VIEWS[("view files: views/*.mmd")]
    CK5[("Step file: step_5.yaml")]
    VIEWER[("viewer.json and viewer.log")]
    CK6[("Step file: step_6.yaml")]
    LOCAL{{"Structurizr local"}}
    DIFF[/"code diff"/]
    PRUN[/"previous run: step_0.yaml and model.yaml"/]
    EMBED{{"A skill that embeds the views"}}

    USER --> PROMPT
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    APP --> S0
    DSL --> S0
    S0 --> CK0
    S0 --> PREV
    CK0 --> S1(["Step 1 - Read the source into a model"])
    APP --> S1
    RULES --> S1
    S1 --> MODEL
    S1 --> CK1
    CK0 --> S2(["Step 2 - Write workspace.dsl"])
    MODEL --> S2
    RULES --> S2
    S2 <--> DSL
    S2 --> CK2
    CK0 --> S3(["Step 3 - Get the deployment"])
    CK1 --> S3
    RULES --> S3
    USER --> ANSWER
    ANSWER --> S3
    S3 <--> DSL
    S3 --> CK3
    CK0 --> S4(["Step 4 - Check workspace.dsl"])
    DSL <--> S4
    MODEL --> S4
    PREV --> S4
    S4 --> CHECK
    S4 --> CK4
    CK0 --> S5(["Step 5 - Export the views"])
    CK4 --> S5
    DSL --> S5
    S5 --> VIEWS
    S5 --> CK5
    CK0 --> S6(["Step 6 - Open the diagrams"])
    CK2 --> S6
    CK3 --> S6
    CK4 --> S6
    CK5 --> S6
    S6 --> VIEWER
    S6 --> CK6
    S6 -.-> LOCAL
    DSL --> LOCAL
    LOCAL --> USER
    VIEWS --> EMBED
    PRUN --> S0
    PRUN --> S1
    DIFF --> S1
    DIFF --> S0

    linkStyle 0,1,4,5,6,8,10,11,13,15,16,18,20,21,22,23,25,26,27,28,29,31,32,33,34,40,41,47 stroke:#2563eb,stroke-width:2.5px
```

圖的讀法：

- 平行四邊形是 external input，旗形是 one-run data，圓柱是 record。
  external input 是 `config.yaml`、app 的原始碼、c4-modeling-rules.md、另一個 skill 可以給的 code diff，以及 previous run 的 Step 0 與 Step 1 所寫的 step 檔與 model.yaml，由 prompt 的 `previous run:` 這一行指名。
  這些 record 是每個 step 的 step 檔、model.yaml、previous.dsl、workspace.dsl 、view files，以及 Working Dir 中的其他資料檔。
  每個 step 也更新 run record，圖中不畫這個 record。
  圓角方框是 step。
- 六角形是 skill 外部的 role：使用者，提供 prompt 與部署的回答，並看圖；Structurizr local，它顯示 workspace.dsl；以及把 view files 嵌進 RSDC 的 skill。
- 實線箭頭沿著資料移動的方向搬移資料。
  雙頭箭頭是某個 step 既讀又寫的資料：Step 2 在重寫 workspace.dsl 之前，先讀其中的名稱與先前執行的部署，Step 3 加上使用者給的部署，Step 4 修正 workspace.dsl 。
  先前執行的 workspace.dsl 在 run 開始時就已存在：Step 0 讀的是它找到時的樣子，並把它複製成 previous.dsl。
  虛線箭頭不搬移資料：Step 6 啟動 Structurizr local。
- 藍色箭頭搬移的資料會進入某個 record，或成為某個 record 的內容。
  Step 1 保留 previous run 的 model.yaml 中 code diff 沒改到的項，Step 2 從它重寫的 workspace.dsl 取得各個 element 的名稱，以及先前執行的部署，Step 3 把使用者的回答寫進 workspace.dsl，Step 4 拿 workspace.dsl 比對 previous.dsl。
  其餘箭頭一律是黑色。
  例如 `config.yaml`、c4-modeling-rules.md、Step 0 只查看的 app、step 為了取得路徑而讀的 step 檔、Step 0 拿來和這次執行比對的 previous run 的 step 檔，以及 Step 0 檢查是不是檔案、並告訴 Step 1 要再讀哪些檔案的 code diff。
  送到使用者、Structurizr local 或另一個 skill 的資料也是黑色，因為它不進入本 skill 的任何 record。

## Step Purposes

- Step 0 - Warmup
  沒有 structurizr 指令或沒有 app 時，在讀任何東西之前就停下執行；而且在任何 step 寫進 Working Dir 之前，Run Number 就先確定。
  previous.dsl 在這裡保存，在 Step 2 重寫 workspace.dsl 之前，所以 `run step 4` 仍然拿執行開始時的版本來比對。
- Step 1 - Read the source into a model
  每一項都附檔案的 model，讓使用者在任何 DSL 存在之前就看到原始碼給了什麼；併進 Step 2 的話，猜測與事實在 DSL 中會看起來一樣。
- Step 2 - Write workspace.dsl
  寫 DSL 是依 c4-modeling-rules.md 做的翻譯，與讀原始碼分開，所以 `run step 2` 能從同一個 model 再寫一次 DSL。
  它保留使用者在已有的 workspace.dsl 中定下的東西：名稱，使用者可能已經把它們改成 RSDC 的名稱，以及先前執行的部署。
- Step 3 - Get the deployment
  部署是原始碼常常不給的那一部分；在 workspace.dsl 寫好之後才問，先前的執行保留了部署時，這個 step 就在那裡找到它，只有缺少時才問使用者。
  使用者的回答是一個決定，所以它寫進 workspace.dsl，絕不寫進 Step 1 的 model.yaml。
- Step 4 - Check workspace.dsl
  DSL 是否有效、每個 view 顯示什麼，以及相對於 previous.dsl 改了什麼，由 structurizr 的解析器說，而不是由 agent 說；併進 Step 2 的話，DSL 會在任何東西讀過它之前就被報告為完成。
- Step 5 - Export the views
  另一個 skill 把各個 view 原封不動地嵌進 RSDC，所以只在 DSL 有效、而且每個 element 都有它的 source 之後，才從 DSL 寫出它們。
- Step 6 - Open the diagrams
  啟動伺服器是會在執行結束後仍留著的副作用，所以它只在 DSL 有效之後才做，而 `run step 6` 能再開一次圖，不必再檢查一次。

## Files Each Step Uses

**Step 0、Step 4 與 Step 6 執行 script，Step 5 執行 structurizr 指令，Steps 1 到 3 不執行**，因為把原始碼讀成 model、寫 DSL 與詢問部署需要判斷，而檢查 platform、檢查 DSL、匯出各個 view 與啟動伺服器不需要。
每個 step 也執行 `common/scripts/save_step.py`，但只為了記錄這次執行。
這是程式就能做的固定寫入。

```
Step 0 - Warmup
  reads   config.yaml
  checks  that these exist:
          c4/scripts/check_dsl.py
          c4/scripts/open_viewer.py
          c4/scripts/gate.py
          c4/references/c4-modeling-rules.md
          lsof, the structurizr command and the app
  runs    gate.py: the platform, as gate.md gives it
  reads   whether the app holds a SKILL.md, and workspace.dsl when it is there
  reads   whether the code diff is a file, the step_0.yaml of the previous run, and whether its model.yaml is there,
          when the prompt names a previous run and a code diff
  writes  previous.dsl, a copy of workspace.dsl
  writes  the step file: step_0.yaml

Step 1 - Read the source into a model
  reads   step_0.yaml
  reads   c4-modeling-rules.md: From the Source to a C4 Model
  reads   the code diff and the model.yaml of the previous run, when step_0.yaml gives both
  reads   the source of the app, and never an RSDC or its twin:
          each file that the code diff touches, when it has no structural change, or else the whole source
  writes  model.yaml
  writes  the step file: step_1.yaml

Step 2 - Write workspace.dsl
  reads   step_0.yaml and model.yaml
  reads   c4-modeling-rules.md: Writing the DSL
  reads   workspace.dsl that is there: the names of its elements, whether they have the property source, its deployment environment and the property deployment
  writes  workspace.dsl in the C4 Dir
  writes  the step file: step_2.yaml

Step 3 - Get the deployment
  reads   step_0.yaml and step_1.yaml
  reads   c4-modeling-rules.md: Writing the DSL
  reads   workspace.dsl: whether it has a deployment environment or the property deployment none
  asks    the user where the app runs, when it has neither
  writes  the answer into workspace.dsl: a deployment environment and its view, or the property deployment none
  writes  the step file: step_3.yaml

Step 4 - Check workspace.dsl
  reads   step_0.yaml and model.yaml
  runs    check_dsl.py
          ├─ reads workspace.dsl, and previous.dsl with --previous
          ├─ runs  structurizr validate, inspect and export -format json, and export -format json on previous.dsl
          └─ writes check.json (with the elements of each view, not_shown, no_source and diff),
                    validate.txt, inspect.txt, export.txt, previous-export.txt,
                    export/workspace.json and previous-export/previous.json
  writes  workspace.dsl again, for each fix
  writes  the step file: step_4.yaml

Step 5 - Export the views
  reads   step_0.yaml and step_4.yaml
  removes the .mmd files in views/ of the C4 Dir
  runs    structurizr export -format mermaid
          ├─ reads workspace.dsl
          └─ writes views/structurizr-<key>.mmd in the C4 Dir, one for each view
  writes  the step file: step_5.yaml

Step 6 - Open the diagrams
  reads   step_0.yaml, step_2.yaml, step_3.yaml, step_4.yaml and step_5.yaml
  runs    open_viewer.py
          ├─ reads the process list and the listening ports
          ├─ starts structurizr local on the C4 Dir, when none serves it
          └─ writes viewer.json and viewer.log
  writes  the step file: step_6.yaml
```

沒有任何一次執行會讀 SKILL-tw.md、這份 README.md 或 README-tw.md。

# When the Skill Is Changed

`⇄`：兩份檔案一起改。
`─▶`：一份檔案依賴另一份的規定或格式。

```
c4/SKILL.md
 ├─⇄ c4/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ c4/README.md and README-tw.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ c4/references/c4-modeling-rules.md and c4-modeling-rules-tw.md
 │     Step 1 reads its section "From the Source to a C4 Model", Steps 2, 3 and 4 its section "Writing the DSL":
 │     a section renamed changes the steps that name it
 │     └─ that section gives the one exception to reading only the source, which MUST FOLLOW and Step 1 name
 ├─⇄ c4/scripts/check_dsl.py
 │     what Step 4 says the script does, its arguments, its exit codes and the keys of check.json,
 │     with no_source and diff
 ├─⇄ c4/scripts/gate.py, gate.md and gate-tw.md
 │     what Step 0 says gate.py does, its rules and their messages, and its exit codes
 │     └─⇄ c4/scripts/test_gate.py: the cases that examine the script
 ├─⇄ c4/scripts/open_viewer.py
 │     what Step 6 says the script does, its arguments, its port range and the keys of viewer.json
 │     └─⇄ c4/scripts/test_open_viewer.py: the cases that examine the script
 ├─ model.yaml in the Working Dir of a run: its keys are in DEDICATED TERMINOLOGY,
 │     and Steps 1 to 4 use them, so a key renamed changes those steps
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/run-data-rules.md: the step files, the run record and the Working Dir of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

c4/README.md
 ├─⇄ c4/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 ├─ common/skills/check-skill: checks SKILL.md and this file against the two templates
 └─ the structurizr command: a new version can change the output of validate, inspect or export,
       or the SERVER_PORT and SERVER_ADDRESS that open_viewer.py gives to structurizr local

outputs already written
 └─ docs/c4/workspace.dsl and views/ of each app, references/c4/ of each skill, and each C4 Dir a prompt named:
       a change to c4-modeling-rules.md leaves them in the old shape until /c4 runs on that app again

the skills that run this skill
 └─ imp-app: its Step 7 gives the lines diff: and previous run: of the prompt, and reads based_on of step_1.yaml:
       a change to those lines, to the keys of step_1.yaml or to what a structural change is changes imp-app too

the skills that read the outputs
 └─ a skill that embeds the view files in an RSDC, or that compares an RSDC with workspace.dsl
       by the property source: a change to the file names in views/, to the keys of the views
       or to the property source changes that skill too
```

改動之後，做適用於它的檢查：

- `run_skill_checks.py c4`：它沒有 `[FAIL]` 行，而且你讀過每一個 `[WARN]`。
- `/check-skill c4`：每一項檢查都沒有問題，或你對每一個結果都做出決定。
- 對 InvestForge 的 `InvFinSight` 跑 `/c4`：Step 4 給出 `validate: OK`，而且沒有 `no_source`，Step 5 為每個 view 寫出一個檔案，Step 6 給出一個顯示各個 view 的 URL。
  第二次執行沒有任何 changes。

# Tracked Dependencies

為了讓 SKILL.md 保持精簡，這份 README.md 列出 SKILL.md 在 skill 之外所依賴的檔案。

```
c4/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/skills/chinese/SKILL.md
```

`depends_on.py check` 顯示某個檔案為 CHANGED 時，讓 SKILL.md 與這份 README.md 跟那個改動一致。
然後以 `depends_on.py record` 重新記錄那個檔案。
