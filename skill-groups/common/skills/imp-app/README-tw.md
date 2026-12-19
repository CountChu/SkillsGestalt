# imp-app

> [DFD.md](../../references/DFD.md)  `2026-11-30`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-12-03`  `686e306bbbe6`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-12-03`  `ff8cab543ae1`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-30`  `52daef7b135d`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-12-04`  `cdadc8fef65a`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-12-04`  `b4b31ec19352`
> [chinese/SKILL.md](../chinese/SKILL.md)  `2026-12-04`  `1a962aeaf232`
> [c4/SKILL.md](../c4/SKILL.md)  `2026-12-04`  `62e8236b2ce2`
> [gen-rsdc-app/SKILL.md](../gen-rsdc-app/SKILL.md)  `2026-12-04`  `1c2feb641564`
> [check_rsdc.py](../../scripts/check_rsdc.py)  `2026-12-02`  `5b2f33a44fd7`
> [RSDC-Standard.md](../../references/RSDC-Standard.md)  `2026-11-30`  `ff9f1b920853`
> [ste-rules.md](../asd-ste/references/ste-rules.md)  `2026-11-30`  `95af3501355c`

修改本 skill 之前，先讀這份 README.md。
做完「When the Skill Is Changed」列出的每一項修改，再做那裡列出的檢查。

圖中的路徑都用簡寫：`imp-app/` 指 `skill-groups/common/skills/imp-app/`，`common/` 指 `skill-groups/common/`。
`{appDir}/` 指 prompt 指名的 app dir，`work/` 指這次執行的 Working Dir，`wiki/` 指 `{llmWikiDir}/`，也就是 `config.yaml` 給出的 LLM wiki。

# Overview

imp-app skill 依使用者的文字做出一個本機的 web app，並以七個指令管理它。
用於一個小 app：一個 Node server 與一個 Python kernel，只用標準函式庫。
指令的順序只往一個方向走，由 app dir 裡的 `.imp-app.json` 檔記錄。

[SKILL.md](SKILL.md) 的 Workflow 裡的每個 step，以它的標題為名。

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | 找出 app dir 與指令，並檢查指令的順序 | config.yaml、prompt、.imp-app.json、app.config.json | step_0.yaml、.imp-app.json |
| Step 1 - Vibe-code the App | 依文字做出或修改 app（vibe） | step_0.yaml、History.md | 程式碼與 unit test、History.md、.imp-app.json、step_1.yaml |
| Step 2 - Reverse-engineer the Documents | 依原始碼與頁面寫出 RSDC 與 wireframe 的兩組文件（reverse） | step_0.yaml、History.md、Wireframe-tmp.md | 文件、History.md、.imp-app.json、step_2.yaml |
| Step 3 - Update the Code | 只修改程式碼，讓使用者試用（update） | step_0.yaml、History.md、文件 | 程式碼與 unit test、History.md、.imp-app.json、step_3.yaml |
| Step 4 - Test the App | 執行 unit test，接著在瀏覽器裡操作頁面（test） | step_0.yaml、Wireframe.md | History.md、step_4.yaml |
| Step 5 - Start the App | 啟動 app 並給出它的位址（start） | step_0.yaml | step_5.yaml |
| Step 6 - Deploy the App to a Target | 把 app 複製到清單中的一個 target（deploy） | step_0.yaml、assets/config.yaml | History.md、.imp-app.json、step_6.yaml |
| Step 7 - Write the Documents | 把程式碼的修改寫進文件（doc） | step_0.yaml、History.md、程式碼、.imp-app.json、上一次 doc 的 step_7.yaml | 文件、History.md、.imp-app.json、step_7.yaml |

除了 SKILL.md，skill 目錄裡各個 step 用到的檔：

- `scripts/code_hashes.py` —— 記錄程式碼檔的 hash，並比對它們
- `scripts/make_copy.py` —— 做出 app dir 的拋棄式副本，給在備用通訊埠上跑的伺服器用
- `scripts/gate.py` —— 讓 lifecycle、target 或 platform 不允許的 run 停下，並說出程式碼何時又改過
- `scripts/lifecycle.py` —— 把一個指令的那一筆追加到 lifecycle record
- `scripts/resolve_session.py` —— 找出 app dir 與指令的 session
- `scripts/run_app_tests.py` —— 執行 app 的 unit test
- `scripts/deploy_app.py` —— 把 app 複製到 target
- `assets/Wireframe-tmp.md` —— wireframe template
- `assets/config.yaml` —— target 的清單

沒有 step 執行這些 script 的 test：改了一個 script 之後，執行它的 test。

- `scripts/test_code_hashes.py` —— 檢查 `code_hashes.py` 的 case
- `scripts/test_make_copy.py` —— 檢查 `make_copy.py` 的 case
- `scripts/test_gate.py` —— 檢查 `gate.py` 的 case
- `scripts/test_lifecycle.py` —— 檢查 `lifecycle.py` 的 case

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
    PLOG[("docs/History.md")]
    C4[("C4 model: docs/c4/")]
    HAND[("gen-rsdc-app handoff file")]
    TARGET[("target app dirs")]
    COPY[("throwaway copies: {app name}-copy-K/")]
    DRAFT[("drafts of the C4 model: dsl-draft-K/")]
    PROBES[("probe results: update-K-probes.txt, update-K-server.log")]
    PROBES1[("probe results of vibe: vibe-K-probes.txt, vibe-K-server.log")]
    SNAP2[("snapshots of reverse: .playwright-cli/, reverse-K-*.yaml, reverse-K-server.log")]
    PAR2[("parity of the wireframe pair: reverse-K-parity-wireframe.txt")]
    SNAP3[("snapshots of update: .playwright-cli/")]
    SNAP4[("snapshots of test: .playwright-cli/, test-K-*.yaml, test-K-server.log")]
    SNAP7[("snapshots of doc: .playwright-cli/")]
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
    CK0 --> S2(["Step 2 - Reverse-engineer the Documents"])
    CODE --> S2
    S2 <--> PLOG
    TMPL --> S2
    ANS --> S2
    S2 <--> DOCS
    S2 <--> C4
    S2 <--> HAND
    S2 --> SNAP2
    S2 <--> LIFE
    S2 --> CK2
    CK0 --> S3(["Step 3 - Update the Code"])
    DOCS --> S3
    ANS --> S3
    S3 <--> CODE
    S3 <--> COPY
    S3 <--> UT
    S3 --> PROBES
    C4 --> S3
    S3 <--> DRAFT
    S3 <--> PLOG
    S3 <--> LIFE
    S3 <--> CK3
    CK0 --> S4(["Step 4 - Test the App"])
    CODE --> S4
    DOCS --> S4
    S4 <--> UT
    S4 --> SNAP4
    S4 <--> CK4
    S4 <--> PLOG
    CK0 --> S5(["Step 5 - Start the App"])
    CODE --> S5
    S5 <--> CK5
    CK0 --> S6(["Step 6 - Deploy the App to a Target"])
    CODE --> S6
    SKCONF --> S6
    S6 <--> TARGET
    S6 <--> DEP
    S6 <--> LIFE
    S6 <--> CK6
    S6 <--> PLOG
    CK0 --> S7(["Step 7 - Write the Documents"])
    CODE --> S7
    ANS --> S7
    S7 <--> DOCS
    S7 <--> PLOG
    S7 <--> C4
    S7 <--> DOCK
    S7 --> SNAP7
    S7 <--> UT
    S7 <--> LIFE
    S7 <--> CK7
    DOCS --> USER
    PLOG --> USER
    S7 <--> KEEP
    S2 <--> KEEP
    S2 <--> GIT
    GIT --> S0
    GIT --> S7
    S2 --> PAR2
    S3 --> SNAP3
    S1 --> PROBES1
    S1 --> UT
    S2 <--> COPY
    S7 <--> COPY
    linkStyle 0,1,2,3,5,8,9,11,12,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,29,30,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,72,73,74,75,76,77,78,79,80,81,82 stroke:#2563eb,stroke-width:2.5px

```

