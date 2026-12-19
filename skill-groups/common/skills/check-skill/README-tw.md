# check-skill

> [DFD.md](../../references/DFD.md)  `2026-12-13`  `9ecd108c28ef`
> [data-types.md](../../references/data-types.md)  `2026-12-13`  `3745c7e1c995`
> [md-style.md](../../rules/md-style.md)  `2026-12-13`  `686e306bbbe6`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-12-13`  `d74f1255724a`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-12-13`  `52daef7b135d`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-12-13`  `5d634f8d8ce5`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-12-13`  `1165b61c83fa`
> [depends_on.py](../../scripts/depends_on.py)  `2026-12-13`  `585e08f3cf8b`
> [chinese/SKILL.md](../chinese/SKILL.md)  `2026-12-13`  `6751ee8c06bf`

修改本 skill 之前，先讀這份 README.md。
做完「When the Skill Is Changed」列出的每一項修改，再做那裡列出的檢查。

圖中的路徑都用簡寫：`check-skill/` 指 `skill-groups/common/skills/check-skill/`，`common/` 指 `skill-groups/common/`。
`<skill>/` 是某個 checked skill 的目錄，`checkpoints/`、`database/`、`dashboard/` 與 `AGENTS.md` 位於 workspace 根目錄。

# Overview

check-skill skill 檢查 prompt 指名的每一個 skill 的 SKILL.md 與 README.md。
它把它們與 SKILL 與 README template，以及 workspace 的規則比對。
人或 skill 寫出或修改 skill 之後，使用它。
它在 review.html 上列出每一個問題與它的修正，使用者在這個頁面上指名要套用的項目。

[SKILL.md](SKILL.md) 的 Workflow 裡的每個 step，以它的標題為名。

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | 開始這次執行並找出判準 | config.yaml、checking-criteria.md | run record |
| Step 1 - Resolve Skills and Select Checks | 找出 prompt 選擇的 skill 與檢查 | prompt | step_1.yaml |
| Step 2 - Scan the Checked Skills | 收集每一個 skill 的事實 | 每一個 skill | facts.yaml、lint.txt |
| Step 3 - Apply the Selected Checks | 套用每一項選擇的檢查 | checking-criteria.md、facts.yaml、lint.txt、兩份 template | 發現 |
| Step 4 - Report the Findings | 建出各項發現的 review.html | 發現 | entries.json、review.html |
| Step 5 - Update skills.md | 把每一個 skill 的結果寫進 skills.md | 發現 | skills.md |
| Step 6 - Apply the Named Entries | 套用使用者指名的項目 | 選擇、每一個 skill | 每一個 skill、skills.md |

除了 SKILL.md，skill 目錄裡各個 step 用到的檔：

