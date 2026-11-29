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

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: black, blue, box, card, checked RSDC, checker, chinese, choice, comment, cylinder, entries file, external input, findings, flag, forward reference, git history, hexagon, keep-English list, line reference, model, notation, one-run data, option, parallelogram, review builder, review page, review server, RSDC, RSDC Standard, run settings, status file, two-headed arrow.

This README.md tells about the parts of the check-rsdc skill, and about the files that its [SKILL.md](SKILL.md) depends on.
Each time a skill runs, it reads all of its SKILL.md.
Thus, the parts that a run does not need are in this README.md.
SKILL.md does not have a link to this README.md, thus no run reads it.

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.
[skill-writing.md](../../rules/skill-writing.md) tells how to write the steps of a skill.

The paths in the diagrams are short: `check-rsdc/` is `skill-groups/common/skills/check-rsdc/`, and `common/` is `skill-groups/common/`.
`<rsdc>` is a checked RSDC, `X-RSDC.md`, and its twin `X-RSDC-tw.md` is adjacent to it.
Usually, `<rsdc>` is not in this workspace.
`checkpoints/` and `database/` are at the root of the workspace.

# Overview

The check-rsdc skill examines an RSDC against RSDC-Standard.md and its RSDC template.
Use it after a person or a skill writes or changes an RSDC.
A program does the checks that it can do, and the agent reads the RSDC for the other checks.
Then the user selects the entries to apply on a review page.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.
The table also gives the task of each step, and the data that it reads and writes:

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | finds each RSDC and starts the run | config.yaml | the run record |
| Step 1 - Resolve the RSDC Template | finds the template of each RSDC from its header quote | the header quote of each RSDC | step_1.yaml |
| Step 2 - Run the RSDC Checker | runs the shared RSDC Checker on each RSDC and its twin | each RSDC and its twin | the checker output |
| Step 3 - Apply the Checks | does the checks that a program cannot do | RSDC-Standard.md, the checker output, each RSDC | the findings |
| Step 4 - Report the Findings | builds the review page of the findings | the findings | entries.json, review.html |
| Step 5 - Apply the Selected Entries | applies the entries that the user selects | review-status.json, each RSDC | each RSDC and its twin |

The files in the directory of the skill that a step uses, other than SKILL.md:

- `scripts/make_review.py` — the review page of the findings, and the selections of the user
- `scripts/review_server.js` — the review server, which keeps the choices of the user

"Step Purposes" gives the cause of each step, and "Files Each Step Uses" gives each file that each step uses.

# When the Skill Runs

## Dataflow

This section shows how a run changes its prompt into its outputs.
It shows each step of the Workflow in [SKILL.md](SKILL.md), and the data that each step reads and writes.
It is a DFD in the notation of [DFD.md](../../references/DFD.md).
The steps of SKILL.md tell which data each step reads and writes, and the diagram shows this data.
Thus, the diagram immediately shows a record with more than one writer, and data that has no source.
It also shows a step that reads the data that a subsequent step writes.

The name of each step is the same as its heading, with its number.
Thus, the person or the agent that reads the document knows which step a box identifies.
The diagram shows only the data that a step reads or writes when it runs.
It does not show a document that a step only refers to.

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

How to read the diagram:

- The prompt is the text that the user writes to start a run.
  When Step 0 tells the user to give the full path of an RSDC, that path is also part of the prompt.
- The Answers are the decisions that the user gives during a run, when the skill cannot continue without them.
  There are five types of Answers:
  - In Step 1, `app` or `skill system`, for an RSDC that has no template in its header quote.
  - After the report of Step 4, `apply`, or the entries that the user selects, for example `2.1, 4.3(a)`.
  - In Step 5, the option of a decision entry that the user selected without an option.
  - In Step 5, the decision of the user about a different change that the comment of an entry gives.
  - In Step 5, the decisions of the user for the chinese skill: to write the twin again in full, and to make a commit.
