# gen-rsdc-skill

> [DFD.md](../../references/DFD.md)  `2026-11-26`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-11-29`  `09d3f11aa502`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-29`  `3896781eec79`
> [report-md-rules.md](../../rules/report-md-rules.md)  `2026-11-27`  `3e108c2d1a4e`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-29`  `d13d8c3e4c77`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-28`  `ac5c25d06a01`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-28`  `d286787c0562`
> [chinese/SKILL.md](../chinese/SKILL.md)  `2026-11-28`  `b9bf318ac24f`
> [c4/SKILL.md](../c4/SKILL.md)  `2026-11-28`  `ea98e2c0ced2`
> [check_rsdc.py](../../scripts/check_rsdc.py)  `2026-11-29`  `f1f7dbef6602`
> [embed_views.py](../../scripts/embed_views.py)  `2026-11-28`  `acf0ffecb8ea`
> [depends_on.py](../../scripts/depends_on.py)  `2026-11-27`  `f23b227b0429`
> [ste-rules.md](../asd-ste/references/ste-rules.md)  `2026-11-27`  `95af3501355c`
> [scan_source.py](../compile-skill/scripts/scan_source.py)  `2026-11-19`  `d3b3632e36a8`
> [SkillCompiler-RSDC.md](../compile-skill/references/SkillCompiler-RSDC.md)  `cited`  `2026-11-28`  `92c1d6289d1f`

This README.md tells about the parts of the gen-rsdc-skill skill, and about the files that its [SKILL.md](SKILL.md) depends on.
Each time a skill runs, it reads all of its SKILL.md.
Thus, the parts that a run does not need are in this README.md.
SKILL.md does not have a link to this README.md, thus no run reads it.

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.
[skill-writing.md](../../rules/skill-writing.md) tells how to write the steps of a skill.

The paths in the diagrams are short: `gen-rsdc-skill/` is `skill-groups/common/skills/gen-rsdc-skill/`, and `common/` is `skill-groups/common/`.
`{target}/` is the directory of the target skill, and `report/` is `{reportDir}/`, the report directory that `config.yaml` gives.

# Overview

The gen-rsdc-skill skill writes the RSDC of a system of skills, and makes the skill cite it.
Use it when the scripts of a skill become a system that needs its own design document.
The c4 skill draws the C4 model, and the user reviews the RSDC before the skill cites it.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.
The table also gives the task of each step, and the data that it reads and writes:

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | finds the target skill and starts the run | config.yaml, the prompt | step_0.yaml |
| Step 1 - Locate the Skill Source and Its RSDC | finds the SKILL.md, the RSDC and their twins | the target skill | step_1.yaml |
| Step 2 - Check the RSDC Template Against the Standard | checks that the template agrees with the standard | RSDC-Standard.md, the template | step_2.yaml |
| Step 3 - Scan the Skill Source | lists the steps of the skill and the programs that they run | the SKILL.md | step_3.yaml |
| Step 4 - Delimit the System | finds which scripts and data are the system | the SKILL.md, the scripts and data of the target | step_4.yaml |
| Step 5 - Have c4 Draw the C4 Model | has the c4 skill draw the C4 model of the system | step_1.yaml | the C4 model, step_5.yaml |
| Step 6 - Match the Context Names | gives the model the names of the RSDC | the C4 model, the RSDC | the C4 model, step_6.yaml |
| Step 7 - Write the RSDC | writes the RSDC from the template | the standard, the template, the STE rules, the scripts, the C4 model | the RSDC, step_7.yaml |
| Step 8 - Review the RSDC | shows the findings of a review to the user, and applies the changes that the user selects | the RSDC | the RSDC, step_8.yaml |
| Step 9 - Check the RSDC | runs the RSDC Checker, and brings the RSDC into STE | the RSDC, the STE output | the RSDC, step_9.yaml |
| Step 10 - Make the Skill Cite the RSDC | makes the SKILL.md and the README.md cite the RSDC | the SKILL.md, the README.md, the RSDC | the SKILL.md, the README.md, step_10.yaml |
| Step 11 - Check the Skill's Citations | checks the citations, and records the RSDC | step_3.yaml, the SKILL.md, the README.md, the RSDC | the corrections, step_11.yaml |
| Step 12 - Write the MD Report | writes the MD report of the run | the step files | the MD report, step_12.yaml |

The files in the directory of the skill that a step uses, other than SKILL.md:

- `assets/RSDC-Skill-System-tmp.md` — the RSDC template of a system of skills, with its twin
- `scripts/gate.py` — records the fingerprints of the guarded files in Step 0, and compares them in Step 12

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
    ANS>"Answers"]
    CONFIG[/"config.yaml"/]
    STD[/"RSDC standard"/]
    STER[/"STE rules"/]
    TMPL[/"RSDC template"/]
    SKTMPL[/"README template"/]
    CODE[/"target scripts and data"/]
    SRC[("Skill Source")]
    RSDC[("RSDC")]
    C4[("C4 model: workspace.dsl")]
    VIEWS[("view files")]
    CK0[("Step file: step_0.yaml")]
    CK1[("Step file: step_1.yaml")]
    CK2[("Step file: step_2.yaml")]
    CK3[("Step file: step_3.yaml")]
    CK4[("Step file: step_4.yaml")]
    CK5[("Step file: step_5.yaml")]
    CK6[("Step file: step_6.yaml")]
    CK7[("Step file: step_7.yaml")]
    CK8[("Step file: step_8.yaml")]
    CK9[("Step file: step_9.yaml")]
    CK10[("Step file: step_10.yaml")]
    CK11[("Step file: step_11.yaml")]
    CK12[("Step file: step_12.yaml")]
    MD[("MD report")]
    DT[/"data-types.md"/]
    EXP[("C4 exports: c4-export/")]
    STEOUT[("STE check: ste/")]
    SKREAD[("Skill README")]

    USER --> PROMPT
    USER --> ANS
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    ANS --> S0
    S0 <--> CK0
    CK0 --> S1(["Step 1 - Locate the Skill Source and Its RSDC"])
    SRC --> S1
    ANS --> S1
    S1 --> CK1
    STD --> S2(["Step 2 - Check the RSDC Template Against the Standard"])
    TMPL --> S2
    S2 --> CK2
    CK1 --> S3[["Step 3 - Scan the Skill Source"]]
    SRC --> S3
    S3 --> CK3
    CK3 --> S4(["Step 4 - Delimit the System"])
    SRC --> S4
    CODE --> S4
    ANS --> S4
    S4 --> CK4
    CK1 --> S5(["Step 5 - Have c4 Draw the C4 Model"])
    CODE --> S5
    ANS --> S5
    S5 <--> C4
    S5 --> VIEWS
    S5 --> CK5
    CK4 --> S6(["Step 6 - Match the Context Names"])
    CK5 --> S6
    RSDC --> S6
    ANS --> S6
    S6 <--> C4
    S6 <--> VIEWS
    S6 --> CK6
    CK4 --> S7(["Step 7 - Write the RSDC"])
    STD --> S7
    TMPL --> S7
    CODE --> S7
    ANS --> S7
    S7 <--> RSDC
    S7 --> CK7
    S8(["Step 8 - Review the RSDC"]) <--> RSDC
    ANS --> S8
    S8 --> CK8
    S9(["Step 9 - Check the RSDC"]) <--> RSDC
    TMPL --> S9
    S9 --> CK9
    S10(["Step 10 - Make the Skill Cite the RSDC"]) <--> SRC
    RSDC --> S10
    SKTMPL --> S10
    ANS --> S10
    S10 --> CK10
    S11[["Step 11 - Check the Skill's Citations"]] <--> SRC
    S11 <--> RSDC
    CK3 --> S11
    TMPL --> S11
    S11 --> CK11
    CK0 --> S12(["Step 12 - Write the MD Report"])
    CK1 --> S12
    CK2 --> S12
    CK3 --> S12
    CK4 --> S12
    CK7 --> S12
    CK8 --> S12
    CK9 --> S12
    CK10 --> S12
    CK11 --> S12
    S12 --> CK12
    S12 <--> MD
    MD --> USER
    RSDC --> USER
    SRC --> USER
    CONFIG --> S7
    CK5 --> S7
    CK6 --> S7
    C4 --> S7
    VIEWS --> S7
    C4 --> S9
    CK5 --> S12
    CK6 --> S12
    C4 --> USER
    RSDC --> S1
    DT --> S2
    S9 --> EXP
    SKREAD --> S1
    S10 <--> SKREAD
    S11 <--> SKREAD
    SKREAD --> USER
    STER --> S7
    S9 <--> STEOUT

    linkStyle 0,1,2,4,5,8,9,10,11,12,14,15,16,17,18,19,20,22,23,24,25,26,27,30,31,32,33,34,36,37,38,39,40,41,42,43,44,46,47,48,49,50,51,52,53,56,57,58,59,60,61,62,63,64,65,66,67,68,74,75,76,78,79,83,85,86,89 stroke:#2563eb,stroke-width:2.5px
```

