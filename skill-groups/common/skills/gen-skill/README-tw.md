# gen-skill

> [DFD.md](../../references/DFD.md)  `2026-11-26`  `9ecd108c28ef`
> [data-types.md](../../references/data-types.md)  `2026-11-26`  `8517344bb56a`
> [md-style.md](../../rules/md-style.md)  `2026-11-29`  `09d3f11aa502`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-29`  `3896781eec79`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-29`  `d13d8c3e4c77`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-28`  `ac5c25d06a01`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-28`  `d286787c0562`
> [depends_on.py](../../scripts/depends_on.py)  `2026-11-27`  `f23b227b0429`
> [locate.py](../../scripts/locate.py)  `2026-11-29`  `191df5c83719`
> [chinese/SKILL.md](../chinese/SKILL.md)  `2026-11-28`  `b9bf318ac24f`

這份 README.md 說明 gen-skill skill 由哪些部分組成，以及它的 [SKILL.md](SKILL.md) 依賴哪些檔案。
skill 每次執行時，都會讀取整份 SKILL.md。
因此，執行時不需要的部分都放在這份 README.md。
SKILL.md 沒有連到這份 README.md 的連結，所以沒有任何一次執行會讀它。

修改本 skill 之前，先讀這份 README.md。
做完「When the Skill Is Changed」列出的每一項修改，再做那裡列出的檢查。
skill 的各個 step 怎麼寫，見 [skill-writing.md](../../rules/skill-writing.md)。

圖中的路徑都用簡寫：`gen-skill/` 指 `skill-groups/common/skills/gen-skill/`，`common/` 指 `skill-groups/common/`。
`<skill>/` 是一次執行所建立的 new skill directory，即 `{skillGroups[<group>]}/skills/<skill-name>/`。

# Overview

gen-skill skill 依 SKILL 與 README template 做出一個新的 skill。
對話中的一套 workflow 必須變成 skill 時，使用它。
它寫出 SKILL.md、每個 script 或 reference 的 stub、README.md，使用者同意時也寫出它們的 twin。

[SKILL.md](SKILL.md) 的 Workflow 裡的每個 step，以它的標題為名。
表中也寫出每個 step 的工作，以及它讀與寫的資料：

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | 找出 skill 的名稱與對話中的 workflow | config.yaml、對話 | run record |
| Step 1 - Ask which output files the skill produces | 問使用者 skill 產生哪些輸出，以及是否要 twin | prompt | 回答 |
| Step 2 - Copy the SKILL template | 把 SKILL template 複製到新的目錄 | SKILL-tmp.md | SKILL.md |
| Step 3 - Build SKILL.md | 以 workflow 填好 SKILL.md | skill-writing.md、對話 | SKILL.md |
| Step 4 - Create the stubs | 為 step 提到的每一個 script 與 reference 做出 stub | SKILL.md | stub |
| Step 5 - Build README.md | 依 template 填好 README.md | README-tmp.md、skill-writing.md、DFD.md、SKILL.md | README.md |
| Step 6 - Create the TW twins | 使用者同意時，讓 chinese skill 寫出 twin | SKILL.md、README.md | SKILL-tw.md、README-tw.md |
| Step 7 - Make sure an agent finds the new skill | 確認 locate.py 找得到新 skill，並刪掉複製時留下的 STE 標記 | config.yaml、已經寫好的 skill、SKILL.md、README.md、TW twins | SKILL.md、README.md、TW twins |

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
    CONV>"Conversation"]
    ANSWERS>"Answers"]
    CONFIG[/"config.yaml"/]
    SKILLS[/"skills already written"/]
    STMPL[/"SKILL template"/]
    RTMPL[/"README template"/]
    DECL[/"rules and references the header quote declares"/]
    TYPES[/"data-types.md"/]
    INPUTS>"Parsed inputs"]
    CHOICES>"Output choices"]
    SKILLMD[("SKILL.md")]
    SUPPORT[("script and reference stubs")]
    READMEMD[("README.md")]
    TWINS[("TW twins")]
    GIT[("git history")]
    KEEP[("keep-English list")]

    USER --> PROMPT
    USER --> CONV
    USER --> ANSWERS
    PROMPT --> S0(["Step 0 - Warmup"])
    CONV --> S0
    ANSWERS --> S0
    CONFIG --> S0
    SKILLS --> S0
    S0 --> INPUTS
    ANSWERS --> S1(["Step 1 - Ask which output files the skill produces"])
    S1 --> CHOICES
    INPUTS --> S2(["Step 2 - Copy the SKILL template"])
    STMPL --> S2
    S2 --> SKILLMD
    INPUTS --> S3(["Step 3 - Build SKILL.md"])
    CHOICES --> S3
    DECL --> S3
    S3 <--> SKILLMD
    SKILLMD --> S4(["Step 4 - Create the stubs"])
    S4 --> SUPPORT
    RTMPL --> S5(["Step 5 - Build README.md"])
    STMPL --> S5
    DECL --> S5
    INPUTS --> S5
    CHOICES --> S5
    SKILLMD --> S5
    SUPPORT --> S5
    S5 --> READMEMD
    CHOICES --> S6(["Step 6 - Create the TW twins"])
    SKILLMD --> S6
    READMEMD --> S6
    S6 --> TWINS
    S6 <--> GIT
    SKILLMD --> USER
    READMEMD --> USER
    S6 <--> KEEP
    ANSWERS --> S6
    INPUTS --> S1
    INPUTS --> S4
    INPUTS --> S6
    CONFIG --> S7(["Step 7 - Make sure an agent finds the new skill"])
    SKILLS --> S7
    S7 <--> SKILLMD
    INPUTS --> S7
    TYPES --> S5
    S7 <--> READMEMD
    S7 <--> TWINS

    linkStyle 0,1,2,3,4,5,8,9,10,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,35 stroke:#2563eb,stroke-width:2.5px
