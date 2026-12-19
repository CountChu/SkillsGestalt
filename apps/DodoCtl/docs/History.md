# DodoCtl History

## 1 reverse - run 261213.1, 2026-12-13

```
/imp-app
apps/DodoCtl
reverse
```

**Summary**: wrote the design pair and the wireframe pair (4 documents), which name 7 components; 5 findings and 12 defects came out of the derivation and the scan; no code changed; Structurizr local is left running at http://127.0.0.1:8080/, PID 71836.

**Documents**: [DodoCtl-RSDC.md](DodoCtl-RSDC.md) and [DodoCtl-RSDC-tw.md](DodoCtl-RSDC-tw.md), matched on 51 headings and 1254 lines; [Wireframe.md](Wireframe.md) and [Wireframe-tw.md](Wireframe-tw.md), matched on 7 headings and 97 lines.

| Component | File | Obligations |
| --- | --- | --- |
| Server | `server.js` | starts nothing when required, listens on `serverPort` (*not verified*) |
| App | `app.js` | the config routes through `createApp` with no port; the three guards with 400; the filter of offered tasks; 409 and `force=1`; the run record writes; `interrupted` at start; one database for each run; input 404; a closed connection stops the child (all *not verified*) |
| Dodo parser | `app.js#parseDodo` | the task list with `kind`, `text`, `invokes`; an import failure gives 500, and a list starts no task (*not verified*) |
| Task runner | `app.js#TASK_RUNNER` | `stdout`, `progress` in the sequence of doit, one `done` (*not verified*) |
| Action runner | `app.js#ACTION_RUNNER` | only action `{n}`; an index that is not there ends with `Fail` (*not verified*) |
| Index | `public/index.html` | the tree, the status of each run target, `Blocked` with Run anyway (seen in the scan; *not verified* by a test); the targets below a run; output as text; relative addresses below a prefix (*not verified*) |
| Build app | `build/build_app.py` | writes `app.config.json` from `dodoCtl`, keeps `node_modules/` and `.doit-db/` (*not verified*) |

| Asked for | What the code does | Recorded as |
| --- | --- | --- |
| — | a task run is refused with 409 when a prerequisite has no run, runs, failed, was interrupted, passed before today or is out of date; `force=1` runs it | RSDC 2.7, 2.9 Prerequisites; Wireframe 3 |
| — | the run record keeps the start, end, status and last pass of each task that a task run got to, and the run records of the peer apps are read | RSDC 2.2, 2.4, 2.5 |
| — | each task and each action run gets its own doit database file | RSDC 2.4, 2.11, 4.4 |
| — | a nested call shows the tasks of the dodo file that it starts | RSDC 2.5, 2.8 |
| — | the page reads `?file=`, although its comment says that it does not | RSDC 2.7, 4.6; Wireframe 6 |

checkpoints/imp-app/261213.1/step_2.yaml

## 2 update - run 261213.1, 2026-12-13

```
/imp-app
apps/DodoCtl
update
Replace Express with the Node standard library: app.js serves on http, and package.json, package-lock.json and node_modules/ go away.
Add a /healthz route, start.cmd, README.txt and unit tests under tests/, as the fixed shape asks.
Rename the key serverPort of app.config.json to port.
Find the Python of the workspace venv from the key python of app.config.json instead of the fixed path ../../.venv; when python is null, find python3 or python on PATH.
```

**Summary**: 4 requirements in one round; this run closed `reverse` for `apps/DodoCtl`; no draft of the C4 model, because no component or relationship moves (Express was the technology of the Node server container, and App still finds one Python); the app dir itself has not been served, only the throwaway copy `DodoCtl-copy-2` on port 3291; the app documents lag the code until `doc`.

