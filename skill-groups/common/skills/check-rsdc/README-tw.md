# check-rsdc

> [DFD.md](../../references/DFD.md)  `2026-11-26`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-11-29`  `09d3f11aa502`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-29`  `3896781eec79`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-29`  `d13d8c3e4c77`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-28`  `ac5c25d06a01`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-28`  `d286787c0562`
> [chinese/SKILL.md](../chinese/SKILL.md)  `2026-11-28`  `b9bf318ac24f`
> [RSDC-Standard.md](../../references/RSDC-Standard.md)  `2026-11-28`  `ff9f1b920853`
> [data-types.md](../../references/data-types.md)  `2026-11-26`  `8517344bb56a`
> [check_rsdc.py](../../scripts/check_rsdc.py)  `2026-11-29`  `f1f7dbef6602`
> [RSDC-App-tmp.md](../gen-rsdc-app/assets/RSDC-App-tmp.md)  `2026-11-27`  `7659efa1392b`
> [RSDC-Skill-System-tmp.md](../gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md)  `2026-11-26`  `90da18f8ef10`
> [tw-keep-english.md](../../references/tw-keep-english.md)  `2026-11-27`  `bd041b34dda9`
> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-14`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-26`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：black、blue、box、card、checked RSDC、checker、chinese、choice、comment、cylinder、entries file、external input、findings、flag、forward reference、git history、hexagon、keep-English list、line reference、model、notation、one-run data、option、parallelogram、review builder、review page、review server、RSDC、RSDC Standard、run settings、status file、two-headed arrow。

本 README.md 說明 check-rsdc skill 由哪些部分組成，以及它的 [SKILL.md](SKILL.md) 依賴哪些檔案。
skill 每次執行都會讀完整份 SKILL.md。
因此，執行時用不到的部分放在本 README.md。
SKILL.md 不連到本 README.md，所以沒有任何一次執行會讀它。

修改本 skill 之前先讀本 README.md。
做完「When the Skill Is Changed」列出的每一項修改，再做它列出的檢查。
skill 的各個 step 怎麼寫，見 [skill-writing.md](../../rules/skill-writing.md)。

圖中的路徑都用簡寫：`check-rsdc/` 指 `skill-groups/common/skills/check-rsdc/`，`common/` 指 `skill-groups/common/`。
`<rsdc>` 是一份 checked RSDC `X-RSDC.md`，它的 twin `X-RSDC-tw.md` 就在它旁邊。
`<rsdc>` 通常不在本 workspace 中。
`checkpoints/` 與 `database/` 位於 workspace 根目錄。

# Overview

check-rsdc skill 依 RSDC-Standard.md 與它的 RSDC template 檢查一份 RSDC。
人或 skill 寫出或修改 RSDC 之後，使用它。
程式做它能做的檢查，agent 讀 RSDC 做其他的檢查。
接著使用者在審核頁上選擇要套用的項目。

[SKILL.md](SKILL.md) 的 Workflow 裡的每個 step，以它的標題為名。
表中也寫出每個 step 的工作，以及它讀與寫的資料：

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | 找出每一份 RSDC 並開始這次執行 | config.yaml | run record |
| Step 1 - Resolve the RSDC Template | 從每一份 RSDC 的 header quote 找出它的 template | 每一份 RSDC 的 header quote | step_1.yaml |
| Step 2 - Run the RSDC Checker | 對每一份 RSDC 與它的 twin 執行共用的 RSDC Checker | 每一份 RSDC 與它的 twin | checker 的輸出 |
| Step 3 - Apply the Checks | 做程式做不了的檢查 | RSDC-Standard.md、checker 的輸出、每一份 RSDC | 發現 |
| Step 4 - Report the Findings | 建出各項發現的審核頁 | 發現 | entries.json、review.html |
| Step 5 - Apply the Selected Entries | 套用使用者選擇的項目 | review-status.json、每一份 RSDC | 每一份 RSDC 與它的 twin |

除了 SKILL.md，skill 目錄裡各個 step 用到的檔：

- `scripts/make_review.py` —— 各項發現的審核頁，以及使用者的選擇
- `scripts/review_server.js` —— 審核伺服器，保存使用者的選擇

「Step Purposes」寫出每個 step 的原因，「Files Each Step Uses」寫出每個 step 用到的每一個檔。

# When the Skill Runs

## Dataflow

本節畫出一次執行如何把它的 prompt 變成它的輸出。
它畫出 [SKILL.md](SKILL.md) 中 Workflow 的每一個 step，以及每個 step 讀寫的資料。
它是以 [DFD.md](../../references/DFD.md) 的畫法畫成的 DFD。
SKILL.md 的各個 step 寫明自己讀寫哪些資料，而這張圖把這些資料畫出來。
因此，有不只一個 writer 的 record、沒有來源的資料，在圖上一眼就看得出來。
讀取較後 step 所寫資料的 step，也一樣看得出來。

每個 step 的名稱與它的標題相同、連編號一起。
因此，讀文件的人或 agent 就知道一個方框指的是哪一個 step。
圖中只畫 step 在執行時讀寫的資料。
step 只引用的文件不畫。

```mermaid
flowchart TB
    USER{{"User"}}
    PROMPT>"Prompt"]
    ANSWERS>"Answers"]
    CONFIG[/"config.yaml"/]
    TMPL[/"RSDC templates"/]
    MODEL[/"C4 model"/]
    KEEP[("keep-English list")]
    STD[/"RSDC Standard"/]
    SETTINGS>"Run settings"]
    TPLSEL>"Template of each RSDC"]
    CKOUT[("checker output")]
    HASH[("hash record")]
    FINDINGS>"Findings"]
    REPORT>"Report"]
    RSDC[("checked RSDC and twin")]
    CKAFTER[("checker output after the edit")]
    ITEMS[("entries file")]
    PAGE[("review page")]
    STATUS[("status file")]
    SERVER{{"Review server"}}
    CHOICES>"Choices"]
    GIT[("git history")]

    USER --> PROMPT
    USER --> ANSWERS
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    S0 --> SETTINGS
    SETTINGS --> S1(["Step 1 - Resolve the RSDC Template"])
    RSDC --> S1
    ANSWERS --> S1
    S1 --> TPLSEL
    SETTINGS --> S2(["Step 2 - Run the RSDC Checker"])
    TPLSEL --> S2
    RSDC --> S2
    TMPL --> S2
    KEEP --> S2
    S2 --> CKOUT
    CKOUT --> S3(["Step 3 - Apply the Checks"])
    RSDC --> S3
    STD --> S3
    S3 --> FINDINGS
    FINDINGS --> S4(["Step 4 - Report the Findings"])
    S4 --> REPORT
    REPORT --> USER
    ANSWERS --> S5(["Step 5 - Apply the Selected Entries"])
    REPORT --> S5
    S5 <--> RSDC
    TPLSEL --> S5
    TMPL --> S5
    S5 <--> KEEP
    S5 --> CKAFTER
    SETTINGS --> S5
    TPLSEL --> S3
    TPLSEL --> S4
    SETTINGS --> S4
    RSDC --> S4
    S4 --> ITEMS
    S4 --> PAGE
    STATUS --> S4
    PAGE --> USER
    PAGE --> SERVER
    USER --> CHOICES
    CHOICES --> SERVER
    SERVER --> STATUS
    STATUS --> S5
    ITEMS --> S5
    RSDC --> S0
    SETTINGS --> S3
    CKOUT --> S5
    SERVER --> S4
    S5 <--> GIT
    MODEL --> S2
    MODEL --> S5
    S1 --> HASH
    HASH --> S4

    linkStyle 6,8,11,12,14,15,16,18,19,20,23,24,26,27,28,30,33,34,35,36,39,40,41,42,48,49,50,51 stroke:#2563eb,stroke-width:2.5px
