# gen-imp-app

> [DFD.md](../../references/DFD.md)  `2026-11-19`  `f56fa30aed3c`
> [md-style.md](../../rules/md-style.md)  `2026-11-18`  `639a95083dd2`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-18`  `6481aa909f83`
> [report-md-rules.md](../../rules/report-md-rules.md)  `2026-11-18`  `334c73d8f31e`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-19`  `ea531d6111dc`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-18`  `a9b7c9c0176e`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-19`  `1e7522f7a2b1`
> [gen-rsdc-app/SKILL.md](../gen-rsdc-app/SKILL.md)  `2026-11-19`  `e6c15a8781bf`
> [RSDC-Standard.md](../../references/RSDC-Standard.md)  `2026-11-18`  `cfc7079a7135`

This README.md tells about the parts of the gen-imp-app skill, and about the files that its [SKILL.md](SKILL.md) depends on.
Each time a skill runs, it reads all of its SKILL.md.
Thus, the parts that a run does not need are in this README.md.
SKILL.md does not have a link to this README.md, thus no run reads it.

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.
[skill-writing.md](../../rules/skill-writing.md) tells how to write the steps of a skill.

The paths in the diagrams are short: `gen-imp-app/` is `skill-groups/common/skills/gen-imp-app/`, and `common/` is `skill-groups/common/`.
`wiki/` is `{wikiDir}/`, the Obsidian vault that `config.yaml` gives, `WD/` is the Working Dir of a run, `checkpoints/gen-imp-app/{yymmdd}.{N}/`, and `imp-app/` is the owner skill root, `{skillGroups.<group>}/skills/imp-{app}/`.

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
    NOTES[/"Referenced notes: wiki/write-note/*.md"/]
    TMPL[/"SKILL and README templates: common/templates/SKILL-tmp.md and README-tmp.md"/]
    SESSION>"Paths of the run: the JSON of resolve_session.py"]
    CK0[("Step file: WD/step_0.yaml")]
    CK1[("Step file: WD/step_1.yaml")]
    CK2[("Step file: WD/step_2.yaml")]
    CK3[("Step file: WD/step_3.yaml")]
    APPDIR[("App dir: artifacts/app-app/")]
    MD1[("MD report: First Cut")]
    MD2[("MD report: Iterations")]
    MD3[("MD report: Handoff")]
    HANDOFF[("Handoff file: handoff/gen-imp-app/yymmdd.N.md")]
    RSDCHO[("Handoff file of gen-rsdc-app: handoff/gen-rsdc-app/yymmdd.N.md")]
    DESIGN[("Design pair: imp-app/references/App-RSDC.md and its twin")]
    WIRE[("Wireframe pair: imp-app/references/Wireframe.md and its twin")]
    OWNER[("Owner skill: imp-app/ SKILL.md, SKILL-tw.md, README.md, README-tw.md, source, build_app.py, config.yaml")]
    CHECK[("WD/owner-skill-check.json")]

    USER --> PROMPT
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    S0 <--> CK0
    S0 --> SESSION
    SESSION --> S1(["Step 1 - Vibe-code the first cut"])
    SESSION --> S2(["Step 2 - Iterate until the app is right"])
    SESSION --> S3(["Step 3 - Reverse-engineer the app into imp-{app}"])
    CK0 --> S1
    NOTES --> S1
    S1 --> USER
    USER --> S1
    S1 --> APPDIR
    S1 --> CK1
    S1 --> MD1
    CK0 --> S2
    CK1 --> S2
    S2 <--> CK2
    S2 <--> APPDIR
    S2 <--> MD2
    USER --> S2
    CK0 --> S3
    CK1 --> S3
    CK2 --> S3
    S3 <--> APPDIR
    TMPL --> S3
    USER --> S3
    S3 --> HANDOFF
    S3 --> RSDCHO
    S3 --> DESIGN
    S3 --> WIRE
    S3 --> OWNER
    S3 --> CHECK
    S3 --> CK3
    S3 --> MD3
    MD1 --> USER
    MD2 --> USER
    MD3 --> USER
    APPDIR --> S1

    linkStyle 0,1,3,8,9,12,13,14,15,16,17,18,19,21,22,23,24,25,27,28,29,30,31,32,33,34 stroke:#2563eb,stroke-width:2.5px
