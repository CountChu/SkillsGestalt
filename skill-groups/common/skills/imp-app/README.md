# imp-app

> [DFD.md](../../references/DFD.md)  `2026-11-30`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-12-03`  `686e306bbbe6`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-12-03`  `ff8cab543ae1`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-30`  `52daef7b135d`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-12-04`  `cdadc8fef65a`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-12-04`  `b4b31ec19352`
> [chinese/SKILL.md](../chinese/SKILL.md)  `2026-12-04`  `1a962aeaf232`
> [c4/SKILL.md](../c4/SKILL.md)  `2026-12-04`  `62e8236b2ce2`
> [gen-rsdc-app/SKILL.md](../gen-rsdc-app/SKILL.md)  `2026-12-04`  `1c2feb641564`
> [check_rsdc.py](../../scripts/check_rsdc.py)  `2026-12-02`  `5b2f33a44fd7`
> [RSDC-Standard.md](../../references/RSDC-Standard.md)  `2026-11-30`  `ff9f1b920853`
> [ste-rules.md](../asd-ste/references/ste-rules.md)  `2026-11-30`  `95af3501355c`

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.

The paths in the diagrams are short: `imp-app/` is `skill-groups/common/skills/imp-app/`, and `common/` is `skill-groups/common/`.
`{appDir}/` is the app dir that the prompt names, `work/` is the Working Dir of the run, and `wiki/` is `{llmWikiDir}/`, the LLM wiki that `config.yaml` gives.

# Overview

The imp-app skill makes one local web app from the prose of the user, and keeps it through seven commands.
Use it for a small app: a Node server and a Python kernel, with only the standard library.
The order of the commands goes in one direction, and the file `.imp-app.json` in the app dir records it.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | finds the app dir and the command, and checks the order of the commands | config.yaml, the prompt, .imp-app.json, app.config.json | step_0.yaml, .imp-app.json |
| Step 1 - Vibe-code the App | makes or changes the app from the prose (vibe) | step_0.yaml, History.md | the code and the unit tests, History.md, .imp-app.json, step_1.yaml |
| Step 2 - Reverse-engineer the Documents | writes the RSDC pair and the wireframe pair from the source and the page (reverse) | step_0.yaml, History.md, Wireframe-tmp.md | the documents, History.md, .imp-app.json, step_2.yaml |
| Step 3 - Update the Code | changes only the code, for the user to try (update) | step_0.yaml, History.md, the documents | the code and the unit tests, History.md, .imp-app.json, step_3.yaml |
| Step 4 - Test the App | runs the unit tests, and then uses the page in a browser (test) | step_0.yaml, Wireframe.md | History.md, step_4.yaml |
| Step 5 - Start the App | starts the app and gives its address (start) | step_0.yaml | step_5.yaml |
| Step 6 - Deploy the App to a Target | copies the app to a target of its list (deploy) | step_0.yaml, assets/config.yaml | History.md, .imp-app.json, step_6.yaml |
| Step 7 - Write the Documents | writes the changes of the code into the documents (doc) | step_0.yaml, History.md, the code, .imp-app.json, the step_7.yaml of the previous doc | the documents, History.md, .imp-app.json, step_7.yaml |

The files in the directory of the skill that a step uses, other than SKILL.md:

- `scripts/code_hashes.py` — records the hashes of the code files, and compares them
- `scripts/make_copy.py` — makes the throwaway copy of the app dir, for a server on a spare port
- `scripts/gate.py` — stops a run that the lifecycle, the target or the platform does not allow, and says when the code moved
- `scripts/lifecycle.py` — appends the entry of a command to the lifecycle record
- `scripts/resolve_session.py` — finds the session of the app dir and the command
- `scripts/run_app_tests.py` — runs the unit tests of the app
- `scripts/deploy_app.py` — copies the app to a target
- `assets/Wireframe-tmp.md` — the wireframe template
- `assets/config.yaml` — the list of the targets

No step runs these tests of the scripts: run each one after a change to its script.

- `scripts/test_code_hashes.py` — the cases that examine `code_hashes.py`
- `scripts/test_make_copy.py` — the cases that examine `make_copy.py`
- `scripts/test_gate.py` — the cases that examine `gate.py`
- `scripts/test_lifecycle.py` — the cases that examine `lifecycle.py`

# When the Skill Runs

## Dataflow

It is a DFD in the notation of [DFD.md](../../references/DFD.md).
It also shows a step that reads the data that a subsequent step writes.

The name of each step is the same as its heading, with its number.
Thus, the person or the agent that reads the document knows which step a box identifies.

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
    PLOG[("docs/History.md")]
    C4[("C4 model: docs/c4/")]
    HAND[("gen-rsdc-app handoff file")]
    TARGET[("target app dirs")]
    COPY[("throwaway copies: {app name}-copy-K/")]
    DRAFT[("drafts of the C4 model: dsl-draft-K/")]
    PROBES[("probe results: update-K-probes.txt, update-K-server.log")]
    PROBES1[("probe results of vibe: vibe-K-probes.txt, vibe-K-server.log")]
    SNAP2[("snapshots of reverse: .playwright-cli/, reverse-K-*.yaml, reverse-K-server.log")]
    PAR2[("parity of the wireframe pair: reverse-K-parity-wireframe.txt")]
    SNAP3[("snapshots of update: .playwright-cli/")]
    SNAP4[("snapshots of test: .playwright-cli/, test-K-*.yaml, test-K-server.log")]
    SNAP7[("snapshots of doc: .playwright-cli/")]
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
    CK0 --> S2(["Step 2 - Reverse-engineer the Documents"])
    CODE --> S2
    S2 <--> PLOG
    TMPL --> S2
    ANS --> S2
    S2 <--> DOCS
    S2 <--> C4
    S2 <--> HAND
    S2 --> SNAP2
    S2 <--> LIFE
    S2 --> CK2
    CK0 --> S3(["Step 3 - Update the Code"])
    DOCS --> S3
    ANS --> S3
    S3 <--> CODE
    S3 <--> COPY
    S3 <--> UT
    S3 --> PROBES
    C4 --> S3
    S3 <--> DRAFT
    S3 <--> PLOG
    S3 <--> LIFE
    S3 <--> CK3
    CK0 --> S4(["Step 4 - Test the App"])
    CODE --> S4
    DOCS --> S4
    S4 <--> UT
    S4 --> SNAP4
    S4 <--> CK4
    S4 <--> PLOG
    CK0 --> S5(["Step 5 - Start the App"])
    CODE --> S5
    S5 <--> CK5
    CK0 --> S6(["Step 6 - Deploy the App to a Target"])
    CODE --> S6
    SKCONF --> S6
    S6 <--> TARGET
    S6 <--> DEP
    S6 <--> LIFE
    S6 <--> CK6
    S6 <--> PLOG
    CK0 --> S7(["Step 7 - Write the Documents"])
    CODE --> S7
    ANS --> S7
    S7 <--> DOCS
    S7 <--> PLOG
    S7 <--> C4
    S7 <--> DOCK
    S7 --> SNAP7
    S7 <--> UT
    S7 <--> LIFE
    S7 <--> CK7
    DOCS --> USER
    PLOG --> USER
    S7 <--> KEEP
    S2 <--> KEEP
    S2 <--> GIT
    GIT --> S0
    GIT --> S7
    S2 --> PAR2
    S3 --> SNAP3
    S1 --> PROBES1
    S1 --> UT
    S2 <--> COPY
    S7 <--> COPY
    linkStyle 0,1,2,3,5,8,9,11,12,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,29,30,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,72,73,74,75,76,77,78,79,80,81,82 stroke:#2563eb,stroke-width:2.5px

```

