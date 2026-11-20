# imp-app

> [DFD.md](../../references/DFD.md)  `2026-11-19`  `f56fa30aed3c`
> [md-style.md](../../rules/md-style.md)  `2026-11-19`  `639a95083dd2`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-19`  `6481aa909f83`
> [report-md-rules.md](../../rules/report-md-rules.md)  `2026-11-19`  `334c73d8f31e`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-19`  `ea531d6111dc`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-19`  `a9b7c9c0176e`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-19`  `1e7522f7a2b1`
> [chinese/SKILL.md](../chinese/SKILL.md)  `2026-11-19`  `f8b850e8c038`
> [c4/SKILL.md](../c4/SKILL.md)  `2026-11-19`  `27ad1a84b385`
> [gen-rsdc-app/SKILL.md](../gen-rsdc-app/SKILL.md)  `2026-11-19`  `e6c15a8781bf`
> [check_rsdc.py](../../scripts/check_rsdc.py)  `2026-11-19`  `6de66c784fed`
> [RSDC-Standard.md](../../references/RSDC-Standard.md)  `2026-11-19`  `cfc7079a7135`

這份 README.md 說明 imp-app skill 由哪些部分組成，以及它的 [SKILL.md](SKILL.md) 依賴哪些檔案。
skill 每次執行時，都會讀取整份 SKILL.md。
因此，執行時不需要的部分都放在這份 README.md。
SKILL.md 沒有連到這份 README.md 的連結，所以沒有任何一次執行會讀它。

修改本 skill 之前，先讀這份 README.md。
做完「When the Skill Is Changed」列出的每一項修改，再做那裡列出的檢查。
skill 的各個 step 怎麼寫，見 [skill-writing.md](../../rules/skill-writing.md)。

圖中的路徑都用簡寫：`imp-app/` 指 `skill-groups/common/skills/imp-app/`，`common/` 指 `skill-groups/common/`。
`{appDir}/` 指 prompt 指名的 app dir，`work/` 指這次執行的 Working Dir，`wiki/` 指 `{wikiDir}/`，也就是 `config.yaml` 給出的 Obsidian vault。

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
    NOTES[/"referenced notes"/]
    OTHERCONF[/"configs of other skills"/]
    SKCONF[/"skill config: assets/config.yaml"/]
    TMPL[/"document templates"/]
    KEEP[("keep-English list")]
    LIFE[("lifecycle record: .imp-app.json")]
    CODE[("code files")]
    DOCS[("app documents: docs/")]
    PLOG[("prompt log: docs/Prompts.md")]
    C4[("C4 model: docs/c4/")]
    HAND[("gen-rsdc-app handoff file")]
    TARGET[("target app dirs")]
    COPY[("throwaway copies: {app}-copy-K/")]
    SNAP2[("snapshots of reverse: .playwright-cli/")]
    SNAP4[("snapshots of test: .playwright-cli/")]
    UT[("unit test results: unit-tests-K.json")]
    DEP[("deploy manifests: deploy-target-K.json")]
    DOCK[("doc data: code-diff-K.txt, doc-K/")]
    GIT[("git history")]
    CK0[("Step file: step_0.yaml")]
    CK1[("Step file: step_1.yaml")]
    CK2[("Step file: step_2.yaml")]
    CK3[("Step file: step_3.yaml")]
    CK4[("Step file: step_4.yaml")]
    CK5[("Step file: step_5.yaml")]
    CK6[("Step file: step_6.yaml")]
    CK7[("Step file: step_7.yaml")]
    MD1[("MD report: Vibe")]
    MD2[("MD report: Reverse")]
    MD3[("MD report: Update")]
    MD4[("MD report: Test")]
    MD5[("MD report: Start")]
    MD6[("MD report: Deploy")]
    MD7[("MD report: Doc")]

    USER --> PROMPT
    USER --> ANS
    PROMPT --> S0(["Step 0 - Warmup"])
    ANS --> S0
    CONFIG --> S0
    NOTES --> S0
    OTHERCONF --> S0
    SKCONF --> S0
    S0 <--> LIFE
    CODE --> S0
    DOCS --> S0
    S0 <--> CK0
    CK0 --> S1(["Step 1 - Vibe-code the App"])
    ANS --> S1
    S1 <--> CODE
    S1 <--> PLOG
    S1 <--> LIFE
    S1 <--> CK1
    S1 <--> MD1
    CK0 --> S2(["Step 2 - Reverse-engineer the Documents"])
    CODE --> S2
    PLOG --> S2
    TMPL --> S2
    ANS --> S2
    S2 <--> DOCS
    S2 <--> C4
    S2 <--> HAND
    S2 --> SNAP2
    S2 <--> LIFE
    S2 --> CK2
    S2 --> MD2
    CK0 --> S3(["Step 3 - Update the Code"])
    DOCS --> S3
    ANS --> S3
    S3 <--> CODE
    S3 <--> COPY
    S3 <--> PLOG
    S3 <--> LIFE
    S3 <--> CK3
    S3 <--> MD3
    CK0 --> S4(["Step 4 - Test the App"])
    CODE --> S4
    DOCS --> S4
    S4 <--> UT
    S4 --> SNAP4
    S4 <--> CK4
    S4 <--> MD4
    CK0 --> S5(["Step 5 - Start the App"])
    CODE --> S5
    S5 <--> CK5
    S5 <--> MD5
    CK0 --> S6(["Step 6 - Deploy the App to a Target"])
    CODE --> S6
    SKCONF --> S6
    S6 <--> TARGET
    S6 <--> DEP
    S6 <--> LIFE
    S6 <--> CK6
    S6 <--> MD6
    CK0 --> S7(["Step 7 - Write the Documents"])
    CODE --> S7
    ANS --> S7
    S7 <--> DOCS
    S7 <--> PLOG
    S7 <--> C4
    S7 <--> DOCK
    S7 <--> UT
    S7 <--> LIFE
    S7 <--> CK7
    S7 <--> MD7
    DOCS --> USER
    MD1 --> USER
    MD2 --> USER
    MD3 --> USER
    MD4 --> USER
    MD5 --> USER
    MD6 --> USER
    MD7 --> USER
    KEEP --> S7
    S2 <--> KEEP
    S2 <--> GIT
    GIT --> S0
    GIT --> S7

    linkStyle 0,1,2,3,5,7,8,9,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,79,80,81,82 stroke:#2563eb,stroke-width:2.5px
