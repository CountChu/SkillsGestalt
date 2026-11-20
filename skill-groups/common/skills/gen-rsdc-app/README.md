# gen-rsdc-app

> [DFD.md](../../references/DFD.md)  `2026-11-19`  `f56fa30aed3c`
> [md-style.md](../../rules/md-style.md)  `2026-11-19`  `639a95083dd2`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-19`  `6481aa909f83`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-19`  `ea531d6111dc`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-19`  `a9b7c9c0176e`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-19`  `1e7522f7a2b1`
> [chinese/SKILL.md](../chinese/SKILL.md)  `2026-11-19`  `f8b850e8c038`
> [c4/SKILL.md](../c4/SKILL.md)  `2026-11-19`  `27ad1a84b385`
> [depends_on.py](../../scripts/depends_on.py)  `2026-11-19`  `55b7607994bd`
> [check_rsdc.py](../../scripts/check_rsdc.py)  `2026-11-19`  `6de66c784fed`

This README.md tells about the parts of the gen-rsdc-app skill, and about the files that its [SKILL.md](SKILL.md) depends on.
Each time a skill runs, it reads all of its SKILL.md.
Thus, the parts that a run does not need are in this README.md.
SKILL.md does not have a link to this README.md, thus no run reads it.

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.
[skill-writing.md](../../rules/skill-writing.md) tells how to write the steps of a skill.

The paths in the diagrams are short: `gen-rsdc-app/` is `skill-groups/common/skills/gen-rsdc-app/`, and `common/` is `skill-groups/common/`.
`{app dir}/` is the directory of the app that the prompt names, and `{output dir}/` is the directory where the design pair goes.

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
    CALLER{{"Caller"}}
    PROMPT>"Prompt"]
    CONFIG[/"config.yaml"/]
    STD[/"RSDC standard"/]
    TMPL[/"design template"/]
    TTW[/"design template's twin"/]
    SRC[/"app source"/]
    REQ[/"requirements record"/]
    CK0[("Step file: step_0.yaml")]
    ADEP>"Answer on where the app runs"]
    C4[("C4 model: workspace.dsl")]
    VIEWS[("view files")]
    CK1[("Step file: step_1.yaml")]
    ANAME>"Answer on the context names"]
    CK2[("Step file: step_2.yaml")]
    EN[("{app name}-RSDC.md")]
    CK3[("Step file: step_3.yaml")]
    ANSWER>"Answer to the commit"]
    TW[("{app name}-RSDC-tw.md")]
    KEEP[("keep-English list")]
    GIT[("git history")]
    CK4[("Step file: step_4.yaml")]
    HAND[("Handoff file: {yymmdd}.{N}.md")]
    DT[/"data-types.md"/]
    EXP[("C4 exports: c4-export/")]

    CALLER --> PROMPT
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    STD --> S0
    TMPL --> S0
    S0 --> CK0
    CK0 --> S1(["Step 1 - Have c4 Draw the C4 Model"])
    CONFIG --> S1
    SRC --> S1
    CALLER --> ADEP
    ADEP --> S1
    S1 <--> C4
    S1 --> VIEWS
    S1 --> CK1
    CK0 --> S2(["Step 2 - Match the Context Names"])
    CK1 --> S2
    EN --> S2
    CALLER --> ANAME
    ANAME --> S2
    S2 <--> C4
    S2 <--> VIEWS
    S2 --> CK2
    CK0 --> S3(["Step 3 - Derive the Design Pair from the Source"])
    CONFIG --> S3
    STD --> S3
    CK1 --> S3
    CK2 --> S3
    SRC --> S3
    REQ --> S3
    TMPL --> S3
    C4 --> S3
    VIEWS --> S3
    S3 <--> EN
    S3 --> CK3
    CK0 --> S4(["Step 4 - Have chinese Write the Twin"])
    CONFIG --> S4
    EN --> S4
    TTW --> S4
    CK1 --> S4
    CK2 --> S4
    CK3 --> S4
    CALLER --> ANSWER
    ANSWER --> S4
    S4 <--> TW
    S4 <--> KEEP
    S4 <--> GIT
    S4 --> CK4
    S4 --> HAND
    HAND --> CALLER
    EN --> CALLER
    TW --> CALLER
    C4 --> CALLER
    DT --> S0
    S3 --> EXP

    linkStyle 1,5,8,10,11,12,13,18,19,20,21,26,27,28,29,30,31,32,33,36,37,38,39,40,43,44,45,46,47,53 stroke:#2563eb,stroke-width:2.5px