- `scripts/scan_skill.py` —— skill 的事實
- `scripts/lint_skill.py` —— lint 檢查，由 lint_skill.md 說明
- `scripts/make_review.py` —— 各項發現的 review.html，以及使用者的選擇
- `scripts/review_server.js` —— 審核伺服器，保存使用者的選擇
- `scripts/update_dashboard.py` —— skills.md
- `references/checking-criteria.md` —— 各項檢查與它們的判準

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
    STMPL[/"SKILL-tmp.md"/]
    RTMPL[/"README-tmp.md"/]
    DECL[/"files the header quotes declare"/]
    FOLLOWED[/"references outside the skill that it follows"/]
    CRIT[/"checking-criteria.md"/]
    DFDDOC[/"DFD.md"/]
    TYPES[/"data-types.md"/]
    GSCRIPTS[/"skill-group scripts"/]
    AGENTSMD[/"AGENTS.md"/]
    OTHERS[/"every other skill"/]
    SETTINGS>"Run settings"]
    SEL>"Selection"]
    FACTS[("facts.yaml")]
    LINT[("lint.txt")]
    FINDINGS>"Findings"]
    REPORT>"Report"]
    CHECKED[("checked skill")]
    DASH[("skills.md")]
    ITEMS[("entries.json")]
    PAGE[("review.html")]
    STATUS[("review-status.json")]
    SERVER{{"review_server.js"}}
    CHOICES>"Choices"]

    USER --> PROMPT
    USER --> ANSWERS
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    S0 --> SETTINGS
    SETTINGS --> S1(["Step 1 - Resolve Skills and Select Checks"])
    ANSWERS --> S1
    CHECKED --> S1
    S1 --> SEL
    SEL --> S2(["Step 2 - Scan the Checked Skills"])
    CONFIG --> S2
    STMPL --> S2
    RTMPL --> S2
    DECL --> S2
    CHECKED --> S2
    S2 --> FACTS
    FACTS --> S3(["Step 3 - Apply the Selected Checks"])
    SEL --> S3
    CRIT --> S3
    STMPL --> S3
    RTMPL --> S3
    DFDDOC --> S3
    CONFIG --> S3
    CHECKED --> S3
    S3 --> FINDINGS
    SEL --> S4(["Step 4 - Report the Findings"])
    FINDINGS --> S4
    S4 --> REPORT
    REPORT --> USER
    SETTINGS --> S5(["Step 5 - Update skills.md"])
    SEL --> S5
    FINDINGS --> S5
    S5 <--> DASH
    ANSWERS --> S6(["Step 6 - Apply the Named Entries"])
    REPORT --> S6
    S6 <--> CHECKED
    S6 <--> DASH
    GSCRIPTS --> S3
    GSCRIPTS --> S2
    SETTINGS --> S2
    SETTINGS --> S6
    AGENTSMD --> S3
    CHECKED --> S4
    S4 --> ITEMS
    S4 --> PAGE
    STATUS --> S4
    PAGE --> USER
    PAGE --> SERVER
    USER --> CHOICES
    CHOICES --> SERVER
    SERVER --> STATUS
    STATUS --> S6
    ITEMS --> S6
    SETTINGS --> S4
    SERVER --> S4
    TYPES --> S3
    FOLLOWED --> S3
    CRIT --> S0
    CONFIG --> S6
    S2 --> LINT
    LINT --> S3
    OTHERS --> S2

    linkStyle 0,2,4,5,7,8,9,11,12,13,14,15,16,23,24,25,26,27,29,30,31,32,34,35,36,42,43,44,45,48,49,50,51,59,60,61 stroke:#2563eb,stroke-width:2.5px
