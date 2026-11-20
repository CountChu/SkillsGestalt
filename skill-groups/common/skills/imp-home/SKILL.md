---
name: imp-home
description: >-
  Carries a hub app through five commands in a target the prompt names. A hub is a Node
  server serving one page of buttons, one per link in its
  `app.config.json`. `setup` creates the target frame once, seeded from a
  hub the prompt names; `gen` writes the app from the design in the skill's references - an RSDC
  document and a wireframe, each with its 繁體中文 twin - and copies them and their C4 model into the target;
  `update` changes the target's copy first and the code second; `test` serves the hub and reads it as a
  reader would; `run` starts it and stops once it answers; both leave it running. `gen` and `update` never serve what they
  wrote, and `test` and `run` change nothing; off Windows, a `gen` or `update` that restructures code, or an `update`
  while the model lags, redraws it, leaving Structurizr local running. The first `update` closes `setup` and `gen` for good. An entry
  may be MOUNTED: the hub serves it under its own path, named by a registry entry. Each
  run writes an MD report, step files and a run record.
---

# TERMINOLOGY

Each skill uses these terms with the same definition.

- **`run step N`** — a selector at the end of a prompt, which identifies one step.
- **Run Number** — the number of one run, `{yymmdd}.{N}`.
  `{N}` is the sequence number of the run of this skill on that date, and it starts at 1.
- **Working Dir** — the directory for one run, which holds all the working data of the run: its step files, its data files and its temporary files.
  For this skill it is the Checkpoint Dir, and **CONFIGURATION** gives it.
  The skill does not remove it.
