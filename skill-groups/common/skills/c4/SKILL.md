---
name: c4
description: Draws the C4 model of an app from its source code, never from its RSDC - people, external systems, containers, components, relationships, one dynamic flow for each action a person starts and the deployment, each element citing the file it comes from; asks for the deployment when neither the source nor an earlier run gives it; writes workspace.dsl in English Structurizr DSL into the app's docs/c4 (a skill's references/c4) or a dir the prompt names, with ids from the source, keeps each element's name on an update and lists what was added, removed and renamed; checks it with the local structurizr validate and inspect, and counts each view from its JSON export; exports each view as mermaid into views/; opens Structurizr local in the background, which adds workspace.json and .structurizr. macOS and Linux only. Use it to draw a C4 model, an architecture diagram, a system context, container, component, dynamic or deployment diagram, or Structurizr diagrams of an app or of the programs a skill runs.
---

# TERMINOLOGY

- **`run step N`** — a selector at the end of a prompt, which identifies one step.
- **Run Number** — the number of one run, `{yymmdd}.{N}`.
- **Working Dir** — the directory for one run, which holds all the working data of the run: its step files, its data files and its temporary files.
- **Checkpoint Dir** — a Working Dir in `checkpoints\` at the root of the workspace.
- **Step file** — the `step_{N}.yaml` in the Working Dir.
- **Run record** — the file that records the prompt, the AI model, the time and the result of one run.

# DEDICATED TERMINOLOGY

- **app** — the directory that the prompt names: the root of an app, for example `InvFinSight`, or the directory of a skill, which holds its `SKILL.md`.
  The model shows its source: for a skill, the programs that the skill runs, and not its steps.
- **C4 Dir** — the directory that holds **workspace.dsl** and the **view files**: the directory that the prompt names after the **app**, or else `docs\c4\` in an app, and `references\c4\` in a skill.
  A different skill names one when its RSDC is not in the **app**, thus the model is beside the RSDC.
  Structurizr local adds its `workspace.json` and `.structurizr\` there.
- **workspace.dsl** — the file in the **C4 Dir** that holds the C4 model and its views in Structurizr DSL.
- **previous.dsl** — the copy in the Working Dir of **workspace.dsl** as Step 0 finds it, before this run writes it again.
  A first run has none.
- **view files** — the directory `views\` in the **C4 Dir**: one `structurizr-<key>.mmd` for each view, the mermaid diagram that `structurizr export -format mermaid` writes.
  A different skill embeds them in an RSDC without a change.
- **model.yaml** — the file in the Working Dir that holds the C4 model that Step 1 reads from the source of the **app**, before any DSL is written.
  Each item has an `id`, the identifier that **workspace.dsl** uses, and a `source`, the path of the file of the app that it comes from, from the root of the app; two or more paths are separated by `, `.
  Its keys are:
  - `system`: `id`, `name`, `description`, `source`.
  - `people` and `externals`: a list of `id`, `name`, `description`, `source`; an external system can also have a `technology`.
  - `containers`: a list of `id`, `name`, `description`, `technology`, `store` (true for a data file or a database), `source`, and `components`, a list of `id`, `name`, `description`, `technology`, `source`.
  - `relationships`: a list of `from`, `to`, `phrase`, `technology`, `source`, where `from` and `to` are hierarchical identifiers, for example `invFinSight.scripts.fetchReport`.
  - `flows`: a list of `key`, `title`, `action`, `source`, and `steps`, a list of `from`, `to`, `phrase`.
  - `deployment`: `found` (true or false); when it is true, also `source` and `environments`, a list of `name` and `nodes`, where a node has `name`, `description`, `technology`, `containers` and `children`.
- **previous run** — an earlier run of this skill on the same **app** and the same **C4 Dir**, which the prompt names by its Run Number.
  Step 1 can start from its **model.yaml**, which the source gave when that run read it.
- **code diff** — a file with the git diff of the source of the **app**, from the code that the **previous run** read to the code that is there now.
  A different skill makes it, for example imp-app, and this skill only reads it.
- **structural change** — a change in the **code diff** that can change the containers, the components or the relationships: a file added, removed or renamed, or an `import`, a `require`, a `fetch`, a `spawn` or a different call to another container, a read or a write of a file, or a start of a process, added, removed or changed.
- **c4-modeling-rules.md** — the reference of this skill: how the source of an app becomes a C4 model, and how **workspace.dsl** is written.
- **check_dsl.py** — the script that checks **workspace.dsl** with the local structurizr command, and compares it with **previous.dsl**.
- **finding** — one line of `structurizr inspect`: a level, a rule and a message, for example `ERROR | model.relationship.technology | …`.
- **changes** — what **check_dsl.py** finds changed from **previous.dsl**: the elements added, removed and renamed, and the relationships added and removed.
- **open_viewer.py** — the script that opens the **C4 Dir** in Structurizr local.
- **gate.py** — the script that stops a run in Step 0 when the computer breaks a rule of its rule doc, `gate.md`.

# CONFIGURATION

- **check_dsl.py** — `{skillGroups.common}\skills\c4\scripts\check_dsl.py`.
- **open_viewer.py** — `{skillGroups.common}\skills\c4\scripts\open_viewer.py`.
- **gate.py** — `{skillGroups.common}\skills\c4\scripts\gate.py`.
- **c4-modeling-rules.md** — `{skillGroups.common}\skills\c4\references\c4-modeling-rules.md`.
- **structurizr** — the `structurizr` command, which Homebrew installs with `brew install structurizr`; it needs Java.
- **process tools** — `ps` and `lsof`, which **open_viewer.py** runs; macOS has them, and Linux needs the `lsof` package.
- **app** — the directory that the prompt names, and its source.
- **previous run** — `checkpoints\c4\{yymmdd}.{N}\`, the Working Dir of the run that the prompt names on the line `previous run: {yymmdd}.{N}`: its `step_0.yaml` and its **model.yaml**.
- **code diff** — the file that the prompt names on the line `diff: <path>`.

- **Working Dir** — the Checkpoint Dir, `checkpoints\c4\{yymmdd}.{N}\`.
  It holds the step files, **model.yaml**, **previous.dsl**, `check.json` with the output of each structurizr command, and `viewer.json` with `viewer.log`.

- **Run record** — `database\skill-runs\c4\{yymmdd}.{N}.yaml`.
- **save_step.py** — `{skillGroups.common}\scripts\save_step.py`.
- **workspace.dsl** — `workspace.dsl` in the **C4 Dir**.
- **view files** — `views\` in the **C4 Dir**.

# MUST FOLLOW

- Run the workflow one step at a time, and show the number of each step.
- **Honor a `run step N` selector**: run Step N, and then stop.
- **This skill runs on macOS and Linux only: gate.py stops it on Windows, as rule 1 of `gate.md` tells.**
- **This skill produces no MD report.**
  Its products are **workspace.dsl**, the **view files**, and the diagrams that Structurizr local shows.
- **save_step.py** gets the Run Number, writes the step files and updates the run record, as [save_step.md]({skillGroups.common}/scripts/save_step.md) tells.
- Obey [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) for the Working Dir of a run.
- **Each file in the Working Dir has one writer step only.**
  The step that makes a data file writes the full file, and only that step changes it.
  A subsequent step that makes a decision writes it into its own step file.
  This rule applies also when the decision of the subsequent step replaces the data in that file.
- If more than one step writes into a data file, the first step erases the data of the other steps when it runs again.
  For example, a `run step 1` writes the full **model.yaml** again.
  This erases the results of all the subsequent steps, and no message tells you.
- **Read only the source of the app.**
  Do not read an RSDC or its twin, also when the app has one: an RSDC embeds the **view files**, and a model read from the RSDC would only copy the RSDC back into it.
  The one exception, **model.yaml** of a **previous run**, and its cause are in the section "From the Source to a C4 Model" of **c4-modeling-rules.md**.
- **Put nothing in the model that the source does not give.**
  Each item of **model.yaml** has a `source`, the file of the app that it comes from, and **workspace.dsl** keeps it as the property `source` of each element.
  An element, a relationship or a deployment node with no file behind it is a guess drawn as a fact.
- **Write the descriptions, the verb phrases, the titles of the views and the comments in English.**
- **On an update, keep what the user settled in workspace.dsl that is there: the name of each element, and the deployment when the source gives none.**
  The id of an element comes from the source and does not change, and the user can have given the element the name that an RSDC uses for it, or given the deployment in an earlier run.
- **Check workspace.dsl only with the local structurizr command.**
  Do not send the DSL to a remote server, for example the Structurizr MCP server: the DSL names the parts of a system that can be private.
- **Before the skill stops, show the path of the run record.**
  Show only the path, and do not show its contents.
  Write it as a Markdown link that opens with a click, with a link target that starts at the workspace and the forward slash as the separator: `[{yymmdd}.{N}.yaml](database/skill-runs/c4/{yymmdd}.{N}.yaml)`.
  Do not write it as inline code or as plain text.
  Do this for each run, and also for a run of only one step, for example `run step 0`.

# Prompt Examples


## Prompt 1

```
/c4
../InvestForge/InvFinSight
```

## Prompt 2

```
/c4
../InvestForge/InvFinSight
run step 4
```

## Prompt 3

```
/c4
../InvestForge/.claude/skills/check-stop-price
```

## Prompt 4

```
/c4
apps/AppDock
apps/AppDock/docs/c4
```

## Prompt 5

```
幫 InvFinSight 畫 C4 圖，用 Structurizr 看
```

## Prompt 6

```
/c4
apps/AppDock
diff: checkpoints/imp-app/261201.2/code-diff-3.txt
previous run: 261203.3
```


# Workflow

## Step 0 - Warmup

- Find `{python}`, the Python of the `.venv` at the root of the workspace.
  It is `.venv/bin/python` on macOS and Linux, and `.venv\Scripts\python.exe` on Windows.
  Run each script of the steps that follow with `{python}`.
  Each command runs in a new shell, and a new shell does not use the `.venv` that a different command started.
  If the workspace has no `.venv`, stop.
  Tell the user to make it, as step 3 of forge-setup.md in the `common` skill group tells.

- Read [config.yaml](config.yaml), the configuration file at the root of the workspace, and find these values:
  - **`skillGroups`**: the map from the name of a group to the root of its skills.
    The directory of this skill is `{skillGroups.common}\skills\c4\`.
  - Replace each `{skillGroups.common}` in this `SKILL.md` with the value that you found.
    Do this also in the commands and in each link target.
  - If `config.yaml` is missing, or if a necessary key is not in it, stop, and tell the user to supply it.

- Before you run the workflow, make sure that the scripts and files that follow are there.
  - `{skillGroups.common}\skills\c4\scripts\check_dsl.py`
  - `{skillGroups.common}\skills\c4\scripts\open_viewer.py`
  - `{skillGroups.common}\skills\c4\scripts\gate.py`
  - `{skillGroups.common}\skills\c4\references\c4-modeling-rules.md`

- Run **gate.py**: `{python} {skillGroups.common}/skills/c4/scripts/gate.py`.
  If it exits `2`, show its `[FAIL]` line, and stop.
  Make sure that the **process tools** operate: `lsof -v` prints a version.
  If it does not, stop, and tell the user to install the `lsof` package.

- Make sure that the `structurizr` command operates: `structurizr version` prints a version.
  If it does not, stop, and tell the user to install it with `brew install structurizr`.
  Do not run `structurizr local help` or a different command to get help: `structurizr local` starts a server with the next argument as its directory.

- The prompt agrees with one of the examples in **Prompt Examples**.
  Parse it, and find these items:
  - the path of the **app**: a directory.
    Prompt 5 names an app and not a path: find the directory of that app, and ask the user to confirm the path.
  - the path of the **C4 Dir**, when the line after the **app** is a directory and not a `run step N` selector, as in Prompt 4.
  - the path of the **code diff**, on a line `diff: <path>`, and the Run Number of the **previous run**, on a line `previous run: {yymmdd}.{N}`, when the prompt has them, as in Prompt 6.
  - a `run step N` selector, when the prompt has one.

- If the **app** is not a directory, tell the user, and stop.
  If it holds a `SKILL.md`, it is a skill, and the **C4 Dir** is its `references\c4\`, when the prompt names no **C4 Dir**.
  If not, the **C4 Dir** is its `docs\c4\`, when the prompt names no **C4 Dir**.
  If the **C4 Dir** is not there, make the directory.

- Get the Run Number and write the run record with **save_step.py**: `{python} {skillGroups.common}/scripts/save_step.py --skill c4 --new-run --prompt "<canonical skill invocation>" --model "<model>"`.

- If **workspace.dsl** is in the **C4 Dir**, copy it into the Working Dir as **previous.dsl**.

- When the prompt gives a **code diff** and a **previous run**, make sure that the run can start from them: the **code diff** is a file, the `step_0.yaml` of the **previous run** gives the same `app` and the same `c4_dir` as this run, and its **model.yaml** is there.
  If one of these is not true, or if the prompt gives only one of the two, tell the user which, and use neither: the run then builds the whole model.

- Save `step_0.yaml`, with: `app`, the absolute path of the **app**; `kind`, `app` or `skill`; `c4_dir`, the absolute path of the **C4 Dir**; `workspace_file`, the absolute path of **workspace.dsl**; `previous`, the absolute path of **previous.dsl**, or `null`; `code_diff`, the absolute path of the **code diff**, or `null`; `previous_run`, the Run Number of the **previous run** and the path of its **model.yaml**, or `null`, with the cause when the prompt names one that this run does not use; and `prompt`, the canonical skill invocation.
  Update the run record with **save_step.py**, which also writes `step_N.yaml` from `--set` and `--json`.


## Step 1 - Read the source into a model

- Read `step_0.yaml`.
  Read the section "From the Source to a C4 Model" of **c4-modeling-rules.md**.

- **Build the whole model, unless the previous run and the code diff let you start from the model of the previous run.**
  - When `step_0.yaml` gives a **code diff** and a **previous run**, read the **code diff**.
    If it has no **structural change**, read **model.yaml** of the **previous run**, and read again, whole, each file of the source that the **code diff** touches.
    Keep each item of that **model.yaml** as it is, but change each item that a file that you read again makes wrong: an item whose `source` names the file, a flow whose steps the file does, and each description or phrase that the file no longer agrees with.
  - Else, read the source of the **app**, as that section tells, and build the whole model from it: when there is no **code diff** or no **previous run**, or when the **code diff** has a **structural change**.
    A **structural change** can change the items of a file that the **code diff** does not touch, and only a read of the whole source finds them.

- Give each item that you write its `source`, its `id` and its `name`, and write its description or its phrase, as **c4-modeling-rules.md** tells.

- Write the whole **model.yaml**, also when you start from **model.yaml** of the **previous run**:
  1. `system`, `people` and `externals`.
  2. `containers`: one for each runtime and for each store of data, with the components that **c4-modeling-rules.md** tells.
  3. `relationships`: the calls, the reads and the writes that the code makes.
  4. `flows`: one flow for each action that a person starts, with its steps, as **c4-modeling-rules.md** tells; an action that gets no flow goes into `no_flow` of the step file.
     An action that is one action with another, as **c4-modeling-rules.md** tells, has the flow of that action, and does not go into `no_flow`.
  5. `deployment`: `found: true` with the environments and their nodes, when the source tells where the app runs; else `found: false`.

- Put each string of **model.yaml** in double quotes.
  A YAML parser cuts a string without quotes at a comma inside `{...}` and at a `#` after a space, and gives no error.

