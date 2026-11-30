# gen-skill

> [DFD.md](../../references/DFD.md)  `2026-11-26`  `9ecd108c28ef`
> [data-types.md](../../references/data-types.md)  `2026-11-26`  `8517344bb56a`
> [md-style.md](../../rules/md-style.md)  `2026-11-29`  `09d3f11aa502`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-29`  `3896781eec79`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-29`  `d13d8c3e4c77`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-28`  `ac5c25d06a01`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-28`  `d286787c0562`
> [depends_on.py](../../scripts/depends_on.py)  `2026-11-27`  `f23b227b0429`
> [locate.py](../../scripts/locate.py)  `2026-11-29`  `191df5c83719`
> [chinese/SKILL.md](../chinese/SKILL.md)  `2026-11-28`  `b9bf318ac24f`

This README.md tells about the parts of the gen-skill skill, and about the files that its [SKILL.md](SKILL.md) depends on.
Each time a skill runs, it reads all of its SKILL.md.
Thus, the parts that a run does not need are in this README.md.
SKILL.md does not have a link to this README.md, thus no run reads it.

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.
[skill-writing.md](../../rules/skill-writing.md) tells how to write the steps of a skill.

The paths in the diagrams are short: `gen-skill/` is `skill-groups/common/skills/gen-skill/`, and `common/` is `skill-groups/common/`.
`<skill>/` is the new skill directory a run creates, `{skillGroups[<group>]}/skills/<skill-name>/`.

# Overview

The gen-skill skill makes a new skill from the SKILL and README templates.
Use it when a workflow in the conversation must become a skill.
It writes the SKILL.md, a stub for each script or reference, the README.md and, on the user's yes, their twins.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.
The table also gives the task of each step, and the data that it reads and writes:

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | finds the name of the skill and the workflow in the conversation | config.yaml, the conversation | the run record |
| Step 1 - Ask which output files the skill produces | asks the user which outputs the skill makes, and if it gets twins | the prompt | the answers |
| Step 2 - Copy the SKILL template | copies the SKILL template into the new directory | SKILL-tmp.md | SKILL.md |
| Step 3 - Build SKILL.md | fills the SKILL.md with the workflow | skill-writing.md, the conversation | SKILL.md |
| Step 4 - Create the stubs | makes a stub for each script and reference that a step names | SKILL.md | the stubs |
| Step 5 - Build README.md | fills the README.md from the template | README-tmp.md, skill-writing.md, DFD.md, SKILL.md | README.md |
| Step 6 - Create the TW twins | has the chinese skill write the twins, on the user's yes | SKILL.md, README.md | SKILL-tw.md, README-tw.md |
| Step 7 - Make sure an agent finds the new skill | makes sure that locate.py finds the new skill, and removes an STE mark that a copy left | config.yaml, the skills already written, SKILL.md, README.md, the TW twins | SKILL.md, README.md, the TW twins |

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
    CONV>"Conversation"]
    ANSWERS>"Answers"]
    CONFIG[/"config.yaml"/]
    SKILLS[/"skills already written"/]
    STMPL[/"SKILL template"/]
    RTMPL[/"README template"/]
    DECL[/"rules and references the header quote declares"/]
    TYPES[/"data-types.md"/]
    INPUTS>"Parsed inputs"]
    CHOICES>"Output choices"]
    SKILLMD[("SKILL.md")]
    SUPPORT[("script and reference stubs")]
    READMEMD[("README.md")]
    TWINS[("TW twins")]
    GIT[("git history")]
    KEEP[("keep-English list")]

    USER --> PROMPT
    USER --> CONV
    USER --> ANSWERS
    PROMPT --> S0(["Step 0 - Warmup"])
    CONV --> S0
    ANSWERS --> S0
    CONFIG --> S0
    SKILLS --> S0
    S0 --> INPUTS
    ANSWERS --> S1(["Step 1 - Ask which output files the skill produces"])
    S1 --> CHOICES
    INPUTS --> S2(["Step 2 - Copy the SKILL template"])
    STMPL --> S2
    S2 --> SKILLMD
    INPUTS --> S3(["Step 3 - Build SKILL.md"])
    CHOICES --> S3
    DECL --> S3
    S3 <--> SKILLMD
    SKILLMD --> S4(["Step 4 - Create the stubs"])
    S4 --> SUPPORT
    RTMPL --> S5(["Step 5 - Build README.md"])
    STMPL --> S5
    DECL --> S5
    INPUTS --> S5
    CHOICES --> S5
    SKILLMD --> S5
    SUPPORT --> S5
    S5 --> READMEMD
    CHOICES --> S6(["Step 6 - Create the TW twins"])
    SKILLMD --> S6
    READMEMD --> S6
    S6 --> TWINS
    S6 <--> GIT
    SKILLMD --> USER
    READMEMD --> USER
    S6 <--> KEEP
    ANSWERS --> S6
    INPUTS --> S1
    INPUTS --> S4
    INPUTS --> S6
    CONFIG --> S7(["Step 7 - Make sure an agent finds the new skill"])
    SKILLS --> S7
    S7 <--> SKILLMD
    INPUTS --> S7
    TYPES --> S5
    S7 <--> READMEMD
    S7 <--> TWINS

    linkStyle 0,1,2,3,4,5,8,9,10,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,35 stroke:#2563eb,stroke-width:2.5px