| Asked | Lands in | Code | Unit test | Proved by | Undoes |
| --- | --- | --- | --- | --- | --- |
| Replace Express with the Node standard library: app.js serves on http, and package.json, package-lock.json and node_modules/ go away. | RSDC 2.9 (the page from `public/`, 404 as JSON), 2.10 (a plain `(req, res)` handler, no Express host), 3.1 and 3.2 (the technology of the Node server), 3.5 (no `package*.json`, no `node_modules/`; `.gitignore` keeps only `.doit-db/`), 4.2, 4.6 (closes the defect of `express`); C4: the technology `Node.js, Express` and the deployment node `npm start` | `app.js`, `server.js`; removed `package.json`, `package-lock.json`, `node_modules/`; `.gitignore` | `tests/app.test.js`: the handler with no port bound, the page and the paths outside `public/`, a hub that strips `/ctl`, the guards, the list, the prerequisites, the runs, input, a closed connection, two runs together, a nested call | 27 of 27 pass on the copy (`unit-tests-1.json`); HTTP probes of every route, the SSE stream of `hello` and `after` frame by frame as before, 409 then 200, 404 and 400 refusals, a hub on port 3292 (`update-2-probes.txt`); the page loads and runs `hello` to `Pass` (`update-2-open.yaml`, `update-2-run-hello.yaml`) | — |
| Add a /healthz route, start.cmd, README.txt and unit tests under tests/, as the fixed shape asks. | RSDC 2.9 `GET /healthz` (what it answers), 3.5 (`start.cmd`, `README.txt`, `tests/`), 4.5 (each row gets its test), 4.6 (closes the defects of `/healthz` and of `start.cmd`, `README.txt` and unit tests) | `app.js`, `start.cmd`, `README.txt`, `tests/app.test.js`, `tests/server.test.js` | `/healthz` tests in both files; `tests/server.test.js`: requiring `server.js` starts nothing, `node server.js` listens on the `port` of `app.config.json` | `GET /healthz` gives `port`, `doDoFiles`, `python` with `cmd`, `from`, `version`, `doit`, and `preparedAt` | — |
| Rename the key serverPort of app.config.json to port. | RSDC 2.6 (the field `port`), 2.7 (the default with no `port`), 4.5 (the row of Server), 4.6 (the schema defect names `port`) | `app.config.json`, `server.js` | `the app config of this directory has port and python, and no serverPort`; `node server.js listens on the port of app.config.json` | the copy's server printed `DodoCtl running at http://localhost:3291` with the `port` that `make_copy.py` wrote | — |
| Find the Python of the workspace venv from the key python of app.config.json instead of the fixed path ../../.venv; when python is null, find python3 or python on PATH. | RSDC 2.6 (the field `python`), 2.7 (the Python of each child process), 3.5 (what is relocatable), 4.1 (`findPython` is the only selector, was `findExecutable`), 4.6 (closes the defect of the fixed venv path); C4: the description of `Workspace venv` and of its relationship | `app.js`, `app.config.json` (`"python": null`) | `python null finds python3 or python on PATH`; a relative `python` in a venv puts its `bin` first on `PATH` and sets `VIRTUAL_ENV`; a `python` that is not there gives `Cannot run …` | `/healthz` of the copy: `"configured": null`, `"from": "PATH"`, the Python of InvestForge's `.venv` with doit 0.37 (that PATH was given to the copy's server) | — |

**Open**: `build/build_app.py` still copies `package*.json`, keeps `node_modules/` and requires `serverPort`; Task 252 Step 5 changes it.
The other 4.6 defects stay: the logic in the server, the guards only in the server, no schema check, `listen` with no host, the input row on each run, grandchildren that a closed page does not stop, two processes that share a run record, and the comment above `currentFile`.
`tests/fixtures/dodo.py` is the trial dodo file of `app.config.json`, not a test, and `run_app_tests.py` lists it as undiscovered.

checkpoints/imp-app/261213.1/step_3.yaml

## 3 test - run 261213.1, 2026-12-13

```
/imp-app
apps/DodoCtl
test
```