```

圖的讀法：

- 平行四邊形是 external input，旗形是 one-run data，圓柱是 record。
  external input 是 `config.yaml`、referenced notes、其他 skill 的 config、skill config 與 document templates。
  one-run data 是 prompt 與使用者的回答。
  record 是每個 step 的 step 檔、每個 step 在 MD report 中的一節、app dir 的各個檔案、gen-rsdc-app 的 handoff file、Step 2 中 gen-rsdc-app 所執行的 chinese skill 可以加進一個 term 的 keep-English list、git history、target 的 app dir，以及 Working Dir 裡的檔案。
  每個 step 也把它的時間與模型加進 run record，圖中不畫這個 record。
  圖中也不畫 step 啟動的 server：app，或 c4 skill 留著在跑的 Structurizr local；它們都是執行中的程序，不是資料。
  圓角方框是 step。
- 六角形是 skill 外部的 role：使用者，提供 prompt 與回答，並閱讀 MD report 與 app documents。
- 實線箭頭沿著資料移動的方向搬移資料。
  雙頭箭頭是某個 step 既讀又寫的資料。
- 藍色箭頭搬移的資料會進入某個 record，或成為某個 record 的內容。
  其餘箭頭一律是黑色。
  只決定某個 step 如何運作的資料，箭頭是黑色，即使那個 step 會寫 record。
  例如 `config.yaml`、其他 skill 的 config、Step 7 交給 RSDC Checker 的 keep-English list、`step_0.yaml` 交給 Step 2 的路徑，以及只決定 Step 3 怎麼做的回答。
- command 決定這次執行怎麼走：Step 0 每次都執行，之後只執行其他 step 中的一個。
  Step 1 在 vibe 時執行，Step 2 在 reverse，Step 3 在 update，Step 4 在 test，Step 5 在 start，Step 6 在 deploy，Step 7 在 doc。
  因此，每次執行只寫 MD report 的一節，每個 step 也只寫 Working Dir 裡它自己的檔案；寫出編號 `K` 之檔案的 step，會先讀已經有哪些編號。
- app dir 的各個檔案是不同 command 的執行依 lifecycle 的順序依序改動的 record。
  Step 0 讀的是先前的執行留下的樣子；對 adopted 的 app dir，或第一次 update 的 code hashes，它也可能先寫 lifecycle record。
  Step 2 只透過 gen-rsdc-app 讀 app documents 與 C4 model：gen-rsdc-app 會讀已經存在之 design pair 的名稱，c4 skill 更新已經存在的 C4 model 時會保留每個元素的名稱與 deployment。
  Step 0 的閘門在 phase 不再是 vibe 時拒絕 vibe，在 update 或 doc 之後拒絕 reverse，所以 Step 1 與 Step 2 不會再覆寫 Step 3 與 Step 7 改過的內容。
  Step 0 與 Step 7 只透過 code hasher 讀 git history：HEAD 的 commit，以及自 code hashes 記下的那個 commit 以來的 diff；Step 2 只在使用者同意時，經 gen-rsdc-app 的 chinese skill 寫它。

## Step Purposes

每個 step，以它在 SKILL.md 中的標題為名，並附上它的 Purpose：要有這個 step 的原因。

- Step 0 - Warmup
  它確定這次執行要處理哪一個 app dir、適用哪一個 command，以及 lifecycle 是否允許，因為閘門必須在執行寫入任何東西之前擋下它：之後就沒有東西可以拒絕了。
- Step 1 - Vibe-code the App
  它讓這個 app 透過被建造而被找到：這是唯一一個散文直接變成程式碼的階段，因為一開始還沒有東西可以描述，那時寫的文件描述的是一個猜測。
- Step 2 - Reverse-engineer the Documents
  它把這個 app 是什麼寫下來，從 app 本身推導，而不是從當初被要求的內容：這是一個 app 從一段對話變成後來的讀者可以拿來核對的東西的那一刻。
- Step 3 - Update the Code
  它把程式碼改成一行需求所要求的，而不改其他東西，因此使用者可以在任何東西被寫下之前先試用它，因為在使用者看過改動之前寫的文件記錄的是猜測，而每次猜錯都要重寫一次。
- Step 4 - Test the App
  這是唯一一個追問這個 app 對不對的地方，用的是回答不同問題的兩種方式：機器能檢查它的什麼，以及只有看著頁面的讀者看得出什麼。
- Step 5 - Start the App
  它為只想用這個 app 的人把它帶起來，並且不向他們收取別的代價，因為一次以頁面判定作結的 start 就成了 test，比兩者都糟，因為呼叫的人兩者都沒有要求。
- Step 6 - Deploy the App to a Target
  它是唯一一個把這個 app 寫到 target list 指名之機器上的 step，因此只在使用者指名一個 target 時才執行：寫到別人的機器上不是預設，而一次同時交付 app 的 start 或 test 會在沒有被要求時就這麼做。
- Step 7 - Write the Documents
  一旦使用者認為一個 cycle 的改動對了，它就讓 app documents 跟上程式碼：在改動定案之後只寫一次，記錄的是決定了什麼，而不是試過的每一個猜測，而一個獨立的 command 正是使用者說改動已經定案的方式。

## Files Each Step Uses

這份 README.md 只說明一次，這個 skill 如何遵守 skill-writing.md 的「scripted-versus-not」規則：
**Step 0、4、6 與 7 執行 script，Step 1、2、3 與 5 不執行**，因為取得一次執行的 Run Number、拿程式碼比對它的 hash、找出並執行測試，以及把一棵目錄樹複製到審閱過的目的地都是確定的，而從散文寫出 app、從原始碼推導設計、把程式碼改成一行需求、把改動寫進文件，以及以使用者的方式閱讀頁面都是判斷；被要求寫 app 或推導設計的程式只能宣稱它做了，Step 2 把 design pair 交給 gen-rsdc-app，Step 5 則是一道指令與一個請求，包成程式只會把它們藏起來。
Step 4 承載那道切分的兩半，並把它們稱為兩半，因此判斷的那一半不會被藏在檢查的那一半後面；Step 7 在撰寫的前後執行它的 script，而撰寫仍是判斷。
Step 1、2、3、4、5 與 6 也以 `node` 啟動這個 app，Step 2 與 Step 4 則以 playwright-cli 操作它的頁面：它們啟動或讀取 step 所判斷的東西，不是本 skill 的 script。

```
Step 0 - Warmup
  reads   config.yaml: wikiDir, vaultName, skillGroups
  reads   the prompt: the app dir, the command, the target, the requirements, and run step N
  checks  that node and python answer, and, for test and reverse, that playwright-cli answers
  reads   wiki/write-note/: each referenced note
  reads   {appDir}/.imp-app.json: the phase and the history; writes it for an adopted app dir
  runs    imp-app/scripts/code_hashes.py --compare, or --record for an update with no code hashes
  reads   the configs of other skills, for a first vibe: a claim on the app dir
  reads   {appDir}/app.config.json: the port
  reads   imp-app/assets/config.yaml, for deploy: the target list
  runs    imp-app/scripts/resolve_session.py --app --command
          └─ reads the step_0.yaml of earlier runs, and writes the run record of a new run
  writes  the step file: step_0.yaml