```

怎麼讀這張圖：

- prompt 是使用者為了開始一次執行而寫的文字。
  Step 0 要使用者給出 RSDC 的完整路徑時，那個路徑也是 prompt 的一部分。
- Answers 是使用者在執行中給出的決定，skill 沒有這些決定就無法繼續。
  Answers 有五種：
  - 在 Step 1，header quote 中沒有 template 的 RSDC 選 `app` 或 `skill system`。
  - 在 Step 4 的報告之後，`apply`，或使用者選的 entry，例如 `2.1, 4.3(a)`。
  - 在 Step 5，使用者選了 decision entry 卻沒選 option 時所選的 option。
  - 在 Step 5，entry 的 comment 給了不同的變更時，使用者對它的決定。
  - 在 Step 5，使用者對 chinese skill 的決定：要不要整份重寫 twin，以及要不要 commit。
- 平行四邊形是 external input，沒有任何 step 寫它。
  external input 有：
  - `config.yaml`。
  - 兩份 RSDC template `RSDC-App-tmp.md` 與 `RSDC-Skill-System-tmp.md`，以及它們的 twin。
  - RSDC Standard `RSDC-Standard.md`。
  - C4 model：RSDC 旁的 `c4/workspace.dsl`。
- 旗形是只屬於一次執行的資料：
  - prompt 與 Answers。
  - Step 0 找出的執行設定。
  - Step 1 找出的每份 RSDC 的 template。
  - Step 3 記下的 finding。
  - Step 4 呈現的報告。
  - Choices：使用者在 review page 每張卡片上設定的 choice 與 comment。
- 圓柱是 record：
  - Step 2 寫的 checker output，`checker-<n>.txt` 與 `checker-<n>-tw.txt`。
  - Step 1 寫、Step 4 拿來與 RSDC 及它的 twin 比對的 hash record，`rsdc-hashes-<n>.json`。
  - Step 5 在修改之後寫的 checker output，`checker-<n>-after.txt` 與 `checker-<n>-tw-after.txt`。
  - checked RSDC `X-RSDC.md`，以及它的 twin `X-RSDC-tw.md`。
  - Step 4 寫的 entries file `entries.json` 與 review page `review.html`。
  - Review server 寫的 status file `review-status.json`。
  - keep-English list `tw-keep-english.md`，chinese skill 在 Step 5 可能在其中加入一個 term。
  - git history，chinese skill 在 Step 5 經使用者同意後在其中加入一個 commit。

  checker output、hash record、entries file、review page 與 status file 是 Working Dir 中的資料檔。
  每個 step 也會更新 run record，圖中不畫這份 record。
- 圓角方框是 step。
- 六角形是 skill 外部的 role：
  - 使用者，提供 prompt、Answers 與 Choices，並閱讀報告與 review page。
  - Review server `review_server.js`，把 Choices 寫進 status file。
    它讀 review page，確認每個 choice 都是該頁上某個 entry 的 choice。
    它不是 step：執行結束後它仍繼續運作，並提供每次執行的 review page。
- 實線箭頭搬移資料，方向就是資料移動的方向。
  雙頭箭頭是一個 step 既讀又寫的資料。
- 藍色箭頭搬移的資料會寫進某份 record，或成為某份 record 的內容。
  其他箭頭都是黑色。
  RSDC Checker 會把 RSDC 的各行、template 的標題與 C4 model 的 component 寫進 checker output。
  因此，它們進入 Step 2 與 Step 5 的箭頭是藍色。
  報告中的修正會成為 RSDC 的新文字。
  因此，從 Step 4 到報告的箭頭，以及從報告進入 Step 5 的箭頭，是藍色。
  Step 1 把 RSDC 與它的 twin 的 hash 寫進 hash record，所以它的箭頭是藍色；Step 4 只比對它們，所以進入 Step 4 的箭頭是黑色。
- 下列箭頭也是藍色：
  - finding 與 RSDC 的各行會成為 entries file 與 review page。
    因此，它們進入 Step 4 的箭頭，以及從 Step 3 到 finding 的箭頭，是藍色。
  - Step 3 記下的 finding 含有 RSDC 與 checker output 的各行。
    因此，RSDC 與 checker output 進入 Step 3 的箭頭是藍色。
  - Choices 會成為 status file，entry 的 comment 可能給出 Step 5 寫進 RSDC 的不同變更。
    因此，Choices 與 status file 的箭頭是藍色。
  - Step 4 重新產生 review page 時，頁面從 status file 的 choice 開始。
    因此，那個箭頭也是藍色。
  - Step 1 記下沒有給出 template 的 header quote，check 1 把它放進 finding。
    因此，從 Step 1 到每份 RSDC 的 template 的箭頭，以及它進入 Step 3 的箭頭，是藍色。
    RSDC 進入 Step 1 的箭頭也因此是藍色。
  - chinese skill 加入的 term 與 commit 會寫進 keep-English list 與 git history。
    因此，Step 5 與它們每一個之間的雙頭箭頭都是藍色。
- 只控制 step 如何運作的資料用黑色箭頭：
  - `config.yaml`。
  - Answers，它們只選一個 template，或選 Step 5 套用的 entry 與 option。
  - 執行設定，以及 Steps 2、4 與 5 讀的每份 RSDC 的 template。
  - RSDC Standard，以及 Step 2 讀的 keep-English list。
  - Step 5 拿新的輸出與它比對時的 checker output。
  - Step 5 讀 entries file，找出每個 choice 對應的 entry 時。
  - Review server 讀 review page 時。
  - Step 4 查看 Review server 是否在運作時，它顯示的根目錄。
  - Step 0 檢查 checked RSDC 與 twin 是否存在時。
- Steps 0 到 4 讀的是 checked RSDC 原本的樣子，Step 2 讀的是 keep-English list 原本的樣子。
  Step 5 只為使用者選的 entry 寫入它。
  Step 5 把它的 checker output 寫進新檔。
  因此，報告所給的 checker output 維持在 Step 2 寫下時的樣子。

## Step Purposes

每個 step，名稱與它在 SKILL.md 中的標題相同，以及它的 Purpose：設這個 step 的原因。

- Step 0 - Warmup
  在同一處找出設定、檔案與 Run Number。
  因此，錯誤的路徑會在 RSDC Checker 讀任何檔案之前就讓執行停下。
- Step 1 - Resolve the RSDC Template
  在 check 執行之前找出每份 RSDC 的 template。
  template 錯了，check 1 就會把 RSDC 本來就正確地沒有的節當成缺少。
  此外，RSDC 的 header quote 沒有給出 template 時，只有使用者說得出這份 RSDC 依循哪個 template。
- Step 2 - Run the RSDC Checker
  把程式能做的檢查放在另一個 step，與 agent 的判斷分開。
  因此，Step 3 的每項 check 都讀同一份 checker output。
  此外，checker 的缺陷會以一行可以拿來對照 RSDC 的文字出現。
- Step 3 - Apply the Checks
  讀過一次 RSDC Standard 之後，在同一個迴圈裡套用全部八項 check。
  因此，兩項 check 都套用的規則只會得到一個結果。
  此外，為某項 check 發現的每個 checker defect，其他 check 也都知道。
- Step 4 - Report the Findings
  每個問題與它的修正給一個編號，並在 review page 上給一張卡片。
  因此，使用者依編號、或點選它的卡片，對每個 entry 做決定。
  使用者不必在離問題很遠的地方找修正，也不必在 RSDC 與它的 twin 中找某一行。
- Step 5 - Apply the Selected Entries
  只改使用者選的 entry，並再跑一次 checker。
  review server 把 choice 存在 status file 中，因此使用者可以在另一個 session 選 entry。
  沒有人選的 RSDC 變更，就是沒有人核准的變更。

## Files Each Step Uses

本 README.md 在這裡一次說明本 skill 如何遵守 skill-writing.md 的「scripted-versus-not」規則：
**Steps 2、4 與 5 執行 script，Steps 0、1 與 3 不執行**，原因如下：
每個 step 也執行 step saver `common/scripts/save_step.py`，但只為了記錄這次執行。
這是程式就能做的固定寫入。
- template 的形狀與帶編號的節引用是精確的工作。
  程式能做這項工作，而且會檢查每一行。
- 只有 agent 能對下列項目做決定：
  - 規則有沒有寫出系統不遵守它時的結果。
  - 某句話是不是在規定系統的版面或樣式。
  - 不帶編號的 forward reference。
- agent 寫報告與 entries file，因為只有 agent 能把 finding 排成使用者可用的順序。
  review builder 只檢查 entries file 並由它產生頁面，也讀 status file 的 choice。
  這項工作由程式做，因為它必須找到每個 line reference 的每一行。

Step 5 也會執行 `chinese` skill，由那個 skill 執行它自己的 script。

```
Step 0 - Warmup
  reads   config.yaml
  checks  that these exist:
          common/scripts/check_rsdc.py
          common/references/RSDC-Standard.md
          common/skills/gen-rsdc-app/assets/RSDC-App-tmp.md
          common/skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md
          check-rsdc/scripts/make_review.py
          check-rsdc/scripts/review_server.js
  checks  that each <rsdc> exists, and if its twin is beside it
  writes  the run record: database/skill-runs/check-rsdc/{yymmdd}.{N}.yaml
  creates the Working Dir: checkpoints/check-rsdc/{yymmdd}.{N}/