- Show the user a table of the model: one row for each container, with its technology, its components and its `source`.
  Below it, show the number of people, external systems, relationships and flows, whether the source gives the deployment, and whether this step started from **model.yaml** of the **previous run**.

- Save `step_1.yaml`, with: `model` (the path of **model.yaml**), `counts` (the number of each key of the model), `no_flow` (each action that got no flow, with the cause), `merged` (each action that is one action with another, with the flow that it has), `deployment_found` (true or false), `based_on` (the Run Number of the **previous run** and the path of its **model.yaml**, or `null` when this step built the whole model), `rebuild` (why this step built the whole model: no **code diff**, no **previous run**, or each **structural change**; or `null`), and `files_read` (each file of the source that this step read, from the root of the **app**).
  Update the run record with **save_step.py**, which also writes `step_N.yaml` from `--set` and `--json`.


## Step 2 - Write workspace.dsl

- Read `step_0.yaml` and **model.yaml**.
  Read the section "Writing the DSL" of **c4-modeling-rules.md**.

- If **workspace.dsl** is in the **C4 Dir**, read it before you write it again: the identifier and the name of each of its elements, whether they have the property `source`, its deployment environment, and the property `deployment` of its software system.
  Keep them as "Updating a Workspace File" of **c4-modeling-rules.md** tells.

