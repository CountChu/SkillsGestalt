# gen-rsdc-app

> [DFD.md](../../references/DFD.md)  `2026-11-26`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-12-02`  `686e306bbbe6`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-12-02`  `ff8cab543ae1`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-12-02`  `52daef7b135d`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-12-04`  `a1a036cce1b8`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-12-04`  `b4b31ec19352`
> [chinese/SKILL.md](../chinese/SKILL.md)  `2026-12-04`  `1a962aeaf232`
> [c4/SKILL.md](../c4/SKILL.md)  `2026-12-04`  `62e8236b2ce2`
> [depends_on.py](../../scripts/depends_on.py)  `2026-12-02`  `585e08f3cf8b`
> [check_rsdc.py](../../scripts/check_rsdc.py)  `2026-12-02`  `5b2f33a44fd7`
> [embed_views.py](../../scripts/embed_views.py)  `2026-12-01`  `3df754e0ca68`
> [ste-rules.md](../asd-ste/references/ste-rules.md)  `2026-11-27`  `95af3501355c`

修改本 skill 之前，先讀這份 README.md。
做完「When the Skill Is Changed」列出的每一項修改，再做那裡列出的檢查。

圖中的路徑都用簡寫：`gen-rsdc-app/` 指 `skill-groups/common/skills/gen-rsdc-app/`，`common/` 指 `skill-groups/common/`。
`{app dir}/` 指 prompt 指名的 app 所在的目錄，`{output dir}/` 指 design pair 寫入的目錄。

# Overview

gen-rsdc-app skill 依 app 的原始碼，寫出或更新 app 的 RSDC 與它的 twin。
app 沒有 RSDC，或它的程式碼改變時，使用它。
c4 skill 先畫出 C4 model，最後由 chinese skill 寫出 twin。

[SKILL.md](SKILL.md) 的 Workflow 裡的每個 step，以它的標題為名。

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | 找出 app 與輸出目錄 | config.yaml、prompt、RSDC-Standard.md、data-types.md、RSDC-App-tmp.md 與它的 twin | step_0.yaml |
| Step 1 - Have c4 Draw the C4 Model | 讓 c4 skill 畫出 app 的 C4 model | step_0.yaml | C4 model、step_1.yaml |
| Step 2 - Match the Context Names | 讓 model 中的人、外部系統、store 與 software system 使用 RSDC 的名稱 | workspace.dsl、英文半邊 | workspace.dsl、view files、step_2.yaml |
| Step 3 - Derive the Design Pair from the Source | 依原始碼寫出英文半邊，並檢查它 | app 的原始碼、RSDC-App-tmp.md、RSDC-Standard.md | 英文半邊、c4-export/、ste/、step_3.yaml |
| Step 4 - Have chinese Write the Twin | 讓 chinese skill 寫出 twin | 英文半邊，以及為了再檢查它而讀的 C4 model、ste-rules.md 與 RSDC-App-tmp.md | twin、英文半邊與在 englishFix-{K}/ 重跑的檢查（只為了修正 chinese skill 回報的缺陷）、rsdc-check-tw.txt、handoff 檔、step_4.yaml |

除了 SKILL.md，skill 目錄裡各個 step 用到的檔：

- `assets/RSDC-App-tmp.md` —— app 的 RSDC template，連同它的 twin

# When the Skill Runs

## Dataflow

它是以 [DFD.md](../../references/DFD.md) 的畫法畫成的 DFD。
讀取後續 step 所寫資料的 step，也一樣看得出來。

每個 step 的名稱都和它的標題相同，連編號一起。
因此，讀文件的人或 agent 都知道一個方框指的是哪一個 step。

```mermaid
flowchart TB
    CALLER{{"Caller"}}
    PROMPT>"Prompt"]
    CONFIG[/"config.yaml"/]
    STD[/"RSDC-Standard.md"/]
    STER[/"ste-rules.md"/]
    TMPL[/"RSDC-App-tmp.md"/]
    TTW[/"RSDC-App-tmp-tw.md"/]
    SRC[/"app source"/]
    REQ[/"requirements record"/]
    CK0[("Step file: step_0.yaml")]
    ADEP>"Answer on where the app runs"]
    C4[("C4 model: workspace.dsl")]
    VIEWS[("view files")]
    CK1[("Step file: step_1.yaml")]
    ANAME>"Answer on the context names"]
    CK2[("Step file: step_2.yaml")]
    EN[("{app name}-RSDC.md")]
    CK3[("Step file: step_3.yaml")]
    ANSWER>"Answer to the commit"]
    TW[("{app name}-RSDC-tw.md")]
    KEEP[("keep-English list")]
    GIT[("git history")]
    CK4[("Step file: step_4.yaml")]
    HAND[("Handoff file: {yymmdd}.{N}.md")]
    DT[/"data-types.md"/]
    EXP[("C4 exports: c4-export/")]
    RCTW[("Twin check: rsdc-check-tw.txt")]
    STEOUT[("STE check: ste/")]
    FIX[("Checks run again: englishFix-{K}/")]
    STESRC[/"STE sources: ASD-STE100_ISSUE9.pdf, ste-custom"/]

    CALLER --> PROMPT
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    STD --> S0
    TMPL --> S0
    S0 --> CK0
    CK0 --> S1(["Step 1 - Have c4 Draw the C4 Model"])
    CONFIG --> S1
    SRC --> S1
    CALLER --> ADEP
    ADEP --> S1
    S1 <--> C4
    S1 --> VIEWS
    S1 --> CK1
    CK0 --> S2(["Step 2 - Match the Context Names"])
    CK1 --> S2
    EN --> S2
    CALLER --> ANAME
    ANAME --> S2
    S2 <--> C4
    S2 <--> VIEWS
    S2 --> CK2
    CK0 --> S3(["Step 3 - Derive the Design Pair from the Source"])
    CONFIG --> S3
    STD --> S3
    CK1 --> S3
    CK2 --> S3
    SRC --> S3
    REQ --> S3
    TMPL --> S3
    C4 --> S3
    VIEWS --> S3
    S3 <--> EN
    S3 --> CK3
    CK0 --> S4(["Step 4 - Have chinese Write the Twin"])
    CONFIG --> S4
    S4 <--> EN
    TTW --> S4
    CK1 --> S4
    CK2 --> S4
    CK3 --> S4
    CALLER --> ANSWER
    ANSWER --> S4
    S4 <--> TW
    S4 <--> KEEP
    S4 <--> GIT
    S4 --> CK4
    S4 --> HAND
    HAND --> CALLER
    EN --> CALLER
    TW --> CALLER
    C4 --> CALLER
    DT --> S0
    S3 --> EXP
    S4 --> RCTW
    STER --> S3
    S3 --> STEOUT
    S4 --> FIX
    C4 --> S4
    STER --> S4
    TMPL --> S4
    TTW --> S0
    STESRC --> S3

    linkStyle 0,1,3,4,5,8,9,10,11,12,13,16,17,18,19,20,21,26,27,28,29,30,31,32,33,36,37,38,39,40,43,44,45,46,47,52,53,54,56,57,58,61,62 stroke:#2563eb,stroke-width:2.5px