- A parallelogram is an external input, and no step writes it.
  The external inputs are:
  - `config.yaml`.
  - The two RSDC templates, `RSDC-App-tmp.md` and `RSDC-Skill-System-tmp.md`, and their twins.
  - The RSDC Standard, `RSDC-Standard.md`.
  - The C4 model, `c4/workspace.dsl` adjacent to the RSDC.
- A flag is one-run data:
  - The prompt and the Answers.
  - The run settings that Step 0 finds.
  - The template of each RSDC that Step 1 finds.
  - The findings that Step 3 records.
  - The report that Step 4 shows.
  - The Choices: the choice and the comment that the user sets on each card of the review page.
- A cylinder is a record:
  - The checker output that Step 2 writes, `checker-<n>.txt` and `checker-<n>-tw.txt`.
  - The hash record, `rsdc-hashes-<n>.json`, that Step 1 writes and Step 4 compares with the RSDC and its twin.
  - The checker output that Step 5 writes after the change, `checker-<n>-after.txt` and `checker-<n>-tw-after.txt`.
  - The checked RSDC, `X-RSDC.md`, and its twin, `X-RSDC-tw.md`.
  - The entries file, `entries.json`, and the review page, `review.html`, that Step 4 writes.
  - The status file, `review-status.json`, that the Review server writes.
  - The keep-English list, `tw-keep-english.md`, to which the chinese skill can add a term in Step 5.
  - The git history, to which the chinese skill adds a commit in Step 5 when the user agrees.

  The checker output, the hash record, the entries file, the review page and the status file are data files in the Working Dir.
  Each step also updates the run record, and the diagram does not show this record.
- A rounded box is a step.
- A hexagon is a role external to the skill:
  - The user, who supplies the prompt, the Answers and the Choices, and reads the report and the review page.
  - The Review server, `review_server.js`, which writes the Choices into the status file.
    It reads the review page to make sure that each choice is a choice of an entry on that page.
    It is not a step: it continues to run after the run ends, and it gives the review page of each run.
- A solid arrow moves data, in the direction in which the data moves.
  A two-headed arrow is data that one step reads and also writes.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  All the other arrows are black.
  The RSDC Checker writes the lines of the RSDC, the headings of the template and the components of the C4 model into the checker output.
  Thus, their arrows into Step 2 and Step 5 are blue.
  The corrections of the report become the new text of the RSDC.
  Thus, the arrow from Step 4 to the report and the arrow from the report into Step 5 are blue.
  Step 1 writes the hashes of the RSDC and its twin into the hash record, so its arrow is blue; Step 4 only compares them, so the arrow into Step 4 is black.
- These arrows are also blue:
  - The findings and the lines of the RSDC become the entries file and the review page.
    Thus, their arrows into Step 4 and the arrow from Step 3 to the findings are blue.
  - The findings that Step 3 records contain lines of the RSDC and of the checker output.
    Thus, the arrows of the RSDC and of the checker output into Step 3 are blue.
  - The Choices become the status file, and the comment of an entry can give a different change that Step 5 writes into the RSDC.
    Thus, the arrows of the Choices and of the status file are blue.
  - When Step 4 makes the review page again, the page starts with the choices of the status file.
    Thus, that arrow is also blue.
  - Step 1 records a header quote that gives no template, and check 1 puts it in the findings.
    Thus, the arrow from Step 1 to the template of each RSDC, and its arrow into Step 3, are blue.
    The arrow of the RSDC into Step 1 is blue for the same cause.
  - The term and the commit that the chinese skill adds go into the keep-English list and the git history.
    Thus, the two-headed arrow between Step 5 and each of them is blue.
