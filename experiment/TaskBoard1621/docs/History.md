# TaskBoard1621 History

## 1 vibe - run 261203.1, 2026-12-03

```
/imp-app
experiment/TaskBoard1621
vibe
Read dashboard/task-summary.md of this workspace and show each task as one row, with its number, its title and its status.
```

TaskBoard1621 shows the tasks of the workspace as a table, one row for each task of the table of all tasks in `dashboard/task-summary.md`, with its number, its title and its status; `node server.js` starts it on `http://127.0.0.1:8621/`; this is round 1.

| Asked | Changed | Unit test | Proof |
| --- | --- | --- | --- |
| Read dashboard/task-summary.md of this workspace and show each task as one row, with its number, its title and its status. | `app.config.json` (new key `summaryFile`), `scripts/tasks.py`, `app.js`, `server.js`, `public/index.html`, `public/app.css`, `public/page.js`, `start.cmd`, `README.txt` | `tests/test_tasks.py` (7 cases: only the section 所有 Task is read, each row has number, title and status, unknown status, missing file, unknown op, the kernel over stdin); `tests/server.test.js` (6 cases: guarded listen, config, `/healthz`, relative addresses, `/api/tasks` relays the rows of a summary file set by config, 405 and 404) | `GET /api/tasks` gave `"count": 295`, first row `{"number": "212", ..., "status": "✅", "statusLabel": "完成"}`, last row `{"number": "1", ...}`; the section 所有 Task of the file has 295 rows. `GET /` gave 200. `createApp()` called with no port bound answered `/healthz` with 200. The test runner: 13 pass, 0 fail. |

**Open**: none; the summary file path is the app config key `summaryFile`, relative to the app dir, and the browser cannot give a different file.
The page has not been looked at in a browser: no **test** has run.

checkpoints/imp-app/261203.1/step_1.yaml

## 2 reverse - run 261203.1, 2026-12-03

```
/imp-app
experiment/TaskBoard1621
reverse
```

Four documents written, naming 4 components; the scan gave 3 findings and 1 defect; no code changed; Structurizr local is left running at http://127.0.0.1:8080/, PID 11111.

Documents: [TaskBoard1621-RSDC.md](TaskBoard1621-RSDC.md) and [TaskBoard1621-RSDC-tw.md](TaskBoard1621-RSDC-tw.md), matched on 45 headings and 756 lines; [Wireframe.md](Wireframe.md) and [Wireframe-tw.md](Wireframe-tw.md), matched on 8 headings and 61 lines.

| Component | File | Obligations |
| --- | --- | --- |
| Index | `public/index.html`, `public/page.js` | addresses relative to the page (*not verified*); one row for each task, and the message of a refusal with no table (*not verified*) |
| Server | `server.js` | starts nothing when a program requires it (*not verified*; `createApp()` with no port bound is quoted in entry 1) |
| App | `app.js` | relays the rows of the task summary that the app config gives, and refuses a different method (`"count": 295` quoted in entry 1; the tests *not verified*); `/healthz` (*not verified*) |
| Tasks | `scripts/tasks.py` | reads only the section 所有 Task (*not verified*); status names (*not verified*); refusals for a missing file and an unknown operation (*not verified*) |

| Asked for | What the code does | Recorded as |
| --- | --- | --- |
| 1 vibe: show each task as one row, with its number, its title and its status | reads only the table of the section `## 3. 所有 Task`; the other tables of the file are skipped | RSDC 2.7 The rows of the tasks |
| — | each row also gives the name of the status icon, from the legend | RSDC 2.5, 2.7, 1.4 Status in words |
| — | the page writes the number of the rows below the table | RSDC 2.8 |

The defect: a missing field of `app.config.json` gets no message (RSDC 4.6).
The wireframe scan reached the states Rows and Refusal; the Refusal state was reached on a copy whose `summaryFile` names no file.

checkpoints/imp-app/261203.1/step_2.yaml

