---
name: imp-dodo-ctl
description: >-
  The SOP for developing DodoCtl - the local control surface for a workspace's dodo tasks,
  an Express server that lists the tasks of a dodo file, starts one on a click, and streams
  its output to a Pass or Fail verdict. Each workspace assembles its own under the name its
  config gives (InvForgeCtl, InvTradeCtl, InvFeedCtl). Use it for any change to DodoCtl - another dodo file,
  a change to what a task card shows, a parser fix, a new endpoint, a change to how a run is
  streamed - and to assemble the app directory afterwards. It carries no architecture and no
  UI detail of its own. What the app must be lives in the design document, what the page
  contains lives in the wireframe, and this skill says which component each step builds
  against which section, how the folder is assembled, and how each change is proved and
  recorded.
---

# TERMINOLOGY

Terms that mean the same thing in every skill.

- **`run step N`** — a selector at the end of a prompt, which identifies one step.
- **Run Number** — the number of one run, `{yymmdd}.{N}`.
  `{N}` is the sequence number of the run of this skill on that date, and it starts at 1.
- **Working Dir** — the directory for one run, which holds all the working data of the run: its step files and its temporary files.
  In this skill, it is the Checkpoint Dir, and **CONFIGURATION** gives it.
- **Checkpoint Dir** — a Working Dir in `checkpoints\` at the root of the workspace.
- **Step file** — the `step_{N}.yaml` in the Working Dir.
- **Run record** — the file that records the prompt, the AI model, the time and the result of one run.
- **MD report** — the Markdown report that a skill writes into the report directory of the workspace, in a folder that has the name of that skill.
- **no forward-reference** — the rule that a step must never depend on a step that comes after it.
  Naming a later step to route control flow does not break it; borrowing that step's output does.

# DEDICATED TERMINOLOGY

Terms specific to this skill's domain.
The glossary owns each definition — a step uses the term rather than restating what it means.

- **the app** — DodoCtl: an Express server started with `node server.js`, serving one page that lists the tasks of a dodo file and runs them.
  Each workspace assembles its own, with the name that `dodoCtl.config.title` of the **skill config** gives: InvForgeCtl in InvestForge, InvTradeCtl in InvestTrade, InvFeedCtl in InvestFeed.
  Unlike the other apps in this workspace it has installed dependencies; the **design document**'s section 4.3 says what that costs.
- **design document** — [references/DodoCtl-RSDC.md](references/DodoCtl-RSDC.md).
  Written to the **RSDC** standard, it decides *what the app must be*.
  This skill decides *how to build and prove it*.
- **RSDC** — Requirements, Specification, Design, Coding: the four numbered parts of the **design document**.
- **wireframe** — [references/Wireframe.md](references/Wireframe.md): the page's element inventory — every panel, control, card part and state — read off the **running** page rather than written from the markup.
- **component** — one implementable piece of **the app**, listed in the **design document**'s section 3.2.
  Exactly one step below owns each.
- **contract** — the **design document** sections, plus the **wireframe** for the page, that decide what one **component** must do.
- **acceptance** — the **component**'s row in the **design document**'s section 4.4.
  It is the only definition of "proved" this skill has.
- **app dir** — the directory the app runs from, named by `dodoCtl.appDir` in the **skill config**.
  It is a **build product**, except for the **untouchable directories**.
- **build product** — a file this skill's assembly writes over.
  Editing one is lost at the next assembly, with no diff left to show what went.
- **untouchable directories** — `node_modules\` and `.doit-db\` inside the **app dir**.
  The first is the result of an install, the second is the app's own run state.
  Assembly never writes either, and neither is source.
- **skill root** — `{skillGroups.common}\skills\imp-dodo-ctl\`, which holds every **component**, the **design document**, the **wireframe** and **build_app.py**.
- **build_app.py** — the assembler, [build_app.py](build_app.py) at the **skill root**.
  It reads the **skill config**, copies the components over the **app dir** and writes the **app config**.
  It is this skill's own tool, not part of the app — the app never assembles itself.
- **app config** — the `app.config.json` beside the app dir's `server.js`, carrying the port and the dodo files with their task lists.
  Another app in this workspace reads it too; section 2.2 says what that constrains.
- **skill config** — the `dodoCtl` block of the workspace [config.yaml](config.yaml), which `gen_config.py` makes from the `dodoCtl` block of `config.shared.yaml`.
  It carries `dodoCtl.appDir` and the **app config keys**, and is the one place a value the app reads is written down.
  It lives in the workspace rather than in the **skill root** because each workspace assembles its own app from this one skill.
  Change it in `config.shared.yaml`, never in `config.yaml`.
- **app config keys** — the keys of the **skill config**'s `dodoCtl.config` block.
  **build_app.py** copies each into the **app config** under the same name; it renames nothing.
- **dodo file** — a Python file of `task_*` functions that the app lists and runs.
  It is the app's **input**, not part of it, and it lives outside the **app dir**.
- **probe dodo file** — a dodo file written for a verification run, carrying trivial tasks with known outcomes.
  It is how a run state is reached without starting a task of this workspace.
- **the handler** — the app's mountable entry: one call to `createApp()` prepares the app and returns the function that answers a request, with no port bound.
  Component 7 of section 3.2.
- **the deviations** — the **design document**'s section 4.3: the ways this app departs from the workspace's standard app shape, each recorded with what it costs.

# CONFIGURATION

Concrete values this skill runs with.

- **skill root** — `{skillGroups.common}\skills\imp-dodo-ctl\`.
- **skill config** — the `dodoCtl` block of `config.yaml` at the workspace root.
- **shared report rules** — `{skillGroups.common}\rules\report-md-rules.md` and `{skillGroups.common}\rules\run-data-rules.md`.
- **save_step.py** — `{skillGroups.common}/scripts/save_step.py`.

- **Working Dir** — the Checkpoint Dir, `checkpoints\imp-dodo-ctl\{yymmdd}.{N}\`, which holds the step files, and every copy of the app and every **probe dodo file** that a verification makes.

- **Run record** — `database\skill-runs\imp-dodo-ctl\{yymmdd}.{N}.yaml`.
- **MD report** — `{reportDir}\imp-dodo-ctl\imp-dodo-ctl-{yymmdd}.{N}.md`, where the Run Number is the Working Dir's, and `reportDir` comes from the workspace [config.yaml](config.yaml) (resolved in Step 0) — never hardcode the report directory.
  Its **Run record** field gives the path of the run record.

# MUST FOLLOW

- Must run workflow step by step, and display each step number.
- Each step must be self-contained.
  **No forward-reference.**
- A step that a program can do deterministically must be run as a script.
  A step that needs reading, judgement, or summarization **must not** be scripted — write it as natural-language instructions for the agent to perform directly.
- **Honor a `run step N` selector**: run Step N, then stop; never a later step.
  `run step 0` starts a new run.
  A `run step N` with N greater than 0 gets no new Run Number: it continues the newest run of this skill, the one with the largest Run Number in `database\skill-runs\imp-dodo-ctl\`, reads what it needs from the step files of that run, and adds its prompt to the run record of that run with **save_step.py**: the save of Step N also gives `--prompt "<canonical skill invocation>" --model "<model>"`.
  If this skill has no run yet, say so and stop.
- **The design document is the source of record.**
  Where the code and the design disagree, the design wins and the code changes — unless the disagreement is itself the finding, in which case say so and change the design first.
- **A design change is a design change first, and in both languages.**
  Behaviour that is asked for is written into `DodoCtl-RSDC.md` and `DodoCtl-RSDC-tw.md` in the same run, under the same section number, before any component moves.
  Two files that drift no longer say what the app is; they argue about it.
  A page change is a **wireframe** change too, in both languages, re-scanned off the running page — element by element off the live DOM, reaching each state before writing it down.
- **This skill carries no architecture and no UI detail.**
  What the app must be is in the **design document**; what the page contains is in the **wireframe**.
  A step names its **contract** and its **acceptance** and stops there.
  A rule, an endpoint, a field, a file layout, a panel or a card part repeated here is a second copy of something that already has a home, and the two will drift.
- **A step's Purpose says why it is a step, not what its component does.**
  What the component does is the *one job* column of the **design document**'s section 3.2.
  A Purpose that slides into describing the component has become architecture, which the rule above forbids.
- **Never start a task of this workspace to test the UI.**
  Every configured task does real work — crawls, reports, dashboard uploads — and one of them opens an application and runs eight test suites.
  A run state is reached with a **probe dodo file** on a spare port, never by clicking Run on something real.
  This is the destructive-action fence for this app, and there is no version of "just once to check" that is inside it.
- **Never write the untouchable directories.**
  Assembly leaves `node_modules\` and `.doit-db\` exactly as it found them.
  The first would cost an install to rebuild; the second is the app's own run state, and destroying it mid-run is how a task dies with a database error that looks like a bug in the app.
- **Edit the components under the skill root, never the app dir.**
  The app dir is a **build product**; an edit there is lost at the next assembly with no diff left to show what went.
- **Never widen a guard to make a change work.**
  The guards are the **design document**'s section 4.2.
  If a change is blocked by one, the change is wrong: say so and propose the version that is not.
  Note which guard carries the most weight here: listing a dodo file **executes** it, so the configured allow-list is what stands between a browser and arbitrary code.
- **The deviations are removed deliberately or not at all.**
  Section 4.3 records where this app departs from the workspace's standard shape and what each departure costs.
  Adopting the standard shape is a decision to take on its own, with the app re-proved afterwards — never a side effect of a change that was about something else.
- **Build to the contract, then check against the acceptance.**
  Read the named sections before touching a component, implement to them, and prove the component against its row in section 4.4 — not against a checklist written here.
- **Prove a change against the running app, not against the code.**
  A step ends when the app was started, the changed path was exercised, and what came back was read and quoted — not when the code looks right.
  For the page that means reading the live DOM after its script has run: a page can answer 200 on every request and still render nothing.
- **Leave the tree as it was found.**
  Verification that copies the app or writes a **probe dodo file** puts the copy and the probe in the Working Dir, and leaves them there: the skill removes nothing from the Working Dir.
  Verification that started a server on a spare port stops it before the run ends.
  Stop a probe server **by its port**, never by a command-line pattern — `node server.js` matches every other app in this workspace, and killing them is not something the user asked for.
- **Every step that changes something writes it into the MD report before it ends**, as its own `### ` block under `## Changes`, so a single-step run leaves a record too.
- Follow `{skillGroups.common}\rules\report-md-rules.md` for the MD report's header and shape.
- **save_step.py** gets the Run Number, writes the step files and updates the run record, as [save_step.md]({skillGroups.common}/scripts/save_step.md) tells.
- Obey [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) for the Working Dir of a run.
- **Before the skill ends, display the MD report and run record paths** — show only the two paths, never their contents, and render both as clickable Markdown links, never as inline code or plain text.
  - Link the **MD report** with the Markdown link that `.venv/bin/python3 {skillGroups.common}\scripts\obsidian_link.py {reportDir}\imp-dodo-ctl\imp-dodo-ctl-{yymmdd}.{N}.md --md` prints — the root of the workspace is an Obsidian vault, so the link opens the report in Obsidian.
    Show a warning of the script to the user; if the script exits 1, stop, and tell the user to make the root of the workspace an Obsidian vault, as step 8 of forge-setup.md in the `common` skill group tells.
  - Link the **run record** with a workspace-relative, forward-slash target (e.g. `[{yymmdd}.{N}.yaml](database/skill-runs/imp-dodo-ctl/{yymmdd}.{N}.yaml)`).
  - Do this for every run, including a partial one such as `run step 0`.