```

How to read the diagram:

- A parallelogram is an external input: `config.yaml`, the skills already written under the `skillGroups` roots, the two templates, the rules and references the new skill's header quote declares, `skill-writing.md` and `DFD.md` among them, and `data-types.md`, which Step 5 reads for the type of each data item — none of which any step changes.
  A flag is one-run data: the prompt, the conversation above it and the Answers, the inputs Step 0 parsed, and the output choices Step 1 asked for.
  A cylinder is a record: the new skill's `SKILL.md`, its script and reference stubs, its `README.md`, its TW twins, the keep-English list, and the git history.
  Each step also updates the run record, and the diagram does not show this record; the skill writes no step file.
  A rounded box is a step.
- A hexagon is a role outside the skill: the user, who supplies the prompt, the conversation and the Answers, and reads the new `SKILL.md` and `README.md`.
- A solid arrow moves data, in the direction in which the data moves.
  A two-headed arrow is data that one step reads and also writes.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  All the other arrows are black.
  The new skill's name, description and steps, and the answers that shape its sections, become the content of `SKILL.md` and `README.md`, so their arrows are blue.
  So do the templates the two files are copied from, the declared files, whose fingerprints Step 5 records in the header quote, and the scripts and references `SKILL.md` names, which Step 4 turns into stubs.
  Step 7 reads `config.yaml` and the skills already written only to find the new skill with the Locator, so its arrows from them are black.
  Data that only steers how a step works, such as `config.yaml` in Step 0, the skills already written in Step 0, the path Step 2 copies to and Steps 4 and 6 write into or hand on, the workflow Step 1 checks a `none` answer against, the rules Step 3 writes by, the answer about the twins, or the line that Step 7 displays, stays black.
- Five records are edited in turn.
  Step 2 writes `SKILL.md` whole and Step 3 fills it in, reading what it fills; the skill has no `run step N`, so Step 2 runs again only in a new run, which writes the skill afresh once the user has said to overwrite it.
  Step 6 adds a commit to the git history, through the `chinese` skill and on the user's yes, as earlier runs and the user left it.
  Step 6 also reads the keep-English list as earlier runs left it, and the `chinese` skill can add a term to it.
  Step 7 reads `SKILL.md`, `README.md` and the TW twins last, and removes an STE mark that a copy left; it adds no content, so its arrows to `SKILL.md`, `README.md` and the TW twins are black.

## Step Purposes

Each step, with the same name as its heading in SKILL.md, and its Purpose: the cause to have this step.

- Step 0 - Warmup
  Settle the name, the description, the group and the steps of the new skill before any file is written — a skill written under a guessed name or group lands where nobody looks for it, or over a skill that already exists.
- Step 1 - Ask which output files the skill produces
  Settle up front the choices that shape both documents — an MD report, step files, the Working Dir and a pair of twins each decide sections of SKILL.md and README.md alike, and an answer asked for later would rewrite what was already written.
- Step 2 - Copy the SKILL template
  Start SKILL.md as an exact copy of the template, so that every section the template carries is there before any is filled — a SKILL.md written from memory drops the sections nobody remembered.
- Step 3 - Build SKILL.md
  Write what a run of the new skill needs, and only that — the workflow is the part of SKILL.md that is a judgement about the skill rather than a copy of the template, and the reason the skill is being made.
- Step 4 - Create the stubs
  Give every script and reference the steps name a file of its own, so that the next writer finds each one where SKILL.md says it is — a name with no file behind it is found only the first time a run needs it.
- Step 5 - Build README.md
  Write down what a change to the skill needs and a run does not — the Dataflow, the Purpose of each step, the files each step uses and what changes together — while the reasons are at hand, and outside SKILL.md, which every run loads whole.
- Step 6 - Create the TW twins
  Have the chinese skill write the twins, so that its parity check proves them — a twin translated here would skip the one check that catches a dropped heading or a lost link.
- Step 7 - Make sure an agent finds the new skill
  Make sure that an agent finds the new skill — an agent finds a skill with `locate.py`, so a skill that a skill group before its own hides is never run; it is a step of its own because it runs in every run, also when Step 6 writes no twin, and only once the new skill directory is complete.

## Files Each Step Uses

This README.md tells one time how the skill obeys the "scripted-versus-not" rule of skill-writing.md:
**Step 5 and Step 7 run a script each — the Dependency Checker, to record the header quote, and the Locator, to find the new skill as an agent does; Steps 0 to 4 and Step 6 run none of their own**, because inferring the steps of a skill, writing them and their Purposes, and drawing their Dataflow are judgements about the skill being made, copying a template is a single file copy, and Step 6 hands its work to the chinese skill, which runs its own scripts.
Each step also runs the step saver, `common/scripts/save_step.py`, but only to record the run.
A program does this fixed write.

```
Step 0 - Warmup
  reads   config.yaml
  reads   the conversation above the prompt: the steps of the new skill
  checks  that these exist:
          common/templates/SKILL-tmp.md
          common/templates/README-tmp.md
          common/references/DFD.md
          common/references/data-types.md
          common/rules/skill-writing.md
          common/scripts/depends_on.py
          common/scripts/locate.py
  checks  whether a skill of the same name exists under any skillGroups root
  writes  database/skill-runs/gen-skill/{yymmdd}.{N}.yaml: the run record

