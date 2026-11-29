# imp-home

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

這份 README.md 說明 imp-home skill 由哪些部分組成，以及它的 [SKILL.md](SKILL.md) 依賴哪些檔案。
skill 每次執行時，都會讀取整份 SKILL.md。
因此，執行時不需要的部分都放在這份 README.md。
SKILL.md 沒有連到這份 README.md 的連結，所以沒有任何一次執行會讀它。

修改本 skill 之前，先讀這份 README.md。
做完「When the Skill Is Changed」列出的每一項修改，再做那裡列出的檢查。
skill 的各個 step 怎麼寫，見 [skill-writing.md](../../rules/skill-writing.md)。

圖中的路徑都用簡寫：`imp-home/` 指 `skill-groups/common/skills/imp-home/`，`common/` 指 `skill-groups/common/`。
`{target}/` 指 prompt 指名的 target 目錄，`report/` 指 `{reportDir}/`，也就是 `config.yaml` 給出的 report 目錄。

# Overview

imp-home skill 以五個指令，管理一個具名 target 裡的 hub app。
hub 是一個 Node server，顯示一頁，`app.config.json` 裡的每個連結有一個按鈕。
要建立 target，或要寫出、修改、測試或執行 hub 時，使用它。

[SKILL.md](SKILL.md) 的 Workflow 裡的每個 step，以它的標題為名。
表中也寫出每個 step 的工作，以及它讀與寫的資料：

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | 找出 target 與指令，並檢查指令的順序 | config.yaml、prompt、.imp-home.json、imp-home/config.yaml、app.config.json | step_0.yaml |
| Step 1 - Setup the Target | 依一個 seed hub 建立 target 的框架，只做一次（setup） | step_0.yaml | target 框架、step_1.yaml、MD report |
| Step 2 - Generate the App | 依 RSDC 與 wireframe 寫出 app，並複製文件（gen） | step_0.yaml、Home-RSDC.md、Wireframe.md | server.js、app.css、文件、C4 model、.imp-home.json、step_2.yaml、MD report |
| Step 3 - Update the Target | 先修改文件，再修改程式碼（update） | step_0.yaml、imp-home/config.yaml | 文件、程式碼、.imp-home.json、step_3.yaml、MD report |
| Step 4 - Serve and Review the Target | 啟動 hub，並檢查與閱讀它（test），或只啟動它（run） | step_0.yaml、頁面、Home-RSDC.md、Wireframe.md | step_4.yaml、MD report |

除了 SKILL.md，skill 目錄裡各個 step 用到的檔：

- `config.yaml` —— seed 項目與 app 的登記表
- `scripts/setup_target.py` —— 建立 target 的框架
- `scripts/gate.py` —— 讓 lifecycle 或 prompt 不允許的 run 停下，並檢查 run 沒有改到 seed
- `scripts/test_hub.js` —— hub 的測試
- `references/Home-RSDC.md` —— hub 的設計，連同它的 twin
- `references/Wireframe.md` —— 頁面的 wireframe，連同它的 twin
- `server/` —— gen 複製到 target 的 hub 程式碼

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
    ANS>"Answers of the user"]
    CONFIG[/"config.yaml"/]
    SKCONF[/"skill config: config.yaml"/]
    OTHERCONF[/"configs of other skills"/]
    SEEDDOC[/"seed documents"/]
    SEEDMOD[/"seed model"/]
    MOUNTAPP[/"mounted apps: app.js"/]
    LIFE[("lifecycle record: .imp-home.json")]
    APPCONF[("app config: app.config.json")]
    FRAME[("target frame: public/, start.cmd, README.txt")]
    TCODE[("target code: server.js, public/app.css")]
    TDOCS[("target documents: docs/")]
    TMODEL[("target model: docs/c4/")]
    WD[("Working Dir: probes, target-copy/, test-hub/, c4-check/, the twin checks")]
    CK0[("Step file: step_0.yaml")]
    CK1[("Step file: step_1.yaml")]
    CK2[("Step file: step_2.yaml")]
    CK3[("Step file: step_3.yaml")]
    CK4[("Step file: step_4.yaml")]
    MD1[("MD report: Setup")]
    MD2[("MD report: Gen")]
    MD3[("MD report: Update")]
    MD4[("MD report: Serve and Review, or Serve")]
    ORIGIN>"Server origin"]

    USER --> PROMPT
    USER --> ANS
    PROMPT --> S0(["Step 0 - Warmup"])
    ANS --> S0
    CONFIG --> S0
    LIFE --> S0
    SKCONF --> S0
    OTHERCONF --> S0
    APPCONF --> S0
    MOUNTAPP --> S0
    TCODE --> S0
    TDOCS --> S0
    S0 --> CK0
    CK0 --> S1(["Step 1 - Setup the Target"])
    SKCONF --> S1
    MOUNTAPP --> S1
    S1 --> LIFE
    S1 --> APPCONF
    S1 --> FRAME
    S1 --> CK1
    S1 --> MD1
    CK0 --> S2(["Step 2 - Generate the App"])
    SEEDDOC --> S2
    SEEDMOD --> S2
    S2 --> TCODE
    S2 --> TDOCS
    S2 --> TMODEL
    S2 <--> LIFE
    S2 --> CK2
    S2 --> MD2
    CK0 --> S3[["Step 3 - Update the Target"]]
    ANS --> S3
    SKCONF --> S3
    S3 <--> TDOCS
    S3 <--> TCODE
    S3 <--> APPCONF
    S3 <--> TMODEL
    S3 <--> LIFE
    FRAME --> S3
    S3 --> WD
    S3 --> CK3
    S3 --> MD3
    CK0 --> S4[["Step 4 - Serve and Review the Target"]]
    TCODE --> S4
    APPCONF --> S4
    TDOCS --> S4
    S4 --> CK4
    S4 --> MD4
    S4 --> ORIGIN
    ORIGIN --> USER
    MD1 --> USER
    MD2 --> USER
    MD3 --> USER
    MD4 --> USER

    linkStyle 0,1,2,3,5,6,8,9,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47 stroke:#2563eb,stroke-width:2.5px