```

圖的讀法：

- 平行四邊形是 external input：`config.yaml`、`skillGroups` 各根目錄下已經寫好的 skill、兩份 template、新 skill 的 header quote 宣告的規則與參考文件——`skill-writing.md` 與 `DFD.md` 也在其中——，以及 Step 5 用來判斷每項資料種類的 `data-types.md`；沒有任何 step 會改動它們。
  旗形是 one-run data：prompt、它上方的對話與 Answers、Step 0 解析出的輸入，以及 Step 1 詢問到的輸出選擇。
  圓柱是 record：新 skill 的 `SKILL.md`、它的 script 與參考檔的 stub、它的 `README.md`、它的 TW twins、keep-English list，以及 git history。
  每個 step 也更新 run record，而圖中不畫這份 record；本 skill 不寫 step 檔。
  圓角方框是 step。
- 六角形是 skill 之外的 role：使用者，提供 prompt、對話與 Answers，並閱讀新的 `SKILL.md` 與 `README.md`。
- 實線箭頭沿著資料移動的方向搬移資料。
  雙頭箭頭是某個 step 既讀又寫的資料。
- 藍色箭頭搬移的資料會進入某個 record，或成為某個 record 的內容。
  其餘箭頭一律是黑色。
  新 skill 的名稱、描述與各個 step，以及決定其章節的回答，都成為 `SKILL.md` 與 `README.md` 的內容，所以它們的箭頭是藍色。
  兩份檔案所複製的 template、宣告的檔案，以及 `SKILL.md` 寫到的 script 與參考檔也是：Step 5 會把宣告的那些檔案的指紋記錄在 header quote 中，Step 4 會把那些 script 與參考檔做成佔位檔。
  Step 7 讀取 `config.yaml` 與已經寫好的 skill，只是為了用 Locator 找到新 skill，所以從它們出發的箭頭是黑色。
  只決定某個 step 怎麼做的資料，例如 Step 0 讀的 `config.yaml` 與已經寫好的 skill、Step 2 複製到、Step 4 與 Step 6 寫入或交出的路徑，Step 1 用來核對 `none` 回答的 workflow、Step 3 寫作所依的規則、關於 twin 的回答，或 Step 7 顯示的那一行，維持黑色。
- 有五個 record 是輪流編輯的。
  Step 2 整份寫出 `SKILL.md`，Step 3 填寫它，並讀取它所填寫的內容；本 skill 沒有 `run step N`，所以 Step 2 只會在新的一次執行中重跑，而那次執行要等使用者同意覆寫之後，才會重新寫出這個 skill。
  Step 6 透過 `chinese` skill，在使用者答應時，於先前的執行與使用者留下的 git history 上加一個 commit。
  Step 6 也會讀取先前的執行留下的 keep-English list，而 `chinese` skill 可能在其中加入一個 term。
  Step 7 最後讀 `SKILL.md`、`README.md` 與 TW twins，刪掉複製時留下的 STE 標記；它不加任何內容，所以它連到 `SKILL.md`、`README.md` 與 TW twins 的箭頭是黑色。

## Step Purposes

每個 step，以它在 SKILL.md 中的標題為名，並附上它的 Purpose：要有這個 step 的原因。

- Step 0 - Warmup
  在寫入任何檔案之前，先確定新 skill 的名稱、描述、群組與各個 step——以猜測的名稱或群組寫出的 skill，會落在沒有人會去找的地方，或蓋掉一個已經存在的 skill。
- Step 1 - Ask which output files the skill produces
  一開始就把決定兩份文件形狀的選擇問清楚——MD report、step 檔、Working Dir 與一組 twin，各自決定 SKILL.md 與 README.md 兩邊的章節，晚一點才問到的答案，會改寫已經寫好的內容。
- Step 2 - Copy the SKILL template
  讓 SKILL.md 從 template 的完整複本開始，使 template 帶有的每一節在填寫之前都已就位——憑記憶寫出的 SKILL.md，會漏掉沒有人記得的那幾節。
- Step 3 - Build SKILL.md
  寫出新 skill 執行時需要的內容，而且只寫這些——workflow 是 SKILL.md 中對這個 skill 的判斷、而不是 template 之複本的那一部分，也是建立這個 skill 的理由。
- Step 4 - Create the stubs
  讓各個 step 提到的每一個 script 與參考檔都有自己的檔案，下一位寫作者才能在 SKILL.md 所說的位置找到它——背後沒有檔案的名稱，要到第一次執行需要它時才會被發現。
- Step 5 - Build README.md
  趁理由還在手邊時，寫下修改 skill 需要、執行時用不到的內容——Dataflow、每個 step 的 Purpose、每個 step 用到的檔案，以及哪些檔案要一起改——而且寫在每次執行都會整份載入的 SKILL.md 之外。
- Step 6 - Create the TW twins
  讓 chinese skill 寫出 twin，由它的 parity check 證明它們——在這裡翻譯的 twin，會跳過唯一能抓到漏掉的標題或遺失的連結的那道檢查。
- Step 7 - Make sure an agent finds the new skill
  確認 agent 找得到新 skill——agent 用 `locate.py` 找 skill，被排在它前面的 skill group 蓋住的 skill 永遠不會被執行；它自成一個 step，因為每一次執行都要做它，Step 6 不寫 twin 時也一樣，而且要等 new skill directory 完整之後才做。

## Files Each Step Uses

這份 README.md 只說明一次，這個 skill 如何遵守 skill-writing.md 的「scripted-versus-not」規則：
**Step 5 與 Step 7 各執行一個 script——Dependency Checker 用來記錄 header quote，Locator 用來像 agent 一樣找到新 skill；Step 0 到 Step 4 與 Step 6 都不執行自己的 script**，因為推斷一個 skill 的各個 step、寫出它們與它們的 Purpose、畫出它們的 Dataflow，都是對所建立之 skill 的判斷，複製 template 只是一次檔案複製，而 Step 6 把工作交給 chinese skill，由它執行自己的 script。
每個 step 也執行 step saver `common/scripts/save_step.py`，但只為了記錄這次執行。
這是程式就能做的固定寫入。

```
Step 0 - Warmup
  reads   config.yaml
  reads   the conversation above the prompt: the steps of the new skill
  checks  that these exist:
          common/templates/SKILL-tmp.md
          common/templates/README-tmp.md
          common/references/DFD.md
          common/references/data-types.md
          common/rules/skill-writing.md
          common/scripts/depends_on.py
          common/scripts/locate.py
  checks  whether a skill of the same name exists under any skillGroups root
  writes  database/skill-runs/gen-skill/{yymmdd}.{N}.yaml: the run record

