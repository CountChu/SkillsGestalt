# imp-home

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

This README.md tells about the parts of the imp-home skill, and about the files that its [SKILL.md](SKILL.md) depends on.
Each time a skill runs, it reads all of its SKILL.md.
Thus, the parts that a run does not need are in this README.md.
SKILL.md does not have a link to this README.md, thus no run reads it.

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.
[skill-writing.md](../../rules/skill-writing.md) tells how to write the steps of a skill.

The paths in the diagrams are short: `imp-home/` is `skill-groups/common/skills/imp-home/`, and `common/` is `skill-groups/common/`.
`{target}/` is the target directory that the prompt names, and `report/` is `{reportDir}/`, the report directory that `config.yaml` gives.

# Overview

The imp-home skill keeps a hub app in a named target, through five commands.
A hub is a Node server that shows one page with one button for each link in its `app.config.json`.
Use it to make the target, or to write, change, test or run the hub.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.
The table also gives the task of each step, and the data that it reads and writes:

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | finds the target and the command, and checks the order of the commands | config.yaml, the prompt, .imp-home.json, imp-home/config.yaml, app.config.json | step_0.yaml |
| Step 1 - Setup the Target | makes the frame of the target one time, from a seed hub (setup) | step_0.yaml | the target frame, step_1.yaml, the MD report |
| Step 2 - Generate the App | writes the app from the RSDC and the wireframe, and copies the documents (gen) | step_0.yaml, Home-RSDC.md, Wireframe.md | server.js, app.css, the documents, the C4 model, .imp-home.json, step_2.yaml, the MD report |
| Step 3 - Update the Target | changes the documents first and the code second (update) | step_0.yaml, imp-home/config.yaml | the documents, the code, .imp-home.json, step_3.yaml, the MD report |
| Step 4 - Serve and Review the Target | starts the hub, and checks it and reads it (test), or only starts it (run) | step_0.yaml, the page, Home-RSDC.md, Wireframe.md | step_4.yaml, the MD report |

The files in the directory of the skill that a step uses, other than SKILL.md:

- `config.yaml` — the seed entry and the registry of the apps
- `scripts/setup_target.py` — makes the frame of the target
- `scripts/gate.py` — stops a run that the lifecycle or the prompt does not allow, and checks that the run did not change the seed
- `scripts/test_hub.js` — the tests of the hub
- `references/Home-RSDC.md` — the design of the hub, with its twin
- `references/Wireframe.md` — the wireframe of the page, with its twin
- `server/` — the code of the hub that gen copies into the target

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
    ANS>"Answers of the user"]
    CONFIG[/"config.yaml"/]
    SKCONF[/"skill config: config.yaml"/]
    OTHERCONF[/"configs of other skills"/]
    SEEDDOC[/"seed documents"/]
    SEEDMOD[/"seed model"/]
    MOUNTAPP[/"mounted apps: app.js"/]
    LIFE[("lifecycle record: .imp-home.json")]
    APPCONF[("app config: app.config.json")]
    FRAME[("target frame: public/, start.cmd, README.txt")]
    TCODE[("target code: server.js, public/app.css")]
    TDOCS[("target documents: docs/")]
    TMODEL[("target model: docs/c4/")]
    WD[("Working Dir: probes, target-copy/, test-hub/, c4-check/, the twin checks")]
    CK0[("Step file: step_0.yaml")]
    CK1[("Step file: step_1.yaml")]
    CK2[("Step file: step_2.yaml")]
    CK3[("Step file: step_3.yaml")]
    CK4[("Step file: step_4.yaml")]
    MD1[("MD report: Setup")]
    MD2[("MD report: Gen")]
    MD3[("MD report: Update")]
    MD4[("MD report: Serve and Review, or Serve")]
    ORIGIN>"Server origin"]

    USER --> PROMPT
    USER --> ANS
    PROMPT --> S0(["Step 0 - Warmup"])
    ANS --> S0
    CONFIG --> S0
    LIFE --> S0
    SKCONF --> S0
    OTHERCONF --> S0
    APPCONF --> S0
    MOUNTAPP --> S0
    TCODE --> S0
    TDOCS --> S0
    S0 --> CK0
    CK0 --> S1(["Step 1 - Setup the Target"])
    SKCONF --> S1
    MOUNTAPP --> S1
    S1 --> LIFE
    S1 --> APPCONF
    S1 --> FRAME
    S1 --> CK1
    S1 --> MD1
    CK0 --> S2(["Step 2 - Generate the App"])
    SEEDDOC --> S2
    SEEDMOD --> S2
    S2 --> TCODE
    S2 --> TDOCS
    S2 --> TMODEL
    S2 <--> LIFE
    S2 --> CK2
    S2 --> MD2
    CK0 --> S3[["Step 3 - Update the Target"]]
    ANS --> S3
    SKCONF --> S3
    S3 <--> TDOCS
    S3 <--> TCODE
    S3 <--> APPCONF
    S3 <--> TMODEL
    S3 <--> LIFE
    FRAME --> S3
    S3 --> WD
    S3 --> CK3
    S3 --> MD3
    CK0 --> S4[["Step 4 - Serve and Review the Target"]]
    TCODE --> S4
    APPCONF --> S4
    TDOCS --> S4
    S4 --> CK4
    S4 --> MD4
    S4 --> ORIGIN
    ORIGIN --> USER
    MD1 --> USER
    MD2 --> USER
    MD3 --> USER
    MD4 --> USER

    linkStyle 0,1,2,3,5,6,8,9,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47 stroke:#2563eb,stroke-width:2.5px