Step 1 - Vibe-code the App
  reads   the step file: step_0.yaml, and {appDir}/docs/Prompts.md
  writes  the code files of {appDir}/, in the fixed shape, and the unit tests
  runs    node {appDir}/server.js, to prove each change, and stops it, and requires app.js
  writes  {appDir}/docs/Prompts.md and {appDir}/.imp-app.json: a vibe entry
  writes  the step file: step_1.yaml: one more round
  writes  the MD report: the Vibe section

Step 2 - Reverse-engineer the Documents
  reads   the step file: step_0.yaml, and {appDir}/docs/Prompts.md
  runs    /gen-rsdc-app on the app dir, with {appDir}/docs/Prompts.md
          ├─ writes {appDir}/docs/{app}-RSDC.md and its twin, and {appDir}/docs/c4/
          ├─ writes a term into common/references/tw-keep-english.md, through the chinese skill
          └─ writes handoff/gen-rsdc-app/{yymmdd}.{N}.md, which this step reads
  runs    node {appDir}/server.js, and playwright-cli from work/, and stops the server
          └─ writes the snapshots in work/.playwright-cli/
  writes  {appDir}/docs/Wireframe.md and Wireframe-tw.md, from imp-app/assets/Wireframe-tmp.md
  writes  {appDir}/.imp-app.json: a reverse entry
  writes  the step file: step_2.yaml
  writes  the MD report: the Reverse section

