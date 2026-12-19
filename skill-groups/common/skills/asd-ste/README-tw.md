# asd-ste

> [DFD.md](../../references/DFD.md)  `2026-12-13`  `9ecd108c28ef`
> [us-spelling.json](../../references/us-spelling.json)  `2026-12-13`  `8871984ff0d8`
> [md-style.md](../../rules/md-style.md)  `2026-12-13`  `686e306bbbe6`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-12-13`  `d74f1255724a`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-12-13`  `52daef7b135d`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-12-13`  `5d634f8d8ce5`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-12-13`  `1165b61c83fa`
> [depends_on.py](../../scripts/depends_on.py)  `2026-12-13`  `585e08f3cf8b`
> [chinese/SKILL.md](../chinese/SKILL.md)  `2026-12-13`  `6751ee8c06bf`

修改本 skill 之前，先讀這份 README.md。
做完「When the Skill Is Changed」列出的每一項修改，再做那裡列出的檢查。

圖中的路徑都用簡寫：`asd-ste/` 指 `skill-groups/common/skills/asd-ste/`，`common/` 指 `skill-groups/common/`，`external/` 位於 workspace 根目錄。
`<name>.md` 是一次執行所改寫的檔案，draft 是它的改寫，位於 draft.py 在它旁邊給出的路徑。
`checkpoints/asd-ste/{yymmdd}.{N}/` 同樣位於 workspace 根目錄，是一次執行的 Working Dir，也就是它的 Checkpoint Dir，以它的 Run Number 命名：裡面有 step file `step_0.yaml` 到 `step_7.yaml`、Step 1、Step 3 與 Step 6 寫出的檔案、Step 2、Step 3 與 Step 4 交給 save_step.py 的值的檔案，以及 draft.py 的 `recheck/`。
這次執行的 run record `database/skill-runs/asd-ste/{yymmdd}.{N}.yaml` 不畫進圖裡：每個 step 都更新它。

# Overview

asd-ste skill 把一份英文 Markdown 檔，以 ASD-STE100 Simplified Technical English（STE）重寫成放在它旁邊的草稿。
reference、規則或 template 必須是 STE 時，使用它。
使用者在審核頁上審核草稿，使用者核准之後，草稿取代原檔。
這個 skill 有兩個 command：`draft` command 在一次新的執行中執行 Step 0 到 Step 6；`replace` command 在審核之後，於 `draft` command 的那次執行中執行 Step 0 與 Step 7。

[SKILL.md](SKILL.md) 的 Workflow 裡的每個 step，以它的標題為名。

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | 找出原檔並開始這次執行；`replace` command 則找出 `draft` command 的那次執行 | config.yaml、原檔；`replace` command 另讀那次執行的 step_0.yaml 與 step_6.yaml | step_0.yaml、run record |
| Step 1 - Inventory the Source | 列出原檔的保留片段與 STE 的發現 | 原檔 | step_1-inventory.txt、step_1-findings.json |
| Step 2 - Rewrite in STE | 以 STE 寫出草稿 | ste-rules.md、原檔、清冊 | 草稿 |
| Step 3 - STE Check | 比對草稿與原檔，並記錄兩個 STE 連結 | 原檔、草稿 | step_3-check.txt、step_3-findings.json、草稿的 header quote |
| Step 4 - Offer to Commit | 使用者同意時 commit 草稿 | step_3.yaml | 一個 commit |
| Step 5 - Offer the TW Twin | 讓 chinese skill 寫出草稿的 TW twin | 草稿 | 草稿的 TW twin |
| Step 6 - Build the Review Page | 建出審核頁並啟動 review_server.js | 四份檔、step_2.yaml、step_3.yaml | step_6-notes.html、step_6-review.html |
| Step 7 - Replace the Source | 以核准的草稿取代原檔，並在每個 dependent 重記它 | 草稿與它的 TW twin、dependent | 原檔與它的 TW twin、dependent |

除了 SKILL.md，skill 目錄裡各個 step 用到的檔：

