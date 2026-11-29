# {SKILL_NAME}

> [DFD.md]({COMMON_PATH}/references/DFD.md)
> [md-style.md]({COMMON_PATH}/rules/md-style.md)
> [skill-writing.md]({COMMON_PATH}/rules/skill-writing.md)
> [report-md-rules.md]({COMMON_PATH}/rules/report-md-rules.md)
> [run-data-rules.md]({COMMON_PATH}/rules/run-data-rules.md)
> [SKILL-tmp.md]({COMMON_PATH}/templates/SKILL-tmp.md)
> [README-tmp.md]({COMMON_PATH}/templates/README-tmp.md)
> [chinese/SKILL.md]({COMMON_PATH}/skills/chinese/SKILL.md)
> [[ASD-STE100_ISSUE9.pdf]]  `2026-10-18`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-26`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: black, blue, box, cylinder, dotted arrow, double-edged box, external input, flag, hexagon, model, notation, one-run data, parallelogram, run record, step file, two-headed arrow.

This README.md tells about the parts of the {SKILL_NAME} skill, and about the files that its [SKILL.md](SKILL.md) depends on.
Each time a skill runs, it reads all of its SKILL.md.
Thus, the parts that a run does not need are in this README.md.
SKILL.md does not have a link to this README.md, thus no run reads it.

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.
[skill-writing.md]({COMMON_PATH}/rules/skill-writing.md) tells how to write the steps of a skill.

The paths in the diagrams are short: `{SKILL_NAME}/` is `{SKILL_DIR}/`, and `common/` is `{COMMON_DIR}/`.
{MORE_PATH_ABBREVIATIONS}

# Overview

{WHAT_THE_SKILL_DOES_AND_WHEN_TO_USE_IT}

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.
The table also gives the task of each step, and the data that it reads and writes:

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | {STEP_0_DOES} | config.yaml | the step file: step_0.yaml |
| Step 1 - {STEP_1_TITLE} | {STEP_1_DOES} | {STEP_1_READS} | {STEP_1_WRITES} |
| Step 2 - {STEP_2_TITLE} | {STEP_2_DOES} | {STEP_2_READS} | {STEP_2_WRITES} |

The files in the directory of the skill that a step uses, other than SKILL.md:

- `{SKILL_FILE}` — {WHAT_THE_FILE_IS_FOR}

"Step Purposes" gives the cause of each step, and "Files Each Step Uses" gives each file that each step uses.

# When the Skill Runs

## Dataflow

This section shows how a run changes its prompt into its outputs.
It shows each step of the Workflow in [SKILL.md](SKILL.md), and the data that each step reads and writes.
It is a DFD in the notation of [DFD.md]({COMMON_PATH}/references/DFD.md).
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
    INPUT[/"{AN_INPUT_THE_SKILL_READS}"/]
    CK0[("Step file: step_0.yaml")]
    OUT1[("{STEP_1_OUTPUT}")]
    CK1[("Step file: step_1.yaml")]
    MD1[("MD report: {STEP_1_SECTION}")]
    CK2[("Step file: step_2.yaml")]
    MD2[("MD report: {STEP_2_SECTION}")]

    USER --> PROMPT
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    S0 --> CK0
    CK0 --> S1(["Step 1 - {STEP_1_TITLE}"])
    INPUT --> S1
    S1 --> OUT1
    S1 --> CK1
    S1 --> MD1
    OUT1 --> S2(["Step 2 - {STEP_2_TITLE}"])
    S2 --> CK2
    S2 --> MD2
    MD1 --> USER
    MD2 --> USER
    CK0 --> S2

    linkStyle 0,1,3,4,5,6,7,8,9,10,11 stroke:#2563eb,stroke-width:2.5px
```

How to read the diagram:

- A parallelogram is an external input, a flag is one-run data, and a cylinder is a record.
  The records are the step file of each step and the section of each step in the MD report.
  Each data file in the Working Dir is also a record.
  Each step also adds its time and its AI model to the run record, and the diagram does not show this record.
  A rounded box is a step.
