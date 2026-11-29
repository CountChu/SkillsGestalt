# chinese

> [DFD.md](../../references/DFD.md)  `2026-11-26`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-11-29`  `09d3f11aa502`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-29`  `3896781eec79`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-29`  `d13d8c3e4c77`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-28`  `ac5c25d06a01`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-28`  `d286787c0562`
> [tw-keep-english.md](../../references/tw-keep-english.md)  `2026-11-27`  `bd041b34dda9`
> [depends_on.py](../../scripts/depends_on.py)  `2026-11-27`  `f23b227b0429`

這份 README.md 說明 chinese skill 由哪些部分組成，以及它的 [SKILL.md](SKILL.md) 依賴哪些檔案。
skill 每次執行時，都會讀取整份 SKILL.md。
因此，執行時不需要的部分都放在這份 README.md。
SKILL.md 沒有連到這份 README.md 的連結，所以沒有任何一次執行會讀它。

修改本 skill 之前，先讀這份 README.md。
做完「When the Skill Is Changed」列出的每一項修改，再做那裡列出的檢查。
skill 的各個 step 怎麼寫，見 [skill-writing.md](../../rules/skill-writing.md)。

圖中的路徑都用簡寫：`chinese/` 指 `skill-groups/common/skills/chinese/`，`common/` 指 `skill-groups/common/`。

# Overview

chinese skill 把一份英文 Markdown 檔翻譯成繁體中文，寫成放在它旁邊的 twin。
每次有 twin 的英文檔改變時，以及要新的 twin 時，使用它。
它只翻譯 twin 上一次 commit 之後改變的文字，接著比對兩份檔。

[SKILL.md](SKILL.md) 的 Workflow 裡的每個 step，以它的標題為名。
表中也寫出每個 step 的工作，以及它讀與寫的資料：

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | 找出原檔與它的 twin | config.yaml、prompt | run record |
| Step 1 - Inventory the Kept-English Spans and the Changes | 列出保留英文的片段，以及改變的文字 | 原檔、twin、keep-English 清單 | 清冊、變更集 |
| Step 2 - Translate into the TW Twin | 翻譯變更集，或整份檔 | 原檔、清冊、變更集、keep-English 清單 | TW twin |
| Step 3 - Parity Check | 比對 twin 與原檔 | 原檔、TW twin | TW twin 的修正 |
| Step 4 - Offer to Commit | 使用者同意時 commit twin | TW twin | 一個 commit |

除了 SKILL.md，skill 目錄裡各個 step 用到的檔：

- `scripts/scan_md.py` —— 保留英文之片段的清冊
- `scripts/diff_md.py` —— 從 git 得出 twin 的變更集
- `scripts/check_parity.py` —— twin 的對照檢查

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
    ANSWERS>"Answers"]
    CONFIG[/"config.yaml"/]
    SRC[/"source file"/]
    TMPL[/"template and its twin"/]
    PATHS>"Resolved paths"]
    INV>"Inventory"]
    CHANGES>"Change set"]
    RESULT>"Parity result"]
    KEEP[("keep-English list")]
    TWIN[("TW twin")]
    GIT[("git history")]

    USER --> PROMPT
    USER --> ANSWERS
    PROMPT --> S0(["Step 0 - Warmup"])
    ANSWERS --> S0
    CONFIG --> S0
    SRC --> S0
    S0 --> PATHS
    PATHS --> S1(["Step 1 - Inventory the Kept-English Spans and the Changes"])
    SRC --> S1
    KEEP --> S1
    TWIN --> S1
    GIT --> S1
    ANSWERS --> S1
    S1 --> INV
    S1 --> CHANGES
    PATHS --> S2(["Step 2 - Translate into the TW Twin"])
    INV --> S2
    CHANGES --> S2
    SRC --> S2
    S2 <--> KEEP
    S2 <--> TWIN
    PATHS --> S3(["Step 3 - Parity Check"])
    SRC --> S3
    KEEP --> S3
    GIT --> S3
    S3 <--> TWIN
    S3 --> RESULT
    PATHS --> S4(["Step 4 - Offer to Commit"])
    RESULT --> S4
    ANSWERS --> S4
    SRC --> S4
    TWIN --> S4
    KEEP --> S4
    S4 <--> GIT
    RESULT --> USER
    TWIN --> USER
    TMPL --> S1
    TMPL --> S3

    linkStyle 13,16,18,19,20,22,25,30,31,32,33,36,37 stroke:#2563eb,stroke-width:2.5px
```