```

How to read the diagram:

- A parallelogram is an external input, a flag is one-run data, and a cylinder is a record.
  The records are the step file of each step, the section of each step in the MD report, the app dir, the two handoff files, the documents of the owner skill, and the result of the owner-skill checker.
  Each step also adds its time and model to the run record, and the diagram does not show this record.
  The probes that prove each change in Step 1 and Step 2 are temporary files in the Working Dir, and the diagram does not show them.
  A rounded box is a step.
- A hexagon is a role external to the skill: the user, who supplies the prompt of each invocation, agrees what the app is for in Step 1, says in Step 2 when the app is right, and answers in Step 3 whether to commit the design pair.
- A solid arrow moves data, in the direction in which the data moves.
  A two-headed arrow is data that one step reads and also writes.
  Step 1 first makes sure that the app dir is not there, and asks the user when it is, then writes it; Step 2 changes it in each round, and Step 3 reads its source, moves the source into the owner skill, and has the builder make the app dir again from it.
  Each round of Step 2 reads `step_2.yaml` and its section of the MD report, and adds its own round to them.
  On Step 2 and Step 3, Step 0 reads the `step_0.yaml` of the run that it reopens, and writes it whole again.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  All the other arrows are black.
  Data that only controls how a step operates has a black arrow, although that step writes a record.
  Examples are `config.yaml`, the paths of the run, and the answers of the user.
- Step 3 runs gen-rsdc-app by name, and the diagram shows what gen-rsdc-app writes as writes of Step 3: the design pair and its handoff file, which Step 3 then reads.
- Each invocation runs Step 0 and one of the other steps, thus the step files carry the data of one invocation to the next.

## Step Purposes

Each step, with the same name as its heading in SKILL.md, and its Purpose: the cause to have this step.

- Step 0 - Warmup
  It settles the app, the step and the run before anything is written, thus two invocations of one run always open the same Working Dir and the same run record.
- Step 1 - Vibe-code the first cut
  It writes the first cut in the fixed shape and proves it, thus each later round changes an app that already runs as a whole, from both of its entry points.
- Step 2 - Iterate until the app is right
  Each change is one round with its own proof and its own entry in the prompt log, thus the log that Step 3 hands on records why the app is as it is, one request at a time.
- Step 3 - Reverse-engineer the app into imp-{app}
  It is the only step that ends vibe coding: it moves the source into the owner skill and writes the documents and the builder from it, thus after it one editable copy of the app is left, and the app changes only through the owner skill.

## Files Each Step Uses

This README.md tells one time how the skill obeys the "scripted-versus-not" rule of skill-writing.md:
**Step 0 and Step 3 run a script, and Step 1 and Step 2 do not**, because finding the run and checking what Step 3 wrote are deterministic, while writing and changing the app from a brief, and writing a design and a skill from the source, are judgement.

```
Step 0 - Warmup
  reads   config.yaml: wikiDir, vaultName, skillGroups
  reads   the prompt: the app dir name, the step, the brief and the Run Number
  checks  that these exist:
          gen-imp-app/scripts/resolve_session.py
          gen-imp-app/scripts/check_owner_skill.py
          common/skills/gen-rsdc-app/SKILL.md
  runs    resolve_session.py --app --step [--run]
          ├─ reads the run records and the step_0.yaml of the runs of the app
          ├─ writes the Working Dir and the run record of a new run, on Step 1
          └─ writes the paths of the run to stdout
  writes  the step file: step_0.yaml