- `scripts/check_ste.py` —— STE 檢查
- `scripts/draft.py` —— 一次執行的路徑、取代原檔，以及 dependent 的清單
- `scripts/make_review.py` —— 審核頁
- `scripts/review_server.js` —— 保存審核狀態的伺服器
- `scripts/convert_spec.py` —— 從 ASD-STE100_ISSUE9.pdf 建出 ste-dictionary.json，只用於維護
- `references/ste-rules.md` —— STE 規則的摘要
- `references/ste-dictionary.json` —— ASD-STE100_ISSUE9.pdf 第 2 部分的詞
- `references/ste-custom.md` —— 專案核准的字與專案規則
- `references/ReviewPage-RSDC.md` —— 審核頁與 review_server.js 的設計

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
    ANSWERS>"Answers"]
    CONFIG[/"config.yaml"/]
    SRC[("source file")]
    SRCTW[("TW twin of the source file")]
    RULES[/"ste-rules.md"/]
    DICT[/"ste-dictionary.json"/]
    CUSTOM[/"project-approved words and rules"/]
    SPELL[/"us-spelling.json"/]
    SPEC[/"ASD-STE100_ISSUE9.pdf"/]
    KEEP[/"keep-English list"/]
    RESULT>"Check result"]
    RES7>"Replacement result"]
    RSTAT>"Review statuses"]
    CK0[("Step file: step_0.yaml")]
    CK1[("Step file: step_1.yaml")]
    CK2[("Step file: step_2.yaml")]
    CK3[("Step file: step_3.yaml")]
    CK4[("Step file: step_4.yaml")]
    CK5[("Step file: step_5.yaml")]
    CK6[("Step file: step_6.yaml")]
    CK7[("Step file: step_7.yaml")]
    INVT[("step_1-inventory.txt")]
    F1[("step_1-findings.json")]
    CHKT[("step_3-check.txt")]
    F3[("step_3-findings.json")]
    STE[("draft")]
    GIT[("git history")]
    TWIN[("TW twin of the draft")]
    NOTES[("step_6-notes.html")]
    PAGE[("step_6-review.html")]
    STATUS[("step_6-status.json")]
    DEPS[("header quotes of the dependents")]

    USER --> PROMPT
    USER --> ANSWERS
    PROMPT --> S0(["Step 0 - Warmup"])
    ANSWERS --> S0
    CONFIG --> S0
    SRC --> S0
    S0 --> CK0
    CK0 --> S1(["Step 1 - Inventory the Source"])
    SRC --> S1
    DICT --> S1
    S1 --> INVT
    S1 <--> F1
    S1 --> CK1
    CK0 --> S2(["Step 2 - Rewrite in STE"])
    CK1 --> S2
    SRC --> S2
    RULES --> S2
    ANSWERS --> S2
    S2 --> STE
    S2 --> CK2
    CK0 --> S3(["Step 3 - STE Check"])
    SRC --> S3
    DICT --> S3
    SPEC --> S3
    S3 <--> STE
    S3 --> CHKT
    S3 <--> F3
    S3 --> CK3
    S3 --> RESULT
    CK0 --> S4(["Step 4 - Offer to Commit"])
    CK3 --> S4
    ANSWERS --> S4
    STE --> S4
    S4 <--> GIT
    S4 --> CK4
    CK0 --> S5(["Step 5 - Offer the TW Twin"])
    CK3 --> S5
    ANSWERS --> S5
    STE --> S5
    S5 --> TWIN
    S5 <--> GIT
    S5 --> CK5
    CK0 --> S6(["Step 6 - Build the Review Page"])
    CK2 --> S6
    CK3 --> S6
    SRC --> S6
    SRCTW --> S6
    STE --> S6
    TWIN --> S6
    S6 <--> NOTES
    S6 --> PAGE
    S6 --> CK6
    USER --> RSTAT
    RSTAT --> S6
    S6 <--> STATUS
    RESULT --> USER
    STE --> USER
    PAGE --> USER
    CUSTOM --> S1
    CUSTOM --> S3
    SPELL --> S1
    SPELL --> S3
    CK0 --> S7(["Step 7 - Replace the Source"])
    CK3 --> S7
    CK6 --> S7
    ANSWERS --> S7
    CONFIG --> S7
    S7 <--> STE
    S7 <--> TWIN
    S7 <--> SRC
    S7 <--> SRCTW
    GIT --> S7
    S7 <--> DEPS
    DICT --> S7
    CUSTOM --> S7
    SPELL --> S7
    KEEP --> S7
    S7 --> RES7
    RES7 --> USER
    S7 --> CK7
    INVT --> S2
    CUSTOM --> S6
    CONFIG --> S3
    F1 --> S2
    STATUS --> S7
    CK0 --> S0
    CK6 --> S0

    linkStyle 0,1,2,3,6,8,9,10,11,12,15,17,18,19,22,23,24,25,26,27,31,32,33,34,37,38,39,40,41,43,44,45,46,47,48,49,50,51,52,53,54,58,59,60,61,65,67,68,69,70,72,79 stroke:#2563eb,stroke-width:2.5px
