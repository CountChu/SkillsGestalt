# imp-app

> [DFD.md](../../references/DFD.md)  `2026-11-19`  `f56fa30aed3c`
> [md-style.md](../../rules/md-style.md)  `2026-11-19`  `639a95083dd2`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-19`  `6481aa909f83`
> [report-md-rules.md](../../rules/report-md-rules.md)  `2026-11-19`  `334c73d8f31e`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-19`  `ea531d6111dc`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-19`  `a9b7c9c0176e`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-19`  `1e7522f7a2b1`
> [chinese/SKILL.md](../chinese/SKILL.md)  `2026-11-19`  `f8b850e8c038`
> [c4/SKILL.md](../c4/SKILL.md)  `2026-11-19`  `27ad1a84b385`
> [gen-rsdc-app/SKILL.md](../gen-rsdc-app/SKILL.md)  `2026-11-19`  `e6c15a8781bf`
> [check_rsdc.py](../../scripts/check_rsdc.py)  `2026-11-19`  `6de66c784fed`
> [RSDC-Standard.md](../../references/RSDC-Standard.md)  `2026-11-19`  `cfc7079a7135`

This README.md tells about the parts of the imp-app skill, and about the files that its [SKILL.md](SKILL.md) depends on.
Each time a skill runs, it reads all of its SKILL.md.
Thus, the parts that a run does not need are in this README.md.
SKILL.md does not have a link to this README.md, thus no run reads it.

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.
[skill-writing.md](../../rules/skill-writing.md) tells how to write the steps of a skill.

The paths in the diagrams are short: `imp-app/` is `skill-groups/common/skills/imp-app/`, and `common/` is `skill-groups/common/`.
`{appDir}/` is the app dir that the prompt names, `work/` is the Working Dir of the run, and `wiki/` is `{wikiDir}/`, the Obsidian vault that `config.yaml` gives.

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
    NOTES[/"referenced notes"/]
    OTHERCONF[/"configs of other skills"/]
    SKCONF[/"skill config: assets/config.yaml"/]
    TMPL[/"document templates"/]
    KEEP[("keep-English list")]
    LIFE[("lifecycle record: .imp-app.json")]
    CODE[("code files")]
    DOCS[("app documents: docs/")]
    PLOG[("prompt log: docs/Prompts.md")]
    C4[("C4 model: docs/c4/")]
    HAND[("gen-rsdc-app handoff file")]
    TARGET[("target app dirs")]
    COPY[("throwaway copies: {app}-copy-K/")]
    SNAP2[("snapshots of reverse: .playwright-cli/")]
    SNAP4[("snapshots of test: .playwright-cli/")]
    UT[("unit test results: unit-tests-K.json")]
    DEP[("deploy manifests: deploy-target-K.json")]
    DOCK[("doc data: code-diff-K.txt, doc-K/")]
    GIT[("git history")]
    CK0[("Step file: step_0.yaml")]
    CK1[("Step file: step_1.yaml")]
    CK2[("Step file: step_2.yaml")]
    CK3[("Step file: step_3.yaml")]
    CK4[("Step file: step_4.yaml")]
    CK5[("Step file: step_5.yaml")]
    CK6[("Step file: step_6.yaml")]
    CK7[("Step file: step_7.yaml")]
    MD1[("MD report: Vibe")]
    MD2[("MD report: Reverse")]
    MD3[("MD report: Update")]
    MD4[("MD report: Test")]
    MD5[("MD report: Start")]
    MD6[("MD report: Deploy")]
    MD7[("MD report: Doc")]

    USER --> PROMPT
    USER --> ANS
    PROMPT --> S0(["Step 0 - Warmup"])
    ANS --> S0
    CONFIG --> S0
    NOTES --> S0
    OTHERCONF --> S0
    SKCONF --> S0
    S0 <--> LIFE
    CODE --> S0
    DOCS --> S0
    S0 <--> CK0
    CK0 --> S1(["Step 1 - Vibe-code the App"])
    ANS --> S1
    S1 <--> CODE
    S1 <--> PLOG
    S1 <--> LIFE
    S1 <--> CK1
    S1 <--> MD1
    CK0 --> S2(["Step 2 - Reverse-engineer the Documents"])
    CODE --> S2
    PLOG --> S2
    TMPL --> S2
    ANS --> S2
    S2 <--> DOCS
    S2 <--> C4
    S2 <--> HAND
    S2 --> SNAP2
    S2 <--> LIFE
    S2 --> CK2
    S2 --> MD2
    CK0 --> S3(["Step 3 - Update the Code"])
    DOCS --> S3
    ANS --> S3
    S3 <--> CODE
    S3 <--> COPY
    S3 <--> PLOG
    S3 <--> LIFE
    S3 <--> CK3
    S3 <--> MD3
    CK0 --> S4(["Step 4 - Test the App"])
    CODE --> S4
    DOCS --> S4
    S4 <--> UT
    S4 --> SNAP4
    S4 <--> CK4
    S4 <--> MD4
    CK0 --> S5(["Step 5 - Start the App"])
    CODE --> S5
    S5 <--> CK5
    S5 <--> MD5
    CK0 --> S6(["Step 6 - Deploy the App to a Target"])
    CODE --> S6
    SKCONF --> S6
    S6 <--> TARGET
    S6 <--> DEP
    S6 <--> LIFE
    S6 <--> CK6
    S6 <--> MD6
    CK0 --> S7(["Step 7 - Write the Documents"])
    CODE --> S7
    ANS --> S7
    S7 <--> DOCS
    S7 <--> PLOG
    S7 <--> C4
    S7 <--> DOCK
    S7 <--> UT
    S7 <--> LIFE
    S7 <--> CK7
    S7 <--> MD7
    DOCS --> USER
    MD1 --> USER
    MD2 --> USER
    MD3 --> USER
    MD4 --> USER
    MD5 --> USER
    MD6 --> USER
    MD7 --> USER
    KEEP --> S7
    S2 <--> KEEP
    S2 <--> GIT
    GIT --> S0
    GIT --> S7

    linkStyle 0,1,2,3,5,7,8,9,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,79,80,81,82 stroke:#2563eb,stroke-width:2.5px