# Prompt Examples


## Prompt 1

```
/imp-dodo-ctl
add ../InvReport/dodo.py as another file
```

## Prompt 2

```
/imp-dodo-ctl
run step 11
```

## Prompt 3

```
/imp-dodo-ctl
The heading says "InvForgeCtl — nope.py" for a file that was refused.
Leave it on the previous file until the task list actually loads.
```


# Workflow

Steps 1 to 10 each own one **component**.
They all run the same way, and the shared shape is stated once here rather than repeated ten times:

1. **Read the contract** — the **design document** sections the step names, plus the **wireframe** for a page step.
   It decides what the component must do.
2. **Decide whether the step runs.**
   It runs when the change touches this component, or when the component is missing, or when it disagrees with its contract.
   Otherwise say it was skipped and why.
3. **If the change alters the contract, change the contract first** — both languages, same section number — and for the page, re-scan the **wireframe** off the running page.
4. **Build or change the component** under the **skill root** to match the contract.
5. **Prove it** against the component's **acceptance**, with the app running.
   Quote what came back.
6. **Record it** in the step file of the step and as a `### ` block under `## Changes` in the MD report: the contract sections read, what changed, and the proof.

**None of Steps 1 to 10 is scripted.**
Every one of them turns on reading a contract and judging code against it, and the rule in **MUST FOLLOW** says such a step is written as instructions rather than as a program.
Step 11 is the exception: assembling the folder is deterministic, so it runs **build_app.py**.