- **Checkpoint Dir** — a Working Dir in `checkpoints\` at the root of the workspace.
- **Step file** — the `step_{N}.yaml` in the Working Dir.
  Each step writes its outputs there.
  Thus, a subsequent step reads these outputs, and does not calculate them again.
- **Run record** — the file that records the time and the model of each step of one run.
  The analysis of the efficiency of a skill uses it.
- **MD report** — the Markdown report that a skill writes into the wiki vault, in a folder that has the name of that skill.
  It has the standard header (Skill, Run record, Created, Updated, Prompt) above its sections of results.

# DEDICATED TERMINOLOGY

The terms that only this skill uses.
The glossary owns each definition — a step uses the term rather than restating what it means.

- **target** — the directory the prompt names on its second line, e.g. `artifacts/bios-home`, relative to the workspace root.
  It is where a hub lives, and from **setup** onward it is that hub's **source**, not a build product.
- **command** — the word on the prompt's third line: **setup**, **gen**, **update**, **test** or **run**.
  Exactly one per run, and it decides which steps execute.
- **lifecycle** — the one-way order `setup` → `gen` → `update`, with **test** and **run** available at any point after there is code.
- **lifecycle record** — `{target}\.imp-home.json`, carrying the **phase**, a `history` of every **command** run against this **target** with its timestamp, and `modelLags`, `true` while the **target model** lags the code.
  It lives in the **target** rather than in a step file because the **lifecycle** spans sessions and a per-run file would forget it.
  The app never reads it.
- **phase** — the last state-changing **command** the **lifecycle record** carries: `setup`, `gen` or `update`.
- **setup** — the **command** that creates the **target frame** once.
- **gen** — the **command** that writes the **target code** from the **seed documents** and then copies those documents into the **target**.
  It runs as many times as it takes.
- **update** — the **command** that changes an already-generated **target**: **target documents** first, **target code** second, as many times as it takes.
- **test** — the **command** that serves the **target** and then reads it as a reader would, both halves.
  It is for a reader who wants to know the hub is **right**, and it is the only **command** that inspects what was served.
- **run** — the **command** that starts what is already in the **target**, confirms it answers, says where, and stops.
  It is for a reader who wants to **use** the hub, so unlike **test** it checks nothing beyond the server being up and judges nothing at all.
- **hub name** — which **seed entry** a **target** was seeded from.
- **seed** — this skill's own `server\` and `references\`.
- **seed documents** — the **seed**'s `references\Home-RSDC.md`, `Home-RSDC-tw.md`, `Wireframe.md` and `Wireframe-tw.md`.
  `Home-RSDC.md` decides what a hub must **do**; `Wireframe.md` decides what its page must **contain**.
  Together they are what **gen** generates from.
- **seed model** — the **seed**'s `references\c4\workspace.dsl` and its `views\`: the C4 model of the hub, which the c4 skill draws from `server\` and `Home-RSDC.md` embeds.
- **seed entry** — the `homes.{hub name}` block of the **skill config**: the port, the title and the starting **link list**.
- **skill config** — `config.yaml` at this skill's root, carrying `homes` and the **app registry**.
- **app registry** — the `apps` key of the **skill config**: a **registry name** mapped to that app's `appDir`, the `skill` that owns it, and its default `label`, `href` and `note`.
- **mount source** — a **registry name** on the prompt's `mounts:` line.
- **registry name** — the key of an **app registry** entry.
  A skill that assembles exactly one app is named by **itself**; a skill that assembles many — one per directory it is pointed at — has no single app dir to be named by, so each of its apps is named by **itself** instead.
  Which of the two a name is does not change how it resolves: both arrive at one reviewed entry.
- **owner skill** — the `skill` of a **mount** or of an **app registry** entry: who to run when that app needs building or repairing.
  It is written on every entry rather than inferred from the key, because a key that is an app name would otherwise name a skill that does not exist.
- **target frame** — what **setup** writes: the **target** directory, its `public\`, the **app config**, `start.cmd`, `README.txt` and the **lifecycle record**.
- **target code** — the **target**'s `server.js` and `public\app.css`, written by **gen** and thereafter edited by **update**.
- **target documents** — the **target**'s `docs\Home-RSDC.md`, `docs\Home-RSDC-tw.md`, `docs\Wireframe.md` and `docs\Wireframe-tw.md`: the copy **gen** leaves behind.
- **target model** — the **target**'s `docs\c4\workspace.dsl` and its `views\`, beside the **target documents**: the C4 model of this hub.
- **RSDC standard** — the chapter-responsibility rules `Home-RSDC.md` is written to: which question each of the four parts answers, and what each may not reach forward into.
- **app config** — the `app.config.json` beside the **target**'s `server.js`: the configuration file that the hub reads.
- **link entry** — one item of the **link list**: a `label`, an `href`, and an optional `note`.
  Its order in the list is its order on the page.
- **link list** — the **app config**'s `links`.
- **dead link** — a **link entry** that the page cannot navigate to; the **target documents** say which ones.
- **mount** — a **link entry** carrying a `mount` field, which makes the hub serve that app itself instead of linking away to it.
  Its `href` is then a path on the hub's own origin, from which the **target documents** derive its **mount prefix**.
- **mount prefix** — the path a **mount** answers under, which the **target documents** derive from its `href`.
- **setup tool** — `setup_target.py`, this skill's own tool, which writes the **target frame**.

# CONFIGURATION

The values that this skill uses in a run.
Every path below is a constant of the skill; everything about the hub being worked on is read from the **target** the prompt names.

The inputs and tools, which the run reads or runs:

- **Workspace configuration** — the [config.yaml](config.yaml) at the root of the workspace.
- **seed** — `{skillGroups.common}\skills\imp-home\server\` and `{skillGroups.common}\skills\imp-home\references\`.
- **seed documents** — [Home-RSDC.md]({skillGroups.common}/skills/imp-home/references/Home-RSDC.md), `Home-RSDC-tw.md`, [Wireframe.md]({skillGroups.common}/skills/imp-home/references/Wireframe.md) and `Wireframe-tw.md`.
- **seed model** — `{skillGroups.common}\skills\imp-home\references\c4\workspace.dsl` and `views\` beside it.
- **c4 skill** — `{skillGroups.common}\skills\c4\SKILL.md`, which draws a **target model** again, on macOS and Linux only, and needs the `structurizr` program, which the **RSDC Checker** also needs to read the **target model**.
- **RSDC Checker** — `{skillGroups.common}\scripts\check_rsdc.py`, which with `--c4` compares the **target documents** with the **target model**.
- **setup tool** — `{skillGroups.common}\skills\imp-home\setup_target.py`.
- **skill config** — `{skillGroups.common}\skills\imp-home\config.yaml`.
- **RSDC standard** — `{skillGroups.common}\references\RSDC-Standard.md`.
- **Run data rules** — `{skillGroups.common}\rules\run-data-rules.md`.
- **configs of other skills** — the config of each skill under the roots of `skillGroups`, which **setup** searches for a claim on the **target**.
- **Node** — `node`, on `PATH`, which starts the hub.
- **server origin** — `http://127.0.0.1:{port}`, where the port is the **app config**'s `port`.

The working data of a run, which no person and no skill reads after the run:

