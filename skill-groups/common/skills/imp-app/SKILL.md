---
name: imp-app
description: >-
  Builds one local web app or dashboard from plain prose - a Node server whose real
  work is done by a Python kernel, both standard library only, configured by one `app.config.json` -
  and carries it through seven commands: `vibe` builds and changes the app from prose; `reverse` derives its documents from the source
  and the live page, an RSDC design pair and a wireframe pair in English and 繁體中文; `update` changes
  only the code, for the user to try; `doc` then writes the changes into the documents; `test` runs
  the unit tests, then drives the page in a browser; `start` brings the app up and says where;
  `deploy` copies it to a target in its target list. The order is one-way: the first `reverse`
  closes `vibe`, the first `update` or `doc` closes `reverse`. `reverse` and `doc` (macOS, Linux) draw a C4 model and leave
  Structurizr local running. Per app it keeps one MD report, Checkpoint Dir
  and run record, appended to by every command, and a lifecycle record, `.imp-app.json` in the app
  dir, that enforces the order.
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
- **Handoff file** — a file that a run makes for a different skill, in `handoff\`.
- **MD report** — the Markdown report that a skill writes into the wiki vault, in a folder that has the name of that skill.
  It has the standard header (Skill, Run record, Created, Updated, Prompt) above its sections of results.

# DEDICATED TERMINOLOGY

The terms that only this skill uses.

- **app dir** — the directory the prompt names on its second line, e.g. `artifacts\InvCov`, relative to the workspace root and outside the wiki vault.
  It is where the app lives, and from the first **vibe** onward it is that app's **source**, not a build product.
- **app name** — the **app dir**'s last path segment with a trailing `-app` stripped, spelled exactly as the directory is (`artifacts\InvCov` gives `InvCov`, `artifacts\redfish-test-app` gives `redfish-test`).
  It names the **MD report** and the **design pair**, and the `step_0.yaml` of each run carries it, so the **session resolver** can find the runs of one app.
- **command** — the word on the prompt's third line: **vibe**, **reverse**, **update**, **doc**, **test**, **start** or **deploy**.
  Exactly one per run, and it decides which step executes.
- **lifecycle** — the one-way order `vibe` → `reverse` → `update`, after which **update** and **doc** take turns, one **cycle** at a time, with **test**, **start** and **deploy** available at any point once there is code.
- **cycle** — the **update** rounds before the next **doc**, from the last **doc**, or, before the first **doc**, from the first **update**: the user tries each round with **start**, asks for another **update** until the change is what was meant, and then runs **doc**.
- **lifecycle record** — `{appDir}\.imp-app.json`, carrying the **phase**, a `history` of entries, each with its timestamp, and the **code hashes**.
  It lives in the **app dir** rather than in the Checkpoint Dir because the **lifecycle** spans runs and a per-run file would forget it.
  The app never reads it.
- **phase** — the last state-changing **command** the **lifecycle record** carries: `vibe`, `reverse`, `update` or `doc`.
  **test**, **start** and **deploy** change nothing and so never change it.
- **adopted** — an **app dir** that already held code when the first **command** ran against it, with no **lifecycle record** of its own.
- **vibe** — the **command** that builds and changes the app straight from prose, with no document in the way.
- **reverse** — the **command** that ends the **vibe** coding: it reads the app's own source and its running page and writes the **app documents** out of them.
- **update** — the **command** that changes the code of an already-documented app, and nothing else: one round of a **cycle**.
  It repeats for as many prompts as it takes, and the **app documents** lag the code until **doc**.
- **doc** — the **command** that writes into the **app documents** what the code changed since the **code hashes** were recorded — the **update** rounds of a **cycle**, and any hand edit made outside this skill — and then records the **code hashes** again.
  It also takes a change to the documents that no code change carries.
- **test** — the **command** that asks whether the app is right, in two halves: the **unit tests**, then the **UI test**.
- **start** — the **command** that starts what is already in the **app dir**, confirms it answers, says where, and stops.
  It is for a reader who wants to **use** the app.
- **deploy** — the **command** that delivers the app to a **target**.
- **the app** — what this skill builds: a self-contained directory started with `node server.js`, whose real work is done by the **python kernel**, both standard library only.
- **fixed shape** — the layout every app this skill writes has, whatever its requirements ask.
  A **command** changes what the app does, never this:
  - `server.js` at the root, Node standard library only, its `listen` behind `require.main === module`, so requiring the file starts nothing.
  - `app.js` beside it — the **mountable handler**.
  - the **python kernel** under `scripts\`.
  - `public\`, holding the page the server serves by name: markup, styling and behaviour in separate local files, and every address the page emits written **relative to itself** — `./api/x` and `./app.css`, never `/api/x` and `/app.css`.
  - the **app config** beside `server.js`.
  - a `/healthz` route answering what the app resolved at startup — the values it read, the **python kernel** it found, the assembly time — and nothing secret.
  - the **unit tests** under `tests\`.
  - a `start.cmd` and a `README.txt`, so the folder is runnable by someone who was not in the conversation.
- **python kernel** — the Python under `{appDir}\scripts\`, standard library only, spawned by the server and relayed to the page.
- **app config** — the `app.config.json` beside the **app dir**'s `server.js`, and the **only** file the app reads.
  Every value the server or the **python kernel** would otherwise ask this skill for is carried here, which is what lets the folder be copied to a **target** and run there unchanged.
- **mountable handler** — `app.js` beside `server.js`, exporting `createApp(options)` and returning the `(req, res)` function the server would have listened with.
  It is how an app is served by something other than itself: a hub requires it, calls it once, and answers for the app under a path of its own.
  Owning a port and answering requests are separable, and only the first is about owning an address.
- **unit tests** — the tests under `{appDir}\tests\`, standard library only: `unittest` for the **python kernel**, `node:test` for the server.
  They are part of the app, not of this skill, so they run on a machine with nothing installed.
  Two names are discovered and no others — `tests\test_*.py` and `tests\*.test.js` — because a test file nothing runs reads exactly like one that passed.
- **UI test** — the judged half of **test**: the page driven in a real browser and read element by element against the **wireframe pair**.
  Fetching markup is not one.
- **playwright-cli** — the skill that drives a page in a real browser; it runs the program `playwright-cli`.
- **app documents** — the **design pair** and the **wireframe pair** together, under `{appDir}\docs\`.
  **reverse** writes them, **doc** changes them, and from the first **reverse** onward they, not the prompt history, say what this app must be.
- **design pair** — `{appDir}\docs\{app name}-RSDC.md` and its 繁體中文 twin `{app name}-RSDC-tw.md`.
  Written to the **RSDC standard**, they decide *what the app must be*.
- **RSDC** — Requirements, Specification, Design, Coding: the four parts of a **design pair** document, in that order.
- **wireframe pair** — `{appDir}\docs\Wireframe.md` and its 繁體中文 twin `Wireframe-tw.md`.
  They are the page's element inventory — every panel, control, table column and **visibility state** — read off the **running** page rather than written from the markup.
  The pair owns that inventory: nothing else restates it.
- **visibility state** — a part of the page that stays hidden until something happens, with what makes it appear.
- **document templates** — `assets\Wireframe-tmp.md` in this skill, and `RSDC-App-tmp.md`, the design template **gen-rsdc-app** writes the **design pair** to.
  They own the **shape** of a **app document** — which numbered sections it carries and what each one holds — so that two apps documented a year apart can be read the same way.
  A step points at them and never restates the section list.
- **RSDC standard** — the chapter-responsibility rules the **design pair** is written to: which question each of the four parts answers, and what each may not reach forward into.
  The **document templates** carry its shape; it carries the reasoning.
- **gen-rsdc-app** — the skill **reverse** runs to write the **design pair** from the app's source.
  It changes no code, leaves only the Structurizr local of the **c4 skill** running, and hands back what it wrote.
- **component** — one implementable piece of the app that has one job: the server, the **mountable handler**, one page, one **python kernel** entry point.
  The components are those of the C4 model that **gen-rsdc-app** has the **c4 skill** draw.
- **verification obligation** — a row of the **design pair**'s Verification Obligations, in its Coding part: a claim, the rule it proves, the observation that proves it and who makes it — or *not verified*.
  The rows are the only definition of "proved" this skill has.
- **prompt log** — the ordered record of every **vibe**, **update** and **doc** request, what it changed and how that change was proved.
  It is kept across runs in `{appDir}\docs\Prompts.md`, and the rounds of each run are also in the step file of their step — the history of *why* the app is shaped as it is, which the code cannot show.
- **code files** — the files of the **app dir** that make the app: `server.js`, `app.js`, the **app config**, `start.cmd`, `README.txt`, and every file under `public\`, `scripts\` and `tests\` but the `__pycache__\` a run of Python leaves there.
  The **app documents**, the **lifecycle record** and the app's own data are not code.
- **code hashes** — the hash of each **code file**, with the time and, when the **app dir** is in a git work tree, the commit, kept in the **lifecycle record**: what the code was when the **app documents** last caught up with it.
- **repaint test** — the rule that routes a statement between the two pairs: a statement that stays true when the page changes colour belongs in the **design pair**, a numbered section amended or added; one that would stop being true belongs in the **wireframe pair**, with the elements it describes.
  So what the app does, what a value *means* to a reader, and what a change costs are **design pair**; colour, hover, typeface and the page's element inventory are **wireframe pair**.
  "What the page shows" splits across both, which is why the test is the wording of the statement rather than its subject.
- **target** — a destination the app is delivered to, named on the prompt's fourth line and resolved through the **target list**.
  It is a copy of this app somewhere else, never a second source.
- **target list** — the `targets` **list** of the **skill config**: one entry per destination, each carrying a `name`, the `appDir` the code goes to **on that machine**, and the **app config** values that are true there and false in the **app dir**.
  A **target** is this same app somewhere else, so an entry says only what differs about that somewhere.
- **skill config** — `assets\config.yaml` in this skill, carrying the **target list**.
- **session resolver** — `resolve_session.py` in this skill's `scripts\`.
  It gets the app's Run Number on the first **command**, and on every later invocation reopens a run of that app — the run the user names, or else the newest one — so two invocations of one app cannot land in different directories.
- **test runner** — `run_tests.py` in this skill's `scripts\`.
  It discovers and runs the **unit tests** and prints one JSON result.
  It is this skill's tool, not part of the app.
- **deploy tool** — `deploy_app.py` in this skill's `scripts\`.
  It resolves a **target** through the **target list** and delivers the app to it.
- **code hasher** — `code_hashes.py` in this skill's `scripts\`.
  It records the **code hashes** in the **lifecycle record**, and compares the **code files** with them: which changed, which were added and which were removed since, and, when the **app dir** is in git, the diff.
- **RSDC Checker** — the shared `check_rsdc.py`: the checks of a **design pair** that a program can do, and with `--c4` the comparison of the **design pair** with the C4 model of the app.
- **c4 skill** — the shared `c4` skill: it draws the C4 model of an app from its source into `{appDir}\docs\c4\`, and leaves Structurizr local running on it.
- **server origin** — `http://127.0.0.1:{port}`, where the port is the **app config**'s `port`.
- **target origin** — the same for a **target**: the host and port that destination's own **app config** carries.