How to read the diagram:

- A parallelogram is an external input, a flag is one-run data, and a cylinder is a record.
  The external inputs are `config.yaml`, the referenced notes, the configs of other skills, the skill config, and the document templates.
  The one-run data is the prompt and the answers of the user.
  The records are the step file of each step, the files of the app dir, among them History.md, the handoff file of gen-rsdc-app, the keep-English list that the chinese skill can add a term to, when gen-rsdc-app runs it in Step 2 or Step 7 runs it, the git history, the target app dirs, and the files in the Working Dir, among them the probe results of Step 1 and Step 3, the parity output of the wireframe pair of Step 2, and the snapshots of Step 2, Step 3, Step 4 and Step 7.
  Each step also saves its step file and updates the run record with `common/scripts/save_step.py`.
  The diagram does not show the run record.
  The diagram also does not show a server that a step starts: the app, or the Structurizr local that the c4 skill leaves running; each is a process that runs, not data.
  A rounded box is a step.
- A hexagon is a role external to the skill: the user, who supplies the prompt and the answers, and reads History.md and the app documents.
- A solid arrow moves data, in the direction in which the data moves.
  A two-headed arrow is a record that a step reads and also writes.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  All the other arrows are black.
  Examples are `config.yaml`, the configs of other skills, the paths that `step_0.yaml` gives Step 2, and the answers that only steer Step 3.