Step 1 - Vibe-code the first cut
  reads   the step file: step_0.yaml
  reads   the referenced notes under wiki/write-note/
  checks  that the app dir is not there yet, or asks the user
  writes  the app dir: server.js, app.js, scripts/, public/, app.config.json, start.cmd, README.txt
  writes  the step file: step_1.yaml (the first entry of the prompt log)
  writes  the MD report: First Cut

Step 2 - Iterate until the app is right
  reads   the step files: step_0.yaml and step_1.yaml
  reads   step_2.yaml and the Iterations section, and adds one round to each
  reads   the app dir, and changes it
  writes  the step file: step_2.yaml

Step 3 - Reverse-engineer the app into imp-{app}
  reads   the step files: step_0.yaml, step_1.yaml and step_2.yaml
  reads   the source of the app dir
  writes  the handoff file: handoff/gen-imp-app/{yymmdd}.{N}.md
  runs    /gen-rsdc-app, which writes the design pair and its own handoff file
  reads   the handoff file of gen-rsdc-app
  reads   the page of the running app: the wireframe pair
  reads   common/templates/SKILL-tmp.md and README-tmp.md
  writes  the owner skill: SKILL.md, SKILL-tw.md, server/, scripts/, build_app.py, config.yaml
  writes  the README pair of the owner skill: README.md and README-tw.md, with the prompt log under # Prompts
  runs    common/scripts/depends_on.py record on the README.md of the owner skill
  runs    check_owner_skill.py --skill-dir --app-dir --out
          ├─ reads the owner skill, its design pair and wireframe pair, and the app dir
          └─ writes WD/owner-skill-check.json
  writes  the step file: step_3.yaml
  writes  the MD report: Handoff
```

No run reads this README.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

```
gen-imp-app/SKILL.md
 ├─⇄ gen-imp-app/README.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ gen-imp-app/scripts/resolve_session.py
 │     its --app, --step, --run and --workspace, and the keys of its JSON, which Step 0 uses
 ├─⇄ gen-imp-app/scripts/check_owner_skill.py
 │     the checks that Step 3 lists, its --skill-dir, --app-dir and --out, and owner-skill-check.json
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the templates that Step 3 writes the owner skill
 │     and its README pair from; check_owner_skill.py lists the headings of README-tmp.md
 ├─▶ common/skills/gen-rsdc-app/SKILL.md: its prompt, its handoff file and what it hands back,
 │     which Step 3 reads
 ├─▶ common/references/RSDC-Standard.md: the standard of the design pair
 ├─▶ common/rules/skill-writing.md: how the steps are written, here and in the owner skill
 ├─▶ common/rules/report-md-rules.md: the MD report's header and shape
 ├─▶ common/rules/run-data-rules.md: the step files, the run record, the Working Dir and the handoff file
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py

gen-imp-app/README.md
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ the owner skills that earlier runs wrote, and their app dirs:
      a change to what Step 3 writes leaves them in the old shape
```

After a change, do the checks that apply to it:

- `depends_on.py check` on this README.md: it gives UNCHANGED for each file in the header quote, or you read the change and record the file again.
- `/check-skill gen-imp-app`: each check shows no problem, or you make a decision about each result.
- Make a small owner skill and an app dir in the temporary directory of the system, and run `check_owner_skill.py` on them.
  Make sure that each check passes, and that a placeholder left in its SKILL.md, a `# Dataflow` in it, or a README pair that lacks a heading makes the script exit non-zero.

# Tracked Dependencies

A header quote gives the files that a file depends on.
`depends_on.py check` tells which of these files changed after `depends_on.py record` recorded them.
To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

```
gen-imp-app/README.md
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/report-md-rules.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/skills/gen-rsdc-app/SKILL.md
  ─▶ common/references/RSDC-Standard.md
```

If `depends_on.py check` shows one of these files as CHANGED, read the change.
Make SKILL.md and this README.md agree with it, and then record it again with `depends_on.py record`.
