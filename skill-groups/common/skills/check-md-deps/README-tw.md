# check-md-deps

> [DFD.md](../../references/DFD.md)  `2026-11-26`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-11-29`  `09d3f11aa502`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-29`  `3896781eec79`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-29`  `d13d8c3e4c77`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-28`  `ac5c25d06a01`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-28`  `d286787c0562`
> [chinese/SKILL.md](../chinese/SKILL.md)  `2026-11-28`  `b9bf318ac24f`
> [check-wiki-doc/SKILL.md](../check-wiki-doc/SKILL.md)  `2026-11-28`  `887ed407e5cf`
> [depends_on.py](../../scripts/depends_on.py)  `2026-11-27`  `f23b227b0429`
> [diff_md.py](../chinese/scripts/diff_md.py)  `2026-11-26`  `2d1c7e386b6f`

這份 README.md 說明 check-md-deps skill 由哪些部分組成，以及它的 [SKILL.md](SKILL.md) 依賴哪些檔案。
skill 每次執行時，都會讀取整份 SKILL.md。
因此，執行時不需要的部分都放在這份 README.md。
SKILL.md 沒有連到這份 README.md 的連結，所以沒有任何一次執行會讀它。

修改本 skill 之前，先讀這份 README.md。
做完「When the Skill Is Changed」列出的每一項修改，再做那裡列出的檢查。
skill 的各個 step 怎麼寫，見 [skill-writing.md](../../rules/skill-writing.md)。

圖中的路徑都用簡寫：`check-md-deps/` 指 `skill-groups/common/skills/check-md-deps/`，`common/` 指 `skill-groups/common/`。

# Overview

check-md-deps skill 檢查一份 Markdown 檔在它的 header quote 中列出的依賴，以及它的 TW twin 是否跟得上它。
可用在 SKILL.md、RSDC、template 或 wiki note，或它們所在的目錄。
在使用者指名要套用的建議之前，它不改任何檔。

[SKILL.md](SKILL.md) 的 Workflow 裡的每個 step，以它的標題為名。
表中也寫出每個 step 的工作，以及它讀與寫的資料：

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | 找出目標檔 | config.yaml、prompt | step_0.yaml |
| Step 1 - Scan the Dependencies | 找出每一個有改變或有錯誤的依賴 | 目標檔 | 掃描的 JSON |
| Step 2 - Write the Suggestions | 為每一項發現寫出一條編號的建議 | Step 1 的 JSON、每個有改變之依賴的 diff | 建議 |
| Step 3 - Apply the Named Suggestions | 套用使用者指名的建議 | 目標檔 | 目標檔與它們的 header quote |

除了 SKILL.md，skill 目錄裡各個 step 用到的檔：

- `scripts/scan_md_deps.py` —— 掃描 header quote 與 TW twin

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
    PATHS>"Target paths"]
    TARGET[("Target files")]
    LINKED[/"Documents depended on"/]
    TWIN[("TW twins")]
    FACTS>"JSON of the Dependency Scanner"]
    REPORT>"Report"]
    NAMED>"Suggestions named"]

    USER --> PROMPT
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    S0 --> PATHS
    PATHS --> S1(["Step 1 - Scan the Dependencies"])
    TARGET --> S1
    LINKED --> S1
    TWIN --> S1
    S1 --> FACTS
    FACTS --> S2(["Step 2 - Write the Suggestions"])
    TARGET --> S2
    LINKED --> S2
    S2 --> REPORT
    REPORT --> USER
    USER --> NAMED
    NAMED --> S3(["Step 3 - Apply the Named Suggestions"])
    REPORT --> S3
    LINKED --> S3
    S3 <--> TARGET
    S3 <--> TWIN

    linkStyle 16,17,18,19 stroke:#2563eb,stroke-width:2.5px
```

圖的讀法：

- 平行四邊形是 external input，旗形是 one-run data，圓柱是 record。
  external input 是 `config.yaml`，以及 target file 所依賴的文件。
  one-run data 是 prompt、Step 0 從它解析出的 target 路徑、Dependency Scanner 的 JSON、報告，以及使用者指名的 suggestion。
  record 是 target file，只有 Step 3 寫它們，以及 TW twin，由 Step 3 交給 chinese skill 寫。
  每個 step 也更新 run record，圖中不畫這個 record。
  圓角方框是 step。
- 六角形是 skill 外部的 role：使用者，提供 prompt、閱讀報告，並指名要套用的 suggestion。
- 實線箭頭沿著資料移動的方向搬移資料。
  雙頭箭頭是某個 step 既讀又寫的資料。
- 藍色箭頭搬移的資料會進入某個 record，或成為某個 record 的內容：Step 3 套用的 suggestion、所依賴文件的 fingerprint（Step 3 把它記錄在 target file 中），以及由 chinese skill 譯成 TW twin 的 target file。
  其餘箭頭一律是黑色。
  使用者指名的 suggestion 只選出 Step 3 要套用哪些 suggestion，所以它的箭頭是黑色。
- 本 skill 不寫 step 檔。
  agent 在執行期間保留每個 step 的資料，所以圖中把它們畫成 one-run data。

