# c4

> [DFD.md](../../references/DFD.md)  `2026-11-26`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-11-29`  `09d3f11aa502`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-29`  `3896781eec79`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-29`  `d13d8c3e4c77`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-28`  `ac5c25d06a01`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-28`  `d286787c0562`
> [chinese/SKILL.md](../../skills/chinese/SKILL.md)  `2026-11-28`  `b9bf318ac24f`

This README.md tells about the parts of the c4 skill, and about the files that its [SKILL.md](SKILL.md) depends on.
Each time a skill runs, it reads all of its SKILL.md.
Thus, the parts that a run does not need are in this README.md.
SKILL.md does not have a link to this README.md, thus no run reads it.

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.
[skill-writing.md](../../rules/skill-writing.md) tells how to write the steps of a skill.

The paths in the diagrams are short: `c4/` is `skill-groups/common/skills/c4/`, and `common/` is `skill-groups/common/`.
The Working Dir is `checkpoints/c4/{yymmdd}.{N}/`, and the C4 Dir is the directory that the prompt names after the app, or else `docs/c4/` in the app, or `references/c4/` in a skill.
The skill runs on macOS and Linux only: `open_viewer.py` uses `ps`, `lsof` and a POSIX session for the server.

# Overview

The c4 skill draws the C4 model of an app from its source code, and never from its RSDC.
Use it when an app or a skill needs a new or a changed `workspace.dsl`.
It writes the model in Structurizr DSL, exports its views, and opens them in Structurizr local.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.
The table also gives the task of each step, and the data that it reads and writes:

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | finds the app and the workspace file | config.yaml, the workspace file | previous.dsl, step_0.yaml |
| Step 1 - Read the source into a model | reads the source of the app into a model | c4-modeling-rules.md, the source of the app | model.yaml, step_1.yaml |
| Step 2 - Write the workspace file | writes the model as Structurizr DSL | model.yaml, c4-modeling-rules.md, the workspace file | workspace.dsl, step_2.yaml |
| Step 3 - Get the deployment | asks for the deployment when no source gives it | step_1.yaml, the workspace file | workspace.dsl, step_3.yaml |
| Step 4 - Check the workspace file | checks the workspace file against the model | model.yaml, workspace.dsl | workspace.dsl, step_4.yaml |
| Step 5 - Export the views | exports each view as mermaid | workspace.dsl | the views, step_5.yaml |
| Step 6 - Open the diagrams | opens the diagrams in Structurizr local | the step files | step_6.yaml |

The files in the directory of the skill that a step uses, other than SKILL.md:

- `scripts/check_dsl.py` — the check of the workspace file
- `scripts/open_viewer.py` — starts Structurizr local and opens the diagrams
- `scripts/gate.py` — stops a run on a platform other than macOS and Linux
- `references/c4-modeling-rules.md` — the rules that turn the source into a C4 model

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
    APP[/"source of the app"/]
    RULES[/"c4-modeling-rules.md"/]
    CK0[("Step file: step_0.yaml")]
    PREV[("previous workspace file: previous.dsl")]
    MODEL[("model file: model.yaml")]
    CK1[("Step file: step_1.yaml")]
    ANSWER>"deployment answer"]
    CK2[("Step file: step_2.yaml")]
    DSL[("workspace file: workspace.dsl")]
    CK3[("Step file: step_3.yaml")]
    CHECK[("check.json, *.txt, export/ and previous-export/")]
    CK4[("Step file: step_4.yaml")]
    VIEWS[("view files: views/*.mmd")]
    CK5[("Step file: step_5.yaml")]
    VIEWER[("viewer.json and viewer.log")]
    CK6[("Step file: step_6.yaml")]
    LOCAL{{"Structurizr local"}}
    EMBED{{"A skill that embeds the views"}}

    USER --> PROMPT
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    APP --> S0
    DSL --> S0
    S0 --> CK0
    S0 --> PREV
    CK0 --> S1(["Step 1 - Read the source into a model"])
    APP --> S1
    RULES --> S1
    S1 --> MODEL
    S1 --> CK1
    CK0 --> S2(["Step 2 - Write the workspace file"])
    MODEL --> S2
    RULES --> S2
    S2 <--> DSL
    S2 --> CK2
    CK0 --> S3(["Step 3 - Get the deployment"])
    CK1 --> S3
    RULES --> S3
    USER --> ANSWER
    ANSWER --> S3
    S3 <--> DSL
    S3 --> CK3
    CK0 --> S4(["Step 4 - Check the workspace file"])
    DSL <--> S4
    MODEL --> S4
    PREV --> S4
    S4 --> CHECK
    S4 --> CK4
    CK0 --> S5(["Step 5 - Export the views"])
    CK4 --> S5
    DSL --> S5
    S5 --> VIEWS
    S5 --> CK5
    CK0 --> S6(["Step 6 - Open the diagrams"])
    CK2 --> S6
    CK3 --> S6
    CK4 --> S6
    CK5 --> S6
    S6 --> VIEWER
    S6 --> CK6
    S6 -.-> LOCAL
    DSL --> LOCAL
    LOCAL --> USER
    VIEWS --> EMBED

    linkStyle 0,1,4,5,6,8,10,11,13,15,16,18,20,21,22,23,25,26,27,28,29,31,32,33,34,40,41 stroke:#2563eb,stroke-width:2.5px
```