- Write **workspace.dsl** in the **C4 Dir**, as **c4-modeling-rules.md** tells:
  1. The `workspace` block of **workspace.dsl** has the name of the system, and the description of `system`.
  2. The `model` block has each item of **model.yaml**, with its `id` as its identifier, and a `properties` block with its `source`.
     A data store container has the tag `"Database"`, and each external system has the tag `"External System"`.
  3. The deployment is the one of **model.yaml**, or the one that "Updating a Workspace File" of **c4-modeling-rules.md** keeps; when there is none, Step 3 asks for it.
  4. The views are in the order, with the keys and the titles, that **c4-modeling-rules.md** gives.
  5. Above each group of elements and relationships, a `//` comment names the group.

- After a `run step 2`, run Step 4 again: this step writes **workspace.dsl** without the fixes of Step 4.

- Save `step_2.yaml`, with: `workspace_file` (its absolute path), `updated` (true when `step_0.yaml` gives **previous.dsl**), `kept_names` (each element whose name comes from **workspace.dsl** as this step found it and differs from the name of **model.yaml**, with the two names), and `views` (the key of each view).
  Update the run record with **save_step.py**, which also writes `step_N.yaml` from `--set` and `--json`.


## Step 3 - Get the deployment

- Read `step_0.yaml` and `step_1.yaml`.
  Read **workspace.dsl**, which Step 2 wrote, and the section "Writing the DSL" of **c4-modeling-rules.md**.