圖的讀法：

- 平行四邊形是 external input，旗形是 one-run data，圓柱是 record。
  external input 是 `config.yaml`、referenced notes、其他 skill 的 config、skill config 與 document templates。
  one-run data 是 prompt 與使用者的回答。
  record 是每個 step 的 step 檔、app dir 的各個檔案（其中包括 History.md）、gen-rsdc-app 的 handoff file、chinese skill 可以加進一個 term 的 keep-English list（在 Step 2 由 gen-rsdc-app 執行它，或由 Step 7 執行它時）、git history、target 的 app dir，以及 Working Dir 裡的檔案，其中包括 Step 1 與 Step 3 的探測結果、Step 2 的 wireframe pair 的 parity 輸出，以及 Step 2、Step 3、Step 4 與 Step 7 的 snapshot。
  每個 step 也以 `common/scripts/save_step.py` 存它的 step file 並更新 run record。
  圖中不畫 run record。
  圖中也不畫 step 啟動的 server：app，或 c4 skill 留著在跑的 Structurizr local；它們都是執行中的程序，不是資料。
  圓角方框是 step。
- 六角形是 skill 外部的 role：使用者，提供 prompt 與回答，並閱讀 History.md 與 app documents。
- 實線箭頭沿著資料移動的方向搬移資料。
  雙向箭頭是一個 step 讀了又寫的 record。