圖的讀法：

- 平行四邊形是 external input，旗形是 one-run data，圓柱是 record。
  external input 是 `config.yaml`、source file，以及 source file 的 header quote 所指名的 template，連同 template 的 twin：沒有任何 step 寫它們。
  one-run data 是 prompt 與使用者的回答、Step 0 解析出的路徑、Step 1 印出的清冊與 change set，以及 Step 3 印出的 parity 結果。
  record 是 TW twin、keep-English list 與 git history。
  每個 step 也更新 run record，圖中不畫這個 record。
  圓角方框是 step。
- 六角形是 skill 外部的 role：使用者，提供 prompt 與回答，並閱讀 parity 結果與 TW twin。
- 實線箭頭沿著資料移動的方向搬移資料。
  雙頭箭頭是某個 step 既讀又寫的資料。
- 藍色箭頭搬移的資料會進入某個 record，或成為某個 record 的內容。
  其餘箭頭一律是黑色。
  template 的 twin 經由清冊進入 TW twin：Step 1 印出 template 的 twin 對每一行 shared line 的寫法，再由 Step 2 照抄，所以從 template 到 Step 1、從 Step 1 到清冊、從清冊到 Step 2 的三個箭頭是藍色；Step 3 修正 TW twin 時，也照抄 template 的 twin 的寫法與 source file 的 kept-English span，所以從 template 與 source file 到 Step 3 的兩個箭頭也是藍色。
  只決定某個 step 如何運作的資料，箭頭是黑色，即使那個 step 會寫 record。
  例如 `config.yaml`、Step 0 解析出的路徑、change set，以及 Step 1 與 Step 3 從 git history 讀到的 baseline。
- 各個 step 依序改動這三個 record，而每個 writer 也讀它所改動的 record。
  Step 1 讀的是先前的執行留下的 keep-English list，之後 Step 2 才在其中加入一個 term。
  Step 1 讀 TW twin、Step 2 讀它保留的行，之後 Step 2 才寫出 change set 所指名的內容；整份翻譯時，Step 2 讀它要取代的 twin，只為了取得它的標題。
  Step 3 修正它所檢查的 TW twin，所以 Step 2 與 Step 3 依序改動 TW twin。
  Step 1 與 Step 3 讀的是先前的執行與使用者留下的 git history，之後 Step 4 才在其中加入一個 commit。
- 本 skill 不寫 step 檔：每個 step 都重新從 prompt 與磁碟上的檔案取得它的輸入。

## Step Purposes

每個 step，以它在 SKILL.md 中的標題為名，並附上它的 Purpose：要有這個 step 的原因。

- Step 0 - Warmup
  它在翻譯開始之前確定本次執行要翻譯哪個檔案、它的 twin 放在哪裡，因為靠猜的執行會把 twin 寫進別的 skill 的目錄，而後面沒有任何 step 會發現。
- Step 1 - Inventory the Kept-English Spans and the Changes
  它一次從整份檔案確定哪些部分保持不譯、以及到底要翻譯什麼，因為一段一段決定的話，同一個 identifier 會在一節保持英文、到下一節卻變成中文，而整份重譯的 twin 會重寫別人已經讀過的行；這也是最後一個能把不需要翻譯的 source 擋下來的地方。
- Step 2 - Translate into the TW Twin
  它做出翻譯：這是 workflow 中唯一需要判斷語意、而不是比對文字的部分，也是要有這個 skill 的原因。
- Step 3 - Parity Check
  它證明 twin 保留了 source 的骨架，因為漏掉一個標題、留下一條沒關上的 fence 或少了一欄表格的翻譯，讀起來依然通順，只有拿它和 source 比對才找得到。
- Step 4 - Offer to Commit
  它給下一次執行一個 baseline：下一次執行拿 source 和最後一次改動 TW twin 的 commit 比對，所以沒有 commit 的 twin，或沒和 source 一起 commit 的 twin，都留不下精確的 baseline，下一次執行就會整份重譯。

## Files Each Step Uses