```

How to read the diagram:

- A parallelogram is an external input, a flag is one-run data, and a cylinder is a record.
  The external inputs are `config.yaml`, the RSDC standard, `data-types.md`, the design template and its twin, the source in the app dir, and the requirements record.
  The one-run data is the prompt, and the answers of the caller: where the app runs, which the c4 skill asks, the context names, and the commit that the chinese skill offers.
  The records are the step file of each step, the C4 model and the view files, the two halves of the design pair, the keep-English list and the git history that the chinese skill can add to, the exports of the C4 model in `c4-export/` of the Working Dir, and the handoff file.
  Step 0 reads `data-types.md` only for its fingerprint, which the design template records.
  Each step also adds its time and model to the run record, and the diagram does not show this record.
  The diagram also does not show Structurizr local, which the c4 skill opens on the C4 model: it is a server that runs, not data.
  A rounded box is a step.
- A hexagon is a role external to the skill: the caller, a person or a skill that runs this skill, who supplies the prompt and the three answers, and reads the design pair, the C4 model and the handoff file.
- A solid arrow moves data, in the direction in which the data moves.
  A two-headed arrow is data that one step reads and also writes.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  All the other arrows are black.
  The prompt goes into `step_0.yaml`.
  The source and the answer on where the app runs become the C4 model and its view files, and what the c4 skill reports goes into `step_1.yaml`.
  The answer on the context names goes into the C4 model, its view files and `step_2.yaml`.
  The source, the requirements record, the design template, the C4 model, its view files and the context names become the English half, and what Step 3 finds goes into `step_3.yaml`.
  The C4 model goes into the exports that the RSDC Checker writes in `c4-export/`.
  `step_1.yaml`, `step_2.yaml` and `step_3.yaml` go into the handoff file.
  The English half and the template's twin become the twin; a term that the chinese skill keeps English goes into its list, the pair goes into the git history, and what the chinese skill reports goes into `step_4.yaml`.
  Data that only controls how a step operates has a black arrow, although that step writes a record.
  Examples are `config.yaml`, the RSDC standard, the inputs in `step_0.yaml`, the view keys in `step_1.yaml`, the names of a design pair that is already there, and the answer to the commit.
- Each record has one writer, but for the C4 model and its view files: the c4 skill writes them in Step 1, and Step 2 changes only the name of each element that the user renamed, and exports the views again.
  The c4 skill keeps that name when it updates the model in a subsequent run.
  Step 1 reads the C4 model that it updates; Step 2 reads the view files that it exports again, to remove each one and to make sure that each view has its file again, and the English half that Step 3 replaces, for its names only; Step 3 reads the English half that it replaces, to tell what is there; Step 4 reads the twin that it updates, the list that it adds to, and the history in which it finds the baseline of the twin and to which it commits.

## Step Purposes

Each step, with the same name as its heading in SKILL.md, and its Purpose: the cause to have this step.

- Step 0 - Warmup
  It settles which app is documented, where its design pair goes, and whether the design template still has the shape of the standard, before the source is read, because a design written to a stale shape follows rules that the standard has since dropped.
- Step 1 - Have c4 Draw the C4 Model
  It has the skill that owns the C4 model draw it from the source of the app, before any part of the design pair is written, because each diagram of the design pair is a view of this model, and a diagram drawn here is a second copy of it.
- Step 2 - Match the Context Names
  It settles with the user the name of each person and each external system, before the design pair names any of them, because the view `SystemContext` and the Terminology and Artifact Types of the design pair all name them, and a name that differs between them is two names for one thing.
- Step 3 - Derive the Design Pair from the Source
  It writes what the app is, derived from the app and not from what was asked: the point at which an app stops being a conversation and becomes something that a subsequent reader can check it against.
- Step 4 - Have chinese Write the Twin
  It has the skill that owns translation write and prove the twin from the English half once that half passes its check, because a twin written in Step 3 is written by hand and skips the parity check that finds a dropped heading, a translated identifier or a shared sentence worded again.

## Files Each Step Uses

This README.md tells one time how the skill obeys the "scripted-versus-not" rule of skill-writing.md:
**Step 0 runs a script, Step 1 and Step 4 run none of their own, Step 2 runs structurizr only to export the views again, and Step 3 runs scripts only to record and check what it wrote**, because to compare and record the fingerprints that a document keeps of the files it names, to check a document against the shape of its template and against the C4 model, and to export a view are deterministic, while to derive a design from source code, to draw the boundaries of the components and to settle a name with the user are judgement, and a program asked to derive the design can only say that it did; Step 1 and Step 4 hand their work to the c4 skill and the chinese skill, which run their own scripts.

```
Step 0 - Warmup
  reads   config.yaml: skillGroups
  reads   the prompt: the app dir, the app name, the output dir, the requirements record or none
  checks  that these exist:
          gen-rsdc-app/assets/RSDC-App-tmp.md and RSDC-App-tmp-tw.md
          common/references/RSDC-Standard.md and data-types.md
          common/scripts/depends_on.py and check_rsdc.py
          common/skills/chinese/SKILL.md and common/skills/c4/SKILL.md
  reads   common/references/RSDC-Standard.md: its version
  runs    common/scripts/depends_on.py check on gen-rsdc-app/assets/RSDC-App-tmp.md
  writes  the step file: step_0.yaml, with the app dir, the app name, the output dir,
          the requirements record or none, and the template check

