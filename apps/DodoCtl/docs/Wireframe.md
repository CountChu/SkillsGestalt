# DodoCtl - Wireframe

- **App**: DodoCtl
- **Page**: `/`, served by `public/index.html`
- **Scanned**: 2026-12-13, in Chromium through `playwright-cli`, at 1280 by 720
- **Authority**: any page disagreeing with this inventory is what changes.

The scan ran on a throwaway copy of the app, with its trial app config: `tests/fixtures/dodo.py`, with the offered tasks `hello` and `after`, where `after` requires `hello`.
Each of the two tasks has one action, `echo hello from doit` and `echo after`.
The copy ran two times: first with a Python that has doit, for `Pass`, `Blocked` and Run anyway, and then with a Python that has no doit, for `Fail` and a prerequisite that failed.
Below, `{title}` is the `title` of the app config, `DodoCtl` in the scan.
The states that the trial dodo file cannot reach are marked as not reached; the scan of 2026-10-07 and 2026-12-04, at `git show 8c3a2e91:apps/DodoCtl/docs/Wireframe.md`, reached them on probe dodo files.

# 1 Page structure

- `[Panel]` the page — one column, from the heading down · required: yes
  - `[Heading]` `{title} — dodo.py` — the title of the app config, and the base name of the dodo file of the page, from the `file` of the address when it is configured, else the first configured file · required: yes.
    The browser title is `{title}`.
  - `[Panel]` the tree tools — two buttons above the tree, disabled until the tree shows · required: yes
    - `[Button]` `Expand all` — opens each node that can open, and runs no task · required: yes
    - `[Button]` `Collapse all` — closes each node, and leaves each status as it is · required: yes
  - `[Panel]` the tree — `Loading tasks...` before the first answer, then one list of the top-level nodes · required: yes
    - `[Panel]` a task node — one row, then its log and its input row, then its children when it opens · required: yes
      - `[Button]` `▾` or `▸` — opens or closes the node; a node that cannot open has a spacer at this place, so the labels line up · required: yes
      - `[Text]` `dep` — on a dependency only · required: yes
      - `[Text]` `{file} ›` — on a task of a dodo file that is not the file of the page · required: yes
      - `[Text]` the task name, without `task_` · required: yes
      - `[Button]` `Run` — runs the task; disabled while its run target runs · required: yes
      - `[Status]` `—`, `Running`, `Pass`, `Fail` or `Blocked`, directly after Run · required: yes
      - `[Button]` `Run anyway` — on a task node only, shown only while its run target is `Blocked` · required: yes
      - `[Button]` `Log` — opens or closes the log of the node · required: yes
      - `[Panel]` the log — stdout as text, stderr in a different color; hidden until a run or `Log` opens it · required: yes
      - `[Panel]` the input row — hidden except during a run of its run target · required: yes
        - `[Input]` placeholder `Press Enter to send input...` — Enter sends the line, and clears the field · required: yes
        - `[Button]` `Send` — the same as Enter · required: yes
    - `[Panel]` an action node — below its task, after the dependencies · required: yes
      - `[Text]` the index of the action, from 1, and its text: the command as written, or the name of a Python function with `()`; a text that does not fit ends in an ellipsis, and its tooltip has all of it · required: yes
      - `[Button]` `Run`, `[Status]`, `[Button]` `Log`, the log and the input row — as on a task node, for that one action · required: yes
    - `[Panel]` a sole action — an action that is the only child of its task and does not open: the index and the text only, with no Run, no status, no log and no input row · required: yes
    - `[Panel]` a leaf that does not run — a task that is not offered, or that is also above itself: the name, then `not offered` or `cycle`, with no Run · required: yes

In the scan, `hello` and `after` each opened one level, and each showed its one action as a sole action: `1 echo hello from doit` and `1 echo after`.

# 2 Tables

The page has no table.

# 3 Visibility states