這份 README.md 只說明一次，這個 skill 如何遵守 skill-writing.md 的「scripted-versus-not」規則：
**Step 1 與 Step 3 執行 script，Step 0、Step 2 與 Step 4 不執行**，因為清冊、change set 與各項檢查都是精確的比對，程式做得更快而且不會漏，而 Step 0 判斷使用者的意思，Step 2 就是翻譯本身，是程式做不到的語意判斷，Step 4 則取決於使用者的回答，它的 commit 只是一個 `git` 指令。
每個 step 也執行 step saver `common/scripts/save_step.py`，但只為了記錄這次執行。
這是程式就能做的固定寫入。

```
Step 0 - Warmup
  reads   config.yaml: skillGroups
  reads   the prompt: the source file, or a skill name, and run step N
  checks  that these exist:
          chinese/scripts/scan_md.py
          chinese/scripts/check_parity.py
          chinese/scripts/diff_md.py
          common/references/tw-keep-english.md
          common/scripts/depends_on.py
  checks  the source file: its name, and its frontmatter when it has one

Step 1 - Inventory the Kept-English Spans and the Changes
  runs    scan_md.py --file --keep
          ├─ reads the source file, the keep-English list, and the template and its twin
          │    that the header quote names
          └─ writes the inventory to stdout; exit 2 is ALREADY-CHINESE
  runs    diff_md.py --en --tw
          ├─ reads the source file, the TW twin and the git history
          └─ writes the change set and the verdict to stdout

Step 2 - Translate into the TW Twin
  reads   the source file, the inventory, the change set and the keep-English list
  writes  the TW twin: the change set, or the whole file for FULL
  writes  common/references/tw-keep-english.md, only to add a term that the run decided

Step 3 - Parity Check
  runs    check_parity.py --en --tw --keep
          ├─ reads the source file, the TW twin, the keep-English list, and the template's twin
          └─ writes one line for each comparison to stdout
  runs    diff_md.py --en --tw --verify, after an update in place
  writes  the TW twin: the corrections of each mismatch

Step 4 - Offer to Commit
  runs    git commit of the TW twin, the source file and the keep-English list, on the user's yes
```

沒有任何一次執行會讀 SKILL-tw.md、這份 README.md 或 README-tw.md。

# When the Skill Is Changed

`⇄`：兩份檔案一起改。
`─▶`：一份檔案依賴另一份的規定或格式。

```
chinese/SKILL.md
 ├─⇄ chinese/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ chinese/README.md and README-tw.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ chinese/scripts/scan_md.py, diff_md.py and check_parity.py
 │     what Step 1 and Step 3 say each script does, its arguments, its output and its exit status;
 │     check-md-deps runs diff_md.py too
 │     └─⇄ chinese/scripts/test_check_parity.py: the cases that examine check_parity.py and diff_md.py
 ├─▶ common/references/tw-keep-english.md: the terms that stay English, and the rule for a new term
 ├─▶ common/scripts/depends_on.py: the header quote that scan_md.py and check_parity.py read
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/run-data-rules.md: the Run Number and the run record of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

chinese/README.md
 ├─⇄ chinese/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the skills that record this SKILL.md
 └─ each skill with a twin records chinese/SKILL.md in the header quote of its README pair, as
    README-tmp.md does: a change here makes them CHANGED, to be read and recorded again

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ the TW twins that earlier runs wrote: a change to a rule of the translation leaves them
      in the old form until their next run, or the keep-English chore
```

改動之後，做適用於它的檢查：

- `run_skill_checks.py chinese`：它沒有 `[FAIL]` 行，而且你讀過每一個 `[WARN]`。
- `/check-skill chinese`：每一項檢查都沒有問題，或你對每一個結果都做出決定。
- `run_skill_checks.py chinese` 也會執行 `test_check_parity.py`：`diff_md.py` 先給出 `FULL`、再給出 `INCREMENTAL`，而且 `check_parity.py` 的每一項檢查都讓正確的例子通過、擋下錯誤的例子。

# Tracked Dependencies

header quote 列出一個檔案所依賴的檔案。
`depends_on.py check` 指出其中哪些檔案在 `depends_on.py record` 記錄之後改過。
為了讓 SKILL.md 保持精簡，這份 README.md 列出 SKILL.md 在 skill 之外所依賴的檔案。

```
chinese/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/references/tw-keep-english.md
  ─▶ common/scripts/depends_on.py
```

如果 `depends_on.py check` 把其中某個檔案顯示為 CHANGED，就讀它的改動。
讓 SKILL.md 與這份 README.md 跟它一致，再以 `depends_on.py record` 重新記錄。