```

How to read the diagram:

- A parallelogram is an external input, a flag is one-run data, and a cylinder is a record.
  The external inputs are `config.yaml`, the referenced notes, the configs of other skills, the skill config, and the document templates.
  The one-run data is the prompt and the answers of the user.
  The records are the step file of each step, the section of each step in the MD report, the files of the app dir, the handoff file of gen-rsdc-app, the keep-English list that the chinese skill that gen-rsdc-app runs in Step 2 can add a term to, the git history, the target app dirs, and the files in the Working Dir.
  Each step also adds its time and model to the run record, and the diagram does not show this record.
  The diagram also does not show a server that a step starts: the app, or the Structurizr local that the c4 skill leaves running; each is a process that runs, not data.
  A rounded box is a step.
- A hexagon is a role external to the skill: the user, who supplies the prompt and the answers, and reads the MD report and the app documents.
- A solid arrow moves data, in the direction in which the data moves.
  A two-headed arrow is data that one step reads and also writes.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  All the other arrows are black.
  Data that only controls how a step operates has a black arrow, although that step writes a record.
  Examples are `config.yaml`, the configs of other skills, the keep-English list that Step 7 gives the RSDC Checker, the paths that `step_0.yaml` gives Step 2, and the answers that only steer Step 3.
- The command routes the run: Step 0 runs each time, and then only one of the other steps runs.
  Step 1 runs for vibe, Step 2 for reverse, Step 3 for update, Step 4 for test, Step 5 for start, Step 6 for deploy, and Step 7 for doc.
  Thus, each run writes only one section of the MD report, and each step writes only its own files in the Working Dir; a step that writes a file numbered `K` first reads which numbers are there.
- The files of the app dir are records that runs of different commands change in turn, in the order of the lifecycle.
  Step 0 reads them as earlier runs left them, and it can write the lifecycle record first, for an adopted app dir or for the code hashes of a first update.
  Step 2 reads the app documents and the C4 model only through gen-rsdc-app: gen-rsdc-app reads the names of a design pair that is already there, and the c4 skill keeps the name of each element and the deployment when it updates a C4 model that is already there.
  The gate of Step 0 refuses vibe once the phase is no longer vibe, and reverse after update or doc, thus Step 1 and Step 2 do not write again over what Step 3 and Step 7 changed.
  Step 0 and Step 7 read the git history only through the code hasher: the commit at HEAD, and the diff since the commit that the code hashes recorded; Step 2 writes it only on a yes of the user, through the chinese skill of gen-rsdc-app.

## Step Purposes

Each step, with the same name as its heading in SKILL.md, and its Purpose: the cause to have this step.

- Step 0 - Warmup
  It settles which app dir the run works on, which command applies, and whether the lifecycle permits it, because the gate must stop a run before it writes anything: afterwards, there is nothing to refuse.
- Step 1 - Vibe-code the App
  It lets the app be found by building it: this is the one phase where prose goes straight to code, because at the start there is nothing yet to describe, and a document written then describes a guess.
- Step 2 - Reverse-engineer the Documents
  It writes what the app is, derived from the app and not from what was asked: the point at which an app stops being a conversation and becomes something that a subsequent reader can check it against.
- Step 3 - Update the Code
  It changes the code to what a requirement asks, and nothing else, thus the user can try it before anything is written down, because a document written before the user has seen a change records a guess, and is written again each time the guess was wrong.
- Step 4 - Test the App
  It is the one place where the app is asked whether it is right, in the two ways that answer different questions: what a machine can check about it, and what only a reader who looks at the page can see.
- Step 5 - Start the App
  It brings the app up for someone who only wants to use it, and charges them nothing else, because a start that ends in a verdict on the page has become a test, which is worse than either, because the caller asked for neither.
- Step 6 - Deploy the App to a Target
  It is the one step that writes the app onto a machine that the target list names, thus it runs only when the user names a target: to write to the machine of someone else is not a default, and a start or a test that also delivered the app would do it without a request.
- Step 7 - Write the Documents
  It brings the app documents up to the code once the user has found the change of a cycle right: written one time, after the change has settled, they record what was decided and not each guess that was tried, and a command of its own is how the user says that the change has settled.

## Files Each Step Uses

This README.md tells one time how the skill obeys the "scripted-versus-not" rule of skill-writing.md:
**Steps 0, 4, 6 and 7 run a script and Steps 1, 2, 3 and 5 do not**, because to get the Run Number of a run, to compare the code with its hashes, to discover and run tests, and to copy a tree to a reviewed destination are deterministic, while to write an app from prose, to derive a design from source, to change code to a requirement, to write a change into the documents, and to read a page as a user reads it are judgement; a program asked to write the app or to derive the design can only say that it did, Step 2 hands the design pair to gen-rsdc-app, and Step 5 is one command and one request, which a program only hides.
Step 4 has both halves of that split and names them as halves, thus the judged half cannot be lost behind the checked half; Step 7 runs its scripts around the writing, which stays judgement.
Steps 1, 2, 3, 4, 5 and 6 also start the app with `node`, and Step 2 and Step 4 drive its page with playwright-cli: these start or read what the step judges, and are not scripts of the skill.

```
Step 0 - Warmup
  reads   config.yaml: wikiDir, vaultName, skillGroups
  reads   the prompt: the app dir, the command, the target, the requirements, and run step N
  checks  that node and python answer, and, for test and reverse, that playwright-cli answers
  reads   wiki/write-note/: each referenced note
  reads   {appDir}/.imp-app.json: the phase and the history; writes it for an adopted app dir
  runs    imp-app/scripts/code_hashes.py --compare, or --record for an update with no code hashes
  reads   the configs of other skills, for a first vibe: a claim on the app dir
  reads   {appDir}/app.config.json: the port
  reads   imp-app/assets/config.yaml, for deploy: the target list
  runs    imp-app/scripts/resolve_session.py --app --command
          └─ reads the step_0.yaml of earlier runs, and writes the run record of a new run
  writes  the step file: step_0.yaml