None of that needs restating inside a step.
What each step below adds is a **Purpose**, the component it owns, its contract sections, and nothing else.

**Purpose says why the step exists as a step** — what this skill would lose by folding it into its neighbour.
It never says what the component does: that is the *one job* column of the **design document**'s section 3.2, and a second copy of it here would drift from the first.


## Step 0 - Warmup

- **Purpose**: Turn the prompt into a plan — which components, against which sections — and settle any contract change before a line of code moves.

- Run `.venv` first.
  It is needed for **build_app.py**, and it is the environment the app's own children resolve to.

- Confirm Node and `doit` are available (`node --version`, `doit --version`).
  The app targets whatever is already on this machine.

- Read the workspace config [config.yaml](config.yaml) at the workspace root and resolve:
  - **`reportDir`**: the MD report root, from the root of the workspace — this skill's reports go under `{reportDir}\imp-dodo-ctl\`.
  - **`skillGroups`**: the group name -> skills-root map — the **skill root** is `{skillGroups.common}\skills\imp-dodo-ctl\`, and the **shared report rules** are under `{skillGroups.common}\rules\`.
  - **`dodoCtl`**: the **skill config**.
  - Substitute the resolved values wherever `{reportDir}` or `{skillGroups.common}` appears in the steps below (including in commands).
  - If `config.yaml` is missing or a needed key is absent, stop and ask the user.

- Read the **skill config** for `dodoCtl.appDir` and the **app config keys**.
  A key the app reads belongs in it and nowhere else.
  If the workspace has no `dodoCtl` block, stop, and tell the user to add one to `config.shared.yaml` and run `gen_config.py`.

- Check the below files exist before running the workflow.
  - `{skillGroups.common}\skills\imp-dodo-ctl\build_app.py`
  - `{skillGroups.common}\skills\imp-dodo-ctl\references\DodoCtl-RSDC.md`
  - `{skillGroups.common}\skills\imp-dodo-ctl\references\Wireframe.md`

- The prompt takes one of the forms shown in **Prompt Examples** above.
  Parse it for:
  - **the change** — what the app must do differently, in the user's own words.
    A prompt naming the app with no verb is asking what to change, not asking for a rebuild.
  - **the step selector** — `run step N`, when present.

- If a required input is missing, ask the user for it.

- Read the **design document** and, when the change touches the page, the **wireframe**.
  Then say which **components** the change touches and which sections of the contract each will be built against.
  Get that agreed before anything moves.

- Decide whether the change alters the contract.
  If it does, say which sections move, and change both language halves under the same section number before any component does.
  A change that only alters *how* something is built alters no section.

- Say whether the change touches one of **the deviations**.
  If it does, say so plainly and settle it as its own decision before anything moves — it is not carried along by a change that was about something else.

- Save the canonical skill invocation for reference in later steps.

- Get the Run Number and write the run record with **save_step.py**: `.venv/bin/python3 {skillGroups.common}/scripts/save_step.py --skill imp-dodo-ctl --new-run --prompt "<canonical skill invocation>" --model "<model>"`.
  It prints the Run Number and makes the Working Dir.

- Update the run record with **save_step.py**, which also writes `step_0.yaml`: `--run <run_number> --step 0`, with `--set` and `--json` for `step`, `runNumber`, `workingDir`, `mdReport`, `change`, `componentsTouched`, `contractSections`, `contractChanged`, `deviationsTouched`, `appDir`, `appConfigKeys`.
  Creating the MD report file is optional in this step since there may not be meaningful results yet.


## Step 1 - The app config

- **Purpose**: Push the change into configuration wherever it will go.
  A dodo file or a task added here is a change no later step has to make.

- **Component**: app config — the `dodoCtl.config` block of the **skill config**, written in `config.shared.yaml`.

- **Contract**: **design document** section 2.2 for what the config carries, how its order is used and what it refuses, and 3.2 for the boundary.

- **Acceptance**: the *App config* row of section 4.4.

- Two things this step owns that the contract does not, because they are about assembly rather than about the app:
  - A new key goes into the **skill config**'s `dodoCtl.config` block, where the indentation is what says it reaches the app.
    A key outside that block is one this skill reads and the app never does.
  - A new key carries a comment saying what it is for and what changing it costs — including that this config is read once at startup, so every change to it needs a restart.

- Update the run record with **save_step.py**, which also writes `step_1.yaml`: `--run <run_number> --step 1`, with `--set` and `--json` for `ran`, `contractSections`, `keysAdded`, `keysChanged`, `proof`.


## Step 2 - The interpreter resolver

- **Purpose**: Everything else in the app runs as a child of what this decides, so a wrong answer here is invisible until a task fails for a reason that has nothing to do with the task.

- **Component**: interpreter resolver — `server\app.js`, `findExecutable` and the child environment.

- **Contract**: **design document** section 2.3 for the search order, the fallback and the child environment, and 3.2 for the boundary that keeps every other component from choosing an interpreter.

- **Acceptance**: the *Interpreter resolver* row of section 4.4.

- Update the run record with **save_step.py**, which also writes `step_2.yaml`: `--run <run_number> --step 2`, with `--set` and `--json` for `ran`, `contractSections`, `changed`, `resolvedPython`, `resolvedDoit`, `proof`.


## Step 3 - The task parser

- **Purpose**: It is the only component that reaches into a dodo file, and it does so by executing it — which makes it both the app's most useful trick and the place a guard failure would cost the most.

- **Component**: task parser — `server\app.js`, the `/api/tasks` route and its Python child.

- **Contract**: **design document** section 2.4 for what is reported and every outcome a call can end in, 2.2 for the filtering and ordering it applies, 4.2 for the guards, and 3.2 for the boundary that keeps it from starting anything.

- **Acceptance**: the *Task parser* row of section 4.4.
  Note what it asks for beyond the happy path: an unconfigured file, a file whose import fails, and the answer-exactly-once rule that a failed spawn tests.

- Update the run record with **save_step.py**, which also writes `step_3.yaml`: `--run <run_number> --step 3`, with `--set` and `--json` for `ran`, `contractSections`, `changed`, `filesListed`, `outcomesChecked`, `proof`.


## Step 4 - The task runner

- **Purpose**: It is the component that starts real work on the user's machine, and its acceptance is the only place the fence around that work is actually exercised.

- **Component**: task runner — `server\app.js`, the `/api/run/:task` route.

- **Contract**: **design document** section 2.5 for the frames, the single `done`, the disconnect behaviour and the database annotation, 4.2 for the name pattern and the answer-once rule, and 3.2 for the boundaries either side of it.

- **Acceptance**: the *Task runner* row of section 4.4.
  Both verdicts are produced by a real run against a **probe dodo file** — never by starting a task of this workspace.

- Update the run record with **save_step.py**, which also writes `step_4.yaml`: `--run <run_number> --step 4`, with `--set` and `--json` for `ran`, `contractSections`, `changed`, `verdictsProved`, `probeDodoFile`, `proof`.


## Step 5 - The stdin relay

- **Purpose**: It is the one path that writes into a process somebody else started, so the question of which process it may write to is the whole of it.

- **Component**: stdin relay — `server\app.js`, the `/api/input/:task` route and the running-process map.

- **Contract**: **design document** section 2.6 for the payload, the outcomes and the keying consequence, 4.2 for the name pattern, and 3.2 for the boundary against the runner.

- **Acceptance**: the *Stdin relay* row of section 4.4.

- Update the run record with **save_step.py**, which also writes `step_5.yaml`: `--run <run_number> --step 5`, with `--set` and `--json` for `ran`, `contractSections`, `changed`, `outcomesChecked`, `proof`.


## Step 6 - The run database allocator

- **Purpose**: It exists because of a constraint outside the app — one process per database — and it is the only component whose acceptance is about two runs at once rather than one.

- **Component**: run database allocator — `server\app.js`, `dbFileFor` and the database directory.

- **Contract**: **design document** section 2.7 for the naming, the constraint it answers and the condition under which splitting is safe, and 3.2 for the boundary against the runner.

- **Acceptance**: the *Run database allocator* row of section 4.4.

- Re-check the condition section 2.7 names whenever a task is added: a task using `file_dep` or `targets` is the case that splitting the database stops being safe for.

- Update the run record with **save_step.py**, which also writes `step_6.yaml`: `--run <run_number> --step 6`, with `--set` and `--json` for `ran`, `contractSections`, `changed`, `concurrentRunsProved`, `untouchablesIntact`, `proof`.


## Step 7 - The request handler

- **Purpose**: Both halves of being mountable meet here, and neither is visible in a reading — an unguarded bind only shows when the file is required, and a rooted address only when the app is served under a path.
  It gets a step whose acceptance exercises both.

- **Component**: the handler — `server\app.js`, `createApp`.

- **Contract**: **design document** section 2.11 for mounting and for what is resolved at prepare time, 2.8 for the endpoints it answers, 4.2 for the guards, and 3.2 for the boundaries against the components whose routes it carries and against the server entry.

- **Acceptance**: the *Request handler* row of section 4.4.
  It is proved through the handler itself and through a host that mounts it under a prefix — an exported entry that has never been called is a claim, not a component.

- Update the run record with **save_step.py**, which also writes `step_7.yaml`: `--run <run_number> --step 7`, with `--set` and `--json` for `ran`, `contractSections`, `changed`, `portsBound`, `mountedUnderPrefix`, `proof`.


## Step 8 - The server entry

- **Purpose**: It owns the one thing nothing else may own — the address — and its acceptance is the only place a failure to *not* listen can be caught.

- **Component**: server entry — `server\server.js`.

- **Contract**: **design document** section 2.1 for starting, the startup line and loading without starting, 2.2 for the port it reads, and 3.2 for the boundary against the handler.

- **Acceptance**: the *Server entry* row of section 4.4.

- Update the run record with **save_step.py**, which also writes `step_8.yaml`: `--run <run_number> --step 8`, with `--set` and `--json` for `ran`, `contractSections`, `changed`, `startupLine`, `proof`.


## Step 9 - The page shell

- **Purpose**: It is the one component whose correctness is a question about a browser rather than about a process, so it is proved by scanning rather than by calling.

- **Component**: page shell — `server\public\index.html`, its markup and styling.

- **Contract**: [references/Wireframe.md](references/Wireframe.md) for what the page contains, **design document** section 4.1 for loading nothing external, and 3.2 for the boundary against the behaviour it shares a file with.

- **Acceptance**: the *Page shell* row of section 4.4.

- Update the run record with **save_step.py**, which also writes `step_9.yaml`: `--run <run_number> --step 9`, with `--set` and `--json` for `ran`, `contractSections`, `changed`, `wireframeRescanned`, `proof`.


## Step 10 - The page behaviour

- **Purpose**: Its states are reachable only by driving the running page into each one, and two of them cannot be reached at all without running something — which is why this step is the one that owns the probe.

- **Component**: page behaviour — `server\public\index.html`, its inline script.

- **Contract**: **design document** section 2.9 for what the page does with each response, how values reach it and how it addresses the server, 2.11 for being served under a prefix, 2.10 for the defects it already has, 4.2 for the escaping rule, and [references/Wireframe.md](references/Wireframe.md) sections 5 and 6 for the states.

- **Acceptance**: the *Page behaviour* row of section 4.4.
  Every state is reached on a running app and read off the live DOM; a state that was reasoned about rather than opened does not count as proved.

- Update the run record with **save_step.py**, which also writes `step_10.yaml`: `--run <run_number> --step 10`, with `--set` and `--json` for `ran`, `contractSections`, `changed`, `statesReached`, `probeDodoFile`, `proof`.


## Step 11 - Assemble and prove the folder

- **Purpose**: Prove the assembled folder is the app that was just proved, and that the two directories assembly must not touch are exactly as they were.

- **Component**: runnable folder — `server\package.json`, `server\gitignore`.
  If the change altered how the app is started, what is configurable, or what must be installed, they say so before this step ends.

- **Contract**: **design document** sections 3.3 for the app dir layout, 4.1 for the dependencies, and 1.4 for what the assembled folder must be able to do.

- **Acceptance**: the *Runnable folder* row of section 4.4, plus the *Task parser*, *Task runner*, *Request handler*, *Server entry*, *Page shell* and *Page behaviour* rows re-run from the **app dir** rather than from the **skill root**.

- Run **build_app.py** from the workspace root, which owns the assembly deterministically.
  - Example: `python {skillGroups.common}\skills\imp-dodo-ctl\build_app.py`
  - Add `--dry-run` first to read what it will write without writing it.

- The script:
  1. Reads the **skill config** and refuses any key of the `dodoCtl.config` block it cannot carry.
  2. Resolves the **app dir** from `dodoCtl.appDir`.
  3. Copies every **component** over the app dir, leaving the **untouchable directories** alone.
  4. Writes the **app config** from the `dodoCtl.config` block, each key under the same name.
  5. Prints what it wrote, which keys it applied, and what it deliberately left alone.

- Prove the assembly reproduces what was proved:
  1. Diff each assembled file against its component under the **skill root** — they must be byte-identical.
  2. Confirm the **app config** carries every key of the `dodoCtl.config` block, under the same name, and invents none.
  3. Confirm the **untouchable directories** are exactly as they were before the assembly ran, by entry count and by modification time.
  4. Start the app from the **app dir** with the one command section 2.1 names, and confirm it comes up.
  5. Exercise the paths the change touched and quote what came back.
  6. Confirm the app dir matches section 3.3, and that **the deviations** are still the two section 4.3 lists and no more — a third that appeared without being decided is a regression.

- A byte difference at (1) means **build_app.py** is not reproducing the app that was proved.
  That is a defect in **build_app.py**, not a note for later.
  A change at (3) means assembly touched an install or the app's own run state, which is worse.

- Save MD report file.
  Append and display an **Assembly** section:
  - **Summary line**: what changed about the app, and the one command that starts it.
  - **Components table** with columns:
    - **Component**: its name in the **design document**'s section 3.2.
    - **Contract**: the sections it was built against this run.
    - **Changed**: what this run did to it, or `—`.
  - **Verification table** with columns:
    - **Check**: what was run.
    - **Result**: what came back, quoted rather than characterized.
  - **Design**: which sections of the **design document** moved, in both languages, and whether the **wireframe** was re-scanned — or that neither changed.
  - **Open**: what the change revealed and did not fix, including any of **the deviations** it ran into.

- Update the run record with **save_step.py**, which also writes `step_11.yaml`, with `--last`, because it is the last step: `--run <run_number> --step 11 --last`, with `--set` and `--json` for `appDir`, `filesWritten`, `configKeysApplied`, `diffClean`, `untouchablesIntact`, `deviations`, `proof`.
