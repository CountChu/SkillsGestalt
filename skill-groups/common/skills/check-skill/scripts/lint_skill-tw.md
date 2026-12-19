# Skill Lint Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-28`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：agent、body、comment、commit、description、docstring、gate、history、LLM、mapping、package、parser、rule doc、rule script、scratchpad、test script、tree、twin、step saver。

這些規則說明 `lint_skill.py` 怎麼檢查一個 skill 的檔。
`lint_skill.py` 是這些規則的 rule script，本檔是它的 rule doc。
只在改規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `test_lint_skill.py`：它照本檔的例子檢查 script。

`scan_skill.py` 收集一個 skill 的事實，由 check-skill skill 的 agent 讀。
`lint_skill.py` 使用 `scan_skill.py` 的函式，只對程式能檢查的規則給出結果。
它不寫檔，也不需要 Run Number：

```
python lint_skill.py imp-app check-md-deps
python lint_skill.py --all
```

`--all` 檢查 `config.yaml` 的 `skillGroups` 每個 skill group 的每個 skill，但不檢查 skill group `external`。
`external` 的 skill 來自 agency 之外，不照這些規則寫。
你給出這種 skill 的名稱時，script 會檢查它。

每條規則寫出編號、規則、原因、例外、結果與例子。
對每個 skill，每條規則給一行 `[PASS]`，或對每個問題給一則訊息。
最後一行是 verdict。
WARN 不改 exit status，FAIL 讓它成為 1。

## 1. The Skill Is in a Skill Group

- **規則**：你給的每個名稱是一個 skill 的名稱，或一個 skill 的目錄路徑。
  那個 skill 在 `skillGroups` 的一個 skill group 裡。
- **原因**：script 讀那個 skill 的 `SKILL.md`。
- **例外**：無。
- **結果**：FAIL。
- **對**：`python lint_skill.py imp-app`。
- **錯**：`python lint_skill.py imp-hom`。
- **訊息**：`[FAIL] rule 1: imp-hom - no skill group of skillGroups has this skill: give the name of a skill, or the path of its directory`。

## 2. CONFIGURATION Declares One Working Dir or None

- **規則**：`SKILL.md` 的 CONFIGURATION 宣告一個 Working Dir，或不宣告：Temp Dir 或 Checkpoint Dir。
- **原因**：`run-data-rules.md` 要 skill 把一次 run 的資料放在一個目錄。
  沒有 run 資料的 skill 沒有 Working Dir。
- **例外**：無。
- **結果**：第一個之後的每個 Working Dir 都 FAIL。
- **對**：`- **Working Dir** — the Checkpoint Dir, ...`。
- **錯**：CONFIGURATION 宣告了一個 Temp Dir 與一個 Checkpoint Dir。
- **訊息**：`[FAIL] rule 2: skill-groups/common/skills/demo/SKILL.md:40 - CONFIGURATION declares 2 Working Dirs: keep one, and name the other directory a different term`。

## 3. A Script Does Not Use the System Temporary Directory

- **規則**：skill 的 script 不用 `gettempdir`、`os.tmpdir()` 或 `/tmp`。
  它不用沒有 `dir=` 的 `mkdtemp`、`mkstemp`、`TemporaryDirectory` 或 `NamedTemporaryFile`。
- **原因**：`run-data-rules.md` 要 script 寫進 run 的 Working Dir，或 workspace 的 `temp/`。
  使用者找不到系統暫存目錄裡的檔，那個檔也可能一直留著。
- **例外**：
  - test script，也就是 `test_*.py` 或 `test_*.js`，可以用系統暫存目錄。
  - 一個函式可以在 workspace 之外做一個隔離的目錄，只要它在 `finally` block 裡刪掉那個目錄。
    例如某個函式在那裡執行一支 script，因為那支 script 不可以找到 workspace。
  - script 不檢查 comment 或 docstring 裡的行。