Step 3 - Update the Code
  reads   the step file: step_0.yaml, and {appDir}/docs/Prompts.md for the rounds of the cycle
  reads   {appDir}/docs/: where each requirement will land
  writes  the code files of {appDir}/, and the unit tests
  writes  work/{app}-copy-K/: the throwaway copy that the probes run on
  runs    node work/{app}-copy-K/server.js, on a spare port, for the probes, and stops it
  writes  {appDir}/docs/Prompts.md and {appDir}/.imp-app.json: an update entry
  writes  the step file: step_3.yaml: one more update
  writes  the MD report: the Update section

Step 4 - Test the App
  reads   the step file: step_0.yaml
  runs    imp-app/scripts/run_tests.py --app-dir --out
          └─ writes work/unit-tests-K.json
  runs    node {appDir}/server.js, as a background process, and playwright-cli from work/
          └─ writes the snapshots in work/.playwright-cli/
  reads   {appDir}/docs/Wireframe.md: the page is reconciled against it
  writes  the step file: step_4.yaml: one more test
  writes  the MD report: the Test section

Step 5 - Start the App
  reads   the step file: step_0.yaml
  runs    node {appDir}/server.js, as a background process, and asks /healthz
  writes  the step file: step_5.yaml: one more start
  writes  the MD report: the Start section

Step 6 - Deploy the App to a Target
  reads   the step file: step_0.yaml
  runs    node {appDir}/server.js, to prove that the app starts here
  runs    imp-app/scripts/deploy_app.py --app-dir --target --out
          ├─ reads imp-app/assets/config.yaml: the target list
          ├─ writes the code and its own app.config.json into each target app dir
          └─ writes work/deploy-<target>-K.json
  writes  {appDir}/.imp-app.json: a deploy entry
  writes  the step file: step_6.yaml: one more deploy
  writes  the MD report: the Deploy section