Step 1 - Have c4 Draw the C4 Model
  reads   the step file: step_0.yaml
  runs    /c4 on the app dir
          ├─ reads the source of the app, and asks where the app runs when nothing gives it
          ├─ writes {app dir}/docs/c4/workspace.dsl and views/
          └─ opens Structurizr local on it, and leaves it running
  writes  the step file: step_1.yaml, with the Run Number of the c4 run, the paths of the C4 model
          and the view files, the key and file of each view, where the deployment comes from,
          and the URL and PID of Structurizr local

Step 2 - Match the Context Names
  reads   the step files: step_0.yaml and step_1.yaml
  reads   {app dir}/docs/c4/workspace.dsl, and the English half already in the output dir, for its names
  writes  {app dir}/docs/c4/workspace.dsl: only the names that the user changes
  runs    structurizr validate and structurizr export, only when a name changed
  writes  the step file: step_2.yaml, with each context name, its id, the name of the C4 model,
          the name of a design pair already there, the name settled, and whether the views
          were exported again

Step 3 - Derive the Design Pair from the Source
  reads   the step files: step_0.yaml, step_1.yaml and step_2.yaml
  reads   the source of the app, the requirements record, the design template, the RSDC standard,
          the C4 model and the view files
  writes  {output dir}/{app name}-RSDC.md
  runs    common/scripts/depends_on.py record --target "[[RSDC-App-tmp]]" --config
  runs    common/scripts/check_rsdc.py --rsdc --c4 --work-dir
          └─ writes the exports of the C4 model in c4-export/ of the Working Dir
  writes  the step file: step_3.yaml, with the components, the findings, the defects,
          the views embedded, and the verdict and warnings of the RSDC Checker

Step 4 - Have chinese Write the Twin
  runs    /chinese on {output dir}/{app name}-RSDC.md
          ├─ writes {output dir}/{app name}-RSDC-tw.md, and a term into the keep-English list
          └─ commits the pair on the caller's yes
  reads   the step files: step_1.yaml, step_2.yaml and step_3.yaml
  writes  the handoff file: handoff/gen-rsdc-app/{yymmdd}.{N}.md
  writes  the step file: step_4.yaml, with what the chinese skill reports and the path of
          the handoff file
```

No run reads SKILL-tw.md, this README.md or README-tw.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

```
gen-rsdc-app/SKILL.md
 ├─⇄ gen-rsdc-app/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ gen-rsdc-app/README.md and README-tw.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ gen-rsdc-app/assets/RSDC-App-tmp.md and RSDC-App-tmp-tw.md
 │     the sections that Step 3 writes, and the mermaid blocks that it embeds the views in;
 │     the template records the RSDC standard, which Step 0 checks
 │     └─▶ common/references/RSDC-Standard.md and data-types.md
 ├─▶ common/scripts/check_rsdc.py: the checks of Step 3 and its options --c4 and --work-dir;
 │     gen-rsdc-skill and check-rsdc run it too
 ├─▶ common/scripts/depends_on.py: check, which Step 0 runs, and record, which Step 3 runs
 ├─▶ common/skills/c4/SKILL.md: the C4 model, the view files and Structurizr local that Step 1
 │     gets, and the export that Step 2 does as the c4 skill does it
 ├─▶ common/skills/chinese/SKILL.md: the twin, the parity check and the commit of Step 4
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/run-data-rules.md: the step files, the run record, the Working Dir and the handoff file of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

gen-rsdc-app/README.md
 ├─⇄ gen-rsdc-app/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the skills that use this skill
 ├─ common/skills/imp-app: reads the handoff file
 └─ common/skills/gen-imp-app: records this SKILL.md in its README.md

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ the design pairs that earlier runs wrote: a change to the template or to Step 3 leaves them
      in the old form until their next run
```

After a change, do the checks that apply to it:

- `check_parity.py` for SKILL.md with SKILL-tw.md, and for README.md with README-tw.md: the two checks show no `[FAIL]` line.
- `depends_on.py check` on this README.md: it gives UNCHANGED for each file in the header quote, or you read the change and record the file again.
- `/check-skill gen-rsdc-app`: each check shows no problem, or you make a decision about each result.
- Run the skill on a copy of a small app in the temporary directory of the system: make sure that the RSDC Checker gives no `[FAIL]` line on the English half, and that the parity check of the chinese skill gives none on the twin.

# Tracked Dependencies

A header quote gives the files that a file depends on.
`depends_on.py check` tells which of these files changed after `depends_on.py record` recorded them.
To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

```
gen-rsdc-app/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/skills/chinese/SKILL.md
  ─▶ common/skills/c4/SKILL.md
  ─▶ common/scripts/depends_on.py
  ─▶ common/scripts/check_rsdc.py
```

If `depends_on.py check` shows one of these files as CHANGED, read the change.
Make SKILL.md and this README.md agree with it, and then record it again with `depends_on.py record`.