```

圖的讀法：

- 平行四邊形是 external input：`config.yaml`、兩份 template、checked skill 的 header quote 所宣告的檔案、checked skill 遵循、位在它之外的 reference——step 寫出名稱的 reference、Obey 行寫出名稱的檔，以及 step 交出工作的 skill 的 `SKILL.md`——Step 3 為 check 3 與準則 1.4、4.4 讀它們、skill group 的 `scripts/` 裡的 script（Step 2 列出它們，step 執行其中一支時 Step 3 讀它）、checking-criteria.md、DFD.md、data-types.md、`AGENTS.md`（Step 3 為準則 5.6 與 5.7 讀它），以及其他每一個 skill（Step 2 拿它的 `SKILL.md` 定義的名稱與 checked skill 的名稱比對，並列出它的 `scripts/`）——沒有任何 step 會寫入它們。
  旗形是 one-run data：prompt 與 Answers、Step 0 解析出的執行設定、Step 1 做出的選取、Step 3 記下的 finding、Step 4 印出的報告，以及使用者在 review.html 的卡片上設定的 Choices。
  facts.yaml、lint.txt、entries.json、review.html 與 review-status.json 這些檔案都是 record：Working Dir 裡的資料檔，skill 不會刪掉它們。
  圓柱是 record：checked skill——它的 SKILL.md 與 README.md、它們的 twin、它的 script 與參考檔——facts.yaml、lint.txt、entries.json、review.html、review-status.json，以及 skills.md。
  每個 step 也會更新 run record，而圖中不畫這個 record。
  圓角方框是 step。
- 六角形是 skill 之外的 role：使用者，提供 prompt、Answers——在選單中選的 check，以及看完報告後的 `apply` 或指名的 entry——與 Choices，並閱讀報告與 review.html；Step 0 詢問時使用者打的 skill 名稱，算是 prompt 的一部分。
  review server `review_server.js` 也是 role：它先讀 review.html，確認每個 choice 都是該頁上某個 entry 的 choice，再把 Choices 寫進 review-status.json；它不是 step，因為它在執行結束後仍繼續運作，並服務每一次執行的頁面。
  Step 4 讀它對 probe 的回答，也就是它所服務的 review 根目錄，以決定給出 review.html 的連結還是路徑；這份回答只決定 Step 4 怎麼做，所以它的箭頭是黑色。
- 實線箭頭沿著資料移動的方向搬移資料。
- 藍色箭頭搬移的資料會進入某個 record，或成為某個 record 的內容。
  其餘箭頭一律是黑色。
  prompt 中的 skill 名稱、Step 1 解析出的路徑與這次執行的日期，會成為 skills.md 的列；finding 則成為它的計數，並透過報告成為 Step 6 所做的編輯，所以它們的箭頭是藍色。
  Step 2 把選取的 skill 名稱、兩份 template 的標題與共用 term、所宣告檔案的指紋、checked skill 的各行，以及其他 skill 定義的名稱寫進 facts.yaml，所以帶來這些資料的箭頭是藍色。
  Step 2 也把 lint_skill.py 印出的內容寫進 lint.txt，每一行都帶著 checked skill 的一個檔案與一行，所以它的箭頭是藍色。
  Step 3 為每項 finding 記下它的檔案、行號，以及取自 facts 或 checked skill 的整行原文，Step 4 再把它們寫進 entries.json，所以從 facts.yaml、lint.txt 與 checked skill 到 Step 3 的箭頭是藍色。
  Step 4 把 finding、Step 1 解析出的 skill，以及 checked skill 的各行寫進 entries.json 與 review.html，而重新產生的頁面會從 review-status.json 的 choice 開始，所以這些箭頭是藍色。
  Choices 會成為 review-status.json，review-status.json 會成為 Step 6 套用的 entry，所以它們的箭頭也是藍色。
  只決定某個 step 怎麼做的資料，例如 `config.yaml`、criteria、DFD.md、data-types.md、Answers、Step 4 用來找出 Working Dir 的執行設定、Step 6 只用來把每個 choice 對應到 entry 的 entries.json、review_server.js 讀到的 review.html，或 Step 3 所讀到的 template，維持黑色。
  Step 0 為了捨棄 criteria 沒有定義的編號而讀到的準則編號，以及 Step 6 在沒有跑過 Step 0 到 5 的 session 裡、為了 Step 0 解析的值而讀的 `config.yaml`，也維持黑色。
- 有兩個 record 是輪流編輯的：checked skill 在這次執行之前就已存在，skills.md 也是，只有第一次執行時由 Step 5 建立它。
  skills.md 先由 Step 5、再由 Step 6 編輯，兩者都會讀取自己要合併進去的那張表，所以誰也不會抹掉對方寫的東西。
  checked skill 由 Step 1 到 Step 4 照它被找到時的樣子讀取，只有 Step 6 會依使用者指名的 entry 寫入它。

## Step Purposes

- Step 0 - Warmup
  在同一處把 config、兩份 template、時鐘與 Run Number 一次固定下來，讓後續每個 step 都以相同的解析值為依據，也讓一次執行不可能裂成兩個 `{yymmdd-hh}` 戳記。
- Step 1 - Resolve Skills and Select Checks
  在讀進任何一個檔案之前，就把「檢查什麼」與「檢查哪些項目」兩件事一併定案，讓後續沒有任何 step 需要去猜一項沒有發話的 check 是通過了、還是從未被選取。
- Step 2 - Scan the Checked Skills
  把蒐集與判定分開——一次掃描就記錄下每個檔案含有什麼，讓每一項讀取事實的 check 都以同一份 facts.yaml 為依據，而不是重讀一遍該 skill、各自認定自己看到了什麼。
- Step 3 - Apply the Selected Checks
  讓六項只在「讀什麼」上有差別的 check 共用同一個判定迴圈，這樣一次縮到單一判準的執行，就不必再拖著五個空轉的 step。
- Step 4 - Report the Findings
  逐項 check，把每個問題與解決它的變更放在同一個編號與同一張卡片之下，讓使用者靠編號或點選逐項決定，而不必在問題與它的修正之間來回捲動，也不必去找它所引用的那一行。
- Step 5 - Update skills.md
  留下對話結束後一次執行唯一的痕跡——少了它，下週就沒有任何東西能說出哪些 skill 被檢查過、何時檢查的，以及還有什麼沒解決。
- Step 6 - Apply the Named Entries
  只執行使用者選定的那些 entry，並在 dashboard 上標記該 skill，因為一個被編輯過、那一列卻仍讀作「已檢查」的 skill，比根本沒有那一列更糟；它從 review-status.json 而不是對話中取得 choice，所以 choice 可以在另一個 session 裡做。

## Files Each Step Uses

**Step 2、Step 4 與 Step 5 以 script 完成自己的工作；Step 0、Step 1、Step 3 與 Step 6 不用**，因為蒐集事實、排出 review.html 與合併 dashboard 都是精確的工作，程式做起來一行也不會漏；而解析 prompt 取決於使用者的用詞，判定一項偏差與撰寫報告是閱讀與判斷，處理一個 entry 則是改寫文字並保住它的意思。
每個 step 也執行 `common/scripts/save_step.py`，但只為了記錄這次執行。
這是程式就能做的固定寫入。
Step 4 自己寫報告與 entries.json；它的 script 只檢查每個 line reference 並排出頁面，Step 4 也會確認 review_server.js 在運作。
Step 6 另外執行兩個不做它本身工作的 script：make_review.py，只用來讀回 choice；dashboard 的 script，只用來標記它編輯過的 skill。

```
Step 0 - Warmup
  reads   config.yaml
  reads   check-skill/references/checking-criteria.md: the criterion numbers it defines
  checks  that these exist:
          check-skill/scripts/scan_skill.py
          check-skill/scripts/update_dashboard.py
          check-skill/scripts/make_review.py
          check-skill/scripts/review_server.js
          check-skill/references/checking-criteria.md
          common/references/DFD.md
          common/references/data-types.md
          common/scripts/depends_on.py
          common/templates/SKILL-tmp.md
          common/templates/README-tmp.md
  writes  the run record: database/skill-runs/check-skill/{yymmdd}.{N}.yaml