# CONFIGURATION

The values that this skill uses in a run.
Every path below is a constant of the skill; everything about the app being worked on is read from the **app dir** the prompt names.

The inputs and tools, which the run reads or runs:

- **Workspace configuration** — the [config.yaml](config.yaml) at the root of the workspace.
- **document templates** — `{skillGroups.common}\skills\gen-rsdc-app\assets\RSDC-App-tmp.md` and `{skillGroups.common}\skills\imp-app\assets\Wireframe-tmp.md`.
- **gen-rsdc-app** — `{skillGroups.common}\skills\gen-rsdc-app\SKILL.md`.
- **RSDC standard** — `{skillGroups.common}\references\RSDC-Standard.md`.
- **skill config** — `{skillGroups.common}\skills\imp-app\assets\config.yaml`.
- **session resolver** — `{skillGroups.common}\skills\imp-app\scripts\resolve_session.py`.
- **test runner** — `{skillGroups.common}\skills\imp-app\scripts\run_tests.py`.
- **deploy tool** — `{skillGroups.common}\skills\imp-app\scripts\deploy_app.py`.
- **code hasher** — `{skillGroups.common}\skills\imp-app\scripts\code_hashes.py`.
- **RSDC Checker** — `{skillGroups.common}\scripts\check_rsdc.py`.
- **c4 skill** — `{skillGroups.common}\skills\c4\SKILL.md`.
- **shared report rules** — `{skillGroups.common}\rules\report-md-rules.md` and `{skillGroups.common}\rules\run-data-rules.md`.
- **referenced notes** — the wiki notes that a requirement names, under `{wikiDir}\write-note\`.
- **gen-rsdc-app handoff file** — `handoff\gen-rsdc-app\{yymmdd}.{N}.md`, which **reverse** reads back.
- **configs of other skills** — the config of each skill under the roots of `skillGroups`, which a first **vibe** searches for a claim on the **app dir**.
- **Node** — `node`, on `PATH`, which starts the app.
- **playwright-cli** — `{skillGroups.external}\skills\playwright-cli\SKILL.md`.

The working data of a run, which no person and no skill reads after the run:

- **Working Dir** — the Checkpoint Dir, `checkpoints\imp-app\{yymmdd}.{N}\`, where `{yymmdd}.{N}` is the Run Number that the **first** **command** run against that **app dir** got: the step files, the data files, the probes, the snapshots that **playwright-cli** saves in `.playwright-cli\`, the exports of the C4 model that the **RSDC Checker** saves in the `doc-{K}\c4-export\` of each **doc**, and the throwaway copies of the **app dir** at `{app}-copy-{K}\` in it.

The last outputs, which a person, a different skill or a subsequent analysis reads:

- **Run record** — `database\skill-runs\imp-app\{yymmdd}.{N}.yaml`, with the same Run Number.
- **MD report** — `{wikiDir}\imp-app\imp-app-{app}-{yymmdd}.{N}.md`, where `{app}` is the **app name** and the Run Number is the Working Dir's, and `wikiDir` comes from the workspace [config.yaml](config.yaml) (resolved in Step 0) — never hardcode the wiki root.
  Its **Run record** field gives the path of the run record.
- **lifecycle record** — `{appDir}\.imp-app.json`.
- **app documents** — `{appDir}\docs\`.
- **prompt log** — `{appDir}\docs\Prompts.md`.

# MUST FOLLOW

- **The documents decide what the code is — from `reverse` onward, between cycles.**
  **vibe** is the one **command** allowed to write code that nothing describes, because at the start there is nothing yet to describe and a design written then would be a description of a guess.
  **reverse** ends that, and after it a change is a **cycle**: inside it the code leads and the user judges it by trying the app; **doc** closes it, and from then on the documents decide again — an implementation that disagrees with them is what changes.
  **doc** writes what a change is for, what it costs and each alternative a round tried and the user rejected before it writes the design: a design that only describes the code is a transcript, and worth nothing to the next reader.
- **The lifecycle runs one way, and each door closes behind it.**
  Once the **lifecycle record** carries a `reverse`, **vibe** is refused for that **app dir** for good; once it carries an `update` or a `doc`, **reverse** is refused too.
  - **What that costs is worth naming.**
    After the first **update** there is no re-derive-the-documents path: every document change is made by **doc**, by hand, against the **app dir**'s own files.
    That is deliberate — a design re-derived from source would delete exactly what the source cannot show: a cost that was accepted, an alternative that was rejected, a defect that was recorded.
    **reverse** was available for as long as the documents had nothing of their own to lose.
- **If the code has moved since the documents last caught up with it, say so at every command.**
  The **code hasher** compares the **code files** with the **code hashes**: an **update** round of the open **cycle** is one cause, and a hand edit made outside this skill is the other.
  **doc** writes both into the documents; until it has, the documents describe an app that is no longer there.
- **Every document is a pair, and both halves move together.**
  A section written or changed in `{app name}-RSDC.md` is written or changed in `{app name}-RSDC-tw.md` in the same run, under the same number; the **wireframe pair** carries the same rule.
  Two files that drift no longer say what the app is; they argue about it.
- **Keep every heading of a 繁體中文 twin in English** — character for character as its source has them — so the two can be read side by side and a reviewer can see at a glance that nothing is missing.
  File names, paths, config keys, step file field names and glossary terms keep their original form too; the prose around them is what is translated.
- **The app documents never name this skill, a command, or any of its tools.**
  A design that points at the procedure that produced it is half of a circular definition, and leaves no single source.
  A document states its own authority without naming what it outranks: *any implementation disagreeing with this document is what changes*.
- **Node serves and spawns; the python kernel decides.**
  The server parses none of the domain.
  A server that has grown a domain rule is a boundary in the wrong place — move the boundary rather than threading the value through.
- **The app must keep working with no skill present.**
  Everything a user does routinely is reachable from its page, with Node and Python standard library only — no `npm install`, no `pip install`, no package, no CDN, no font fetched at load.
  The skills exist to build and change the app, not to operate it.
  - The **skill config** does not travel with the app, so a component that finds no `config.yaml` beside it treats that as **normal, not fatal**: in the **app dir** and on a **target** there is none, and every value it would have read is already in the **app config** or on its command line.
- **The app is production code, however it was written.**
  No secret on a command line — a process list is readable by every other process, so a password reaches Python on **stdin** or not at all.
  No host, path or URL taken from a browser and used unchecked: an allow-list decided by the app, enforced again inside the **python kernel**, is what keeps the server from being a relay into the network behind it.
  Escape every value that reaches the page.
  **Never weaken one of these to make a command pass** — if a guard blocks a change, the change is wrong; say so and propose the version that is not.
- **A new value belongs in the app config; a new behaviour belongs in the python kernel.**
  If a change can be made by adding a key rather than a branch, add the key — that is what keeps the next change from needing this skill at all.
- **Every app is mountable, and both halves of that are written from the first cut.**
  Both halves are in the **fixed shape**: a `server.js` whose `listen` is guarded, with the **mountable handler** beside it, and the page's addresses relative to itself.
  A page the server *generates* several segments deep computes its way back rather than assuming it is at the root.
  - This is in the **fixed shape** rather than added when a hub appears, because **neither failure is visible in a reading**.
    An unguarded `listen` only shows when the file is required; an absolute address only shows when the app is served under a path — both at the moment somebody else depends on it.
    Retrofitting one app is an afternoon of document changes in two languages; writing it correctly costs a dozen lines.
- **The app dir is the source, and nothing in it is a build product.**
  No **command** regenerates the **app dir** from anything else, and a **deploy** copies out of it and never back into it.
  What sits on a **target** is a copy; what sits in the **app dir** is the app.
- **A change is not finished until the unit test that would have caught its absence exists.**
  **vibe** and **update** each write it in the same round as the change.
  A round with a change and no test is recorded as **unproven**, not as done.
- **`test` has two halves, and the checked one is not the step.**
  Every **unit test** passes on a page nobody can use, which is the whole reason the **UI test** exists.
  A **test** that reports the unit results and stops has not finished.
  A run that found **zero** tests reports zero — never green — and every source file no test so much as mentions is named, as is every test file named so that neither runner would discover it.
- **The UI test is driven, not read.**
  The live DOM in a real browser, not the markup file, and every **visibility state** the **wireframe pair** records is reached before it is judged.
  A state nobody opened is a guess, and a status code is not an appearance.
- **`test`, `start` and `deploy` change nothing in the app dir.**
  Either of the first two that finds a defect **names it and stops**; fixing it is an **update**, or a **vibe** while that is still open.
  **deploy**'s only write into the **app dir** is its own **lifecycle record** entry.
- **`vibe`, `reverse`, `update` and `doc` do not leave a server of the app running.**
  Writing and verifying are asked for separately, so an iteration is not charged the cost of a review nobody wanted yet.
  Each of the four therefore ends by saying what it has **not** observed, and naming **test** or **start**.
- **A target is named by the registry, never by a path in the prompt.**
  A path in a prompt is unreviewed input that reaches a filesystem — possibly someone else's.
  The **target list** is the reviewed list, and a target that is not in it is a stop saying what to add, not a guess.
  **Naming one is not optional either**: a **deploy** that named none is refused and lists the names, and `all` is how every one of them is asked for.
  Writing to somebody else's machine is not a default.
- **One app dir per run.**
  The **command** applies to exactly one **app dir**.
  A run never works on two, and never falls back to "the only one" when the prompt named none — it asks.
- **Never hardcode an app.**
  No **app name**, **app dir** path, port, title, endpoint or **target** may appear in this file, in the **document templates**, or in this skill's tools.
  The prompt names the **app dir**; the **skill config** names the **targets**.
- **Every command but `test` and `start` appends to the lifecycle record.**
  **test** and **start** change nothing in the **app dir**, so they leave the **phase** as it was and the gate nothing of theirs to read.
  A **command** that changed the **app dir** and did not record itself leaves the next run to guess the **phase**, and the gate is only as good as what it reads.
- **Every output of one app carries the one Run Number** — one Working Dir, one run record and one **MD report** per app, numbered by the first **command** and appended to by every later one.
  The **app dir** itself is **unnumbered**: it is the current app, and numbering it would leave a trail of stale copies where a reader expects one folder.
- **The MD report is created once per app and appended to thereafter.**
  The create rule in the **shared report rules** clears everything after the header when the file already exists; that applies to a *new* run, and a later **command** here is the *same* run.
  So on a later invocation, refresh the header's **Updated** field and **append** the new section — never clear the body, which is the only record of what the earlier **commands** did.
- **A later command of the same run continues it.**
  It keeps the Run Number, writes its own `prompt`, and updates the run record as run-data-rules.md tells for a `run step N` that starts a run again.
  A new run of the same app is got only when the user asks for one, with `--new` on the **session resolver**.
- **`reverse` and `doc` run only on macOS and Linux.**
  Both have the **c4 skill** draw the C4 model, and it runs only on macOS and Linux.
- Run the workflow one step at a time, and show the number of each step.
- **Honor a `run step N` selector**: run Step N, and then stop.
  Do not run a subsequent step.
- Obey [report-md-rules.md]({skillGroups.common}/rules/report-md-rules.md) for the header and the shape of the MD report.
- Obey [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) for the Run Number, the step files, the run record and the Working Dir of a run — every probe, every throwaway copy of the **app dir** and every captured output goes into the Working Dir.
- Obey the **RSDC standard**, [RSDC-Standard.md]({skillGroups.common}/references/RSDC-Standard.md), for what each chapter of a **design pair** holds and may not reach forward into; a disagreement about where something belongs is settled against it.
- **Each file in the Working Dir has one writer step only.**
  The step that makes a data file writes the full file, and only that step changes it.
  A subsequent step that makes a decision writes it into its own step file.
  It does not add, change or remove a key in a file that a different step wrote.
  This rule applies also when the decision of the subsequent step replaces the data in that file.
- If more than one step writes into a data file, the first step erases the data of the other steps when it runs again.
  For example, a repair to the parser or a `run step 1` writes the full file again.
  This erases the results of all the subsequent steps, and no message tells you.
- **The step file of a command that repeats grows by one entry per invocation.**
  `step_1.yaml`, `step_3.yaml`, `step_4.yaml`, `step_5.yaml`, `step_6.yaml` and `step_7.yaml` each carry a list that its own step reads, appends one entry to, and writes back; `step_0.yaml` holds the current invocation only.
- **The data files of this skill are in the Working Dir, and none is written twice.**
  `{K}` is one more than the largest `{K}` already there, so a later **command** of the same run keeps the file of an earlier one, and the step file entry names the file it wrote.
  - `unit-tests-{K}.json` — the result of the **test runner**, in Step 4 one for each **test** and in Step 7 one for each **doc**.
  - `deploy-{target}-{K}.json` — the manifest of the **deploy tool** in Step 6, one for each **target** of each **deploy**.
  - `code-diff-{K}.txt` — the git diff the **code hasher** writes in Step 7, one for each **doc** of an **app dir** in git.
  - `doc-{K}/c4-export/` — the exports of the C4 model of the **RSDC Checker** in Step 7, one for each **doc**.
- **The lifecycle record and the prompt log stay in the app dir, by design.**
  They are the app's own record across runs, not data of a run, so the rule of run-data-rules.md that keeps run data away from its source does not apply to them.
- **Before the skill ends, display the server origin, app dir, MD report and run record** — show only those four, and render each as a clickable Markdown link.
  The **server origin** is an `http://` URL and links as itself, and is shown only by the **commands** that started a server — **test**, **start**, and a **deploy** that could start the app on its **target**, which shows the **target origin** beside it; **vibe**, **reverse**, **update** and **doc** omit it, having left no app server running.
  The MD report lives in the vault, outside this workspace, so link it with an `obsidian://open?vault={vaultName}&file=<vault-relative-path>` URI (e.g. `[imp-app-InvCov-{yymmdd}.{N}.md](obsidian://open?vault={vaultName}&file=imp-app/imp-app-InvCov-{yymmdd}.{N}.md)`); the **app dir** and the run record keep a workspace-relative, forward-slash target (e.g. `[{yymmdd}.{N}.yaml](database/skill-runs/imp-app/{yymmdd}.{N}.yaml)`).
  - Do this for each run, and also for a run of only one step.
    If the MD report file is not there, for example after a `run step 0`, show only the paths of the **app dir** and of the run record.
    If the run stops before the **session resolver** writes the run record, show no path, and tell the user where it stopped.