```

How to read the diagram:

- A parallelogram is an external input, a flag is one-run data, and a cylinder is a record.
  The external inputs are `config.yaml`, the skill config, the configs of other skills, the seed documents, the seed model, and the `app.js` of each mounted app.
  The one-run data is the prompt, the answers of the user, and the server origin that Step 4 shows.
  The records are the step file of each step, the section of each step in the MD report, the files of the target, and the probes and the copies in the Working Dir.
  Each step also updates the run record, and the diagram does not show this record.
  The diagram also does not show the server that Step 4 starts: it is a process that runs, not data.
  A rounded box is a step.
  A double-edged box is a step that runs a program of an RSDC system: Step 3 and Step 4 run the hub, and the Read/Write Table of `docs/Home-RSDC.md` in the target gives the data that it reads and writes.
- A hexagon is a role external to the skill: the user, who supplies the prompt and the answers, and reads the MD report and the server origin.
- A solid arrow moves data, in the direction in which the data moves.
  A two-headed arrow is data that one step reads and also writes.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  All the other arrows are black.
  Data that only controls how a step operates has a black arrow, although that step writes a record.
  Examples are `config.yaml`, the configs of other skills, which Step 0 searches for a claim on the target, the target code and the target documents, which Step 0 only checks are there, and the target documents that Step 4 compares the page with.
  The inputs that Step 0 gets when it parses the prompt, and the phase, the seed entry, the link list and the mounts that it reads, have a blue arrow, because Step 0 writes them into its step file.
- The command routes the run: Step 0 runs each time, and then only one of the other steps runs.
  Step 1 runs for setup, Step 2 for gen, Step 3 for update, and Step 4 for test and run.
  Thus, each run writes only one section of the MD report.
- The files of the target are records that runs of different commands change in turn, in the order of the lifecycle.
  Step 1 writes the lifecycle record, the app config and the target frame for a target that has no lifecycle record; Step 2 writes the target code, the target documents and the target model, and adds to the lifecycle record; Step 3 reads and changes each of them but the target frame, which only Step 1 writes, and which Step 3 only copies, with the whole target, into target-copy/ of the Working Dir.
  Step 0 reads them as earlier runs left them, before the step that its command routes to changes them.
  After the first update, Step 0 refuses setup and gen, thus Step 1 and Step 2 do not write again over what Step 3 changed.

## Step Purposes

Each step, with the same name as its heading in SKILL.md, and its Purpose: the cause to have this step.

- Step 0 - Warmup
  It settles which target the run works on, which command applies, and whether the lifecycle permits it, because the gate must stop a run before it writes anything: afterwards, there is nothing to refuse.
- Step 1 - Setup the Target
  It gives a hub a frame and an identity before any code exists, thus generation already knows its port, its title and its buttons, and does not invent them.
- Step 2 - Generate the App
  It changes a design into a working app in one act, and leaves that design beside the code that it produced, thus a hub never exists without the documents that it can be checked against.
- Step 3 - Update the Target
  It moves a change through the design and then into the code, because only that order leaves documents that are worth reading afterwards.
- Step 4 - Serve and Review the Target
  It is the one place where the target becomes a running server and is then read as a reader reads it, because what a machine can check about a page and what only a person can see are two questions about the same running instance, and to ask either one in a different step asks about something that does not run.

## Files Each Step Uses

This README.md tells one time how the skill obeys the "scripted-versus-not" rule of skill-writing.md:
**Step 0 runs the Gate, Step 1 runs a script, Step 3 runs two — one to compare the target documents with the target model, and one only to prove a change again on a throwaway copy — Step 2 runs only the Gate again at its end, as each command does, and Step 4 is half of each**, because to examine the lifecycle and the seed, to write a frame, to compare a design with a model, to start a server and to run a probe are deterministic, while to decide what a prompt asks for, to generate an app from a design, to change a design and the code that it governs, and to read a page as a reader reads it are judgement, and a program asked to generate the app can only say that it did.
Each step also runs the step saver, `common/scripts/save_step.py`, but only to record the run.
A program does this fixed write.
Step 4 has both halves because they are two questions about one running page, and it names them as halves, thus the judged half cannot be lost behind the checked half.

```
Step 0 - Warmup
  reads   config.yaml: reportDir, skillGroups
  reads   the prompt: the target, the command, the hub name, the mounts, the change requests,
          and run step N
  checks  that node answers
  reads   {target}/.imp-home.json: the phase, the history, modelLags and the hub name
  reads   imp-home/config.yaml: the seed entry and the app registry
  reads   {target}/app.config.json: the port and the link list, for each command but setup
  checks  that the app.js of each mount exists, and that the target code and the target documents exist
  checks  that imp-home/scripts/setup_target.py, scripts/test_hub.js, the seed documents and the seed model exist
  reads   the configs of other skills, for setup: a claim on the target
  checks  whether the port is taken
  runs    imp-home/scripts/gate.py: the lifecycle, the age of the target documents, the seed, the seed entry
          and the port of other targets, and run step N, as gate.md gives them
  writes  the step file: step_0.yaml