```

圖的讀法：

- 平行四邊形是 external input，旗形是 one-run data，圓柱是 record。
  external input 是 `config.yaml`、skill config、其他 skill 的 config、seed documents、seed model，以及每個 mounted app 的 `app.js`。
  one-run data 是 prompt、使用者的回答，以及 Step 4 顯示的 server origin。
  record 是每個 step 的 step 檔、每個 step 在 MD report 中的一節、target 的各個檔案，以及 Working Dir 裡的探測與副本。
  每個 step 也更新 run record，圖中不畫這個 record。
  圖中也不畫 Step 4 啟動的 server：它是一個執行中的程序，不是資料。
  圓角方框是 step。
  雙邊框是執行一個 RSDC system 之程式的 step：Step 3 與 Step 4 執行 hub，它讀寫的資料由 target 的 `docs/Home-RSDC.md` 的 Read/Write Table 給出。
- 六角形是 skill 外部的 role：使用者，提供 prompt 與回答，並閱讀 MD report 與 server origin。
- 實線箭頭沿著資料移動的方向搬移資料。
  雙頭箭頭是某個 step 既讀又寫的資料。
- 藍色箭頭搬移的資料會進入某個 record，或成為某個 record 的內容。
  其餘箭頭一律是黑色。
  只決定某個 step 如何運作的資料，箭頭是黑色，即使那個 step 會寫 record。
  例如 `config.yaml`、Step 0 從中尋找對 target 之宣告的其他 skill 的 config、Step 0 只確認是否存在的 target code 與 target documents，以及 Step 4 拿來和頁面比對的 target documents。
  Step 0 解析 prompt 時取得的輸入，以及它讀到的 phase、seed entry、link list 與 mount，箭頭是藍色，因為 Step 0 把它們寫進自己的 step 檔。
- command 決定這次執行怎麼走：Step 0 每次都執行，之後只執行其他 step 中的一個。
  Step 1 在 setup 時執行，Step 2 在 gen，Step 3 在 update，Step 4 在 test 與 run。
  因此，每次執行只寫 MD report 的一節。
- target 的各個檔案是不同 command 的執行依 lifecycle 的順序依序改動的 record。
  Step 1 為一個還沒有 lifecycle record 的 target 寫出 lifecycle record、app config 與 target frame；Step 2 寫出 target code、target documents 與 target model，並在 lifecycle record 加上一筆；Step 3 讀取並改動除了 target frame 以外的每一個，target frame 只有 Step 1 寫，Step 3 只把它連同整個 target 複製進 Working Dir 的 target-copy/。
  Step 0 讀的是先前的執行留下的樣子，之後它的 command 所指向的 step 才改動它們。
  第一次 update 之後，Step 0 拒絕 setup 與 gen，所以 Step 1 與 Step 2 不會再覆寫 Step 3 改過的內容。

## Step Purposes

每個 step，以它在 SKILL.md 中的標題為名，並附上它的 Purpose：要有這個 step 的原因。

- Step 0 - Warmup
  它確定這次執行要處理哪一個 target、適用哪一個 command，以及 lifecycle 是否允許，因為閘門必須在執行寫入任何東西之前擋下它：之後就沒有東西可以拒絕了。
- Step 1 - Setup the Target
  它在任何程式碼存在之前，給 hub 一個框架與一個身分，因此產生程式時已經知道它的 port、標題與按鈕，不必自己發明。
- Step 2 - Generate the App
  它在一次動作中把設計變成可運作的 app，並把那份設計留在它產出的程式碼旁邊，因此 hub 從來不會在沒有可以拿來核對的文件時存在。
- Step 3 - Update the Target
  它把一項變更先寫進設計，再寫進程式碼，因為只有這個順序，留下的文件之後才值得讀。
- Step 4 - Serve and Review the Target
  這是 target 唯一變成執行中的 server、再以讀者的方式被閱讀的地方，因為機器能檢查頁面的什麼，與只有人看得出什麼，是關於同一個執行中實例的兩個問題，在別的 step 問其中任何一個，問的都是一個沒有在執行的東西。

## Files Each Step Uses

這份 README.md 只說明一次，這個 skill 如何遵守 skill-writing.md 的「scripted-versus-not」規則：
**Step 0 執行 Gate，Step 1 執行 script，Step 3 執行兩支——一支比對 target documents 與 target model，一支只為了在拋棄式副本上再證明一次變更——Step 2 只在結束時再執行一次 Gate，每個 command 都如此，Step 4 兩者各半**，因為檢查 lifecycle 與 seed、寫出框架、比對設計與 model、啟動 server 與執行探測都是確定的，而判斷 prompt 要求什麼、從設計產生 app、改動設計與它所規範的程式碼，以及以讀者的方式閱讀頁面都是判斷，被要求產生 app 的程式只能宣稱它做了。
每個 step 也執行 step saver `common/scripts/save_step.py`，但只為了記錄這次執行。
這是程式就能做的固定寫入。
Step 4 同時有兩半，是因為它們是關於同一個執行中頁面的兩個問題，而它把它們稱為兩半，因此判斷的那一半不會被藏在檢查的那一半後面。

```
Step 0 - Warmup
  reads   config.yaml: reportDir, skillGroups
  reads   the prompt: the target, the command, the hub name, the mounts, the change requests,
          and run step N
  checks  that node answers
  reads   {target}/.imp-home.json: the phase, the history, modelLags and the hub name
  reads   imp-home/config.yaml: the seed entry and the app registry
  reads   {target}/app.config.json: the port and the link list, for each command but setup
  checks  that the app.js of each mount exists, and that the target code and the target documents exist
  checks  that imp-home/scripts/setup_target.py, scripts/test_hub.js, the seed documents and the seed model exist
  reads   the configs of other skills, for setup: a claim on the target
  checks  whether the port is taken
  runs    imp-home/scripts/gate.py: the lifecycle, the age of the target documents, the seed, the seed entry
          and the port of other targets, and run step N, as gate.md gives them
  writes  the step file: step_0.yaml

