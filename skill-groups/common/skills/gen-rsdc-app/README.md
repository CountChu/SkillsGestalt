# gen-rsdc-app

> [DFD.md](../../references/DFD.md)  `2026-11-26`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-12-02`  `686e306bbbe6`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-12-02`  `ff8cab543ae1`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-12-02`  `52daef7b135d`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-30`  `87ac3bd7f52c`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-30`  `896c1f1afaa3`
> [chinese/SKILL.md](../chinese/SKILL.md)  `2026-12-02`  `75455d28f32a`
> [c4/SKILL.md](../c4/SKILL.md)  `2026-12-02`  `187cdbacf764`
> [depends_on.py](../../scripts/depends_on.py)  `2026-12-02`  `585e08f3cf8b`
> [check_rsdc.py](../../scripts/check_rsdc.py)  `2026-12-02`  `5b2f33a44fd7`
> [embed_views.py](../../scripts/embed_views.py)  `2026-12-01`  `3df754e0ca68`
> [ste-rules.md](../asd-ste/references/ste-rules.md)  `2026-11-27`  `95af3501355c`

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.

The paths in the diagrams are short: `gen-rsdc-app/` is `skill-groups/common/skills/gen-rsdc-app/`, and `common/` is `skill-groups/common/`.
`{app dir}/` is the directory of the app that the prompt names, and `{output dir}/` is the directory where the design pair goes.

# Overview

The gen-rsdc-app skill writes or updates the RSDC of an app and its twin, from the source of the app.
Use it when an app has no RSDC, or when its code changed.
The c4 skill draws the C4 model first, and the chinese skill writes the twin last.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | finds the app and the output directory | config.yaml, the prompt, RSDC-Standard.md, data-types.md, RSDC-App-tmp.md and its twin | step_0.yaml |
| Step 1 - Have c4 Draw the C4 Model | has the c4 skill draw the C4 model of the app | step_0.yaml | the C4 model, step_1.yaml |
| Step 2 - Match the Context Names | gives the people, the external systems, the stores and the software system of the model the names of the RSDC | workspace.dsl, the English half | workspace.dsl, the view files, step_2.yaml |
| Step 3 - Derive the Design Pair from the Source | writes the English half from the source, and checks it | the source of the app, RSDC-App-tmp.md, RSDC-Standard.md | the English half, c4-export/, ste/, step_3.yaml |
| Step 4 - Have chinese Write the Twin | has the chinese skill write the twin | the English half, and to check it again, the C4 model, the STE rules and RSDC-App-tmp.md | the twin, the English half and the checks run again in englishFix-{K}/ (only to correct a defect that the chinese skill reports), rsdc-check-tw.txt, the handoff file, step_4.yaml |

The files in the directory of the skill that a step uses, other than SKILL.md:

- `assets/RSDC-App-tmp.md` — the RSDC template of an app, with its twin

# When the Skill Runs

## Dataflow

It is a DFD in the notation of [DFD.md](../../references/DFD.md).
It also shows a step that reads the data that a subsequent step writes.

The name of each step is the same as its heading, with its number.
Thus, the person or the agent that reads the document knows which step a box identifies.

```mermaid
flowchart TB
    CALLER{{"Caller"}}
    PROMPT>"Prompt"]
    CONFIG[/"config.yaml"/]
    STD[/"RSDC standard"/]
    STER[/"STE rules"/]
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
    RCTW[("Twin check: rsdc-check-tw.txt")]
    STEOUT[("STE check: ste/")]
    FIX[("Checks run again: englishFix-{K}/")]
    STESRC[/"STE sources: ASD-STE100_ISSUE9.pdf, ste-custom"/]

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
    S4 <--> EN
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
    S4 --> RCTW
    STER --> S3
    S3 --> STEOUT
    S4 --> FIX
    C4 --> S4
    STER --> S4
    TMPL --> S4
    TTW --> S0
    STESRC --> S3

    linkStyle 0,1,3,4,5,8,9,10,11,12,13,16,17,18,19,20,21,26,27,28,29,30,31,32,33,36,37,38,39,40,43,44,45,46,47,52,53,54,56,57,58,61,62 stroke:#2563eb,stroke-width:2.5px