- **Working Dir** — the Checkpoint Dir, `checkpoints\imp-home\{yymmdd}.{N}\`: the step files, the probes, Step 3's throwaway copy of the **target** at `target-copy\` in it, the hub copy of `test_hub.js` at `test-hub\` in it, and the exports of the **target model** that the **RSDC Checker** saves in `c4-check\` in it.

The last outputs, which a person, a different skill or a subsequent analysis reads:

- **Run record** — `database\skill-runs\imp-home\{yymmdd}.{N}.yaml`.
- **MD report** — `{wikiDir}\imp-home\imp-home-{hub}-{command}-{yymmdd}.{N}.md`, carrying the **hub name**, the **command** and the Run Number, where `wikiDir` comes from the workspace [config.yaml](config.yaml) (resolved in Step 0) — never hardcode the wiki root.
- **target** — from the prompt's second line, relative to the workspace root.
  It sits outside the wiki vault.
- **lifecycle record** — `{target}\.imp-home.json`.
- **target documents** — `{target}\docs\`.
- **target model** — `{target}\docs\c4\`.

# MUST FOLLOW

- **The design decides what the code is, not the other way round.**
  **gen** generates the **target code** from the **seed documents**, and **update** changes the **target documents** before the **target code**.
  At no point is code written first and described afterwards — a design produced that way is a transcript, and worth nothing to the next reader.
  The **target model** is the one exception, because it is a picture drawn from the code: a **gen** or an **update** that changes the structure draws it again after the code, and the design it follows was still written first.
- **`gen` copies the documents it generated from, and the **seed model** they embed, into the target, in the same run.**
  Code without the design it came from is code nobody can check, and a design left only in the seed is one every later hub would silently share.
  If the copy did not happen, the **gen** did not finish.
- **The lifecycle runs one way, and the first `update` closes the door behind it.**
  Once the **lifecycle record** carries an `update`, the **commands** **setup** and **gen** are refused for that **target** for good.
  A hub that has begun to diverge must not be regenerated back to the seed by a command that does not know what it is overwriting.
  - **What that costs is worth naming.**
    After the first **update** there is no regenerate-from-scratch path: every change, however small, is made against the **target**'s own files.
    That is deliberate — regeneration is what **gen** was for, and it was available for exactly as long as the hub had nothing of its own to lose.
- **`update` refuses documents older than the code.**
  If a **gen** ran after the last change to the **target documents**, re-read them before changing anything: updating a design the code has already moved past writes the change into a document that was already wrong.
- **Every document is a pair, and both halves move together.**
  A section changed in `Home-RSDC.md` is changed in `Home-RSDC-tw.md` in the same run, under the same number; the wireframe pair carries the same rule.
- **`setup` runs once per target.**
  A **target** that already carries a **lifecycle record** is refused, naming the **phase** it is in and the **command** that follows it.
- **`test` and `run` change nothing.**
  **test** starts what is there and then checks and reads it; **run** starts it and stops once it answers.
  Either one that finds a defect names it and stops; fixing it is a **gen** or an **update**, whichever the **phase** allows.
- **`gen` and `update` do not serve what they wrote.**
  Writing and verifying are asked for separately, so an iteration is not charged the cost of a review nobody wanted yet.
  Both **commands** therefore end by saying the hub has **not** been run and naming **test**.
  - **What that costs is worth naming, and it is not the same for both.**
    An **update** still carries Step 3's own re-proving, on a throwaway copy at a spare port.
    A **gen** carries nothing: it ends having written a `server.js` that has never been started.
    Say so plainly rather than letting a clean-looking report imply otherwise.
- **The setup tool belongs to `setup` alone.**
  No other **command** may invoke it.
  It writes a **target frame** from the seed, so calling it later would revert whatever the **target** has become.
- **The target owns its code and its design; the seed is only a starting point.**
  No **command** after **setup** edits the **seed**, and two hubs are allowed to diverge — that is what makes them two hubs rather than one rendered twice.
  The cost is accepted: a later fix to the **seed documents** reaches no target already generated.
- **Never hardcode a hub.**
  No **hub name**, target path, port, title, label or URL may appear in this file, in the **seed**, or in the **setup tool**.
  The prompt names the target and the **skill config** seeds it.
- **One target per run.**
  The **command** applies to exactly one **target**.
  A run never works on two, and never falls back to "the only one" when the prompt named none — it asks.
- **The hub name says what a target was seeded from, not what it is called.**
  **setup** takes it from the prompt and writes it into the **lifecycle record**; the **target** directory may be named anything.
  Two targets may therefore be seeded from one **seed entry** — and if they are, both carry that entry's port, which two hubs cannot both bind.
  Say so when it happens, rather than leaving it to whichever one starts second.
- **Every command appends to the lifecycle record.**
  A **command** that changed the **target** and did not record itself leaves the next run to guess the **phase**, and the gate above is only as good as what it reads.
- **A mount is named by a registry entry, never by a path typed into the prompt.**
  A path in a prompt is unreviewed input that reaches the filesystem; the **app registry** is the reviewed list, and a **mount source** that is not in it is a stop that says what to add, not a guess.
- **This skill starts nothing else and repairs nothing else.**
  The one exception is the Structurizr local that the **c4 skill** leaves running when a **gen** or an **update** has it draw the **target model** again.
  A button whose destination is down belongs to the skill that owns that destination.
  Name it and stop.
  Making an app mountable is the work of its **owner skill** — if an `app.js` is missing, name that **owner skill** and stop.
- Run the workflow one step at a time, and show the number of each step.
- **Honor a `run step N` selector**: run Step N, and then stop.
  A `run step 0` starts a new run.
  Each other `run step N` continues the last run of the skill: it uses the Run Number, the Working Dir and the run record of that run, and reads the output of each previous step from its step file.
  If the prompt also names a **target** or a **command**, they must be the same as in the `step_0.yaml` of the last run; if not, stop, and name the **target** and the **command** of the last run.
  Do not run a subsequent step.
  It is distinct from the **run** command — `run` alone on the third line is the command, while `run step` followed by a number is the selector, and a prompt may carry both.
- Obey [report-md-rules.md]({skillGroups.common}/rules/report-md-rules.md) for the header and the shape of the MD report.
- Obey [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) for the Run Number, the step files, the run record and the Working Dir of a run; **CONFIGURATION** gives what goes into the Working Dir.
  A refusal by the gate stops the run at `step_0`, and the run record records it as run-data-rules.md tells.
- Obey the **target documents** — on a **gen**, the **seed documents** it generates from — for what the hub does and what its page carries; a **change request** that departs from them is written into the **target documents** too, as Step 2 and Step 3 tell.
- **Before the skill ends, display the server origin, target, MD report and run record** — show only those four, and render each as a clickable Markdown link.
  If the MD report file is not there, for example after a `run step 0` or a refusal by the gate, do not show the MD report.
  If the run stops before it writes the run record, show no path, and tell the user where it stopped.
  The **server origin** is an `http://` URL and links as itself, and is shown only by **test** and **run**, the two **commands** that start a server; **setup**, **gen** and **update** omit it, having left nothing running.
  The MD report lives in the vault, outside this workspace, so link it with an `obsidian://open?vault={vaultName}&file=<vault-relative-path>` URI (e.g. `[imp-home-{hub}-{command}-{yymmdd}.{N}.md](obsidian://open?vault={vaultName}&file=imp-home/imp-home-{hub}-{command}-{yymmdd}.{N}.md)`); the **target** and the run record keep a workspace-relative, forward-slash target (e.g. `[{yymmdd}.{N}.yaml](database/skill-runs/imp-home/{yymmdd}.{N}.yaml)`).
  - Do this for each run, and also for a run of only one step.