Step 1 - Setup the Target
  reads   the step file: step_0.yaml
  runs    imp-home/scripts/setup_target.py --hub --target --mount
          ├─ reads imp-home/config.yaml: the seed entry, and the app registry for each --mount
          ├─ checks that the app.js of each mount exists, and writes how many have none into README.txt
          └─ writes {target}/public/, app.config.json, start.cmd, README.txt and .imp-home.json
  runs    imp-home/scripts/gate.py --compare: the seed against seedFingerprint of step_0.yaml
  writes  the step file: step_1.yaml
  writes  the MD report: the Setup section

Step 2 - Generate the App
  reads   the step file: step_0.yaml
  reads   imp-home/references/: Home-RSDC.md, Wireframe.md and their twins
  writes  {target}/server.js and public/app.css
  writes  {target}/docs/: the four seed documents, amended where this gen departed from them
  writes  {target}/docs/c4/: workspace.dsl and views/ of the seed model
  runs    /c4 on the target, only when the structure of the code departed from the seed
  writes  {target}/.imp-home.json: a gen entry, and modelLags: true when the c4 skill should have run and did not, false otherwise
  runs    imp-home/scripts/gate.py --compare: the seed against seedFingerprint of step_0.yaml
  writes  the step file: step_2.yaml
  writes  the MD report: the Gen section

