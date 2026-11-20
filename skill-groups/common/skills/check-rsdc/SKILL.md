---
name: check-rsdc
description: Examines an RSDC - the design document of an app or of a system of skills - against RSDC-Standard.md and its RSDC template. The shared RSDC Checker does the checks that a program can do - the shape of the template, the read/write table, the C4 model and its diagrams, the forward references that have a number, the names of the code in chapter 1, the goals table and the 繁體中文 twin. Then the agent reads the RSDC to do the checks that a program cannot do - the result of each rule, the scope of chapters 1 and 2, the forward references without a number, and the rule that keeps each goal. When the header quote gives no template, the user selects one. The skill shows its report in the chat and on a review page that a local review server gives, where the user selects the entries to apply. It writes its working data in its Working Dir, and a run record. It changes an RSDC and its twin only for the selected entries, and then runs the RSDC Checker again. The chinese skill can add a term to the keep-English list.
---

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-14`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-15`  `d7c1ecdbb1c5`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: absolute, analysis, app, author, background, backslash, block quote, boundary, browser, call, canonical skill invocation, card, chapter, chat, checked RSDC, checker, chinese, choice, citation, click, column, comma, command, comment, consequence, content, cost, decision entry, defect, definition, design document, diagram, direct fix, directory, document, efficiency, element, entries file, file, finding, flag, format, forward reference, forward slash, goal, header quote, heading, inline code, inline-code span, issue, JSON, keep-English list, key, label, language, letter, line, line reference, link, link target, list, load, macOS, map, model, natural language, Node.js, note, option, page, panel, parity, parse, path, pending, port, PowerShell, probe, quote, recommendation, relationship, requirement, review builder, review page, review server, root, RSDC Standard, scope, script, second, section, selector, sentence, separator, server, session, severity, shared, shell, skill, specification, status, status file, tab, table, target, template, term, text, title, twin, user, verdict, version, word, workflow, working data, workspace

# TERMINOLOGY

Each skill uses these terms with the same definition.

- **Run Number** — the number of one run, `{yymmdd}.{N}`.
  `{N}` is the sequence number of the run of this skill on that date, and it starts at 1.
- **Working Dir** — the directory for one run, which holds all the working data of the run: its data files and its temporary files.
  In this skill, it is the Checkpoint Dir, and **CONFIGURATION** gives it.
  The skill does not remove it.