Step 1 - Resolve the RSDC Template
  reads   the header quote of each <rsdc>
  asks    the user app or skill system, when the header quote names no template
  runs    common/scripts/check_rsdc.py --rsdc --tw --record-hash, once for each <rsdc>
          └─ writes the SHA-256 of X-RSDC.md and X-RSDC-tw.md into checkpoints/check-rsdc/{yymmdd}.{N}/rsdc-hashes-<n>.json

Step 2 - Run the RSDC Checker
  runs    common/scripts/check_rsdc.py --rsdc --work-dir, once for each <rsdc>
          ├─ reads <rsdc>/X-RSDC.md
          ├─ reads the RSDC template that Step 1 resolved
          ├─ reads <rsdc>/c4/workspace.dsl through structurizr export, when it is there
          ├─ writes the exports into checkpoints/check-rsdc/{yymmdd}.{N}/c4-export/<RSDC name>/
          ├─ runs common/skills/asd-ste/scripts/check_ste.py --ste on <rsdc>/X-RSDC.md,
          │  and writes its output into checkpoints/check-rsdc/{yymmdd}.{N}/ste/<RSDC name>.txt
          └─ prints what is saved as checkpoints/check-rsdc/{yymmdd}.{N}/checker-<n>.txt
  runs    common/scripts/check_rsdc.py --rsdc --tw, once for each <rsdc> with a twin
          ├─ reads <rsdc>/X-RSDC.md and X-RSDC-tw.md
          ├─ reads the RSDC template and its twin
          ├─ reads common/references/tw-keep-english.md
          └─ prints what is saved as checkpoints/check-rsdc/{yymmdd}.{N}/checker-<n>-tw.txt