## 3 update - run 261203.1, 2026-12-03

```
/imp-app
experiment/TaskBoard1621
update
Add a filter by status above the table.
```

1 requirement; this run closed **reverse** for this app dir; no draft of the C4 model, because the filter stays in the page and changes no component or relationship; the app dir itself has not been served; the app documents lag the code until **doc**.

| Asked | Lands in | Code | Unit test | Proved by | Undoes |
| --- | --- | --- | --- | --- | --- |
| Add a filter by status above the table. | RSDC 2.8 (the count of shown and all rows), 3.3 Index, 3.4 Index, 3.6 (new capability Filter by status), 4.1, 4.5; Wireframe 1 (`[Select]` Status above the table), 3 (state Filtered) | `public/index.html`, `public/page.js`, `public/app.css` | `the filter keeps only the rows of the selected status, and the empty selection keeps all` and `the page has the status filter above the table` in `tests/server.test.js` | the test runner on the copy `TaskBoard1621-copy-1`: 15 pass, 0 fail; on the copy, `GET /` holds `statusFilter` and `GET /page.js` holds `filterRows`; the page of the copy showed `The task summary file cannot be read.`, because its `summaryFile` is relative to the app dir, so the filter was not seen on rows in a browser | — |

checkpoints/imp-app/261203.1/step_3.yaml

## 4 update - run 261203.1, 2026-12-03

```
/imp-app
experiment/TaskBoard1621
update
Show the number of tasks of each status above the table.
```

1 requirement; **reverse** was already closed by entry 3; no draft of the C4 model, because the count is one more field of the answer of the kernel and changes no component or relationship; the app dir itself has not been served; the app documents lag the code until **doc**.

| Asked | Lands in | Code | Unit test | Proved by | Undoes |
| --- | --- | --- | --- | --- | --- |
| Show the number of tasks of each status above the table. | RSDC 2.5 (the outcome field `counts`), 2.7 (the counts of the rows), 2.8, 3.3 Index and Tasks, 3.4 Index and Tasks, 3.6, 4.5; Wireframe 1 (the list of counts above the filter), 3 (the state Rows) | `scripts/tasks.py`, `public/index.html`, `public/page.js`, `public/app.css` | `CountByStatusTest` (2 cases) and `test_kernel_over_stdin` in `tests/test_tasks.py`; `the number of tasks of each status is shown above the table, escaped` and `api/tasks relays the kernel rows for a summary file set by config` in `tests/server.test.js` | the test runner on the copy `TaskBoard1621-copy-2`: 18 pass, 0 fail; the kernel of the copy on the task summary of the workspace gave `count 295` and `counts` ✅ 277, ⬜ 12, 🔄 1, ⊘ 5; the copy itself answered `no_summary`, because its `summaryFile` is relative to the app dir | — |

checkpoints/imp-app/261203.1/step_3.yaml

## 5 test - run 261203.1, 2026-12-03

```
/imp-app
experiment/TaskBoard1621
test
```

18 unit tests pass and 0 fail; every component has a test; the UI test was driven in Chromium through playwright-cli 0.1.7 at 1280 by 720; 3 defects came out; the next command is **update** to fix the page, then **doc**.

| Test | Component | Result |
| --- | --- | --- |
| 7 cases of `test_tasks.py` before the cycle, and `CountByStatusTest` (2 cases) | Tasks | pass |
| `requiring server.js starts nothing` | Server | pass |
| `the app config gives a port and a summary file`, `healthz says what the app resolved`, `api/tasks relays the kernel rows for a summary file set by config`, `api/tasks refuses a POST and an unknown route is 404` | App | pass |
| `the page uses addresses relative to itself`, `the filter keeps only the rows of the selected status, and the empty selection keeps all`, `the page has the status filter above the table`, `the number of tasks of each status is shown above the table, escaped` | Index | pass |

