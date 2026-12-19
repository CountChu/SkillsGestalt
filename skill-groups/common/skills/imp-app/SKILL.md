---
name: imp-app
description: >-
  Builds one local web app or dashboard from plain prose - a Node server and a Python kernel,
  standard library only, configured by one `app.config.json` - and carries it through seven
  commands: `vibe` builds and changes the app from prose; `reverse` derives an RSDC design pair
  and a wireframe pair, in English and 繁體中文, from the source and the live page; `update`
  changes only the code, for the user to try; `doc` writes the changes into the documents; `test`
  runs the unit tests, then drives the page in a browser; `start` brings the app up; `deploy`
  copies it to a target of its target list. The order is one-way: the first `reverse` closes
  `vibe`, the first `update` or `doc` closes `reverse`. `reverse` and `doc` (macOS, Linux) draw a
  C4 model, leave Structurizr local running, and can add terms to the shared keep-English list.
  Per app it keeps one Checkpoint Dir and run record, a history in `docs/History.md` with one
  entry per command but `start`, and a lifecycle record, `.imp-app.json`, that enforces the order.
---

# TERMINOLOGY

- **Run Number** — the number of one run, `{yymmdd}.{N}`.
- **Working Dir** — the directory for one run, which holds all the working data of the run: its step files, its data files and its temporary files.
- **Checkpoint Dir** — a Working Dir in `checkpoints\` at the root of the workspace.
- **Step file** — the `step_{N}.yaml` in the Working Dir.
- **Run record** — the file that records the prompt, the AI model, the time and the result of one run.
- **Handoff file** — a file that a run makes for a different skill, in `handoff\`.

# DEDICATED TERMINOLOGY

- **app dir** — the directory the prompt names on its second line, e.g. `artifacts\InvCov`, relative to the workspace root and outside the report directory.
- **app name** — the **app dir**'s last path segment with a trailing `-app` stripped, spelled exactly as the directory is (`artifacts\InvCov` gives `InvCov`, `artifacts\redfish-test-app` gives `redfish-test`).
- **command** — the word on the prompt's third line: **vibe**, **reverse**, **update**, **doc**, **test**, **start** or **deploy**.
  Exactly one per run, and it decides which step executes.
- **lifecycle** — the one-way order `vibe` → `reverse` → `update`, after which **update** and **doc** take turns, one **cycle** at a time, with **test**, **start** and **deploy** available at any point once there is code.
- **cycle** — the **update** rounds before the next **doc**, from the last **doc**, or, before the first **doc**, from the first **update**: the user tries each round with **start**, asks for another **update** until the change is what was meant, and then runs **doc**.
- **lifecycle record** — `{appDir}\.imp-app.json`, carrying the **phase**, a `history` of entries, and the **code hashes**.
- **phase** — the last state-changing **command** the **lifecycle record** carries: `vibe`, `reverse`, `update` or `doc`.
- **adopted** — an **app dir** that already held code when the first **command** ran against it, with no **lifecycle record** of its own.
- **vibe** — the **command** that builds and changes the app straight from prose, with no document in the way.
- **reverse** — the **command** that ends the **vibe** coding: it reads the app's own source and its running page and writes the **app documents** out of them.
- **update** — the **command** that changes the code of an already-documented app, and nothing else: one round of a **cycle**.
- **doc** — the **command** that writes into the **app documents** what the code changed since the **code hashes** were recorded — the **update** rounds of a **cycle**, and any hand edit made outside this skill — and then records the **code hashes** again.
- **test** — the **command** that asks whether the app is right, in two halves: the **unit tests**, then the **UI test**.
- **start** — the **command** that starts what is already in the **app dir**, confirms it answers, says where, and stops.
- **deploy** — the **command** that delivers the app to a **target**.
- **fixed shape** — the layout every app this skill writes has, whatever its requirements ask.
  A **command** changes what the app does, never this:
  - `server.js` at the root, Node standard library only, its `listen` behind `require.main === module`, so requiring the file starts nothing.
  - `public\`, holding the page the server serves by name: markup, styling and behaviour in separate local files, and every address the page emits written **relative to itself** — `./api/x` and `./app.css`, never `/api/x` and `/app.css`.
  - a `/healthz` route answering what the app resolved at startup — the values it read, the **python kernel** it found, the assembly time — and nothing secret.
  - a `start.cmd` and a `README.txt`, so the folder is runnable by someone who was not in the conversation; the `README.txt` says how to start the app and how to run its **unit tests** in the **app dir** as **run_app_tests.py** does: `python -m unittest discover -s tests -t .` (`-t tests` when `tests\` has no `__init__.py`), and `node --test` with the path of each test file, as `node --test tests/app.test.js`; it also says that a **deploy** does not send `tests\`.
- **python kernel** — the Python under `{appDir}\scripts\`, standard library only, spawned by the server and relayed to the page.
- **app.config.json** — the configuration file beside the **app dir**'s `server.js`, and the **only** file the app reads.
  Every value the server or the **python kernel** would otherwise ask this skill for is carried here, which is what lets the folder be copied to a **target** and run there unchanged.
- **mountable handler** — `app.js` beside `server.js`, exporting `createApp(options)` and returning the `(req, res)` function the server would have listened with.
  It is how an app is served by something other than itself: a hub requires it, calls it once, and answers for the app under a path of its own.
- **unit tests** — the tests under `{appDir}\tests\`, standard library only: `unittest` for the **python kernel**, `node:test` for the server.
  They are part of the app, not of this skill, so they run on a machine with nothing installed.
  Two names are discovered and no others — `tests\test_*.py` and `tests\*.test.js` — because a test file nothing runs reads exactly like one that passed.
- **UI test** — the judged half of **test**: the page driven in a real browser and read element by element against the **wireframe pair**.
  Fetching markup is not one.
- **playwright-cli/SKILL.md** — the `playwright-cli` skill, which drives a page in a real browser; it runs the program `playwright-cli`.
- **app documents** — the **design pair** and the **wireframe pair** together, under `{appDir}\docs\`.
- **design pair** — `{appDir}\docs\{app name}-RSDC.md` and its 繁體中文 twin `{app name}-RSDC-tw.md`.
- **wireframe pair** — `{appDir}\docs\Wireframe.md` and its 繁體中文 twin `Wireframe-tw.md`.
  They are the page's element inventory, in the shape that `Wireframe-tmp.md` gives.
- **visibility state** — a part of the page that stays hidden until something happens, with what makes it appear.
- **document templates** — `assets\Wireframe-tmp.md` in this skill, and `RSDC-App-tmp.md`, the design template **gen-rsdc-app** writes the **design pair** to.
  They own the **shape** of a **app document** — which numbered sections it carries and what each one holds — so that two apps documented a year apart can be read the same way.
- **RSDC-Standard.md** — the chapter-responsibility rules the **design pair** is written to: which question each of the four parts answers, and what each may not reach forward into.
- **ste-rules.md** — the digest of ASD-STE100 Simplified Technical English, Issue 9, by which the asd-ste skill writes, not this skill's own: the rules for words, sentences and paragraphs that the English RSDC follows, as **RSDC-Standard.md** asks.
- **gen-rsdc-app** — the skill **reverse** runs to write the **design pair** from the app's source.
  It changes no code, leaves only the Structurizr local of the **c4 skill** running, and hands back what it wrote.
- **component** — one implementable piece of the app that has one job: the server, the **mountable handler**, one page, one **python kernel** entry point.
  The components are those of the C4 model that the **c4 skill** draws into `{appDir}\docs\c4\`.
  An **app dir** with no C4 model has the components that its **design pair** names.
- **verification obligation** — a row of the **design pair**'s Verification Obligations, in its Coding part: a claim, the rule it proves, the observation that proves it and who makes it — or *not verified*.
  The rows are the only definition of "proved" this skill has.
- **History.md** — the history across runs: what each **vibe**, **update** and **doc** was asked, what it changed and how that change was proved, and what each **reverse**, **test** and **deploy** found or did.
  It is kept across runs in `{appDir}\docs\History.md`, and the rounds of each run are also in the step file of their step — the history of *why* the app is shaped as it is, which the code cannot show.
- **code files** — the files of the **app dir** that make the app: `server.js`, `app.js`, **app.config.json**, `start.cmd`, `README.txt`, and every file under `public\`, `scripts\` and `tests\` but the `__pycache__\` a run of Python leaves there.
- **code hashes** — the hash of each **code file**, with the time and, when every **code file** is committed, the commit, kept in the **lifecycle record**: what the code was when the **app documents** last caught up with it.
- **repaint test** — the rule that routes a statement between the two pairs: a statement that stays true when the page changes colour belongs in the **design pair**, a numbered section amended or added; one that would stop being true belongs in the **wireframe pair**, with the elements it describes.
  So what the app does, what a value *means* to a reader, and what a change costs are **design pair**; colour, hover, typeface and the page's element inventory are **wireframe pair**.
  "What the page shows" splits across both, which is why the test is the wording of the statement rather than its subject.
- **target** — a destination the app is delivered to, named on the prompt's fourth line and resolved through the **target list**.
- **target list** — the `targets` **list** of the **skill config**: one entry per destination, each carrying a `name`, the `appDir` the code goes to **on that machine**, and the values of **app.config.json** that are true there and false in the **app dir**.
- **skill config** — `assets\config.yaml` in this skill, carrying the **target list**.
- **save_step.py** — the shared script of `common/scripts` that gets the Run Number of a new run, saves the step files and updates the run record; with `--append` it adds one entry to a step file that grows, and with `--next-k` it gives each `{K}`.
- **gate.py** — the script in this skill's `scripts\` that stops a run in Step 0 when the **app dir** or the prompt breaks a rule of its rule doc, `gate.md`.
- **lifecycle.py** — the script in this skill's `scripts\` that appends one entry to the **lifecycle record** and sets the **phase**, as its rule doc, `lifecycle.md`, tells.
- **resolve_session.py** — a script in this skill's `scripts\`.
- **run_app_tests.py** — a script in this skill's `scripts\`.
- **deploy_app.py** — a script in this skill's `scripts\`.
- **code_hashes.py** — a script in this skill's `scripts\`.
  It records the **code hashes** in the **lifecycle record**, and compares the **code files** with them: which changed, which were added and which were removed since, and, when the **app dir** is in git, the diff.
- **throwaway copy** — a copy of the **app dir** at `{app name}-copy-{K}\` in the Working Dir, which **make_copy.py** makes, for a server of the app on a spare port.
  A server that runs on it cannot write into the **app dir**, and does not start what the local data of this computer names, for example a registry.
- **make_copy.py** — the script in this skill's `scripts\` that makes a **throwaway copy** in a directory that is not there yet.
  It copies only the **code files**, and with `--with-docs` also the **lifecycle record** and `docs\`; it never copies a file whose name has `.local.`, a `.structurizr\` or a `__pycache__\`.
  In the copy, the `port` of **app.config.json** is the spare port, and each path of **app.config.json** that is relative and goes out of the **app dir** is absolute: these are the only differences between the copy and the **app dir**.
  It prints each file and each directory that it left out, with the cause.
- **check_rsdc.py** — the shared script: the checks of a **design pair** that a program can do, and with `--c4` the comparison of the **design pair** with the C4 model of the app.
- **c4 skill** — the shared `c4` skill: it draws the C4 model of an app from its source into `{appDir}\docs\c4\`, and leaves Structurizr local running on it.
- **chinese skill** — the shared `chinese` skill: it writes the 繁體中文 twin of an English file, and proves the twin with its parity check.
- **server origin** — `http://127.0.0.1:{port}`, where the port is the `port` of **app.config.json**.
- **target origin** — the same for a **target**: the host and port that destination's own **app.config.json** carries.
- **referenced notes** — the wiki notes that a requirement names.

