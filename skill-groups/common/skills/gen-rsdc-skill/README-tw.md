# gen-rsdc-skill

> [DFD.md](../../references/DFD.md)  `2026-11-26`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-11-29`  `09d3f11aa502`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-29`  `3896781eec79`
> [report-md-rules.md](../../rules/report-md-rules.md)  `2026-11-27`  `3e108c2d1a4e`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-29`  `d13d8c3e4c77`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-28`  `ac5c25d06a01`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-28`  `d286787c0562`
> [chinese/SKILL.md](../chinese/SKILL.md)  `2026-11-28`  `b9bf318ac24f`
> [c4/SKILL.md](../c4/SKILL.md)  `2026-11-28`  `ea98e2c0ced2`
> [check_rsdc.py](../../scripts/check_rsdc.py)  `2026-11-29`  `f1f7dbef6602`
> [embed_views.py](../../scripts/embed_views.py)  `2026-11-28`  `acf0ffecb8ea`
> [depends_on.py](../../scripts/depends_on.py)  `2026-11-27`  `f23b227b0429`
> [ste-rules.md](../asd-ste/references/ste-rules.md)  `2026-11-27`  `95af3501355c`
> [scan_source.py](../compile-skill/scripts/scan_source.py)  `2026-11-19`  `d3b3632e36a8`
> [SkillCompiler-RSDC.md](../compile-skill/references/SkillCompiler-RSDC.md)  `cited`  `2026-11-28`  `92c1d6289d1f`

這份 README.md 說明 gen-rsdc-skill skill 由哪些部分組成，以及它的 [SKILL.md](SKILL.md) 依賴哪些檔案。
skill 每次執行時，都會讀取整份 SKILL.md。
因此，執行時不需要的部分都放在這份 README.md。
SKILL.md 沒有連到這份 README.md 的連結，所以沒有任何一次執行會讀它。

修改本 skill 之前，先讀這份 README.md。
做完「When the Skill Is Changed」列出的每一項修改，再做那裡列出的檢查。
skill 的各個 step 怎麼寫，見 [skill-writing.md](../../rules/skill-writing.md)。

圖中的路徑都用簡寫：`gen-rsdc-skill/` 指 `skill-groups/common/skills/gen-rsdc-skill/`，`common/` 指 `skill-groups/common/`。
`{target}/` 指 target skill 的目錄，`report/` 指 `{reportDir}/`，也就是 `config.yaml` 給出的 report 目錄。

# Overview

gen-rsdc-skill skill 寫出一套 skill 系統的 RSDC，並讓 skill 引用它。
skill 的 script 變成一套需要自己的設計文件的系統時，使用它。
c4 skill 畫出 C4 model，使用者在 skill 引用 RSDC 之前先審核它。

[SKILL.md](SKILL.md) 的 Workflow 裡的每個 step，以它的標題為名。
表中也寫出每個 step 的工作，以及它讀與寫的資料：

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | 找出目標 skill 並開始這次執行 | config.yaml、prompt | step_0.yaml |
| Step 1 - Locate the Skill Source and Its RSDC | 找出 SKILL.md、RSDC 與它們的 twin | 目標 skill | step_1.yaml |
| Step 2 - Check the RSDC Template Against the Standard | 檢查 template 與標準是否一致 | RSDC-Standard.md、template | step_2.yaml |
| Step 3 - Scan the Skill Source | 列出 skill 的 step 與它們執行的程式 | SKILL.md | step_3.yaml |
| Step 4 - Delimit the System | 找出哪些 script 與資料屬於這套系統 | SKILL.md、目標的 script 與資料 | step_4.yaml |
| Step 5 - Have c4 Draw the C4 Model | 讓 c4 skill 畫出系統的 C4 model | step_1.yaml | C4 model、step_5.yaml |
| Step 6 - Match the Context Names | 讓 model 使用 RSDC 的名稱 | C4 model、RSDC | C4 model、step_6.yaml |
| Step 7 - Write the RSDC | 依 template 寫出 RSDC | 標準、template、STE rules、script、C4 model | RSDC、step_7.yaml |
| Step 8 - Review the RSDC | 把審查的發現交給使用者，並套用使用者選擇的修改 | RSDC | RSDC、step_8.yaml |
| Step 9 - Check the RSDC | 執行 RSDC Checker，並把 RSDC 改成 STE | RSDC、STE 的輸出 | RSDC、step_9.yaml |
| Step 10 - Make the Skill Cite the RSDC | 讓 SKILL.md 與 README.md 引用 RSDC | SKILL.md、README.md、RSDC | SKILL.md、README.md、step_10.yaml |
| Step 11 - Check the Skill's Citations | 檢查引用，並記錄 RSDC | step_3.yaml、SKILL.md、README.md、RSDC | 修正、step_11.yaml |
| Step 12 - Write the MD Report | 寫出這次執行的 MD report | step file | MD report、step_12.yaml |

除了 SKILL.md，skill 目錄裡各個 step 用到的檔：

- `assets/RSDC-Skill-System-tmp.md` —— skill 系統的 RSDC template，連同它的 twin
- `scripts/gate.py` —— 在 Step 0 記下受保護的檔的 fingerprint，並在 Step 12 比對它們

「Step Purposes」寫出每個 step 的原因，「Files Each Step Uses」寫出每個 step 用到的每一個檔。

# When the Skill Runs

## Dataflow

本節說明一次執行如何把它的 prompt 變成它的輸出。
它畫出 [SKILL.md](SKILL.md) 中 Workflow 的每一個 step，以及每個 step 讀寫的資料。
它是以 [DFD.md](../../references/DFD.md) 的畫法畫成的 DFD。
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
    ANS>"Answers"]
    CONFIG[/"config.yaml"/]
    STD[/"RSDC standard"/]
    STER[/"STE rules"/]
    TMPL[/"RSDC template"/]
    SKTMPL[/"README template"/]
    CODE[/"target scripts and data"/]
    SRC[("Skill Source")]
    RSDC[("RSDC")]
    C4[("C4 model: workspace.dsl")]
    VIEWS[("view files")]
    CK0[("Step file: step_0.yaml")]
    CK1[("Step file: step_1.yaml")]
    CK2[("Step file: step_2.yaml")]
    CK3[("Step file: step_3.yaml")]
    CK4[("Step file: step_4.yaml")]
    CK5[("Step file: step_5.yaml")]
    CK6[("Step file: step_6.yaml")]
    CK7[("Step file: step_7.yaml")]
    CK8[("Step file: step_8.yaml")]
    CK9[("Step file: step_9.yaml")]
    CK10[("Step file: step_10.yaml")]
    CK11[("Step file: step_11.yaml")]
    CK12[("Step file: step_12.yaml")]
    MD[("MD report")]
    DT[/"data-types.md"/]
    EXP[("C4 exports: c4-export/")]
    STEOUT[("STE check: ste/")]
    SKREAD[("Skill README")]

    USER --> PROMPT
    USER --> ANS
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    ANS --> S0
    S0 <--> CK0
    CK0 --> S1(["Step 1 - Locate the Skill Source and Its RSDC"])
    SRC --> S1
    ANS --> S1
    S1 --> CK1
    STD --> S2(["Step 2 - Check the RSDC Template Against the Standard"])
    TMPL --> S2
    S2 --> CK2
    CK1 --> S3[["Step 3 - Scan the Skill Source"]]
    SRC --> S3
    S3 --> CK3
    CK3 --> S4(["Step 4 - Delimit the System"])
    SRC --> S4
    CODE --> S4
    ANS --> S4
    S4 --> CK4
    CK1 --> S5(["Step 5 - Have c4 Draw the C4 Model"])
    CODE --> S5
    ANS --> S5
    S5 <--> C4
    S5 --> VIEWS
    S5 --> CK5
    CK4 --> S6(["Step 6 - Match the Context Names"])
    CK5 --> S6
    RSDC --> S6
    ANS --> S6
    S6 <--> C4
    S6 <--> VIEWS
    S6 --> CK6
    CK4 --> S7(["Step 7 - Write the RSDC"])
    STD --> S7
    TMPL --> S7
    CODE --> S7
    ANS --> S7
    S7 <--> RSDC
    S7 --> CK7
    S8(["Step 8 - Review the RSDC"]) <--> RSDC
    ANS --> S8
    S8 --> CK8
    S9(["Step 9 - Check the RSDC"]) <--> RSDC
    TMPL --> S9
    S9 --> CK9
    S10(["Step 10 - Make the Skill Cite the RSDC"]) <--> SRC
    RSDC --> S10
    SKTMPL --> S10
    ANS --> S10
    S10 --> CK10
    S11[["Step 11 - Check the Skill's Citations"]] <--> SRC
    S11 <--> RSDC
    CK3 --> S11
    TMPL --> S11
    S11 --> CK11
    CK0 --> S12(["Step 12 - Write the MD Report"])
    CK1 --> S12
    CK2 --> S12
    CK3 --> S12
    CK4 --> S12
    CK7 --> S12
    CK8 --> S12
    CK9 --> S12
    CK10 --> S12
    CK11 --> S12
    S12 --> CK12
    S12 <--> MD
    MD --> USER
    RSDC --> USER
    SRC --> USER
    CONFIG --> S7
    CK5 --> S7
    CK6 --> S7
    C4 --> S7
    VIEWS --> S7
    C4 --> S9
    CK5 --> S12
    CK6 --> S12
    C4 --> USER
    RSDC --> S1
    DT --> S2
    S9 --> EXP
    SKREAD --> S1
    S10 <--> SKREAD
    S11 <--> SKREAD
    SKREAD --> USER
    STER --> S7
    S9 <--> STEOUT

    linkStyle 0,1,2,4,5,8,9,10,11,12,14,15,16,17,18,19,20,22,23,24,25,26,27,30,31,32,33,34,36,37,38,39,40,41,42,43,44,46,47,48,49,50,51,52,53,56,57,58,59,60,61,62,63,64,65,66,67,68,74,75,76,78,79,83,85,86,89 stroke:#2563eb,stroke-width:2.5px
```