- **Checkpoint Dir** — a Working Dir in `checkpoints\` at the root of the workspace.
- **Run record** — the file that records the time and the model of each step of one run.
  The analysis of the efficiency of a skill uses it.

# DEDICATED TERMINOLOGY

The terms that only this skill uses.

- **RSDC** — a design document in four chapters, Requirements, Specification, Design and Coding, which obeys the **RSDC Standard**.
  It is the `X-RSDC.md` of an app or of a system of skills.
- **checked RSDC** — an **RSDC** that this run examines.
- **twin** — the `X-RSDC-tw.md` adjacent to a **checked RSDC**: its 繁體中文 version, line by line.
  It is possible that a **checked RSDC** has no twin.
- **RSDC Standard** — `RSDC-Standard.md`: the responsibilities of the four chapters, and the rules that each RSDC obeys.
  **It owns the rules.**
  This skill only applies them.
  Thus, a new rule or a changed rule is a change to that file, and not to a step.
- **RSDC template** — the template that a person used to write an RSDC: the **app template**, or the **skill template**.
  It owns the shape.
  The shape is:
  - the title.
  - the headings of the chapters and of the sections, and their sequence.
  - the sections that are not necessary in the RSDC of a system.
- **app template** — `RSDC-App-tmp.md`, of the `gen-rsdc-app` skill, for the RSDC of an app.
- **skill template** — `RSDC-Skill-System-tmp.md`, of the `gen-rsdc-skill` skill, for the RSDC of a system of skills.
- **RSDC Checker** — the shared `check_rsdc.py`: the checks of an RSDC that a program can do.
- **checker output** — the text that one run of the **RSDC Checker** shows, which the run keeps in the **Working Dir**.
- **check** — one of the seven tests of this skill:
  `1` `Template shape and tables`, `2` `Forward references`, `3` `Requirements boundary`, `4` `Rule consequences`, `5` `Specification scope`, `6` `Goals and rules`, `7` `Twin parity`.
  Each run applies all seven.
- **finding** — one defect in a file and a line, with the text of that line.
  A defect that you cannot find on a line is not a finding, and the report does not show it.
- **issue** — a finding that does not obey a rule of the **RSDC Standard**, the shape of the **RSDC template**, or the definition of **twin**.
- **recommendation** — a finding that obeys the rules, but makes the RSDC less easy to read or to keep correct.
  The author can select not to apply it.
- **verdict** — the result of one check for one **checked RSDC**: ✅ no finding, ⚠️ only recommendations, ❌ one or more issues, ➖ not applicable.
- **entry** — one part of the report with a number, `<check>.<n>`, which has one **finding** and the change that corrects it.
  It is a **direct fix** or a **decision entry**.
  The user selects entries on the **review page**, or with their numbers in the chat.
  A number identifies an entry only in the report that shows it.
- **direct fix** — an entry that has one clear change: its Problem, then its Fix.
- **decision entry** — an entry about which the user must make a decision: its Original lines, then its Problem, then its **options**.
- **option** — one alternative with a letter that corrects a decision entry, `(a)`, `(b)` and the subsequent letters, which the user gives with its entry (`4.2(a)`).
- **checker defect** — an incorrect result of the **RSDC Checker**, or a defect that it cannot find.
  It is not a defect of the **checked RSDC**.
  It is not an entry, and no count includes it.
- **entries file** — `entries.json` in the **Working Dir**: the report of Step 4 as data, from which the **review builder** makes the **review page**.
- **line reference** — how the **entries file** gives a line: `{{en:N}}` for line N of the **checked RSDC**, and `{{tw:N}}` for line N of its **twin**.
  `N-M` is a range of lines, and `N,M` is two or more lines.
- **review page** — `review.html` in the **Working Dir**: one card for each entry, and the **checked RSDC** and its **twin** side by side.
  A click on a line reference shows that line in the two files.
  There is one tab for each **checked RSDC**.
- **choice** — the selection that the user sets on the card of an entry.
  It is `apply` for a direct fix, the letter of an **option** for a decision entry, `skip`, or `?`.
  `?` is a question of the user about the entry.
  An entry without a choice is pending.
- **comment** — the text that the user can write on the card of an entry.
  Step 5 reads it before it applies the entry.
- **status file** — `review-status.json` in the **Working Dir**: the choice and the **comment** of each entry that has one.
- **review builder** — this skill's `make_review.py`.
  `build` makes the **review page** from the **entries file**, and `selections` shows the choices of the **status file**.
- **review server** — this skill's `review_server.js`: it gives each **review page** of the workspace at `http://127.0.0.1:8791/`, and writes the **status file**.
  It needs Node.js, and it continues to run after the run ends.

# CONFIGURATION

The values that this skill uses in a run.

The inputs and tools, which the run reads or runs:

- **Workspace configuration** — the [config.yaml](config.yaml) at the root of the workspace.
- **RSDC Checker** — `{skillGroups.common}\scripts\check_rsdc.py`.
- **RSDC Standard** — `{skillGroups.common}\references\RSDC-Standard.md`.
- **app template** — `{skillGroups.common}\skills\gen-rsdc-app\assets\RSDC-App-tmp.md`, and its twin `RSDC-App-tmp-tw.md` adjacent to it.
- **skill template** — `{skillGroups.common}\skills\gen-rsdc-skill\assets\RSDC-Skill-System-tmp.md`, and its twin `RSDC-Skill-System-tmp-tw.md` adjacent to it.
- **keep-English list** — `{skillGroups.common}\references\tw-keep-english.md`, which the **RSDC Checker** reads for a **twin**.
- **chinese skill** — `{skillGroups.common}\skills\chinese\SKILL.md`, which Step 5 runs to change a **twin**.
- **review builder** — `{skillGroups.common}\skills\check-rsdc\scripts\make_review.py`.
- **review server** — `{skillGroups.common}\skills\check-rsdc\scripts\review_server.js`, on port 8791.
- **Run data rules** — `{skillGroups.common}\rules\run-data-rules.md`.