# CONFIGURATION

- **lifecycle.py** — `{skillGroups.common}\skills\imp-app\scripts\lifecycle.py`.
- **referenced notes** — `{llmWikiDir}\write-note\`.
- **gen-rsdc-app handoff file** — `handoff\gen-rsdc-app\{yymmdd}.{N}.md`, which **reverse** reads back.
- **playwright-cli/SKILL.md** — `{skillGroups.external}\skills\playwright-cli\SKILL.md`.

The working data of a run, which no person and no skill reads after the run, except a C4 draft that the user finds through **History.md**:

- **Working Dir** — the Checkpoint Dir, `checkpoints\imp-app\{yymmdd}.{N}\`, where `{yymmdd}.{N}` is the Run Number that the **first** **command** run against that **app dir** got: the step files, the data files, the probes, the snapshots that the program `playwright-cli` saves in `.playwright-cli\` and those saved with `--filename`, the outputs of the checks of each **doc** in its `doc-{K}\`, the drafts of the C4 model that Step 3 writes at `dsl-draft-{K}\` in it, and each **throwaway copy** at `{app name}-copy-{K}\` in it.

- **History.md** — `{appDir}\docs\History.md`.

# MUST FOLLOW

- **The documents decide what the code is — from `reverse` onward, between cycles.**
  **vibe** is the one **command** allowed to write code that nothing describes, because at the start there is nothing yet to describe and a design written then would be a description of a guess.
  **reverse** ends that, and after it a change is a **cycle**: inside it the code leads and the user judges it by trying the app; **doc** closes it, and from then on the documents decide again — an implementation that disagrees with them is what changes.
  **doc** writes what a change is for, what it costs and each alternative a round tried and the user rejected before it writes the design: a design that only describes the code is a transcript, and worth nothing to the next reader.
- **Every document is a pair, and both halves move together.**
- **In the wireframe pair, put each text that the page shows in backticks.**
  A text of the page can end in a sentence end, and a line of the document then has two sentences.
- **Write the English RSDC in STE, as RSDC-Standard.md asks.**
  Each sentence that **doc** writes into `{app name}-RSDC.md` follows **ste-rules.md**; a line copied from `RSDC-App-tmp.md` as it stands passes the STE check, and stays as the template words it, with the word warnings that it gives.
  A line in which a placeholder is filled is a line that **doc** writes.
  The **wireframe pair** is not in STE.
- **The app documents never name this skill, a command, or any of its tools.**
  A document states its own authority without naming what it outranks: *any implementation disagreeing with this document is what changes*.
- **Node serves and spawns; the python kernel decides.**
  The server parses none of the domain.
  A server that has grown a domain rule is a boundary in the wrong place — move the boundary rather than threading the value through.
- **The app must keep working with no skill present.**
  Everything a user does routinely is reachable from its page, with Node and Python standard library only — no `npm install`, no `pip install`, no package, no CDN, no font fetched at load.
  The skills exist to build and change the app, not to operate it.
  - The **skill config** does not travel with the app, so a component that finds no `config.yaml` beside it treats that as **normal, not fatal**: in the **app dir** and on a **target** there is none, and every value it would have read is already in **app.config.json** or on its command line.
- **The app is production code, however it was written.**
  No secret on a command line — a process list is readable by every other process, so a password reaches Python on **stdin** or not at all.
  No host, path or URL taken from a browser and used unchecked: an allow-list decided by the app, enforced again inside the **python kernel**, is what keeps the server from being a relay into the network behind it.
  Escape every value that reaches the page.
  **Never weaken one of these to make a command pass** — if a guard blocks a change, the change is wrong; say so and propose the version that is not.
- **A new value belongs in app.config.json; a new behaviour belongs in the python kernel.**
  If a change can be made by adding a key rather than a branch, add the key — that is what keeps the next change from needing this skill at all.
- **Every app is mountable, and both halves of that are written from the first cut.**
  Both halves are in the **fixed shape**: a `server.js` whose `listen` is guarded, with the **mountable handler** beside it, and the page's addresses relative to itself.
  A page the server *generates* several segments deep computes its way back rather than assuming it is at the root.
  - This is in the **fixed shape** rather than added when a hub appears, because **neither failure is visible in a reading**.
    An unguarded `listen` only shows when the file is required; an absolute address only shows when the app is served under a path — both at the moment somebody else depends on it.
    Retrofitting one app is an afternoon of document changes in two languages; writing it correctly costs a dozen lines.
- **The app dir is the source, and nothing in it is a build product.**
  What sits on a **target** is a copy; what sits in the **app dir** is the app.
- **A change is not finished until the unit test that would have caught its absence exists.**
  **vibe** and **update** each write it in the same round as the change.
  A round with a change and no test is recorded as **unproven**, not as done.
  A **unit test** reads the port from **app.config.json** and never writes the port itself, so that it passes on a **throwaway copy** whose `port` is different.
- **`test` has two halves, and the checked one is not the step.**
  Every **unit test** passes on a page nobody can use, which is the whole reason the **UI test** exists.
  A **test** that reports the unit results and stops has not finished.
  A run that found **zero** tests reports zero — never green — and every source file no test so much as mentions is named, as is every test file named so that neither runner would discover it.
- **The UI test is driven, not read.**
  The live DOM in a real browser, not the markup file, and every **visibility state** the **wireframe pair** records is reached before it is judged.
  A state nobody opened is a guess, and a status code is not an appearance.
- **A value that starts with `-` goes after `--` on the command line of playwright-cli.**
  The program reads a word that starts with `-` as an option: `playwright-cli fill <ref> "-300"` stops with `Unknown options` and fills nothing, so write `playwright-cli fill <ref> -- "-300"`.
- **`test`, `start` and `deploy` change no code file and no app document.**
  Either of the first two that finds a defect **names it and stops**; fixing it is an **update**, or a **vibe** while that is still open.
  Their only writes into the **app dir** are the entries of **test** and **deploy** in **History.md**, and the **lifecycle record** entry of **deploy**.
  For an **adopted** **app dir**, a **deploy** also writes the `adopted` entry of Step 0, because **lifecycle.py** appends a **deploy** entry only to a **lifecycle record** that is there.
- **`vibe`, `reverse`, `update` and `doc` do not leave a server of the app running.**
  Writing and verifying are asked for separately, so an iteration is not charged the cost of a review nobody wanted yet.
  Each of the four therefore ends by saying what it has **not** observed, and naming **test** or **start**.
- **Never hardcode an app.**
  No **app name**, **app dir** path, port, title, endpoint or **target** may appear in this file, in the **document templates**, or in this skill's tools.
- **Every command but `test` and `start` appends to the lifecycle record.**
  **lifecycle.py** writes the entry and the **phase**: `lifecycle.md` gives its rules.
- **Every command but `start` appends one entry to History.md, and never writes the whole file again.**
  An entry opens with the heading `## {n} {command} - run {yymmdd}.{N}, {yyyy-mm-dd}`, where `{n}` is one more than the `{n}` of the last entry, or 1 for the first.
  When **History.md** is not there, the first entry makes it, with the line `# {app name} History` and an empty line above the entry.
  Below it come the prompt of the **command** verbatim in a fenced block, what its step gives for its entry, and last a line with the path of its step file, for example `checkpoints/imp-app/{yymmdd}.{N}/step_4.yaml`.
  A step that reads **History.md** picks the entries by the **command** of their heading: **vibe** reads the **vibe**, **update** and **doc** entries; **update** and **doc** read the **update** entries of this **cycle**, after the last **doc** entry; **reverse** gives the whole file to **gen-rsdc-app**.
  Text before the first entry, for example under `## Before History.md`, is an older record in its own form: read it as text, and never change it.