圖的讀法：

- 平行四邊形是 external input，旗形是 one-run data，圓柱是 record。
  external input 是 `config.yaml`、RSDC standard、`data-types.md`、STE rules、RSDC template、README template，以及 target scripts and data。
  one-run data 是 prompt 與 Answers。
  record 是每個 step 的 step 檔、MD report、Skill Source、Skill README、RSDC、C4 model 與它的 view files、Working Dir 的 `c4-export/` 裡的 C4 model export，以及 STE 檢查印在 `ste/` 的內容。
  Step 1 讀 RSDC 與 Skill README 只為了找到它們與它們的 twin，Step 2 讀 `data-types.md` 只為了它的 fingerprint，RSDC template 記錄了這個 fingerprint。
  每個 step 也更新 run record，圖中不畫這個 record。
  圖中也不畫 c4 skill 在 C4 model 上開啟的 Structurizr local：它是一個執行中的 server，不是資料。
  圓角方框是 step。
- 雙邊框是執行 RSDC 系統程式的 step。
  那個程式讀寫的資料，由那個系統的 RSDC 寫出。
  Step 3 與 Step 11 執行 Source Scanner，它的讀寫表在 [SkillCompiler-RSDC](../compile-skill/references/SkillCompiler-RSDC.md) 的 §2.4 *Dataflow*，Step 11 另外還執行 RSDC Checker。