How to read the diagram:

- A parallelogram is an external input, a flag is one-run data, and a cylinder is a record.
  The external inputs are `config.yaml`, the RSDC standard, `data-types.md`, the STE rules, the RSDC template, the README template, and the target scripts and data.
  The one-run data is the prompt and the Answers.
  The records are the step file of each step, the MD report, the Skill Source, the Skill README, the RSDC, the C4 model and its view files, the exports of the C4 model in `c4-export/` of the Working Dir, and what the STE check prints in `ste/`.
  Step 1 reads the RSDC and the Skill README only to find them and their twins, and Step 2 reads `data-types.md` only for its fingerprint, which the RSDC template records.
  Each step also updates the run record, and the diagram does not show this record.
  The diagram also does not show Structurizr local, which the c4 skill opens on the C4 model: it is a server that runs, not data.
  A rounded box is a step.
- A double-edged box is a step that runs a program of an RSDC system.
  The RSDC of that system gives the data that the program reads and writes.
  Step 3 and Step 11 run the Source Scanner, whose read/write table is in §2.4 *Dataflow* of [SkillCompiler-RSDC](../compile-skill/references/SkillCompiler-RSDC.md), and Step 11 also runs the RSDC Checker.
- A hexagon is a role external to the skill: the user, who supplies the prompt and the Answers, and reads the MD report, the RSDC, the Skill Source and the Skill README.
- A solid arrow moves data, in the direction in which the data moves.
  A two-headed arrow is data that one step reads and also writes.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  All the other arrows are black.
  Data that only controls how a step operates has a black arrow, although that step writes a record.
  Examples are `config.yaml`, the RSDC standard, the STE rules, and the paths that Step 0 and Step 1 resolve.
