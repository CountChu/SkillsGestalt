# reduce-md

> [DFD.md](../../references/DFD.md)  `2026-11-29`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-11-29`  `09d3f11aa502`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-29`  `0a599cb8b96c`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-29`  `52daef7b135d`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-29`  `68b1183c10fb`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-29`  `d286787c0562`
> [chinese/SKILL.md](../chinese/SKILL.md)  `2026-11-29`  `25ddbe2ce01e`
> [save_step.md](../../scripts/save_step.md)  `2026-11-29`  `db7c6e65875d`
> [run_skill_checks.py](../../scripts/run_skill_checks.py)  `2026-11-29`  `b80ff1642015`
> [check_md_style.py](../../scripts/check_md_style.py)  `2026-11-29`  `207a6f537f30`
> [commit_own.py](../../scripts/commit_own.py)  `2026-11-29`  `db33daf357ea`

這份 README.md 說明 reduce-md skill 由哪些部分組成，以及它的 [SKILL.md](SKILL.md) 依賴哪些檔案。
skill 每次執行時，都會讀取整份 SKILL.md。
因此，執行時不需要的部分都放在這份 README.md。
SKILL.md 沒有連到這份 README.md 的連結，所以沒有任何一次執行會讀它。

修改本 skill 之前，先讀這份 README.md。
做完「When the Skill Is Changed」列出的每一項修改，再做那裡列出的檢查。
skill 的各個 step 怎麼寫，見 [skill-writing.md](../../rules/skill-writing.md)。

圖中的路徑都用簡寫：`reduce-md/` 指 `skill-groups/common/skills/reduce-md/`，`common/` 指 `skill-groups/common/`。
`work/` 是這次執行的 Working Dir，即 `checkpoints/reduce-md/{yymmdd}.{N}/`；`<target>` 是 prompt 指名的目標檔。

# Overview

這個 skill 讓一份 Markdown 檔變短。
它把檔案的每一個文字行與清單行標成可刪或不可刪，附上已經寫出這一行的地方與一個信心程度，再開啟一個審查頁面，讓使用者在上面勾選要刪的行。
接著它刪除勾選的行，讓 chinese skill 修改 twin，再執行各項檢查。
當一份 SKILL.md、一份寫規則的檔案或一份 README 重複了另一個地方、某個 script 或某個 hook 已經寫出的內容時，就對它使用這個 skill。

[SKILL.md](SKILL.md) 的 Workflow 裡的每個 step，以它的標題為名。
表中也寫出每個 step 的工作，以及它讀與寫的資料：

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | 找出目標檔、它的 twin 與它的 skill，並取得 Run Number | config.yaml、prompt | step file：step_0.yaml |
| Step 1 - List the Lines | 列出可標記的行、它們的項目與分段，以及目標檔指名的檔案 | step_0.yaml、目標檔 | lines.json、step file：step_1.yaml |
| Step 2 - Mark the Lines | 讓每一段各由一個 subagent 標記每一行，附上它的來源與信心程度 | step_0.yaml、lines.json、目標檔、指名的檔案 | marks-<n>.json、step file：step_2.yaml |
| Step 3 - Review the Marks | 建立審查頁面，並讓審查伺服器把它提供給使用者 | step_0.yaml、lines.json、marks-<n>.json | review.html、step file：step_3.yaml |
| Step 4 - Cut the Lines | 刪除勾選的行、修改 twin、執行各項檢查，並在使用者同意時 commit | step_0.yaml、lines.json、marks-<n>.json、review-status.json | 目標檔、它的 twin、step file：step_4.yaml |

skill 目錄裡 SKILL.md 以外、會被 step 用到的檔案：

- `scripts/list_lines.py` —— 列出可標記的行、項目、分段與指名的檔案
- `scripts/make_review.py` —— 建立審查頁面，並顯示勾選
- `scripts/review_server.js` —— 在 port 8793 提供審查頁面與其面板中的檔，並寫入勾選
- `scripts/apply_cuts.py` —— 從目標檔刪除勾選的行
- `scripts/test_reduce_md.py` —— 這四個 script 的測試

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
    CONFIG[/"config.yaml"/]
    TARGET[("Target file")]
    NAMED[/"The files that the target names"/]
    CK0[("Step file: step_0.yaml")]
    LINES[("lines.json")]
    CK1[("Step file: step_1.yaml")]
    MARKS[("marks-n.json")]
    CK2[("Step file: step_2.yaml")]
    PAGE[("review.html")]
    CK3[("Step file: step_3.yaml")]
    STATUS[("review-status.json")]
    TWIN[("Twin")]
    CK4[("Step file: step_4.yaml")]

    USER --> PROMPT
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    S0 --> CK0
    CK0 --> S1(["Step 1 - List the Lines"])
    TARGET --> S1
    S1 --> LINES
    S1 --> CK1
    LINES --> S2(["Step 2 - Mark the Lines"])
    TARGET --> S2
    NAMED --> S2
    S2 --> MARKS
    S2 --> CK2
    MARKS --> S3(["Step 3 - Review the Marks"])
    LINES --> S3
    S3 --> PAGE
    S3 --> CK3
    PAGE --> USER
    USER --> STATUS
    STATUS --> S4(["Step 4 - Cut the Lines"])
    LINES --> S4
    MARKS --> S4
    TARGET <--> S4
    S4 --> TWIN
    S4 --> CK4
    CK0 --> S2
    CK0 --> S3
    CK0 --> S4
    USER -.-> S4

    linkStyle 0,1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24 stroke:#2563eb,stroke-width:2.5px
```