Step 7 - Write the Documents
  reads   the step file: step_0.yaml, and {appDir}/docs/Prompts.md for the update rounds of the cycle
  runs    imp-app/scripts/code_hashes.py --compare --diff --out
          └─ writes work/code-diff-K.txt
  runs    imp-app/scripts/run_tests.py --app-dir --out, when a code file changed
  writes  {appDir}/docs/: each change, in both halves of each pair
  runs    /c4 on the app dir
          └─ writes {appDir}/docs/c4/
  runs    common/scripts/check_rsdc.py --rsdc --c4 --work-dir, and --tw --keep
          └─ writes work/doc-K/c4-export/
  runs    imp-app/scripts/code_hashes.py --record
  writes  {appDir}/docs/Prompts.md and {appDir}/.imp-app.json: a doc entry
  writes  the step file: step_7.yaml: one more doc
  writes  the MD report: the Doc section
```

沒有任何一次執行會讀 SKILL-tw.md、這份 README.md 或 README-tw.md。

# When the Skill Is Changed

`⇄`：兩份檔案一起改。
`─▶`：一份檔案依賴另一份的規定或格式。

```
imp-app/SKILL.md
 ├─⇄ imp-app/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ imp-app/README.md and README-tw.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ imp-app/scripts/resolve_session.py, code_hashes.py, run_tests.py and deploy_app.py
 │     what each step says that each script does, its arguments, its JSON and its exit status
 ├─⇄ imp-app/assets/Wireframe-tmp.md: the wireframe pair that Step 2 writes and Step 7 changes
 ├─⇄ imp-app/assets/config.yaml: the target list that Step 0 and Step 6 read
 ├─▶ common/skills/gen-rsdc-app/SKILL.md: its prompt, the design pair and its handoff file, which
 │     Step 2 reads; and RSDC-App-tmp.md, the design template of the design pair
 ├─▶ common/skills/c4/SKILL.md: the C4 model that Step 7 has it draw again
 ├─▶ common/scripts/check_rsdc.py: the checks of Step 7, with --c4, --work-dir, --tw and --keep
 ├─▶ common/references/RSDC-Standard.md: what each chapter of the design pair holds, which MUST FOLLOW obeys and Step 0 checks
 ├─▶ external/skills/playwright-cli: how Step 2 and Step 4 drive the page
 ├─▶ common/skills/imp-home: mounts an app through its app.js, and names imp-app as its owner skill
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/report-md-rules.md: the MD report's header and shape
 ├─▶ common/rules/run-data-rules.md: the step files, the run record, the Working Dir and the handoff file of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

imp-app/README.md
 ├─⇄ imp-app/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ the app dirs that earlier runs built, documented and changed: a change to the fixed shape or
      to the lifecycle record leaves them in the old form until a command changes them
```

改動之後，做適用於它的檢查：

- 對 SKILL.md 與 SKILL-tw.md、README.md 與 README-tw.md 各執行一次 `check_parity.py`：兩次檢查都沒有 `[FAIL]` 行。
- 對這份 README.md 執行 `depends_on.py check`：header quote 中的每一個檔案都是 UNCHANGED，或你讀過改動並重新記錄該檔案。
- `/check-skill imp-app`：每一項檢查都沒有問題，或你對每一個結果都做出決定。
- 在系統的暫存目錄，依 lifecycle 的順序，對一個 app dir 執行每一個 command：確認 reverse 之後 vibe 會被拒絕，第一次 update 之後 reverse 會被拒絕。

# Tracked Dependencies

header quote 列出一個檔案所依賴的檔案。
`depends_on.py check` 指出其中哪些檔案在 `depends_on.py record` 記錄之後改過。
為了讓 SKILL.md 保持精簡，這份 README.md 列出 SKILL.md 在 skill 之外所依賴的檔案。

```
imp-app/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/report-md-rules.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/skills/chinese/SKILL.md
  ─▶ common/skills/c4/SKILL.md
  ─▶ common/skills/gen-rsdc-app/SKILL.md
  ─▶ common/scripts/check_rsdc.py
  ─▶ common/references/RSDC-Standard.md
```

如果 `depends_on.py check` 把其中某個檔案顯示為 CHANGED，就讀它的改動。
讓 SKILL.md 與這份 README.md 跟它一致，再以 `depends_on.py record` 重新記錄。