```

圖的讀法：

- 平行四邊形是 external input：`config.yaml`、ste-rules.md、ste-dictionary.json、project-approved words 與 project rules、us-spelling.json、keep-English list 與 ASD-STE100_ISSUE9.pdf——沒有任何 step 會寫入它們。
  旗形是 one-run data：prompt 與 Answers、Step 3 印出的檢查結果、使用者在 review page 上設定的 review status，以及 Step 7 印出的取代結果。
  圓柱是 record：source file 與它的 TW twin，只有 Step 7 會寫入；draft 與它的 TW twin；每個 step 的 step file；Step 1、Step 3 與 Step 6 寫在 Working Dir 的七個檔案；git history；以及 dependent 的 header quote。
  圓角方框是 step。
- 六角形是 skill 之外的 role：使用者，提供 prompt、Answers 與 review status，並閱讀檢查結果、draft、review page 與取代結果。
- 實線箭頭沿著資料移動的方向搬移資料。
- 藍色箭頭搬移的資料會進入某個 record，或成為某個 record 的內容。
  其餘箭頭一律是黑色。
  prompt 寫進 run record，Answers 寫進 step file；source file 的骨架、字典的替換詞、檔案用到的 project-approved word，以及每一個英式拼法的美式拼法寫進 findings file；所以它們的箭頭是藍色。
  source file 經由 Step 2 進入 draft，Step 2 用 STE 把它重新說一遍；ASD-STE100_ISSUE9.pdf 經由 Step 3 進入 draft，Step 3 把它的指紋記錄在 header quote 中——Step 3 也同樣記錄 ste-custom.md 的指紋。
  Step 6 以 source file、draft、兩者的 TW twin、`step_2.yaml` 中保留原文措辭的陳述、`step_3.yaml` 中留下的警告，以及它自己寫的 review notes 產生 review page，所以這些箭頭都是藍色。
  review status 經由 Step 6 啟動的 review_server.js 寫進 `step_6-status.json`，make_review.py 下一次建頁時再把它們放上頁面，所以它們的箭頭也是藍色。
  Step 7 把 draft 與它的 TW twin 放到 source file 與它的 TW twin 的位置，在 dependent 的 header quote 中重新記錄 source file，並把使用者的回答存進 `step_7.yaml`，所以這些箭頭也是藍色。
  只決定某個 step 怎麼做的資料，例如 `config.yaml`、`step_0.yaml` 裡的路徑、清冊、`step_3.yaml` 裡的 verdict、`step_6.yaml` 指名的 review page、Step 7 從 git history 讀取的修改、ste-rules.md，或 Step 3 只拿來比對的 source file，即使那個 step 會寫 record，也維持黑色。
- 每個 step 寫自己的 step file，所以圖中每一份各畫成一個 record，各自只有一個寫入者。
  每一次執行都有自己的 Working Dir，所以一次執行的 step file 絕不會和先前執行的混在一起。
  `draft` command 在一次新的執行中執行 Step 0 到 Step 6，`replace` command 則在一次 `draft` command 的執行中執行 Step 0 與 Step 7。
  它的 Step 0 以 draft.py 的 `runs` 找到那次執行，讀取其 `step_0.yaml` 中的路徑，並確認其 `step_6.yaml` 存在：也就是從 `step_0.yaml` 與 `step_6.yaml` 指向 Step 0 的箭頭。
  接著 Step 7 讀取那次執行的 step file。
- 有些 record 是輪流編輯的。
  Step 2 整份寫出 draft，Step 3 修正它，並讀取它所修正的內容；重跑 Step 2 會覆寫 Step 3 的修正，所以 Step 2 在覆寫已存在的檔案之前會先詢問。
  Step 1 與 Step 3 各自透過 `check_ste.py` 寫出一個 findings file，再把它讀回來，把它的檔名與 verdict 存進自己的 step file。
  Step 4 與 Step 5 各自在先前的執行與使用者留下的 git history 上加一個 commit。
  Step 6 寫出 review notes，make_review.py 再把它們讀回來，產生 review page。
  Step 6 啟動的 review_server.js 在使用者設定每一個 review status 時寫入 `step_6-status.json`，那時執行已經結束；Step 6 再次執行時，make_review.py 會把它讀回來。
  還沒有自己的 `step_6-status.json` 的執行，從同一份 source file 較早的最新一次執行的那一份開始，讀自那次執行的 Working Dir：圖中把這兩份畫成同一個 record。
  在任何一次執行之外，`draft.py recheck` 像 Step 3 一樣，在 draft 的 source file 最新的那一次執行中再寫一次 Step 3 的檔案與 `step_3.yaml`。
  Step 7 讀取 Step 2、Step 3 與 Step 5 留下的 draft 與它的 TW twin，把它們寫到 source file 與它的 TW twin 的位置，然後刪除它們。
- source file 與它的 TW twin 在這次執行之前就已存在：Step 7 之前的每一個 step，讀到的都是它們原本的樣子；Step 7 是它們唯一的寫入者，它讀取自己寫入的內容來檢查。
  Step 7 在 dependent 的 header quote 中重新記錄 source file 之前，也會先讀取這次執行找到的那份 header quote。

## Step Purposes

- Step 0 - Warmup
  在寫入任何東西之前，先確定要改寫的是哪個檔案、它的 draft 要放在哪裡——憑猜測進行的一次執行會改寫錯的 `DFD.md`，而 workflow 後面沒有任何東西會察覺。
- Step 1 - Inventory the Source
  從整份檔案一次決定哪些東西必須原樣進入 draft、散文又在哪裡違反 STE——若在改寫時逐句決定，同一個標題會在一節裡被改了措辭，同一個 identifier 會在下一節被「簡化」。
  這也是最後一個時間點，能在只能照抄它們的改寫開始之前，拒絕不是英文的來源檔，或 kept span 違反 STE 的來源檔。
- Step 2 - Rewrite in STE
  產出改寫——這是本 workflow 中唯一屬於意義判斷、而不是文字比對的部分，也是本 skill 存在的理由。
- Step 3 - STE Check
  證明改寫保住了 source file 的骨架，並遵守程式能量測的每一條規則——少了一行 fence 內容、一個 placeholder 或一個連結的改寫，讀起來依然通順，只有與 source file 比對才抓得到。
  `check_ste.py` 不知道一個字在句中的詞性。
  只核可為名詞的字當動詞用也會通過，要靠 Step 6 的讀者找出來。
- Step 4 - Offer to Commit
  讓 draft 有一個自己的 commit——`chinese` skill 只會以 git 保存的來源檔為準來就地更新 twin，而沒有詢問就做的 commit，會把使用者尚未完成的編輯一起帶進去。
- Step 5 - Offer the TW Twin
  讓使用者也能擁有繁體中文版的 draft，但不把它當成預設——twin 是每一次後續編輯都必須多動的一份檔案，所以只在使用者答應時才寫。
- Step 6 - Build the Review Page
  為必須核准 draft 的使用者，把 source file 放在它每一個句子的旁邊——STE check 證明了骨架與可量測的規則，但改寫後的陳述是否仍主張來源所主張的，要由讀者判斷，而手動對照四份檔案的讀者，會漏掉跑掉的那個句子。
- Step 7 - Replace the Source
  只在使用者核准 draft 之後才改動 source file，並且和依賴它的一切一次改完——手動取代會忘了 TW twin、把 draft 留在原處，或讓另一個 workspace 裡的文件繼續記錄一份已經不再寫著它當初讀到內容的檔案。

## Files Each Step Uses

**Step 1、Step 3、Step 6 與 Step 7 以 script 完成自己的工作，Step 0 以 script 取得它的路徑，Step 2、Step 4 與 Step 5 不用**，因為清冊與檢查都是精確的比對，程式做得更快，也不會漏掉任何一處，review page 每次都以同樣的方式排出四份檔案、為每一個 line reference 加上連結，取代也每次都以同樣的方式刪減 header note、把 TW twin 的 pairing line 改為連回 source file、找出 dependent；而 Step 0 必須判斷使用者指的是哪個檔案，Step 2 是改寫本身——一種關於意義、沒有任何程式做得到的判斷——Step 4 與 Step 5 則取決於使用者的回答。
Step 6 自己寫 review notes，因為審核者該對照什麼，是對改寫的一種解讀；版面與每一個 line reference 的檢查，則交給它的 script。
Step 7 自己閱讀每一個 dependent，因為修改之後它是否仍然成立，是一種閱讀判斷；取代與搜尋則交給 draft.py。
每個 step 也都執行 `common/scripts/save_step.py`，寫出自己的 step file，並更新 run record：把一長串清單抄進 YAML，是程式做起來不會漏掉任何一筆的工作。
`replace` command 時，draft.py 的 `runs` 讀取每一次執行的 `step_0.yaml`，以找到 source file 的那次執行。

```
Step 0 - Warmup
  reads   config.yaml (optional)
  reads   <name>.md: that it exists, and that its frontmatter parses
  checks  that these exist:
          asd-ste/scripts/check_ste.py
          asd-ste/scripts/draft.py
          common/scripts/save_step.py
          asd-ste/scripts/make_review.py
          asd-ste/scripts/review_server.js
          asd-ste/references/ste-rules.md
          asd-ste/references/ste-dictionary.json (missing: stop, and name convert_spec.py to rebuild it)
          asd-ste/references/ste-custom.md
          common/references/us-spelling.json
          common/scripts/depends_on.py
  for the replace command, in place of the lines below:
  runs    draft.py runs
          └─ reads the step_0.yaml of each run: the runs of <name>.md, newest first
  reads   the step files of that run: step_0.yaml, and whether step_6.yaml is there
  for the draft command:
  runs    draft.py paths
          ├─ reads the header quote of <name>.md
          └─ prints the paths of <name>-tw.md, the draft and the draft's TW twin
  runs    save_step.py --new-run
          ├─ reads database/skill-runs/asd-ste/: the largest Run Number of today
          ├─ writes the run record
          └─ makes the Working Dir
  runs    save_step.py
          └─ writes the step file: step_0.yaml