- Run the workflow one step at a time, and show the number of each step.
- **save_step.py** gets the Run Number, writes the step files and updates the run record, as [save_step.md]({skillGroups.common}/scripts/save_step.md) tells.
- Obey [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) for the Working Dir of a run — every probe, every **throwaway copy** and every captured output goes into the Working Dir.
- Obey [RSDC-Standard.md]({skillGroups.common}/references/RSDC-Standard.md) for what each chapter of a **design pair** holds and may not reach forward into; a disagreement about where something belongs is settled against it.
- Obey [playwright-cli/SKILL.md]({skillGroups.external}/skills/playwright-cli/SKILL.md) for how Step 2, Step 3, Step 4 and Step 7 drive a page in a real browser.
- **Each file in the Working Dir has one writer step only.**
  The step that makes a data file writes the full file, and only that step changes it.
  A subsequent step that makes a decision writes it into its own step file.
  This rule applies also when the decision of the subsequent step replaces the data in that file.
- If more than one step writes into a data file, the first step erases the data of the other steps when it runs again.
  For example, a repair to the parser that runs Step 1 again writes the full file again.
  This erases the results of all the subsequent steps, and no message tells you.
- **The step file of a command that repeats grows by one entry per invocation.**
  **save_step.py** adds it with `--append`, as rule 9 of `save_step.md` tells; `step_0.yaml` and `step_2.yaml` hold the current invocation only.
- **The data files of this skill are in the Working Dir, and none is written twice.**
  - `unit-tests-{K}.json` — the result of **run_app_tests.py**, in Step 1 one for each **vibe**, in Step 3 one for each **update**, run on its **throwaway copy**, in Step 4 one for each **test** and in Step 7 one for each **doc**.
  - `update-{K}-probes.txt` and `update-{K}-server.log` — the requests of the probes of Step 3 with their answers, and what the server of the **throwaway copy** printed, one of each for each **update**, `{K}` the one of its copy.
  - `deploy-{target}-{K}.json` — the manifest of **deploy_app.py** in Step 6, one for each **target** of each **deploy**.
  - `code-diff-{K}.txt` — the git diff that **code_hashes.py** writes in Step 7, one for each **doc** of an **app dir** in git.
  - `doc-{K}/` — the outputs of Step 7, one for each **doc**: the `c4-export/` and `ste/` that **check_rsdc.py** writes there, what it printed for `--c4` and for `--tw`, what the parity check of the **chinese skill** printed for each twin, and, when a change lands in the **wireframe pair**, each snapshot that a sentence rests on, as `{what}.yaml`, and what the server printed, as `server.log`.
  - `dsl-draft-{K}/workspace.dsl` — the draft of the C4 model in Step 3, one for each **update** whose landing changes the structure of the C4 model.
  - `reverse-{K}-parity-wireframe.txt` — what the parity check of the **chinese skill** printed for the **wireframe pair** in Step 2, one for each **reverse**.
  - `vibe-{K}-probes.txt` and `vibe-{K}-server.log` — the requests of the proofs of Step 1 with their answers, and what the server printed, one of each for each **vibe**.
  - `{command}-{K}-{what}.yaml` and `{command}-{K}-server.log` — each snapshot that a verdict rests on, saved with `--filename`, and what the server printed, for each **reverse** in Step 2 and each **test** in Step 4; `{what}` names what the snapshot shows, for example `open` for the page as it opens.
- **The lifecycle record and History.md stay in the app dir, by design.**
  They are the app's own record across runs, not data of a run, so the rule of run-data-rules.md that keeps run data away from its source does not apply to them.
- **Before the skill ends, display the server origin, app dir, History.md and run record** — show only those four, and render each as a clickable Markdown link.
  The **server origin** is an `http://` URL and links as itself, and is shown only by the **commands** that started a server — **test**, **start**, and a **deploy** that could start the app on its **target**, which shows the **target origin** beside it; **vibe**, **reverse**, **update** and **doc** omit it, having left no app server running.
  The **app dir**, **History.md** and the run record keep a workspace-relative, forward-slash target (e.g. `[{yymmdd}.{N}.yaml](database/skill-runs/imp-app/{yymmdd}.{N}.yaml)`).
  When this run appended to **History.md**, say that it changed and that this skill did not commit it.
  - Do this for each run.
    If **History.md** is not there, for example after a **start** before any other **command**, show only the paths of the **app dir** and of the run record.
    If the run stops before **resolve_session.py** writes the run record, show no path, and tell the user where it stopped.
  - When a subagent runs the skill, it writes these links in its report.

# Prompt Examples

## Prompt 1

```
/imp-app
artifacts/InvCov
vibe
Read InvDatabase/data and show each stock's coverage as one row.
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
doc
```

## Prompt 8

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
**vibe**, **reverse**, **update** and **doc** end with files on disk and leave no app server running; **test** and **start** write nothing into the **app dir** but the entry of **test** in **History.md**, and **deploy** writes nothing there but its **History.md** entry and its **lifecycle record** entry.
For an **adopted** **app dir**, the **lifecycle record** entry of **deploy** comes after the `adopted` entry that Step 0 writes.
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

- Read [config.yaml](config.yaml), the configuration file at the root of the workspace, and find these values:
  - **`llmWikiDir`**: the root of the LLM wiki, where the **referenced notes** are.
  - **`skillGroups`**: the map from the name of a group to the root of its skills.
  - Replace each `{python}`, `{llmWikiDir}`, `{skillGroups.common}` and `{skillGroups.external}` in this `SKILL.md` with the value that you found.
    Do this also in the commands and in each link target.
  - If `config.yaml` is missing, or if a necessary key is not in it, stop, and tell the user to supply it.
  - Only a **test**, a **reverse** and a **doc** need `skillGroups.external`: when it is not there or is empty, the other **commands** go on.

- This skill calls no API and needs no credential of its own.
  A **target** may need one to be reachable at all; that belongs to whatever already mounts it and to the **target list**, and never to a command line.

- Before you run the workflow, make sure that the scripts and files that follow are there.
  - `{skillGroups.common}\skills\imp-app\scripts\resolve_session.py`
  - `{skillGroups.common}\skills\imp-app\scripts\gate.py`
  - `{skillGroups.common}\skills\imp-app\scripts\run_app_tests.py`
  - `{skillGroups.common}\skills\imp-app\scripts\deploy_app.py`
  - `{skillGroups.common}\skills\imp-app\scripts\code_hashes.py`
  - `{skillGroups.common}\skills\imp-app\scripts\make_copy.py`
  - `{skillGroups.common}\skills\imp-app\scripts\lifecycle.py`
  - `{skillGroups.common}\scripts\save_step.py`
  - `{skillGroups.common}\scripts\check_rsdc.py`
  - `{skillGroups.common}\skills\c4\SKILL.md`
  - `{skillGroups.common}\skills\chinese\SKILL.md`
  - `{skillGroups.common}\skills\gen-rsdc-app\SKILL.md`
  - `{skillGroups.common}\skills\gen-rsdc-app\assets\RSDC-App-tmp.md`
  - `{skillGroups.common}\skills\imp-app\assets\Wireframe-tmp.md`
  - `{skillGroups.common}\skills\imp-app\assets\config.yaml`
  - `{skillGroups.common}\references\RSDC-Standard.md`
  - `{skillGroups.common}\skills\asd-ste\references\ste-rules.md`
  - `{skillGroups.common}\references\tw-keep-english.md`

