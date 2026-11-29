# reformat-md

> [DFD.md](../../references/DFD.md)  `2026-11-26`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-11-29`  `09d3f11aa502`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-29`  `3896781eec79`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-29`  `d13d8c3e4c77`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-28`  `ac5c25d06a01`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-28`  `d286787c0562`

This README.md tells about the parts of the reformat-md skill, and about the files that its [SKILL.md](SKILL.md) depends on.
Each time a skill runs, it reads all of its SKILL.md.
Thus, the parts that a run does not need are in this README.md.
SKILL.md does not have a link to this README.md, thus no run reads it.

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.
[skill-writing.md](../../rules/skill-writing.md) tells how to write the steps of a skill.

The paths in the diagrams are short: `reformat-md/` is `skill-groups/common/skills/reformat-md/`, and `common/` is `skill-groups/common/`.
`WD/` is the Working Dir of a run, `checkpoints/reformat-md/{yymmdd}.{N}/`, and `name` is the name of the given file without `.md`.

# Overview

The reformat-md skill writes a copy of one Markdown file, and of its twin, in the style of md-style.md.
Use it when a Markdown file does not obey the style rules.
It writes the copies into the Working Dir and does not change the files.
Then it checks that no text changed.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.
The table also gives the task of each step, and the data that it reads and writes:

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | finds the MD file and its twin | config.yaml, the prompt, md-style.md | step_0.yaml |
| Step 1 - Reformat MD | writes a copy of the MD file and of its twin in the style | step_0.yaml, the MD file, its twin | the #v1 copies, step_1.yaml |
| Step 2 - Verify & Report | checks that no text was lost or added, and that the twin agrees with its English file | step_0.yaml, step_1.yaml, the #v1 copies | step_2.yaml |

The files in the directory of the skill that a step uses, other than SKILL.md:

- `scripts/reformat_md.py` — writes the copies in the style
- `scripts/check_reformat.py` — compares each copy with its file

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
    CONFIG[/"config.yaml"/]
    STYLE[/"MD style rules: common/rules/md-style.md"/]
    SCRIPT[/"reformat-md/scripts/reformat_md.py, read for the audit"/]
    ORIG[/"The given MD file and its twin"/]
    CK0[("Step file: WD/step_0.yaml")]
    CK1[("Step file: WD/step_1.yaml")]
    CK2[("Step file: WD/step_2.yaml")]
    V1[("#v1 copies: WD/name#v1.md and WD/name-tw#v1.md")]

    USER --> PROMPT
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    ORIG --> S0
    STYLE --> S0
    SCRIPT --> S0
    S0 --> CK0
    CK0 --> S1(["Step 1 - Reformat MD"])
    ORIG --> S1
    S1 --> V1
    S1 --> CK1
    S1 --> USER
    CK0 --> S2(["Step 2 - Verify &amp; Report"])
    CK1 --> S2
    ORIG --> S2
    S2 <--> V1
    S2 --> CK2
    S2 --> USER

    linkStyle 0,1,3,6,7,8,9,10,14,15,16 stroke:#2563eb,stroke-width:2.5px
```

How to read the diagram:

- A parallelogram is an external input, a flag is one-run data, and a cylinder is a record.
  The given MD file and its twin are external inputs: the skill never changes them.
  The records are the step file of each step and the `#v1` copies.
  Each step also updates the run record, and the diagram does not show this record.
  A rounded box is a step.
- A hexagon is a role external to the skill: the user, who supplies the prompt and reads the summary of Step 1 and the report of Step 2.
- A solid arrow moves data, in the direction in which the data moves.
  A two-headed arrow is data that one step reads and also writes.
  Step 1 writes the `#v1` copies, and Step 2 reads them, and in raw mode puts back by hand a number that transform 9 removed.
  Step 0 reads the given file to make sure that it exists and to find its twin, and reads md-style.md and `reformat_md.py` to audit the script against the rules.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  All the other arrows are black.
  Data that only controls how a step operates has a black arrow, although that step writes a record.
  Examples are `config.yaml`, the rules, the script that Step 0 audits, and the paths and the mode that Step 2 reads from the step files.