- The C4 model and its view files have two writers: the c4 skill writes them in Step 5, and Step 6 changes only the names that the user settled, removes the components that the system does not hold, and exports the views again.
  Step 6 reads the view files that it exports again, to remove each one.

## Step Purposes

Each step, with the same name as its heading in SKILL.md, and its Purpose: the cause to have this step.

- Step 0 - Warmup
  It sets the run up: its config, which skill it designs for, a whole run or one step, and the run whose Working Dir each step saves into and whose run record each step updates, thus no subsequent step finds again where its files go.
- Step 1 - Locate the Skill Source and Its RSDC
  It fixes the files that this run designs from and writes into, because a run that guesses writes into the `references/` of a different skill, and each subsequent step checks only the files that it gets.
- Step 2 - Check the RSDC Template Against the Standard
  A program decides, before the system is read or a document is written, whether the RSDC template has the current shape of the standard, because an RSDC written to a shape behind the standard passes the RSDC Checker and still breaks the standard, and a version compared by eye among the checks of Step 0 is one that an agent can miss; a version alone misses a change made under the same version, thus the content is compared too.
- Step 3 - Scan the Skill Source
  A program, not a reading, tells which steps run which programs, because the system is drawn from those programs, and a skill that runs none is best refused before anything is read.
- Step 4 - Delimit the System
  It settles what the RSDC specifies before a line of it is written, because the boundary between the system and the skill shapes each chapter, and to move it afterwards rewrites most of them.