| Interaction | Expected | Observed | Verdict |
| --- | --- | --- | --- |
| open `/` | Wireframe 3 Rows: the table with one row for each task, and the count | 295 rows; `共 295 個 task。`; above the table a list `✅ 完成：277`, `⬜ 尚未開始：12`, `🔄 進行中：1`, `⊘ 取消：5` and a select `Status` with `全部` and the 4 statuses | the rows pass; the list and the select are not in the wireframe |
| select `⬜ 尚未開始` in `Status` | the history, entry 3: only the rows of that status | 12 rows, all `⬜ 尚未開始`; `顯示 12 個，共 295 個 task。` | pass |
| select `全部` again | all the rows | `295 / 共 295 個 task。` | pass |
| open `/` on a copy whose `summaryFile` names no file | Wireframe 3 Refusal: the message; the table and the count hidden | `The task summary file cannot be read.`; no table, no count; an empty `list` is still in the page | defect |
| the addresses the page loads | only the server origin | `http://127.0.0.1:8621/app.css`, `http://127.0.0.1:8621/page.js`, `./api/tasks`; the one console error is the 404 of `/favicon.ico` that the browser asks for itself | pass |

**Defects**:

- The list of the counts of each status is on the page and not in Wireframe 1: the page is what was asked in entry 4, so the **doc** after it must add it to the wireframe pair.
- The select `Status` and its state Filtered are on the page and not in Wireframe 1 and 3: the **doc** must add them, as entry 3 landed them.
- In the Refusal state the empty list `#statusCounts` is still shown: `#statusCounts { display: flex }` in `public/app.css` overrides its `hidden` attribute, so it is shown before the rows arrive and after a refusal; an **update** must fix the page, and the **doc** after it records the list as hidden until the rows arrive.

**Notes**: the app dir was served for the first time since entry 2; `/healthz` answered `"ok":true` and `"summaryFound":true`; the server is left running at http://127.0.0.1:8621, PID 14843.

checkpoints/imp-app/261203.1/step_4.yaml

## 6 doc - run 261203.1, 2026-12-03

```
/imp-app
experiment/TaskBoard1621
doc
```

It covered 2 **update** rounds (entries 3 and 4) and no hand edit; it wrote 12 sections of the design pair (1.2, 1.3, 1.4, 2.5, 2.7, 2.8, 2.11, 3.3, 3.4, 3.6, 4.5, 4.6) and 4 chapters of the wireframe pair (1, 3, 5, 6); the RSDC check with the C4 model gave `PASS - 51 passed, 0 failed, 0 warnings`, its STE check PASS with 60 word warnings that stay; no code file changed; Structurizr local is left running at http://127.0.0.1:8080/, PID 11111.

| Change | From | Written into | Cost or alternative |
| --- | --- | --- | --- |
| `public/index.html`, `public/page.js`, `public/app.css`, `tests/server.test.js`: the filter Status | entry 3 | RSDC 1.2, 1.3, 1.4 Status at a glance, 2.8, 3.3 Index, 3.4 Index, 3.6, 4.5; Wireframe 1, 3 Filtered, 5 | the filter stays in the page and calls no route, so it has no dynamic view; it does not change the counts |
| `scripts/tasks.py`, `public/index.html`, `public/page.js`, `public/app.css`, `tests/test_tasks.py`, `tests/server.test.js`: the counts of each status | entry 4 | RSDC 2.5 `counts`, 2.7 The number of the tasks of each status, 2.8, 2.11, 3.3 Tasks, 3.4 Tasks and Index, 3.6, 4.5; Wireframe 1, 3 Rows | the kernel counts, not the page, so a different caller gets the same counts; the counts are for all the tasks, whatever the filter |
| the empty list of the counts shows in the Refusal state | entry 5 | RSDC 4.6; Wireframe 3 Refusal, 6 | recorded as a defect: an **update** must fix `public/app.css` |

checkpoints/imp-app/261203.1/step_7.yaml