圖的讀法：

- 平行四邊形是 external input，旗形是 one-run data，圓柱是 record。
  record 包括每個 step 的 step file、Working Dir 中的資料檔、目標檔與它的 twin。
  每個 step 也會把它的時間與它的 AI 模型加進 run record，圖中不畫這份 record。
  圓角方框是 step。
- 六角形是 skill 之外的 role：使用者，提供 prompt、在審查頁面上勾選行，並回答 Step 4 的問題。
- 實線箭頭沿著資料移動的方向搬移資料。
  雙頭箭頭是某個 step 既讀又寫的資料：Step 4 讀目標檔，並從中刪除行。
  虛線箭頭不搬移資料：它是一個先後順序，或一項由人做的改動。
- 藍色箭頭搬移的資料會進入某個 record，或成為某個 record 的內容。
  其餘箭頭一律是黑色。
  只決定某個 step 如何運作的資料，箭頭是黑色，即使那個 step 會寫 record。
  例如 `config.yaml`。
- 使用者在審查頁面上勾選行，審查伺服器把勾選寫進 `review-status.json`；圖中把這畫成一條從使用者出發的箭頭。
  伺服器是一個執行中的程式，不是資料，而且沒有任何 step 寫那個檔案。
- Step 0 的 step file 把目標檔、它的 twin、它的 skill 與 Run Number 交給後續的 step。
  進入 Step 1 的箭頭是藍色，因為 Step 1 把目標檔的路徑寫進 `lines.json`。

## Step Purposes

每個 step，以它在 SKILL.md 中的標題為名，並附上它的 Purpose：要有這個 step 的原因。

- Step 0 - Warmup
  它只找一次目標檔，讓每個後續 step 與 `run step N` 都從 step file 讀到同一個檔案。
- Step 1 - List the Lines
  由程式每次以同樣的方式找出行、項目與分段，所以 Step 2 的各個 subagent 標記的是同一批行，兩段之間也不會漏掉任何一行。
- Step 2 - Mark the Lines
  標記是一種需要整份檔案與它所指名之檔案的判斷，而分段讓多個 subagent 能同時進行。
  note 用繁體中文寫，因為使用者在 review page 上讀它。
- Step 3 - Review the Marks
  由使用者決定刪掉什麼，而一個可以勾選的頁面能呈現數百行的標記，這是對話做不到的。
  各個 subagent 分開標記各段，所以由程式找出任何一段都看不到的東西：互以對方為出處的兩行，以及勾選它的 item 就會被刪掉的 fix-conflict 行。
- Step 4 - Cut the Lines
  它只在使用者勾選之後才修改檔案，而且依行清單刪除，所以在 Step 1 之後改過的檔案不會在錯的行被刪。

## Files Each Step Uses

這份 README.md 只說明一次，這個 skill 如何遵守 skill-writing.md 的「scripted-versus-not」規則：
**Step 1、Step 3 與 Step 4 執行 script，Step 0 與 Step 2 不執行**，因為找出可標記的行、建立頁面、保存勾選與刪除行，每次都一樣，而判斷另一個地方是否已經寫出某條規則，則是一種判斷。

