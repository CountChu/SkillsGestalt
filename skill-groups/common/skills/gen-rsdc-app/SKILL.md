---
name: gen-rsdc-app
description: >-
  Writes the RSDC design pair of one local web app from its own source - an app started with
  `node server.js` whose real work is done by a Python kernel - to the design template in this
  skill's assets: the English document, then its 繁體中文 twin, which the chinese skill writes in
  the same run. The prompt names the app dir, the app name, where the pair goes, and a record of
  what was asked, or none. It stops if the template has not kept up with the RSDC standard; then
  the c4 skill draws the C4 model of the app, the user confirms the names of its people, external
  systems, stores and system, and the skill embeds the views and derives every statement from what the code does, not
  from what was asked - each disagreement a finding - checked by the RSDC Checker against the
  template and the C4 model, and the twin by parity. It changes no code, leaves only the
  Structurizr local of the c4 skill running, keeps a run record, and hands back the components,
  findings, defects and verification obligations in a handoff file.
---

# TERMINOLOGY

- **Run Number** — the number of one run, `{yymmdd}.{N}`.
- **Working Dir** — the directory for one run, which holds all the working data of the run: its step files, its data files and its temporary files.
- **Checkpoint Dir** — a Working Dir in `checkpoints\` at the root of the workspace.
- **Step file** — the `step_{N}.yaml` in the Working Dir.
- **Run record** — the file that records the prompt, the AI model, the time and the result of one run.
- **Handoff file** — a file that a run makes for a different skill, in `handoff\`.

# DEDICATED TERMINOLOGY

The glossary owns each definition — a step uses the term rather than restating what it means.

- **MD report** — the Markdown report that a skill writes into the wiki vault, in a folder that has the name of that skill.
- **the app** — what this skill documents: a self-contained directory started with `node server.js`, whose real work is done by the **python kernel**, both standard library only.
  Node serves and spawns; Python decides.
- **app dir** — the directory the prompt names on its second line, holding the source of **the app**.
  This skill reads it, and writes nothing into it but the **design pair**, when the **output dir** lies inside it, and the names that Step 2 changes in the **C4 model**; the **c4 skill** writes the **C4 Dir** in it.
- **app name** — the name the prompt gives on its third line.
  It names the **design pair**.
- **output dir** — the directory the prompt names on its fourth line, where the **design pair** is written.
- **requirements record** — the file the prompt names on its fifth line, or `none`: what was asked of **the app**, in the asker's own words, with what each request changed.
  It is why the app is shaped as it is, which the code cannot show.
  The design is derived from the source; the record only supplies **findings**.
- **python kernel** — the Python under the **app dir**'s `scripts\`, standard library only, spawned by the server and relayed to the page.
- **mountable handler** — `app.js` beside `server.js`, exporting `createApp(options)` and returning the `(req, res)` function the server would have listened with.
- **app config** — the `app.config.json` beside `server.js`, and the only file **the app** reads.
- **design pair** — `{output dir}\{app name}-RSDC.md` and its 繁體中文 twin `{app name}-RSDC-tw.md`.
  Written to the **RSDC** standard, they decide *what the app must be*.
  This skill writes the English half; the **chinese skill** writes the twin from it.
- **RSDC** — Requirements, Specification, Design, Coding: the four parts of a **design pair** document, in that order.
- **design template** — `assets\RSDC-App-tmp.md` in this skill, with its twin `assets\RSDC-App-tmp-tw.md`.
  It owns the **shape** of a **design pair** — which numbered sections it carries and what each one holds — so that two apps documented a year apart can be read the same way.
  The **design pair** links it in its header quote, `> [[RSDC-App-tmp]]`, so that the **chinese skill** copies every sentence the twin shares with it from the template's twin, and a later change to the template shows.
  A step points at it and never restates the section list.
- **RSDC standard** — the chapter-responsibility rules the **design pair** is written to: which question each of the four parts answers, and what each may not reach forward into.
  The **design template** carries its shape; it carries the reasoning, and is the reference a disagreement about where something belongs is settled against.
- **STE rules** — the digest of ASD-STE100 Simplified Technical English, Issue 9, by which the asd-ste skill writes, not this skill's own: the rules for words, sentences and paragraphs that the English half follows, as the **RSDC standard** asks.
- **component** — one implementable piece of **the app** that has one job: the server, the **mountable handler**, one page, one **python kernel** entry point.
  The components are those of the **C4 model**, each with the file it comes from; the **design pair**'s Design part says where each boundary is, and every component is named in at least one **verification obligation**.
- **verification obligation** — a row of the **design pair**'s Verification Obligations, in its Coding part: a claim, the rule it proves, the observation that proves it and who makes it — or *not verified*, with what has been read so far.
  Every **component** is named in at least one; the rows are the only definition of "proved" an app documented this way has.
- **finding** — a disagreement between the **requirements record** and what the code does: a rule that was asked for and never landed, or a behaviour nobody asked for.
- **dependency checker** — the shared `depends_on.py`, not this skill's own: its `check` compares the fingerprint a document records after each link of its header quote with the linked file's content now; the **design template** links the **RSDC standard** there, and the **design pair** links the **design template**, recorded by its `record`.
- **RSDC Checker** — the shared `check_rsdc.py`, which gen-rsdc-skill and check-rsdc also run: it checks an RSDC against the template its header quote names — for a **design pair**, the **design template** — and prints `[PASS]`, `[FAIL]` or `[WARN]` for each check.
  A warning marks what only a reader can settle.
  This skill runs it on the English half; the twin is proved by the **chinese skill**'s parity check.
- **View Embedder** — the shared `embed_views.py`, which gen-rsdc-skill also runs: it replaces each line `{VIEW:<key>}` in a mermaid block of a document with the view file `views\structurizr-<key>.mmd`, unchanged, and writes nothing when a placeholder has no view file.
- **chinese skill** — the shared `chinese` skill, not this skill's own: it writes the 繁體中文 twin of the English half, proves it with its parity check, and offers to commit the pair.
- **c4 skill** — the shared `c4` skill, not this skill's own: it writes the **C4 model** and the **view files** of an app, and leaves Structurizr local running on them.
- **C4 Dir** — `{app dir}\docs\c4\`, where the **c4 skill** writes the C4 model of **the app**.
- **C4 model** — `workspace.dsl` in the **C4 Dir**: the people, the external systems, the containers, the components, the relationships and the views of **the app**, each element with its id and the property `source`, the file of the app it comes from.
- **view files** — `views\structurizr-<key>.mmd` in the **C4 Dir**: one mermaid diagram for each view of the **C4 model**, which the **design pair** embeds unchanged.
- **context names** — the name of each person and each external system in the view `SystemContext` of the **C4 model**, and of each store in its view `Containers`: Step 2 settles them with the user, and the **design pair**'s Terminology and Artifact Types use them; the read/write table finds each store by this name.

# CONFIGURATION

Every path below is a constant of the skill; everything about the app being documented is read from what the prompt names.

- **design template** — `{skillGroups.common}\skills\gen-rsdc-app\assets\RSDC-App-tmp.md`, with its twin `RSDC-App-tmp-tw.md` beside it.
- **RSDC standard** — `{skillGroups.common}\references\RSDC-Standard.md`.
- **STE rules** — `{skillGroups.common}\skills\asd-ste\references\ste-rules.md`.
- **dependency checker** — `{skillGroups.common}\scripts\depends_on.py`.
- **RSDC Checker** — `{skillGroups.common}\scripts\check_rsdc.py`.
- **View Embedder** — `{skillGroups.common}\scripts\embed_views.py`.
- **chinese skill** — `{skillGroups.common}\skills\chinese\SKILL.md`.
- **c4 skill** — `{skillGroups.common}\skills\c4\SKILL.md`.
- **structurizr** — the `structurizr` command, which the **c4 skill** also runs; Step 2 runs it to export the views again.
- **app source** — the whole source of the **app dir** that the prompt names: `server.js`, `app.js`, `public\`, `scripts\`, the **app config** and `tests\`.
- **requirements record** — the file that the prompt names, or `none`.

- **Working Dir** — the Checkpoint Dir, `checkpoints\gen-rsdc-app\{yymmdd}.{N}\`: the step files, the exports of the **C4 model** that the **RSDC Checker** saves in `c4-export\`, what its STE check printed on the English half in `ste\`, and `rsdc-check-tw.txt`, what it printed on the twin.

- **Run record** — `database\skill-runs\gen-rsdc-app\{yymmdd}.{N}.yaml`.
- **Step saver** — `{skillGroups.common}\scripts\save_step.py`.
- **Handoff file** — `handoff\gen-rsdc-app\{yymmdd}.{N}.md`.
- **design pair** — `{output dir}\{app name}-RSDC.md` and `{output dir}\{app name}-RSDC-tw.md`.
- **C4 model** and **view files** — `{app dir}\docs\c4\workspace.dsl` and `{app dir}\docs\c4\views\`, which the **c4 skill** writes, and in which Step 2 changes names.

# MUST FOLLOW

- Run the workflow one step at a time, and show the number of each step.
- **This skill has no `run step N` selector — every run is a whole run.**
  Step 3 writes the design from one reading of the source and from the names Step 2 settled; run alone, it would write it from neither.
- The **step saver** gets the Run Number, writes the step files and updates the run record, as [save_step.md]({skillGroups.common}/scripts/save_step.md) tells.
- Obey [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) for the Working Dir of a run.
- **This skill produces no MD report.**
  Its output is the **design pair**.
  What a run found — the **components**, the **findings**, the defects and the **verification obligations** — is handed back at its end in the **handoff file** `handoff\gen-rsdc-app\{yymmdd}.{N}.md`, for whoever ran it to record.
  The last step writes it whole; the skill that ran this one reads it.
- **Before the skill stops, show the paths of the handoff file and of the run record.**
  Show only the two paths, and do not show their contents.
  Write them as Markdown links whose target starts at the workspace, with the forward slash as the separator, not as inline code or plain text.
  For example: `[{yymmdd}.{N}.md](handoff/gen-rsdc-app/{yymmdd}.{N}.md)` and `[{yymmdd}.{N}.yaml](database/skill-runs/gen-rsdc-app/{yymmdd}.{N}.yaml)`.
  Do this also for a run that stops before its last step: it shows the run record, and the handoff file only when one was written.
- **Every document is a pair, and both halves move together.**
  A run that writes `{app name}-RSDC.md` has the **chinese skill** write `{app name}-RSDC-tw.md` from it in the same run.
  Two files that drift no longer say what the app is; they argue about it.
- **Write the English half in STE, as the RSDC standard asks.**
  Write each sentence that this skill adds by the **STE rules**; a line copied from the **design template** as it stands passes the STE check, and stays as the template words it, with the word warnings that it gives.
  A line in which a placeholder is filled is a line that this skill writes.
- **Never write the twin by hand.**
  Step 4 hands the English half to the **chinese skill**, whose parity check proves the twin; a twin written here would skip that check.
- **The design pair never names this skill, the one that ran it, or any tool.**
  A document states its own authority without naming what it outranks: *any implementation disagreeing with this document is what changes*.
  Step 3 and Step 4 run the RSDC check with `--forbid`, and rule 1 of [check_rsdc.md]({skillGroups.common}/scripts/check_rsdc.md) fails each name it finds.
- **Never hardcode an app.**
  No **app name**, **app dir** path, port, title or endpoint may appear in this file, in the **design template**, or in this skill's tools.
  The prompt names the app.
- **This skill changes no code, and leaves only the Structurizr local of the c4 skill running.**
  It reads **the app**; it never starts it, and writes no file but the **design pair**, the names Step 2 changes in the **C4 model** with the **view files** exported again, and the run data of [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) — the step files, the run record and the **handoff file**.
  The **c4 skill** it runs writes the **C4 Dir** and opens Structurizr local on it, which stays running until the user stops it; the **chinese skill** it runs may add a term to its keep-English list, and commits only on a yes.
- **Embed each view as its view file holds it.**
  A diagram drawn or changed by hand is a second copy of the **C4 model**, and it drifts from the code; a name is changed in the **C4 model**, and the views are exported again.
- **Whoever runs this skill decides whether a design pair already in the output dir may be replaced.**
  This skill replaces it whole, because a re-derivation is what it is for; a pair that has since been given decisions the source cannot show is not one to run it over.

# Prompt Examples

## Prompt 1

```
/gen-rsdc-app
artifacts/InvCov
InvCov
artifacts/InvCov/docs
artifacts/InvCov/docs/History.md
```

## Prompt 2

```
/gen-rsdc-app
artifacts/InvCov
InvCov
artifacts/InvCov/docs
none
```

## Prompt 3

```
Write the design pair of the app in artifacts/InvCov into its docs folder, from its source alone.
```

# Workflow

## Step 0 - Warmup

- Find `{python}`, the Python of the `.venv` at the root of the workspace.
  It is `.venv/bin/python` on macOS and Linux, and `.venv\Scripts\python.exe` on Windows.
  Run each script of the steps that follow with `{python}`: the **dependency checker** needs `PyYAML`.
  Each command runs in a new shell, and a new shell does not use the `.venv` that a different command started.
  If the workspace has no `.venv`, stop.
  Tell the user to make it, as step 3 of forge-setup.md in the `common` skill group tells.

- Read [config.yaml](config.yaml), the configuration file at the root of the workspace, and find this value:
  - **`skillGroups`**: the map from the name of a group to the root of its skills.
    The directory of this skill is `{skillGroups.common}\skills\gen-rsdc-app\`.
  - Replace each `{python}` and `{skillGroups.common}` in this `SKILL.md` with the value that you found.
    Do this also in the commands and in each link target.
  - If `config.yaml` is missing, or if `skillGroups` is not in it, stop, and tell the user to supply it.

- Before you run the workflow, make sure that the files that follow are there.
  - `{skillGroups.common}\skills\gen-rsdc-app\assets\RSDC-App-tmp.md`
  - `{skillGroups.common}\skills\gen-rsdc-app\assets\RSDC-App-tmp-tw.md`
  - `{skillGroups.common}\references\RSDC-Standard.md`
  - `{skillGroups.common}\references\data-types.md`
  - `{skillGroups.common}\skills\asd-ste\references\ste-rules.md`
  - `{skillGroups.common}\scripts\depends_on.py`
  - `{skillGroups.common}\scripts\check_rsdc.py`
  - `{skillGroups.common}\scripts\embed_views.py`
  - `{skillGroups.common}\scripts\save_step.py`
  - `{skillGroups.common}\skills\chinese\SKILL.md`
  - `{skillGroups.common}\skills\c4\SKILL.md`

- The prompt agrees with one of the examples in **Prompt Examples**.
  Parse it **positionally**:
  - **app dir** — the second line.
    A directory with no `server.js` is a stop saying there is no app to document.
  - **app name** — the third line.
  - **output dir** — the fourth line, created when it does not exist yet.
  - **requirements record** — the fifth line: a file, or `none`.
    A path that names no file is a stop.
  - A missing line is asked for, never inferred.

- Check that the **design template** has kept up with the **RSDC standard**: read the standard's version on the Version line its header quote opens with, and the version the template records where it names the standard; then run the **dependency checker**'s `check` on the **design template**, which compares the fingerprint recorded after each of its links to the standard — `> [[RSDC-Standard]]` and `> [[data-types]]` — with that file's content now: a version alone misses a change made under the same version.
  If the versions differ or a fingerprint has changed, stop before anything is written.
  Name what differs, and say that `RSDC-App-tmp.md` and its reading copy `RSDC-App-tmp-tw.md` are brought up to the standard first — from the standard's "Changes in This Version", or from its git history where the content changed under the same version — and their version and links to the standard recorded anew, in a change of their own.
  A **design pair** written to a stale shape follows rules the standard has since dropped, and once it carries decisions of its own it can only be corrected by hand.
  - Example: `{python} {skillGroups.common}/scripts/depends_on.py check "{skillGroups.common}/skills/gen-rsdc-app/assets/RSDC-App-tmp.md"`

- Display the **app dir**, the **app name**, the **output dir**, the **requirements record** or that there is none, and what the template check found.

- Save the canonical skill invocation, so that the `prompts` of the run record can carry it.

- Get the Run Number and write the run record with the **step saver**: `{python} {skillGroups.common}/scripts/save_step.py --skill gen-rsdc-app --new-run --prompt "<canonical skill invocation>" --model "<model>"`.

- Save `step_0.yaml`, with: the **app dir**, the **app name**, the **output dir**, the **requirements record** or `none`, and what the template check found.
  Update the run record with the **step saver**, which also writes `step_N.yaml` from `--set` and `--json`.

## Step 1 - Have c4 Draw the C4 Model

- Read `step_0.yaml`.

- Run the **c4 skill** on the **app dir**, handing it the path:

  ```
  /c4
  {app dir}
  ```

  - It writes the **C4 model** and the **view files** in the **C4 Dir**, and shows the URL of Structurizr local and the PID of its server, which stays running until the user stops it.
  - Pass each question it asks to the caller — or, when a skill runs this one, to the person it passes the question to.

- Do not change the **C4 model** or the **view files** while the **c4 skill** runs.
  If it stops before its last step, stop too: show what it reported, update the run record with the **step saver**, with `--stopped "<why>"`, and show the run record, as **MUST FOLLOW** tells.

- Save `step_1.yaml`, with: the Run Number of the run of the **c4 skill**, and the path of its run record; the paths of the **C4 model** and of the **view files**; the key and the file of each view it exported; where the deployment comes from; and the URL of Structurizr local and the PID of its server, or that it did not open.
  Update the run record with the **step saver**, which also writes `step_N.yaml` from `--set` and `--json`.

## Step 2 - Match the Context Names

- Read `step_0.yaml` and `step_1.yaml`.

- Read the **C4 model**: each person and each external system that the view `SystemContext` shows, and each store that the view `Containers` shows, with its id, its name and its `source`; and the software system, with its id and its name.

- If a **design pair** of that **app name** is already in the **output dir**, read the name its Terminology and Artifact Types give each of them.
  Read only these names: Step 3 derives the rest of the **design pair** again.

- Show the user a table, one row for each person, each external system and each store: its id, its name in the **C4 model**, the name of the **design pair** already there or `—`, and its `source`.
  Add one row for the software system: its id, its name in the **C4 model**, and the **app name**.
  Then ask the user to keep each name of the **C4 model**, or to give a different one; where the two names differ, offer both.
  Where the software system has a name that is not the **app name**, offer the **app name** first: each view that Step 3 embeds shows the name of the software system.
  The answer is the caller's — or, when a skill runs this one, the person's it passes the question to.

- For each name the user changes, change only the name of that element in the **C4 model**: keep its id, its description and its `source`.
  When the user changes the name of the software system, also replace its old name with the new name in the `workspace` name and in each view title that has the old name.
  Keep each id and each view key: the layout of each view and the next run of the **c4 skill** find the elements by them.
  The **c4 skill** keeps the name of each element when it updates the model, so the next run keeps this name.
  Then, in the **C4 Dir**, validate the **C4 model**, remove each `.mmd` file in the **view files**, and export the views again, as the **c4 skill** exports them:
  - Example: `structurizr validate -workspace workspace.dsl`
  - Example: `structurizr export -workspace workspace.dsl -format mermaid -output views`
  - If the validation fails, put back the names, show its errors, update the run record with the **step saver**, with `--stopped "<why>"`, and stop.
  - Each view of `step_1.yaml` has its file again.
    If a file is missing, show the output of the export, update the run record with the **step saver**, with `--stopped "<why>"`, and stop.

- When the user changes no name, write nothing into the **C4 Dir**.

- Save `step_2.yaml`, with: the **context names**, each with its id, its name in the **C4 model** as Step 1 left it, the name of the **design pair** already there or `null`, the name the user settled, and whether it changed; `systemName`, the name of the software system in the **C4 model** as Step 1 left it, the name the user settled, and whether it changed; and `exported`, true when the views were exported again.
  Update the run record with the **step saver**, which also writes `step_N.yaml` from `--set` and `--json`.

## Step 3 - Derive the Design Pair from the Source

- Read `step_0.yaml`, `step_1.yaml` and `step_2.yaml`.

- With no **requirements record**, say so and work from the source alone.

- **Read the app's whole source, top down**: `server.js`, the **mountable handler** (`app.js`), `public\`, `scripts\`, the **app config**, `tests\`.
  Then take the **components** of the **C4 model**, each with its `source`, and say where each boundary is and what crossing it would break.
  A piece of the source with one job that the **C4 model** has no component for is a defect of the **C4 model**: write it down with its file, and do not add the component to the **design pair** alone.

- **Derive from the source, not from the requirements record.**
  The code is what the app *is*; the **requirements record** is why.
  Where the two disagree, **the code wins**, and the disagreement is itself a **finding** worth writing down — a rule that was asked for and never landed is exactly what a reverse-engineered design is for catching.

- If a **design pair** of that **app name** is already in the **output dir**, say so, with its path and line count, before writing: its English half is replaced whole, and its twin brought in line with it in the same run.

- **Write the English half of the design pair** — `{output dir}\{app name}-RSDC.md`:
  - **Write every section the design template carries, in its order, and none it does not; a section it marks Optional that the app has nothing for is written as the design template tells.**
    The **design template** owns the shape; a section invented here is one the next app will not have, and a section skipped is one a reader will look for.
  - **Keep every sentence taken from the design template exactly as the template words it.**
    The **chinese skill** treats a line as shared with the template only when the two are the same, and only then copies the template twin's wording of it; a line reworded here is translated afresh, and two apps' twins word one rule two ways.
  - **Write each other sentence by the STE rules, and fill the header note as the design template tells.**
    Write a line in which you fill a placeholder by the **STE rules** too, with one sentence on each line.
    The `Technical words:` line gives only the technical words that this document uses, in place of the template's own.
  - **Link the design template in the header quote, and record it.**
    The English half carries `> [[RSDC-App-tmp]]` in its header quote, where the design template tells; once it is written, record it with the **dependency checker**, passing the workspace `config.yaml`, through which a pair kept in another workspace finds the template.
    The **chinese skill** copies the header quote into the twin as it stands, and finds the template's twin through that line; a later change to the template shows as a change.
    Record `[[ASD-STE100_ISSUE9.pdf]]` and `[[ste-custom]]` in the same way, with one command for each link, because `--target` takes one link.
    - Example: `{python} {skillGroups.common}/scripts/depends_on.py record "{output dir}/{app name}-RSDC.md" --target "[[RSDC-App-tmp]]" --config config.yaml`
  - **Name each person and each external system as Step 2 settled it**, in Terminology and Artifact Types: the view `SystemContext` shows these names.
  - **Embed each view from its file in the view files, unchanged**, in the mermaid block the **design template** gives it: the view `SystemContext` in System Context, the view `Containers` in Containers, and in Components one subsection for each container with components, with each of its Component views.
    Write only the line `{VIEW:<key>}` in each mermaid block, for the view `views\structurizr-<key>.mmd`; the **View Embedder** puts in the view file after the English half is written.
    Do not draw a diagram, and do not change one.
  - In Core Component Responsibilities, give each component its file as the `source` of the **C4 model** gives it, and the Component view that draws it; in Execution Flow, give each flow the user can start the key of its dynamic view in the **C4 model**.
  - Give the Coding part a **verification obligation** for every rule of the Specification, with every **component** named in at least one and each claim not yet proven marked *not verified* — the rows are the only definition of "proved" the app will have, and a rule no row names is one nothing checks.
    A claim that only the running page can prove is *not verified* unless the **requirements record** quotes what someone saw on the page: this skill never starts the app.
  - **Answer the Presentation contract's eight questions, all of them.**
    An app may legitimately answer "there is none"; a question left blank is a gap, and the one about a narrowed view's count matching the next action's scope is the one that most often turns out to be answered "no".
  - **Fill the capability coverage table and run both checks on it.**
    A row with no rule behind it is a capability nobody agreed to.
    A **granting** rule with no row is a rule with no entrance — but a **constraining** rule has no entrance by design, and expecting one produces false alarms.
  - Check the finished chapters against the **RSDC standard** before saving: nothing technical in Requirements, no component in Specification beyond the interface its callers use, no library in Design, and no section reaching forward.
  - Write down every rule the **requirements record** shows was learned the hard way, **with the failure that taught it**.
    A rule with its reason attached survives the next rewrite.
  - Keep the one-way rule in **MUST FOLLOW**: the documents state their authority without naming this skill, the one that ran it, or a tool.
    Say "the app resolves" rather than "the tool wrote".

- **Put each view into the English half** with the **View Embedder**, from the **view files**:
  - Example: `{python} {skillGroups.common}/scripts/embed_views.py --doc "{output dir}/{app name}-RSDC.md" --views "{app dir}/docs/c4/views"`
  - If it ends with 1, it wrote nothing: correct each placeholder that it names in the English half, and run it again.
  - If it ends with 2, the English half or the **view files** are not at the path that you gave: correct the path, and run it again.

- **Run the RSDC Checker on the English half and the C4 model**, and correct the English half until no check fails.
  With `--c4`, it also compares the English half with the **C4 model**, as rules 37 to 41 of [check_rsdc.md]({skillGroups.common}/scripts/check_rsdc.md) tell.
  With `--work-dir`, the exports of the **C4 model** that it compares stay in `c4-export/` of the Working Dir.
  Read each warning, and either correct the English half or leave the warning standing with its reason.
  What the derivation missed — a section left out, a placeholder left — is caught here, before the English half is translated.
  `--forbid` gives each name that the **design pair** must not have: this skill, the skill that runs it, and the tools.
  - Example: `{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "{output dir}/{app name}-RSDC.md" --c4 "{app dir}/docs/c4/workspace.dsl" --work-dir "checkpoints/gen-rsdc-app/{yymmdd}.{N}" --forbid gen-rsdc-app --forbid imp-app --forbid check_rsdc.py --forbid structurizr`

- **Bring the English half into STE** with what the STE check of the **RSDC Checker** printed in `ste\{app name}-RSDC.txt` of the Working Dir:
  - Correct the English half for each `[FAIL]` in that file.
  - Replace each unapproved word with the approved word that the file gives, or write the sentence again where that word does not fit.
  - Put a word on the `Technical words:` line only as the **STE rules** allow.
  - Leave each line copied from the **design template** as it stands, with its word warnings.
  - Run the **RSDC Checker** again, until the STE check passes.
    Only a word warning can stay, with its cause: for example, a word that has no approved word with the same meaning.

- Save `step_3.yaml`, with what this step found, to hand back at the end of the run: the **components**, with where each one's source lives and the claims that name it; the **findings**; every defect, with the section that records it; the key of each view embedded, with its section; the **RSDC Checker**'s verdict on the English half, with each warning left standing and its reason; and the verdict of its STE check, with `steLeft`: each `[FAIL]` that stays, and each word warning that stays in a line that this skill wrote, with its line and its cause.
  Update the run record with the **step saver**, which also writes `step_N.yaml` from `--set` and `--json`.

## Step 4 - Have chinese Write the Twin

- Run the **chinese skill** on the English half Step 3 wrote, handing it the path:

  ```
  /chinese
  {output dir}\{app name}-RSDC.md
  ```

  - It writes `{app name}-RSDC-tw.md` beside it, and reports whether it translated the whole twin or only what changed, and its parity result.
  - Pass each question it asks — whether to overwrite a twin, whether to commit the pair — to the caller, or, when a skill runs this one, to the person it passes the question to; a pair committed together is what lets the next run translate only what changed.

- Translate nothing here, and do not edit the English half while the **chinese skill** runs — it treats its source as read-only.
  A defect it reports in the English half is corrected after it ends, and the **chinese skill** is run again.
  When it reports such a defect before it translates, as its Step 1 does for a placeholder in a retired form, let it stop there: correct the English half, run the **RSDC Checker** and its STE check of Step 3 on it again, and then run the **chinese skill** again.
  Give the **RSDC Checker** the directory `englishFix-{K}` of the Working Dir as `--work-dir`, so that it does not write over the exports and the STE output that `step_3.yaml` names.
  - Example: `{python} {skillGroups.common}/scripts/save_step.py --skill gen-rsdc-app --run {yymmdd}.{N} --next-k "englishFix-{K}/"` gives `{K}`.
  Keep each correction and the verdicts of the checks run again, and write them into `step_4.yaml` as `englishFixes` when you save it at the end of this step; `step_3.yaml` stays as Step 3 wrote it, because each step file holds only the outputs of its own step.
  Do not save `englishFixes` before that with `--append`: the save at the end writes `step_4.yaml` again, and the earlier entries are lost.

- **Check the twin against the English half** with the **RSDC Checker**, `--tw` and `--keep`, once the **chinese skill** has ended:
  - Example: `{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "{output dir}/{app name}-RSDC.md" --tw "{output dir}/{app name}-RSDC-tw.md" --keep "{skillGroups.common}/references/tw-keep-english.md" --forbid gen-rsdc-app --forbid imp-app --forbid check_rsdc.py --forbid structurizr`
  - Save what it printed to `rsdc-check-tw.txt` in the Working Dir.
  - Close each `[FAIL]` through the **chinese skill**, never by hand in the twin: correct a fault that starts in the English half there; for a fault of the translation, delete the twin, and the next run of the **chinese skill** builds it whole.
    Then run the **chinese skill** again and this check again, and pass its question whether to commit the pair to the caller again.
  - Read each `[WARN]`, and name each one that this run did not cause.
    Close each one that this run caused with `/chinese {output dir}/{app name}-RSDC.md run step 3`: its parity check names the lines, and the **chinese skill** corrects them in the twin, so the twin is not deleted for a warning.

- **Hand back what was written**, for whoever ran this skill to record.
  Write the **handoff file** `handoff\gen-rsdc-app\{yymmdd}.{N}.md` whole, with the Run Number of this run; read what the **c4 skill** reported from `step_1.yaml`, the **context names** from `step_2.yaml`, and what Step 3 found from `step_3.yaml`.
  When `englishFixes` of this step has an entry, take the verdicts of the **RSDC Checker** and its STE check from its last entry, because the English half changed after Step 3.
  It holds:
  - the **design pair** as two links, with the section counts its two halves were matched on;
  - the **C4 model** and the **view files** as two links, with the Run Number of the run of the **c4 skill** and where the deployment comes from;
  - the **context names**, with the name of the **C4 model** before each one the user changed;
  - a **Components** table with columns **Component** (its name in the design pair), **File** (where its source lives in the **app dir**) and **Obligations** (the claims of the **verification obligations** that name it, each one not yet proven marked *not verified*);
  - a **Findings** table with columns **Asked for** (the **requirements record** entry, or `—` when there is none), **What the code does** and **Recorded as** (the section that now carries it);
  - every defect the derivation found, with the section that records it;
  - what the **RSDC Checker** found on the English half: its verdict, and each warning left standing, with its reason;
  - what its STE check found on the English half: its verdict, and each word warning that stays, with its line and its cause;
  - what the **chinese skill** reported: whether it translated the whole twin or only what changed, its parity result, and whether the pair was committed;
  - and that no code changed, and that only Structurizr local was left running: its URL, the PID of its server, and that `kill <pid>` stops it, or `Stop-Process -Id <pid>` on Windows.

- Save `step_4.yaml`, with: what the **chinese skill** reported — whether it translated the whole twin or only what changed, its parity result, and whether the pair was committed — `englishFixes` as one `--json` value, each correction of the English half with the verdicts of the checks run again, or an empty list; the path of `rsdc-check-tw.txt` and the verdict of the **RSDC Checker** in it, and the path of the **handoff file**.

- Update the run record with the **step saver**, with `--last`, because it is the last step.

- Show the paths of the **handoff file** and of the run record, as **MUST FOLLOW** tells.