- Step 5 - Have c4 Draw the C4 Model
  It has the skill that owns the C4 model draw it from the source of the programs, before the RSDC is written, because each diagram of the RSDC is a view of this model, and a diagram drawn here is a second copy of it.
- Step 6 - Match the Context Names
  It settles with the user, before the RSDC names anything, the name of each person, each external system and each store, which components of the C4 model the system holds, and the system name of the software system, its workspace and its views, because the view `SystemContext` and the Terminology and Artifact Types of the RSDC all name them, a name that differs between them is two names for one thing, and a component of the model that the RSDC does not have fails the check of Step 9.
- Step 7 - Write the RSDC
  It writes the design itself: the one part of this workflow that is authorship, and the cause to have the skill.
- Step 8 - Review the RSDC
  It finds what only a reader can find, because a draft written from top to bottom repeats its rules and leaves some without consequences, and no program tells a rule from its restatement.
- Step 9 - Check the RSDC
  A program makes sure, after the last edit by hand, of what a program can check: a placeholder or an instruction of the RSDC template left behind, the numbering, the forward references, the parts of the Dataflow, the line styles of the diagrams and the goals table; thus nothing that a reader missed reaches the skill that cites the RSDC.
- Step 10 - Make the Skill Cite the RSDC
  It makes the Skill Source the upper document, because until it cites the RSDC, it keeps its own copies of the rules of the system, and the copies drift.
- Step 11 - Check the Skill's Citations
  It proves that the edited skill still has the structure of a skill and that each citation lands, because a citation of a section that does not exist, or of one in the Design, reads exactly like a correct one.
- Step 12 - Write the MD Report
  It tells the run one time, from what its steps saved, because a report added to step by step has a writer for each section, and a `run step N` that writes the whole report again puts what it ran beside what it only read back, as if one invocation ran each step.

## Files Each Step Uses

This README.md tells one time how the skill obeys the "scripted-versus-not" rule of skill-writing.md:
**Steps 2, 3, 6, 9 and 11 run a script, Steps 0 and 12 run one only for the Gate, Step 7 runs one only to put in the views and to record a header quote, Step 10 runs one only to record a header quote, Steps 1, 4 and 8 do not, and Step 5 hands its work to the c4 skill**, because the scripted steps compare text with fixed rules — a version, the numbering, the citations, a model renamed — which a program checks completely, while the other steps decide what the user meant, where the system ends, what the design says and how a run is told to its reader, which only reading can do; the c4 skill runs its own scripts.
Each step also runs the step saver, `common/scripts/save_step.py`, but only to record the run.
A program does this fixed write.

Step N writes `step_{N}.yaml`, and no other step changes it.
Each step file can also have the key `stopped`, when that step stopped the skill.