Step 1 - Ask which output files the skill produces
  asks    the user: an MD report, step files, the Working Dir, and the TW twins

Step 2 - Copy the SKILL template
  reads   common/templates/SKILL-tmp.md
  writes  <skill>/SKILL.md

Step 3 - Build SKILL.md
  reads   common/rules/skill-writing.md
  edits   <skill>/SKILL.md

Step 4 - Create the stubs
  reads   <skill>/SKILL.md: the scripts and references its steps name
  writes  <skill>/scripts/ and <skill>/references/: a stub for each

Step 5 - Build README.md
  reads   common/templates/README-tmp.md
  reads   common/rules/skill-writing.md, common/references/DFD.md and common/references/data-types.md
  reads   <skill>/SKILL.md, <skill>/scripts/ and <skill>/references/
  writes  <skill>/README.md
  runs    depends_on.py record, with --config when the header quote names {skillGroups.common}
          ├─ reads every file the header quote declares
          └─ writes the header quote of <skill>/README.md

Step 6 - Create the TW twins
  runs    the chinese skill, on SKILL.md and then on README.md (when Step 1's answer was yes)
          ├─ reads, and may add a term to, common/references/tw-keep-english.md
          ├─ runs scan_md.py, diff_md.py, check_parity.py
          └─ writes <skill>/SKILL-tw.md and <skill>/README-tw.md, and offers its own commit

Step 7 - Make sure an agent finds the new skill
  runs    locate.py <new skill>, from the workspace root
          └─ reads config.yaml and the skills/ of each skillGroups root: it gives the new SKILL.md
  reads   <new skill>/SKILL.md, README.md and their twins: no STE mark is left, or Step 7 removes it
```

Step 1 到 Step 7 都更新 Step 0 寫出的 run record，Step 7 並在其中寫入 `result: completed`。
沒有任何一次執行會讀 SKILL-tw.md、這份 README.md 或 README-tw.md。

# When the Skill Is Changed

`⇄`：兩份檔案一起改。
`─▶`：一份檔案依賴另一份的規定或格式。

```
gen-skill/SKILL.md
 ├─⇄ gen-skill/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ gen-skill/README.md and README-tw.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ common/templates/SKILL-tmp.md and SKILL-tmp-tw.md
 │     Step 3 names the template's placeholders and the sections it edits or removes:
 │     a placeholder or a section added, renamed or removed there changes Step 3 with it
 │     Step 3 quotes the template's notes to the writer that it removes: a note reworded there changes Step 3 with it
 │     a template in STE: MUST FOLLOW drops its STE header-quote lines and its header note from the copy
 ├─⇄ common/templates/README-tmp.md and README-tmp-tw.md
 │     Step 5 names the template's placeholders, its header quote lines and its sections
 │     Step 5 removes the lines that name a twin when the new skill has none: a twin line added there changes Step 5 with it
 │     a template in STE: MUST FOLLOW drops its STE header-quote lines and its header note from the copy
 ├─▶ common/rules/skill-writing.md: how the steps are written, here and in every skill this one writes
 ├─▶ common/hooks/hooks.md: rule 13 stops a twin that no run of chinese wrote, which the twin rule of MUST FOLLOW names
 ├─▶ common/rules/run-data-rules.md: the Run Number, the run record and the Working Dir of a run
 ├─▶ common/references/DFD.md: how Step 5 draws a Dataflow
 ├─▶ common/references/data-types.md: the type that Step 5 gives each data item of a Dataflow
 ├─▶ common/scripts/depends_on.py: Step 5's record command and the header quote format
 ├─▶ common/scripts/locate.py: Step 7's command, and the line it prints for a skill
 ├─▶ common/skills/chinese/SKILL.md: what Step 6 hands it, and the twins it writes
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

gen-skill/README.md
 ├─⇄ gen-skill/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the tools
 ├─ common/skills/check-skill: checks what this skill writes against the same two templates,
 │  so a section either template gains is one that check-skill asks for
 └─ common/templates/AGENTS-tmp.md: its Skills section points an agent that changes a skill to its README.md and skill-writing.md

outputs already written
 └─ the skills written before a template changes keep their old shape,
    until each is brought in line; check-skill reports what differs
```

改動之後，做適用於它的檢查：

- `run_skill_checks.py gen-skill`：它沒有 `[FAIL]` 行，而且你讀過每一個 `[WARN]`。
- `/check-skill gen-skill`：每一項檢查都沒有問題，或你對每一個結果都做出決定。
- 執行一次 `/gen-skill`，寫出一個用過即丟的 skill，再對它執行 `/check-skill`：沒有缺少的標題，也沒有留下任何 placeholder，而且 `locate.py` 給出它的 `SKILL.md`；之後刪除那個用過即丟的 skill。

# Tracked Dependencies

header quote 列出一個檔案所依賴的檔案。
`depends_on.py check` 指出其中哪些檔案在 `depends_on.py record` 記錄之後改過。
為了讓 SKILL.md 保持精簡，這份 README.md 列出 SKILL.md 在 skill 之外所依賴的檔案。

```
gen-skill/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/references/data-types.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/scripts/depends_on.py
  ─▶ common/scripts/locate.py
  ─▶ common/skills/chinese/SKILL.md
```

如果 `depends_on.py check` 把其中某個檔案顯示為 CHANGED，就讀它的改動。
讓 SKILL.md 與這份 README.md 跟它一致，再以 `depends_on.py record` 重新記錄。