Step 1 - Vibe-code the App
  reads   the step file: step_0.yaml, and {appDir}/docs/Prompts.md
  writes  the code files of {appDir}/, in the fixed shape, and the unit tests
  runs    node {appDir}/server.js, to prove each change, and stops it, and requires app.js
  writes  {appDir}/docs/Prompts.md and {appDir}/.imp-app.json: a vibe entry
  writes  the step file: step_1.yaml: one more round
  writes  the MD report: the Vibe section

Step 2 - Reverse-engineer the Documents
  reads   the step file: step_0.yaml, and {appDir}/docs/Prompts.md
  runs    /gen-rsdc-app on the app dir, with {appDir}/docs/Prompts.md
          ├─ writes {appDir}/docs/{app}-RSDC.md and its twin, and {appDir}/docs/c4/
          ├─ writes a term into common/references/tw-keep-english.md, through the chinese skill
          └─ writes handoff/gen-rsdc-app/{yymmdd}.{N}.md, which this step reads
  runs    node {appDir}/server.js, and playwright-cli from work/, and stops the server
          └─ writes the snapshots in work/.playwright-cli/
  writes  {appDir}/docs/Wireframe.md and Wireframe-tw.md, from imp-app/assets/Wireframe-tmp.md
  writes  {appDir}/.imp-app.json: a reverse entry
  writes  the step file: step_2.yaml
  writes  the MD report: the Reverse section

Step 3 - Update the Code
  reads   the step file: step_0.yaml, and {appDir}/docs/Prompts.md for the rounds of the cycle
  reads   {appDir}/docs/: where each requirement will land
  writes  the code files of {appDir}/, and the unit tests
  writes  work/{app}-copy-K/: the throwaway copy that the probes run on
  runs    node work/{app}-copy-K/server.js, on a spare port, for the probes, and stops it
  writes  {appDir}/docs/Prompts.md and {appDir}/.imp-app.json: an update entry
  writes  the step file: step_3.yaml: one more update
  writes  the MD report: the Update section