```

圖的讀法：

- 平行四邊形是 external input，旗形是 one-run data，圓柱是 record。
  external input 是 `config.yaml`、RSDC-Standard.md、`data-types.md`、ste-rules.md、RSDC-App-tmp.md 與它的 twin、app dir 裡的原始碼、requirements record，以及 Step 3 讀其指紋的 STE 來源檔。
  one-run data 是 prompt，以及 caller 的回答：c4 skill 問的 app 在哪裡執行、context names，以及 chinese skill 提議的 commit。
  record 是每個 step 的 step 檔、C4 model 與 view files、design pair 的兩個半邊、chinese skill 可能加進內容的 keep-English list 與 git history、Working Dir 的 `c4-export/` 裡的 C4 model export、STE 檢查印在 `ste/` 的內容、Step 4 在 `englishFix-{K}/` 重跑的檢查、`rsdc-check-tw.txt` 裡的 twin 檢查，以及 handoff file。
  Step 0 讀 `data-types.md` 只為了它的 fingerprint，RSDC-App-tmp.md 記錄了這個 fingerprint。
  每個 step 也更新 run record，圖中不畫這個 record。
  圖中也不畫 c4 skill 在 C4 model 上開啟的 Structurizr local：它是一個執行中的 server，不是資料。
  圓角方框是 step。
- 六角形是 skill 外部的 role：caller，也就是一個人或執行本 skill 的 skill，提供 prompt 與三個回答，並閱讀 design pair、C4 model 與 handoff file。
- 實線箭頭沿著資料移動的方向搬移資料。
- 藍色箭頭搬移的資料會進入某個 record，或成為某個 record 的內容。
  其餘箭頭一律是黑色。
  prompt 進入 `step_0.yaml`，template 檢查對 RSDC-Standard.md、`data-types.md`、RSDC-App-tmp.md 與它的 twin 找到的結果也進入它。
  原始碼與 app 在哪裡執行的回答成為 C4 model 與它的 view files，c4 skill 回報的內容進入 `step_1.yaml`。
  context names 的回答進入 C4 model、它的 view files 與 `step_2.yaml`，已經存在的 design pair 的名稱也進入 `step_2.yaml`。
  原始碼、requirements record、RSDC-App-tmp.md、C4 model、它的 view files 與 context names 成為英文半邊，Step 3 找到的內容進入 `step_3.yaml`。
  STE 來源檔的指紋成為英文半邊的一部分。
  C4 model 進入 check_rsdc.py 寫在 `c4-export/` 的 export，它的 STE 檢查對英文半邊印出的內容進入 `ste/`。
  `step_1.yaml`、`step_2.yaml` 與 `step_3.yaml` 進入 handoff file。
  英文半邊與 template 的 twin 成為 twin；chinese skill 保留英文的 term 進入它的清單，這一對進入 git history，chinese skill 回報的內容進入 `step_4.yaml`。
  check_rsdc.py 對 twin 印出的內容進入 `rsdc-check-tw.txt`。
  chinese skill 回報英文半邊的缺陷時，Step 4 修正英文半邊，check_rsdc.py 與它的 STE 檢查重跑時印出的內容進入 `englishFix-{K}/`，C4 model 的 export 也進入那裡。
  例如 `config.yaml`、RSDC-Standard.md、ste-rules.md、`step_0.yaml` 裡的輸入、`step_1.yaml` 裡的 view key，以及對 commit 的回答。
- 每個 record 都只有一個 writer，只有 C4 model、它的 view files 與英文半邊例外。
  c4 skill 在 Step 1 寫 C4 model 與它的 view files，Step 2 只改使用者改名的每個 element 的名稱，software system 改名時也改 workspace 的名稱與每個 view 的標題，並重新 export 各個 view。
  Step 3 寫英文半邊，Step 4 只在 chinese skill 回報它的缺陷時修正它。
  然後 Step 4 和 Step 3 一樣，讀 C4 model、ste-rules.md 與 RSDC-App-tmp.md，再檢查一次英文半邊。
  c4 skill 在之後的執行更新 model 時，會保留那個名稱。
  Step 1 讀它要更新的 C4 model；Step 2 讀它重新 export 的 view files，以移除每一個檔，並確認每個 view 又有了它的檔，也讀 Step 3 要取代的英文半邊，只為了取得名稱；Step 3 讀它要取代的英文半邊，以說明原本有什麼；Step 4 讀它要修正的英文半邊、它要更新的 twin、它要加入內容的清單，以及它從中找出 twin 的 baseline、並向其 commit 的 history。

## Step Purposes

- Step 0 - Warmup
  它在讀原始碼之前，確定要為哪一個 app 寫文件、它的 design pair 寫到哪裡，以及 RSDC-App-tmp.md 是否仍是 standard 的形狀，因為照過時的形狀寫成的設計，會遵守 standard 已經拿掉的規則。
- Step 1 - Have c4 Draw the C4 Model
  它讓掌管 C4 model 的 skill 從 app 的原始碼畫出它，而且在寫出 design pair 的任何部分之前，因為 design pair 的每一張圖都是這個 model 的一個 view，在這裡畫的圖就是它的第二份副本。
- Step 2 - Match the Context Names
  它在 design pair 為任何人、外部 system、store 或 software system 命名之前，先和使用者定下每一個的名稱，因為 view `SystemContext` 與 design pair 的 Terminology 和 Artifact Types 都會為它們命名，每個嵌入的 view 都顯示 software system 的名稱，兩處不同的名稱就是同一個東西的兩個名字。
- Step 3 - Derive the Design Pair from the Source
  它從對原始碼的一次閱讀推導出整個英文半邊，在 Step 2 定好名稱之後、twin 寫出之前，因為分幾次推導的半邊可能描述兩個不同時間的程式碼，而在名稱定好之前推導的半邊，會用 C4 model 沒有用的字稱呼其中的人與 system。
- Step 4 - Have chinese Write the Twin
  它讓掌管翻譯的 skill，在英文半邊通過檢查之後，依它寫出並證明 twin，因為在 Step 3 寫的 twin 是手寫的，會跳過 parity check，而 parity check 正是找出漏掉的標題、被翻譯的 identifier 或重新措辭的 shared line 的檢查。

## Files Each Step Uses

**Step 0 執行 script，Step 1 不執行自己的 script，Step 2 只為了重新 export 各個 view 而執行 structurizr，Step 3 與 Step 4 只為了放進各個 view，以及記錄與檢查它們寫的內容而執行 script**，因為比對並記錄一份文件為它所指名的檔案保留的 fingerprint、拿文件比對它的 template 的形狀與 C4 model，以及 export 一個 view，都是確定的，而從原始碼推導設計、畫出 component 的邊界，以及和使用者定下名稱都是判斷，被要求推導設計的程式只能宣稱它做了；Step 1 與 Step 4 把畫圖與翻譯交給 c4 skill 與 chinese skill，由它們執行自己的 script。
每個 step 也執行 `common/scripts/save_step.py`，但只為了記錄這次執行。
這是程式就能做的固定寫入。

```
Step 0 - Warmup
  reads   config.yaml: skillGroups
  reads   the prompt: the app dir, the app name, the output dir, the requirements record or none
  checks  that these exist:
          gen-rsdc-app/assets/RSDC-App-tmp.md and RSDC-App-tmp-tw.md
          common/references/RSDC-Standard.md and data-types.md
          common/skills/asd-ste/references/ste-rules.md
          common/scripts/depends_on.py, check_rsdc.py, embed_views.py and save_step.py
          common/skills/chinese/SKILL.md and common/skills/c4/SKILL.md
  runs    common/scripts/check_rsdc.py --standard --template on gen-rsdc-app/assets/RSDC-App-tmp.md:
          the version and the fingerprints of RSDC-Standard.md and data-types.md
          that the template and RSDC-App-tmp-tw.md record
  writes  the step file: step_0.yaml, with the app dir, the app name, the output dir,
          the requirements record or none, and the template check