- If **workspace.dsl** has a deployment environment, or its software system has the property `deployment` with the value `none`, do not ask the user.
  Write `deployment: source` in the step file when `step_1.yaml` gives `deployment_found: true`, and `deployment: kept` when it does not: **workspace.dsl** kept the deployment that the user gave before.

- Else, ask the user one multiple-choice question: where does the app run?
  Give these options:
  - **one computer**: all the containers run on the computer of the user.
  - **a cloud**: Amazon Web Services, Microsoft Azure, Google Cloud Platform, Oracle Cloud Infrastructure or Kubernetes; then ask which one, and how the containers go on it.
  - **no Deployment view**: **workspace.dsl** has no deployment environment.
  Write what the user tells, and not more.

- Write the answer into **workspace.dsl**, as **c4-modeling-rules.md** tells:
  - **one computer** or **a cloud**: the deployment environment with its nodes, and its Deployment view.
  - **no Deployment view**: the property `deployment` that **c4-modeling-rules.md** gives for it.
  Do not write the answer into **model.yaml**, because that file is the file of Step 1.

- Save `step_3.yaml`, with: `deployment` (`source`, `kept`, `one-computer`, `cloud` or `none`), `cloud` (the cloud of the user, or `null`), and `nodes` (the environments and nodes that the user gave, in the shape of the `deployment` of **model.yaml**, or `null`).
  Update the run record with **save_step.py**, which also writes `step_N.yaml` from `--set` and `--json`.