- 六角形是 skill 外部的 role：使用者，提供 prompt 與 Answers，並閱讀 MD report、RSDC、Skill Source 與 Skill README。
- 實線箭頭沿著資料移動的方向搬移資料。
  雙頭箭頭是某個 step 既讀又寫的資料。
- 藍色箭頭搬移的資料會進入某個 record，或成為某個 record 的內容。
  其餘箭頭一律是黑色。
  只決定某個 step 如何運作的資料，箭頭是黑色，即使那個 step 會寫 record。
  例如 `config.yaml`、RSDC standard、STE rules，以及 Step 0 與 Step 1 解析出的路徑。
- C4 model 與它的 view files 有兩個 writer：c4 skill 在 Step 5 寫它們，Step 6 只改使用者定下的名稱、移除 system 不包含的 component，並重新 export 各個 view。
  Step 6 讀它重新 export 的 view files，以移除每一個檔。

## Step Purposes

每個 step，以它在 SKILL.md 中的標題為名，並附上它的 Purpose：要有這個 step 的原因。

- Step 0 - Warmup
  它把這次執行設定好：它的 config、它為哪一個 skill 設計、是完整執行還是只跑一個 step，以及每個 step 存入哪一次執行的 Working Dir、更新哪一次執行的 run record，因此後面沒有任何 step 要再找一次它的檔案放在哪裡。