Step 3 - Apply the Checks
  reads   common/references/RSDC-Standard.md
  reads   each checker output
  reads   <rsdc>/X-RSDC.md whole

Step 4 - Report the Findings
  writes  checkpoints/check-rsdc/{yymmdd}.{N}/entries.json: the report as data
  runs    check-rsdc/scripts/make_review.py build
          ├─ reads entries.json, each <rsdc>/X-RSDC.md and X-RSDC-tw.md,
          │  and review-status.json when it exists
          └─ writes checkpoints/check-rsdc/{yymmdd}.{N}/review.html
  runs    common/scripts/check_rsdc.py --rsdc --tw --verify-hash, once for each <rsdc>, at the end of the step
          └─ reads rsdc-hashes-<n>.json, and stops the run when X-RSDC.md or X-RSDC-tw.md changed
  runs    check-rsdc/scripts/review_server.js --probe, and starts the review server when none answers
          └─ the review server serves checkpoints/check-rsdc/ on http://127.0.0.1:8791/,
             and writes review-status.json when the user changes a choice

Step 5 - Apply the Selected Entries
  runs    check-rsdc/scripts/make_review.py selections
          └─ reads entries.json and review-status.json
  edits   <rsdc>/X-RSDC.md, for the selected entries
  runs    the chinese skill on <rsdc>/X-RSDC.md, when it has a twin
          └─ edits <rsdc>/X-RSDC-tw.md
  runs    common/scripts/check_rsdc.py, with the commands of Step 2
          └─ prints what is saved as checker-<n>-after.txt and checker-<n>-tw-after.txt
