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

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.

The paths in the diagrams are short: `check-skill/` is `skill-groups/common/skills/check-skill/`, and `common/` is `skill-groups/common/`.
`<skill>/` is the directory of a checked skill, and `checkpoints/`, `database/`, `dashboard/` and `AGENTS.md` are at the workspace root.

# Overview

The check-skill skill checks the SKILL.md and the README.md of each skill that the prompt names.
It compares them with the SKILL and README templates and with the rules of the workspace.
Use it after a person or a skill writes or changes a skill.
It reports each problem with its fix, on review.html, a page where the user names the entries to apply.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | starts the run and finds the criteria | config.yaml, checking-criteria.md | the run record |
| Step 1 - Resolve Skills and Select Checks | finds the skills and the checks that the prompt selects | the prompt | step_1.yaml |
| Step 2 - Scan the Checked Skills | collects the facts of each skill | each skill | facts.yaml, lint.txt |
| Step 3 - Apply the Selected Checks | applies each selected check | checking-criteria.md, facts.yaml, lint.txt, the two templates | the findings |
| Step 4 - Report the Findings | builds review.html of the findings | the findings | entries.json, review.html |
| Step 5 - Update skills.md | writes the result of each skill into skills.md | the findings | skills.md |
| Step 6 - Apply the Named Entries | applies the entries that the user names | the selections, each skill | each skill, skills.md |

The files in the directory of the skill that a step uses, other than SKILL.md:

- `scripts/scan_skill.py` — the facts of a skill
- `scripts/lint_skill.py` — the lint checks, which lint_skill.md gives
- `scripts/make_review.py` — review.html of the findings, and the selections of the user
- `scripts/review_server.js` — the review server, which keeps the choices of the user
- `scripts/update_dashboard.py` — skills.md
- `references/checking-criteria.md` — the checks and their criteria

# When the Skill Runs

## Dataflow

It is a DFD in the notation of [DFD.md](../../references/DFD.md).
It also shows a step that reads the data that a subsequent step writes.

The name of each step is the same as its heading, with its number.
Thus, the person or the agent that reads the document knows which step a box identifies.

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

How to read the diagram:

- A parallelogram is an external input: `config.yaml`, the two templates, the files that the header quotes of a checked skill declare, the references outside the checked skill that it follows — a reference that a step names, a file that an Obey line names, and the `SKILL.md` of a skill that a step hands its work to — which Step 3 reads for check 3 and criteria 1.4 and 4.4, the scripts in a skill group's `scripts/`, which Step 2 lists and Step 3 reads when a step runs one, checking-criteria.md, DFD.md, data-types.md, `AGENTS.md`, which Step 3 reads for criteria 5.6 and 5.7, and every other skill, whose `SKILL.md` gives the names that Step 2 compares with the names of the checked skill, and whose `scripts/` Step 2 lists — none of which any step writes.
  A flag is one-run data: the prompt and the Answers, the run settings Step 0 resolves, the selection Step 1 makes, the findings Step 3 records, the report Step 4 prints, and the Choices the user sets on the cards of review.html.
  The files facts.yaml, lint.txt, entries.json, review.html and review-status.json are records: data files in the Working Dir, which the skill does not remove.
  A cylinder is a record: the checked skill — its SKILL.md and README.md, their twins, its scripts and references — facts.yaml, lint.txt, entries.json, review.html, review-status.json and skills.md.
  Each step also updates the run record, and the diagram does not show this record.
  A rounded box is a step.
- A hexagon is a role outside the skill: the user, who supplies the prompt, the Answers — the checks chosen in the picker, and `apply` or the entries named after the report — and the Choices, and reads the report and review.html; the skill names the user types when Step 0 asks for them count as part of the prompt.
  The review server, `review_server.js`, is a role too: it writes the Choices into review-status.json, after it reads review.html to check that each one is a choice of an entry on it, and it is no step, since it keeps running after the run and serves the pages of every run.
  Step 4 reads its answer to the probe, the review root it serves, to give the link of review.html or its path; the answer only steers Step 4, so its arrow is black.