Step 1 - Setup the Target
  reads   the step file: step_0.yaml
  runs    imp-home/scripts/setup_target.py --hub --target --mount
          ├─ reads imp-home/config.yaml: the seed entry, and the app registry for each --mount
          ├─ checks that the app.js of each mount exists, and writes how many have none into README.txt
          └─ writes {target}/public/, app.config.json, start.cmd, README.txt and .imp-home.json
  runs    imp-home/scripts/gate.py --compare: the seed against seedFingerprint of step_0.yaml
  writes  the step file: step_1.yaml
  writes  the MD report: the Setup section

Step 2 - Generate the App
  reads   the step file: step_0.yaml
  reads   imp-home/references/: Home-RSDC.md, Wireframe.md and their twins
  writes  {target}/server.js and public/app.css
  writes  {target}/docs/: the four seed documents, amended where this gen departed from them
  writes  {target}/docs/c4/: workspace.dsl and views/ of the seed model
  runs    /c4 on the target, only when the structure of the code departed from the seed
  writes  {target}/.imp-home.json: a gen entry, and modelLags: true when the c4 skill should have run and did not, false otherwise
  runs    imp-home/scripts/gate.py --compare: the seed against seedFingerprint of step_0.yaml
  writes  the step file: step_2.yaml
  writes  the MD report: the Gen section