```

每個 step 也會更新 run record，而 Step 4 在其中寫入 `result: completed`。
沒有任何一次執行會讀 SKILL-tw.md、本 README.md 或 README-tw.md。

# When the Skill Is Changed

`⇄`：兩個檔案一起改。
`─▶`：一個檔案依賴另一個檔案的規則或格式。

```
check-rsdc/SKILL.md
 ├─⇄ check-rsdc/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ check-rsdc/README.md and README-tw.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ common/scripts/check_rsdc.py
 │     what Step 2 says the RSDC Checker does, its arguments, its exit status,
 │     and which of the eight checks of Step 3 read its output
 ├─▶ common/skills/asd-ste/scripts/check_ste.py: the STE check that the RSDC Checker runs for check 8,
 │     its --ste option, its verdict and its [FAIL] lines
 ├─▶ common/references/RSDC-Standard.md: the rules that checks 1 to 6 and check 8 apply;
 │     a new rule of the RSDC Standard can be a new check, or a new line in the table of Step 3
 ├─▶ common/references/data-types.md: the types of data and the two defects
 │     that the RSDC Checker finds in the read/write table for check 1
 ├─▶ common/skills/gen-rsdc-app/assets/RSDC-App-tmp.md
 │   and common/skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md:
 │     the header-quote links that Step 1 reads; the shape that check 1 compares,
 │     read from the template at run time, so a section added there needs no change here
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─⇄ check-rsdc/scripts/make_review.py and review_server.js
 │     the keys of entries.json that Step 4 gives, the line reference {{en:N}} and {{tw:N}},
 │     the choices apply, skip, ? and the option letters, the file names entries.json, review.html
 │     and review-status.json, port 8791, and the exit status of each command;
 │     the builder writes data-key and data-choices on each card, and the server reads them:
 │     a change to one changes the other
 │     and a text of entries.json is a list where its lines start with "- ", two more spaces for a line below another
 │     and any other text in {{ and }} is a [FAIL] of the builder
 ├─▶ common/rules/run-data-rules.md: the run record, and the Checkpoint Dir that holds the checker output,
 │     the entries file, the review page and the status file
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