```
Step 0 - Warmup
  reads   config.yaml
  checks  that these exist:
          reduce-md/scripts/list_lines.py
          reduce-md/scripts/make_review.py
          reduce-md/scripts/review_server.js
          reduce-md/scripts/apply_cuts.py
  checks  that <target> is there, is a .md file, and is not a -tw.md file
  writes  the step file: step_0.yaml

Step 1 - List the Lines
  reads   the step file: step_0.yaml
  runs    reduce-md/scripts/list_lines.py
          ├─ reads <target>
          └─ writes work/lines.json
  writes  the step file: step_1.yaml

Step 2 - Mark the Lines
  reads   the step file: step_0.yaml
  reads   work/lines.json
  starts  one subagent for each part, at most 8 at a time
          ├─ reads <target> and the files that work/lines.json names
          └─ writes work/marks-<n>.json
  writes  the step file: step_2.yaml

Step 3 - Review the Marks
  reads   the step file: step_0.yaml
  runs    reduce-md/scripts/make_review.py build
          ├─ reads work/lines.json and work/marks-<n>.json
          └─ writes work/review.html
  runs    reduce-md/scripts/review_server.js, in the background, when no review server runs
          └─ writes work/review-status.json when the user ticks a line
  writes  the step file: step_3.yaml

Step 4 - Cut the Lines
  reads   the step file: step_0.yaml
  runs    reduce-md/scripts/make_review.py selections
          └─ reads work/lines.json, work/marks-<n>.json and work/review-status.json
  runs    reduce-md/scripts/apply_cuts.py
          ├─ reads work/lines.json, work/marks-<n>.json and work/review-status.json
          └─ writes <target>
  runs    the chinese skill on <target>, when it has a twin
          └─ writes the twin
  runs    common/scripts/run_skill_checks.py, or common/scripts/check_md_style.py
  runs    common/scripts/commit_own.py, on the user's yes
  writes  the step file: step_4.yaml
```

沒有任何一次執行會讀 SKILL-tw.md、這份 README.md 或 README-tw.md。

# When the Skill Is Changed

`⇄`：兩份檔案一起改。
`─▶`：一份檔案依賴另一份的規定或格式。

```
reduce-md/SKILL.md
 ├─⇄ reduce-md/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ reduce-md/README.md and README-tw.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ reduce-md/scripts/list_lines.py, make_review.py, review_server.js and apply_cuts.py
 │     what each step says that each script does, its arguments, its files and its exit status
 │     and the meaning of each mark and confidence, which make_review.py writes on the review page
 │     └─⇄ reduce-md/scripts/test_reduce_md.py: the cases that examine the scripts
 ├─▶ common/skills/chinese/SKILL.md: how Step 4 has the twin changed
 ├─▶ common/scripts/save_step.md: the step saver, which each step runs
 ├─▶ common/scripts/run_skill_checks.py and check_md_style.py: the checks of Step 4
 ├─▶ common/scripts/commit_own.py: the commit of Step 4
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/run-data-rules.md: the Working Dir of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

reduce-md/scripts/list_lines.py
 └─⇄ reduce-md/scripts/make_review.py, review_server.js and apply_cuts.py
       the shape of lines.json, which the three read

reduce-md/scripts/make_review.py
 └─⇄ reduce-md/scripts/apply_cuts.py
       the shape of marks-<n>.json and review-status.json, and which lines can be ticked

reduce-md/README.md
 ├─⇄ reduce-md/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ the Working Dirs of earlier runs: a change to the shape of lines.json, of a marks file or of
      review-status.json leaves them in the old shape, and a review server that runs keeps the old code
      until it is stopped
```

改動之後，做適用於它的檢查：

- `run_skill_checks.py reduce-md`：它沒有 `[FAIL]` 行，而且你讀過每一個 `[WARN]`。
- `/check-skill reduce-md`：每一項檢查都沒有問題，或你對每一個結果都做出決定。
- `test_reduce_md.py`，由 `run_skill_checks.py` 執行：每一個案例都通過。

# Tracked Dependencies

header quote 列出一個檔案所依賴的檔案。
`depends_on.py check` 指出其中哪些檔案在 `depends_on.py record` 記錄之後改過。
為了讓 SKILL.md 保持精簡，這份 README.md 列出 SKILL.md 在 skill 之外所依賴的檔案。

```
reduce-md/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/skills/chinese/SKILL.md
  ─▶ common/scripts/save_step.md
  ─▶ common/scripts/run_skill_checks.py
  ─▶ common/scripts/check_md_style.py
  ─▶ common/scripts/commit_own.py
```

如果 `depends_on.py check` 把其中某個檔案顯示為 CHANGED，就讀它的改動。
讓 SKILL.md 與這份 README.md 跟它一致，再以 `depends_on.py record` 重新記錄。