- A solid arrow moves data, in the direction in which the data moves.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  All the other arrows are black.
  The skill names in the prompt, the paths Step 1 resolves and the date of the run become rows of skills.md, and the findings become its counts and, through the report, the edits Step 6 makes, so their arrows are blue.
  Step 2 writes the selected skill names, the headings and shared terms of the two templates, the fingerprints of the declared files, the lines of the checked skill and the names that other skills define into facts.yaml, so the arrows that bring them are blue.
  Step 2 also writes what lint_skill.py prints, each line with a file and a line of the checked skill, into lint.txt, so its arrow is blue.
  Step 3 records each finding with its file, its line and the line quoted from the facts or from the checked skill, and Step 4 writes them into entries.json, so the arrows from facts.yaml, lint.txt and the checked skill into Step 3 are blue.
  Step 4 writes the findings, the skills Step 1 resolved and the lines of the checked skill into entries.json and review.html, and a page built again starts from the choices of review-status.json, so those arrows are blue.
  The Choices become review-status.json, and review-status.json becomes the entries Step 6 applies, so their arrows are blue too.
  Data that only steers how a step works, such as `config.yaml`, the criteria, DFD.md, data-types.md, the Answers, the run settings Step 4 takes its Working Dir from, entries.json Step 6 reads only to match each choice to its entry, review.html as review_server.js reads it, or the templates as Step 3 reads them, stays black.
  So do the criterion numbers that Step 0 reads in the criteria to drop a number that they do not define, and `config.yaml` as Step 6 reads it, in a session that did not run Steps 0 to 5, for the values that Step 0 resolves.
- Two records are edited in turn: the checked skill exists before the run, and so does skills.md, except on the first run, when Step 5 creates it.
  skills.md is edited by Step 5 and then by Step 6, each reading the table it merges into, so neither erases what the other wrote.
  The checked skill is read as it is found by Steps 1 to 4, and written only by Step 6, on the entries the user names.

## Step Purposes

- Step 0 - Warmup
  Fix the config, the two templates, the clock and the Run Number for the whole run in one place, so every later step argues from the same resolved values and no run can split across two `{yymmdd-hh}` stamps.
- Step 1 - Resolve Skills and Select Checks
  Settle both what is checked and what it is checked for before a single file is read, so no later step has to guess whether a silent check passed or was never selected.
- Step 2 - Scan the Checked Skills
  Separate gathering from judging — one pass records what the files contain, so every check that reads facts argues from the same facts.yaml instead of re-reading the skill and deciding for itself what it saw.
- Step 3 - Apply the Selected Checks
  Keep one judging loop for six checks that differ only in what they read, so a run narrowed to a single criterion does not drag five empty steps behind it.
- Step 4 - Report the Findings
  Put each problem and the change that settles it under one number and one card, check by check, so the user decides entry by entry — by a number or a click — instead of scrolling between a problem and its fix, or hunting for the line it cites.
- Step 5 - Update skills.md
  Leave the only trace a run keeps once the chat is gone — without it, nothing says next week which skills were checked, when, and what was still open.
- Step 6 - Apply the Named Entries
  Carry out exactly the entries the user chose and flag the skill on the dashboard, because an edited skill whose row still reads as checked is worse than having no row at all; it takes the choices from review-status.json rather than the chat, so they can be made in another session.

## Files Each Step Uses

**Steps 2, 4 and 5 run a script for their work; Steps 0, 1, 3 and 6 do not**, because gathering the facts, laying out review.html and merging the dashboard are exact work that a program does without missing a line, whereas resolving the prompt turns on the user's words, judging a deviation and writing the report are reading and judgement, and settling an entry rewrites prose so that it keeps its meaning.
Each step also runs `common/scripts/save_step.py`, but only to record the run.
A program does this fixed write.
Step 4 writes the report and entries.json itself; its script only checks every line reference and lays out the page, and it also makes sure review_server.js runs.
Step 6 also runs two scripts that do none of its work: make_review.py, only to read the choices back, and the dashboard script, only to mark the skill it edited.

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

Each step also updates the run record, and Step 5 writes `result: completed` in it.
No run reads SKILL-tw.md, this file, README-tw.md or checking-criteria-tw.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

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

After a change, do the checks that apply to it:

- `run_skill_checks.py check-skill`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `test_scan_skill.py`, `test_lint_skill.py` and `test_update_dashboard.py`: each case passes.
- `scan_skill.py` on asd-ste, gen-skill and check-skill, with `--config` when the workspace has no `config.yaml`: each has a README.md with no missing heading, no step missing from its Step Purposes or Files Each Step Uses, and every header quote entry UNCHANGED.
- `/check-skill check-skill`: each check shows no problem, or you make a decision about each result.

# Tracked Dependencies

To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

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

When `depends_on.py check` shows a file as CHANGED, make SKILL.md and this README.md agree with the change.
Then record the file again with `depends_on.py record`.
