# imp-dodo-ctl

> [save_step.py]({skillGroups.common}/scripts/save_step.py)  `2026-12-04`  `5eba048898fe`
> [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md)  `2026-12-04`  `52daef7b135d`

The skill that owns **DodoCtl**, the control surface for a workspace's dodo tasks.
Each workspace assembles its own, under the name its config gives: InvForgeCtl in InvestForge, InvTradeCtl in InvestTrade, InvFeedCtl in InvestFeed.

The source lives here.
The app dir that `dodoCtl.appDir` names, such as `apps/InvForgeCtl/`, is a build product — assembled by [build_app.py](build_app.py) and overwritten every time it runs, **except** for `node_modules/` and `.doit-db/`, which assembly never touches.
Edit the components here; an edit in the app directory is lost at the next assembly with no diff to show what went.

- What the app must be: [references/DodoCtl-RSDC.md](references/DodoCtl-RSDC.md)
- What the page contains: [references/Wireframe.md](references/Wireframe.md)
- How to change it: [SKILL.md](SKILL.md)
- Every value the app reads: the `dodoCtl` block of the workspace's `config.shared.yaml`, which `gen_config.py` copies into `config.yaml`

# Overview

This skill is the SOP to change DodoCtl, and to assemble its app directory after the change.
Use it for each change to DodoCtl: a different dodo file, a change to what a task card shows, a parser fix, a new endpoint or a change to how a run is streamed.
What the app must be is in the design document, and what the page contains is in the wireframe; this skill tells which component each step builds against which section, and how each change is proved and recorded.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | Turns the prompt into the components to change and the contract sections of each, and gets the Run Number | config.yaml, the skill config, the design document, the wireframe | the step file: step_0.yaml, the run record |
| Step 1 - The app config | Builds or changes the app config, and proves it against its row of section 4.4 of the design document | the design document, the `dodoCtl.config` block of `config.shared.yaml` | the `dodoCtl.config` block of `config.shared.yaml`, the step file: step_1.yaml, the MD report: Changes |
| Step 2 - The interpreter resolver | Builds or changes the interpreter resolver, and proves it against its row of section 4.4 of the design document | the design document, `server/app.js` | `server/app.js`, the step file: step_2.yaml, the MD report: Changes |
| Step 3 - The task parser | Builds or changes the task parser, and proves it against its row of section 4.4 of the design document | the design document, `server/app.js` | `server/app.js`, the step file: step_3.yaml, the MD report: Changes |
| Step 4 - The task runner | Builds or changes the task runner, and proves it against its row of section 4.4 of the design document | the design document, `server/app.js` | `server/app.js`, the step file: step_4.yaml, the MD report: Changes |
| Step 5 - The stdin relay | Builds or changes the stdin relay, and proves it against its row of section 4.4 of the design document | the design document, `server/app.js` | `server/app.js`, the step file: step_5.yaml, the MD report: Changes |
| Step 6 - The run database allocator | Builds or changes the run database allocator, and proves it against its row of section 4.4 of the design document | the design document, `server/app.js` | `server/app.js`, the step file: step_6.yaml, the MD report: Changes |
| Step 7 - The request handler | Builds or changes the handler, and proves it against its row of section 4.4 of the design document | the design document, `server/app.js` | `server/app.js`, the step file: step_7.yaml, the MD report: Changes |
| Step 8 - The server entry | Builds or changes the server entry, and proves it against its row of section 4.4 of the design document | the design document, `server/server.js` | `server/server.js`, the step file: step_8.yaml, the MD report: Changes |
| Step 9 - The page shell | Builds or changes the page shell, and proves it against its row of section 4.4 of the design document | the design document, `server/public/index.html` | `server/public/index.html`, the step file: step_9.yaml, the MD report: Changes |
| Step 10 - The page behaviour | Builds or changes the page behaviour, and proves it against its row of section 4.4 of the design document | the design document, `server/public/index.html` | `server/public/index.html`, the step file: step_10.yaml, the MD report: Changes |
| Step 11 - Assemble and prove the folder | Runs build_app.py, which copies each component into the app dir, and proves the assembled folder | the skill root, the skill config | the app dir, the step file: step_11.yaml, the MD report: Assembly, the run record |

Each step writes its step file and updates the run record with `save_step.py`, and Step 0 gets the Run Number with it.
[run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) gives the Working Dir of a run.

The files in the directory of the skill that a step uses, other than SKILL.md:

- `build_app.py` — Step 11 runs it to copy the components into the app dir
- `references/DodoCtl-RSDC.md` — the design document: what the app must be
- `references/Wireframe.md` — the wireframe: what the page contains
- `server/` — the components that Steps 1 to 10 build, and that build_app.py copies