# Prompt Examples

## Prompt 1

```
/imp-home
artifacts/bios-home
setup
bios-home
mounts: imp-bios-logs, imp-bios-logs-search, imp-boot-times
```

## Prompt 2

```
/imp-home
artifacts/bios-home
gen
use black buttons.
```

## Prompt 3

```
/imp-home
artifacts/bios-home
update
use blue buttons, each button display only title.
```

## Prompt 4

```
/imp-home
InvHome
update
mounts: InvDataflow
```

`InvDataflow` is a **registry name** of the second kind: the app is assembled by `imp-app`, which builds a different app for every directory it is pointed at and so has no single app dir to be named by.
The entry carries `skill: imp-app`, which is what the hub reports if that app has no `app.js` yet.

## Prompt 5

```
/imp-home
artifacts/bios-home
test
```

## Prompt 6

```
/imp-home
artifacts/bios-home
run
```

## Prompt 7

```
/imp-home
artifacts/bios-home
test
run step 4
```

# Workflow

**The command routes the run.**
Without a `run step N`, Step 0 runs always and is where the gate is enforced.
Step 1 runs for **setup** only, Step 2 for **gen**, Step 3 for **update**; Step 4 runs for **test** and **run** only.

**No command both writes and serves.**
**setup**, **gen** and **update** end with files on disk and start nothing; **test** and **run** start a server and write nothing.
That split is what lets an iteration cost only what it changed, and it is also what stops a run from implying it checked something it never looked at.
The price is that a **gen** can finish without its `server.js` ever having been started — stated, not hidden.

## Step 0 - Warmup

- Find `{python}`, the Python of the `.venv` at the root of the workspace.
  It is `.venv/bin/python` on macOS and Linux, and `.venv\Scripts\python.exe` on Windows.
  Run each script of the steps that follow with `{python}`: the **setup tool** needs `PyYAML`.
  Each command runs in a new shell, and a new shell does not use the `.venv` that a different command started.
  If the workspace has no `.venv`, stop.
  Tell the user to make it, as step 3 of forge-setup.md in the `common` skill group tells.
  The app itself needs no Python at all.
  **Node** must be on `PATH`; check `node --version` answers.
  There is nothing to `npm install`.