- Step 1 - Locate the Skill Source and Its RSDC
  它確定這次執行依據哪些檔案設計、寫進哪些檔案，因為靠猜的執行會寫進別的 skill 的 `references/`，而後面的每個 step 只檢查交給它的檔案。
- Step 2 - Check the RSDC Template Against the Standard
  在讀取 system 或寫出任何文件之前，由程式判斷 RSDC template 是否仍是 standard 目前的形狀，因為照落後於 standard 的形狀寫成的 RSDC 會通過 RSDC Checker，卻仍違反 standard，而混在 Step 0 的檢查裡用眼睛比對的版本，是 agent 可能漏看的；只比版本會漏掉在同一版本下做的改動，所以內容也要比對。
- Step 3 - Scan the Skill Source
  由程式、而不是靠閱讀，得知哪些 step 執行哪些程式，因為 system 是依這些程式畫出來的，而一個沒有執行任何程式的 skill，最好在讀任何東西之前就拒絕。
- Step 4 - Delimit the System
  它在 RSDC 寫下任何一行之前，先確定它要規範什麼，因為 system 與 skill 之間的邊界決定每一章的樣子，事後再移動它，大部分的章都要重寫。
- Step 5 - Have c4 Draw the C4 Model
  它在寫 RSDC 之前，先讓掌管 C4 model 的 skill 從程式的原始碼畫出它，因為 RSDC 的每一張圖都是這個 model 的一個 view，在這裡畫的圖就是它的第二份副本。
- Step 6 - Match the Context Names
  它在 RSDC 為任何東西命名之前，先和使用者定下每個人、每個外部 system 與每個 store 的名稱、system 包含 C4 model 的哪些 component，以及 software system、它的 workspace 與它的 view 的 system name，因為 view `SystemContext` 與 RSDC 的 Terminology 和 Artifact Types 都會為它們命名，兩處不同的名稱就是同一個東西的兩個名字，而 RSDC 沒有的 model component 會讓 Step 9 的檢查失敗。
- Step 7 - Write the RSDC
  它撰寫設計本身：這是本 workflow 中唯一屬於撰寫的部分，也是要有這個 skill 的原因。
- Step 8 - Review the RSDC
  它抓出只有讀者抓得到的問題，因為從頭寫到尾的草稿會重複它的規則，也會留下一些沒有後果的規則，而沒有程式分得出一條規則與它的重述。
- Step 9 - Check the RSDC
  在最後一次手動修改之後，由程式確認程式能檢查的部分：遺留的 RSDC template placeholder 或指示、編號、forward reference、Dataflow 的各部分、圖的線條樣式，以及 goals table；因此讀者漏掉的東西不會傳到引用 RSDC 的 skill。
- Step 10 - Make the Skill Cite the RSDC
  它把 Skill Source 變成 upper document，因為在它引用 RSDC 之前，它保有 system 規則的自己的副本，而副本會漂移。