The working data of a run, which no person and no skill reads after the run:

- **Working Dir** — the Checkpoint Dir, `checkpoints\check-rsdc\{yymmdd}.{N}\`.
  It holds the **checker output** of each **checked RSDC** and of its **twin**, the **entries file**, the **review page** and the **status file**.
  The **status file** must stay until Step 5, which can start in a different session from Step 4.

The last outputs, which a person, a different skill or a subsequent analysis reads:

- **Run record** — `database\skill-runs\check-rsdc\{yymmdd}.{N}.yaml`.
- **checked RSDC** and its **twin** — each `X-RSDC.md` that the prompt gives, and the `X-RSDC-tw.md` adjacent to it.

# MUST FOLLOW

- Run the workflow one step at a time, and show the number of each step.
- **This skill has no `run step N` selector, and each run is a full run.**
  The **RSDC Checker** runs in seconds, and the decisions of Step 3 depend on the full document.
  Thus, it is not necessary to start a run again from a step.
  Do not add a step selector to this skill.
  Step 5 is also not a step selector: it runs only when the user selects entries of the report.
- **Only do the checks until the user selects entries.**
  Steps 0-4 do not change a **checked RSDC** or its **twin**.
  Do not change the text, the name, the format or a space.
  Step 5 changes them only for the **entries** that the user selected, on the **review page** or with their numbers.
  The user also selects each **direct fix**.
- **This skill makes no MD report and no step files.**
  It shows its report in the chat and on the **review page**.
  It writes the **checker output**, the **entries file** and the **review page** in the **Working Dir**, and the **Run record**.
  In Step 5, it also writes the **checked RSDC** and its **twin**.
- Obey [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) for the Run Number, the run record and the Working Dir of a run.
  If a run stops before the end of Step 4, it writes `result: stopped` and `stopped_at` in its run record.
- **Each file in the Working Dir has one writer step only.**
  Step 2 and Step 5 each write their own **checker output**.
  Step 4 writes the **entries file** and, with the **review builder**, the **review page**.
  No step writes the **status file**: only the **review server** writes it.
  Step 5 writes a new file for each run of the **RSDC Checker** that it does, `checker-<n>-after.txt` and `checker-<n>-tw-after.txt`.
  Thus, the output that the report gives stays as the report read it.
- If more than one step writes into a data file, the first step erases the data of the other steps when it runs again.
  For example, a `run step 1` writes the full file again.
  This erases the results of all the subsequent steps, and no message tells you.
- **Make each decision only from the text of the RSDC and of the RSDC Standard.**
  Do not read the code of the system that the RSDC is about.
  This skill compares the document with the **RSDC Standard**, and not the document with the code: `gen-rsdc-app` and `gen-rsdc-skill` compare it with the code.
- **Before the skill stops, show the path of the run record.**
  Show only the path, and do not show its contents.
  Write it as a Markdown link that opens with a click.
  Its link target starts at the workspace, and uses the forward slash as the separator: `[{yymmdd}.{N}.yaml](database/skill-runs/check-rsdc/{yymmdd}.{N}.yaml)`.
  Do this for each run, and also for a run that stops before its end.
  If the run stops before it writes the run record, show no path, and tell the user where it stopped.
- **Each file and line that the report gives must be a link that opens with a click.**
  Usually, a **checked RSDC** is not in this workspace, thus only an absolute link target can find it.
  - Format: `[<file>:<n>](<absolute-path>:<n>)`, with the forward slash in the path.
    A backslash makes the link incorrect.
    Put the target in `<…>` when the path has a space.
  - Do this for each Problem and Original line, and for each line that the text of the report gives.
  - In the **entries file**, give each line as a **line reference**, and not as a link.

# Prompt Examples


## Prompt 1

```
/check-rsdc
D:/Projects/InvestForge/InvFinSight/docs/InvFinSight-RSDC.md
```

## Prompt 2

```
/check-rsdc
D:/Projects/Audio/docs/Audio-RSDC.md, D:/Projects/Crawl/docs/Crawl-RSDC.md
```

## Prompt 3

```
Check that InvFinSight-RSDC.md obeys the RSDC standard, and find each forward reference in it.
```


# Workflow

## Step 0 - Warmup

- Find `{python}`, the Python of the `.venv` at the root of the workspace.
  It is `.venv/bin/python` on macOS and Linux, and `.venv\Scripts\python.exe` on Windows.
  Run each script of the subsequent steps with `{python}`: the **RSDC Checker** loads the shared `depends_on.py`, and `depends_on.py` needs `PyYAML`.
  Each command runs in a new shell, and a new shell does not use the `.venv` that a different command started.
  If the workspace has no `.venv`, stop.
  Tell the user to make it, as step 3 of forge-setup.md in the `common` skill group tells.

- Read [config.yaml](config.yaml), the configuration file at the root of the workspace, and find this value:
  - **`skillGroups`**: the map from the name of a group to the root of its skills.
    The directory of this skill is `{skillGroups.common}\skills\check-rsdc\`.
  - Replace each `{skillGroups.common}` in this `SKILL.md` with the value that you found.
    Do this also in the commands and in each link target.
  - If `config.yaml` is missing, or if a necessary key is not in it, stop, and tell the user to supply it.

- This skill calls no Azure DevOps API, and does not need `ADO_PAT`: it reads only local files.

- Before you run the workflow, make sure that the files that follow are there.
  If one is missing, stop, and give its name.
  - `{skillGroups.common}\scripts\check_rsdc.py`
  - `{skillGroups.common}\references\RSDC-Standard.md`
  - `{skillGroups.common}\skills\gen-rsdc-app\assets\RSDC-App-tmp.md`
  - `{skillGroups.common}\skills\gen-rsdc-skill\assets\RSDC-Skill-System-tmp.md`
  - `{skillGroups.common}\skills\check-rsdc\scripts\make_review.py`
  - `{skillGroups.common}\skills\check-rsdc\scripts\review_server.js`

- The prompt agrees with one of the examples in **Prompt Examples**.
  Parse it, and find this item:
  - **RSDC paths** (necessary): one or more paths of an `X-RSDC.md`, with commas or spaces between them.
    Each path is absolute, or starts at the root of the workspace.
    A prompt in natural language can give only a file name.
    Then, tell the user to give the full path.
    Give each path the number `<n>` in the sequence of the prompt, from 1.

- For each path, make sure that the file is there, and that its name ends with `-RSDC.md`.
  Also make sure that it is not a twin, `-RSDC-tw.md`.
  Show each path that is not correct, and do not check it.
  If no path stays, stop, and tell the user to supply one.
  For each path that stays, record if its **twin** is adjacent to it.

- Save the canonical skill invocation, thus the subsequent steps can refer to it.

- Get the Run Number, as run-data-rules.md tells, and write the run record of the run.
  Create the Working Dir.

- Show the Run Number and a table with the columns **#**, **RSDC** (a link to the file) and **Twin** (yes or no).

- Add this step to the run record.


## Step 1 - Resolve the RSDC Template

- For each **checked RSDC**, read its header quote: the `>` lines below its title.
  - If a line has the link `[[RSDC-App-tmp]]`, its template is the **app template**.
  - If a line has the link `[[RSDC-Skill-System-tmp]]`, its template is the **skill template**.
  - If no line has one of these links, tell the user to select one template for that RSDC.
    The alternatives are `app` (the **app template**) and `skill system` (the **skill template**).
    Do not select a template from the content of the RSDC.
    If the template is incorrect, check 1 shows sections as missing, but the RSDC correctly does not have them.
    Record that the header quote gives no template, because it is a finding of check 1.

- Show a table with the columns **#**, **RSDC**, **Template** and **From** (`header quote` or `user`).

- Add this step to the run record.


## Step 2 - Run the RSDC Checker

- For each **checked RSDC**, run the **RSDC Checker** on only that file.
  Keep all the output, with the exit status, as `checker-<n>.txt` in the Working Dir.
  - `--rsdc`: the path of the **checked RSDC**.
  - `--template`: the path of the **RSDC template** that Step 1 found.
  - `--work-dir`: the Working Dir of this run, where the exports of the C4 model stay in `c4-export/<RSDC name>/`.
  - Example: `{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "<RSDC path>" --template "{skillGroups.common}/skills/gen-rsdc-app/assets/RSDC-App-tmp.md" --work-dir "checkpoints/check-rsdc/{yymmdd}.{N}"`

- For each **checked RSDC** that has a **twin**, run the **RSDC Checker** on the two files.
  Keep its output as `checker-<n>-tw.txt` in the Working Dir.
  - `--tw`: the path of the **twin**.
  - `--tw-template`: the twin of the **RSDC template**, adjacent to it.
  - `--keep`: the path of the **keep-English list**.
  - Example: `{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "<RSDC path>" --tw "<twin path>" --template "<template path>" --tw-template "<template twin path>" --keep "{skillGroups.common}/references/tw-keep-english.md"`

- The **RSDC Checker**:
  1. Reads the shape from the **RSDC template**.
  2. Compares the **checked RSDC** with that shape.
     It finds each section citation that refers to a chapter or a section with a higher number, for example `2.1` or `chapter 3`.
     It finds the chapter and the section of each line from the numbers of the headings, at all levels.
     Thus, it can also read an RSDC that does not use the headings of the template, for example `## 1 Requirements`.
  3. Shows, as a `[WARN]`, each inline-code span, URL path, file name and command-line flag in chapter 1.
  4. Compares the goals table at the end of the Invariants with the goals of chapter 1.
  5. Examines the read/write table of the Dataflow, as the Dataflow of the **RSDC Standard** tells.
     It also finds the two defects that the **RSDC Standard** gives for the table.
     A defect that the Data Read/Write Rules give is a `[WARN]`, and a defect that they do not give is a `[FAIL]`.
  6. Examines the diagrams of the C4 model, as the System Context, the Containers, the Components and the Core Component Responsibilities of the **RSDC Standard** tell.
     The diagram of the System Context, of the Containers and of each part of the Components must be a view that `structurizr export -f mermaid` writes.
     It also compares the RSDC with its C4 model, `c4/workspace.dsl` adjacent to the RSDC:
     - The files of each component, and the views that the RSDC names.
     - Each diagram in the RSDC, with the view that `structurizr export -f mermaid` writes now.
     - The read/write table, with the relationships of the model.
       Each external input and each record of the table must have an element of the model with the same name.
       A component that does all of a stage must have a relationship with each data item that the stage reads or writes.
       A relationship of the model between a component and a data item must agree with a stage that the component does.

     With no model or no `structurizr` command, it gives a `[WARN]` and does not compare.
  7. With `--tw`, compares the **twin** with the **checked RSDC** line by line.
  8. Shows one line, `[PASS]`, `[FAIL]` or `[WARN]`, for each condition, with the lines that caused it.
     Its last line is `verdict: PASS` or `verdict: FAIL`, with the number of lines of each result.
     Its exit status is `0` when no line has the result `[FAIL]`, `1` when a line has this result, and `2` when it cannot run.

- If the exit status is `2`, the command or a file is not correct.
  Then, show the output, and do not examine that RSDC in Step 3.

- Show one line for each **checked RSDC**.
  The line gives the numbers of `[PASS]`, `[FAIL]` and `[WARN]` lines of each **checker output**.
  It also gives a link to each **checker output**.

- Add this step to the run record.


## Step 3 - Apply the Checks

- **No script for this step.**
  The agent must read the text to apply the rule or the test in the last column of the table below.
  Do the instructions below, and do not use a script.

- Read the **RSDC Standard** before you make a decision: the section "Core Writing Principle: One-way Dependency" and the section of each chapter.
  Read the file again, and do not use a version of it that you read before.
  Then read the full **checked RSDC**.

- First, compare each `[FAIL]` and `[WARN]` line of the **checker output** with the RSDC.
  - A line that agrees with the text of the RSDC becomes a **finding** of the check in the table below.
  - A line that does not agree is a **checker defect**.
    For example, if the RSDC Checker cannot find the headings of the chapters, it puts each citation in no section.
    Then its `[PASS]` for each forward reference does not show that the RSDC is correct.
  - If a checker defect stops a check from finding its findings, read the RSDC to do that check.
    Tell this in the report.

- Then apply each check, in the sequence of its number:

  | # | Check | How | The rule |
  |---|-------|-----|------|
  | 1 | Template shape and tables | the **checker output** for the shape, the read/write table and the diagrams of the C4 model, and a header quote that gives no template (Step 1) | the shape of the **RSDC template**, and the System Context, the Dataflow, the Containers, the Components and the Core Component Responsibilities of the **RSDC Standard** |
  | 2 | Forward references | the **checker output** for each citation with a number. For each forward reference without a number, read the RSDC, for example "refer to the section below", "as later sections tell", or a term that a subsequent section gives and this section uses | No Forward Reference |
  | 3 | Requirements boundary | the **checker output** for the inline code, URL paths, file names and flags of chapter 1; read each sentence of chapter 1, and apply the rule in the last column | the first rule of chapter 1 of the **RSDC Standard** |
  | 4 | Rule consequences | read each rule of chapter 2, and apply the rule in the last column | "Every rule says what breaks when it is broken" |
  | 5 | Specification scope | read each sentence of chapter 2, and apply the test in the last column | the test of chapter 2 of the **RSDC Standard** |
  | 6 | Goals and rules | the **checker output** for the goals table; read each goal of chapter 1 and the rules in its row, and apply the rules in the last column | "Each system goal must have a related rule in chapter 2", and the goals table |
  | 7 | Twin parity | the **checker output** of the two files; ➖ when the RSDC has no **twin** | the definition of **twin** |

- **Record each finding for the report**, for each check and each RSDC:
  - its severity, **issue** or **recommendation**.
  - its file and line, and the full line.
  - the cause that the line does not obey the rule.
  - the change that corrects it.
- Record each finding as an entry:
  - A finding that has one clear change becomes a **direct fix**.
    Record the change, with the new text when it is a change of words.
  - A finding that has more than one good correction becomes a **decision entry**.
    For example, to correct a forward reference, you can move the text into the section.
    Or, you can move the section before the other section.
    Record each line that it changes, and each **option**, with the lines that the option changes and its cost.
  - A change to the English RSDC also changes its **twin**: give the twin in the same entry.

- **Also record the results that each check found correct**:
  - the `[PASS]` lines that you accepted.
  - the number of rules that check 4 read, and the number of goals that check 6 read.
  - each check that you did with the RSDC text because of a checker defect.

- Record each **checker defect** in a different part from the findings.
  Give the line of the **checker output** that it caused.

- Add this step to the run record.


## Step 4 - Report the Findings

- **The agent writes the report and the entries file, and no script writes them.**
  The agent must put the results in a sequence that the user can use, and a program cannot do this.
  The **review builder** only examines the **entries file** and makes the **review page** from it.

- **Show the report in the chat.**
  Then write the same report as the **entries file**, and make the **review page** from it.

- **Show the findings of Step 3, and do not make the decisions again.**
  If you see a missing part while you write, that part is missing from a check.
  Record it as a **checker defect**, and not as a new **entry**.

- **Write one section for each checked RSDC**, in the sequence of Step 0.
  Each section starts with one line: the RSDC, its template, and its total **verdict** with its totals.

- **In it, write one sub-section for each check**, in the sequence of its number, with **verdict → notes → entries**:
  - **Verdict** — the **verdict** of the check for this RSDC.
  - **Notes** — one or two sentences without a number, about the parts that the check examined and found correct.
  - **Direct fixes**, then **Needs your decision** — always give the two labels.
    When one is empty, write **None**.

- **Give each entry the number `<check>.<n>`:**
  - `<n>` starts at 1 in each check.
  - Each direct fix comes first, and each decision entry continues the same sequence.
  - When the run examined more than one RSDC, the user gives the RSDC and the number (`#2 4.1`).

- **Start each entry** with `**<check>.<n> <the problem in one line>**`, and then its severity.

- **A direct fix is Problem → Fix:**
  - **Problem** — its file and line as a link, the text in quotes, and the cause that it does not obey the rule.
  - **Fix** — the change, in the RSDC and in its **twin**, with the new text when it is a change of words.

- **A decision entry is Original → Problem → Options:**
  - **Original** — each line that the decision changes, with its file and line as a link, and the full line as a block quote below it.
    Do not cut a line, and do not use `…` to replace its words.
  - **Problem** — the cause that the lines do not obey the rule, or the alternatives that the user must select from.
  - **Options** — `(a)`, `(b)` and the subsequent letters, each with its change, the lines that it changes, and its cost.
    Then **Best option**: the **option** that you select, and in one sentence, the cause that the other options are not as good.

- **Write the report in 繁體中文.**
  When the RSDC has a **twin**, give each line as a line of the **twin**.
  Quote the text of the **twin**.
  The **review page** shows the line of the RSDC adjacent to it.
  Give a change of words as the new text of the **twin** first.
  Then give the new text of the RSDC, after the label 英文檔.

- **Write the Problem, the Fix and the change of each option as a list of short lines.**
  Start each line with `- `.
  Put two more spaces before the `-` of a line that is below a different line.
  The report in the chat uses the same lists.

- **At the end of the report, give only these parts, in this sequence:**
  1. **Root cause** — only when findings of more than one check come from one cause: give the cause and the numbers of its entries.
  2. **Checker defects** — each **checker defect** that Step 3 recorded, with the line of the **checker output** that it caused.
  3. **What to do next** — give the link to the **review page**, and tell the user to set a choice on each card.
     Then the user writes `apply` in the chat.
     Also tell the user that the numbers of the entries in the chat are also correct, for example `2.1, 4.3(a)`.

- **Write the entries file** in the **Working Dir** with the tool that writes a file, after the report.
  It is one JSON object, and its text is the same as the text of the report:
  - `run`: the Run Number.
  - `rsdcs`: one object for each **checked RSDC**, in the sequence of Step 0, with these keys:
    - `n`, `rsdc` and `twin`: its number, and the absolute paths of the RSDC and of its **twin**.
      When the RSDC has no **twin**, `twin` is `null`.
    - `template`, `verdict` and `totals`: its template, its **verdict** and its totals.
    - `checks`: the seven checks, in the sequence of their numbers.
      Each check has `check`, `name`, `verdict`, `notes` and `entries`.
  - Each entry has `id` (`<check>.<n>`), `severity` (`issue` or `recommendation`), `title` and `problem`.
    - A direct fix also has `fix`, and has no `options`: an entry with `options` is a decision entry.
    - A decision entry also has `original`, with one `{"f": "en", "l": N}` or `{"f": "tw", "l": N}` for each line.
      It also has `options`, with one `{"letter", "change", "cost"}` for each **option**.
      It also has `best`, the letter of the best **option**, and `why`, the cause in one sentence.
    - The **review builder** shows the full text of each `original` line from the file, thus do not copy the line.
  - `root_cause` and `checker_defects`: the text of the end of the report, or an empty value.
  - In each text, give each line as a **line reference**: `{{en:N}}` or `{{tw:N}}`.
    `**bold**` and `` `code` `` stay.
    In `problem`, `fix` and the `change` of an option, the lines that start with `- ` make a list.

- Make the **review page** with the **review builder**: `{python} {skillGroups.common}/skills/check-rsdc/scripts/make_review.py build --dir "checkpoints/check-rsdc/{yymmdd}.{N}"`.
  - Exit `0`: it wrote the page, and it shows the number of entries and line references.
  - Exit `1`: the **entries file** does not obey its rules, and the **review builder** shows a `[FAIL]` line for each problem.
    For example, text in `{{` and `}}` that is not a **line reference** is a problem.
    Correct the **entries file**, and not the RSDC, and run the command again until it exits `0`.
  - Exit `2`: the **review builder** cannot read a file.
    Show the error, and give the report in the chat only.

- **Make sure that the review server runs.**
  It gives each **review page** of `checkpoints/check-rsdc` below the root of the workspace in which you start it.
  When `node --version` does not operate, tell the user, and give the path of the review page, and not its link.
  - Find if a review server runs: `node {skillGroups.common}/skills/check-rsdc/scripts/review_server.js --probe`.
  - Exit `0`: a review server runs.
    Make sure that the root that it shows is the `checkpoints/check-rsdc` of this workspace.
    If it is not, tell the user, and give the path of the review page, and not its link.
  - Exit `1`: no program is on port 8791.
    Start a review server in the background, then do the probe again.
    On macOS and Linux, run `nohup node {skillGroups.common}/skills/check-rsdc/scripts/review_server.js > /dev/null 2>&1 &`.
    In PowerShell, run `Start-Process node -ArgumentList '{skillGroups.common}/skills/check-rsdc/scripts/review_server.js' -WindowStyle Hidden`.
  - Exit `2`: a different program uses port 8791.
    Tell the user, and give the path of the review page, and not its link.

- Show the link of the review page, `http://127.0.0.1:8791/{yymmdd}.{N}/`, as a Markdown link, or its path when no review server runs.
  When the agent has a browser panel, also open the link there.

- Add this step to the run record, and write `result: completed`.

- Show the path of the run record, as a Markdown link.


## Step 5 - Apply the Selected Entries

- Do this step only when the user writes `apply` after the report, or gives the numbers of entries.
  If the user selects no entry, the run stopped at the end of Step 4.

- **Find the selected entries.**
  - Show the choices of the **status file** with the **review builder**: `{python} {skillGroups.common}/skills/check-rsdc/scripts/make_review.py selections --dir "checkpoints/check-rsdc/{yymmdd}.{N}"`.
    It shows each entry that has a choice or a **comment**, the selection line (for example `2.1, 4.3(a)`), the entries with `?`, and the number of pending entries.
  - When the user gave numbers in the chat, use these numbers, and not the **status file**.
    Show each entry where the numbers and the **status file** are different.
  - Show the entries that you will apply, then apply them.
    Do not wait for the user.
  - For each entry with `?`, tell more about the entry in the chat, and do not apply it.
  - Read the **comment** of each selected entry.
    If a comment gives a different change, tell the user.
    Apply that entry only after the user agrees.

- Change the **checked RSDC** for each selected **entry**, and for the **option** that the user selected.
  Do not change other text.
  If the user selected a decision entry without an option, tell the user to select one option.

- When the **checked RSDC** has a **twin**, run the **chinese** skill on the changed RSDC.
  The chinese skill translates only the lines that changed, and compares the two files.
  Do not change the twin manually.

- Run the **RSDC Checker** again with the commands of Step 2.
  Keep the output as `checker-<n>-after.txt` and `checker-<n>-tw-after.txt` in the Working Dir.
  Show each line that has a different result from the **checker output** of Step 2.
  If an entry did not correct its finding, tell the user.

- Show the entries that you applied, each with the files and the lines that changed.

- Add this step to the run record, and write `result: completed` again.

- Show the path of the run record, as a Markdown link.