Step 1 - Inventory the Source
  reads   the step file: step_0.yaml
  runs    check_ste.py
          ├─ reads ste-dictionary.json
          ├─ reads ste-custom.md
          ├─ reads common/references/us-spelling.json
          ├─ reads <name>.md
          ├─ writes step_1-inventory.txt
          └─ writes step_1-findings.json
  runs    save_step.py
          ├─ reads step_1-findings.json: its verdict
          └─ writes the step file: step_1.yaml

Step 2 - Rewrite in STE
  reads   the step files: step_0.yaml, and step_1.yaml with step_1-inventory.txt and step_1-findings.json
  reads   ste-rules.md (whole)
  reads   <name>.md
  writes  the draft
  writes  step_2-technical_words.json
  runs    save_step.py
          ├─ reads step_2-technical_words.json: technical_words
          └─ writes the step file: step_2.yaml

Step 3 - STE Check
  reads   the step file: step_0.yaml
  runs    check_ste.py
          ├─ reads ste-dictionary.json, ste-custom.md, us-spelling.json, <name>.md, the draft
          ├─ writes step_3-check.txt
          └─ writes step_3-findings.json
  edits   the draft
  runs    depends_on.py record
          ├─ reads external/ASD-STE100_ISSUE9.pdf (its bytes only)
          ├─ reads ste-custom.md (its bytes)
          └─ writes the header quote of the draft
  writes  step_3-fingerprint.json and step_3-custom_fingerprint.json
  runs    save_step.py
          ├─ reads step_3-findings.json: its verdict
          ├─ reads step_3-fingerprint.json and step_3-custom_fingerprint.json
          └─ writes the step file: step_3.yaml