Step 1 - Resolve Skills and Select Checks
  checks  that each skill named resolves to <skill>/SKILL.md under a skillGroups root
  asks    the user which checks to apply, when the prompt names none

Step 2 - Scan the Checked Skills
  runs    scan_skill.py
          ├─ reads config.yaml
          ├─ reads common/templates/SKILL-tmp.md and README-tmp.md: their headings, and SKILL-tmp.md's # TERMINOLOGY
          ├─ reads every text file in <skill>/, SKILL.md and README.md among them
          ├─ reads the SKILL.md of each other skill under the skillGroups roots: the names that its glossary
          │  and its # CONFIGURATION define
          ├─ lists the scripts in the scripts/ of each skill group and of each skill: a script a step names can be there
          ├─ loads common/scripts/depends_on.py: reads every file that a header quote of the skill declares,
          │  and gives the value of each {skillGroups.…} link of SKILL.md
          └─ writes facts.yaml: checkpoints/check-skill/{yymmdd}.{N}/facts.yaml
  reads   facts.yaml
  runs    lint_skill.py
          ├─ reads config.yaml
          ├─ reads every text file in <skill>/, SKILL.md and README.md among them
          └─ gives lint.txt: checkpoints/check-skill/{yymmdd}.{N}/lint.txt

Step 3 - Apply the Selected Checks
  reads   check-skill/references/checking-criteria.md
  reads   facts.yaml
  reads   lint.txt, for checks 1, 2, 4 and 5
  reads   for check 1: common/templates/SKILL-tmp.md and README-tmp.md, and the leftover-placeholder rule of <skill>/SKILL.md
  reads   for check 2: config.yaml, and <skill>/config.yaml when there is one
  reads   for checks 3, 4 and 5, and criteria 1.4, 1.15, 1.18, 1.20, 1.21, 1.24, 1.25 and 2.9: <skill>/SKILL.md whole
  reads   for criteria 1.4, 1.21, 2.9 and 4.4: each reference in <skill>/ that a step has the agent follow
  reads   for criteria 1.4, 1.21 and 4.4: each reference outside <skill>/ that a step has the agent follow,
          and each file that an Obey line of MUST FOLLOW names
  reads   for criterion 4.4: the SKILL.md of each skill that a step hands its work to
  reads   for check 3: each reference or script that a step leaves a claim of the description to
  reads   for check 5 and criteria 1.15, 1.18, 1.20 and 1.21: every script a step runs:
          in <skill>/scripts/, in <skill>/ itself, or in the scripts/ of a skill group,
          and every reference in <skill>/ that gives the agent a command to run
  reads   for criterion 5.6: AGENTS.md
  reads   for criterion 5.7: the When the Skill Is Changed of <skill>/README.md, common/rules/run-data-rules.md,
          and the Test Apps of AGENTS.md
  reads   for criterion 1.23: the Overview and the Files Each Step Uses of <skill>/README.md
  reads   for check 6: common/references/DFD.md and data-types.md, and <skill>/SKILL.md and <skill>/README.md whole
  reads   for criterion 6.5: every script that writes data a step uses