The Purpose of each step is in its section of SKILL.md.

# Prompts

**There is no vibe-coding history for this app.**
DodoCtl began as InvCtl, the control surface of InvestForge, in the skill imp-inv-ctl of InvestForge.
On 2026-12-04 it moved to the `common` group as imp-dodo-ctl, so that InvestTrade and InvestFeed assemble their own (Task 218).
InvCtl was written by hand and was already in daily use when this skill was created; it was adopted rather than built by prompt, so there is no prompt log to render here and no first-cut or iteration record behind it.

What exists instead is the hand-written `RSDC.md` that lived in the app's own directory and carried Requirements and Specification only.
It was moved into `references/` and grown into the design pair: its two sections are preserved, and 1.4, 2.3 onward, 3 and 4 were derived by reading the source.
Its git history follows the move.

The defects in design 2.10 were found by scanning, not by anyone reporting them.
Defects 1 and 2, and a dead `EventSource`, came from scanning the running page during that derivation; defect 1 and the `EventSource` have since gone.
Defect 3 came from proving the tree change of 2026-10-07: a closed page kills `doit`, but not what an action started.

**This app does not pass every workspace standard app check**, and that is recorded rather than fixed: see design 4.3 for the two remaining deviations and what each costs.
DodoCtl predates that standard — it uses Express and carries `node_modules/`, and its page lives in one file.
Its settings, the port included, are in `app.config.json`.

On 2026-09-16 it became mountable, as one decision: `app.js` publishes `createApp()`, `server.js` binds a port only when run directly, and the page addresses the server relative to itself.
A host can now serve it under a prefix of its own:

```js
const express = require("express");
const { createApp } = require("./InvForgeCtl/app");
express().use("/ctl", createApp({ root: "./InvForgeCtl" })).listen(4000);
```

# Running the pieces by hand

Assemble the app directory:

```
python ~/GitHub2027/SkillsGestalt/skill-groups/common/skills/imp-dodo-ctl/build_app.py --workspace .
python ~/GitHub2027/SkillsGestalt/skill-groups/common/skills/imp-dodo-ctl/build_app.py --workspace . --dry-run   # read, don't write
```

Start it:

```
cd apps/InvForgeCtl && node server.js        # then http://localhost:3200/
```

It needs `npm install` first in any folder that has no `node_modules/`.

List what a dodo file offers, without starting anything:

```
curl -s 'http://localhost:3200/api/dodo-files'   # the port is serverPort in app.config.json
curl -s 'http://localhost:3200/api/tasks?file=..%2FInv%2Fdodo.py'
```

## Verifying a run without running anything real

Every configured task does real work, and `task_test` opens an application and runs eight pytest suites.
**Never click Run on a real task to check the UI.**
Use a probe instead: copy the assembled `server.js` and `public/` to a directory in the Working Dir of the run, `checkpoints/imp-dodo-ctl/{yymmdd}.{N}/`, symlink `node_modules`, and write its `app.config.json` with a spare `serverPort` and a dodo file written for the purpose:

```python
def task_ok():    return {"actions": ["echo ok"], "verbosity": 2}
def task_fails(): return {"actions": ["exit 3"], "verbosity": 2}
def task_asks():  return {"actions": ["python3 -c \"input('press any key: ')\""], "verbosity": 2}
```

Then exercise the API directly:

```
curl -s -N -X POST 'http://127.0.0.1:3298/api/run/ok?file=.%2Fprobe%2Fdodo.py'
curl -s -N -X POST 'http://127.0.0.1:3298/api/run/ok?file=.%2Fprobe%2Fdodo.py&action=0'   # one action alone
curl -s -X POST -H 'Content-Type: application/json' -d '{"text":"x\n"}' \
     'http://127.0.0.1:3298/api/input/asks'
curl -s -X POST -H 'Content-Type: application/json' -d '{"text":"x\n"}' \
     'http://127.0.0.1:3298/api/input/asks?action=0'                                    # that action's stdin
```

A probe that exercises the tree also wants a task with a dependency, an action that calls `doit -f` on a second configured probe file and one on an unconfigured file, and two tasks that depend on each other.
Never run the last two — doit refuses the cycle, but there is no reason to find out.

Stop a probe server **by its port**, never by a command-line pattern:

```
kill $(lsof -nP -iTCP:3298 -sTCP:LISTEN -t)
```

`pkill -f "node server.js"` matches every other app in this workspace — AppDock, InvTechRank, InvFinSight — and will stop all of them.

To reach a page state rather than an API result, the page has to be driven and then asked for its own DOM: a headless dump races the stream and captures `Running` instead of the verdict.