Step 3 - Update the Target
  reads   the step file: step_0.yaml
  writes  {target}/docs/: each change request, in both halves of the pair
  writes  {target}/server.js, public/app.css and app.config.json
  reads   imp-home/config.yaml: the app registry, for a mounts: change request
  runs    /c4 on the target, only when this update changed the structure of the code, or modelLags is true
          └─ writes {target}/docs/c4/: workspace.dsl and views/
  runs    common/scripts/check_rsdc.py --rsdc --c4 --work-dir, after /c4
          └─ reads docs/Home-RSDC.md and docs/c4/workspace.dsl, and writes its exports in c4-check/ of the Working Dir
  runs    common/scripts/check_rsdc.py --rsdc --tw --keep, and common/skills/chinese/scripts/check_parity.py, on the pairs this update changed
          └─ reads docs/Home-RSDC.md, docs/Wireframe.md and their twins, and writes rsdc-check-tw.txt and parity-wireframe.txt in the Working Dir
  writes  the Working Dir: the probes, and target-copy/, a throwaway copy of the whole target, target frame included
  runs    node imp-home/scripts/test_hub.js --run, on target-copy/, for an obligation that names it
          └─ writes its hub copy in test-hub/ of the Working Dir
  writes  {target}/.imp-home.json: an update entry, and modelLags
  runs    imp-home/scripts/gate.py --compare: the seed against seedFingerprint of step_0.yaml
  writes  the step file: step_3.yaml
  writes  the MD report: the Update section

Step 4 - Serve and Review the Target
  reads   the step file: step_0.yaml
  runs    node {target}/server.js, as a background process
          └─ reads app.config.json, and loads the app.js of each mount
  reads   {server origin}/healthz, and for test: the page, and each mount prefix
  reads   {target}/docs/Home-RSDC.md and Wireframe.md, for test
  runs    imp-home/scripts/gate.py --compare: the seed against seedFingerprint of step_0.yaml
  writes  the step file: step_4.yaml
  writes  the MD report: the Serve and Review section, or the Serve section for run
```

沒有任何一次執行會讀 SKILL-tw.md、這份 README.md 或 README-tw.md。

# When the Skill Is Changed

`⇄`：兩份檔案一起改。
`─▶`：一份檔案依賴另一份的規定或格式。

```
imp-home/SKILL.md
 ├─⇄ imp-home/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ imp-home/README.md and README-tw.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ imp-home/scripts/gate.py, gate.md and gate-tw.md: the rules that Step 0 and the last step of each command run,
 │     their messages and their exit codes, and seedFingerprint of step_0.yaml
 │     └─⇄ imp-home/scripts/test_gate.py: the cases that examine the script
 ├─⇄ imp-home/scripts/setup_target.py: the target frame, the lifecycle record and the checks of Step 1
 │     └─⇄ imp-home/scripts/test_setup_target.py: the cases that examine the script
 ├─⇄ imp-home/config.yaml: the seed entries and the app registry that Step 0 and Step 1 read
 ├─⇄ imp-home/server/ and imp-home/references/: the seed, the seed documents and the seed model
 │     that Step 2 generates from; Home-RSDC.md and its twin record the RSDC standard and RSDC-App-tmp
 ├─⇄ imp-home/scripts/test_hub.js: the obligations of the documents that Step 3 proves again
 ├─▶ common/skills/c4/SKILL.md: the target model that Step 2 and Step 3 have it draw again
 ├─▶ common/scripts/check_rsdc.py: the comparison of Step 3, with --rsdc, --c4 and --work-dir, and the twin check, with --tw and --keep
 ├─▶ common/skills/imp-app: the app.js of a mount, which it makes; its key in the app registry
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/report-md-rules.md: the MD report's header and shape
 ├─▶ common/rules/run-data-rules.md: the step files, the run record and the Working Dir of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

imp-home/README.md
 ├─⇄ imp-home/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ the targets that earlier runs set up, generated or updated: a change to the seed reaches no
      target already generated, and a change to the lifecycle record leaves them in the old form
```

改動之後，做適用於它的檢查：

- `run_skill_checks.py imp-home`：它沒有 `[FAIL]` 行，而且你讀過每一個 `[WARN]`。
- `/check-skill imp-home`：每一項檢查都沒有問題，或你對每一個結果都做出決定。
- 在系統的暫存目錄，對一個 target 執行每一個 command 一次，setup、gen 與 update 依 lifecycle 的順序，接著 test 與 run：確認 test 顯示 link list 的每一個按鈕；第一次 update 之後 gen 會被拒絕，由 `test_gate.py` 檢查。

# Tracked Dependencies

header quote 列出一個檔案所依賴的檔案。
`depends_on.py check` 指出其中哪些檔案在 `depends_on.py record` 記錄之後改過。
為了讓 SKILL.md 保持精簡，這份 README.md 列出 SKILL.md 在 skill 之外所依賴的檔案。

```
imp-home/README.md (and README-tw.md, which copies its header quote)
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
```

如果 `depends_on.py check` 把其中某個檔案顯示為 CHANGED，就讀它的改動。
讓 SKILL.md 與這份 README.md 跟它一致，再以 `depends_on.py record` 重新記錄。