```

How to read the diagram:

- A parallelogram is an external input, a flag is one-run data, and a cylinder is a record.
  The external inputs are `config.yaml`, the RSDC standard, `data-types.md`, the STE rules, the design template and its twin, the source in the app dir, the requirements record, and the STE sources, whose fingerprints Step 3 reads.
  The one-run data is the prompt, and the answers of the caller: where the app runs, which the c4 skill asks, the context names, and the commit that the chinese skill offers.
  The records are the step file of each step, the C4 model and the view files, the two halves of the design pair, the keep-English list and the git history that the chinese skill can add to, the exports of the C4 model in `c4-export/` of the Working Dir, what the STE check prints in `ste/`, the checks that Step 4 runs again in `englishFix-{K}/`, the twin check in `rsdc-check-tw.txt`, and the handoff file.
  Step 0 reads `data-types.md` only for its fingerprint, which the design template records.
  Each step also updates the run record, and the diagram does not show this record.
  The diagram also does not show Structurizr local, which the c4 skill opens on the C4 model: it is a server that runs, not data.
  A rounded box is a step.
- A hexagon is a role external to the skill: the caller, a person or a skill that runs this skill, who supplies the prompt and the three answers, and reads the design pair, the C4 model and the handoff file.
- A solid arrow moves data, in the direction in which the data moves.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  All the other arrows are black.
  The prompt goes into `step_0.yaml`, and so does what the template check finds about the RSDC standard, `data-types.md`, the design template and its twin.
  The source and the answer on where the app runs become the C4 model and its view files, and what the c4 skill reports goes into `step_1.yaml`.
  The answer on the context names goes into the C4 model, its view files and `step_2.yaml`, and the names of a design pair that is already there go into `step_2.yaml`.
  The source, the requirements record, the design template, the C4 model, its view files and the context names become the English half, and what Step 3 finds goes into `step_3.yaml`.
  The fingerprints of the STE sources become part of the English half.
  The C4 model goes into the exports that the RSDC Checker writes in `c4-export/`, and what its STE check prints on the English half goes into `ste/`.
  `step_1.yaml`, `step_2.yaml` and `step_3.yaml` go into the handoff file.
  The English half and the template's twin become the twin; a term that the chinese skill keeps English goes into its list, the pair goes into the git history, and what the chinese skill reports goes into `step_4.yaml`.
  What the RSDC Checker prints on the twin goes into `rsdc-check-tw.txt`.
  When the chinese skill reports a defect of the English half, Step 4 corrects the English half, and what the RSDC Checker and its STE check print when they run again goes into `englishFix-{K}/`, and so do the exports of the C4 model.
  Examples are `config.yaml`, the RSDC standard, the STE rules, the inputs in `step_0.yaml`, the view keys in `step_1.yaml`, and the answer to the commit.
- Each record has one writer, but for the C4 model, its view files and the English half.
  The c4 skill writes the C4 model and its view files in Step 1, and Step 2 changes only the name of each element that the user renamed, with the name of the workspace and the title of each view when the software system is renamed, and exports the views again.
  Step 3 writes the English half, and Step 4 corrects it only when the chinese skill reports a defect of it.
  Then Step 4 reads the C4 model, the STE rules and the design template to check the English half again, as Step 3 does.
  The c4 skill keeps that name when it updates the model in a subsequent run.
  Step 1 reads the C4 model that it updates; Step 2 reads the view files that it exports again, to remove each one and to make sure that each view has its file again, and the English half that Step 3 replaces, for its names only; Step 3 reads the English half that it replaces, to tell what is there; Step 4 reads the English half that it corrects, the twin that it updates, the list that it adds to, and the history in which it finds the baseline of the twin and to which it commits.

## Step Purposes

- Step 0 - Warmup
  It settles which app is documented, where its design pair goes, and whether the design template still has the shape of the standard, before the source is read, because a design written to a stale shape follows rules that the standard has since dropped.
- Step 1 - Have c4 Draw the C4 Model
  It has the skill that owns the C4 model draw it from the source of the app, before any part of the design pair is written, because each diagram of the design pair is a view of this model, and a diagram drawn here is a second copy of it.
- Step 2 - Match the Context Names
  It settles with the user the name of each person, each external system, each store and the software system, before the design pair names any of them, because the view `SystemContext` and the Terminology and Artifact Types of the design pair all name them, each embedded view shows the name of the software system, and a name that differs between them is two names for one thing.
- Step 3 - Derive the Design Pair from the Source
  It derives the whole English half from one reading of the source, after Step 2 has settled the names and before the twin is written, because a half derived in parts can describe the code at two different times, and a half derived before the names are settled names its people and systems in words that the C4 model does not use.
- Step 4 - Have chinese Write the Twin
  It has the skill that owns translation write and prove the twin from the English half once that half passes its check, because a twin written in Step 3 is written by hand and skips the parity check that finds a dropped heading, a translated identifier or a shared sentence worded again.

## Files Each Step Uses

**Step 0 runs a script, Step 1 runs none of its own, Step 2 runs structurizr only to export the views again, and Step 3 and Step 4 run scripts only to put in the views, and to record and check what they wrote**, because to compare and record the fingerprints that a document keeps of the files it names, to check a document against the shape of its template and against the C4 model, and to export a view are deterministic, while to derive a design from source code, to draw the boundaries of the components and to settle a name with the user are judgement, and a program asked to derive the design can only say that it did; Step 1 and Step 4 hand the drawing and the translation to the c4 skill and the chinese skill, which run their own scripts.
Each step also runs the step saver, `common/scripts/save_step.py`, but only to record the run.
A program does this fixed write.

```
Step 0 - Warmup
  reads   config.yaml: skillGroups
  reads   the prompt: the app dir, the app name, the output dir, the requirements record or none
  checks  that these exist:
          gen-rsdc-app/assets/RSDC-App-tmp.md and RSDC-App-tmp-tw.md
          common/references/RSDC-Standard.md and data-types.md
          common/skills/asd-ste/references/ste-rules.md
          common/scripts/depends_on.py, check_rsdc.py, embed_views.py and save_step.py
          common/skills/chinese/SKILL.md and common/skills/c4/SKILL.md
  runs    common/scripts/check_rsdc.py --standard --template on gen-rsdc-app/assets/RSDC-App-tmp.md:
          the version and the fingerprints of RSDC-Standard.md and data-types.md
          that the template and RSDC-App-tmp-tw.md record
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
  writes  {app dir}/docs/c4/workspace.dsl: only the names that the user changes, and the name of
          the workspace and the title of each view when the software system is renamed
  runs    structurizr validate and structurizr export, only when a name changed
  writes  the step file: step_2.yaml, with each context name, its id, the name of the C4 model,
          the name of a design pair already there, the name settled, the name of the software
          system and the name settled for it, and whether the views were exported again