## Step 4 - Check workspace.dsl

- Read `step_0.yaml`.

- Run **check_dsl.py**, with `--previous` when `step_0.yaml` gives **previous.dsl**:
  - Example: `{python} {skillGroups.common}/skills/c4/scripts/check_dsl.py --dsl "<workspace_file>" --dir "checkpoints/c4/{yymmdd}.{N}" --previous "<previous>"`

- The script:
  1. Runs `structurizr validate` on **workspace.dsl**, in its own directory.
  2. When the DSL is valid, runs `structurizr inspect`, and `structurizr export -format json` into `export\` in the Working Dir.
  3. With `--previous`, also exports **previous.dsl** into `previous-export\`, and compares the two models: this gives the **changes**.
  4. Writes `check.json` in the Working Dir: `valid`, the validate errors, each **finding**, the number of elements and relationships of each view and of the model, the elements of each view, `not_shown`: each person, software system, container and component that no view shows, `no_source`: each one that has no property `source`, and `diff`: the **changes**, or `null` without `--previous`.
  5. Keeps the output of each command in `validate.txt`, `inspect.txt`, `export.txt` and `previous-export.txt` in the Working Dir.
  It exits with `1` when the DSL is not valid.

- If the script exits with `1`, correct **workspace.dsl** from the validate errors, and run the script again.
  Do this three times at most.
  If the DSL is not valid after the third time, show the errors, update the run record with **save_step.py**, with `--stopped "<why>"`, and stop.

- Read each **finding** of `check.json`, and decide what to do with it:
  - **fix**: **model.yaml** gives the missing value, for example a description or a technology.
    Add it to **workspace.dsl**, and run the script again.
  - **keep**: a finding that **c4-modeling-rules.md** calls expected, or a value that the source does not give.
    Do not supply a value to stop a finding.

- Read `no_source` in `check.json`.
  Add the `source` of **model.yaml** to each element in it, and run the script again: each element of **workspace.dsl** has its source.

- Read `not_shown` in `check.json`.
  Write each element in it as a problem: **model.yaml** has it, and no view shows it.

- Save `step_4.yaml`, with: `rounds` (the number of times the script ran), `valid` (true), `findings` (each **finding**, with `fix` or `keep` and the cause), `views` (the counts of each view from `check.json`), `not_shown` (the elements that no view shows), and `changes` (the `diff` of `check.json`).
  Update the run record with **save_step.py**, which also writes `step_N.yaml` from `--set` and `--json`.


## Step 5 - Export the views

- Read `step_0.yaml` and `step_4.yaml`.

- Remove each `.mmd` file in the **view files**, thus a view that **workspace.dsl** no longer has leaves no file.
  Use a command that gives no error when there is no `.mmd` file, as in the first run: in zsh, `rm -f views/*.mmd` stops with `no matches found`, and a command chained after it does not run.
  - Example: `mkdir -p views && find views -maxdepth 1 -name '*.mmd' -delete`, in the directory of **workspace.dsl**

  Then run `structurizr export` on **workspace.dsl**, in its own directory:
  - Example: `structurizr export -workspace workspace.dsl -format mermaid -output views`

- Each view of `step_4.yaml` has one file, `structurizr-<key>.mmd`.
  If a file is missing, show the output of the command, update the run record with **save_step.py**, with `--stopped "<why>"`, and stop.

- Save `step_5.yaml`, with: `views_dir` (the absolute path of the **view files**), and `files` (the key of each view, with its file).
  Update the run record with **save_step.py**, which also writes `step_N.yaml` from `--set` and `--json`.


## Step 6 - Open the diagrams

- Read `step_0.yaml`, `step_2.yaml`, `step_3.yaml`, `step_4.yaml` and `step_5.yaml`.

- Run **open_viewer.py**:
  - Example: `{python} {skillGroups.common}/skills/c4/scripts/open_viewer.py --c4-dir "<c4_dir>" --dir "checkpoints/c4/{yymmdd}.{N}"`
  - Run it in the background when the agent can, because the server needs about 20 to 30 seconds to start.

- The script:
  1. Finds a Structurizr local that already serves the **C4 Dir**, and uses its port.
  2. If there is none, finds the first free port from 8080 to 8099, and starts `structurizr local` on the **C4 Dir** in the background, for this computer only.
  3. Waits until the server answers, and prints its URL on the last line.
  It writes `viewer.json` in the Working Dir, and exits with `1` when the server does not answer in 120 seconds.

- If the script exits with `1`, show the last lines of `viewer.log` in the Working Dir, and tell the user that the diagrams are not open.

- Show the user:
  - the path of **workspace.dsl**, as a Markdown link.
  - a table of the views: the key, the type, and the number of elements and relationships from `step_4.yaml`.
  - the **changes** from `step_4.yaml`: the elements added, removed and renamed, and the relationships added and removed; or that this run is the first, when there is no **previous.dsl**.
  - the `kept_names` of `step_2.yaml`, and where the deployment comes from: the `deployment` of `step_3.yaml`.
  - each **finding** with `keep`, and its cause.
  - the elements that no view shows, when there are any.
  - the path of the **view files**, as a Markdown link.
  - the URL of Structurizr local, the PID of its server, and that `kill <pid>` stops it.
  - that Structurizr local writes `workspace.json` and `.structurizr\` in the **C4 Dir**: `workspace.json` keeps the layout that the user makes, and `.structurizr\` is the index of the server.

- Save `step_6.yaml`, with: `url`, `port`, `pid` and `reused`, from `viewer.json`.

- Update the run record with **save_step.py**, with `--last`, because it is the last step.

- Close with the path of the run record, as a clickable Markdown link.