Step 4 - Test the App
  reads   the step file: step_0.yaml
  runs    imp-app/scripts/run_tests.py --app-dir --out
          └─ writes work/unit-tests-K.json
  runs    node {appDir}/server.js, as a background process, and playwright-cli from work/
          └─ writes the snapshots in work/.playwright-cli/
  reads   {appDir}/docs/Wireframe.md: the page is reconciled against it
  writes  the step file: step_4.yaml: one more test
  writes  the MD report: the Test section

Step 5 - Start the App
  reads   the step file: step_0.yaml
  runs    node {appDir}/server.js, as a background process, and asks /healthz
  writes  the step file: step_5.yaml: one more start
  writes  the MD report: the Start section

Step 6 - Deploy the App to a Target
  reads   the step file: step_0.yaml
  runs    node {appDir}/server.js, to prove that the app starts here
  runs    imp-app/scripts/deploy_app.py --app-dir --target --out
          ├─ reads imp-app/assets/config.yaml: the target list
          ├─ writes the code and its own app.config.json into each target app dir
          └─ writes work/deploy-<target>-K.json
  writes  {appDir}/.imp-app.json: a deploy entry
  writes  the step file: step_6.yaml: one more deploy
  writes  the MD report: the Deploy section

Step 7 - Write the Documents
  reads   the step file: step_0.yaml, and {appDir}/docs/Prompts.md for the update rounds of the cycle
  runs    imp-app/scripts/code_hashes.py --compare --diff --out
          └─ writes work/code-diff-K.txt
  runs    imp-app/scripts/run_tests.py --app-dir --out, when a code file changed
  writes  {appDir}/docs/: each change, in both halves of each pair
  runs    /c4 on the app dir
          └─ writes {appDir}/docs/c4/
  runs    common/scripts/check_rsdc.py --rsdc --c4 --work-dir, and --tw --keep
          └─ writes work/doc-K/c4-export/
  runs    imp-app/scripts/code_hashes.py --record
  writes  {appDir}/docs/Prompts.md and {appDir}/.imp-app.json: a doc entry
  writes  the step file: step_7.yaml: one more doc
  writes  the MD report: the Doc section
```

No run reads SKILL-tw.md, this README.md or README-tw.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

```
imp-app/SKILL.md
 ├─⇄ imp-app/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ imp-app/README.md and README-tw.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ imp-app/scripts/resolve_session.py, code_hashes.py, run_tests.py and deploy_app.py
 │     what each step says that each script does, its arguments, its JSON and its exit status
 ├─⇄ imp-app/assets/Wireframe-tmp.md: the wireframe pair that Step 2 writes and Step 7 changes
 ├─⇄ imp-app/assets/config.yaml: the target list that Step 0 and Step 6 read
 ├─▶ common/skills/gen-rsdc-app/SKILL.md: its prompt, the design pair and its handoff file, which
 │     Step 2 reads; and RSDC-App-tmp.md, the design template of the design pair
 ├─▶ common/skills/c4/SKILL.md: the C4 model that Step 7 has it draw again
 ├─▶ common/scripts/check_rsdc.py: the checks of Step 7, with --c4, --work-dir, --tw and --keep
 ├─▶ common/references/RSDC-Standard.md: what each chapter of the design pair holds, which MUST FOLLOW obeys and Step 0 checks
 ├─▶ external/skills/playwright-cli: how Step 2 and Step 4 drive the page
 ├─▶ common/skills/imp-home: mounts an app through its app.js, and names imp-app as its owner skill
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/report-md-rules.md: the MD report's header and shape
 ├─▶ common/rules/run-data-rules.md: the step files, the run record, the Working Dir and the handoff file of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

imp-app/README.md
 ├─⇄ imp-app/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ the app dirs that earlier runs built, documented and changed: a change to the fixed shape or
      to the lifecycle record leaves them in the old form until a command changes them
```

After a change, do the checks that apply to it:

- `check_parity.py` for SKILL.md with SKILL-tw.md, and for README.md with README-tw.md: the two checks show no `[FAIL]` line.
- `depends_on.py check` on this README.md: it gives UNCHANGED for each file in the header quote, or you read the change and record the file again.
- `/check-skill imp-app`: each check shows no problem, or you make a decision about each result.
- Run the skill on an app dir in the temporary directory of the system, once for each command in the order of the lifecycle: make sure that vibe is refused after reverse, and that reverse is refused after the first update.

# Tracked Dependencies

A header quote gives the files that a file depends on.
`depends_on.py check` tells which of these files changed after `depends_on.py record` recorded them.
To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

```
imp-app/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/report-md-rules.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/skills/chinese/SKILL.md
  ─▶ common/skills/c4/SKILL.md
  ─▶ common/skills/gen-rsdc-app/SKILL.md
  ─▶ common/scripts/check_rsdc.py
  ─▶ common/references/RSDC-Standard.md
```

If `depends_on.py check` shows one of these files as CHANGED, read the change.
Make SKILL.md and this README.md agree with it, and then record it again with `depends_on.py record`.