Step 3 - Derive the Design Pair from the Source
  reads   the step files: step_0.yaml, step_1.yaml and step_2.yaml
  reads   the source of the app, the requirements record, the design template, the RSDC standard,
          the STE rules, the C4 model and the view files
  writes  {output dir}/{app name}-RSDC.md
  runs    common/scripts/embed_views.py --doc --views: it puts the view files in the English half
  runs    common/scripts/depends_on.py record --target "[[RSDC-App-tmp]]" --config
  runs    common/scripts/depends_on.py record --target "[[ASD-STE100_ISSUE9.pdf]]" --config,
          and again with --target "[[ste-custom]]"
  runs    common/scripts/check_rsdc.py --rsdc --c4 --work-dir --forbid
          ├─ writes the exports of the C4 model in c4-export/ of the Working Dir
          └─ writes what its STE check prints in ste/{app name}-RSDC.txt of the Working Dir
  reads   ste/{app name}-RSDC.txt, and runs check_rsdc.py again after each correction
  writes  the step file: step_3.yaml, with the components, the findings, the defects,
          the views embedded, the verdict and warnings of the RSDC Checker, and the STE
          verdict with steLeft

Step 4 - Have chinese Write the Twin
  runs    /chinese on {output dir}/{app name}-RSDC.md
          ├─ writes {output dir}/{app name}-RSDC-tw.md, and a term into the keep-English list
          └─ commits the pair on the caller's yes
  writes  {output dir}/{app name}-RSDC.md, only when the chinese skill reports a defect of it,
          and then runs common/scripts/check_rsdc.py --rsdc and its STE check on it again, with
          --work-dir englishFix-{K}/ of the Working Dir; save_step.py --next-k gives {K}
  runs    common/scripts/check_rsdc.py --rsdc --tw --keep --forbid
          └─ writes rsdc-check-tw.txt in the Working Dir
  reads   the step files: step_1.yaml, step_2.yaml and step_3.yaml
  writes  the handoff file: handoff/gen-rsdc-app/{yymmdd}.{N}.md
  writes  the step file: step_4.yaml, with what the chinese skill reports, englishFixes and
          the path of the handoff file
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
 ├─▶ common/skills/asd-ste/references/ste-rules.md: the STE rules by which Step 3 writes the English half
 ├─▶ common/scripts/check_rsdc.py: the template check of Step 0, with --standard and --template;
 │     the checks of Step 3 and its options --c4, --work-dir and --forbid;
 │     gen-rsdc-skill and check-rsdc run it too
 ├─▶ common/scripts/depends_on.py: record, which Step 3 runs
 ├─▶ common/scripts/embed_views.py: the {VIEW:<key>} lines that Step 3 writes, and its exit status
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
 └─ common/skills/imp-app: reads the handoff file

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ the design pairs that earlier runs wrote: a change to the template or to Step 3 leaves them
      in the old form until their next run
```

After a change, do the checks that apply to it:

- `run_skill_checks.py gen-rsdc-app`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `/check-skill gen-rsdc-app`: each check shows no problem, or you make a decision about each result.
- Run the skill on a copy of a small app in the temporary directory of the system: make sure that the RSDC Checker gives no `[FAIL]` line on the English half, and that the parity check of the chinese skill gives none on the twin.

# Tracked Dependencies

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
  ─▶ common/scripts/embed_views.py
  ─▶ common/skills/asd-ste/references/ste-rules.md
```

When `depends_on.py check` shows a file as CHANGED, make SKILL.md and this README.md agree with the change.
Then record the file again with `depends_on.py record`.