- **結果**：FAIL。
- **對**：`tempfile.mkdtemp(prefix='check-', dir=root / 'temp')`。
- **錯**：`tempfile.mkdtemp(prefix='check-')`。
- **訊息**：`[FAIL] rule 3: skill-groups/common/skills/demo/scripts/run.py:12 - a directory in the system temporary directory: write into the Working Dir of the run, or into temp/<script>-<name>/ of the workspace`。

## 4. A Script Does Not Find the Workspace Root from Its Own File

- **規則**：script 不從 `__file__` 或 `__dirname` 往上找 workspace 的 `config.yaml`。
- **原因**：一個 workspace 可以從別的 workspace 讀 skill group。
  這時 script 上面的 `config.yaml` 是別的 workspace 的檔。
  script 從目前的目錄往上找有 `skillGroups` 的 `config.yaml`。
- **例外**：script 可以用 `__file__` 找它自己的 skill 或 skill group 的檔。
  script 不檢查 test script，因為它裡面有例子。
- **結果**：FAIL。
- **對**：`for d in [Path.cwd(), *Path.cwd().parents]:`。
- **錯**：`for d in Path(__file__).resolve().parents:`。
- **訊息**：`[FAIL] rule 4: skill-groups/common/skills/demo/scripts/run.py:20 - the script finds the workspace root from its own file: go up from the current directory to the config.yaml that has skillGroups`。

## 5. A Script Removes Its Temporary Directory

- **規則**：用 `dir=` 做暫存目錄的 script，也會刪掉它。
  那個檔有 `finally` block、`atexit.register`，或 `with TemporaryDirectory(...)`。
- **原因**：`run-data-rules.md` 要不在 run 裡的 script，在結束前刪掉它在 `temp/` 的目錄。
- **例外**：script 不檢查 test script。
- **結果**：FAIL。
- **對**：`path = mkdtemp(dir=temp)`，並在 `finally` block 裡 `shutil.rmtree(path)`。
- **錯**：`path = mkdtemp(dir=temp)`，沒有 `finally` block。
- **訊息**：`[FAIL] rule 5: skill-groups/common/skills/demo/scripts/run.py:30 - the script makes a temporary directory and does not remove it: remove it in a finally block, or with atexit.register`。

## 6. SKILL.md Has No Literal Report Path