- Read [config.yaml](config.yaml), the configuration file at the root of the workspace, and find these values:
  - **`wikiDir`**: the root of the MD reports.
    The report of this skill goes into `{wikiDir}\imp-home\`.
  - **`vaultName`**: the last part of the path of `wikiDir`, for example `MyVault`.
    It is the name of the Obsidian vault, and the `obsidian://` link uses it.
  - **`skillGroups`**: the map from the name of a group to the root of its skills.
    The directory of this skill is `{skillGroups.common}\skills\imp-home\`.
  - Replace each `{python}`, `{wikiDir}`, `{vaultName}` and `{skillGroups.common}` in this `SKILL.md` with the value that you found.
    Do this also in the commands and in each link target.
  - If `config.yaml` is missing, or if a necessary key is not in it, stop, and tell the user to supply it.

- Before you run the workflow, make sure that these files are in the directory of this skill; if one is missing, stop, and name it:
  - the **setup tool**
  - `{skillGroups.common}\skills\imp-home\scripts\test_hub.js`
  - the **seed documents** and the **seed model**

- Get the Run Number, as run-data-rules.md tells, and write the run record of the run.
  It comes before the gate below, so a run the gate refuses still leaves its run record.

- This skill calls no API and needs no credential of any kind.

- The prompt agrees with one of the examples in **Prompt Examples**.
  Parse it, and find these items:
  - **target** — the second line, a directory path.
    If none is given, ask; never pick one.
  - **command** — the third line: `setup`, `gen`, `update`, `test` or `run`.
    Any other word, or none, is a stop that lists the five in **lifecycle** order.
  - **hub name** — for **setup** only, the fourth line: which **seed entry** to seed this **target** from.
  - **mount sources** — the comma-separated **registry names** on an optional `mounts:` line.
  - **change requests** — for **gen** and **update**, every remaining prose line, each one a change the user is asking for.
    For **test**, any remaining prose line is instead a **review focus**: something to look at first.
    **run** takes none, and prose on a **run** is a stop that asks whether **test** was meant.
  - an optional trailing **`run step N`** selector.
    `run` on the third line is the **command**; only `run step` followed by a number is the selector.

- **Read the lifecycle record and enforce the gate.**
  This is the check the whole **lifecycle** rests on:
  - Read the **lifecycle record** if it is there, and take the **phase**, the `history` and `modelLags` from it; a record without `modelLags` gives `false`.
    A **target** with no record has never been set up.
  - **setup**: refused if a record exists.
    Name the **phase** and the **command** that follows it.
  - **gen**: refused if `update` appears anywhere in `history` — say that this target is past the point of no return and that **update** is how it changes now.
    It also needs a record, so a **target** never set up is refused too.
  - **update**: needs the **lifecycle record**, the **target code** and the **target documents**; with no record, say to run **setup** first, and if either of the other two is absent, say to run **gen** first.
  - **test** and **run**: need the **lifecycle record** and the **target code**; with no record, say to run **setup** first.
    Any **phase** that has it is fine.
    Neither is ever refused for what the **lifecycle** has done — they change nothing, so there is nothing for the gate to protect.
  - A **setup** run against a **target** that already holds files but no record writes the **app config**, `start.cmd` and `README.txt` anew: say so whenever the gate asks for **setup**.

- **Settle the hub name**, which comes from a different place depending on the **command**:
  - **setup**: the prompt's fourth line.
    If it is missing, ask — never fall back to the **target**'s last path segment, because that seeds from an entry nobody chose and the mistake surfaces only later, as a wrong port or a wrong title.
  - **gen**, **update**, **test**, **run**: the `hub` field of the **lifecycle record**, where **setup** wrote it.
    A record without one predates that field; say so and ask which **seed entry** the **target** came from rather than guessing.

- **For `setup` only**, resolve the **seed entry** `homes.{hub name}` of the **skill config** for the port, the title and the starting **link list**.
  A **hub name** that is not a key of `homes` is a stop listing the keys that are.
  Then resolve each **mount source** through the **app registry** into a complete **link entry**, in the order the prompt gave; a name that is not a key of `apps` is a stop naming what to add.

- **For every other command**, read the **app config** in the **target** for the port and the current **link list**.
  A `mounts:` line is then a change request, resolved through the **app registry** the same way.

- For each **mount** in the resolved **link list**, check whether its `appDir` holds an `app.js`.
  Record which do and which do not — one that does not is a pending run of its **owner skill**, not a fault here.

- **For `setup` only**, check the ownership of the **target**: search the skills roots of `skillGroups` for another skill whose config claims the same directory.
  If one does, stop and report both claimants and ask which owns it.

- Check whether the port is already taken.
  A live answer usually means an earlier run's server is still up, which is fine — say so, and either reuse it or stop it rather than starting a second one that cannot bind.

- Derive the path of the MD report from the **hub name**, the **command** and the Run Number.

- Save `step_0.yaml`, with: the resolved `wikiDir`, the **target**, the **hub name** and where it came from, the **seed entry** for **setup**, the **command**, the **phase**, `history` and `modelLags` read from the **lifecycle record**, the gate verdict, the port and whether it was in use, the **link list** and its count, every **mount source** and what it resolved to, which mounts carry an `app.js`, any **change requests** or **review focus**, the Node version, the Run Number, the output paths, and the step selector.
  Add this step to the run record.

- Display the **target**, the **command**, the **phase** and what the gate decided.
  Creating the MD report file is optional in this step.

## Step 1 - Setup the Target

- **Runs for the `setup` command only.**
  For any other **command**, skip to the step that command routes to.

- Read the **target**, the **hub name**, the **seed entry** and the resolved **link list** back from `step_0.yaml`.

- **Run the setup tool** to write the **target frame**:
  - Pass one `--mount` for each **mount source**, in the order the prompt gave; the tool resolves it through the **app registry**, rejects a name that is not in it, and adds nothing for one the **seed entry** already mounts.
  - Example: `{python} {skillGroups.common}/skills/imp-home/setup_target.py --hub {hub name} --target {target} --mount {mount source}`
  - It creates the **target** and its `public\`, and writes the **app config**, `start.cmd`, `README.txt` and the **lifecycle record** with **phase** `setup`.
  - **It writes no `server.js`.**
    A frame is not an app; producing one is what **gen** is for.
  - It rejects a **link list** that is missing, empty, or carries an entry without a `label` or an `href` — a blank button looks like something that ought to work.
    It rejects a **mount** with no `appDir`, one whose `href` is not a path on this origin, one that would shadow one of the hub's own routes, or two claiming the same **mount prefix**.
  - A **mount** whose `appDir` has no `app.js` is **reported, not rejected**: that app's **owner skill** has not run yet.

- **Say what comes next**: the **target** now has a frame and nothing to run.
  The next **command** is **gen**.

- Save `step_1.yaml`, with: the files written and their sizes, the **link list** carried across, each **mount**'s readiness, and the **lifecycle record** written.

- Add this step to the run record, and write `result: completed`, because it is the last step of a **setup**.

- Save the MD report file.
  Add a **Setup** section at the end of the file, and show it: the frame written with sizes, the buttons carried across, any mount reported as not yet ready, and the **phase** now recorded.

## Step 2 - Generate the App

- **Runs for the `gen` command only.**
  For any other **command**, skip to the step that command routes to.

- Read the **target**, the **change requests** and the **link list** back from `step_0.yaml`.

- **Read the seed documents first, and generate from them.**
  They are the specification, not background reading:
  - `Home-RSDC.md` — §2.8 *Presentation Contract* for what the page carries and where its buttons come from, §2.6 *Config Schemas* for the **app config** it reads, §2.7 *Derivation Rules* for the **dead link** count and the **mount prefix**, §2.9 *HTTP API* for the routes, §2.10 *Mountable Handler* for what a **mount** requires, §2.11 *Invariants* for the invariants, and its Design and Coding chapters for the components, the layout, escaping and how the code is written.
  - `Wireframe.md` — §1 for the page's structure, §2 for the elements every button must carry, §3 for the pages that are not the hub page, §5 for what the page must not contain.
  - Where a **change request** contradicts a **seed document**, the request wins for **this target** — but say so plainly, and write the difference into the **target documents** when they are copied below.
    A hub whose code and design disagree on the day it is generated is one nobody can check afterwards.

- **Write the target code** — `{target}\server.js` and `{target}\public\app.css` — to satisfy the documents above and every **change request**.
  On a later **gen**, regenerate against the same documents rather than patching around the last result.

- **Then copy the seed documents into the target**, as `{target}\docs\`:
  - All four, both languages, in the same run — this is what makes the **target** self-describing.
  - Where this **gen** departed from a **seed document**, amend the copy so it describes **this** hub, under the same section number, and say what the departure costs.
  - From here those copies are the **target documents**, and the **seed documents** are no longer authoritative for this hub.

- **Then copy the seed model into the target**, as `{target}\docs\c4\`: `workspace.dsl` and `views\`, and not `workspace.json` or `.structurizr\`, which Structurizr local writes for one viewer.
  The views the **target documents** embed then sit beside them, as `c4/workspace.dsl`, and every `source` in it is a path from the **target**'s root, which has the **seed**'s `server\` layout.
  - Where this **gen** departed from the seed in the structure of the code — a file, a store or a system it reaches added or removed — run the **c4 skill** on the **target**, and embed its views anew in the **target documents**:

    ```
    /c4
    {target}
    ```

  - A departure that changes only text, buttons or values leaves the **target model** as it is.
  - Where a departure in the structure of the code calls for the **c4 skill**: on Windows, do not run it, and when it stops on macOS or Linux, for example for want of the `structurizr` program, do the same: the **target model** stays as it is, `c4` in `step_2.yaml` gives the reason, `modelLags` in the **lifecycle record** is set to `true`, and the report says that the **target model** and the views the **target documents** embed lag the code until an **update** on macOS or Linux draws it again.

- **Append to the lifecycle record**: a `gen` entry with its timestamp, and **phase** `gen`; where the bullets above did not set `modelLags` to `true`, set it to `false`, since the **target model** is then the **seed model** or the one the **c4 skill** just drew.

- **Say what comes next, and what has not happened.**
  This **command** wrote a `server.js` and did not start it, so nothing here has been observed running.
  The next **command** is **test**, or **run** to simply bring it up.

- Save `step_2.yaml`, with: each **change request**, the seed document sections generated against, the code files written, the documents copied, every departure recorded, `c4` (whether the **c4 skill** drew the **target model** again, and why), and the **lifecycle record** appended.

- Add this step to the run record, and write `result: completed`, because it is the last step of a **gen**.

- Save the MD report file.
  Add a **Gen** section at the end of the file, and show it:
  - **Summary line**: the code written, the documents copied, how many departures from the seed were recorded, and that the hub has not been run.
  - **Departures table** with columns:
    - **Change request**: the user's own words.
    - **What the seed documents say**
    - **Recorded as**: the section of the **target documents** that now carries it.

## Step 3 - Update the Target

- **Runs for the `update` command only.**
  For any other **command**, skip to the step that command routes to.

- Read the **target**, the **change requests**, the **link list** and `modelLags` back from `step_0.yaml`.

- **For each change request, decide first where it lands in the target documents**, then write it there:
  - **Route it by the scope that each of the target documents states**: §2.8 *Presentation Contract* of `docs\Home-RSDC.md` and the opening of `docs\Wireframe.md` say which statement belongs in which.
  - A change that fits nowhere in the documents is a change that does not belong in the code either.
    Say so and ask, rather than writing it into the code alone.
  - **Write both halves of every pair in this run**, under the same numbering.
  - Check every amended chapter against the **RSDC standard**, and correct what it does not permit.
  - **State the cost of a change that removes something**, in the document: what this hub can no longer do, and why that was worth it.
  - **Keep each design document from naming the other, as both documents tell.**

- **Then change the target code to match**, editing the **target**'s own files:
  - `server.js` and `public\app.css` for behaviour and appearance, the **app config** for the **link list**, the port or the title.
  - **Never invoke the setup tool**, and never edit the **seed**.
  - A `mounts:` change request is applied to the **app config**'s `links`, resolved through the **app registry**, each resolved `appDir` written as an absolute path, with each `\` in it turned into `/` first, and the entry's **owner skill** written beside it — the hub shows that owner on the page a failed mount serves, and without it a mount that cannot be prepared cannot say who to run.

- **Then draw the target model again, where this update changed the structure of the code** — a file, a store or a system it reaches added or removed — or where the `modelLags` read back from `step_0.yaml` is `true`:
  - Run the **c4 skill** on the **target**, and embed its views anew in the **target documents**:

    ```
    /c4
    {target}
    ```

  - Then run the **RSDC Checker** with `--c4` on `docs\Home-RSDC.md` of the **target documents**, with `--work-dir` at `c4-check\` in the Working Dir.
    - Example: `{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "{target}/docs/Home-RSDC.md" --c4 "{target}/docs/c4/workspace.dsl" --work-dir "checkpoints/imp-home/{yymmdd}.{N}/c4-check"`
    - A second run of it in the same run removes the exports of the first one in `c4-check\` and writes them again.
  - A `[FAIL]` line is a place where the **target documents** and the **target model**, drawn from the **target code**, disagree.
    Correct the half that this update got wrong, and run the checker again until it gives no `[FAIL]` line; then set `modelLags` in the **lifecycle record** to `false`.
  - A `[WARN]` that the comparison is skipped is not a pass: `rsdcCheck` in `step_3.yaml` records it as skipped, with its reason.
  - A change that touches only text, buttons or values leaves the **target model** as it is, and the checker does not run; say so in the report.
  - Where a change in the structure of the code, or a `modelLags` of `true`, calls for the **c4 skill**: on Windows, run neither it nor the checker, and when it stops on macOS or Linux, for example for want of the `structurizr` program, do not run the checker either: the **target model** stays as it is, `c4` in `step_3.yaml` gives the reason, `modelLags` in the **lifecycle record** is set to `true`, and the report says that the **target model** and the views the **target documents** embed lag the code until an **update** on macOS or Linux draws it again.

- **Re-prove what the change could have broken**, on a spare port against a throwaway copy of the **target** — never the real port and never the **target** itself.
  Put the copy at `target-copy\` in the Working Dir; it stays there when the probes end.
  The **target documents**' Verification Obligations list the obligations; re-run the ones this change could have touched:
  - Escaping, if anything touched how a label, href or note reaches the markup.
  - Mounting, if anything touched routing — including a **nested** path, a bare prefix, a throw, a rejection, a **floating** async failure, and a mount with no `app.js`.
  - An obligation that names `test_hub.js` is re-run as `node {skillGroups.common}/skills/imp-home/scripts/test_hub.js --run {yymmdd}.{N} checkpoints/imp-home/{yymmdd}.{N}/target-copy`, with the Run Number of this run; it puts its hub copy at `test-hub\` in the Working Dir.
    A second run of it in the same run writes `test-hub\` again, and the copy of the first one is lost.

- **Append to the lifecycle record**: an `update` entry with its timestamp, and **phase** `update`.
  If this is the first one, say plainly that **setup** and **gen** are now closed for this **target**.

- **Say what comes next, and be exact about what the probes above did and did not prove.**
  They ran against a throwaway copy, so they prove the change did not break what they cover — not that the **target** serves.
  The next **command** is **test**, or **run** to simply bring it up.

- Save `step_3.yaml`, with: each **change request**, the document sections it changed, the code files it changed, `c4` (whether the **c4 skill** drew the **target model** again, and why), `rsdcCheck` (the **RSDC Checker**'s arguments and its passed and failed counts, or `—`), the probes re-run and their results, and the **lifecycle record** appended.

- Add this step to the run record, and write `result: completed`, because it is the last step of an **update**.

- Save the MD report file.
  Add an **Update** section at the end of the file, and show it:
  - **Summary line**: how many change requests, whether this run was the one that closed the earlier commands, whether the **target model** was drawn again and what the **RSDC Checker** gave, and that the **target** itself has not been served.
  - **Changes table** with columns:
    - **Change request**: the user's own words.
    - **Document**: the section of the pair it was written into.
    - **Code**: the target files it then changed.
    - **Proved by**: the probe re-run for it, or why none was needed.

## Step 4 - Serve and Review the Target

- **Runs for the `test` and `run` commands only.**
  No other **command** starts a server.

- **`test` runs the whole step; `run` stops as soon as the server answers.**
  A **run** starts it, asks `/healthz`, reports the **server origin**, and ends — it does not compare the page to the **app config**, and it does not look at the page at all.
  That is the whole distinction between the two **commands**: **test** is for knowing the hub is right, **run** is for using it.
  A **run** that ends with a verdict on the page has quietly become a **test**, which is worse than either, because the caller asked for neither.

- **For `test`, this step has two halves and they run in that order: first what is checked, then what is judged.**
  The first is scripted and deterministic; the second is neither, and cannot be made so.
  **The checked half passing is not this step passing** — every check in it passes on a page nobody would want to use, which is the whole reason the judged half exists.
  A **test** that reports the first half and stops has not finished this step.

- Read the **target**, the port and the **review focus** back from `step_0.yaml`.

### The checked half

- **Start the server as a background process** and leave it running — it is a server, not a one-shot script, and this half ends when it answers, not when the command returns.
  - Example: `node {target}/server.js`
  - Use an absolute path.
    The hub resolves every path against its own directory, so the **target** is the only place it runs.
  - If the port was already in use, stop that server first rather than starting a second one that cannot bind.

- **Confirm the server answers before going on.**
  Ask `{server origin}/healthz`, which returns the title, the link count, how many are **dead links**, every **mount** with its state, and the assembly time.
  **A `run` ends here**, reporting the **server origin** and what `/healthz` said.

- **Check the served page against the app config, not against the source.**
  Fetch `/` and compare its anchors to the **app config**'s labels and hrefs, in order; then check it against each other rule that the **target documents** give the served page, such as what it may load and how its buttons look.
  For each **mount**, ask its prefix as well and record what answered.

- **Ask a probe what it would prove before trusting what it reported.**
  A check that cannot fail, or that a library quietly satisfied on the hub's behalf, reads exactly like a check that passed — a redirect followed automatically, a mount asked only at its root, a header read with the wrong case.
  Where the design names what a proof requires, meet it: a **nested** path for prefix stripping, and the redirect itself rather than what it led to.

### The judged half

- No script for this half.
  Open the page and look at it, as a reader would.
  This half is judgement.

- Confirm by looking, not by trusting the counts just gathered: the buttons are the **link list** in order; each URL reads correctly, character for character; what the page loads and how its buttons look are what the **target documents** require.

- **Look at whatever the prompt asked to be looked at, and then at the page as a whole.**
  Appearance is answered by the page, never by a status code — a stylesheet that was fetched is not a stylesheet that reads well.
  Say plainly when something was reasoned rather than seen.

- **Reconcile the page against the target documents' wireframe**, element by element, with each row that it marks required:
  - A page missing something the wireframe requires is a defect.
    Name it; do not fix it here.
  - A page carrying something the wireframe does not list is also a defect: either the element should go, or the wireframe should have said so.
    Name which, and leave it.
  - **Report it and stop — this **command** cannot record it.**
    The wireframe's own defects section is a **target document**, and only **update** writes those.
    So a defect found here is written down one **command** later, by whoever runs **update** next.
    That is the price of **test** changing nothing, and the report must carry enough for that **update** to be written without re-observing anything.

- **Say what a reader will experience per button** — including that this skill probes nothing, so a button pointing at a stopped app looks identical to one pointing at a running app, and how the **target documents** say a **dead link** is shown.
  Name the **owner skill** the **app config** records for each **mount**; the destination of any other button has no recorded owner, so say so rather than guess.

- **A mount is the one destination this skill can speak for.**
  Its state was read at startup, so say for each whether it came up, and for one that did not, name the app dir and its **owner skill** — then stop, because making it mountable is that skill's work.

- Do not repair a destination, restart another server, or edit another skill's output.

- Save `step_4.yaml`.
  **A `test` records** the **server origin**, the port and host bound, the process id, the Node version, the `/healthz` response, the anchor comparison, each **mount**'s state, the buttons reviewed, the **dead link** count, what was looked at and what it showed, the wireframe reconciliation, the overall state, and the recommended next **command**.
  **A `run` records only the first five of those** — origin, port and host, process id, Node version, `/healthz` — because it saw nothing else.

- Add this step to the run record, and write `result: completed`, because it is the last step of a **test** or a **run**.

- Save the MD report file.
  Add a **Serve and Review** section for a **test**, or a **Serve** section for a **run**, at the end of the file, and show it.
  - **A `test`'s section carries the tables and the verdict below.**
  - **A `run`'s section is one summary line and nothing else**: the **server origin**, how many buttons, how many are **dead links**, and how many **mounts** came up — every one of those read from `/healthz` rather than from the page.
    It carries no tables and no verdict, because it looked at nothing.
  - **Summary line**: the **server origin**, how many buttons, how many are **dead links**, how many **mounts** came up, whether the hub is usable as it stands, and which **command** the **phase** says comes next.
  - **Buttons table** with columns:
    - **Label**
    - **Href**: verbatim, exactly as the **app config** carries it.
    - **Note**
    - **State**: rendered, **dead link**, or **mount** with what its prefix answered.
  - **Mounts table** with columns:
    - **Prefix**
    - **App dir**
    - **Owner skill**: the one the **app config** records for it.
    - **Answered**: what came back from that prefix.
  - **Per-button notes**: what a reader meets at each destination, and the **owner skill** of a mount, or that no owner is recorded.
  - **Notes**: the wireframe reconciliation, anything seen rather than inferred about what this run changed, and anything the **target documents** accept as a cost rather than a defect, named as such so a later reader does not reopen it.