Step 4 - Offer to Commit
  reads   the step files: step_0.yaml and step_3.yaml
  writes  git (on the user's yes)
  writes  step_4-commit.json (when there is a commit)
  runs    save_step.py
          ├─ reads step_4-commit.json: commit
          └─ writes the step file: step_4.yaml

Step 5 - Offer the TW Twin
  reads   the step files: step_0.yaml and step_3.yaml
  runs    the chinese skill (on the user's yes)
          ├─ reads common/references/tw-keep-english.md
          ├─ runs scan_md.py, diff_md.py, check_parity.py
          └─ writes the draft's TW twin, and offers its own commit
  runs    save_step.py
          └─ writes the step file: step_5.yaml

Step 6 - Build the Review Page
  reads   the step files: step_0.yaml, step_2.yaml when it is there, and step_3.yaml
  reads   <name>.md, <name>-tw.md, the draft, the draft's TW twin
  writes  step_6-notes.html
  runs    draft.py runs (when this run has no step_6-status.json)
          └─ reads the step_0.yaml of each run: the newest earlier run of <name>.md with a step_6-status.json
  runs    make_review.py
          ├─ reads <name>.md, <name>-tw.md, the draft, the draft's TW twin
          ├─ reads the step files: step_2.yaml when it is there, and step_3.yaml
          ├─ reads step_6-notes.html
          ├─ reads step_6-status.json (this run's, or else the newest earlier run's, when there is one)
          └─ writes step_6-review.html
  runs    review_server.js --probe, and starts review_server.js in the background when none answers
          ├─ serves every step_6-review.html under checkpoints/asd-ste/, with the source file of its step_0.yaml
          └─ writes step_6-status.json, at each review status the user sets
  runs    save_step.py --last
          ├─ writes the step file: step_6.yaml
          └─ writes result: completed in the run record

Step 7 - Replace the Source
  reads   the step files of the run of the draft command: step_0.yaml, step_3.yaml and step_6.yaml
  reads   config.yaml (optional): the skillGroups roots
  reads   step_6-status.json: the items marked [?]
  runs    draft.py replace (on the user's approval)
          ├─ reads the draft and the draft's TW twin
          ├─ writes <name>.md and <name>-tw.md
          └─ deletes the draft and the draft's TW twin
  runs    draft.py dependents
          └─ reads the header quote of each Markdown file under each root
  reads   git: the change to <name>.md
  reads   each dependent, where it cites <name>.md
  runs    depends_on.py record
          └─ writes the header quote of each dependent that still holds
  runs    check_ste.py --ste
          └─ reads ste-dictionary.json, ste-custom.md, us-spelling.json, <name>.md
  runs    the chinese skill's check_parity.py
          └─ reads <name>.md, <name>-tw.md, common/references/tw-keep-english.md
  runs    depends_on.py check
          └─ reads each dependent recorded again, and <name>.md
  runs    save_step.py --last, with --prompt and --model at its first save
          ├─ writes the step file: step_7.yaml
          └─ writes the prompt of the replace command, and result: completed, in the run record
```

沒有任何一次執行會讀 SKILL-tw.md、README.md、本檔、ste-custom-tw.md 或 `convert_spec.py`。
SKILL.md 雖然引用 md-style.md，但那只是給寫作者看的。

# When the Skill Is Changed

`⇄`：兩份檔案一起改。
`─▶`：一份檔案依賴另一份的規定或格式。

```
asd-ste/SKILL.md
 ├─⇄ asd-ste/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ asd-ste/README.md and README-tw.md
 │     the Dataflow and Step Purposes name each step exactly as its heading:
 │     a step added, removed or renamed changes both
 ├─⇄ asd-ste/scripts/check_ste.py
 │     what Steps 1, 3 and 7 say the script prints, its checks and its exit codes,
 │     its --ste alone, --custom, --spelling, --report and --findings options, and the keys of a findings file
 ├─⇄ asd-ste/scripts/draft.py
 │     what Steps 0 and 7 say the script takes, prints and exits with, and the keys its paths command prints;
 │     the script alone knows the name of a draft, and no document gives it;
 │     its runs command, which reads source_file in the step_0.yaml of each run;
 │     its recheck command, which ste-custom.md says to run once a day: it writes Step 3's files and step_3.yaml
 │     in the newest run of a draft's source file, as Step 3 does, and adds the step to its run record
 │     └─▶ common/skills/chinese/scripts/check_parity.py: replace finds the TW twin's pairing line
 │           as check_parity.py does, and points it back at the source file
 ├─▶ common/scripts/save_step.py and save_step.md: the options of save_step.py and the keys each step saves with it;
 │     its rules and test_save_step.py are of common/scripts
 ├─▶ common/scripts/obsidian_link.py: the Markdown link of each file that the skill shows before it ends
 ├─⇄ asd-ste/scripts/make_review.py
 │     what Step 6 says the script takes, prints and exits with, the line references of the review notes,
 │     and the keys of step_2.yaml and step_3.yaml it lists on the review page
 │     └─⇄ asd-ste/scripts/review_server.js: the status box of an item and its key, the status
 │           and healthz paths the page asks, the shape of step_6-status.json,
 │           and the review statuses a page keeps while its run has none
 ├─⇄ asd-ste/scripts/review_server.js (Node.js)
 │     the port, the probe's exit codes and the start commands that Step 6 gives;
 │     the review root under the root of the workspace it is started in, and the source_file of step_0.yaml its index lists
 ├─⇄ asd-ste/references/ste-rules.md (declared in SKILL.md's header quote)
 │     Step 2 builds the draft by its House Rules
 ├─⇄ asd-ste/scripts/convert_spec.py
 │     Step 0's rebuild command, and what ste-dictionary.json is
 ├─▶ common/scripts/depends_on.py: the record commands of Steps 3 and 7, and the header quote format
 ├─▶ common/skills/chinese/scripts/check_parity.py: the check of the TW twin in Step 7
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/run-data-rules.md: the Run Number, the step files, the run record and the Working Dir of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

asd-ste/README.md
 ├─⇄ asd-ste/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

asd-ste/references/ste-rules.md
 ├─▶ external/ASD-STE100_ISSUE9.pdf (header quote)
 │     a digest of Part 1, the writing rules: no run reads the PDF itself
 │     a new issue makes depends_on.py check report CHANGED: read the digest again
 ├─⇄ asd-ste/scripts/check_ste.py
 │     the script makes the House Rules marked *checked*: kept spans, one sentence per line,
 │     the head of the file with its Technical words line, tables, and the project-approved words;
 │     it also makes the sentence and paragraph limits, the GR-1 and GR-6 warnings and the spelling check of rule 1.14
 └─⇄ asd-ste/scripts/draft.py
       the two header notes of House Rule 5: the draft's, and the one a file keeps once a draft replaced it

asd-ste/references/ste-custom.md (the project-approved words and the project rules)
 ├─⇄ asd-ste/references/ste-custom-tw.md: line for line, through the chinese skill
 ├─⇄ asd-ste/scripts/check_ste.py
 │     --custom finds the Words table by its header row, and reads Word, Part of speech and Forms;
 │     a rule that the Rules table marks as checked has its check in the script, as double negatives do
 ├─▶ external/ASD-STE100_ISSUE9.pdf (header quote): the words it adds are beyond that issue
 └─ declared by each draft, and each STE file a draft replaced, whether or not it uses one of the words:
       a word or a rule added, changed or removed shows each of them CHANGED in depends_on.py check;
       after the last change of the day, draft.py recheck checks each one again and records it,
       in a commit of its own; the draft being worked on gets draft.py recheck at once

asd-ste/references/ReviewPage-RSDC.md (the design of the review page and review_server.js)
 ├─⇄ asd-ste/references/ReviewPage-RSDC-tw.md: line for line, through the chinese skill
 ├─⇄ asd-ste/scripts/make_review.py and asd-ste/scripts/review_server.js
 │     a change made on purpose to either script changes the RSDC and its twin in the same run;
 │     a script that disagrees with the RSDC otherwise is a defect, and the script is what changes
 ├─▶ common/skills/gen-rsdc-app/assets/RSDC-App-tmp.md (header quote): the shape it follows
 ├─⇄ asd-ste/references/c4/: the C4 model of the two scripts, which the c4 skill draws from asd-ste/scripts;
 │     its views are embedded in the RSDC, and a change to the two scripts draws it again
 └─ checked by common/scripts/check_rsdc.py, with --tw for the twin and --c4 for the C4 model

asd-ste/scripts/check_ste.py
 ├─▶ the structure of asd-ste/references/ste-dictionary.json (spec, approved, forms, unapproved)
 ├─▶ the Words table of asd-ste/references/ste-custom.md (Word, Part of speech, Forms, Meaning, Why)
 ├─▶ the structure of common/references/us-spelling.json (words, not_british)
 └─⇄ asd-ste/scripts/test_check_ste.py: the cases that examine which sentences are instructions

common/references/us-spelling.json (shared)
 ├─▶ common/rules/md-style.md: the rule "Write English in American spelling", which the list serves
 └─ a word added: an STE file may now hold it; check each draft again with draft.py recheck,
       and each STE file a draft replaced with check_ste.py --ste

asd-ste/scripts/convert_spec.py (maintenance only; needs pypdf and cryptography)
 ├─▶ external/ASD-STE100_ISSUE9.pdf: the dictionary pages of Part 2
 └─ writes ste-dictionary.json: a new structure changes check_ste.py with it
       it is committed with the skill, so no run needs the PDF to check a word

common/scripts/depends_on.py (shared)
 └─ a change reaches Step 3 here, and the chinese and check-md-deps skills

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 ├─ common/templates/AGENTS-tmp.md: its Skills section points an agent that changes a skill to this file and skill-writing.md
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates,
    the Dataflow, Step Purposes, Files Each Step Uses and header quote of this file among them

outputs already written (after a rule, the dictionary, or the project-approved words or rules change)
 ├─ each draft: run the draft command again, or check it with draft.py recheck
 ├─ each draft's TW twin: when its draft changes, update it through the chinese skill
 ├─ each STE file a draft replaced, such as DFD.md: check it with check_ste.py --ste, and correct it by hand;
 │    its TW twin follows through the chinese skill
 ├─ checkpoints/asd-ste/*/step_6-review.html: a page built before make_review.py, or one of the four files
 │    it shows, changed: build it again with the draft command
 ├─ checkpoints/asd-ste/*/step_6-status.json: an item whose text changes is pending again;
 │    a change to how make_review.py makes an item's key makes every item pending
 ├─ checkpoints/asd-ste/*/step_*.yaml: a change to the keys a step saves leaves the step files of older runs
 │    in the old shape; a new run starts a new Working Dir, and the replace command on an older run reads the old shape
 ├─ database/skill-runs/asd-ste/*.yaml: the run records stay; a change to their fields leaves older ones as they are
 └─ checkpoints/asd-ste/{parent}-{name}/: the Checkpoint Dirs from before run-data-rules.md, one for each source file;
    no step reads them, and the user removes them when they want
```

改動之後，做適用於它的檢查：

- `run_skill_checks.py asd-ste`：它沒有 `[FAIL]` 行，而且你讀過每一個 `[WARN]`。
- `test_check_ste.py`：每個案例都給 `[PASS]`。
- 以 `git show` 把 commit `1710643` 時的 DFD.md 與它的 draft——Step 7 取代之前的 DFD.md，與使用者核准的 draft——寫到 repository 以外的目錄，加上 `--custom` 與 `--spelling` 執行 `check_ste.py`：單獨對 DFD.md 做清冊，再對兩者做檢查，兩者都要通過。
- 以同樣方式寫出 commit `ed0076e` 時的 DFD.md 與它的 draft，加上 `--spelling` 執行 `check_ste.py`：檢查在圖裡的 `Catalogue` 失敗，並說明要先改 source file；那份 DFD.md 的清冊以 `3` 結束，verdict 為 `SOURCE-FIRST`，不問標題裡的 *Kinds*。
- `draft.py`：對 `skill-groups/common/references/DFD.md` 執行 `paths`，`ste` 為 true；對 commit `1710643` 時的 DFD.md、DFD-tw.md 與它們的 draft 的副本執行 `replace`，它把每一份 draft 寫到它的副本上，header note 只剩兩行，並刪除 draft，再執行一次則以 `1` 結束；以本 workspace 與 InvestForge 為根目錄，對 `skill-groups/common/references/DFD.md` 執行 `dependents`，列出 header quote 記錄它的文件。
  對 commit `9722c0f` 時的 SKILL-tmp.md、SKILL-tmp-tw.md 與它們的 draft 的副本執行 `replace`，它把 TW twin 的 pairing line 改為連回 SKILL-tmp.md，對這兩份執行 `check_parity.py` 沒有失敗；把那一行從 draft 的 TW twin 拿掉，它則以 `1` 結束，什麼都不寫。
- `draft.py recheck`：在 workspace 以外的目錄放一份 `skill-groups`、`config.yaml`、`checkpoints/asd-ste` 與 `database/skill-runs/asd-ste` 的副本，給它自己的 `.git` 目錄，並在副本的 ste-custom.md 多加一列；`--dry-run` 列出每一份記錄 ste-custom.md 的檔案，以及各自會做的檢查；被加上分號的 draft 保留舊的紀錄，它的 TW twin 也一樣，`recheck` 以 `1` 結束；另一份 draft 加上字典沒有的詞，那則警告列為新的，而那份 draft 照樣重記，它的 source file 最新的那一次執行重新寫出 `step_3-check.txt`、`step_3-findings.json` 與 `step_3.yaml`，那次執行的 run record 也多一個 step；拿掉分號之後，`recheck` 以 `0` 結束，`--dry-run` 一份都不列；每份 draft 的檢查把它的兩份檔案寫在副本的 `checkpoints/asd-ste/{yymmdd}.{N}/recheck/`，位在它的 source file 最新的那一次執行的 Working Dir 中，再從那裡移進那個 Working Dir。
  以完整名稱刪除這項檢查建立的每一個檔案與目錄。
- `draft.py runs`，分別給路徑與單純的名稱：它由新到舊列出 `step_0.yaml` 指名這份 source file 的各次執行，以及各自的 `step_6-status.json`。
- 對 SKILL.md 執行 `depends_on.py check`：header quote 中的每一個檔案都是 UNCHANGED，或你讀過改動並重新記錄該檔案。
- `/check-skill asd-ste`：每一項檢查都沒有問題，或你對每一個結果都做出決定。
- 以 `git show` 把 commit `1710643` 時的 DFD.md 連同它的 TW twin 與兩份 draft，寫到 workspace 以外、名為 `test` 的目錄——workspace 底下多一份 DFD.md，`[[DFD]]` 就會指到兩份檔案，`depends_on.py` 拒絕記錄——再從 workspace 根目錄對它執行 Step 0、1、3、4 與 6：它的 Working Dir `checkpoints/asd-ste/{yymmdd}.{N}/` 有 `step_0.yaml`、`step_1.yaml`、`step_3.yaml`、`step_4.yaml` 與 `step_6.yaml`，它的 run record 有 `stopped_at: step_7`，沒有 step 的清單，而且 `step_6-review.html` 打開時先是 review notes，每一個 line reference 都是連結。
- 以指到 draft 最後一行之後的 review notes 執行 `make_review.py`：它以 `1` 結束，不寫出頁面。
- 在空著的 port 上，從 workspace 根目錄之下的目錄，以那次執行的頁面執行 `review_server.js`：`--probe` 在那裡以 `0` 結束，在沒有任何程式使用的 port 上以 `1` 結束；`/` 列出那次執行 `{yymmdd}.{N}` 與它的 source file；以頁面上一個 key 送出的 `PUT /{yymmdd}.{N}/status` 會寫進 `step_6-status.json` 並能讀回，用頁面上沒有的 key 送出的則以 `400` 拒絕；以較早一次執行的 `step_6-status.json` 建出的頁面，在它自己的執行還沒有這個檔案時提供，會保留那些 review status。

`run_skill_checks.py` 也執行這個 checks block 的每一個指令：

```checks
{python} {skill}/scripts/check_ste.py --ste {skill}/../../references/DFD.md --dict {skill}/references/ste-dictionary.json --custom {skill}/references/ste-custom.md --spelling {skill}/../../references/us-spelling.json
{python} {skill}/../../scripts/check_rsdc.py --rsdc {skill}/references/ReviewPage-RSDC.md --tw {skill}/references/ReviewPage-RSDC-tw.md --c4 {skill}/references/c4/workspace.dsl
```

# Tracked Dependencies

SKILL.md 只宣告 ste-rules.md，Step 2 依它寫作。
為了讓 SKILL.md 保持精簡，這份 README.md 列出 SKILL.md 在 skill 之外所依賴的其他檔案。

```
asd-ste/SKILL.md
  ─▶ asd-ste/references/ste-rules.md

asd-ste/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/references/us-spelling.json
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/scripts/depends_on.py
  ─▶ common/skills/chinese/SKILL.md

external/ASD-STE100_ISSUE9.pdf
  ◀─ asd-ste/references/ste-rules.md
  ◀─ asd-ste/references/ste-custom.md, and its twin ste-custom-tw.md
  ◀─ each draft, and each STE file a draft replaced, such as DFD.md
  ◀─ the TW twin of each, whose header quote the chinese skill copies

asd-ste/references/ste-custom.md
  ◀─ each draft, and each STE file a draft replaced, whether or not its prose uses one of its words
  ◀─ the TW twin of each, whose header quote the chinese skill copies
```

`depends_on.py check` 顯示某個檔案為 CHANGED 時，讓 SKILL.md 與這份 README.md 跟那個改動一致。
然後以 `depends_on.py record` 重新記錄那個檔案。