- Step 11 - Check the Skill's Citations
  它證明編輯後的 skill 仍具備 skill 的結構，而且每一處引用都落在對的地方，因為引用一個不存在的章節、或 Design 裡的章節，讀起來和正確的引用完全一樣。
- Step 12 - Write the MD Report
  它依各 step 保存的內容，一次講完這次執行，因為一步一步累加的報告，每一節都有一個 writer，而一個重新整份寫出報告的 `run step N`，會把它執行的內容和它只讀回的內容並列，好像一次呼叫就執行了每個 step。

## Files Each Step Uses

這份 README.md 只說明一次，這個 skill 如何遵守 skill-writing.md 的「scripted-versus-not」規則：
**Step 2、3、6、9 與 11 執行 script，Step 0 與 Step 12 只為了 Gate 而執行一支，Step 7 只為了放進各個 view 與記錄檔頭引用區而執行 script，Step 10 只為了記錄檔頭引用區而執行一支，Step 1、4 與 8 不執行，Step 5 把工作交給 c4 skill**，因為執行 script 的 step 拿文字比對固定的規則——版本、編號、引用、改了名的 model——程式能完整檢查，而其他 step 要判斷使用者的意思、system 在哪裡結束、設計說什麼，以及怎麼把一次執行講給讀者聽，只有閱讀做得到；c4 skill 執行它自己的 script。
每個 step 也執行 step saver `common/scripts/save_step.py`，但只為了記錄這次執行。
這是程式就能做的固定寫入。

Step N 寫 `step_{N}.yaml`，沒有其他 step 改它。
每個 step 檔也可以有 `stopped` 這個鍵，在那個 step 讓 skill 停下時。