- Data that only controls how a step operates has a black arrow:
  - `config.yaml`.
  - The Answers, which only select a template, or the entries and the options that Step 5 applies.
  - The run settings, and the template of each RSDC that Steps 2, 4 and 5 read.
  - The RSDC Standard, and the keep-English list that Step 2 reads.
  - The checker output, when Step 5 compares its new output with it.
  - The entries file, when Step 5 reads it to find the entry of each choice.
  - The review page, when the Review server reads it.
  - The root that the Review server shows, when Step 4 finds if it runs.
  - The checked RSDC and twin, when Step 0 checks that they are there.
- Steps 0 to 4 read the checked RSDC as they find it, and Step 2 reads the keep-English list as it finds it.
  Step 5 writes it only for the entries that the user selects.
  Step 5 writes its checker output into new files.
  Thus, the checker output that the report gives stays as Step 2 wrote it.

## Step Purposes

Each step, with the same name as its heading in SKILL.md, and its Purpose: the cause to have this step.

- Step 0 - Warmup
  Find the configuration, the files and the Run Number in one location.
  Thus, an incorrect path stops the run before the RSDC Checker reads a file.
- Step 1 - Resolve the RSDC Template
  Find the template of each RSDC before a check runs.
  If the template is incorrect, check 1 shows sections as missing, but the RSDC correctly does not have them.
  Also, when the header quote of an RSDC does not give a template, only the user can tell which template the RSDC follows.
- Step 2 - Run the RSDC Checker
  Do the checks that a program can do in a different step from the decisions of the agent.
  Thus, each check of Step 3 reads the same checker output.
  Also, a defect of the checker shows as a line that you can compare with the RSDC.
- Step 3 - Apply the Checks
  Apply all eight checks in one loop, after you read the RSDC Standard one time.
  Thus, a rule that two checks apply gets one result.
  Also, the other checks know each checker defect that you find for one check.
- Step 4 - Report the Findings
  Give each problem and its correction one number, and one card on the review page.
  Thus, the user makes a decision about each entry with its number, or with a click on its card.
  The user does not look for a correction far from its problem, or for a line in the RSDC and in its twin.
- Step 5 - Apply the Selected Entries
  Change only the entries that the user selected, and run the checker again.
  The review server keeps the choices in the status file, thus the user can select the entries in a different session.
  A change to an RSDC that no person selected is a change that no person approved.

## Files Each Step Uses

This README.md tells one time how the skill obeys the "scripted-versus-not" rule of skill-writing.md:
**Steps 2, 4 and 5 run a script, and Steps 0, 1 and 3 do not**, for these causes:
Each step also runs the step saver, `common/scripts/save_step.py`, but only to record the run.
A program does this fixed write.
- The shape of a template and a section citation with a number are accurate work.
  A program does this work, and it examines each line.
- Only the agent can make a decision about these items:
  - if a rule tells the result when the system does not obey it.
  - if a sentence controls the layout or the style of the system.
  - a forward reference without a number.
- The agent writes the report and the entries file, because only the agent can put the findings in a sequence that the user can use.
  The review builder only examines the entries file and makes a page from it, and it reads the choices of the status file.
  A program does this work, because it must find each line of each line reference.

Step 5 also runs the `chinese` skill, and that skill runs its own scripts.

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

Each step also updates the run record, and Step 4 writes `result: completed` in it.
No run reads SKILL-tw.md, this README.md or README-tw.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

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

After a change, do the checks that apply to it:

- `run_skill_checks.py check-rsdc`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `/check-skill check-rsdc`: each check shows no problem, or you make a decision about each result.
- `/check-rsdc` on `InvFinSight/docs/InvFinSight-RSDC.md` of InvestForge: the eight checks run, and the review page shows each entry.
  Step 5 applies the entries that the user selects on that page.
  Task 24 of InvestForge records the result of each run.

# Tracked Dependencies

A header quote gives the files that a file depends on.
`depends_on.py check` tells which of these files changed after `depends_on.py record` recorded them.
To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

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

If `depends_on.py check` shows one of these files as CHANGED, read the change.
Make SKILL.md and this README.md agree with it, and then record it again with `depends_on.py record`.