- **規則**：`SKILL.md` 的 body 不把 `report/` 或 `report\` 寫成路徑。
  它寫 `{reportDir}`，由 Step 0 解析。
- **原因**：`run-data-rules.md` 要 skill 把 MD report 放在 `config.yaml` 的 `reportDir`。
- **例外**：script 不檢查 code block 裡的行。
- **結果**：FAIL。
- **對**：`{reportDir}/demo/{yymmdd}.{N}.md`。
- **錯**：`report/demo/{yymmdd}.{N}.md`。
- **訊息**：`[FAIL] rule 6: skill-groups/common/skills/demo/SKILL.md:50 - a literal report path report/demo: write {reportDir}, which "Step 0" resolves`。

## 7. SKILL.md Does Not Use a Scratchpad

- **規則**：`SKILL.md` 的 body 不寫 scratchpad 這個字。
- **原因**：`run-data-rules.md` 要 skill 把 run 的資料放在它的 Working Dir。
  scratchpad 是一個 agent 自己的目錄。
  別的 session、別的 agent 與 script 都找不到它。
- **例外**：script 不檢查 code block 裡的行。
- **結果**：FAIL。
- **對**：`Write the draft into the Working Dir.`
- **錯**：`Write the draft into your scratchpad.`
- **訊息**：`[FAIL] rule 7: skill-groups/common/skills/demo/SKILL.md:60 - the scratchpad of an agent: write into the Working Dir of the run`。

## 8. The Skill Has a README.md and Its Twin

- **規則**：skill 有 `README.md`。
  它有 `SKILL-tw.md` 時，也有 `README-tw.md`。
  `SKILL.md` 沒有連到 `README.md` 的連結。
- **原因**：`skill-writing.md` 要每個 skill 有一份照 `README-tmp.md` 寫的 README.md。
  一次 run 不可以讀 `README.md`。
- **例外**：無。
- **結果**：FAIL。
- **對**：skill 的目錄裡有 `SKILL.md`、`SKILL-tw.md`、`README.md` 與 `README-tw.md`。
- **錯**：skill 有 `SKILL-tw.md`，沒有 `README-tw.md`。
- **訊息**：`[FAIL] rule 8: skill-groups/common/skills/demo - SKILL-tw.md has no README-tw.md beside it: write the twin of README.md through the chinese skill`。

## 9. A Step Does Not Use a Subsequent Step

- **規則**：一個 step 不提到後面的 step。
- **原因**：`skill-writing.md` 要每個 step 自己完整。
  用到後面 step 的輸出的 step 沒辦法執行。
- **例外**：step 可以為了說明流程而提到後面的 step，例如「Step 3 讀這個檔」。
  script 不檢查另一個 skill 或文件的 step：緊接在粗體名稱或 code span 之後的 Step N，例如 `` `SKILL-tmp.md` Step 2 ``；放在引號之間的 Step N，例如 `"Step 5" of **c4/SKILL.md**`；以及這個 skill 沒有那個編號的 Step N。
- **結果**：WARN，因為 script 不知道為什麼提到它。
- **對**：`Step 2` 讀 `Step 1` 的輸出。
- **錯**：`Step 1` 讀 `Step 2` 的輸出。
- **訊息**：`[WARN] rule 9: skill-groups/common/skills/demo/SKILL.md:70 - Step 1 names "Step 2", a later step: when it uses an output of that step, move the work; when it only tells the flow, keep it; a step of a different skill or document goes between quotation marks, as "Step 5"`。

## 10. A Script Does Not Use an LLM

- **規則**：skill 的 script 不 import LLM 的 package，例如 `anthropic` 或 `openai`。
- **原因**：`skill-writing.md` 要 agent 做需要 LLM 的工作。
  script 每次都給出同樣的結果。
- **例外**：script 不檢查 comment 或 docstring 裡的行。
- **結果**：FAIL。
- **對**：`import yaml`。
- **錯**：`import anthropic`。
- **訊息**：`[FAIL] rule 10: skill-groups/common/skills/demo/scripts/run.py:3 - the script imports anthropic: a program of a skill does not call an LLM; give that work to a step of the agent`。

## 11. SKILL.md Does Not Name a Tool of One Agent

- **規則**：`SKILL.md` 的 body 不提到只有一個 agent 才有的 tool，例如 `AskUserQuestion` 或 `vscode_askQuestions`。
- **原因**：`skill-writing.md` 要 step 寫出要做的事，因為不同的 agent 會做同一個 skill。
- **例外**：script 不檢查 code block 裡的行。
- **結果**：FAIL。
- **對**：`Ask the user which file to use.`
- **錯**：`Use AskUserQuestion to ask which file to use.`
- **訊息**：`[FAIL] rule 11: skill-groups/common/skills/demo/SKILL.md:80 - AskUserQuestion is a tool of one agent: write the action, for example "ask the user"`。

## 12. A Step That Commits Asks the User First

- **規則**：一個 step 有 `` `git commit `` 時，同一個 step 在 commit 上面有一個 gate。
  gate 是一行 `- Ask the user whether to commit ...` 與一行 `- On a yes`。
- **原因**：沒有使用者同意的 commit，可能把使用者的工作放進 history。
- **例外**：有 never 或 do not 的行，例如「Never `git commit -a`」，不是 commit。
- **結果**：FAIL。
- **對**：`- Ask the user whether to commit the draft, ...`，然後 `- On a yes:`，然後 `` `git commit -m "<subject>" -- <draft>` ``。
- **錯**：step 有 `` `git commit -m "<subject>"` ``，沒有 gate。
- **訊息**：`[FAIL] rule 12: skill-groups/common/skills/demo/SKILL.md:90 - Step 4 commits with no gate before it: add "- Ask the user whether to commit, ..." and "- On a yes:" above the commit, and "- On a no, commit nothing."`。