How to read the diagram:

- A parallelogram is an external input, a flag is one-run data, and a cylinder is a record.
  The records are the step file of each step, the model file, the previous workspace file, the workspace file, the view files, and the other data files in the Working Dir.
  Each step also updates the run record, and the diagram does not show this record.
  A rounded box is a step.
- A hexagon is a role external to the skill: the user, who supplies the prompt and the deployment answer and looks at the diagrams; Structurizr local, which shows the workspace file; and a skill that embeds the view files in an RSDC.
- A solid arrow moves data, in the direction in which the data moves.
  A two-headed arrow is data that one step reads and also writes: Step 2 reads the names and a deployment of an earlier run in the workspace file before it writes the file again, Step 3 adds the deployment that the user gives, and Step 4 corrects the workspace file.
  The workspace file of an earlier run is there when the run starts: Step 0 reads it as it finds it, and copies it into the previous workspace file.
  A dotted arrow moves no data: Step 6 starts Structurizr local.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  Step 2 takes the names of the elements, and a deployment of an earlier run, from the workspace file that it writes again, Step 3 writes the answer of the user into the workspace file, and Step 4 compares the workspace file with the previous workspace file.
  All the other arrows are black.
  Data that only controls how a step operates has a black arrow, although that step writes a record.
  Examples are `config.yaml`, the modeling rules, the app that Step 0 only looks at, and the step files that a step reads for its paths.
  The data that goes to the user, to Structurizr local or to a different skill is also black, because it goes into no record of this skill.

## Step Purposes

Each step, with the same name as its heading in SKILL.md, and its Purpose: the cause to have this step.

- Step 0 - Warmup
  A missing structurizr command or a missing app stops the run before any reading is done, and the Run Number is fixed before a step writes into the Working Dir.
  The previous workspace file is kept here, before Step 2 writes the workspace file again, so a `run step 4` still compares with the version of the run's start.
- Step 1 - Read the source into a model
  A model with a file on each item lets the user see what the source gives before any DSL exists; folded into Step 2, a guess and a fact would look the same in the DSL.
- Step 2 - Write the workspace file
  Writing the DSL is a translation by the modeling rules, separate from reading the source, so a `run step 2` can write the DSL again from the same model.
  It keeps what the user settled in the workspace file that is there: the names, which the user can have made the names of an RSDC, and a deployment of an earlier run.
- Step 3 - Get the deployment
  The deployment is the one part that the source often does not give; asked after the workspace file is written, the step finds it there when an earlier run kept it, and asks the user only when it is missing.
  The answer of the user is a decision, so it goes into the workspace file and never into the model file of Step 1.
- Step 4 - Check the workspace file
  The structurizr parser, not the agent, tells whether the DSL is valid, what each view shows and what changed from the previous workspace file; folded into Step 2, a DSL would be reported as done before anything read it.
- Step 5 - Export the views
  A different skill embeds the views in an RSDC as they are, so they are written from the DSL only after the DSL is valid and each element has its source.
- Step 6 - Open the diagrams
  Starting a server is a side effect that outlives the run, so it comes only after the DSL is valid, and a `run step 6` can open the diagrams again without checking again.

## Files Each Step Uses

This README.md tells one time how the skill obeys the "scripted-versus-not" rule of skill-writing.md:
**Steps 0, 4 and 6 run a script, Step 5 runs the structurizr command, and Steps 1 to 3 do not**, because reading the source into a model, writing the DSL and asking for the deployment need judgment, and checking the platform, checking the DSL, exporting the views and starting the server do not.
Each step also runs the step saver, `common/scripts/save_step.py`, but only to record the run.
A program does this fixed write.

