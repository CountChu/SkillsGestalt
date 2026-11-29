# chinese

> [DFD.md](../../references/DFD.md)  `2026-11-26`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-11-29`  `09d3f11aa502`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-29`  `3896781eec79`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-29`  `d13d8c3e4c77`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-28`  `ac5c25d06a01`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-28`  `d286787c0562`
> [tw-keep-english.md](../../references/tw-keep-english.md)  `2026-11-27`  `bd041b34dda9`
> [depends_on.py](../../scripts/depends_on.py)  `2026-11-27`  `f23b227b0429`

This README.md tells about the parts of the chinese skill, and about the files that its [SKILL.md](SKILL.md) depends on.
Each time a skill runs, it reads all of its SKILL.md.
Thus, the parts that a run does not need are in this README.md.
SKILL.md does not have a link to this README.md, thus no run reads it.

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.
[skill-writing.md](../../rules/skill-writing.md) tells how to write the steps of a skill.

The paths in the diagrams are short: `chinese/` is `skill-groups/common/skills/chinese/`, and `common/` is `skill-groups/common/`.

# Overview

The chinese skill translates one English Markdown file into Traditional Chinese, as its twin adjacent to it.
Use it each time that an English file with a twin changes, and for a new twin.
It translates only the text that changed after the last commit of the twin, and then compares the two files.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.
The table also gives the task of each step, and the data that it reads and writes:

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | finds the source file and its twin | config.yaml, the prompt | the run record |
| Step 1 - Inventory the Kept-English Spans and the Changes | lists the spans that stay English, and the text that changed | the source file, the twin, the keep-English list | the inventory, the change set |
| Step 2 - Translate into the TW Twin | translates the change set, or the full file | the source file, the inventory, the change set, the keep-English list | the TW twin |
| Step 3 - Parity Check | compares the twin with the source file | the source file, the TW twin | the corrections of the TW twin |
| Step 4 - Offer to Commit | commits the twin on the user's yes | the TW twin | a commit |

The files in the directory of the skill that a step uses, other than SKILL.md:

- `scripts/scan_md.py` — the inventory of the spans that stay English
- `scripts/diff_md.py` — the change set of the twin, from git
- `scripts/check_parity.py` — the parity check of the twin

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

How to read the diagram:

- A parallelogram is an external input, a flag is one-run data, and a cylinder is a record.
  The external inputs are `config.yaml`, the source file, and the template that its header quote names, with the template's twin: no step writes them.
  The one-run data is the prompt and the answers of the user, the paths that Step 0 resolves, the inventory and the change set that Step 1 prints, and the parity result that Step 3 prints.
  The records are the TW twin, the keep-English list and the git history.
  Each step also updates the run record, and the diagram does not show this record.
  A rounded box is a step.
- A hexagon is a role external to the skill: the user, who supplies the prompt and the answers, and reads the parity result and the TW twin.
- A solid arrow moves data, in the direction in which the data moves.
  A two-headed arrow is data that one step reads and also writes.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  All the other arrows are black.
  The template's twin goes into the TW twin through the inventory: Step 1 prints how the template's twin words each shared line, and Step 2 copies it, thus the three arrows from the template to Step 1, from Step 1 to the inventory and from the inventory to Step 2 are blue; when Step 3 corrects the TW twin, it also copies the template twin's wording and the kept-English spans of the source file, thus the two arrows from the template and from the source file to Step 3 are blue too.
  Data that only controls how a step operates has a black arrow, although that step writes a record.
  Examples are `config.yaml`, the paths that Step 0 resolves, the change set, and the baseline that Step 1 and Step 3 read from the git history.
- The steps change the three records in turn, and each writer also reads the record that it changes.
  Step 1 reads the keep-English list as earlier runs left it, before Step 2 adds a term to it.
  Step 1 reads the TW twin, and Step 2 the lines that it keeps, before Step 2 writes what the change set names; in a full translation, Step 2 reads the twin that it replaces, for its title only.
  Step 3 corrects the TW twin that it checks, thus Step 2 and Step 3 change the TW twin in turn.
  Step 1 and Step 3 read the git history as earlier runs and the user left it, before Step 4 adds a commit to it.
- The skill writes no step file: each step gets its inputs again from the prompt and from the files on the disk.

## Step Purposes

Each step, with the same name as its heading in SKILL.md, and its Purpose: the cause to have this step.

- Step 0 - Warmup
  It settles which file the run translates and where its twin goes before the translation starts, because a run that guesses writes the twin into the directory of a different skill, and no later step finds that.
- Step 1 - Inventory the Kept-English Spans and the Changes
  It settles from the whole file at once what stays untranslated and what to translate at all, because decided span by span, the same identifier stays English in one section and becomes Chinese in the next, and a twin translated again in full rewrites lines that someone has already read; it is also the last point where a source that needs no translation can be turned away.
- Step 2 - Translate into the TW Twin
  It makes the translation: the one part of the workflow that is a judgement about meaning, not a comparison of text, and the cause to have the skill.
- Step 3 - Parity Check
  It proves that the twin kept the skeleton of the source, because a translation that dropped a heading, left a fence open or lost a table column still reads well, and only a comparison with the source finds that.
- Step 4 - Offer to Commit
  It gives the next run its baseline: the next run compares the source with the commit that last changed the TW twin, thus a twin left uncommitted, or committed without its source, leaves no exact baseline, and the next run translates the whole file again.

## Files Each Step Uses

This README.md tells one time how the skill obeys the "scripted-versus-not" rule of skill-writing.md:
**Step 1 and Step 3 run a script, and Step 0, Step 2 and Step 4 do not**, because the inventory, the change set and the checks are exact comparisons that a program makes faster and without a miss, while Step 0 decides what the user meant, Step 2 is the translation itself, a judgement about meaning that no program can make, and Step 4 depends on the answer of the user, its commit being one `git` command.
Each step also runs the step saver, `common/scripts/save_step.py`, but only to record the run.
A program does this fixed write.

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

No run reads SKILL-tw.md, this README.md or README-tw.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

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

After a change, do the checks that apply to it:

- `run_skill_checks.py chinese`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `/check-skill chinese`: each check shows no problem, or you make a decision about each result.
- `run_skill_checks.py chinese` also runs `test_check_parity.py`: `diff_md.py` gives `FULL` and then `INCREMENTAL`, and each check of `check_parity.py` passes a correct example and stops an incorrect one.

# Tracked Dependencies

A header quote gives the files that a file depends on.
`depends_on.py check` tells which of these files changed after `depends_on.py record` recorded them.
To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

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

If `depends_on.py check` shows one of these files as CHANGED, read the change.
Make SKILL.md and this README.md agree with it, and then record it again with `depends_on.py record`.