## Step Purposes

每個 step，以它在 SKILL.md 中的標題為名，並附上它的 Purpose：要有這個 step 的原因。

- Step 0 - Warmup
  它在任何檔案被讀之前確定本次執行要檢查哪些檔案、它的程式在哪裡，因此後面沒有任何 step 得去猜路徑。
- Step 1 - Scan the Dependencies
  由程式找出讀者可能漏掉的每一項事實——用眼睛比對的 fingerprint、多隔了一行空白而離開 header quote 的一行、一份文件在它的日期之後改了什麼——因此讀者只剩下需要判斷的部分。
- Step 2 - Write the Suggestions
  它把這些事實變成使用者可以一次處理一項的決定，因為一份文件改了之後，target file 是否仍然成立，是要讀的事，不是比對的事。
- Step 3 - Apply the Named Suggestions
  它只改動使用者同意的部分，並證明改動生效，因為沒被要求就做的修正，會把它所修的 finding 藏起來。

## Files Each Step Uses

這份 README.md 只說明一次，這個 skill 如何遵守 skill-writing.md 的「scripted-versus-not」規則：
**Step 1 執行 script，Step 3 為每一項要 record 的 suggestion 執行一支；Step 0 與 Step 2 不執行**，因為找出改了什麼、header quote 在哪裡違反格式，是程式能完整做完的比對，而一份依賴的文件改了之後，判斷 target file 是否仍然成立、以及該改寫成什麼，是要讀的事。
每個 step 也執行 step saver `common/scripts/save_step.py`，但只為了記錄這次執行。
這是程式就能做的固定寫入。

```
Step 0 - Warmup
  reads   config.yaml: skillGroups, when it is there
  reads   the prompt: the target paths
  checks  that these exist:
          check-md-deps/scripts/scan_md_deps.py
          common/scripts/depends_on.py
          common/skills/chinese/scripts/diff_md.py (without it, each TW twin is UNCHECKED)

Step 1 - Scan the Dependencies
  runs    check-md-deps/scripts/scan_md_deps.py [--config]
          ├─ reads the header quote of each target file
          ├─ reads each document depended on, and its git history when it changed
          ├─ runs common/skills/chinese/scripts/diff_md.py for each target file with a TW twin
          └─ writes its JSON to stdout, and no file

Step 2 - Write the Suggestions
  reads   the JSON of Step 1
  reads   the diff of each CHANGED dependency, or the document as it is now
  reads   the lines of the target file that rely on it, and the change set of each TW twin

Step 3 - Apply the Named Suggestions
  writes  each target file: the edits that the user names
  runs    common/scripts/depends_on.py record [--target] [--cited], for a suggestion that records,
          on the target file and on its TW twin
  runs    /chinese on the target file, for a twin suggestion
  runs    check-md-deps/scripts/scan_md_deps.py again on the target files changed
```

沒有任何一次執行會讀 SKILL-tw.md、這份 README.md 或 README-tw.md。

# When the Skill Is Changed

`⇄`：兩份檔案一起改。
`─▶`：一份檔案依賴另一份的規定或格式。

```
check-md-deps/SKILL.md
 ├─⇄ check-md-deps/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ check-md-deps/README.md and README-tw.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ check-md-deps/scripts/scan_md_deps.py
 │     the verdicts, the format problems, the twin verdicts and the keys of its JSON, which Step 1
 │     and Step 2 use, and its exit status
 │     └─⇄ check-md-deps/scripts/test_scan_md_deps.py: the cases that examine the script
 ├─▶ common/scripts/depends_on.py: the format of a header quote, the fingerprint, and record,
 │     which Step 3 runs
 ├─▶ common/skills/chinese/scripts/diff_md.py: the twin verdict and the change set, which the
 │     Dependency Scanner runs; and the chinese skill, which Step 3 runs for a twin suggestion
 ├─▶ common/skills/check-wiki-doc/SKILL.md: Step 4 - Report the Results, the report format of Step 2
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/run-data-rules.md: the Run Number and the run record of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

check-md-deps/README.md
 ├─⇄ check-md-deps/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates
```

改動之後，做適用於它的檢查：

- `run_skill_checks.py check-md-deps`：它沒有 `[FAIL]` 行，而且你讀過每一個 `[WARN]`。
- `/check-skill check-md-deps`：每一項檢查都沒有問題，或你對每一個結果都做出決定。

# Tracked Dependencies

header quote 列出一個檔案所依賴的檔案。
`depends_on.py check` 指出其中哪些檔案在 `depends_on.py record` 記錄之後改過。
為了讓 SKILL.md 保持精簡，這份 README.md 列出 SKILL.md 在 skill 之外所依賴的檔案。

```
check-md-deps/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/skills/chinese/SKILL.md
  ─▶ common/skills/check-wiki-doc/SKILL.md
  ─▶ common/scripts/depends_on.py
  ─▶ common/skills/chinese/scripts/diff_md.py
```

如果 `depends_on.py check` 把其中某個檔案顯示為 CHANGED，就讀它的改動。
讓 SKILL.md 與這份 README.md 跟它一致，再以 `depends_on.py record` 重新記錄。