- The command routes the run: Step 0 runs each time, and then only one of the other steps runs.
  Step 1 runs for vibe, Step 2 for reverse, Step 3 for update, Step 4 for test, Step 5 for start, Step 6 for deploy, and Step 7 for doc.
  Thus, each run appends at most one entry to History.md, and each step writes only its own files in the Working Dir; a step that writes a file numbered `K` first reads which numbers are there, or takes the `K` of the throwaway copy it made, as Step 2, Step 3 and Step 7 do for the files of their scan or their probes.
- The files of the app dir are records that runs of different commands change in turn, in the order of the lifecycle.
  Step 0 reads them as earlier runs left them, and it can write the lifecycle record first, for an adopted app dir or for the code hashes of a first update.
  Step 2 reads the app documents and the C4 model only through gen-rsdc-app: gen-rsdc-app reads the names of a design pair that is already there, and the c4 skill keeps the name of each element and the deployment when it updates a C4 model that is already there.
  The gate of Step 0 refuses vibe once the phase is no longer vibe, and reverse after update or doc, thus Step 1 and Step 2 do not write again over what Step 3 and Step 7 changed.
  Step 0 and Step 7 read the git history through code_hashes.py: the commit at HEAD, and the diff since the commit that the code hashes recorded; Step 7 also reads it through the chinese skill, which finds no commit of a twin, and translates the whole twin again.
  Step 7 gives that diff to the c4 skill, with the run of the c4 skill that the step file of the previous doc gives, thus the c4 skill can start from the C4 model of that run; the diagram does not show the step file of a different run.
  Step 2 writes it only on a yes of the user, through the chinese skill of gen-rsdc-app, and declines the commit that the chinese skill offers for the wireframe pair; Step 7 declines the commit that the chinese skill offers.

## Step Purposes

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

**Steps 0, 1, 2, 3, 4, 6 and 7 run a script and Step 5 does not**, because to examine the lifecycle, the target and the platform, to get the Run Number of a run, to compare the code with its hashes, to discover and run tests, and to copy a tree to a reviewed destination are deterministic, while to write an app from prose, to derive a design from source, to change code to a requirement, to write a change into the documents, and to read a page as a user reads it are judgement; a program asked to write the app or to derive the design can only say that it did, Step 2 hands the design pair to gen-rsdc-app and runs only the copy maker, and Step 5 is one command and one request, which a program only hides.
`lifecycle.py` records the command of a step in the lifecycle record, and `save_step.py` saves each step file.
These two scripts keep the records, and do not do the work of the step.
Step 4 has both halves of that split and names them as halves, thus the judged half cannot be lost behind the checked half; Step 1 and Step 3 give only the unit tests to run_app_tests.py, Step 3 those of its throwaway copy, and the writing of the code stays judgement; Step 7 runs its scripts around the writing, which stays judgement.
Steps 1, 2, 3, 4, 5 and 6 also start the app with `node`, and Step 7 does when a change lands in the wireframe pair; Step 2, Step 3, Step 4 and Step 7 drive its page with playwright-cli: these start or read what the step judges, and are not scripts of the skill.
Step 2, Step 3 and Step 7 start it on the throwaway copy that make_copy.py made, thus a server of a scan or a probe writes nothing into the local data of the app dir.