**Summary**: 27 unit tests passed and 0 failed, with the InvestForge `.venv/bin` first on `PATH` for doit; 2 of 7 components have no unit test (Index, Build app); the UI test was driven in Chromium through `playwright-cli` at 1280 by 720, on the app dir at http://127.0.0.1:3290/ and on the throwaway copy `DodoCtl-copy-3` at http://127.0.0.1:3293/ with a probe dodo file for the states that the trial dodo file cannot reach; 3 defects came out, all in the wireframe pair, which lags the update; the next command is `doc`.

| Test | Component | Result |
| --- | --- | --- |
| createApp returns a handler that answers /api/app and /api/dodo-files with no port bound | App | pass |
| the app config of this directory has port and python, and no serverPort | App | pass |
| /healthz answers what the app resolved: the port, the dodo files and the Python | App | pass |
| python null finds python3 or python on PATH | App | pass |
| python of the app config, relative to the app directory, is the Python of the runs, and its venv goes first on PATH | App | pass |
| a python of the app config that is not there is used as it is, and the list gives its error | App | pass |
| / and /index.html answer the page from public/, and a path outside it is not there | App | pass |
| every address that the page uses is relative to the page | Index | pass (reads `public/index.html`; it does not drive the page) |
| a hub that strips its prefix serves the page and the API below it | App | pass |
| the guards refuse a task name, an index and a dodo file with 400 | App | pass |
| input for a task that does not run gets 404 | App | pass |
| the list gives the offered tasks in the order of the app config, with kind, text and invokes, and runs no action | Dodo parser | pass |
| a dodo file that does not import gives 500 with the stderr of Python | Dodo parser | pass |
| a task run with a prerequisite that has no run on record is refused with 409 | App | pass |
| each cause of a prerequisite that is not met gives its reason | App | pass |
| the newer record of a peer app counts | App | pass |
| a task that is running when the app prepares becomes fail and interrupted | App | pass |
| a task run streams stdout, progress and one done, and writes the run record | Task runner | pass |
| force=1 runs a task whose prerequisite is not met | Task runner | pass |
| an action run runs only action n, and writes no run record | Action runner | pass |
| a task that fails ends with Fail, and the run record says fail | Task runner | pass |
| a line of input gets to a task that waits for it | App | pass |
| a closed connection stops the child process of its run | App | pass |
| two runs started together each get a verdict and a database file of their own | App | pass |
| a task run writes the tasks of a nested doit call into the run record | Task runner | pass |
| requiring server.js starts nothing | Server | pass |
| node server.js listens on the port of app.config.json and answers /healthz | Server | pass |
| `build/build_app.py` | Build app | no unit test; `run_app_tests.py` does not list `build/` as a source |
| `tests/fixtures/dodo.py` | — | not a test: the trial dodo file of `app.config.json`, listed as undiscovered |