```
Step 0 - Warmup
  reads   config.yaml
  checks  that these exist:
          c4/scripts/check_dsl.py
          c4/scripts/open_viewer.py
          c4/scripts/gate.py
          c4/references/c4-modeling-rules.md
          lsof, the structurizr command and the app
  runs    gate.py: the platform, as gate.md gives it
  reads   whether the app holds a SKILL.md, and the workspace file when it is there
  writes  the previous workspace file: previous.dsl, a copy of the workspace file
  writes  the step file: step_0.yaml

Step 1 - Read the source into a model
  reads   step_0.yaml
  reads   c4-modeling-rules.md: From the Source to a C4 Model
  reads   the source of the app, and never an RSDC or its twin
  writes  the model file: model.yaml
  writes  the step file: step_1.yaml

Step 2 - Write the workspace file
  reads   step_0.yaml and model.yaml
  reads   c4-modeling-rules.md: Writing the DSL
  reads   the workspace file that is there: the names of its elements, whether they have the property source, its deployment environment and the property deployment
  writes  the workspace file: workspace.dsl in the C4 Dir
  writes  the step file: step_2.yaml

Step 3 - Get the deployment
  reads   step_0.yaml and step_1.yaml
  reads   c4-modeling-rules.md: Writing the DSL
  reads   the workspace file: whether it has a deployment environment or the property deployment none
  asks    the user where the app runs, when it has neither
  writes  the answer into the workspace file: a deployment environment and its view, or the property deployment none
  writes  the step file: step_3.yaml

Step 4 - Check the workspace file
  reads   step_0.yaml and model.yaml
  runs    check_dsl.py
          ├─ reads the workspace file, and previous.dsl with --previous
          ├─ runs  structurizr validate, inspect and export -format json, and export -format json on previous.dsl
          └─ writes check.json (with the elements of each view, not_shown, no_source and diff),
                    validate.txt, inspect.txt, export.txt, previous-export.txt,
                    export/workspace.json and previous-export/previous.json
  writes  the workspace file again, for each fix
  writes  the step file: step_4.yaml

Step 5 - Export the views
  reads   step_0.yaml and step_4.yaml
  removes the .mmd files in views/ of the C4 Dir
  runs    structurizr export -format mermaid
          ├─ reads the workspace file
          └─ writes views/structurizr-<key>.mmd in the C4 Dir, one for each view
  writes  the step file: step_5.yaml

Step 6 - Open the diagrams
  reads   step_0.yaml, step_2.yaml, step_3.yaml, step_4.yaml and step_5.yaml
  runs    open_viewer.py
          ├─ reads the process list and the listening ports
          ├─ starts structurizr local on the C4 Dir, when none serves it
          └─ writes viewer.json and viewer.log
  writes  the step file: step_6.yaml
```

No run reads SKILL-tw.md, this README.md or README-tw.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

```
c4/SKILL.md
 ├─⇄ c4/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ c4/README.md and README-tw.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ c4/references/c4-modeling-rules.md and c4-modeling-rules-tw.md
 │     Step 1 reads its section "From the Source to a C4 Model", Steps 2, 3 and 4 its section "Writing the DSL":
 │     a section renamed changes the steps that name it
 ├─⇄ c4/scripts/check_dsl.py
 │     what Step 4 says the script does, its arguments, its exit codes and the keys of check.json,
 │     with no_source and diff
 ├─⇄ c4/scripts/gate.py, gate.md and gate-tw.md
 │     what Step 0 says the Gate does, its rules and their messages, and its exit codes
 │     └─⇄ c4/scripts/test_gate.py: the cases that examine the script
 ├─⇄ c4/scripts/open_viewer.py
 │     what Step 6 says the script does, its arguments, its port range and the keys of viewer.json
 ├─ the model file, model.yaml in the Working Dir of a run: its keys are in DEDICATED TERMINOLOGY,
 │     and Steps 1 to 4 use them, so a key renamed changes those steps
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/run-data-rules.md: the step files, the run record and the Working Dir of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

c4/README.md
 ├─⇄ c4/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 ├─ common/skills/check-skill: checks SKILL.md and this file against the two templates
 └─ the structurizr command: a new version can change the output of validate, inspect or export,
       or the SERVER_PORT and SERVER_ADDRESS that open_viewer.py gives to structurizr local

outputs already written
 └─ docs/c4/workspace.dsl and views/ of each app, references/c4/ of each skill, and each C4 Dir a prompt named:
       a change to the modeling rules leaves them in the old shape until /c4 runs on that app again

the skills that read the outputs
 └─ a skill that embeds the view files in an RSDC, or that compares an RSDC with the workspace file
       by the property source: a change to the file names in views/, to the keys of the views
       or to the property source changes that skill too
```

After a change, do the checks that apply to it:

- `run_skill_checks.py c4`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `/check-skill c4`: each check shows no problem, or you make a decision about each result.
- `/c4` on `InvFinSight` of InvestForge: Step 4 gives `validate: OK` and no `no_source`, Step 5 writes one file for each view, and Step 6 gives a URL that shows the views.
  A second run gives no changes.

# Tracked Dependencies

A header quote gives the files that a file depends on.
`depends_on.py check` tells which of these files changed after `depends_on.py record` recorded them.
To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

```
c4/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/skills/chinese/SKILL.md
```

If `depends_on.py check` shows one of these files as CHANGED, read the change.
Make SKILL.md and this README.md agree with it, and then record it again with `depends_on.py record`.