- 藍色箭頭搬移的資料會進入某個 record，或成為某個 record 的內容。
  其餘箭頭一律是黑色。
  例如 `config.yaml`、其他 skill 的 config、`step_0.yaml` 交給 Step 2 的路徑，以及只決定 Step 3 怎麼做的回答。
- command 決定這次執行怎麼走：Step 0 每次都執行，之後只執行其他 step 中的一個。
  Step 1 在 vibe 時執行，Step 2 在 reverse，Step 3 在 update，Step 4 在 test，Step 5 在 start，Step 6 在 deploy，Step 7 在 doc。
  因此，每次執行最多往 History.md 追加一筆，每個 step 也只寫 Working Dir 裡它自己的檔案；寫出編號 `K` 之檔案的 step，會先讀已經有哪些編號，或是沿用它做出的拋棄式副本的 `K`，就像 Step 2、Step 3 與 Step 7 對它們掃描或探測的檔案那樣。
- app dir 的各個檔案是不同 command 的執行依 lifecycle 的順序依序改動的 record。
  Step 0 讀的是先前的執行留下的樣子；對 adopted 的 app dir，或第一次 update 的 code hashes，它也可能先寫 lifecycle record。
  Step 2 只透過 gen-rsdc-app 讀 app documents 與 C4 model：gen-rsdc-app 會讀已經存在之 design pair 的名稱，c4 skill 更新已經存在的 C4 model 時會保留每個元素的名稱與 deployment。
  Step 0 的閘門在 phase 不再是 vibe 時拒絕 vibe，在 update 或 doc 之後拒絕 reverse，所以 Step 1 與 Step 2 不會再覆寫 Step 3 與 Step 7 改過的內容。
  Step 0 與 Step 7 透過 code_hashes.py 讀 git history：HEAD 的 commit，以及自 code hashes 記下的那個 commit 以來的 diff；Step 7 也透過 chinese skill 讀它，chinese skill 找不到 twin 的 commit，於是整份重翻 twin。
  Step 7 把那份 diff 交給 c4 skill，連同上一次 doc 的 step 檔給出的 c4 skill 那次執行，因此 c4 skill 可以從那次執行的 C4 model 開始；圖中沒有畫出另一次執行的 step 檔。
  Step 2 只在使用者同意時，經 gen-rsdc-app 的 chinese skill 寫它，並婉拒 chinese skill 為 wireframe pair 提議的 commit；Step 7 婉拒 chinese skill 提議的 commit。

## Step Purposes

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

**Step 0、1、2、3、4、6 與 7 執行 script，Step 5 不執行**，因為檢查 lifecycle、target 與 platform、取得一次執行的 Run Number、拿程式碼比對它的 hash、找出並執行測試，以及把一棵目錄樹複製到審閱過的目的地都是確定的，而從散文寫出 app、從原始碼推導設計、把程式碼改成一行需求、把改動寫進文件，以及以使用者的方式閱讀頁面都是判斷；被要求寫 app 或推導設計的程式只能宣稱它做了，Step 2 把 design pair 交給 gen-rsdc-app、只執行 copy maker，Step 5 則是一道指令與一個請求，包成程式只會把它們藏起來。
`lifecycle.py` 把一個 step 的指令記進 lifecycle record，`save_step.py` 存每個 step file。
這兩個 script 保存記錄，不做 step 的工作。
Step 4 承載那道切分的兩半，並把它們稱為兩半，因此判斷的那一半不會被藏在檢查的那一半後面；Step 1 與 Step 3 只把 unit test 交給 run_app_tests.py，Step 3 交的是它拋棄式副本的，而寫程式碼仍是判斷；Step 7 在撰寫的前後執行它的 script，而撰寫仍是判斷。
Step 1、2、3、4、5 與 6 也以 `node` 啟動這個 app，Step 7 則在一項改動落在 wireframe pair 時啟動它；Step 2、Step 3、Step 4 與 Step 7 以 playwright-cli 操作它的頁面：它們啟動或讀取 step 所判斷的東西，不是本 skill 的 script。
Step 2、Step 3 與 Step 7 在 make_copy.py 做出的拋棄式副本上啟動它，因此掃描或探測的伺服器不會寫進 app dir 的本機資料。