```
Step 0 - Warmup
  reads   config.yaml: reportDir, skillGroups
  reads   the prompt: the target skill, and run step N
  checks  that these exist:
          common/references/RSDC-Standard.md and data-types.md
          common/templates/README-tmp.md
          gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md and RSDC-Skill-System-tmp-tw.md
          common/scripts/check_rsdc.py
          common/skills/compile-skill/scripts/scan_source.py
          common/skills/c4/SKILL.md
  reads   checkpoints/gen-rsdc-skill/*/step_0.yaml, for a run step N
  runs    gen-rsdc-skill/scripts/gate.py --record: the fingerprints of the guarded files, as gate.md gives them
  writes  the step file: step_0.yaml: runNumber, targetSkill, runStep, checkpointDir, mdReport, fingerprints

Step 1 - Locate the Skill Source and Its RSDC
  reads   the step file: step_0.yaml
  reads   {target}/SKILL.md: its frontmatter
  reads   {target}/references/: the RSDC, and the twins
  reads   {target}/: SKILL-tw.md, README.md and README-tw.md, whether they exist
  writes  the step file: step_1.yaml: skillSource, rsdc, skillTwin, skillReadme, readmeTwin, rsdcTwin

Step 2 - Check the RSDC Template Against the Standard
  runs    common/scripts/check_rsdc.py --standard
          └─ reads the RSDC standard, data-types.md, and the RSDC template and its twin
  writes  the step file: step_2.yaml: standardVersion, templateVersion, twinVersion, pins, exitStatus

Step 3 - Scan the Skill Source
  reads   the step file: step_1.yaml
  runs    common/skills/compile-skill/scripts/scan_source.py --file
          └─ reads the Skill Source, and prints the step inventory
  writes  the step file: step_3.yaml: exitStatus, stepInventory

Step 4 - Delimit the System
  reads   the step file: step_3.yaml
  reads   the Skill Source, and the target scripts and data, whole
  writes  the step file: step_4.yaml: delimitation, corrections, disagreements

Step 5 - Have c4 Draw the C4 Model
  reads   the step file: step_1.yaml
  runs    /c4 on the directory of the Skill Source
          ├─ writes {target}/references/c4/workspace.dsl and views/
          └─ opens Structurizr local on it, and leaves it running
  writes  the step file: step_5.yaml: c4Run, c4Model, viewFiles, views, deployment, structurizr

Step 6 - Match the Context Names
  reads   the step files: step_4.yaml and step_5.yaml, and step_1.yaml for the RSDC
  reads   the C4 model, and the names of the RSDC when it exists
  writes  the C4 model: the system name, the names that the user changes, the components removed
  runs    structurizr validate and structurizr export, only when the C4 model changed
  writes  the step file: step_6.yaml: contextNames, systemName, removed, exported

Step 7 - Write the RSDC
  reads   the step files: step_4.yaml, step_5.yaml and step_6.yaml
  reads   the RSDC standard, the RSDC template, the STE rules, the target scripts and data, the C4 model
          and the view files
  writes  {target}/references/<system name>-RSDC.md
  runs    common/scripts/embed_views.py --doc --views: it puts the view files in the RSDC
  runs    common/scripts/depends_on.py record --target "[[RSDC-Skill-System-tmp]]" --config
  runs    common/scripts/depends_on.py record --target "[[ASD-STE100_ISSUE9.pdf]]" --config,
          and again with --target "[[ste-custom]]"
  writes  the step file: step_7.yaml: rsdc, lines, outcome, templateRecorded, views

Step 8 - Review the RSDC
  reads   the RSDC
  writes  the RSDC: the changes that the user chooses
  writes  the step file: step_8.yaml: findings, applied, lines

Step 9 - Check the RSDC
  runs    common/scripts/check_rsdc.py --rsdc --skill-name --c4 --work-dir
          ├─ reads the RSDC, the RSDC template and the C4 model
          ├─ writes the exports of the C4 model in c4-export/ of the Working Dir
          └─ writes what its STE check prints in ste/<system name>-RSDC.txt of the Working Dir
  reads   ste/<system name>-RSDC.txt
  writes  the RSDC: the corrections of each [FAIL], and of each STE finding
  writes  the step file: step_9.yaml: verdict, runs, warningsLeft, ste, steLeft

Step 10 - Make the Skill Cite the RSDC
  reads   the Skill Source, the Skill README when it exists, chapters 1 and 2 of the RSDC,
          and the README template
  writes  the Skill Source: the citations, and the parts that the system now owns removed
  writes  the Skill README: its ## Dataflow, or the whole file from the README template
          when the target skill has none, with what the Skill Source held of it
  runs    common/scripts/depends_on.py record, on a Skill README that it writes whole
  writes  the step file: step_10.yaml: changes, readmeWritten, findings, applied

Step 11 - Check the Skill's Citations
  reads   the step file: step_3.yaml
  runs    common/skills/compile-skill/scripts/scan_source.py --file
  runs    common/scripts/check_rsdc.py --rsdc --skill
  runs    common/scripts/depends_on.py record --target "[[<system name>-RSDC]]" --cited
  writes  the Skill Source, the Skill README and the RSDC: the corrections of each [FAIL],
          and the contracts added
  writes  the step file: step_11.yaml: scannerVerdict, inventoryMatches, checkerVerdict, runs,
          contractsAdded, dependencyRecorded

Step 12 - Write the MD Report
  reads   the step files of the run, and the MD report for a run step N
  runs    gen-rsdc-skill/scripts/gate.py --compare: the fingerprints of step_0.yaml against the files now
  writes  the MD report: report/gen-rsdc-skill/gen-rsdc-skill-{target}-{yymmdd}.{N}.md
  writes  the step file: step_12.yaml: mdReport, sections
```

沒有任何一次執行會讀 SKILL-tw.md、這份 README.md 或 README-tw.md。

# When the Skill Is Changed

`⇄`：兩份檔案一起改。
`─▶`：一份檔案依賴另一份的規定或格式。