Step 3 - Update the Target
  reads   the step file: step_0.yaml
  writes  {target}/docs/: each change request, in both halves of the pair
  writes  {target}/server.js, public/app.css and app.config.json
  reads   imp-home/config.yaml: the app registry, for a mounts: change request
  runs    /c4 on the target, only when this update changed the structure of the code, or modelLags is true
          └─ writes {target}/docs/c4/: workspace.dsl and views/
  runs    common/scripts/check_rsdc.py --rsdc --c4 --work-dir, after /c4
          └─ reads docs/Home-RSDC.md and docs/c4/workspace.dsl, and writes its exports in c4-check/ of the Working Dir
  runs    common/scripts/check_rsdc.py --rsdc --tw --keep, and common/skills/chinese/scripts/check_parity.py, on the pairs this update changed
          └─ reads docs/Home-RSDC.md, docs/Wireframe.md and their twins, and writes rsdc-check-tw.txt and parity-wireframe.txt in the Working Dir
  writes  the Working Dir: the probes, and target-copy/, a throwaway copy of the whole target, target frame included
  runs    node imp-home/scripts/test_hub.js --run, on target-copy/, for an obligation that names it
          └─ writes its hub copy in test-hub/ of the Working Dir
  writes  {target}/.imp-home.json: an update entry, and modelLags
  runs    imp-home/scripts/gate.py --compare: the seed against seedFingerprint of step_0.yaml
  writes  the step file: step_3.yaml
  writes  the MD report: the Update section

Step 4 - Serve and Review the Target
  reads   the step file: step_0.yaml
  runs    node {target}/server.js, as a background process
          └─ reads app.config.json, and loads the app.js of each mount
  reads   {server origin}/healthz, and for test: the page, and each mount prefix
  reads   {target}/docs/Home-RSDC.md and Wireframe.md, for test
  runs    imp-home/scripts/gate.py --compare: the seed against seedFingerprint of step_0.yaml
  writes  the step file: step_4.yaml
  writes  the MD report: the Serve and Review section, or the Serve section for run
```

No run reads SKILL-tw.md, this README.md or README-tw.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

```
imp-home/SKILL.md
 ├─⇄ imp-home/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ imp-home/README.md and README-tw.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ imp-home/scripts/gate.py, gate.md and gate-tw.md: the rules that Step 0 and the last step of each command run,
 │     their messages and their exit codes, and seedFingerprint of step_0.yaml
 │     └─⇄ imp-home/scripts/test_gate.py: the cases that examine the script
 ├─⇄ imp-home/scripts/setup_target.py: the target frame, the lifecycle record and the checks of Step 1
 │     └─⇄ imp-home/scripts/test_setup_target.py: the cases that examine the script
 ├─⇄ imp-home/config.yaml: the seed entries and the app registry that Step 0 and Step 1 read
 ├─⇄ imp-home/server/ and imp-home/references/: the seed, the seed documents and the seed model
 │     that Step 2 generates from; Home-RSDC.md and its twin record the RSDC standard and RSDC-App-tmp
 ├─⇄ imp-home/scripts/test_hub.js: the obligations of the documents that Step 3 proves again
 ├─▶ common/skills/c4/SKILL.md: the target model that Step 2 and Step 3 have it draw again
 ├─▶ common/scripts/check_rsdc.py: the comparison of Step 3, with --rsdc, --c4 and --work-dir, and the twin check, with --tw and --keep
 ├─▶ common/skills/imp-app: the app.js of a mount, which it makes; its key in the app registry
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/report-md-rules.md: the MD report's header and shape
 ├─▶ common/rules/run-data-rules.md: the step files, the run record and the Working Dir of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

imp-home/README.md
 ├─⇄ imp-home/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ the targets that earlier runs set up, generated or updated: a change to the seed reaches no
      target already generated, and a change to the lifecycle record leaves them in the old form
```

After a change, do the checks that apply to it:

- `run_skill_checks.py imp-home`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `/check-skill imp-home`: each check shows no problem, or you make a decision about each result.
- Run the skill on a target in the temporary directory of the system, once for each command, setup, gen and update in the order of the lifecycle and then test and run: make sure that test shows each button of the link list; `test_gate.py` examines that gen is refused after the first update.

# Tracked Dependencies

A header quote gives the files that a file depends on.
`depends_on.py check` tells which of these files changed after `depends_on.py record` recorded them.
To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

```
imp-home/README.md (and README-tw.md, which copies its header quote)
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
```

If `depends_on.py check` shows one of these files as CHANGED, read the change.
Make SKILL.md and this README.md agree with it, and then record it again with `depends_on.py record`.