## 13. README.md Gives Each File That a Step Writes

- **規則**：step 的一行可以用 `- Save` 或 `- Write` 開頭，並在反引號裡給一個檔。
  這時 `README.md` 的 Files Each Step Uses tree 在同一個 step 給出那個檔。
- **原因**：`skill-writing.md` 要 README.md 寫出每個 step 讀與寫的檔。
  script 只在以 Save 或 Write 開頭的行找檔。
- **例外**：script 不檢查沒有 Files Each Step Uses tree 的 skill。
  script 比較名稱之前，先從名稱拿掉每個 `{` 與 `}`。
  因此，step 裡的 `reverse-{K}-x.txt` 與 tree 裡的 `reverse-K-x.txt` 是同一個檔。
- **結果**：WARN，因為一個檔在 tree 裡可能用別的名稱。
- **對**：Step 0 有 `` - Save `step_0.yaml` ``，Step 0 的 tree 有 `writes  the step file: step_0.yaml`。
- **錯**：Step 0 有 `` - Save `step_0.yaml` ``，Step 0 的 tree 沒有它。
- **訊息**：`[WARN] rule 13: skill-groups/common/skills/demo/SKILL.md:100 - Step 0 writes step_0.yaml, and the Files Each Step Uses of README.md does not give it for that step: add it to the tree, or correct the step`。

## 14. MUST FOLLOW Does Not Restate save_step.md

- **規則**：`# MUST FOLLOW` 指名 `save_step.md` 或 `run-data-rules.md` 時，這條規則適用。
  這時 `# MUST FOLLOW` 沒有一行寫 `` `result: stopped` ``、`` `stopped_at` ``、`` `result: completed` ``、`` `prompts` ``、`` `time.begin` ``、`` `time.end` ``、`` `time.taken` `` 或系統時鐘。
  `time.` 的欄位是 2026-11-28 之前的格式，抄它就是抄一條 `save_step.md` 沒有的規則。
- **原因**：`save_step.md` 寫了這些規則，step saver 寫出它們。
  每個 skill 一份複本，每次 run 都要花 token，`save_step.md` 改了它也不會跟著改。
- **例外**：step 可以寫這些字，因為 step 說的是那個 step 做的事。
  script 不檢查 code block 裡的行。
- **結果**：FAIL。
- **對**：`- The **step saver** gets the Run Number and writes the run record, as [save_step.md](...) tells.`，沒有別的行寫這些規則。
- **錯**：step saver 那一行之後有 `- A run that stops before Step 2 ends writes `` `result: stopped` `` and `` `stopped_at` ``.`
- **訊息**：`[FAIL] rule 14: skill-groups/common/skills/demo/SKILL.md:30 - MUST FOLLOW restates save_step.md (`stopped_at`): remove it, because the line of the step saver gives it`。


## 15. Each Skill Runs the Step Saver

- **規則**：`SKILL.md` 的 `# Workflow` 有一行指名 step saver，寫成 `save_step.py` 或 **step saver**。
- **原因**：每個 skill 都寫 run record。
  照 `save_step.md`，step saver 取得 Run Number、寫出 step file 並更新 run record。
  不用 script 寫 run record 的 agent 可能寫錯編號、欄位或時間。
  `# CONFIGURATION` 或 `# MUST FOLLOW` 的一行不會執行 step saver。
  因此，規則不算那一行。
- **例外**：沒有 `# Workflow` 一節的 `SKILL.md`。
  缺少的一節由 check-skill 判斷。