Step 4 - Report the Findings
  writes  entries.json: checkpoints/check-skill/{yymmdd}.{N}/entries.json
  runs    make_review.py build
          ├─ reads entries.json, the files of <skill>/ it cites, and review-status.json when it exists
          └─ writes review.html: checkpoints/check-skill/{yymmdd}.{N}/review.html
  runs    review_server.js --probe, and starts review_server.js when none answers
          └─ review_server.js serves checkpoints/check-skill/ on http://127.0.0.1:8792/,
             and writes review-status.json when the user changes a choice

Step 5 - Update skills.md
  runs    update_dashboard.py, once for each checked skill
          └─ edits dashboard/skills.md

Step 6 - Apply the Named Entries
  reads   config.yaml, when this session did not run Steps 0 to 5
  runs    make_review.py selections, on apply
          └─ reads entries.json and review-status.json
  edits   the files of <skill>/ that the named entries change, and their 繁體中文 twins
  runs    update_dashboard.py --mark-modified
          └─ edits dashboard/skills.md
```

每個 step 也會更新 run record，而 Step 5 在其中寫入 `result: completed`。
沒有任何一次執行會讀 SKILL-tw.md、README.md、本檔或 checking-criteria-tw.md。

# When the Skill Is Changed

`⇄`：兩份檔案一起改。
`─▶`：一份檔案依賴另一份的規定或格式。

```
check-skill/SKILL.md
 ├─⇄ check-skill/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ check-skill/README.md and README-tw.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ check-skill/references/checking-criteria.md and checking-criteria-tw.md
 │     the six checks and the inputs Step 3 gives each one, and the fact groups the criteria read
 ├─⇄ check-skill/scripts/scan_skill.py
 │     the facts Step 2 lists and the arguments it passes, and the fact groups the criteria read
 │     └─⇄ check-skill/scripts/test_scan_skill.py: the cases that examine its facts of the scripts, the saves,
 │           the data files and the glossary terms
 ├─⇄ check-skill/scripts/lint_skill.py, lint_skill.md and lint_skill-tw.md
 │     the rules of lint.txt that Step 2 writes, and the criteria that take their findings from it
 │     └─⇄ check-skill/scripts/test_lint_skill.py: the cases that examine the script
 ├─⇄ check-skill/scripts/update_dashboard.py
 │     the --result format of Step 5, and the dashboard's cells: one for each check
 │     └─⇄ check-skill/scripts/test_update_dashboard.py: the cases that examine a narrowed check
 ├─⇄ check-skill/scripts/make_review.py and review_server.js
 │     the keys of entries.json that Step 4 gives, the line reference {{<file>:N}}, the choices
 │     apply, skip, ? and the option letters, the file names entries.json, review.html and
 │     review-status.json, port 8792, and the exit status of each command; the builder writes
 │     data-key and data-choices on each card and the server reads them, so one changes with the other
 │     and a text of entries.json is a list where its lines start with "- ", two more spaces for a point under another
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the headings check 1 compares against, and the shared terms of criterion 1.17,
 │     read from the templates at run time, so a heading or a shared term added there needs no change here
 ├─▶ common/rules/skill-writing.md: what criteria 1.4, 1.7, 1.10 to 1.14, 1.18, 4.7, 5.6 and 5.10 hold a skill to
 ├─▶ common/references/DFD.md: the shapes and the lines check 6 holds a Dataflow to
 ├─▶ common/references/data-types.md: the types of data and the defects check 6 holds a Dataflow to
 ├─▶ common/scripts/depends_on.py: the header quote format, and the statuses criterion 1.13 reads
 ├─▶ common/rules/run-data-rules.md: the Run Number, the run record and the Working Dir that holds facts.yaml and review.html,
 │     and what criteria 1.15, 5.7 and 5.8 hold a skill to
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