```
Step 0 - Warmup
  reads   config.yaml: llmWikiDir, skillGroups
  reads   the prompt: the app dir, the command, the target, and the requirements
  checks  that node and python answer, and, for test, reverse and doc, that playwright-cli answers
  reads   wiki/write-note/: each referenced note
  runs    imp-app/scripts/gate.py: the lifecycle, the code against its hashes, the target of a deploy and the platform,
          as gate.md gives them
          └─ runs code_hashes.py --compare
  reads   {appDir}/.imp-app.json: the phase and the history
  reads   the configs of other skills, for a first vibe: a claim on the app dir
  reads   {appDir}/app.config.json: the port
  reads   imp-app/assets/config.yaml, for deploy: the target list
  runs    imp-app/scripts/resolve_session.py --app --command --prompt --model
          └─ reads the step_0.yaml of earlier runs, and has common/scripts/save_step.py write the run record of a new run
  writes  {appDir}/.imp-app.json for an adopted app dir, but not for test or start, with lifecycle.py --run
  runs    imp-app/scripts/code_hashes.py --record, for an update with no code hashes
  writes  the step file: step_0.yaml

Step 1 - Vibe-code the App
  reads   the step file: step_0.yaml, and the vibe, update and doc entries of {appDir}/docs/History.md
  writes  the code files of {appDir}/, in the fixed shape, and the unit tests
  runs    node {appDir}/server.js, to prove each change, and stops it, and requires app.js
          └─ writes work/vibe-K-probes.txt and work/vibe-K-server.log
  runs    imp-app/scripts/run_app_tests.py --app-dir --out
          └─ writes work/unit-tests-K.json
  writes  {appDir}/docs/History.md and {appDir}/.imp-app.json: a vibe entry, the second with lifecycle.py
  writes  work/step_1-rounds.json: the entry of this round
  writes  the step file: step_1.yaml: one more round, with save_step.py --append
          └─ save_step.py reads work/step_1-rounds.json: rounds

Step 2 - Reverse-engineer the Documents
  reads   the step file: step_0.yaml, and {appDir}/docs/History.md
  runs    /gen-rsdc-app on the app dir, with {appDir}/docs/History.md
          ├─ writes {appDir}/docs/{app name}-RSDC.md and its twin, and {appDir}/docs/c4/
          ├─ writes a term into common/references/tw-keep-english.md, through the chinese skill
          └─ writes handoff/gen-rsdc-app/{yymmdd}.{N}.md, which this step reads
  runs    imp-app/scripts/make_copy.py --app-dir --out --port, with --with-docs when the page reads docs/
          ├─ reads the code files of {appDir}/, and docs/ and .imp-app.json with --with-docs
          └─ writes work/{app name}-copy-K/: the throwaway copy that the scan runs on
  runs    node work/{app name}-copy-K/server.js, on a spare port, and playwright-cli from work/, and stops the server
          ├─ writes the snapshots in work/.playwright-cli/ and work/reverse-K-{what}.yaml
          └─ writes work/reverse-K-server.log
  writes  {appDir}/docs/Wireframe.md, from imp-app/assets/Wireframe-tmp.md
  runs    /chinese on {appDir}/docs/Wireframe.md, and declines its commit
          ├─ writes {appDir}/docs/Wireframe-tw.md
          ├─ writes a term into common/references/tw-keep-english.md, when the run decides one
          └─ writes work/reverse-K-parity-wireframe.txt
  writes  {appDir}/.imp-app.json: a reverse entry, with lifecycle.py
  writes  {appDir}/docs/History.md: a reverse entry
  writes  the step file: step_2.yaml, with save_step.py --last

Step 3 - Update the Code
  reads   the step file: step_0.yaml, and the update entries of the cycle in {appDir}/docs/History.md
  reads   {appDir}/docs/: where each requirement will land
  reads   {appDir}/docs/c4/workspace.dsl: copied into the draft, when a landing changes the structure of the C4 model
  writes  work/dsl-draft-K/workspace.dsl: the draft of the C4 model, when a landing changes its structure
  writes  the code files of {appDir}/, and the unit tests
  runs    imp-app/scripts/make_copy.py --app-dir --out --port
          ├─ reads the code files of {appDir}/
          └─ writes work/{app name}-copy-K/: the throwaway copy that the probes run on
  runs    node work/{app name}-copy-K/server.js, on a spare port, for the probes, and stops it
          ├─ writes work/update-K-probes.txt and work/update-K-server.log
          └─ runs playwright-cli from work/, for an obligation proved on the page, and writes the snapshots in work/.playwright-cli/
  runs    imp-app/scripts/run_app_tests.py --app-dir work/{app name}-copy-K --out
          └─ writes work/unit-tests-K.json
  writes  {appDir}/docs/History.md and {appDir}/.imp-app.json: an update entry, the second with lifecycle.py
  writes  the step file: step_3.yaml: one more update, with save_step.py --append

Step 4 - Test the App
  reads   the step file: step_0.yaml
  runs    imp-app/scripts/run_app_tests.py --app-dir --out
          └─ writes work/unit-tests-K.json
  runs    node {appDir}/server.js, as a background process, and playwright-cli from work/
          ├─ writes the snapshots in work/.playwright-cli/ and work/test-K-{what}.yaml
          └─ writes work/test-K-server.log
  reads   {appDir}/docs/Wireframe.md: the page is reconciled against it
  writes  {appDir}/docs/History.md: a test entry
  writes  the step file: step_4.yaml: one more test, with save_step.py --append

Step 5 - Start the App
  reads   the step file: step_0.yaml
  runs    node {appDir}/server.js, as a background process, and asks /healthz
  writes  the step file: step_5.yaml: one more start, with save_step.py --append

Step 6 - Deploy the App to a Target
  reads   the step file: step_0.yaml
  runs    node {appDir}/server.js, to prove that the app starts here
  runs    imp-app/scripts/deploy_app.py --app-dir --target --out
          ├─ reads imp-app/assets/config.yaml: the target list
          ├─ writes the code and its own app.config.json into each target app dir
          └─ writes work/deploy-<target>-K.json
  writes  {appDir}/.imp-app.json: a deploy entry for each target, with lifecycle.py
  writes  {appDir}/docs/History.md: a deploy entry
  writes  the step file: step_6.yaml: one more deploy for each target, with save_step.py --append

Step 7 - Write the Documents
  reads   the step file: step_0.yaml, and the update entries of the cycle in {appDir}/docs/History.md
  runs    imp-app/scripts/code_hashes.py --compare --diff --out
          └─ writes work/code-diff-K.txt, when git tracks a code file that changed
  runs    imp-app/scripts/run_app_tests.py --app-dir --out, when a code file changed
  runs    imp-app/scripts/make_copy.py --app-dir --out --port, when a change lands in the wireframe pair,
          with --with-docs when the page reads docs/
          ├─ reads the code files of {appDir}/, and docs/ and .imp-app.json with --with-docs
          └─ writes work/{app name}-copy-K/: the throwaway copy that the scan runs on
  runs    node work/{app name}-copy-K/server.js, on a spare port, and playwright-cli from work/, and stops the server
          ├─ writes the snapshots in work/.playwright-cli/ and work/doc-K/{what}.yaml
          └─ writes work/doc-K/server.log
  writes  {appDir}/docs/: each change, in the English half of each pair, the English RSDC by
          common/skills/asd-ste/references/ste-rules.md
  reads   {appDir}/.imp-app.json: the run of the last doc entry, and the step_7.yaml of that run:
          the run of the c4 skill of the previous doc, and its codeHashes
  runs    /c4 on the app dir, with diff: work/code-diff-K.txt and previous run: the run of the c4 skill
          of the previous doc, when there are both
          ├─ reads the code diff, and checkpoints/c4/<that run>/model.yaml
          └─ writes {appDir}/docs/c4/
  runs    common/scripts/check_rsdc.py --rsdc --c4 --work-dir --forbid
          └─ writes work/doc-K/c4-export/, work/doc-K/ste/ and work/doc-K/rsdc-check-c4.txt
  reads   work/doc-K/ste/{app name}-RSDC.txt, and runs check_rsdc.py again after each correction
  runs    /chinese on each English half that this doc changed, and declines its commit
          ├─ writes {appDir}/docs/{app name}-RSDC-tw.md and Wireframe-tw.md
          ├─ writes a term into common/references/tw-keep-english.md
          └─ writes work/doc-K/parity-rsdc.txt and work/doc-K/parity-wireframe.txt
  runs    common/scripts/check_rsdc.py --tw --keep --forbid
          └─ writes work/doc-K/rsdc-check-tw.txt
  runs    imp-app/scripts/code_hashes.py --record
  writes  {appDir}/docs/History.md and {appDir}/.imp-app.json: a doc entry, the second with lifecycle.py
  writes  the step file: step_7.yaml: one more doc, with save_step.py --append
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
 ├─⇄ imp-app/scripts/gate.py, gate.md and gate-tw.md: the rules that Step 0 runs, their messages and their exit codes
 │     └─⇄ imp-app/scripts/test_gate.py: the cases that examine the script
 ├─⇄ imp-app/scripts/lifecycle.py, lifecycle.md and lifecycle-tw.md: the entry that each command appends, and its rules
 │     └─⇄ imp-app/scripts/test_lifecycle.py: the cases that examine the script
 ├─⇄ imp-app/scripts/resolve_session.py, code_hashes.py, make_copy.py, run_app_tests.py and deploy_app.py
 │     what each step says that each script does, its arguments, its JSON and its exit status
 │     ├─ code_hashes.py is tested by test_code_hashes.py, and make_copy.py by test_make_copy.py
 │     └─ make_copy.py takes the code files from code_hashes.py: a change to that list changes the copy
 ├─⇄ imp-app/assets/Wireframe-tmp.md: the wireframe pair that Step 2 writes and Step 7 changes
 ├─⇄ imp-app/assets/config.yaml: the target list that Step 0 and Step 6 read
 ├─▶ common/skills/gen-rsdc-app/SKILL.md: its prompt, the design pair and its handoff file, which
 │     Step 2 reads; and RSDC-App-tmp.md, the design template of the design pair
 ├─▶ common/skills/c4/SKILL.md: the C4 model that Step 7 has it draw again, and that Step 3 copies into its draft;
 │     the lines diff: and previous run: of its prompt, and based_on of its step_1.yaml, which Step 7 gives and reads
 ├─▶ common/scripts/check_rsdc.py: the checks of Step 7, with --c4, --work-dir, --tw, --keep and --forbid
 ├─▶ common/references/RSDC-Standard.md: what each chapter of the design pair holds, which MUST FOLLOW obeys and Step 0 checks
 ├─▶ common/skills/asd-ste/references/ste-rules.md: the STE rules by which Step 7 writes the English RSDC
 ├─▶ common/skills/chinese/SKILL.md: the twin of the wireframe pair that Step 2 has it write, and the twins that Step 7 has it write
 ├─▶ external/skills/playwright-cli: how Step 2, Step 3, Step 4 and Step 7 drive the page, and the -- of MUST FOLLOW
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/run-data-rules.md: the step files, the run record, the Working Dir and the handoff file of a run
 ├─▶ common/scripts/save_step.py and save_step.md: the script that resolve_session.py and each step run,
 │     with --append for a step file that grows and --next-k for each {K}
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

- `run_skill_checks.py imp-app`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `/check-skill imp-app`: each check shows no problem, or you make a decision about each result.
- Run the skill on a test app in `experiment/<name of the app>`, as the section "Test Apps" of `AGENTS.md` tells, once for each command in the order of the lifecycle: make sure that vibe is refused after reverse, and that reverse is refused after the first update.

# Tracked Dependencies

To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

```
imp-app/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/skills/chinese/SKILL.md
  ─▶ common/skills/c4/SKILL.md
  ─▶ common/skills/gen-rsdc-app/SKILL.md
  ─▶ common/scripts/check_rsdc.py
  ─▶ common/references/RSDC-Standard.md
  ─▶ common/skills/asd-ste/references/ste-rules.md
```

When `depends_on.py check` shows a file as CHANGED, make SKILL.md and this README.md agree with the change.
Then record the file again with `depends_on.py record`.