- **結果**：FAIL。
- **對**：Step 0 有 `` - Get the Run Number and write the run record with the **step saver**: `{python} {skillGroups.common}/scripts/save_step.py --skill demo --new-run ...` ``。
- **錯**：Step 0 有 `- Get the Run Number, and write the run record of the run.`，而沒有任何一行指名 `save_step.py`。
- **訊息**：`[FAIL] rule 15: skill-groups/common/skills/demo/SKILL.md - no step of the Workflow runs the step saver, save_step.py: get the Run Number with it in "Step 0", and update the run record with it in each step`。

## 16. A Script Writes a Text File with LF

- **規則**：skill 的 Python script 寫文字檔時給 `newline='\n'`。
  這條規則檢查 `write_text()`，以及模式是 `w`、`a` 或 `x`、沒有 `b` 的 `open()`。
- **原因**：沒有 `newline=` 時，Python 寫出這台電腦的換行。
  因此，script 在 Windows 上寫出 CRLF，在 Mac 上寫出 LF。
  `skill-writing.md` 要每個 script 都寫 LF。
- **例外**：
  - test script，也就是 `test_*.py`，可以不給 `newline=`。
  - 對 `self` 的呼叫，例如 `self.write_text()`，是 script 自己的方法，規則不檢查它。
  - script 以 Python 的 `ast` 模組讀程式碼。
    因此，comment、docstring 與寫成兩行的呼叫，結果都正確。
- **結果**：WARN。
- **對**：`path.write_text(text, encoding='utf-8', newline='\n')`。
- **錯**：`path.write_text(text, encoding='utf-8')`。
- **訊息**：`[WARN] rule 16: skill-groups/common/skills/demo/scripts/run.py:20 - the script writes a text file with no newline=: give newline='\n', or Windows writes CRLF`。

## 17. The Frontmatter of SKILL.md Is YAML

- **規則**：`SKILL.md` 的 frontmatter 是 YAML mapping，例如 `name:` 與 `description:`。
  含有 `: ` 或 ` #` 的值放在引號之間。
  以引號開頭的值也以引號結尾。
- **原因**：agent 以 YAML parser 讀 frontmatter 來找到 skill。
  parser 讀不了 frontmatter 時，agent 找不到 skill，或拿到不同的 description。
  例如，build-bundle 的 description 曾有 `workspace: It makes`，而沒有任何檢查找到它。
- **例外**：沒有 frontmatter 的 `SKILL.md`。
  缺少的 frontmatter 由 check-skill 判斷。
- **結果**：FAIL，附上行號與 parser 的訊息。
  frontmatter 結尾沒有 `---` 時，行號是 1。
- **對**：`description: "It reads the workspace: It makes a bundle."`。
- **錯**：`description: It reads the workspace: It makes a bundle.`。
- **訊息**：`[FAIL] rule 17: skill-groups/common/skills/demo/SKILL.md:3 - the frontmatter is not YAML (mapping values are not allowed here): put a value that has ": " or " #" between quotation marks, and close each quotation mark`。

## 18. Two Adjacent Lines Are Not the Same

- **規則**：在 `SKILL.md` 與 `README.md` 裡，有文字的一行與它上面的一行不相同。
- **原因**：相鄰的兩行相同，通常是編輯的錯誤。
  agent 可能把這一行的指示做兩次。
- **例外**：script 不檢查行尾的空白。
  它不檢查這些行：
  - code block 裡的行。
  - 表格的分隔列，例如 `| --- | --- |`。
  - 分隔線：`---`、`***` 或 `___`。
  - 沒有文字的引用行，例如 `>`。
  - 沒有文字的行。
- **結果**：WARN，因為兩行可能因某個原因而相同。
- **對**：`- Read the prompt.`，接著 `- Read the output of Step 0.`。
- **錯**：`- Read the prompt.`，接著 `- Read the prompt.`。
- **訊息**：`[WARN] rule 18: skill-groups/common/skills/demo/SKILL.md:16 and 17 - the two adjacent lines are the same: remove one of them, or correct one`。