# Prompt Examples

## Prompt 1

```
/imp-app
artifacts/InvCov
vibe
Read InvDatabase/data and show each stock's coverage as one row.
Start it with node server.js. Do the real work in Python.
```

## Prompt 2

```
/imp-app
artifacts/InvCov
reverse
```

## Prompt 3

```
/imp-app
artifacts/InvCov
update
Add a 缺漏天數 column, and sort the table by it descending.
```

## Prompt 4

```
/imp-app
artifacts/InvCov
test
```

## Prompt 5

```
/imp-app
artifacts/InvCov
start
```

## Prompt 6

```
/imp-app
artifacts/InvCov
deploy
nuc-win
```

## Prompt 7

```
/imp-app
artifacts/InvCov
start
run step 0
```

## Prompt 8

```
/imp-app
artifacts/InvCov
doc
```

## Prompt 9

```
/imp-app
artifacts/InvCov
doc
Say in the Requirements why a day with no data counts as missing.
```

# Workflow

**The command routes the run.**
Step 0 runs always and is where the gate is enforced.
Step 1 runs for **vibe** only, Step 2 for **reverse**, Step 3 for **update**, Step 4 for **test**, Step 5 for **start**, Step 6 for **deploy**, Step 7 for **doc**.

**No command both changes the app and judges it.**
**vibe**, **reverse**, **update** and **doc** end with files on disk and leave no app server running; **test** and **start** write nothing into the **app dir**, and **deploy** writes nothing there but its **lifecycle record** entry.
That split is what lets an iteration cost only what it changed, and it is also what stops a run from implying it checked something it never looked at.
The price is that a **vibe** or an **update** can finish with the app never having been served afterwards — stated, not hidden, and the reason the user tries each **update** with **start** before **doc** writes it down.