- The step file of Step 0 gives the subsequent steps the paths of the pair and the mode, and the step file of Step 1 gives Step 2 the paths of the `#v1` copies and the mode that the script reported.

## Step Purposes

Each step, with the same name as its heading in SKILL.md, and its Purpose: the cause to have this step.

- Step 0 - Warmup
  It finds the pair and the mode, and finds a gap between md-style.md and the script before a copy is made, thus a gap stops the run with no file written.
- Step 1 - Reformat MD
  It changes only the `#v1` copies, both halves in one run of the script in the mode of the English file, thus the two stay line for line and the originals stay as they were.
- Step 2 - Verify & Report
  A second script compares each copy with its original, thus a program that did not make the change finds a defect of the change, and the user settles each block that does not line up.

## Files Each Step Uses

This README.md tells one time how the skill obeys the "scripted-versus-not" rule of skill-writing.md:
**Step 1 and Step 2 run a script, and Step 0 does not**, because the transforms and the comparison are deterministic, while the audit of the script against md-style.md is a reading of both.
Each step also runs the step saver, `common/scripts/save_step.py`, but only to record the run.
A program does this fixed write.

```
Step 0 - Warmup
  reads   config.yaml: skillGroups
  reads   the prompt: the path of the MD file
  checks  that these exist:
          reformat-md/scripts/reformat_md.py
          reformat-md/scripts/check_reformat.py
  checks  that the MD file exists, and finds its twin
  reads   common/rules/md-style.md and reformat-md/scripts/reformat_md.py: the audit
  writes  the step file: step_0.yaml

Step 1 - Reformat MD
  reads   the step file: step_0.yaml
  writes  WD/name#v1.md and WD/name-tw#v1.md: copies of the MD file and its twin
  runs    reformat_md.py --twin --mode
          ├─ reads and writes the two #v1 copies
          └─ writes its metrics to stdout
  writes  the step file: step_1.yaml

Step 2 - Verify & Report
  reads   the step files: step_0.yaml and step_1.yaml
  runs    check_reformat.py --mode --twin
          ├─ reads the MD file, its twin and their #v1 copies
          └─ writes its findings to stdout
  reads   each #v1 copy: five patterns of extended regular expressions
  writes  the #v1 copy, only to put back a number that transform 9 removed in raw mode
  writes  the step file: step_2.yaml
```

No run reads this README.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

```
reformat-md/SKILL.md
 ├─⇄ reformat-md/README.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ reformat-md/scripts/reformat_md.py
 │     its ten transforms, its --twin and --mode, its metrics and its exit codes, which Step 1 gives
 ├─⇄ reformat-md/scripts/check_reformat.py
 │     its findings and its exit codes, which Step 2 acts on
 ├─⇄ reformat-md/scripts/test_reformat.py: the tests of the two scripts
 ├─⇄ common/rules/md-style.md: its rules and its transforms, which the script applies
 │     and Step 0 audits; a rule added or changed there changes the script, or goes under
 │     "Rules checked elsewhere"
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/run-data-rules.md: the step files, the run record and the Working Dir of a run
 └─ other skills and their READMEs run reformat_md.py and check_reformat.py to check md-style:
      a change to their arguments or their output changes those runs too

reformat-md/README.md
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates
```

After a change, do the checks that apply to it:

- `run_skill_checks.py reformat-md`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `/check-skill reformat-md`: each check shows no problem, or you make a decision about each result.

# Tracked Dependencies

A header quote gives the files that a file depends on.
`depends_on.py check` tells which of these files changed after `depends_on.py record` recorded them.
To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

```
reformat-md/README.md
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
```

If `depends_on.py check` shows one of these files as CHANGED, read the change.
Make SKILL.md and this README.md agree with it, and then record it again with `depends_on.py record`.