```
gen-rsdc-skill/SKILL.md
 ├─⇄ gen-rsdc-skill/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ gen-rsdc-skill/README.md and README-tw.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ gen-rsdc-skill/scripts/gate.py, gate.md and gate-tw.md
 │     what Steps 0 and 12 say the Gate does, the files it guards, its messages and its exit codes
 │     └─⇄ gen-rsdc-skill/scripts/test_gate.py: the cases that examine the script
 ├─⇄ gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md and RSDC-Skill-System-tmp-tw.md
 │     the sections that Step 7 writes; the template records the RSDC standard, which Step 2 checks
 │     └─▶ common/references/RSDC-Standard.md and data-types.md
 ├─⇄ common/scripts/check_rsdc.py: the checks of Step 2, Step 9 and Step 11, and their exit status;
 │     --skill reads the Dataflow from the README.md beside the SKILL.md that Step 10 edits;
 │     gen-rsdc-app and check-rsdc run it too
 ├─▶ common/skills/asd-ste/references/ste-rules.md: the STE rules by which the skill writes the RSDC
 ├─▶ common/skills/compile-skill/scripts/scan_source.py: the step inventory and the exit status
 │     of Step 3 and Step 11; this README.md records SkillCompiler-RSDC.md, which its Dataflow cites
 ├─▶ common/scripts/depends_on.py: record, which Step 7 and Step 11 run
 ├─▶ common/scripts/embed_views.py: the {VIEW:<key>} lines that Step 7 writes, and its exit status
 ├─▶ common/skills/c4/SKILL.md: the C4 model, the view files and Structurizr local that Step 5
 │     gets, and the export that Step 6 does as the c4 skill does it
 ├─▶ common/skills/chinese/SKILL.md: the RSDC twin and the SKILL twin, which this skill leaves stale
 ├─▶ common/templates/README-tmp.md: the README.md that Step 10 writes in the target skill,
 │     and the ## Dataflow that it draws there
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/report-md-rules.md: the MD report's header and shape
 ├─▶ common/rules/run-data-rules.md: the step files, the run record and the Working Dir of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

gen-rsdc-skill/README.md
 ├─⇄ gen-rsdc-skill/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ the RSDCs and the edited target skills that earlier runs wrote: a change to the template,
      to Step 7 or to Step 10 leaves them in the old form until their next run; a target skill
      that a run before 2026-11-19 edited keeps a # Dataflow in its SKILL.md, which
      check_rsdc.py --skill fails
```

改動之後，做適用於它的檢查：

- `run_skill_checks.py gen-rsdc-skill`：它沒有 `[FAIL]` 行，而且你讀過每一個 `[WARN]`。
- `/check-skill gen-rsdc-skill`：每一項檢查都沒有問題，或你對每一個結果都做出決定。
- 在系統的暫存目錄，對一個只執行一支 script 的小 skill 的副本執行本 skill：確認 Step 9 與 Step 11 沒有 `[FAIL]` 行。

# Tracked Dependencies

header quote 列出一個檔案所依賴的檔案。
`depends_on.py check` 指出其中哪些檔案在 `depends_on.py record` 記錄之後改過。
為了讓 SKILL.md 保持精簡，這份 README.md 列出 SKILL.md 在 skill 之外所依賴的檔案。

```
gen-rsdc-skill/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/report-md-rules.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/skills/chinese/SKILL.md
  ─▶ common/skills/c4/SKILL.md
  ─▶ common/scripts/check_rsdc.py
  ─▶ common/scripts/embed_views.py
  ─▶ common/scripts/depends_on.py
  ─▶ common/skills/asd-ste/references/ste-rules.md
  ─▶ common/skills/compile-skill/scripts/scan_source.py
  ─▶ common/skills/compile-skill/references/SkillCompiler-RSDC.md, the sections that the Dataflow cites
```

如果 `depends_on.py check` 把其中某個檔案顯示為 CHANGED，就讀它的改動。
讓 SKILL.md 與這份 README.md 跟它一致，再以 `depends_on.py record` 重新記錄。