Step 1 - Have c4 Draw the C4 Model
  reads   the step file: step_0.yaml
  runs    /c4 on the app dir
          ├─ reads the source of the app, and asks where the app runs when nothing gives it
          ├─ writes {app dir}/docs/c4/workspace.dsl and views/
          └─ opens Structurizr local on it, and leaves it running
  writes  the step file: step_1.yaml, with the Run Number of the c4 run, the paths of the C4 model
          and the view files, the key and file of each view, where the deployment comes from,
          and the URL and PID of Structurizr local

Step 2 - Match the Context Names
  reads   the step files: step_0.yaml and step_1.yaml
  reads   {app dir}/docs/c4/workspace.dsl, and the English half already in the output dir, for its names
  writes  {app dir}/docs/c4/workspace.dsl: only the names that the user changes, and the name of
          the workspace and the title of each view when the software system is renamed
  runs    structurizr validate and structurizr export, only when a name changed
  writes  the step file: step_2.yaml, with each context name, its id, the name of the C4 model,
          the name of a design pair already there, the name settled, the name of the software
          system and the name settled for it, and whether the views were exported again

Step 3 - Derive the Design Pair from the Source
  reads   the step files: step_0.yaml, step_1.yaml and step_2.yaml
  reads   the source of the app, the requirements record, RSDC-App-tmp.md, RSDC-Standard.md,
          ste-rules.md, the C4 model and the view files
  writes  {output dir}/{app name}-RSDC.md
  runs    common/scripts/embed_views.py --doc --views: it puts the view files in the English half
  runs    common/scripts/depends_on.py record --target "[[RSDC-App-tmp]]" --config
  runs    common/scripts/depends_on.py record --target "[[ASD-STE100_ISSUE9.pdf]]" --config,
          and again with --target "[[ste-custom]]"
  runs    common/scripts/check_rsdc.py --rsdc --c4 --work-dir --forbid
          ├─ writes the exports of the C4 model in c4-export/ of the Working Dir
          └─ writes what its STE check prints in ste/{app name}-RSDC.txt of the Working Dir
  reads   ste/{app name}-RSDC.txt, and runs check_rsdc.py again after each correction
  writes  the step file: step_3.yaml, with the components, the findings, the defects,
          the views embedded, the verdict and warnings of check_rsdc.py, and the STE
          verdict with steLeft