Step 1 - Ask which output files the skill produces
  asks    the user: an MD report, step files, the Working Dir, and the TW twins

Step 2 - Copy the SKILL template
  reads   common/templates/SKILL-tmp.md
  writes  <skill>/SKILL.md

Step 3 - Build SKILL.md
  reads   common/rules/skill-writing.md
  edits   <skill>/SKILL.md

Step 4 - Create the stubs
  reads   <skill>/SKILL.md: the scripts and references its steps name
  writes  <skill>/scripts/ and <skill>/references/: a stub for each

Step 5 - Build README.md
  reads   common/templates/README-tmp.md
  reads   common/rules/skill-writing.md, common/references/DFD.md and common/references/data-types.md
  reads   <skill>/SKILL.md, <skill>/scripts/ and <skill>/references/
  writes  <skill>/README.md
  runs    depends_on.py record, with --config when the header quote names {skillGroups.common}
          ├─ reads every file the header quote declares
          └─ writes the header quote of <skill>/README.md

Step 6 - Create the TW twins
  runs    the chinese skill, on SKILL.md and then on README.md (when Step 1's answer was yes)
          ├─ reads, and may add a term to, common/references/tw-keep-english.md
          ├─ runs scan_md.py, diff_md.py, check_parity.py
          └─ writes <skill>/SKILL-tw.md and <skill>/README-tw.md, and offers its own commit

Step 7 - Make sure an agent finds the new skill
  runs    locate.py <new skill>, from the workspace root
          └─ reads config.yaml and the skills/ of each skillGroups root: it gives the new SKILL.md
  reads   <new skill>/SKILL.md, README.md and their twins: no STE mark is left, or Step 7 removes it
```

Steps 1 to 7 each update the run record that Step 0 writes, and Step 7 writes `result: completed` in it.
No run reads SKILL-tw.md, this README.md or README-tw.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

```
gen-skill/SKILL.md
 ├─⇄ gen-skill/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ gen-skill/README.md and README-tw.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ common/templates/SKILL-tmp.md and SKILL-tmp-tw.md
 │     Step 3 names the template's placeholders and the sections it edits or removes:
 │     a placeholder or a section added, renamed or removed there changes Step 3 with it
 │     Step 3 quotes the template's notes to the writer that it removes: a note reworded there changes Step 3 with it
 │     a template in STE: MUST FOLLOW drops its STE header-quote lines and its header note from the copy
 ├─⇄ common/templates/README-tmp.md and README-tmp-tw.md
 │     Step 5 names the template's placeholders, its header quote lines and its sections
 │     Step 5 removes the lines that name a twin when the new skill has none: a twin line added there changes Step 5 with it
 │     a template in STE: MUST FOLLOW drops its STE header-quote lines and its header note from the copy
 ├─▶ common/rules/skill-writing.md: how the steps are written, here and in every skill this one writes
 ├─▶ common/hooks/hooks.md: rule 13 stops a twin that no run of chinese wrote, which the twin rule of MUST FOLLOW names
 ├─▶ common/rules/run-data-rules.md: the Run Number, the run record and the Working Dir of a run
 ├─▶ common/references/DFD.md: how Step 5 draws a Dataflow
 ├─▶ common/references/data-types.md: the type that Step 5 gives each data item of a Dataflow
 ├─▶ common/scripts/depends_on.py: Step 5's record command and the header quote format
 ├─▶ common/scripts/locate.py: Step 7's command, and the line it prints for a skill
 ├─▶ common/skills/chinese/SKILL.md: what Step 6 hands it, and the twins it writes
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

gen-skill/README.md
 ├─⇄ gen-skill/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the tools
 ├─ common/skills/check-skill: checks what this skill writes against the same two templates,
 │  so a section either template gains is one that check-skill asks for
 └─ common/templates/AGENTS-tmp.md: its Skills section points an agent that changes a skill to its README.md and skill-writing.md

outputs already written
 └─ the skills written before a template changes keep their old shape,
    until each is brought in line; check-skill reports what differs
```

After a change, do the checks that apply to it:

- `run_skill_checks.py gen-skill`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `/check-skill gen-skill`: each check shows no problem, or you make a decision about each result.
- A run of `/gen-skill` that writes a throwaway skill, then `/check-skill` on that skill: no missing heading and no placeholder left, and `locate.py` gives its `SKILL.md`; the throwaway skill is deleted afterwards.

# Tracked Dependencies

A header quote gives the files that a file depends on.
`depends_on.py check` tells which of these files changed after `depends_on.py record` recorded them.
To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

```
gen-skill/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/references/data-types.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/scripts/depends_on.py
  ─▶ common/scripts/locate.py
  ─▶ common/skills/chinese/SKILL.md
```

If `depends_on.py check` shows one of these files as CHANGED, read the change.
Make SKILL.md and this README.md agree with it, and then record it again with `depends_on.py record`.