```
Step 0 - Warmup
  reads   config.yaml: reportDir, skillGroups
  reads   the prompt: the target skill, and run step N
  checks  that these exist:
          common/references/RSDC-Standard.md and data-types.md
          common/templates/README-tmp.md
          gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md and RSDC-Skill-System-tmp-tw.md
          common/scripts/check_rsdc.py
          common/skills/compile-skill/scripts/scan_source.py
          common/skills/c4/SKILL.md
  reads   checkpoints/gen-rsdc-skill/*/step_0.yaml, for a run step N
  runs    gen-rsdc-skill/scripts/gate.py --record: the fingerprints of the guarded files, as gate.md gives them
  writes  the step file: step_0.yaml: runNumber, targetSkill, runStep, checkpointDir, mdReport, fingerprints

Step 1 - Locate the Skill Source and Its RSDC
  reads   the step file: step_0.yaml
  reads   {target}/SKILL.md: its frontmatter
  reads   {target}/references/: the RSDC, and the twins
  reads   {target}/: SKILL-tw.md, README.md and README-tw.md, whether they exist
  writes  the step file: step_1.yaml: skillSource, rsdc, skillTwin, skillReadme, readmeTwin, rsdcTwin

Step 2 - Check the RSDC Template Against the Standard
  runs    common/scripts/check_rsdc.py --standard
          └─ reads the RSDC standard, data-types.md, and the RSDC template and its twin
  writes  the step file: step_2.yaml: standardVersion, templateVersion, twinVersion, pins, exitStatus

Step 3 - Scan the Skill Source
  reads   the step file: step_1.yaml
  runs    common/skills/compile-skill/scripts/scan_source.py --file
          └─ reads the Skill Source, and prints the step inventory
  writes  the step file: step_3.yaml: exitStatus, stepInventory

Step 4 - Delimit the System
  reads   the step file: step_3.yaml
  reads   the Skill Source, and the target scripts and data, whole
  writes  the step file: step_4.yaml: delimitation, corrections, disagreements

Step 5 - Have c4 Draw the C4 Model
  reads   the step file: step_1.yaml
  runs    /c4 on the directory of the Skill Source
          ├─ writes {target}/references/c4/workspace.dsl and views/
          └─ opens Structurizr local on it, and leaves it running
  writes  the step file: step_5.yaml: c4Run, c4Model, viewFiles, views, deployment, structurizr

Step 6 - Match the Context Names
  reads   the step files: step_4.yaml and step_5.yaml, and step_1.yaml for the RSDC
  reads   the C4 model, and the names of the RSDC when it exists
  writes  the C4 model: the system name, the names that the user changes, the components removed
  runs    structurizr validate and structurizr export, only when the C4 model changed
  writes  the step file: step_6.yaml: contextNames, systemName, removed, exported

Step 7 - Write the RSDC
  reads   the step files: step_4.yaml, step_5.yaml and step_6.yaml
  reads   the RSDC standard, the RSDC template, the STE rules, the target scripts and data, the C4 model
          and the view files
  writes  {target}/references/<system name>-RSDC.md
  runs    common/scripts/embed_views.py --doc --views: it puts the view files in the RSDC
  runs    common/scripts/depends_on.py record --target "[[RSDC-Skill-System-tmp]]" --config
  runs    common/scripts/depends_on.py record --target "[[ASD-STE100_ISSUE9.pdf]]" --config,
          and again with --target "[[ste-custom]]"
  writes  the step file: step_7.yaml: rsdc, lines, outcome, templateRecorded, views

Step 8 - Review the RSDC
  reads   the RSDC
  writes  the RSDC: the changes that the user chooses
  writes  the step file: step_8.yaml: findings, applied, lines

Step 9 - Check the RSDC
  runs    common/scripts/check_rsdc.py --rsdc --skill-name --c4 --work-dir
          ├─ reads the RSDC, the RSDC template and the C4 model
          ├─ writes the exports of the C4 model in c4-export/ of the Working Dir
          └─ writes what its STE check prints in ste/<system name>-RSDC.txt of the Working Dir
  reads   ste/<system name>-RSDC.txt
  writes  the RSDC: the corrections of each [FAIL], and of each STE finding
  writes  the step file: step_9.yaml: verdict, runs, warningsLeft, ste, steLeft

Step 10 - Make the Skill Cite the RSDC
  reads   the Skill Source, the Skill README when it exists, chapters 1 and 2 of the RSDC,
          and the README template
  writes  the Skill Source: the citations, and the parts that the system now owns removed
  writes  the Skill README: its ## Dataflow, or the whole file from the README template
          when the target skill has none, with what the Skill Source held of it
  runs    common/scripts/depends_on.py record, on a Skill README that it writes whole
  writes  the step file: step_10.yaml: changes, readmeWritten, findings, applied

Step 11 - Check the Skill's Citations
  reads   the step file: step_3.yaml
  runs    common/skills/compile-skill/scripts/scan_source.py --file
  runs    common/scripts/check_rsdc.py --rsdc --skill
  runs    common/scripts/depends_on.py record --target "[[<system name>-RSDC]]" --cited
  writes  the Skill Source, the Skill README and the RSDC: the corrections of each [FAIL],
          and the contracts added
  writes  the step file: step_11.yaml: scannerVerdict, inventoryMatches, checkerVerdict, runs,
          contractsAdded, dependencyRecorded

Step 12 - Write the MD Report
  reads   the step files of the run, and the MD report for a run step N
  runs    gen-rsdc-skill/scripts/gate.py --compare: the fingerprints of step_0.yaml against the files now
  writes  the MD report: report/gen-rsdc-skill/gen-rsdc-skill-{target}-{yymmdd}.{N}.md
  writes  the step file: step_12.yaml: mdReport, sections
```