Step 4 - Have chinese Write the Twin
  runs    /chinese on {output dir}/{app name}-RSDC.md
          ├─ writes {output dir}/{app name}-RSDC-tw.md, and a term into the keep-English list
          └─ commits the pair on the caller's yes
  writes  {output dir}/{app name}-RSDC.md, only when the chinese skill reports a defect of it,
          and then runs common/scripts/check_rsdc.py --rsdc and its STE check on it again, with
          --work-dir englishFix-{K}/ of the Working Dir; save_step.py --next-k gives {K}
  runs    common/scripts/check_rsdc.py --rsdc --tw --keep --forbid
          └─ writes rsdc-check-tw.txt in the Working Dir
  reads   the step files: step_1.yaml, step_2.yaml and step_3.yaml
  writes  the handoff file: handoff/gen-rsdc-app/{yymmdd}.{N}.md
  writes  the step file: step_4.yaml, with what the chinese skill reports, englishFixes and
          the path of the handoff file
```

沒有任何一次執行會讀 SKILL-tw.md、這份 README.md 或 README-tw.md。

# When the Skill Is Changed

`⇄`：兩份檔案一起改。
`─▶`：一份檔案依賴另一份的規定或格式。

```
gen-rsdc-app/SKILL.md
 ├─⇄ gen-rsdc-app/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ gen-rsdc-app/README.md and README-tw.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ gen-rsdc-app/assets/RSDC-App-tmp.md and RSDC-App-tmp-tw.md
 │     the sections that Step 3 writes, and the mermaid blocks that it embeds the views in;
 │     the template records RSDC-Standard.md, which Step 0 checks
 │     └─▶ common/references/RSDC-Standard.md and data-types.md
 ├─▶ common/skills/asd-ste/references/ste-rules.md: the rules by which Step 3 writes the English half
 ├─▶ common/scripts/check_rsdc.py: the template check of Step 0, with --standard and --template;
 │     the checks of Step 3 and its options --c4, --work-dir and --forbid;
 │     gen-rsdc-skill and check-rsdc run it too
 ├─▶ common/scripts/depends_on.py: record, which Step 3 runs
 ├─▶ common/scripts/embed_views.py: the {VIEW:<key>} lines that Step 3 writes, and its exit status
 ├─▶ common/skills/c4/SKILL.md: the C4 model, the view files and Structurizr local that Step 1
 │     gets, and the export that Step 2 does as the c4 skill does it
 ├─▶ common/skills/chinese/SKILL.md: the twin, the parity check and the commit of Step 4
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/run-data-rules.md: the step files, the run record, the Working Dir and the handoff file of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