| Interaction | Expected | Observed | Verdict |
| --- | --- | --- | --- |
| `GET /healthz` on 3290 | an answer of what the app resolved | `"port":3290`, `"python":{"configured":null,"cmd":"<the Forge>/.venv/bin/python3","from":"PATH","version":"3.10.21","doit":"(0, 37, 0)"}` | pass |
| open `/` (Listed) | `DodoCtl — dodo.py`, the tools, `hello` and `after` open one level, each `—` | the same, browser title `DodoCtl` (`test-1-listed.yaml`) | pass |
| `/?file=nope.py` (File parameter) | the first configured file | heading `DodoCtl — dodo.py` (`test-1-fileparam.yaml`) | pass |
| Run on `after`, empty run record (Blocked, no run) | `Blocked`, `Run anyway`, the log with `hello has no run on record` | `Blocked`, `Run anyway`, `Not run - a prerequisite is not met: hello has no run on record Run anyway runs it regardless.` (`test-1-blocked.yaml`) | pass |
| Run anyway on `after` | `Pass`, `Run anyway` hidden, `.  after` and `after` | `Pass`, `. after after`, no `Run anyway` (`test-1-runanyway.yaml`) | pass |
| Run on `hello`, then Run on `after` (Pass) | `Pass` on both, no input row | both `Pass`, `. hello hello from doit`; the run record has both with `lastPass` (`test-1-pass.yaml`) | pass |
| `Log` on `hello` (Log closed) | the log hidden | the log of `hello` gone (`test-1-logclosed.yaml`) | pass |
| `Collapse all` | each `▸`, top-level rows, statuses kept | each `▸`, both `Pass`; the log of `after` stays open below its row, as in `reverse-1-collapsed.yaml` (`test-1-collapsed.yaml`) | pass |
| `Expand all` on the probe copy | each `▾`, no run | each `▾`, each status `—` (`test-1-probe-expanded.yaml`) | pass |
| the probe tree (Dependency open, Not offered, Cycle, Nested call open) | `dep` nodes, `not offered`, `cycle`, the tasks below a doit action | `dep prep`, `dep secret` `not offered`, `dep loopa` `cycle`, `prep` below `doit -f dodo.py prep` with no `{file} ›` because it is the file of the page (`test-1-probe-expanded.yaml`) | pass |
| Run on `slow` (`sleep 15`) (Running) | each node of the target `Running`, Run disabled, the input row | `Running` on `slow` and on action 1, Run disabled, `Press Enter to send input...` and `Send` (`test-1-probe-running.yaml`) | pass |
| Run on `ask`, then Enter with `hello input` (Input sent) | the line goes to stdin, the field is cleared | `. ask got hello input`, `Pass` (`test-1-probe-input-sent.yaml`) | pass |
| Run on `build` (Followed from above) | each target below shows its status and one line that names the run | `dep prep` `Pass` with `Pass — ran as part of build; its log holds the output.`; actions 1 and 2 `Pass` (`test-1-probe-followed-log.yaml`) | pass |
| Run on action 1 of `build` (Action run alone) | the action `Pass` with only its output, its task `—` | action 1 `Pass`, `. build compiling`, `build` stays `—` (`test-1-probe-action.yaml`) | pass |
| Run on `outer`, open action 1 (nested call followed) | `prep` below the doit action gets the status of the run | `prep` `Pass` below `doit -f dodo.py prep` (`test-1-probe-nested.yaml`) | pass |
| Run on `boom`, then on `needsboom` (Fail, Blocked failed) | `Fail`; `Blocked` with `boom failed at …` | `Fail`, action 2 `Fail`; `needsboom` `Blocked`, `boom failed at 2026-12-13 17:33`, in the stderr colour `rgb(244, 135, 113)` (`test-1-probe-fail.yaml`) | pass |
| Run on `markup`, which prints `<b id=injected>bold</b>` | the log shows it as text | the text `<b id=injected>bold</b>`; `document.getElementById('injected')` is `null` (`test-1-probe-markup.yaml`) | pass |
| the addresses that the page loaded | only the server origin | `http://127.0.0.1:3293` only; the one console error is the 409 of the blocked run | pass |
| Loading, Database in use | — | not reached: Loading ends at the first answer, and each run has its own database file | not reached |
| `GET /healthz` against Wireframe 4 | `status 404, the HTML error page of express, Cannot GET /healthz` | status 200 and the JSON above | defect |
| `GET /nope` against Wireframe 4 | `status 404, the same error page, Cannot GET /nope` | status 404 and `{"error":"Not found"}` | defect |

**Defects**:
- Wireframe 4 lists `/healthz` as a 404 of `express`, and the app answers it with status 200 and JSON: no `update`; the `doc` after it changes the wireframe pair (section 4) and the design pair (4.6 drops the defect of `/healthz`).
- Wireframe 4 lists a path that `public/` does not have as the error page of `express`, `Cannot GET /nope`, and the app answers `{"error":"Not found"}` as JSON: no `update`; the `doc` changes the wireframe pair (section 4).
- Wireframe 6 still has the row `The app has no GET /healthz`: no `update`; the `doc` removes it from the wireframe pair.

**Notes**:
- The input row shows during each run, also for `slow`, which reads no input: the design pair already records this in 4.6, so it is a cost, not a new defect.
- doit 0.37 writes `TaskFailed` and `Command failed` on stdout, so the log of `boom` has no stderr colour; that is doit, not the page.
- `/healthz` gives `"doit":"(0, 37, 0)"`, the tuple that `doit.__version__` is; the documents give no form for it.
- The states that the trial dodo file cannot reach were reached on `DodoCtl-copy-3` with a probe dodo file in its `probe/`; the `doc` can name these snapshots in the column `Reached in the scan by`.