- The prompt agrees with one of the examples in **Prompt Examples**.
  Parse it **positionally**, so a requirement line is never mistaken for an argument:
  - **requirements** — for **vibe**, **update** and **doc**, every remaining prose line, kept **verbatim** in the user's own words: each is one thing being asked for, and each becomes a **History.md** entry that a paraphrase would lose.
    For **doc** they are optional, and each is a change to the documents that no code change carries.
    For **test**, a remaining prose line is instead a **review focus**: something to look at first.
    **reverse**, **start** and **deploy** take none, and prose on one of them is a stop asking which **command** was meant.
  - **referenced notes** — a requirement may name a wiki note (e.g. `note-260824-Mo`).
    Resolve it under `{llmWikiDir}\write-note\` and read it before doing anything else; it usually carries the requirements the prose only gestures at.
  - **target** — for **deploy** only: the fourth line, one or more names, or `all`.

- For a **test**, or a **reverse** or a **doc** on macOS or Linux, when `skillGroups.external` is not there or is empty, stop, and ask the user to set it in `config.shared.yaml`, or in `config.local.yaml` for this computer only, to install the program with `npm install -g @playwright/cli@latest`, to copy the skill, the `skills/playwright-cli/` of that package, into the `skills\` of that root, and then to run `gen_config.py`; `npm root -g` gives the directory of the global packages.

- For a **test**, or a **reverse** or a **doc** on macOS or Linux, check that **playwright-cli/SKILL.md** is there and that the `playwright-cli` program answers, as its "Installation" section tells.
  If one is missing, stop, and tell the user to install the program with `npm install -g @playwright/cli@latest`, to copy the skill, the `skills/playwright-cli/` of that package, into `{skillGroups.external}\skills\`; `npm root -g` gives the directory of the global packages.

- Derive the **app name** from the **app dir** and display it with the **design pair** filenames it implies before using any of them; **resolve_session.py** below gives the Working Dir and the run record.
  Let the user override it.

- **Run gate.py**: `{python} {skillGroups.common}/skills/imp-app/scripts/gate.py --app-dir <app dir> --command <command>`, with `--requirements` when the prompt has requirement lines, and `--target <name>` for each target of a **deploy**.
  - If it exits `2`, show each `[FAIL]` line, and stop.
  - Show each `[WARN]` line, and continue.
  - Read the **lifecycle record** if it is there, and take the **phase** and the `history` from it.

- **For a first `vibe` only**, check the ownership of the **app dir**: search the skills roots of `skillGroups` for another skill whose config claims the same directory.
  A claim is an `appDir`, under any key, in a `config.yaml` at the root of another skill or in its `assets\`: make it and the **app dir** relative to the root of the workspace, and then compare the two paths.
  The `targets` of the **skill config** are destinations, not claims.
  If another skill claims the **app dir**, stop, report both claimants, and ask which owns it — two skills writing one directory is how a change disappears without a diff.

- Read **app.config.json** if the **app dir** has one, for the port and whatever else the app resolves from it.
  Check whether that port is already taken: a live answer usually means an earlier run's server is still up, which is fine — say so, and either reuse it or stop it rather than starting a second one that cannot bind.

- **For `deploy` only**, resolve the **target** through the **target list** of the **skill config** into its destination `appDir` and its own values of **app.config.json**; `all` resolves to every entry, in the order the file lists them.

- Resolve the app's run by running **resolve_session.py**, which owns this deterministically so two invocations of one app cannot land in different directories.
  - Example: `{python} {skillGroups.common}/skills/imp-app/scripts/resolve_session.py --app InvCov --command vibe --prompt "<canonical skill invocation>" --model "<model>"`
  - It prints one JSON object carrying `workspace`, `app`, `run`, `checkpointDir`, `runRecord`, `opened` (`created` or `reopened`) and `runs`.
    If `workspace` is not the workspace root whose `config.yaml` was read above, stop and say which root it found.
    Use those paths verbatim for the rest of the run.
  - When rule 1 of **gate.py** said that the **app dir** is **adopted**, and the **command** is **vibe**, **reverse**, **update**, **doc** or **deploy**, start the **lifecycle record** with **lifecycle.py**: `--command adopted`, `--run {yymmdd}.{N}`, the Run Number that **resolve_session.py** gave, `--phase` the **phase** that the line of **gate.py** gives, and a note naming what was found.
    Say plainly that this skill did not write what is there, so nothing about the **fixed shape** is assumed of it.
    For **test** and **start**, write nothing: say that the **app dir** is **adopted**, and that the next **command** that writes starts its **lifecycle record**.
  - **For an `update` of an app that has no code hashes**, run **code_hashes.py** with `--record`, after the **lifecycle record** is there and before anything changes: that opens the app's first **cycle**, and **doc** later finds what changed against it.
    - Example: `{python} {skillGroups.common}/skills/imp-app/scripts/code_hashes.py --app-dir artifacts/InvCov --record`
    - When a **code file** is not committed, it records no commit, and its `commitNote` says why: tell the user to commit the code.

- Save the canonical skill invocation: the resolver gives it to a new run, and the save of Step 0 gives it to a run that the resolver reopened.

- Save `step_0.yaml`, with the resolved `{python}`, `llmWikiDir` and `skillGroups`, the **app dir** (as `appDir`), the **app name** (as `app`, the field by which **resolve_session.py** finds the runs of this app), the **command**, the **target** and what it resolved to, the **phase** and `history` read from the **lifecycle record**, whether the app dir was **adopted**, the gate verdict, the code comparison and whether the documents lag the code (`codeComparison`, `documentsLag`), the port and whether it was in use, the **requirements** verbatim, the **review focus** of a **test**, the **referenced notes**, the Node and Python versions, the Run Number and whether the run was created or reopened, and the output paths.
  Save it with **save_step.py**: `{python} {skillGroups.common}/scripts/save_step.py --skill imp-app --run {yymmdd}.{N} --step 0`, with `--set` or `--json` for each value, and with `--prompt` and `--model` when the resolver reopened the run.
  - **`step_0.yaml` holds this invocation only** and is overwritten by the next one.
    The run-by-run history is the **lifecycle record**'s and **History.md**'s, which is why both live in the **app dir** and not here.

- Display the **app dir**, the **command**, the **phase**, what the gate decided, and whether the **app documents** lag the code.

## Step 1 - Vibe-code the App

- **Runs for the `vibe` command only.**
  For any other **command**, skip to the step that command routes to.

- Read the **app dir**, the **requirements**, the **phase** and whether the app dir was **adopted** back from `step_0.yaml`.

- **On the first round against an empty app dir**, say back in one paragraph what the app is for, what it replaces, and what the user will click.
  Get that agreed **before** writing code: everything after it is built on it.

- **Write the app to the fixed shape**, and honour the production-code rules in **MUST FOLLOW** from the first cut rather than as a later cleanup.
  An **adopted** app dir is brought to the **fixed shape** one round at a time as the requirements touch each part, and what is not yet in that shape is named rather than assumed.

- For each requirement, in order:
  1. **Locate.**
     Name the files the change touches and say why those and not others.
  2. **Change.**
     Make the edit, keeping the **fixed shape** intact.
  3. **Test.**
     Write or extend the **unit test** that would have caught this change's absence, in this same round.
  4. **Prove.**
     Start the app, exercise the changed path, read what came back, and quote it.
     **Prove the second entry point too** — require `app.js`, call `createApp()`, and answer one request through the handler it returns with no port bound.
     A **mountable handler** that has never been called is a claim.
     Save each request of the proof with its answer to `vibe-{K}-probes.txt`, and what the server printed to `vibe-{K}-server.log`, both in the Working Dir, one `{K}` for this **vibe**, from `--next-k` of **save_step.py**.
     - Example: `{python} {skillGroups.common}/scripts/save_step.py --skill imp-app --run {yymmdd}.{N} --next-k "vibe-{K}-*"`
     When the proof is done, stop that server.
  5. **Record.**
     Keep for the entry of this **vibe** in **History.md**: the requirement verbatim, the files touched, the test written, the proof, and anything the change revealed that was not asked about.

- **Run the unit tests with run_app_tests.py**, once every requirement of this **vibe** is done:
  - Example: `{python} {skillGroups.common}/skills/imp-app/scripts/run_app_tests.py --app-dir artifacts/InvCov --out "checkpoints/imp-app/{yymmdd}.{N}"`
  - A failing test, or no test run at all, means this **vibe** is not finished: fix it in this same round.

- **Append the round to History.md** as well, as one entry for this **vibe** that carries what **Record** kept for each requirement, after the entries already there, and never write the whole file again from `step_1.yaml`: a new run got with `--new` starts an empty `step_1.yaml`, and **History.md** is the only file that keeps the rounds of the earlier runs.
  Below the heading and the prompt, the entry carries:
  - **Summary line**: what the app is for, the one command that starts it, and how many rounds it has had.
  - **Requirements table**, one row per requirement, with columns:
    - **Asked**: the requirement verbatim — escape any `\|` so a quoted path does not split the row.
    - **Changed**: the files touched.
    - **Unit test**: the unit test written or extended, or `none` with why.
    - **Proof**: what was run and what came back, quoted rather than characterized.
  - **Open**: what the requirements asked for that the app does not yet do.

- **Append to the lifecycle record** with **lifecycle.py**: `--command vibe`, and a note of what this round did.
  - Example: `{python} {skillGroups.common}/skills/imp-app/scripts/lifecycle.py --app-dir artifacts/InvCov --command vibe --run {yymmdd}.{N} --note "<what this round did>"`

- **Say what comes next, and what has not happened.**
  There are no **app documents** yet and that is deliberate.
  More **vibe** rounds, or **reverse** when the app is right; **test** or **start** to look at it, which this **command** did not leave running.

- Save `step_1.yaml`, with: `appDir`, `entry`, `serverPort`, `fixedShapeFiles`, `pythonKernel`, `pageFiles`, `appConfigKeys`, `unitTests`, `agreed` (the paragraph said back on the first round and what the user answered, or `—` on a later round), `rounds` (append one entry carrying `n`, `requirements` (one item for each requirement, with the requirement verbatim and its `filesTouched`, `test`, `proof` and `notes`), `probeFiles` (the paths of `vibe-{K}-probes.txt` and `vibe-{K}-server.log`), and `unitTestsFile` (the `unit-tests-{K}.json` that **run_app_tests.py** wrote)), `roundCount`, and `openIssues`.

- Save it with **save_step.py**: `--append rounds=@<file>`, with the entry as JSON in `step_1-rounds.json` of the **Working Dir**, as Windows PowerShell 5.1 removes the double quotation marks in an argument; `--set` or `--json` for each other value, and `--last`, because it is the last step of this **command**.
  - Example: `{python} {skillGroups.common}/scripts/save_step.py --skill imp-app --run {yymmdd}.{N} --step 1 --append rounds=@checkpoints/imp-app/{yymmdd}.{N}/step_1-rounds.json --json roundCount=2 --last`


## Step 2 - Reverse-engineer the Documents

- **Runs for the `reverse` command only.**
  For any other **command**, skip to the step that command routes to.

- Read the **app dir** and the **app name** back from `step_0.yaml`, and **History.md** from `{appDir}\docs\`.
  When it has no **vibe** entry and no text before its first entry — an **adopted** app dir that has had no **vibe** round — there is no requirement to give; say so — the design is then derived from the source alone.

- **Write the design pair with gen-rsdc-app.**
  Run it on the **app dir**, naming the **app name**, `{appDir}\docs` as where the pair goes, and **History.md** — or `none` when it gives no requirement:

  ```
  /gen-rsdc-app
  {appDir}
  {app name}
  {appDir}/docs
  {appDir}/docs/History.md
  ```

  - If it stops before writing anything, this **command** stops too: say so, and show what it reported.
  - Read the **gen-rsdc-app handoff file** as [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) tells.
    From the handoff file, read back what **gen-rsdc-app** hands back — the **components**, the findings, the defects, the **verification obligations**, what its check of the English half found, what the **chinese skill** reported of the twin, and the URL and the PID of the Structurizr local it left running — for the step file and the report below.
  - Pass to the user each question that **gen-rsdc-app** and the skills it runs ask; this **command** goes on whether or not the user agrees to commit the **design pair**.

- **Scan the running page into the wireframe pair** — `{appDir}\docs\Wireframe.md` and `Wireframe-tw.md`, both in the same run, to the shape `Wireframe-tmp.md` carries:
  - Scan a **throwaway copy**, never the **app dir**, so that the server of the scan writes nothing into the local data of the **app dir**.
    Make it with **make_copy.py**, `{K}` from `--next-k "{app name}-copy-{K}/" --next-k "reverse-{K}-*"` of **save_step.py**, and give it `--with-docs` only when the page reads a file of `docs\` or the **lifecycle record**.
    If it exits `2`, show what it printed, update the run record with **save_step.py**, with `--stopped "<why>"`, and stop: never start the app on the **app dir** instead.
    - Example: `{python} {skillGroups.common}/skills/imp-app/scripts/make_copy.py --app-dir artifacts/InvCov --out "checkpoints/imp-app/{yymmdd}.{N}/InvCov-copy-{K}" --port <spare port>`
  - Start the app from the copy, open its page in a browser with the program `playwright-cli`, as **playwright-cli/SKILL.md** tells, and write the English half, `Wireframe.md`, as `Wireframe-tmp.md` tells.
  - Before the scan, set the window with `playwright-cli resize 1280 720`, and read it back with `playwright-cli eval "innerWidth + ' by ' + innerHeight"`: what it prints is the window of the **Scanned** line.
    A scan at a fixed window is one that the next scan can be compared with.
  - Run the program `playwright-cli` from the Working Dir, so the snapshots it saves in `.playwright-cli\` stay with the run, and save into the Working Dir with `--filename` each snapshot that a verdict rests on, as `reverse-{K}-{what}.yaml`, with the `{K}` of the copy, and what the server printed as `reverse-{K}-server.log`.
  - **Write the 繁體中文 half with the chinese skill**, now that `Wireframe.md` is final:

    ```
    /chinese
    {appDir}/docs/Wireframe.md
    ```

    - Save what its parity check printed to `reverse-{K}-parity-wireframe.txt` in the Working Dir, with the `{K}` of this **reverse**.
    - Close each failure of its parity check before going on.
    - Pass to the user each question it asks, but decline its offer to commit: the user commits the **wireframe pair** with the code.
      A twin with no commit has no baseline: when the **chinese skill** asks whether to translate the whole twin again, answer yes.

- **Append to the lifecycle record** with **lifecycle.py**: `--command reverse`, and a note of what this **command** did.
  If this is the first one, say plainly that **vibe** is now closed for this **app dir** and **update** is how it changes from here.

- **Append the entry of this reverse to History.md**, in the shape that **MUST FOLLOW** gives, and show it.
  Below the heading and the prompt, the entry carries:
  - **Summary line**: the four documents written, how many **components** they name, how many findings and defects came out of the scan, that no code changed, and the URL and the PID of the Structurizr local left running.
  - **Documents line**: the **design pair** and the **wireframe pair** as four links, with the section counts the two halves of each pair were matched on.
  - **Components table** with columns:
    - **Component**: its name in the design pair.
    - **File**: where its source lives in the **app dir**.
    - **Obligations**: the claims of the **verification obligations** that name it, each one not yet proven marked *not verified*.
  - **Findings table** with columns:
    - **Asked for**: the entry in **History.md**, or `—` when there is no **History.md**.
    - **What the code does**
    - **Recorded as**: the section that now carries it.

- **Say what comes next, and what has not happened.**
  This **command** wrote documents and changed no code, and it left no app server running.
  It left only the Structurizr local that **gen-rsdc-app** had the **c4 skill** open on the C4 model: show its URL and the PID of its server from the handoff file, and that `kill <pid>` stops it.
  The next **command** is **test**, or **update** to start the first **cycle**.
  This **command** committed nothing but a **design pair** that the user agreed to commit: tell the user to commit the **wireframe pair** with the code, and the **design pair** too when they declined its commit.

- Save `step_2.yaml`, with: `components`, `designPair`, `wireframePair`, `sectionsWritten`, `wireframeScan` (the path of the **throwaway copy** and what **make_copy.py** left out, how the page was reached, the window it was scanned at, which **visibility states** were opened, and the paths of `reverse-{K}-{what}.yaml` and `reverse-{K}-server.log`), `wireframeParity` (the path of `reverse-{K}-parity-wireframe.txt` and whether it passed), `findings` (each disagreement between source and **History.md**), `defects`, `verificationObligations`, `structurizr` (the URL and the PID of the Structurizr local left running), and the **lifecycle record** appended.

- Save it with **save_step.py**: `--set` or `--json` for each value, and `--last`, because it is the last step of this **command**.


## Step 3 - Update the Code

- **Runs for the `update` command only.**
  For any other **command**, skip to the step that command routes to.

- Read the **app dir**, the **requirements** and the code comparison back from `step_0.yaml`, and read the **app documents** before changing anything: they say what the app is now and where its code is.

- **For each requirement, decide first where it will land in the app documents, and write nothing there.**
  Name the sections of the **design pair** and of the **wireframe pair** it will change, routed by the **repaint test**.
  A change that fits nowhere in the documents is a change that does not belong in the code either: say so and ask, rather than writing it into the code alone.
  Deciding this now is what keeps a **cycle** from building code that **doc** has nowhere to put.

- **When a landing changes the structure of the C4 model, draft that structure before changing the code.**
  A change of structure adds, removes or splits a **component**, or moves a relationship to a different **component**.
  A new user action, or a new dynamic view of a **component** that is already there, is not a change of structure.
  Copy `{appDir}\docs\c4\workspace.dsl` to `dsl-draft-{K}\workspace.dsl` in the Working Dir, `{K}` from `--next-k "dsl-draft-{K}/"` of **save_step.py**, and change in the copy only the **components** and relationships that this round changes.
  An **app dir** with no C4 model starts the draft from its **components**.
  The draft is text only: draw no view of it, on any platform, and start nothing.
  It never replaces `{appDir}\docs\c4\workspace.dsl`, and it never goes into the comparison of **check_rsdc.py**: **doc** has the **c4 skill** draw the C4 model again from the code, and a plan in its place would pass for what the code is.
  Go on to the code without waiting for the user, who finds the path of the draft in the entry of this **update** in **History.md**, and tries the change itself.

- **Then change the code**, editing the **app dir**'s own files and keeping the **fixed shape** intact.

- **Write or extend the unit test that would have caught the change's absence**, in this same round.

- **Re-prove what the change could have broken**, on a spare port against a **throwaway copy**, `{K}` from `--next-k "{app name}-copy-{K}/" --next-k "update-{K}-*"` of **save_step.py** — never the real port and never the **app dir** itself.
  Make the copy with **make_copy.py**, and show what it left out.
  If it exits `2`, show what it printed, update the run record with **save_step.py**, with `--stopped "<why>"`, and stop: never start the app on the **app dir** instead.
  - Example: `{python} {skillGroups.common}/skills/imp-app/scripts/make_copy.py --app-dir artifacts/InvCov --out "checkpoints/imp-app/{yymmdd}.{N}/InvCov-copy-{K}" --port <spare port>`
  Re-prove each **verification obligation** that names a **component** this change touched, the way its *Proven by* says: a **unit test** by **run_app_tests.py** below, an observation of the page with the program `playwright-cli` on the copy, run from the Working Dir, and a request over HTTP.
  When the program `playwright-cli` does not answer, name each obligation proved on the page as not re-proved, and go on.
  Save each HTTP request of these probes with its answer, and the name of each snapshot that a probe saved, to `update-{K}-probes.txt`, and what the server of the copy printed to `update-{K}-server.log`, both in the Working Dir, `{K}` the one of the copy.
  Run the **unit tests** on the copy with **run_app_tests.py**, giving it the copy as the app dir:
  - Example: `{python} {skillGroups.common}/skills/imp-app/scripts/run_app_tests.py --app-dir "checkpoints/imp-app/{yymmdd}.{N}/InvCov-copy-{K}" --out "checkpoints/imp-app/{yymmdd}.{N}"`
  Make the copy fresh from the **app dir** for each **update**: a copy that an earlier **update** of this run left there stays, as the proof of that round.

- **Append to the lifecycle record** with **lifecycle.py**: `--command update`, and a note of what this **command** did.
  If this is the first one, say plainly that **reverse** is now closed for this **app dir**.

- **Append the round to History.md** and to `step_3.yaml`, as one entry for this **update** that carries each requirement verbatim with its `landing`, the files changed, the test, and the probes with their results.
  The entry in **History.md** carries the `landing` because **doc** starts from it, and a **cycle** can span runs that only **History.md** spans.
  When this round undoes what an earlier round of this **cycle**, or an entry of a closed **cycle**, did, say what it undid and why the user rejected it, in the user's own words where the requirement gives them.
  Below the heading and the prompt, the entry carries:
  - **Summary line**: how many requirements this round carried, whether this run was the one that closed **reverse**, the path of the draft of the C4 model and what it changes if this round wrote one, that the **app dir** itself has not been served, and that the **app documents** lag the code until **doc**.
  - **Changes table** with columns:
    - **Asked**: the user's own words.
    - **Lands in**: the sections of the pairs that **doc** will write it into.
    - **Code**: the **code files** it changed.
    - **Unit test**: the unit test written or extended.
    - **Proved by**: the probe re-run for it, or why none was needed.
    - **Undoes**: each earlier round of this **cycle**, and each entry of a closed **cycle**, whose change this round replaces, as its **command** and the `{n}` of its heading in **History.md**, for example `update 2, doc 6`, with what it did; or `—`.

- **Say what comes next, and be exact about what the probes above did and did not prove.**
  They ran against a **throwaway copy**, so they prove the change did not break what they cover — not that the **app dir** serves, and not that the change is what the user meant.

- Save `step_3.yaml`, with: `updates` (append one entry carrying `n`, `requirements` (one item for each requirement, with the requirement verbatim and its `landing`, `filesChanged` and `test`), `probes`, `results`, `unitTests`, the `unit-tests-{K}.json` that **run_app_tests.py** wrote for the copy, `probeFiles`, the paths of `update-{K}-probes.txt` and `update-{K}-server.log`, `undoes`, as the column **Undoes** gives it, and `dslDraft`, the path of the draft of the C4 model or `—`), `updateCount`, and the **lifecycle record** appended.

- Save it with **save_step.py**: `--append updates=<the entry as JSON>`, `--set` or `--json` for each other value, and `--last`, because it is the last step of this **command**.


## Step 4 - Test the App

- **Runs for the `test` command only.**
  No other **command** judges the app.

- Read the **app dir**, the port, any **review focus** and the Node and Python versions back from `step_0.yaml`.

- **This step has two halves and they run in that order: first what is checked, then what is judged.**
  The first is scripted and deterministic; the second is neither, and cannot be made so.
  **The checked half passing is not this step passing** — every **unit test** passes on a page nobody would want to use, which is the whole reason the second half exists.

### The checked half

- **Run run_app_tests.py**, which owns discovery and execution so that a test cannot be silently skipped.
  - Example: `{python} {skillGroups.common}/skills/imp-app/scripts/run_app_tests.py --app-dir artifacts/InvCov --out "checkpoints/imp-app/{yymmdd}.{N}"`
  - **It exits non-zero when a test failed or when nothing ran.**
    That is the app's verdict, not a fault in the tool: read the result and carry on with this step rather than re-running it.
- **Zero tests is zero, never green.**
  A source file the runner found no test mentioning is named in the report as untested, and a run that found no test at all is a stop saying which tests to write — not a pass.
- **Read every failure, and quote what it said.**

### The judged half

- **Start the server as a background process** and leave it running — it is a server, not a one-shot script, and this half begins when it answers, not when the command returns.
  - Example: `node {appDir}/server.js`
  - Use an absolute path.
    The app resolves every path against its own directory, so the **app dir** is the only place it runs.
  - If the port was already in use, stop that server first rather than starting a second one that cannot bind.
- **Confirm the server answers before going on.**
  Ask `{server origin}/healthz` and record what it said it resolved.
- **Drive the page in a real browser, as a user would** — the program `playwright-cli` does it, as **playwright-cli/SKILL.md** tells.
  A **UI test** that only fetched HTML is recorded as **not having been run**: a status code is not an appearance, and a stylesheet that was fetched is not a stylesheet that reads well.
  - Run the program `playwright-cli` from the Working Dir, so the snapshots it saves in `.playwright-cli\` stay with the run, and save into the Working Dir with `--filename` each snapshot that a verdict rests on, as `test-{K}-{what}.yaml`, one `{K}` for this **test**, from `--next-k "test-{K}-*"` of **save_step.py**, and what the server printed as `test-{K}-server.log`.
  - Look first at whatever the **review focus** asked to be looked at, then at the page as a whole.
  - Exercise every interaction the **wireframe pair** records a **visibility state** for, and reach each state before judging it.
  - Confirm by looking, not by trusting a count: the values shown are the ones the **python kernel** returned, every address the page loads is on the **server origin**, and nothing is fetched from outside it.
- **Ask a probe what it would prove before trusting what it reported.**
  A check that cannot fail, or that a browser quietly satisfied on the app's behalf, reads exactly like a check that passed — a redirect followed automatically, a header read in the wrong case, an empty table that renders identically to a filtered one.
- **Reconcile the page against the wireframe pair**, element by element — it is a prescriptive inventory, so every row it marks required must be on the page:
  - A page missing something the wireframe requires is a defect.
  - A page carrying something the wireframe does not list is also a defect: either the element should go, or the wireframe should have said so.
    Name which end should change, and leave it.
  - **Report it and stop — this command cannot record it.**
    So a defect found here is written down one **command** later — by an **update** that fixes the page and the **doc** that closes its **cycle**, or by a **doc** alone when the wireframe is what was wrong — and its entry in **History.md** must carry enough for that to be done without re-observing anything.

- **Append the entry of this test to History.md**, in the shape that **MUST FOLLOW** gives.
  Below the heading and the prompt, the entry carries:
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

- Save `step_4.yaml`, with: `tests` (append one entry per invocation carrying the `unit-tests-{K}.json` that **run_app_tests.py** wrote, the **server origin**, the port and host bound, the process id, the Node and Python versions, the `/healthz` response, the unit-test counts and each failure, the browser the page was driven in, every **visibility state** reached, the wireframe reconciliation, the defects found, the overall verdict and the recommended next **command**) and `testCount`.

- Save it with **save_step.py**: `--append tests=<the entry as JSON>`, `--set` or `--json` for each other value, and `--last`, because it is the last step of this **command**.

## Step 5 - Start the App

- **Runs for the `start` command only.**

- Read the **app dir**, the port, whether the **app documents** lag the code, and the Node and Python versions back from `step_0.yaml`.

- **Start the server as a background process** and leave it running.

- **Ask `{server origin}/healthz`, report the server origin, and stop.**
  If `/healthz` does not answer, say what it said or that it said nothing, and stop there — diagnosing it is a **test**.

- **If the app documents lag the code, say so in one line**: the app being started is ahead of its documents until **doc**.
  Nothing more — whether the change is right is the user's to judge by trying it.

- Save `step_5.yaml`, with: `starts` (append one entry carrying the **server origin**, the port and host bound, the process id, the Node and Python versions and the `/healthz` response) and `startCount`.

- Save it with **save_step.py**: `--append starts=<the entry as JSON>`, `--set` or `--json` for each other value, and `--last`, because it is the last step of this **command**.


## Step 6 - Deploy the App to a Target

- **Runs for the `deploy` command only.**

- Read the **app dir**, the **target** and what it resolved to, and whether the **app documents** lag the code, back from `step_0.yaml`.

- **If the phase is `vibe`, say so before delivering**: what is going out has no **app documents**, so nobody on the other end can check it against anything.
  Each is a warning and not a refusal — whether to ship it is the user's call, not this skill's.

- **Prove the app runs here before sending it there.**
  Start it, ask `{server origin}/healthz`, and stop it.
  Shipping an app that does not start locally sends the same failure somewhere with less to debug it.

- **Run deploy_app.py**, which owns the copying so that the same files reach every **target** the same way.
  - Example: `{python} {skillGroups.common}/skills/imp-app/scripts/deploy_app.py --app-dir artifacts/InvCov --target ftp-server --out "checkpoints/imp-app/{yymmdd}.{N}"` — `--target` repeats, and `--all` is every registered one.
  - **A file is current at the target when its size and its modification time both equal the app dir's**, and it is copied when either differs.
    The two are comparable only because the copy carries the source's time over, so both values come from **this** machine's clock and the two machines' clocks never enter into it — which is what a plain "the target's copy is older" test gets wrong.
    Testing equality rather than "newer" is also what still catches a source rewritten to the same length, and what still replaces a hand edit made at the **target** rather than mistaking it for something newer than the **app dir**.
    `--force` copies every file regardless of the comparison.
  - **No secret on a command line.**
    A destination that needs a credential is reached by something that already holds it — a mounted share, a key the **target list** names — never by a password in an argument, which every other process on this machine can read.
  - **`--dry-run` plans and manifests the delivery without writing anything**, which is how a new **target** entry is checked before it is trusted.

- **Then confirm what arrived.**
  If the app can be started on the **target** from here, start it, ask `{target origin}/healthz`, and report both origins.
  If it cannot, say plainly that the delivery was verified by **the manifest and the file comparison only** and that **nothing was observed running** there — a copied file is not a running app.
  Where anything was written, say that the server at that **target** has to be restarted, since Node does not reload `server.js`.

- **Append to the lifecycle record** with **lifecycle.py**: `--command deploy --target <name>` for each **target** it went to, and a note of what went there.

- **Append the entry of this deploy to History.md**, in the shape that **MUST FOLLOW** gives.
  Below the heading and the prompt, the entry carries:
  - **Summary line**: each **target**, where the app now sits on it, how many files were written and how many were already current, whether it was observed running there, and the **phase** it was deployed from — including the warning, when that phase was `vibe`.
  - **Files table** with columns:
    - **File**: the path relative to the destination `appDir`.
    - **Size**
    - **State**: written, already current, or failed with what it said.
  - **Verification table** with columns:
    - **Check**: what was asked — the local start, the manifest, the size-and-time comparison, the remote `/healthz`.
    - **Result**: what came back, quoted rather than characterized, or `not run` with why.
  - **Notes**: what differs between **app.config.json** of the **app dir** and the one written for each **target**, what was left alone on that machine, and anything the destination needs that this **command** did not put there.

- Save `step_6.yaml`, with: `deploys` (append one entry per **target** carrying its `name` and destination `appDir`, the `deploy-{target}-{K}.json` that **deploy_app.py** wrote, whether it was reachable, the **target origin**, the files written with sizes, the files already current, what was left alone there, the values of **app.config.json** written for that destination and which of the **app dir**'s they replaced, the local proof, and how the arrival was confirmed), `deployCount`, `phaseAtDeploy`, and the **lifecycle record** appended.

- Save it with **save_step.py**: one `--append deploys=<the entry as JSON>` for each **target**, `--set` or `--json` for each other value, and `--last`, because it is the last step of this **command**.

## Step 7 - Write the Documents

- **Runs for the `doc` command only.**
  For any other **command**, skip to the step that command routes to.

- Read the **app dir**, the **app name**, the **requirements** and the code comparison back from `step_0.yaml`.
  Read the **app documents**, and the **update** entries of this **cycle** in **History.md**, after its last **doc** entry, which can span runs.

- **Find what changed since the documents last caught up.**
  Run **code_hashes.py** with `--compare` and `--diff`:
  - Example: `{python} {skillGroups.common}/skills/imp-app/scripts/code_hashes.py --app-dir artifacts/InvCov --compare --diff --out "checkpoints/imp-app/{yymmdd}.{N}"`
  - It lists each **code file** changed, added or removed since the **code hashes** were recorded.
    When a commit was recorded with the hashes, it also writes `code-diff-{K}.txt` into the Working Dir: the git diff of those files since the commit recorded with the hashes.
    It lists apart each file that git does not track, because git cannot diff it; read that file whole.
    When no commit was recorded with the hashes, or git tracks none of the files, as in an **app dir** that git ignores, it writes no diff, and its `diffNote` says why: read each changed **code file** whole.
  - With no **code hashes** yet, there is nothing to compare: write the **requirements** of this **doc** only.
  - A file that changed and that no **update** round of the **cycle** names is a hand edit made outside this skill: name it, and ask the user what it was for before writing it into a document.
  - When no **code file** changed and the prompt gives no **requirement**, say that the documents already describe the code, update the run record with **save_step.py**, with `--stopped "<why>"`, and stop.

- **When a code file changed, run the unit tests before writing anything**, with **run_app_tests.py**:
  - Example: `{python} {skillGroups.common}/skills/imp-app/scripts/run_app_tests.py --app-dir artifacts/InvCov --out "checkpoints/imp-app/{yymmdd}.{N}"`
  - A failing test, or no test run at all, means the **cycle** is not finished: quote what it said, update the run record with **save_step.py**, with `--stopped "<why>"`, and stop — fixing it is an **update**.

- **When a change lands in the wireframe pair, look at the running page before writing it.**
  A wireframe written from the code is what the author believes the page has, and **test** reads the page against it.
  - Scan the page as Step 2 does, on a **throwaway copy** and never on the **app dir**: make it with **make_copy.py**, `{K}` from `--next-k "{app name}-copy-{K}/" --next-k "doc-{K}/"` of **save_step.py**, with `--with-docs` only when the page reads a file of `docs\` or the **lifecycle record**, and show what it left out.
    If it exits `2`, show what it printed, update the run record with **save_step.py**, with `--stopped "<why>"`, and stop: never start the app on the **app dir** instead.
    Start the app from the copy, open its page with the program `playwright-cli`, set the window and read it back, run the program `playwright-cli` from the Working Dir, and save with `--filename` each snapshot that a sentence rests on, as `{what}.yaml` in the `doc-{K}/` of this **doc**, with the `{K}` of the copy, and what the server printed as `server.log` in the same `doc-{K}/`.
  - Reach each **visibility state** that the change added or changed.

- **Write each change where it lands**, in the English half of each pair, under the same numbering that its 繁體中文 half keeps:
  - Route each statement by the **repaint test**, starting from the landing the **update** rounds named.
  - **Write first what the change is for and what it costs**: the requirement; what the app can no longer do, when the change removed something, and why that was worth it; and each alternative a round tried and the user rejected, from **History.md**.
    Then write the specification and the design.
    A sentence that only says what a function does is a transcript of the code, and tells the next reader nothing the code does not.
  - **Neither document names the other by its file name or by a section number.**
    Each states its own scope; a rule needing a reason from the other is given that reason in full, in its own words.
    A section number in the other file is a link that rots without anyone noticing.
  - Write each **requirement** of this **doc**, a change to the documents that no code change carries, the same way.
  - Write each sentence of the English RSDC by **ste-rules.md**, and put each technical word of the app that a new sentence uses on the `Technical words:` line of its header note.
    Put a word on that line only as **ste-rules.md** allows.

- **Add or amend the verification obligations** that name a **component** the changes touched, for anything new the change gives that component to be proved by: the observation comes from the probes of the **update** rounds and from the unit tests just run.

- **Check that the code and the documents agree, both ways**: every **code file** that **code_hashes.py** listed is covered by a sentence of the documents, and every sentence written in this run has the code that does it.
  Close a gap in the documents; a gap that needs code is an **update**, so name it and leave it.

- **Draw the C4 model again, and check the design pair against it.**
  - Run the **c4 skill** on the **app dir**, with the code diff of this **doc** and the run of the **c4 skill** of the previous **doc**, when there are both:

    ```
    /c4
    {appDir}
    diff: checkpoints/imp-app/{yymmdd}.{N}/code-diff-{K}.txt
    previous run: {the Run Number of the c4 skill}
    ```

    - The run of the **c4 skill** of the previous **doc** is the `run` of `c4` in the last entry of `docs` of `step_7.yaml`, in the Working Dir of the run that the last `doc` entry of the **lifecycle record** names.
      Use it only when that entry also gives, in `codeHashes`, the commit that **code_hashes.py** compared with: then that run read the C4 model from the code from which the diff starts.
    - Give the lines `diff:` and `previous run:` only when **code_hashes.py** wrote `code-diff-{K}.txt`, listed no file that git does not track, and the previous **doc** gives its run of the **c4 skill**.
      The **c4 skill** sees only the files that the diff shows.
      Else, give only `{appDir}`, and the **c4 skill** builds the whole model.

  - Embed every view file of the C4 model again, unchanged, where the **design pair** embeds it; a view that did not change is embedded as it was.
  - Below, you name a `[WARN]` of **check_rsdc.py** and an STE finding that stays.
    When the entry of the previous **doc** in **History.md** already named it, with the same text, write only `same as doc {n}`, where `{n}` is the number of the heading of that entry, and do not explain it again.
  - Run **check_rsdc.py** with `--c4` on the English RSDC alone: given `--tw` as well, it checks only the pair and skips the C4 comparison without a word.
    Give it `--work-dir`, the `doc-{K}/` of this **doc** in the Working Dir of the run: the one that the scan of the page made, or else `{K}` from `--next-k "doc-{K}/"` of **save_step.py**, where the exports of the C4 model that it compares stay in `c4-export/`.
    `--forbid` gives each name that the **design pair** must not have: this skill, the skill that writes the **design pair**, its **commands** that are not ordinary words, and its tools.
    - Example: `{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "artifacts/InvCov/docs/InvCov-RSDC.md" --c4 "artifacts/InvCov/docs/c4/workspace.dsl" --work-dir "checkpoints/imp-app/{yymmdd}.{N}/doc-{K}" --forbid imp-app --forbid gen-rsdc-app --forbid vibe --forbid reverse --forbid code_hashes.py --forbid playwright --forbid check_rsdc.py`
    - Save what it printed to `rsdc-check-c4.txt` in that `doc-{K}/`.
    - Close in the documents each `[FAIL]` that the changes of this **cycle** explain, and name the others, which the documents carried before it.
    - Read each `[WARN]`, and name each one that this **doc** did not cause; exit `1` means a `[FAIL]`, not a fault of the tool.
    - Read what its STE check printed in `ste/{app name}-RSDC.txt` of that `doc-{K}/`.
      In each sentence that this **doc** wrote, correct each finding, and replace each unapproved word with the approved word that the file gives, or write the sentence again where that word does not fit; run **check_rsdc.py** again.
      Name each finding that stays, with its line and its cause: one that this **doc** could not correct, or one in a sentence that the RSDC had before it; a word warning in a line copied from `RSDC-App-tmp.md` stays, and is not named.
  - **Write the 繁體中文 halves with the chinese skill**, now that each English half is final: run it on each English half that this **doc** changed, `{app name}-RSDC.md` and `Wireframe.md`, one at a time.

    ```
    /chinese
    {appDir}/docs/{app name}-RSDC.md
    ```

    - Save what its parity check printed in the same `doc-{K}/`: `parity-rsdc.txt` for the **design pair** and `parity-wireframe.txt` for the **wireframe pair**.
    - Close each failure of its parity check before going on.
    - Pass to the user each question it asks, but decline its offer to commit: this **command** commits nothing, and the user commits the pairs with the code.
      A twin with no commit has no baseline: when the **chinese skill** asks whether to translate the whole twin again, answer yes.
  - Run **check_rsdc.py** again with `--tw` and `--keep`, to check the twin against the English RSDC:
    - Example: `{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "artifacts/InvCov/docs/InvCov-RSDC.md" --tw "artifacts/InvCov/docs/InvCov-RSDC-tw.md" --keep "{skillGroups.common}/references/tw-keep-english.md" --forbid imp-app --forbid gen-rsdc-app --forbid vibe --forbid reverse --forbid code_hashes.py --forbid playwright --forbid check_rsdc.py`
    - Save what it printed to `rsdc-check-tw.txt` in the same `doc-{K}/`.
    - Close each `[FAIL]` through the **chinese skill**, never by hand in the twin: correct a fault that starts in the English RSDC there; for a fault of the translation, delete the twin, and the next run of the **chinese skill** builds it whole.
      Then run the **chinese skill** and this check again.
    - Read each `[WARN]`, and name each one that this **doc** did not cause.
      Close each one that this **doc** caused through the **chinese skill**, so the twin is not deleted for a warning.
      For example, a term of the keep-English list that the twin translated goes back to English, and a word used in its general sense stays translated.

- **Record the code hashes** with **code_hashes.py** and `--record`, only now that the documents are written and checked: a **doc** that stopped earlier leaves the old hashes, so the next **doc** still finds every change.
  - Example: `{python} {skillGroups.common}/skills/imp-app/scripts/code_hashes.py --app-dir artifacts/InvCov --record`
  - When a **code file** is not committed, it records no commit, and its `commitNote` says why: tell the user to commit the code with the pairs, so that the next **doc** gets a diff.

- **Append to the lifecycle record** with **lifecycle.py**: `--command doc`, and a note of what this **command** did.
  If **reverse** was still open, say plainly that it is now closed for this **app dir**.

- **Append the round to History.md** and to `step_7.yaml`: an entry for this **doc**, with the **update** rounds and the hand edits it covered, the sections it wrote, and each **requirement** verbatim.
  - **Summary line**: how many **update** rounds and hand edits it covered, how many sections of each pair it wrote, the verdict of **check_rsdc.py** and of its STE check with the number of STE findings that stay, that no **code file** changed, and the URL and the PID of the Structurizr local left running.
  - **Changes table** with columns:
    - **Change**: the **code file**, or the **requirement** in the user's own words.
    - **From**: the **update** round, a hand edit, or this **doc**.
    - **Written into**: the sections of the pairs it was written into.
    - **Cost or alternative**: what it records that the code cannot show, or `—`.

- **Say what comes next, and what has not happened.**
  The documents describe the code again, and the next change opens a new **cycle** with **update**.
  This **command** changed no **code file** and left no app server running.
  It left the Structurizr local of the **c4 skill** running: show its URL and the PID of its server, and that `kill <pid>` stops it.
  This **command** committed nothing: tell the user to commit each pair that it changed with the code.

- Save `step_7.yaml`, with: `docs` (append one entry carrying `n`, `rounds`, `handEdits`, `requirements`, `documentSections`, `costsRecorded`, `rejectedAlternatives`, `verificationObligations`, `unitTests`, `gaps`, `c4` (`run`, the Run Number of the run of the **c4 skill**, `basedOn`, the `based_on` of its `step_1.yaml`, and what changed in the C4 model), `rsdcCheck` (with the `doc-{K}` it gave **check_rsdc.py**, `ste`, the verdict of its STE check, and `steLeft`, each STE finding that stays with its line and its cause), `scan` (the path of the **throwaway copy**, what **make_copy.py** left out, and the paths of `{what}.yaml` and `server.log` in that `doc-{K}/`, or `—` when no change landed in the **wireframe pair**), `codeHashes` (the `recordedAt` and the `commit` that **code_hashes.py** printed with `--record`), `structurizr`), `docCount`, and the **lifecycle record** appended.

- Save it with **save_step.py**: `--append docs=<the entry as JSON>`, `--set` or `--json` for each other value, and `--last`, because it is the last step of this **command**.