gen-rsdc-app/README.md
 ├─⇄ gen-rsdc-app/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the skills that use this skill
 └─ common/skills/imp-app: reads the handoff file

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ the design pairs that earlier runs wrote: a change to the template or to Step 3 leaves them
      in the old form until their next run
```

改動之後，做適用於它的檢查：

- `run_skill_checks.py gen-rsdc-app`：它沒有 `[FAIL]` 行，而且你讀過每一個 `[WARN]`。
- `/check-skill gen-rsdc-app`：每一項檢查都沒有問題，或你對每一個結果都做出決定。
- 在系統的暫存目錄，對一個小 app 的副本執行本 skill：確認 check_rsdc.py 對英文半邊沒有 `[FAIL]` 行，chinese skill 的 parity check 對 twin 也沒有。

# Tracked Dependencies

為了讓 SKILL.md 保持精簡，這份 README.md 列出 SKILL.md 在 skill 之外所依賴的檔案。

```
gen-rsdc-app/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/skills/chinese/SKILL.md
  ─▶ common/skills/c4/SKILL.md
  ─▶ common/scripts/depends_on.py
  ─▶ common/scripts/check_rsdc.py
  ─▶ common/scripts/embed_views.py
  ─▶ common/skills/asd-ste/references/ste-rules.md
```

`depends_on.py check` 顯示某個檔案為 CHANGED 時，讓 SKILL.md 與這份 README.md 跟那個改動一致。
然後以 `depends_on.py record` 重新記錄那個檔案。