No run reads SKILL-tw.md, this README.md or README-tw.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

```
gen-rsdc-skill/SKILL.md
 ├─⇄ gen-rsdc-skill/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ gen-rsdc-skill/README.md and README-tw.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ gen-rsdc-skill/scripts/gate.py, gate.md and gate-tw.md
 │     what Steps 0 and 12 say the Gate does, the files it guards, its messages and its exit codes
 │     └─⇄ gen-rsdc-skill/scripts/test_gate.py: the cases that examine the script
 ├─⇄ gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md and RSDC-Skill-System-tmp-tw.md
 │     the sections that Step 7 writes; the template records the RSDC standard, which Step 2 checks
 │     └─▶ common/references/RSDC-Standard.md and data-types.md
 ├─⇄ common/scripts/check_rsdc.py: the checks of Step 2, Step 9 and Step 11, and their exit status;
 │     --skill reads the Dataflow from the README.md beside the SKILL.md that Step 10 edits;
 │     gen-rsdc-app and check-rsdc run it too
 ├─▶ common/skills/asd-ste/references/ste-rules.md: the STE rules by which the skill writes the RSDC
 ├─▶ common/skills/compile-skill/scripts/scan_source.py: the step inventory and the exit status
 │     of Step 3 and Step 11; this README.md records SkillCompiler-RSDC.md, which its Dataflow cites
 ├─▶ common/scripts/depends_on.py: record, which Step 7 and Step 11 run
 ├─▶ common/scripts/embed_views.py: the {VIEW:<key>} lines that Step 7 writes, and its exit status
 ├─▶ common/skills/c4/SKILL.md: the C4 model, the view files and Structurizr local that Step 5
 │     gets, and the export that Step 6 does as the c4 skill does it
 ├─▶ common/skills/chinese/SKILL.md: the RSDC twin and the SKILL twin, which this skill leaves stale
 ├─▶ common/templates/README-tmp.md: the README.md that Step 10 writes in the target skill,
 │     and the ## Dataflow that it draws there
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/report-md-rules.md: the MD report's header and shape
 ├─▶ common/rules/run-data-rules.md: the step files, the run record and the Working Dir of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

gen-rsdc-skill/README.md
 ├─⇄ gen-rsdc-skill/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ the RSDCs and the edited target skills that earlier runs wrote: a change to the template,
      to Step 7 or to Step 10 leaves them in the old form until their next run; a target skill
      that a run before 2026-11-19 edited keeps a # Dataflow in its SKILL.md, which
      check_rsdc.py --skill fails
```

After a change, do the checks that apply to it:

- `run_skill_checks.py gen-rsdc-skill`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `/check-skill gen-rsdc-skill`: each check shows no problem, or you make a decision about each result.
- Run the skill on a copy of a small skill that runs one script, in the temporary directory of the system: make sure that Step 9 and Step 11 give no `[FAIL]` line.

# Tracked Dependencies

A header quote gives the files that a file depends on.
`depends_on.py check` tells which of these files changed after `depends_on.py record` recorded them.
To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

```
gen-rsdc-skill/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/report-md-rules.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/skills/chinese/SKILL.md
  ─▶ common/skills/c4/SKILL.md
  ─▶ common/scripts/check_rsdc.py
  ─▶ common/scripts/embed_views.py
  ─▶ common/scripts/depends_on.py
  ─▶ common/skills/asd-ste/references/ste-rules.md
  ─▶ common/skills/compile-skill/scripts/scan_source.py
  ─▶ common/skills/compile-skill/references/SkillCompiler-RSDC.md, the sections that the Dataflow cites
```

If `depends_on.py check` shows one of these files as CHANGED, read the change.
Make SKILL.md and this README.md agree with it, and then record it again with `depends_on.py record`.