checkpoints/imp-app/261213.1/step_4.yaml

## 4 doc - run 261213.1, 2026-12-13

```
/imp-app
apps/DodoCtl
doc
```

**Summary**: covered 1 update round (`update 2`) and no hand edit; wrote 14 sections of the design pair (2.1, 2.2, 2.6, 2.7, 2.8, 2.9, 2.10, 3.3, 3.4, 3.5, 4.1, 4.2, 4.5, 4.6, and the six embedded views) and 2 sections of the wireframe pair (4, 6); `check_rsdc.py --c4` gives PASS, 51 passed, 0 failed, 2 warnings that the documents carried before (rule 41 `Peer run record`, rule 25 `Run`), and its STE check gives PASS, with word warnings that stay in quoted test names and in the terms of the app; no code file changed; Structurizr local is left running at http://127.0.0.1:8080/, PID 71836.

| Change | From | Written into | Cost or alternative |
| --- | --- | --- | --- |
| `app.js`, `server.js`: Express replaced with `node:http`; `package.json`, `package-lock.json`, `node_modules/` removed | update 2 | RSDC 2.9 (404 as JSON, paths outside `public/`, a body that is not JSON), 2.10 (a plain handler, no promise, standard library only), 3.3, 3.4 Server and App (steps 3 and 13 new), 3.5, 4.2; the views `Containers`, `Components-*` (`Node.js`, no `Express`) | the app now does the routes, the JSON body and the files of `public/` itself; a 404 is JSON, not the HTML page of `express`; a shim that kept the Express interface was rejected before this cycle (Task 252) |
| `app.js`, `start.cmd`, `README.txt`, `tests/app.test.js`, `tests/server.test.js`: `/healthz` and the fixed shape | update 2 | RSDC 2.9 `GET /healthz`, 3.5, 4.2 (how the tests run, and that the doit tests do not run without doit), 4.5 (20 of 21 rows proven), 4.6 (closes 2 defects); Wireframe 4 and 6 | the tests that run a task need a Python with doit on `PATH` |
| `app.config.json`, `server.js`: `serverPort` renamed to `port` | update 2 | RSDC 2.6 (with why, and what an app config with only `serverPort` gets), 2.7, 2.8, 3.3, 3.4, 4.5, 4.6 | each assembled app config with `serverPort` gets a port that the operating system selects, until Build app writes `port` |
| `app.js`, `app.config.json`: the field `python` in place of `../../.venv/bin` | update 2 | RSDC 2.1, 2.2, 2.6, 2.7, 2.10, 3.4, 3.5 (what is relocatable), 4.1 (`findPython`), 4.6 (closes the defect); C4 `Workspace venv` and its relationship | a relative `python` must be correct from the new directory of a copy; a `python` that is not there shows the error of the start, and no other Python takes its place |
| `build/build_app.py` (not changed): it still copies `package*.json` and requires `serverPort` | this doc | RSDC 4.6, a new defect | Task 252 Step 5 changes it |

**Checks**: `check_rsdc.py --tw` gives PASS, 0 failed, with 2 warnings that the twin carried before: rule 11 at lines 239 and 240, the shared lines of the template's twin, and rule 12, `input` and `list` translated where the English uses them in their general sense; the parity checks of the chinese skill give 0 failures for the design pair (2 warnings, the same lines 239 and 240) and for the wireframe pair.

**C4**: run 261213.2 of the c4 skill drew the whole model again (no previous doc gave a run); 0 elements added, removed or renamed, 0 relationships added or removed; descriptions and technologies changed for `Workspace venv`, `Node server`, `Server`, `App`, `App config` and the deployment nodes `Node.js` and `Python`.

checkpoints/imp-app/261213.1/step_7.yaml