```
Step 0 - Warmup
  reads   config.yaml: llmWikiDir, skillGroups
  reads   the prompt: the app dir, the command, the target, and the requirements
  checks  that node and python answer, and, for test, reverse and doc, that playwright-cli answers
  reads   wiki/write-note/: each referenced note
  runs    imp-app/scripts/gate.py: the lifecycle, the code against its hashes, the target of a deploy and the platform,
          as gate.md gives them
          └─ runs code_hashes.py --compare
  reads   {appDir}/.imp-app.json: the phase and the history
  reads   the configs of other skills, for a first vibe: a claim on the app dir
  reads   {appDir}/app.config.json: the port
  reads   imp-app/assets/config.yaml, for deploy: the target list
  runs    imp-app/scripts/resolve_session.py --app --command --prompt --model
          └─ reads the step_0.yaml of earlier runs, and has common/scripts/save_step.py write the run record of a new run
  writes  {appDir}/.imp-app.json for an adopted app dir, but not for test or start, with lifecycle.py --run
  runs    imp-app/scripts/code_hashes.py --record, for an update with no code hashes
  writes  the step file: step_0.yaml

Step 1 - Vibe-code the App
  reads   the step file: step_0.yaml, and the vibe, update and doc entries of {appDir}/docs/History.md
  writes  the code files of {appDir}/, in the fixed shape, and the unit tests
  runs    node {appDir}/server.js, to prove each change, and stops it, and requires app.js
          └─ writes work/vibe-K-probes.txt and work/vibe-K-server.log
  runs    imp-app/scripts/run_app_tests.py --app-dir --out
          └─ writes work/unit-tests-K.json
  writes  {appDir}/docs/History.md and {appDir}/.imp-app.json: a vibe entry, the second with lifecycle.py
  writes  work/step_1-rounds.json: the entry of this round
  writes  the step file: step_1.yaml: one more round, with save_step.py --append
          └─ save_step.py reads work/step_1-rounds.json: rounds

Step 2 - Reverse-engineer the Documents
  reads   the step file: step_0.yaml, and {appDir}/docs/History.md
  runs    /gen-rsdc-app on the app dir, with {appDir}/docs/History.md
          ├─ writes {appDir}/docs/{app name}-RSDC.md and its twin, and {appDir}/docs/c4/
          ├─ writes a term into common/references/tw-keep-english.md, through the chinese skill
          └─ writes handoff/gen-rsdc-app/{yymmdd}.{N}.md, which this step reads
  runs    imp-app/scripts/make_copy.py --app-dir --out --port, with --with-docs when the page reads docs/
          ├─ reads the code files of {appDir}/, and docs/ and .imp-app.json with --with-docs
          └─ writes work/{app name}-copy-K/: the throwaway copy that the scan runs on
  runs    node work/{app name}-copy-K/server.js, on a spare port, and playwright-cli from work/, and stops the server
          ├─ writes the snapshots in work/.playwright-cli/ and work/reverse-K-{what}.yaml
          └─ writes work/reverse-K-server.log
  writes  {appDir}/docs/Wireframe.md, from imp-app/assets/Wireframe-tmp.md
  runs    /chinese on {appDir}/docs/Wireframe.md, and declines its commit
          ├─ writes {appDir}/docs/Wireframe-tw.md
          ├─ writes a term into common/references/tw-keep-english.md, when the run decides one
          └─ writes work/reverse-K-parity-wireframe.txt
  writes  {appDir}/.imp-app.json: a reverse entry, with lifecycle.py
  writes  {appDir}/docs/History.md: a reverse entry
  writes  the step file: step_2.yaml, with save_step.py --last

Step 3 - Update the Code
  reads   the step file: step_0.yaml, and the update entries of the cycle in {appDir}/docs/History.md
  reads   {appDir}/docs/: where each requirement will land
  reads   {appDir}/docs/c4/workspace.dsl: copied into the draft, when a landing changes the structure of the C4 model
  writes  work/dsl-draft-K/workspace.dsl: the draft of the C4 model, when a landing changes its structure
  writes  the code files of {appDir}/, and the unit tests
  runs    imp-app/scripts/make_copy.py --app-dir --out --port
          ├─ reads the code files of {appDir}/
          └─ writes work/{app name}-copy-K/: the throwaway copy that the probes run on
  runs    node work/{app name}-copy-K/server.js, on a spare port, for the probes, and stops it
          ├─ writes work/update-K-probes.txt and work/update-K-server.log
          └─ runs playwright-cli from work/, for an obligation proved on the page, and writes the snapshots in work/.playwright-cli/
  runs    imp-app/scripts/run_app_tests.py --app-dir work/{app name}-copy-K --out
          └─ writes work/unit-tests-K.json
  writes  {appDir}/docs/History.md and {appDir}/.imp-app.json: an update entry, the second with lifecycle.py
  writes  the step file: step_3.yaml: one more update, with save_step.py --append

Step 4 - Test the App
  reads   the step file: step_0.yaml
  runs    imp-app/scripts/run_app_tests.py --app-dir --out
          └─ writes work/unit-tests-K.json
  runs    node {appDir}/server.js, as a background process, and playwright-cli from work/
          ├─ writes the snapshots in work/.playwright-cli/ and work/test-K-{what}.yaml
          └─ writes work/test-K-server.log
  reads   {appDir}/docs/Wireframe.md: the page is reconciled against it
  writes  {appDir}/docs/History.md: a test entry
  writes  the step file: step_4.yaml: one more test, with save_step.py --append

Step 5 - Start the App
  reads   the step file: step_0.yaml
  runs    node {appDir}/server.js, as a background process, and asks /healthz
  writes  the step file: step_5.yaml: one more start, with save_step.py --append

Step 6 - Deploy the App to a Target
  reads   the step file: step_0.yaml
  runs    node {appDir}/server.js, to prove that the app starts here
  runs    imp-app/scripts/deploy_app.py --app-dir --target --out
          ├─ reads imp-app/assets/config.yaml: the target list
          ├─ writes the code and its own app.config.json into each target app dir
          └─ writes work/deploy-<target>-K.json
  writes  {appDir}/.imp-app.json: a deploy entry for each target, with lifecycle.py
  writes  {appDir}/docs/History.md: a deploy entry
  writes  the step file: step_6.yaml: one more deploy for each target, with save_step.py --append

Step 7 - Write the Documents
  reads   the step file: step_0.yaml, and the update entries of the cycle in {appDir}/docs/History.md
  runs    imp-app/scripts/code_hashes.py --compare --diff --out
          └─ writes work/code-diff-K.txt, when git tracks a code file that changed
  runs    imp-app/scripts/run_app_tests.py --app-dir --out, when a code file changed
  runs    imp-app/scripts/make_copy.py --app-dir --out --port, when a change lands in the wireframe pair,
          with --with-docs when the page reads docs/
          ├─ reads the code files of {appDir}/, and docs/ and .imp-app.json with --with-docs
          └─ writes work/{app name}-copy-K/: the throwaway copy that the scan runs on
  runs    node work/{app name}-copy-K/server.js, on a spare port, and playwright-cli from work/, and stops the server
          ├─ writes the snapshots in work/.playwright-cli/ and work/doc-K/{what}.yaml
          └─ writes work/doc-K/server.log
  writes  {appDir}/docs/: each change, in the English half of each pair, the English RSDC by
          common/skills/asd-ste/references/ste-rules.md
  reads   {appDir}/.imp-app.json: the run of the last doc entry, and the step_7.yaml of that run:
          the run of the c4 skill of the previous doc, and its codeHashes
  runs    /c4 on the app dir, with diff: work/code-diff-K.txt and previous run: the run of the c4 skill
          of the previous doc, when there are both
          ├─ reads the code diff, and checkpoints/c4/<that run>/model.yaml
          └─ writes {appDir}/docs/c4/
  runs    common/scripts/check_rsdc.py --rsdc --c4 --work-dir --forbid
          └─ writes work/doc-K/c4-export/, work/doc-K/ste/ and work/doc-K/rsdc-check-c4.txt
  reads   work/doc-K/ste/{app name}-RSDC.txt, and runs check_rsdc.py again after each correction
  runs    /chinese on each English half that this doc changed, and declines its commit
          ├─ writes {appDir}/docs/{app name}-RSDC-tw.md and Wireframe-tw.md
          ├─ writes a term into common/references/tw-keep-english.md
          └─ writes work/doc-K/parity-rsdc.txt and work/doc-K/parity-wireframe.txt
  runs    common/scripts/check_rsdc.py --tw --keep --forbid
          └─ writes work/doc-K/rsdc-check-tw.txt
  runs    imp-app/scripts/code_hashes.py --record
  writes  {appDir}/docs/History.md and {appDir}/.imp-app.json: a doc entry, the second with lifecycle.py
  writes  the step file: step_7.yaml: one more doc, with save_step.py --append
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
 ├─⇄ imp-app/scripts/gate.py, gate.md and gate-tw.md: the rules that Step 0 runs, their messages and their exit codes
 │     └─⇄ imp-app/scripts/test_gate.py: the cases that examine the script
 ├─⇄ imp-app/scripts/lifecycle.py, lifecycle.md and lifecycle-tw.md: the entry that each command appends, and its rules
 │     └─⇄ imp-app/scripts/test_lifecycle.py: the cases that examine the script
 ├─⇄ imp-app/scripts/resolve_session.py, code_hashes.py, make_copy.py, run_app_tests.py and deploy_app.py
 │     what each step says that each script does, its arguments, its JSON and its exit status
 │     ├─ code_hashes.py is tested by test_code_hashes.py, and make_copy.py by test_make_copy.py
 │     └─ make_copy.py takes the code files from code_hashes.py: a change to that list changes the copy
 ├─⇄ imp-app/assets/Wireframe-tmp.md: the wireframe pair that Step 2 writes and Step 7 changes
 ├─⇄ imp-app/assets/config.yaml: the target list that Step 0 and Step 6 read
 ├─▶ common/skills/gen-rsdc-app/SKILL.md: its prompt, the design pair and its handoff file, which
 │     Step 2 reads; and RSDC-App-tmp.md, the design template of the design pair
 ├─▶ common/skills/c4/SKILL.md: the C4 model that Step 7 has it draw again, and that Step 3 copies into its draft;
 │     the lines diff: and previous run: of its prompt, and based_on of its step_1.yaml, which Step 7 gives and reads
 ├─▶ common/scripts/check_rsdc.py: the checks of Step 7, with --c4, --work-dir, --tw, --keep and --forbid
 ├─▶ common/references/RSDC-Standard.md: what each chapter of the design pair holds, which MUST FOLLOW obeys and Step 0 checks
 ├─▶ common/skills/asd-ste/references/ste-rules.md: the STE rules by which Step 7 writes the English RSDC
 ├─▶ common/skills/chinese/SKILL.md: the twin of the wireframe pair that Step 2 has it write, and the twins that Step 7 has it write
 ├─▶ external/skills/playwright-cli: how Step 2, Step 3, Step 4 and Step 7 drive the page, and the -- of MUST FOLLOW
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/run-data-rules.md: the step files, the run record, the Working Dir and the handoff file of a run
 ├─▶ common/scripts/save_step.py and save_step.md: the script that resolve_session.py and each step run,
 │     with --append for a step file that grows and --next-k for each {K}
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

- `run_skill_checks.py imp-app`：它沒有 `[FAIL]` 行，而且你讀過每一個 `[WARN]`。
- `/check-skill imp-app`：每一項檢查都沒有問題，或你對每一個結果都做出決定。
- 照 `AGENTS.md` 的 "Test Apps" 一節，在 `experiment/<name of the app>` 的測試 app 上，依 lifecycle 的順序執行每一個 command：確認 reverse 之後 vibe 會被拒絕，第一次 update 之後 reverse 會被拒絕。

# Tracked Dependencies

為了讓 SKILL.md 保持精簡，這份 README.md 列出 SKILL.md 在 skill 之外所依賴的檔案。

```
imp-app/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/skills/chinese/SKILL.md
  ─▶ common/skills/c4/SKILL.md
  ─▶ common/skills/gen-rsdc-app/SKILL.md
  ─▶ common/scripts/check_rsdc.py
  ─▶ common/references/RSDC-Standard.md
  ─▶ common/skills/asd-ste/references/ste-rules.md
```

`depends_on.py check` 顯示某個檔案為 CHANGED 時，讓 SKILL.md 與這份 README.md 跟那個改動一致。
然後以 `depends_on.py record` 重新記錄那個檔案。