| State | What it shows | What makes it appear | Reached in the scan by |
|-------|---------------|----------------------|------------------------|
| Loading | the heading `DodoCtl`, the two tools disabled, `Loading tasks...` | the page before the first answer | not reached: it ends at the first answer; the scan of 2026-10-07 read it from the page without its script |
| Listed | `DodoCtl — dodo.py`, the tools enabled, `hello` and `after` open one level, each status `—` | the task list comes back | opening `/` (`reverse-1-load.yaml`) |
| File parameter | the tree of the first configured file, and its name in the heading | `?file=` with a file that the app config does not name | opening `/?file=nope.py`: the heading stayed `DodoCtl — dodo.py` |
| Blocked, no run | `after` `Blocked`, `Run anyway` shown, the log `Not run - a prerequisite is not met:`, `hello has no run on record`, `Run anyway runs it regardless.` | Run on a task with a prerequisite that is not met | Run on `after` with an empty run record (`reverse-1-blocked.yaml`) |
| Run anyway | `after` `Pass`, `Run anyway` hidden again, the log `.  after` and `after` | Run anyway on a blocked task | Run anyway on `after` (`reverse-1-runanyway.yaml`) |
| Pass | the status `Pass`, the log open with `.  hello` and `hello from doit`, no input row | a run that doit ends with exit code 0 | Run on `hello`, then Run on `after` (`reverse-1-pass.yaml`) |
| Fail | the status `Fail`, the log open with the traceback on stderr | a run that ends with a different exit code | Run on `hello` with a Python that has no doit: `ModuleNotFoundError: No module named 'doit'` (`reverse-1-fail.yaml`) |
| Blocked, failed | `after` `Blocked`, the log `hello failed at 2026-12-13 01:07` | Run on a task whose prerequisite failed | Run on `after` after the `Fail` of `hello` (`reverse-1-blocked-failed.yaml`) |
| Log closed | the log of the node hidden | `Log` on a node with an open log | `Log` on `hello` |
| All collapsed | each toggle `▸`, only the top-level rows, each status as it was | `Collapse all` | `Collapse all` (`reverse-1-collapsed.yaml`) |
| All expanded | each toggle `▾`, and no run request | `Expand all` | not reached: the trial tasks have nothing below their sole actions |
| Running | each node of the run target `Running`, Run disabled, the input row shown | Run, until `done` comes | not reached: each trial task ends in less time than a snapshot takes |
| Dependency open | a `dep` node with its dependencies and actions below it | opening a dependency | not reached: the trial tasks have no `task_dep` |
| Nested call open | below an action that is one doit command, the tasks that it names, with `{file} ›` | opening such an action | not reached: the trial tasks have no nested call |
| Not offered | a leaf with `not offered` | a dependency or a called task that the app config does not offer | not reached: the trial tasks have no dependency |
| Cycle | a leaf with `cycle` | a task that is also above itself | not reached: the trial tasks have no dependency |
| Action run alone | an action node `Pass` or `Fail` with only its output; its task stays `—` | Run on an action node | not reached: each trial action is a sole action, which has no Run |
| Followed from above | each run target below a run shows `Running` when the run gets to it, then `Pass` or `Fail`; it shows one line that names the run, and the output stays in the log of the run | a run with dependencies or nested calls | not reached: the trial tasks have nothing below them |
| Input sent | the line goes to the stdin of the task, and the field is cleared | Enter or `Send` during a run | not reached: no trial task waits for input |
| Database in use | one more stderr line that names the doit database file | `DatabaseException` on stderr | not reached: each run has its own database file |

# 4 Other pages

- `/healthz` — status 200, JSON with what the app found when it started: `"ok":true`, `title`, `port`, `root`, `configPath`, `doDoFiles`, `peerApps`, and `python` with `configured`, `cmd`, `from`, `venv`, `version`, `doit` and `error`, then `node`, `assembledAt` and `preparedAt`.
  The browser shows it as plain text.
- A path that `public/` does not have, for example `/nope` — status 404, JSON `{"error":"Not found"}`.
- `/api/tasks?file=x` — status 400, `{"error":"Invalid dodo file"}`.
- `POST /api/run/bad name` — status 400, `{"error":"Invalid task name"}`.
- `POST /api/input/hello` with no run — status 404, `{"error":"No running process for this task"}`.
- `/favicon.ico` — status 404, JSON `{"error":"Not found"}`; the browser asks for it, and it is not a defect of the page.

# 5 What the page must not contain

- Nothing loaded from outside the app's own origin — no CDN script, no remote stylesheet, no web font, no tracking pixel.
  The page has no `src` or `href` attribute, and its style and script are in `public/index.html`.
- No file switcher and no link: the page shows one dodo file, the one of its address, and a different file shows only as the `{file} ›` of a node below a nested call.
- No Run on a sole action: the Run of its task does the same work.
- No control that changes the app config, a dodo file or the run record.
- No markup from the output of a task: the log shows it as text.

# 6 Defects

| Defect | Where | Observed | Which document must change |
|--------|-------|----------|----------------------------|
| The input row shows for each run, on each node of its run target, also for a task that reads no input | the input row | seen on 2026-10-07 on probe dodo files; not reached in this scan | the RSDC (4.6) |
| The script of the page tells that it does not read `file`, but it reads it | the comment above `currentFile` in `public/index.html` | the code reads `file` and uses a configured file | the RSDC (4.6) |