check-rsdc/README.md
 ├─⇄ check-rsdc/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the skills that share the RSDC Checker
 └─ common/skills/gen-rsdc-app and common/skills/gen-rsdc-skill: they run the same check_rsdc.py,
    so a change to its arguments or its output changes their steps too

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates
```

修改之後，做適用於這次修改的檢查：

- `run_skill_checks.py check-rsdc`：它沒有 `[FAIL]` 行，而且你讀過每一個 `[WARN]`。
- `/check-skill check-rsdc`：每項 check 都沒有問題，否則就對每項結果做出決定。
- 對 InvestForge 的 `InvFinSight/docs/InvFinSight-RSDC.md` 跑 `/check-rsdc`：八項 check 都執行，review page 顯示每個 entry。
  Step 5 套用使用者在那個頁面上選的 entry。
  InvestForge 的 Task 24 記錄每一次執行的結果。

# Tracked Dependencies

header quote 列出一個檔案所依賴的檔案。
`depends_on.py check` 指出這些檔案中，有哪些在 `depends_on.py record` 記錄之後改過。
為了讓 SKILL.md 保持精簡，由本 README.md 列出 SKILL.md 所依賴、位於本 skill 之外的檔案。

```
check-rsdc/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/skills/chinese/SKILL.md
  ─▶ common/references/RSDC-Standard.md
  ─▶ common/references/data-types.md
  ─▶ common/scripts/check_rsdc.py
  ─▶ common/skills/gen-rsdc-app/assets/RSDC-App-tmp.md
  ─▶ common/skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md
  ─▶ common/references/tw-keep-english.md
```

如果 `depends_on.py check` 顯示其中某個檔案為 CHANGED，就去讀那項變更。
讓 SKILL.md 與本 README.md 與它一致，再以 `depends_on.py record` 重新記錄它。