- A double-edged box is a step that runs a program of an RSDC system.
  The RSDC of that system gives the data that the program reads and writes.
- A hexagon is a role external to the skill: the user, who supplies the prompt and reads the MD report.
- A solid arrow moves data, in the direction in which the data moves.
  A two-headed arrow is data that one step reads and also writes.
  A dotted arrow moves no data: it is a sequence, or a change that a person makes.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  All the other arrows are black.
  Data that only controls how a step operates has a black arrow, although that step writes a record.
  An example is `config.yaml`.
  The inputs that Step 0 gets when it parses the prompt have a blue arrow, because Step 0 writes them into its step file.
- The arrows from the input into Step 1 and from the output of Step 1 into Step 2 are blue.
  Each of these steps makes its records from that data.
  An input that a step only reads, and does not make into a record, has a black arrow.
- The step file of Step 0 gives the subsequent steps these inputs, the canonical skill invocation, the Run Number and the values of `config.yaml`.
  Thus, each step that uses them has an arrow from that step file.
  The arrow into Step 1 is blue.
  Step 1 writes the canonical skill invocation and the path of the run record into the header of the MD report.

## Step Purposes

Each step, with the same name as its heading in SKILL.md, and its Purpose: the cause to have this step.

- Step 0 - Warmup
  {STEP_0_PURPOSE}
- Step 1 - {STEP_1_TITLE}
  {STEP_1_PURPOSE}
- Step 2 - {STEP_2_TITLE}
  {STEP_2_PURPOSE}

## Files Each Step Uses

This README.md tells one time how the skill obeys the "scripted-versus-not" rule of skill-writing.md:
**{WHICH_STEPS_ARE_SCRIPTED} run a script, and {WHICH_STEPS_ARE_NOT_SCRIPTED} do not**, because {WHY_THOSE_STEPS_NEED_JUDGMENT}.

```
Step 0 - Warmup
  reads   config.yaml
  checks  that these exist:
          {SKILL_NAME}/scripts/{SCRIPT_PATH_1}
  writes  the step file: step_0.yaml

Step 1 - {STEP_1_TITLE}
  reads   the step file: step_0.yaml
  runs    {SCRIPT_PATH_1}
          ├─ reads {AN_INPUT_THE_SKILL_READS}
          └─ writes {STEP_1_OUTPUT}
  writes  the step file: step_1.yaml
  writes  the MD report: {STEP_1_SECTION}

Step 2 - {STEP_2_TITLE}
  reads   the step file: step_0.yaml
  reads   {STEP_1_OUTPUT}
  writes  the step file: step_2.yaml
  writes  the MD report: {STEP_2_SECTION}
```

No run reads SKILL-tw.md, this README.md or README-tw.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

```
{SKILL_NAME}/SKILL.md
 ├─⇄ {SKILL_NAME}/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ {SKILL_NAME}/README.md and README-tw.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ {SKILL_NAME}/scripts/{SCRIPT_PATH_1}
 │     what Step 1 says the script does, its arguments and its output
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/report-md-rules.md: the MD report's header and shape
 ├─▶ common/rules/run-data-rules.md: the step files, the run record and the Working Dir of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

{SKILL_NAME}/README.md
 ├─⇄ {SKILL_NAME}/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ {OUTPUTS_ALREADY_WRITTEN}
```

After a change, do the checks that apply to it:

- `run_skill_checks.py {SKILL_NAME}`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `/check-skill {SKILL_NAME}`: each check shows no problem, or you make a decision about each result.
- {SKILL_REGRESSION_CHECK}

# Tracked Dependencies

A header quote gives the files that a file depends on.
`depends_on.py check` tells which of these files changed after `depends_on.py record` recorded them.
To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

```
{SKILL_NAME}/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/report-md-rules.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/skills/chinese/SKILL.md
```

If `depends_on.py check` shows one of these files as CHANGED, read the change.
Make SKILL.md and this README.md agree with it, and then record it again with `depends_on.py record`.