## Step 0 - Warmup

- Find `{python}`, the Python of the `.venv` at the root of the workspace.
  It is `.venv/bin/python` on macOS and Linux, and `.venv\Scripts\python.exe` on Windows.
  Run each script of the steps that follow with `{python}`: this skill's tools need `PyYAML` to read a config.
  Each command runs in a new shell, and a new shell does not use the `.venv` that a different command started.
  If the workspace has no `.venv`, stop.
  Tell the user to make it, as step 3 of forge-setup.md in the `common` skill group tells.
  **Node** must be on `PATH` and so must **Python**; check that `node --version` answers, and that `python3 --version` or `python --version` does, and record them.
  There is nothing to `npm install`.

- Read [config.yaml](config.yaml), the configuration file at the root of the workspace, and find these values:
  - **`wikiDir`**: the root of the MD reports.
    The report of this skill goes into `{wikiDir}\imp-app\`.
  - **`vaultName`**: the last part of the path of `wikiDir`, for example `InvLlmWiki`.
    It is the name of the Obsidian vault, and the `obsidian://` link uses it.
  - **`skillGroups`**: the map from the name of a group to the root of its skills.
    The directory of this skill is `{skillGroups.common}\skills\imp-app\`, and the **shared report rules** are in `{skillGroups.common}\rules\`.
  - Replace each `{python}`, `{wikiDir}`, `{vaultName}`, `{skillGroups.common}` and `{skillGroups.external}` in this `SKILL.md` with the value that you found.
    Do this also in the commands and in each link target.
  - If `config.yaml` is missing, or if a necessary key is not in it, stop, and tell the user to supply it.
  - Only a **test** and a **reverse** need `skillGroups.external`: when it is not there or is empty, the other **commands** go on.

- This skill calls no API and needs no credential of its own.
  A **target** may need one to be reachable at all; that belongs to whatever already mounts it and to the **target list**, and never to a command line.

- Before you run the workflow, make sure that the scripts and files that follow are there.
  - `{skillGroups.common}\skills\imp-app\scripts\resolve_session.py`
  - `{skillGroups.common}\skills\imp-app\scripts\run_tests.py`
  - `{skillGroups.common}\skills\imp-app\scripts\deploy_app.py`
  - `{skillGroups.common}\skills\imp-app\scripts\code_hashes.py`
  - `{skillGroups.common}\scripts\check_rsdc.py`
  - `{skillGroups.common}\skills\c4\SKILL.md`
  - `{skillGroups.common}\skills\gen-rsdc-app\SKILL.md`
  - `{skillGroups.common}\skills\gen-rsdc-app\assets\RSDC-App-tmp.md`
  - `{skillGroups.common}\skills\imp-app\assets\Wireframe-tmp.md`
  - `{skillGroups.common}\skills\imp-app\assets\config.yaml`
  - `{skillGroups.common}\references\RSDC-Standard.md`
  - `{skillGroups.common}\references\tw-keep-english.md`

- The prompt agrees with one of the examples in **Prompt Examples**.
  Parse it **positionally**, so a requirement line is never mistaken for an argument:
  - **app dir** — the second line, a directory path.
    If none is given, ask; never pick one.
  - **command** — the third line: `vibe`, `reverse`, `update`, `doc`, `test`, `start` or `deploy`.
    Any other word, or none, is a stop that lists the seven in **lifecycle** order.
  - **target** — for **deploy** only, the fourth line: the `name` of a **target list** entry, or `all` for every one of them.
    If the line is missing, ask and list the names that exist — naming is not optional, so never pick one.
  - **requirements** — for **vibe**, **update** and **doc**, every remaining prose line, kept **verbatim** in the user's own words: each is one thing being asked for, and each becomes a **prompt log** entry that a paraphrase would lose.
    For **doc** they are optional, and each is a change to the documents that no code change carries.
    For **test**, a remaining prose line is instead a **review focus**: something to look at first.
    **reverse**, **start** and **deploy** take none, and prose on one of them is a stop asking which **command** was meant.
  - **referenced notes** — a requirement may name a wiki note (e.g. `note-260824-Mo`).
    Resolve it under `{wikiDir}\write-note\` and read it before doing anything else; it usually carries the requirements the prose only gestures at.
  - an optional trailing **`run step N`** selector.

- For a **test**, or a **reverse** on macOS or Linux, when `skillGroups.external` is not there or is empty, stop, and ask the user to set it in `config.shared.yaml`, or in `config.local.yaml` for this computer only, to install the program with `npm install -g @playwright/cli@latest`, to copy the skill, the `skills/playwright-cli/` of that package, into the `skills\` of that root, and then to run `gen_config.py`; `npm root -g` gives the directory of the global packages.

- For a **test**, or a **reverse** on macOS or Linux, check that the **playwright-cli** skill is there and that the `playwright-cli` program answers, as its "Installation" section tells.
  If one is missing, stop, and tell the user to install the program with `npm install -g @playwright/cli@latest`, to copy the skill, the `skills/playwright-cli/` of that package, into `{skillGroups.external}\skills\`, and then to run `gen_config.py`, which adds it to the table of skills in `AGENTS.md`; `npm root -g` gives the directory of the global packages.

- Derive the **app name** from the **app dir** and display it with the **design pair** filenames it implies before using any of them; the **session resolver** below gives the Working Dir and the **MD report**.
  Let the user override it.

- **Read the lifecycle record and enforce the gate.**
  This is the check the whole **lifecycle** rests on:
  - Read the **lifecycle record** if it is there, and take the **phase** and the `history` from it.
  - A **app dir** that holds code but carries **no** record is **adopted**: write the record, open its `history` with an `adopted` entry naming what was found, and set the **phase** from what is on disk: `reverse` if **app documents** are already there, `vibe` if not.
    Say plainly that this skill did not write what is there, so nothing about the **fixed shape** is assumed of it.
  - A **app dir** that does not exist, or is empty, is a **vibe** and nothing else.
    Any other **command** against it is a stop saying there is no app yet.
  - **vibe**: refused when the **phase** is not `vibe` — after a `reverse`, or for an **adopted** app dir that already had **app documents** — say that this app is documented now and that **update** is how it changes.
  - **reverse**: needs code.
    Refused if `update` or `doc` appears anywhere in `history` — say that the documents carry decisions the source cannot show and that re-deriving them would delete exactly those.
  - **update**: needs code **and** **app documents**; if the documents are absent, say to run **reverse** first.
  - **doc**: needs code **and** **app documents**, as **update** does.
    With no **code hashes** in the **lifecycle record** there is no **cycle** to write: a **doc** that carries **requirements** writes only those, and one that carries none is a stop saying that the first **update** records the hashes.
  - **reverse** and **doc** on Windows: a stop saying that the **c4 skill** draws the C4 model only on macOS and Linux.
  - **test**, **start**, **deploy**: need code.
    Any **phase** that has it is fine.
    None of the three is ever refused for what the **lifecycle** has done — they change nothing, so there is nothing for the gate to protect.

- **Compare the code with the code hashes**, whatever the **command**, for an **app dir** whose **lifecycle record** carries them: every **command** says when the documents lag the code.
  - Example: `{python} {skillGroups.common}/skills/imp-app/scripts/code_hashes.py --app-dir artifacts/InvCov --compare`
  - It prints the **code files** changed, added and removed since the **code hashes** were recorded, and whether the documents lag the code.
  - **For an `update` of an app that has no code hashes**, run it with `--record` instead, before anything changes: that opens the app's first **cycle**, and **doc** later finds what changed against it.

- **For a first `vibe` only**, check the ownership of the **app dir**: search the skills roots of `skillGroups` for another skill whose config claims the same directory.
  If one does, stop, report both claimants, and ask which owns it — two skills writing one directory is how a change disappears without a diff.

- Read the **app config** if the **app dir** has one, for the port and whatever else the app resolves from it.
  Check whether that port is already taken: a live answer usually means an earlier run's server is still up, which is fine — say so, and either reuse it or stop it rather than starting a second one that cannot bind.

- **For `deploy` only**, resolve the **target** through the **target list** of the **skill config** into its destination `appDir` and its own **app config** values; `all` resolves to every entry, in the order the file lists them.
  A name the registry does not carry is a stop listing the names it does.

- Resolve the app's run by running the **session resolver**, which owns this deterministically so two invocations of one app cannot land in different directories.
  - Example: `{python} {skillGroups.common}/skills/imp-app/scripts/resolve_session.py --app InvCov --command vibe`
  - It reopens a run of this app — the one the user names, passed as `--run {yymmdd}.{N}`, or else the **newest** one whose `step_0.yaml` carries this **app name** — and gets a new Run Number only when there is none, or when `--new` asks for one: the first **command** against a **app dir** opens the run and every later one joins it, whichever **command** that was.
  - A new Run Number is got as run-data-rules.md tells, and the resolver writes the run record at once, with `skill` and `run`, so a different run cannot take the same number.
  - It finds the root of the workspace this run is in: the directory `--workspace` names, or else the nearest directory, from the current directory up, whose `config.yaml` has `skillGroups`.
    It never finds the root from the location of its own file, because a workspace can read this skill in place from a different workspace.
    `--dry-run` prints what it would resolve and writes nothing.
  - It prints one JSON object carrying `workspace`, `app`, `run`, `checkpointDir`, `runRecord`, `mdReport`, `opened` (`created` or `reopened`) and `runs`.
    If `workspace` is not the workspace root whose `config.yaml` was read above, stop and say which root it found.
    Use those paths verbatim for the rest of the run.

- Save the canonical skill invocation, and write it as the `prompt` of the run record.

- Save `step_0.yaml`, with the resolved `wikiDir`, `vaultName` and `skillGroups`, the **app dir** (as `appDir`), the **app name** (as `app`, the field the **session resolver** finds the runs of this app by), the **command**, the **target** and what it resolved to, the **phase** and `history` read from the **lifecycle record**, whether the app dir was **adopted**, the gate verdict, the code comparison and whether the documents lag the code (`codeComparison`, `documentsLag`), the port and whether it was in use, the **requirements** verbatim, the **review focus** of a **test**, the **referenced notes**, the Node and Python versions, the Run Number and whether the run was created or reopened, the output paths, and the step selector.
  Add this step to the run record.
  - **`step_0.yaml` holds this invocation only** and is overwritten by the next one.
    The run-by-run history is the **lifecycle record**'s and the **prompt log**'s, which is why both live in the **app dir** and not here.

- Display the **app dir**, the **command**, the **phase**, what the gate decided, and whether the **app documents** lag the code.
  Creating the MD report file is optional in this step.

## Step 1 - Vibe-code the App

- **Runs for the `vibe` command only.**
  For any other **command**, skip to the step that command routes to.

- Read the **app dir**, the **requirements**, the **phase** and whether the app dir was **adopted** back from `step_0.yaml`.

- **On the first round against an empty app dir**, say back in one paragraph what the app is for, what it replaces, and what the user will click.
  Get that agreed **before** writing code: everything after it is built on it.
  On a later round, read the **prompt log** back from `{appDir}\docs\Prompts.md` first, so this round starts from what the app already is.

- **Write the app to the fixed shape**, and honour the production-code rules in **MUST FOLLOW** from the first cut rather than as a later cleanup.
  An **adopted** app dir is brought to the **fixed shape** one round at a time as the requirements touch each part, and what is not yet in that shape is named rather than assumed.

- For each requirement, in order:
  1. **Locate.**
     Name the files the change touches and say why those and not others.
     A change that touches the server *and* the **python kernel** usually means the boundary between them is in the wrong place.
  2. **Change.**
     Make the edit, keeping the **fixed shape** intact.
  3. **Test.**
     Write or extend the **unit test** that would have caught this change's absence, in this same round.
  4. **Prove.**
     Start the app, exercise the changed path, read what came back, and quote it.
     **Prove the second entry point too** — require `app.js`, call `createApp()`, and answer one request through the handler it returns with no port bound.
     A **mountable handler** that has never been called is a claim.
     When the proof is done, stop that server.
  5. **Record.**
     Append one **prompt log** entry that names **vibe**: the requirement verbatim, the files touched, the test written, the proof, and anything the change revealed that was not asked about.

- **Append to the round list; never overwrite it.**
  `step_1.yaml` holds a `rounds` list that grows by one entry per invocation.
  Read it, append, write it back — a round that replaces the list erases the earlier rounds of this run from its step file.

- **Append the round to `{appDir}\docs\Prompts.md`** as well, after the rounds already there, and never write the whole file again from `step_1.yaml`: a new run got with `--new` starts an empty `step_1.yaml`, and Prompts.md is the only file that keeps the rounds of the earlier runs.
  It is the only part of `docs\` that exists before **reverse**, and it is why the app is shaped as it is.

- **Append to the lifecycle record**: a `vibe` entry with its timestamp, and **phase** `vibe`.

- **Say what comes next, and what has not happened.**
  There are no **app documents** yet and that is deliberate.
  More **vibe** rounds, or **reverse** when the app is right; **test** or **start** to look at it, which this **command** did not leave running.

- Save `step_1.yaml`, with: `appDir`, `entry`, `serverPort`, `fixedShapeFiles`, `pythonKernel`, `pageFiles`, `appConfigKeys`, `unitTests`, `rounds` (append one entry carrying `n`, `requirement`, `filesTouched`, `test`, `proof`, `notes`), `roundCount`, and `openIssues`.

- Add this step to the run record, and write `result: completed`, because it is the last step of this **command**.

- Save the MD report file.
  Append to (or create) a **Vibe** section:
  - **Summary line**: what the app is for, the one command that starts it, and how many rounds it has had.
  - **Rounds table**, one row per round, with columns:
    - **#**: the round number.
    - **Asked**: the requirement, condensed to one line — escape any `\|` so a quoted path does not split the row.
    - **Changed**: the files touched.
    - **Unit test**: the unit test written or extended, or `none` with why.
    - **Proof**: what was run and what came back, quoted rather than characterized.
  - **Open**: what the requirements asked for that the app does not yet do.

## Step 2 - Reverse-engineer the Documents

- **Runs for the `reverse` command only.**
  For any other **command**, skip to the step that command routes to.

- Read the **app dir** and the **app name** back from `step_0.yaml`, and the **prompt log** from `{appDir}\docs\Prompts.md`.
  When `{appDir}\docs\Prompts.md` is not there — an **adopted** app dir that has had no **vibe** round — there is no **prompt log**; say so — the design is then derived from the source alone.

- **Write the design pair with gen-rsdc-app.**
  Run it on the **app dir**, naming the **app name**, `{appDir}\docs` as where the pair goes, and the **prompt log** — or `none` when there is none:

  ```
  /gen-rsdc-app
  {appDir}
  {app name}
  {appDir}/docs
  {appDir}/docs/Prompts.md
  ```

  - If it stops before writing anything, this **command** stops too: say so, and show what it reported.
  - The gate lets it replace a **design pair** already in `{appDir}\docs\` whole only until the first **update** or **doc**.
  - Read the **gen-rsdc-app handoff file** as [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) tells.
    From the handoff file, read back what **gen-rsdc-app** hands back — the **components**, the findings, the defects, the **verification obligations**, what its check of the English half found, what the `chinese` skill reported of the twin, and the URL and the PID of the Structurizr local it left running — for the step file and the report below.
  - Pass to the user each question that **gen-rsdc-app** and the skills it runs ask; this **command** goes on whether or not the user agrees to commit the **design pair**.

- **Scan the running page into the wireframe pair** — `{appDir}\docs\Wireframe.md` and `Wireframe-tw.md`, both in the same run, to the shape `Wireframe-tmp.md` carries:
  - Start the app, open its page in a browser with the **playwright-cli** skill, and write both halves as `Wireframe-tmp.md` tells.
  - Run **playwright-cli** from the Working Dir, so the snapshots it saves in `.playwright-cli\` stay with the run, and save there with `--filename` each snapshot that a verdict rests on.
  - When the scan is done, stop that server.

- **Append to the lifecycle record**: a `reverse` entry with its timestamp, and **phase** `reverse`.
  If this is the first one, say plainly that **vibe** is now closed for this **app dir** and **update** is how it changes from here.

- **Say what comes next, and what has not happened.**
  This **command** wrote documents and changed no code, and it left no app server running.
  It left only the Structurizr local that **gen-rsdc-app** had the **c4 skill** open on the C4 model: show its URL and the PID of its server from the handoff file, and that `kill <pid>` stops it.
  The next **command** is **test**, or **update** to start the first **cycle**.

- Save `step_2.yaml`, with: `components`, `designPair`, `wireframePair`, `sectionsWritten`, `wireframeScan` (how the page was reached and which **visibility states** were opened), `findings` (each disagreement between source and **prompt log**), `defects`, `verificationObligations`, `structurizr` (the URL and the PID of the Structurizr local left running), and the **lifecycle record** appended.

- Add this step to the run record, and write `result: completed`, because it is the last step of this **command**.

- Save the MD report file.
  Add a **Reverse** section at the end of the file, and show it:
  - **Summary line**: the four documents written, how many **components** they name, how many findings and defects came out of the scan, that no code changed, and the URL and the PID of the Structurizr local left running.
  - **Documents line**: the **design pair** and the **wireframe pair** as four links, with the section counts the two halves of each pair were matched on.
  - **Components table** with columns:
    - **Component**: its name in the design pair.
    - **File**: where its source lives in the **app dir**.
    - **Obligations**: the claims of the **verification obligations** that name it, each one not yet proven marked *not verified*.
  - **Findings table** with columns:
    - **Asked for**: the **prompt log** entry, or `—` when there is no **prompt log**.
    - **What the code does**
    - **Recorded as**: the section that now carries it.

## Step 3 - Update the Code

- **Runs for the `update` command only.**
  For any other **command**, skip to the step that command routes to.

- Read the **app dir**, the **requirements** and the code comparison back from `step_0.yaml`, and read the **app documents** before changing anything: they say what the app is now and where its code is.
  On a later round of the same **cycle**, read first the entries of its earlier **update** rounds in the **prompt log** in `{appDir}\docs\Prompts.md`, so this round starts from what they did, which can span runs.

- **For each requirement, decide first where it will land in the app documents, and write nothing there.**
  Name the sections of the **design pair** and of the **wireframe pair** it will change, routed by the **repaint test**.
  A change that fits nowhere in the documents is a change that does not belong in the code either: say so and ask, rather than writing it into the code alone.
  Deciding this now is what keeps a **cycle** from building code that **doc** has nowhere to put.

- **Then change the code**, editing the **app dir**'s own files and keeping the **fixed shape** intact.
  A new **value** goes into the **app config**; a new **behaviour** goes into the **python kernel**.
  Change no **app document**: **doc** writes them once the user has found the change right.

- **Write or extend the unit test that would have caught the change's absence**, in this same round.

- **Re-prove what the change could have broken**, on a spare port against a throwaway copy of the **app dir** at `{app}-copy-{K}\` in the Working Dir, `{K}` one more than the largest one already there — never the real port and never the **app dir** itself.
  Re-run the **verification obligations** that name a **component** this change touched, and the **unit tests** for the files it changed.
  Make the copy fresh from the **app dir** for each **update**: a copy that an earlier **update** of this run left there stays, as the proof of that round.
  When the probes are done, stop that server; the copy stays in the Working Dir.

- **Append to the lifecycle record**: an `update` entry with its timestamp, and **phase** `update`.
  If this is the first one, say plainly that **reverse** is now closed for this **app dir**.

- **Append the round to the prompt log**, in `step_3.yaml` and in `{appDir}\docs\Prompts.md`, where its entry names **update** and carries the requirement, its `landing`, the files changed, the test, and the probes with their results.
  The entry in Prompts.md carries the `landing` because **doc** starts from it, and a **cycle** can span runs that only Prompts.md spans.
  When this round undoes what an earlier round of the **cycle** did, say what it undid and why the user rejected it, in the user's own words where the requirement gives them.

- **Say what comes next, and be exact about what the probes above did and did not prove.**
  They ran against a throwaway copy, so they prove the change did not break what they cover — not that the **app dir** serves, and not that the change is what the user meant.
  The **app documents** now lag the code.
  The next **command** is **start**, for the user to try the change; another **update** if it is not what was meant; and **doc** once it is.

- Save `step_3.yaml`, with: `updates` (append one entry carrying `n`, `requirement`, `landing`, `filesChanged`, `test`, `probes`, `results`, `undoes`), `updateCount`, and the **lifecycle record** appended.

- Add this step to the run record, and write `result: completed`, because it is the last step of this **command**.

- Save the MD report file.
  Append to (or create) an **Update** section:
  - **Summary line**: how many requirements this round carried, whether this run was the one that closed **reverse**, that the **app dir** itself has not been served, and that the **app documents** lag the code until **doc**.
  - **Changes table** with columns:
    - **Asked**: the user's own words.
    - **Lands in**: the sections of the pairs that **doc** will write it into.
    - **Code**: the **code files** it changed.
    - **Unit test**: the unit test written or extended.
    - **Proved by**: the probe re-run for it, or why none was needed.
    - **Undoes**: what an earlier round of the **cycle** did that this round replaces, or `—`.

## Step 4 - Test the App

- **Runs for the `test` command only.**
  No other **command** judges the app.

- Read the **app dir**, the port, any **review focus** and the Node and Python versions back from `step_0.yaml`.

- **This step has two halves and they run in that order: first what is checked, then what is judged.**
  The first is scripted and deterministic; the second is neither, and cannot be made so.
  **The checked half passing is not this step passing** — every **unit test** passes on a page nobody would want to use, which is the whole reason the second half exists.

### The checked half

- **Run the test runner**, which owns discovery and execution so that a test cannot be silently skipped.
  - Example: `{python} {skillGroups.common}/skills/imp-app/scripts/run_tests.py --app-dir artifacts/InvCov --out "checkpoints/imp-app/{yymmdd}.{N}"`
  - It discovers the **unit tests** under `{appDir}\tests\`, runs the `unittest` ones against the **python kernel** and the `node:test` ones against the server, and prints one JSON result carrying each test's outcome, the counts, every source file no test so much as mentions, and every test file named so that neither runner would have discovered it.
  - It saves that result as `unit-tests-{K}.json` in the Working Dir, with `{K}` one more than the largest one already there, so the result of an earlier **test** of the run stays.
    A relative `--app-dir` or `--out` is resolved against the workspace root, not the current directory.
    It finds that root as the **session resolver** does, and takes the same `--workspace`.
  - **It exits non-zero when a test failed or when nothing ran.**
    That is the app's verdict, not a fault in the tool: read the result and carry on with this step rather than re-running it.
  - **A file no test mentions is a fact about the tests, not a coverage claim.**
    Whether a file that *is* mentioned is actually exercised is judgement, and the runner deliberately does not assert it — map each result onto a **component** yourself: find the **verification obligation** whose Proven by or Performed by names the test, and take the component that row names.
- **Zero tests is zero, never green.**
  A source file the runner found no test mentioning is named in the report as untested, and a run that found no test at all is a stop saying which tests to write — not a pass.
- **Read every failure, and quote what it said.**
  A failure is a finding about the app, not about the runner, and it is named here rather than fixed: fixing it is an **update**, or a **vibe** while that is still open.

### The judged half

- **Start the server as a background process** and leave it running — it is a server, not a one-shot script, and this half begins when it answers, not when the command returns.
  - Example: `node {appDir}/server.js`
  - Use an absolute path.
    The app resolves every path against its own directory, so the **app dir** is the only place it runs.
  - If the port was already in use, stop that server first rather than starting a second one that cannot bind.
- **Confirm the server answers before going on.**
  Ask `{server origin}/healthz` and record what it said it resolved.
- **Drive the page in a real browser, as a user would** — the **playwright-cli** skill is how.
  A **UI test** that only fetched HTML is recorded as **not having been run**: a status code is not an appearance, and a stylesheet that was fetched is not a stylesheet that reads well.
  - Run **playwright-cli** from the Working Dir, so the snapshots it saves in `.playwright-cli\` stay with the run, and save there with `--filename` each snapshot that a verdict rests on.
  - Look first at whatever the **review focus** asked to be looked at, then at the page as a whole.
  - Exercise every interaction the **wireframe pair** records a **visibility state** for, and reach each state before judging it.
  - Confirm by looking, not by trusting a count: the values shown are the ones the **python kernel** returned, every address the page loads is on the **server origin**, and nothing is fetched from outside it.
- **Ask a probe what it would prove before trusting what it reported.**
  A check that cannot fail, or that a browser quietly satisfied on the app's behalf, reads exactly like a check that passed — a redirect followed automatically, a header read in the wrong case, an empty table that renders identically to a filtered one.
- **Reconcile the page against the wireframe pair**, element by element — it is a prescriptive inventory, so every row it marks required must be on the page:
  - A page missing something the wireframe requires is a defect.
    Name it; do not fix it here.
  - A page carrying something the wireframe does not list is also a defect: either the element should go, or the wireframe should have said so.
    Name which end should change, and leave it.
  - **Report it and stop — this command cannot record it.**
    The wireframe is an **app document**, and after **reverse** only **doc** writes those.
    So a defect found here is written down one **command** later — by an **update** that fixes the page and the **doc** that closes its **cycle**, or by a **doc** alone when the wireframe is what was wrong — and the report must carry enough for that to be done without re-observing anything.
- Do not repair the app, restart another server, or edit anything in the **app dir**.

- Save `step_4.yaml`, with: `tests` (append one entry per invocation carrying the `unit-tests-{K}.json` the **test runner** wrote, the **server origin**, the port and host bound, the process id, the Node and Python versions, the `/healthz` response, the unit-test counts and each failure, the browser the page was driven in, every **visibility state** reached, the wireframe reconciliation, the defects found, the overall verdict and the recommended next **command**) and `testCount`.

- Add this step to the run record, and write `result: completed`, because it is the last step of this **command**.

- Save the MD report file.
  Append to (or create) a **Test** section:
  - **Summary line**: how many **unit tests** passed and failed, how many **components** have none, what the **UI test** was driven in, how many defects came out, and which **command** comes next.
  - **Unit tests table** with columns:
    - **Test**: the test's name as the runner reported it.
    - **Component**: which **component** it covers, read from the **verification obligation** whose Proven by or Performed by names the test — the runner does not decide this.
    - **Result**: pass, fail with what it said, `skip` with why, or `no test mentions this file` for a source file nothing named.
  - **UI test table** with columns:
    - **Interaction**: what was done to the page.
    - **Expected**: what the **wireframe pair** or the **design pair** says should follow.
    - **Observed**: what the page actually showed, quoted rather than characterized.
    - **Verdict**
  - **Defects**: each one, where it was seen, whether an **update** must fix the page, and which document the **doc** after it must change.
  - **Notes**: anything seen rather than inferred, and anything the **app documents** already accept as a cost rather than a defect, named as such so a later reader does not reopen it.

## Step 5 - Start the App

- **Runs for the `start` command only.**

- Read the **app dir**, the port, whether the **app documents** lag the code, and the Node and Python versions back from `step_0.yaml`.

- **Start the server as a background process** and leave it running.
  - Example: `node {appDir}/server.js`
  - Use an absolute path, for the reason the app resolves its own paths that way.
  - If the port was already in use, say so and either reuse that server or stop it — never start a second one that cannot bind.

- **Ask `{server origin}/healthz`, report the server origin, and stop.**
  This **command** does not open the page, does not compare it to anything, and reaches no verdict.
  If `/healthz` does not answer, say what it said or that it said nothing, and stop there — diagnosing it is a **test**.

- **If the app documents lag the code, say so in one line**: the app being started is ahead of its documents until **doc**.
  Nothing more — whether the change is right is the user's to judge by trying it.

- Save `step_5.yaml`, with: `starts` (append one entry carrying the **server origin**, the port and host bound, the process id, the Node and Python versions and the `/healthz` response) and `startCount`.

- Add this step to the run record, and write `result: completed`, because it is the last step of this **command**.

- Save the MD report file.
  Append to (or create) a **Start** section: **one summary line and nothing else** — the **server origin** and what `/healthz` reported.
  No tables and no verdict, because this **command** looked at nothing.

## Step 6 - Deploy the App to a Target

- **Runs for the `deploy` command only.**

- Read the **app dir**, the **target** and what it resolved to, and whether the **app documents** lag the code, back from `step_0.yaml`.

- **If the phase is `vibe`, say so before delivering**: what is going out has no **app documents**, so nobody on the other end can check it against anything.
  **If the app documents lag the code, say that too**: what is going out is ahead of its documents until **doc**.
  Each is a warning and not a refusal — whether to ship it is the user's call, not this skill's.

- **Prove the app runs here before sending it there.**
  Start it, ask `{server origin}/healthz`, and stop it.
  Shipping an app that does not start locally sends the same failure somewhere with less to debug it.

- **Run the deploy tool**, which owns the copying so that the same files reach every **target** the same way.
  - Example: `{python} {skillGroups.common}/skills/imp-app/scripts/deploy_app.py --app-dir artifacts/InvCov --target ftp-server --out "checkpoints/imp-app/{yymmdd}.{N}"` — `--target` repeats, and `--all` is every registered one.
  - It resolves each **target** through the **target list**, copies the code to that entry's `appDir`, writes that destination's own **app config** from that target's values over the **app dir**'s, and prints one JSON manifest of what it wrote, what was already current and what it left alone.
    It saves one `deploy-{target}-{K}.json` per target in the Working Dir, with `{K}` one more than the largest one of that target already there, so the manifest of an earlier **deploy** stays.
    A relative `--app-dir` or `--out` is resolved against the workspace root, not the current directory.
    It finds that root as the **session resolver** does, and takes the same `--workspace`.
  - **It sends the code, and only the code**: `server.js`, `app.js`, `start.cmd`, `README.txt`, `public\` and `scripts\`, plus the **app config** it writes.
    The **app dir**'s `docs\`, `tests\` and **lifecycle record** stay in the **app dir** — that is the app's history and its source of record, so a fault found on a **target** is reproduced in the **app dir** rather than there, which is the right place for it since that is where a fix would be written anyway.
    A **target**'s own `data\`, `logs\` and `temp\` are **that machine's** — what it downloaded, what its own runs printed — and overwriting them would take away work it did for itself.
  - **A file is current at the target when its size and its modification time both equal the app dir's**, and it is copied when either differs.
    The two are comparable only because the copy carries the source's time over, so both values come from **this** machine's clock and the two machines' clocks never enter into it — which is what a plain "the target's copy is older" test gets wrong.
    Testing equality rather than "newer" is also what still catches a source rewritten to the same length, and what still replaces a hand edit made at the **target** rather than mistaking it for something newer than the **app dir**.
    `--force` copies every file regardless of the comparison.
  - **One unreachable target does not stop the others.**
    Each is reported on its own, and the exit code says whether any failed — a share that is not mounted today is not grounds to abandon the machines that are.
  - **It never writes into the app dir** and never takes a destination path from the prompt.
  - **No secret on a command line.**
    A destination that needs a credential is reached by something that already holds it — a mounted share, a key the **target list** names — never by a password in an argument, which every other process on this machine can read.
  - **`--dry-run` plans and manifests the delivery without writing anything**, which is how a new **target** entry is checked before it is trusted.

- **Then confirm what arrived.**
  If the app can be started on the **target** from here, start it, ask `{target origin}/healthz`, and report both origins.
  If it cannot, say plainly that the delivery was verified by **the manifest and the file comparison only** and that **nothing was observed running** there — a copied file is not a running app.
  Where anything was written, say that the server at that **target** has to be restarted, since Node does not reload `server.js`.

- **Append to the lifecycle record**: a `deploy` entry with its timestamp and the **target** it went to.
  The **phase** does not change: a **deploy** changes nothing about what the app is.

- Save `step_6.yaml`, with: `deploys` (append one entry per **target** carrying its `name` and destination `appDir`, the `deploy-{target}-{K}.json` the **deploy tool** wrote, whether it was reachable, the **target origin**, the files written with sizes, the files already current, what was left alone there, the **app config** values written for that destination and which of the **app dir**'s they replaced, the local proof, and how the arrival was confirmed), `deployCount`, `phaseAtDeploy`, and the **lifecycle record** appended.

- Add this step to the run record, and write `result: completed`, because it is the last step of this **command**.

- Save the MD report file.
  Append to (or create) a **Deploy** section:
  - **Summary line**: each **target**, where the app now sits on it, how many files were written and how many were already current, whether it was observed running there, and the **phase** it was deployed from — including the warning, when that phase was `vibe`.
  - **Files table** with columns:
    - **File**: the path relative to the destination `appDir`.
    - **Size**
    - **State**: written, already current, or failed with what it said.
  - **Verification table** with columns:
    - **Check**: what was asked — the local start, the manifest, the size-and-time comparison, the remote `/healthz`.
    - **Result**: what came back, quoted rather than characterized, or `not run` with why.
  - **Notes**: what differs between the **app dir**'s **app config** and the one written for each **target**, what was left alone on that machine, and anything the destination needs that this **command** did not put there.

## Step 7 - Write the Documents

- **Runs for the `doc` command only.**
  For any other **command**, skip to the step that command routes to.

- Read the **app dir**, the **app name**, the **requirements** and the code comparison back from `step_0.yaml`.
  Read the **app documents**, and the entries of the **update** rounds of this **cycle** in the **prompt log** in `{appDir}\docs\Prompts.md`, which can span runs.

- **Find what changed since the documents last caught up.**
  Run the **code hasher** with `--compare` and `--diff`:
  - Example: `{python} {skillGroups.common}/skills/imp-app/scripts/code_hashes.py --app-dir artifacts/InvCov --compare --diff --out "checkpoints/imp-app/{yymmdd}.{N}"`
  - It lists each **code file** changed, added or removed since the **code hashes** were recorded.
    When the **app dir** is in a git work tree, it also writes `code-diff-{K}.txt` into the Working Dir: the git diff of those files since the commit recorded with the hashes.
    It lists apart each file that git does not track, because git cannot diff it; read that file whole.
  - With no **code hashes** yet, there is nothing to compare: write the **requirements** of this **doc** only.
  - A file that changed and that no **update** round of the **cycle** names is a hand edit made outside this skill: name it, and ask the user what it was for before writing it into a document.
  - When no **code file** changed and the prompt gives no **requirement**, say that the documents already describe the code, write `result: stopped` in the run record, and stop.

- **When a code file changed, run the unit tests before writing anything**, with the **test runner**:
  - Example: `{python} {skillGroups.common}/skills/imp-app/scripts/run_tests.py --app-dir artifacts/InvCov --out "checkpoints/imp-app/{yymmdd}.{N}"`
  - A failing test means the **cycle** is not finished: quote what it said, write `result: stopped` in the run record, and stop — fixing it is an **update**.

- **Write each change where it lands**, in both halves of each pair, under the same numbering:
  - Route each statement by the **repaint test**, starting from the landing the **update** rounds named.
  - **Write first what the change is for and what it costs**: the requirement; what the app can no longer do, when the change removed something, and why that was worth it; and each alternative a round tried and the user rejected, from the **prompt log**.
    Then write the specification and the design.
    A sentence that only says what a function does is a transcript of the code, and tells the next reader nothing the code does not.
  - **Neither document may name the other.**
    Each states its own scope; a rule needing a reason from the other is given that reason in full, in its own words.
    A section number in the other file is a link that rots without anyone noticing.
  - Write each **requirement** of this **doc**, a change to the documents that no code change carries, the same way.

- **Add or amend the verification obligations** that name a **component** the changes touched, for anything new the change gives that component to be proved by: the observation comes from the probes of the **update** rounds and from the unit tests just run.

- **Check that the code and the documents agree, both ways**: every **code file** the **code hasher** listed is covered by a sentence of the documents, and every sentence written in this run has the code that does it.
  Close a gap in the documents; a gap that needs code is an **update**, so name it and leave it.

- **Draw the C4 model again, and check the design pair against it.**
  - Run the **c4 skill** on the **app dir**:

    ```
    /c4
    {appDir}
    ```

  - Embed every view file of the C4 model again, unchanged, where the **design pair** embeds it; a view that did not change is embedded as it was.
  - Run the **RSDC Checker** with `--c4` on the English RSDC alone: given `--tw` as well, it checks only the pair and skips the C4 comparison without a word.
    Give it `--work-dir`, the `doc-{K}/` of this **doc** in the Working Dir of the run, `{K}` one more than the largest one already there, where the exports of the C4 model that it compares stay in `c4-export/`.
    - Example: `{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "artifacts/InvCov/docs/InvCov-RSDC.md" --c4 "artifacts/InvCov/docs/c4/workspace.dsl" --work-dir "checkpoints/imp-app/{yymmdd}.{N}/doc-{K}"`
    - Close in the documents each `[FAIL]` that the changes of this **cycle** explain, and name the others, which the documents carried before it.
  - Run the **RSDC Checker** again with `--tw` and `--keep`, to check the twin against the English RSDC:
    - Example: `{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "artifacts/InvCov/docs/InvCov-RSDC.md" --tw "artifacts/InvCov/docs/InvCov-RSDC-tw.md" --keep "{skillGroups.common}/references/tw-keep-english.md"`
    - Close each `[FAIL]` in the twin.

- **Record the code hashes** with the **code hasher** and `--record`, only now that the documents are written and checked: a **doc** that stopped earlier leaves the old hashes, so the next **doc** still finds every change.
  - Example: `{python} {skillGroups.common}/skills/imp-app/scripts/code_hashes.py --app-dir artifacts/InvCov --record`

- **Append to the lifecycle record**: a `doc` entry with its timestamp, and **phase** `doc`.
  If **reverse** was still open, say plainly that it is now closed for this **app dir**.

- **Append the round to the prompt log**, in `step_7.yaml` and in `{appDir}\docs\Prompts.md`: an entry that names **doc**, with the **update** rounds and the hand edits it covered, the sections it wrote, and each **requirement** verbatim.

- **Say what comes next, and what has not happened.**
  The documents describe the code again, and the next change opens a new **cycle** with **update**.
  This **command** changed no **code file** and left no app server running.
  It left the Structurizr local of the **c4 skill** running: show its URL and the PID of its server, and that `kill <pid>` stops it.

- Save `step_7.yaml`, with: `docs` (append one entry carrying `n`, `rounds`, `handEdits`, `requirements`, `documentSections`, `costsRecorded`, `rejectedAlternatives`, `verificationObligations`, `unitTests`, `gaps`, `c4`, `rsdcCheck` (with the `doc-{K}` it gave the **RSDC Checker**), `codeHashes`, `structurizr`), `docCount`, and the **lifecycle record** appended.

- Add this step to the run record, and write `result: completed`, because it is the last step of this **command**.

- Save the MD report file.
  Append to (or create) a **Doc** section:
  - **Summary line**: how many **update** rounds and hand edits it covered, how many sections of each pair it wrote, the verdict of the **RSDC Checker**, that no **code file** changed, and the URL and the PID of the Structurizr local left running.
  - **Changes table** with columns:
    - **Change**: the **code file**, or the **requirement** in the user's own words.
    - **From**: the **update** round, a hand edit, or this **doc**.
    - **Written into**: the sections of the pairs it was written into.
    - **Cost or alternative**: what it records that the code cannot show, or `—`.