check-skill/README.md
 ├─⇄ check-skill/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

check-skill/scripts/scan_skill.py
 ├─⇄ check-skill/scripts/lint_skill.py: loads scan_skill.py as a module, so a change to its functions runs test_lint_skill.py again
 └─▶ common/scripts/depends_on.py: read_lines, entries, citations, resolve, fingerprint, load_config, lookup and PLACEHOLDER_RE,
       loaded as a module, so a change to them changes the statuses criterion 1.13 reads and the links criterion 1.16 resolves

the skill that writes what this one checks
 └─ common/skills/gen-skill: writes from the same two templates, so a criterion of check 1
    and what gen-skill writes change together

outputs already written
 └─ dashboard/skills.md: a cell keeps the verdict of the criteria it was checked by,
    until a run re-applies the check, and a narrowed check only adds a note to a full result;
    a new check is a new column in update_dashboard.py
```

改動之後，做適用於它的檢查：

- `run_skill_checks.py check-skill`：它沒有 `[FAIL]` 行，而且你讀過每一個 `[WARN]`。
- `test_scan_skill.py`、`test_lint_skill.py` 與 `test_update_dashboard.py`：每個 case 都通過。
- 對 asd-ste、gen-skill 與 check-skill 執行 `scan_skill.py`，workspace 沒有 `config.yaml` 時加上 `--config`：每一個都有 README.md、沒有缺少的標題、Step Purposes 與 Files Each Step Uses 都沒有漏掉 step，而且 header quote 的每一項都是 UNCHANGED。
- `/check-skill check-skill`：每一項檢查都沒有問題，或你對每一個結果都做出決定。

# Tracked Dependencies

為了讓 SKILL.md 保持精簡，這份 README.md 列出 SKILL.md 在 skill 之外所依賴的檔案。

```
check-skill/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/references/data-types.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/scripts/depends_on.py
  ─▶ common/skills/chinese/SKILL.md
```

`depends_on.py check` 顯示某個檔案為 CHANGED 時，讓 SKILL.md 與這份 README.md 跟那個改動一致。
然後以 `depends_on.py record` 重新記錄那個檔案。
