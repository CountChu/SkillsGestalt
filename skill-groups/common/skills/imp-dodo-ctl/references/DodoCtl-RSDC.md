# DodoCtl — RSDC

The design of record for DodoCtl, the control surface for the dodo tasks of one workspace.
Each workspace assembles its own, under the name its config gives (2.2): InvForgeCtl in InvestForge, InvTradeCtl in InvestTrade, InvFeedCtl in InvestFeed.
DodoCtl began as InvCtl, the control surface of InvestForge.
Any implementation disagreeing with this document is what changes.

This document grew out of the hand-written `RSDC.md` that lived in the app's own directory and carried Requirements and Specification only.
Its content is preserved below; sections 1.4, 2.3 onward, 3 and 4 were derived from the source, and where the two disagreed the source was taken as what the app *is*.

---

# 1 Requirements

## 1.1 The problem

`dodo.py` and `task.py` hold the workspace's automation — crawls, reports, dashboard uploads, signal generation.
Running one means a terminal, the right virtual environment, the right working directory, and remembering the task's name.
Watching it means staring at scrollback, and answering a task that pauses for a keypress means finding that terminal again.

What is missing is not a way to run the tasks.
It is a way to see which ones exist, start one without assembling a command line, and read its output while it runs.

## 1.2 Who has it

The analyst running this workspace, on one machine.
The server binds a local port and every task it starts runs as that user, with that user's filesystem.
There is no second user, and nothing about this app is safe to expose beyond the machine it runs on.

## 1.3 What this replaces

A terminal, `source .venv/bin/activate`, `cd apps/Inv`, and `doit <task>` typed from memory — together with the habit of keeping one terminal per long-running task.

## 1.4 Done

- The UI shows the tasks of a dodo file as a tree, its top level in the order the configuration names them.
- A task's dependencies and actions are its children.
  A task contained in another — a dependency, or a task an action starts by calling `doit` — expands into its own children in turn, even when it lives in another dodo file.
- Each task, and each action, shows a status: idle, Running, **Pass** or **Fail**.
  While a run is in flight, each task and action beneath it shows as running when the run reaches it, and as passed or failed when it is done.
- Starting a task is one click, and so is starting any one of its actions on its own — except an action that is all its task does, which the task's own click already starts.
  The output appears as it is produced rather than at the end.
- A task that pauses for input can be answered from the page, and the log follows the new output.
- The page shows one dodo file: the configured one its address names, or else the first the configuration names.
  Any other configured file is reached through it, where one of its tasks starts a task of that file.
- Two tasks can run at once without their run databases colliding.
- A task can name the tasks that must pass before it, in its own file or in another, even one that another DodoCtl runs.
  Clicking Run on a task whose prerequisite is running, last failed, has not passed today, or passed before a task up its chain passed again refuses the run, says which prerequisite and why, and offers to run it anyway.

---

# 2 Specification

## 2.1 Starting the app

    cd apps/InvForgeCtl
    node server.js

It binds the port named by `serverPort` in the app config (2.2) — **3200** for InvForgeCtl — and logs

    {title} running at http://localhost:{serverPort}

Changing the port is a config edit and a restart.

Loading the app without starting it must be possible: requiring the entry file binds nothing.
The server starts only when the entry file is run directly.

The app requires its dependencies to be installed (4.1).
It is not runnable from a bare copy of its own directory.

## 2.2 The app config

`app.config.json`, beside the entry file, is the **only** file the app reads for settings.
It carries three keys, and two optional ones (2.12):

```
{
  "title": "InvForgeCtl",
  "serverPort": 3200,
  "peerApps": ["../../../InvestTrade/apps/InvTradeCtl"],
  "doDoFiles": [
    { "path": "../Inv/dodo.py", "tasks": ["task_init", "task_d_0", "..."],
      "requires": { "task_d_6": [{ "file": "../../../InvestTrade/apps/control/dodo.py", "task": "task_d_6" }] } },
    { "path": "../Inv/task.py", "tasks": ["task_pull_news", "..."] }
  ]
}
```

- `title` is the name of this app in its workspace — `InvForgeCtl`, `InvTradeCtl`, `InvFeedCtl`.
  The page shows it in its title and heading (2.9), and the entry file in its startup line (2.1).
- `serverPort` is the port the entry file binds (2.1).
  The handler never reads it.
- `path` is resolved relative to the app's own directory.
- The **first** entry is the page's file when its address names no configured file (2.9), and the default for a request that names no file.
  Every other entry is the page's file when its address names it, and is otherwise shown only where the tree contains one of its tasks.
- `tasks` is an allow-list **and** an ordering: only the tasks named here are offered, and they appear in this order rather than the order the dodo file defines them.
  A name here that the dodo file does not define is dropped silently.
- A `path` the page asks for that is not in this list is refused (2.4).
- `requires`, optional on an entry, names the prerequisites of a task of that file: the task's name, as in `tasks`, to a list of prerequisites.
  A prerequisite is a task name of the same file, or `{ file, task }` for a task of any dodo file, `file` relative to the app's own directory.
  2.12 says what a prerequisite does.
- `peerApps`, optional, lists the directories of other DodoCtl apps, relative to the app's own directory, whose run records count as well as this app's (2.12).

The file is read **once, at startup**.
Editing it requires a restart.

The file is also read by another app in this workspace, which takes `doDoFiles` from it to draw the task data flow.
JSON is valid YAML, so a YAML reader loads it unchanged; renaming a key, or moving the file, breaks that reader as well as this app.

## 2.3 Interpreter resolution

The server is normally started from a terminal where the workspace virtual environment is not active, and on macOS a bare `python` does not exist.
So the interpreters are resolved by the app rather than inherited:

- `../../.venv/bin`, the workspace virtual environment two levels above the app dir, such as `apps/InvForgeCtl`, is searched first when it exists, then each entry of `PATH`.
- `python3`, then `python`, is taken as the Python.
  It is the only interpreter the app starts:
  every run reaches doit through that Python's own `doit` package (2.5), so no `doit` executable is resolved.
- If none is found, the first candidate name is used unchanged, so the failure surfaces as a spawn error the page can show (2.4, 2.5) rather than as a silent wrong interpreter.

Every child is given an environment with `VIRTUAL_ENV` set and the virtual environment's `bin` **prepended** to `PATH`, so a `python ...` or `doit -f ...` written inside a task's own actions resolves to the same environment the server chose.
Every child is also given `PYTHONUNBUFFERED=1`, with or without the virtual environment, so every Python a task starts — a nested `doit` included — writes its output at once; the page reads a nested task's start from that output (2.9).

## 2.4 Listing the tasks

`GET /api/tasks?file={path}` returns the tasks of one dodo file.

The dodo file is not parsed as text.
A Python child imports it as a module, calls every `task_*` function, and prints one JSON object per task carrying its `name` (with `task_` stripped), its `actions`, and its `task_dep`.
The result is then filtered and ordered by the `tasks` list of 2.2.

`actions` lists **every** action the task function returns, in its own order, so an action's position in the list is the index doit gives it — the index a run of that one action names (2.5).
Each is an object:

```
{ "kind": "cmd", "text": "doit -f task.py crawl_1",
  "invokes": { "file": "../Inv/task.py", "as": "task.py", "tasks": ["crawl_1"] } }
{ "kind": "python", "text": "upload_dashboard" }
```

- `kind` is `cmd` for a string action, or for a list of strings, which doit runs without a shell and the parser shows joined.
  It is `python` for anything else — a callable, or a tuple whose first item is one.
  `text` is the command, or the callable's name.
- `invokes` is present only on a `cmd` action that is one `doit` call and nothing else: the word `doit`, optionally `run`, optionally `-f` or `--file` and a file, then one or more task names matching the pattern of 2.5.
  Any other option, any shell operator, or no task name, and the action is not recognised.
  The file — `dodo.py` when none is given — is resolved against the dodo file's own directory, which is where doit runs it.
  - `file` is the configured `path` (2.2) of the file the call resolves to, or `null` when that file is not a configured one.
    The match is made by the server on the resolved path; the file is never read to find out, so an unconfigured file stays unread (4.2).
  - `as` is the file as the action writes it; `tasks` are the names it calls, in order.
- Recognising a call is for showing what an action contains (2.9).
  It changes nothing about how the action runs (3.1).

**Importing a dodo file executes its module-level code.**
This is what allows actions and dependencies to be reported exactly as `doit` would see them, and it is the reason a dodo file is trusted input — see 4.2.

Outcomes:

| Condition | Answer |
|---|---|
| `file` is not a configured `path` | `400` `{ error: "Invalid dodo file" }` |
| the Python cannot be spawned | `500` `{ error: "Cannot run {python}: {message}" }` |
| the import or call fails | `500` `{ error: {stderr} }` |
| the child prints unparsable output | `500` `{ error: "Invalid JSON from parser" }` |
| otherwise | `200` with the filtered, ordered task list |

Each of these answers exactly once: a failed spawn emits `error` **and** `close`, and the second must not write to a response the first already sent.

## 2.5 Running a task

`POST /api/run/{task}?file={path}` starts one task and streams its output.
`POST /api/run/{task}?file={path}&action={n}` starts one of its actions instead.

- `{task}` must match `^[a-zA-Z0-9_-]+$`.
  This is the guard that keeps a task name from becoming shell or argument injection, and it is checked before anything is spawned.
- `{n}`, when given, must match `^[0-9]+$`.
  Otherwise the answer is `400` `{ error: "Invalid action index" }`, also before anything is spawned.
- `file` selects the dodo file, validated as in 2.4.
- For a whole task, the prerequisites of 2.12 are checked before anything is spawned.
  When one is not met, the answer is `409` `{ error: "Prerequisites not met", unmet: [{ file, task, reason }] }` and nothing runs.
  `force=1` skips the check: the request runs the task anyway.
  An action run alone is never checked.
- For a whole task, the resolved Python (2.3) imports the dodo file in its own directory — that directory first on `sys.path`, where doit's own loader puts it — and runs the task through doit's API.
  `ModuleTaskLoader` loads every task of the file as the command line would, `--db-file` (2.7) names the database, and doit runs the task with its dependencies.
  Before anything runs, each loaded task and each of its actions is wrapped so that it reports when it starts and how it ends (the `progress` frame below).
  The wrapping calls the original and changes nothing about how it runs.
- For one action, the resolved Python (2.3) imports the dodo file the same way, calls the task's function, takes action `{n}` of what it returns, and hands `doit` a task of that one action under the same name, through doit's own API.
  The task carries the dodo file's `DOIT_CONFIG`, the task's own `verbosity`, and the action's own database (2.7).
  doit runs the action exactly as it would inside the whole task — a string through the shell in the dodo file's directory, a callable by calling it — and decides the verdict.
  Nothing else of the task comes along: no `task_dep`, no other action, no up-to-date check.
- The action is read from the dodo file, never from the request: the browser names an index, not a command (4.2).
  An index the task does not have, or a task the file does not define, ends the run with a `stderr` frame naming it and a `done` of `Fail`.

The response is an event stream — `text/event-stream`, `Cache-Control: no-cache` — carrying one JSON frame per line:

| Frame | Meaning |
|---|---|
| `{ type: "stdout", text }` | a chunk of the task's standard output |
| `{ type: "stderr", text }` | a chunk of its standard error |
| `{ type: "progress", task, action?, state }` | a whole-task run only: a task of the run's file, or one of its actions, has started (`state` `start`) or ended (`pass` or `fail`) |
| `{ type: "procs", commands }` | the command lines of the processes under the run's child, read about once a second; sent only when they change |
| `{ type: "done", status, code }` | the run finished; `status` is `Pass` when the exit code is 0, else `Fail` |

Python runs unbuffered (`-u`), so doit's own lines — `.  task` — arrive as they are written.

Progress travels on a fourth pipe of the child, never in its output, so nothing a task prints can be taken for it.
The server reads that pipe line by line and keeps a line only when `task` matches the pattern above, `action`, when present, is a whole number, and `state` is one of the three; anything else is dropped.
The actions' own processes do not inherit the pipe.
A task that an action starts through a nested `doit` call runs in that call's own process and reports nothing; only the action that made the call does.

While a run lasts, the server reads the process list with `ps` about once a second, keeps every process below the run's child, at any depth, and sends their command lines as a `procs` frame when the set changes.
This is what shows an action that prints nothing and starts no `doit`: doit starts each string action as a process whose command line is the action's own words.

The stream is closed by the server after `done`, and exactly one `done` is sent: a spawn error emits `error` then `close`, and only the first of the two finishes the stream.

When the client disconnects, the child is killed.
A page closed mid-run does not leave the task running.

**A `DatabaseException` in the child's stderr is annotated.**
The app appends a plain-language line naming the colliding database file and saying that `doit` allows one process per database.
This is here because the failure is otherwise unreadable, and its cause — a nested `doit -f ...` inside a task's own actions using the default database — is invisible from the page.

## 2.6 Answering a task that waits

`POST /api/input/{task}` with `{ "text": "..." }` writes to the running child's stdin.
`POST /api/input/{task}?action={n}` writes to the child of a run of that one action.

- `{task}` is validated as in 2.5, and so is `{n}`.
- With no running child for that name: `404` `{ error: "No running process for this task" }`.
- With no `text`, a newline is sent — which is what "press any key to continue" wants.

Running children are held in a map keyed by task name: `{task}` for a whole task, `{task}#{n}` for one action.
One consequence is specified rather than hidden: **the key is the task name, not the run**, so the same task, or the same action, cannot be run twice concurrently without the second child replacing the first in that map.
Different tasks run concurrently without interfering, and so do a task and one of its own actions, or two actions of one task.
The key does not carry the file either, so two configured files defining the same task name would share keys.

## 2.7 The run database

`doit` keeps its state in a database file and its backend allows **one process at a time**.
A second process opening the same file dies with
`DatabaseException: [Errno 35] Resource temporarily unavailable`.

So every task is given its own database file, `.doit-db/{dodo-basename}-{task}.db`, and every action run on its own is given another, `.doit-db/{dodo-basename}-{task}-action{n}.db`, both created under the app directory.
Two runs started from the page therefore never contend — two tasks, a task and one of its actions, or two actions — and neither does a task whose actions invoke `doit` again.
The directory gains one file for each task or action ever run.
It also holds the run record, `records.json` (2.12).

A task reached by expanding the tree (2.9) is run as itself, from its own file and with its own database.
It is not run through the action that contains it, whose nested `doit` call uses the default database of its own directory (2.5).

No task in this configuration uses `file_dep` or `targets`, so the database holds no state worth sharing between tasks.
That is the condition under which splitting the database is safe, and it is the thing to re-check before adding a task that does use them.

`.doit-db/` is **data**, not a build product.
It is created by the app and never overwritten by assembly.

## 2.8 Endpoints

| Request | Answer |
|---|---|
| `GET /` and the page's files | the page, served as static files |
| `GET /api/dodo-files` | the configured list of 2.2, verbatim |
| `GET /api/app` | `{ "title": ... }`, the `title` of 2.2 |
| `GET /api/tasks?file=` | the task list of 2.4 |
| `POST /api/run/{task}?file=&action=&force=` | the event stream of 2.5, or `409` for a prerequisite not met (2.12); `action` and `force` are optional |
| `POST /api/input/{task}?action=` | the stdin write of 2.6; `action` is optional |

## 2.9 The page

The page's element inventory is [Wireframe.md](Wireframe.md); it is not restated here.
What this section fixes is the behaviour behind it.

- The page's file is the configured entry whose `path` the `file` query parameter names, matched exactly.
  Any other value, or none, gives the first configured entry (2.2).
- The page's title is the `title` of 2.2, and the heading shows it and that file's basename.
  The heading is set only from the configured list, so it never names a file that is not configured (2.10).
- There is no file switcher.
  Another configured file appears only where the tree contains one of its tasks.
- The tasks are drawn as a **tree**.
  Its top level is the task list of 2.4, in that order.
- A task node's children are its dependencies, in `task_dep` order — doit runs them before the task's own actions — and then its actions, in order.
  An action node's children are the tasks its `invokes` names (2.4); an action without `invokes` is a leaf.
- A contained task — a dependency, or a task an action invokes — is looked up in the task list of its own file: the active file for a dependency, `invokes.file` for an invoked task.
  The page fetches a file's list from `/api/tasks` the first time one of its tasks is needed, and keeps it for the life of the page.
  - Only a task that list offers is drawn as a task node.
    A task the list does not offer, and every task of an `invokes` whose `file` is `null`, is drawn as a leaf marked as not offered, with no Run, and that file is never requested (2.2, 4.2).
  - A task already among its own ancestors is drawn as a leaf marked as a cycle, so a recursion in the dodo files cannot become one in the page.
- On load every top-level task is expanded one level, showing its dependencies and actions, and every contained task is collapsed.
  A node's toggle expands and collapses it; collapsing hides the children without discarding them.
  Which nodes are open is not kept across a reload.
- Above the tree, **Expand all** opens every node that can open, all the way down — a contained task included, its file's list fetched the first time it is needed — and stops at leaves, so a cycle or a task not offered ends it.
  **Collapse all** closes every node, the top level included.
  Neither runs anything, and neither changes the state of any run.
- Every task node and every action node can run, and each has its own Run, status, Log and input row.
  A task node runs the whole task (2.5); an action node runs that one action, in the file its task comes from.
- One action node cannot run: an action that is its task's **only child** and cannot open.
  It is drawn as its text alone — no Run, status, Log or input row — because running it alone would do what the task's own Run does.
  A task with dependencies is not this case: running its action alone skips them, so that action keeps its controls.
- A **run target** is a file, a task and, for an action, its index.
  Every node with the same run target shows the same run — the same status, the same log content, the same input row shown, the same disabled Run — including a node an expansion draws after the run began.
  This makes one run target one run on the page, as the key of 2.6 makes it one on the server.
- Starting a run disables Run on every node of its run target, sets their status to `Running`, clears their logs, opens the log of the node clicked, and shows their input rows.
- `done` sets the status to `Pass` or `Fail`, re-enables Run, and hides the input rows again.
  Every log stays as it is.
  A run whose request is refused, or whose stream ends without a `done`, ends `Fail`, with the refusal in its log.
- A whole task's run refused for its prerequisites (2.12) is not a failure: every node of its run target shows `Blocked`, its log lists each prerequisite not met with its reason, and Run is enabled again.
  While a target is `Blocked`, each of its task nodes shows **Run anyway**, which starts the run with `force=1`.
  An action node has no Run anyway, because an action run alone is never checked.
- A run reaches **below** the node it starts from.
  A task's run runs its dependencies and its actions; an action that calls `doit` runs the tasks it names; and each of those runs what lies below it in turn.
  The page shows each of them as the run reaches it:
  - When a run starts, every run target below it goes back to idle — status `—`, log empty — unless it is running on its own.
  - As a whole-task run reports a task or an action below it starting (2.5), that target shows `Running`, with Run disabled and no input row: input for the run goes through the node it was started from.
    As the run reports one ending, the target shows `Pass` or `Fail`.
    Whatever its state, a target below a run has a log of one line naming the run.
  - A task that an action invokes runs in the nested `doit` call's own process, which reports nothing, so it follows the action.
    It shows `Running` when the action starts.
    When the action passes, the task and everything below it show `Pass`.
    When the action fails, a task it invokes alone shows `Fail`; when it invokes several, they go back to idle, because the page cannot tell which of them failed.
    The tasks an action invokes follow an action run alone in the same way.
  - What runs below a nested call is read from the run's output as it arrives.
    Each `doit` prints `.  {task}` on a line of its own when a task of it starts.
    For such a line, the page looks for a running task that it follows through a nested call, the deepest first, and for the first of its actions that invokes that task.
    That action and the task it names show `Running`.
    The actions of the same task before it, up to the one that was running, show `Pass`, with everything below them, because a task runs its actions in order.
    An action that starts no `doit` prints no such line, so it keeps its state until the run ends.
  - A `procs` frame (2.5) shows the actions running anywhere below the run.
    A command line matches an action when its words, quotes removed, are the action's words, except that the first word of the action only has to begin the basename of the program; a Python that runs a script, such as `doit`, is read from the script.
    Only actions below the run are matched, and only those of a task that is running — the run's own task, or one already shown `Running` — so the same command in a task not reached yet is not taken for it.
    A matched action shows `Running`, and the actions of that task before it show `Pass`, with everything below them.
    An action that ends between two reads is not seen; it gets its verdict as before.
  - A failure below a nested call is read from the run's output.
    Each `doit` that fails prints `TaskFailed - taskid:{task}` (or `TaskError - taskid:{task}`) and then `Command failed: '{action}' returned {code}`, the action exactly as the dodo file wrote it.
    A pair names a task that failed and the action of it that failed.
    For a failed task that an action invokes, the page takes the pair whose task is that task and whose action is one of its actions.
    That action shows `Fail`; the actions before it show `Pass`, with everything below them; the actions after it stay idle.
    The tasks the failed action invokes are read the same way: the one that a pair names shows `Fail` and is followed down, and when none is named, the rule above applies.
    A failed task with no matching pair — a callable action, or output that does not show the line — keeps the rule above, and nothing below it is marked.
  - When the run ends `Pass`, anything below it not yet `Pass` is set to `Pass`.
    When it ends `Fail`, everything keeps what was reported: what passed before the failure stays `Pass`, what failed shows `Fail`, and what was never reached stays idle.
- What lies below is worked out from the task lists (2.4), not from what is drawn, so a node drawn later shows it too, and so does every node of the same run target anywhere in the tree.
  Only offered tasks of configured files are followed, each once.
  A `Pass` carried down means each of them ran and passed only while no task can be skipped as up to date — the condition 2.7 names.
- Output is appended as it arrives and every log of the run target is scrolled to the bottom each time, so a running node shows its newest line.
- Every address the page emits is written relative to the page — `./api/...`, never `/api/...` — so the page works wherever it is served (2.11).
- Every value from a task — its name, its actions, its output — is escaped before it reaches the page.
  Task output is arbitrary program output and is treated as such.

## 2.10 Known defects

Recorded because the scan found them, not because they are wanted:

2. **The input row is shown for every run**, on every node of its run target (2.9), not only for a task that asks for input, because nothing distinguishes a task that reads stdin from one that does not.
3. **A closed page leaves an action's own processes running.**
   When the client disconnects, the child is killed as 2.5 says — `doit`, or the Python of an action run — but a process an action started is not.
   The shell and what it runs are orphaned and run to their end, with nobody reading their output, so "a page closed mid-run does not leave the task running" holds for the child alone.
   Found on 2026-10-07 with a probe action `sleep 6`, for a whole task and for one action alike.

The numbers are kept so that a reference to one stays true.
Two defects are gone, both on 2026-10-07:

- **1, an unconfigured `file` named in the heading.**
  The heading was set from the `file` query parameter before the task request was made, so a refused file was announced as though it were open.
  It went with the file switcher on 2026-10-07.
  Since 2026-12-04 the page takes its file from its address again, but only a configured `path`, matched exactly, so a refused file is never named (2.9).
- **A dead `EventSource`**, constructed and closed in the run path before the `fetch` that actually streams the run, found by the first scan.
  It went when the run path was rewritten for the tree.

## 2.11 Mounting

The app publishes a handler that something other than its own server can call:
`createApp(options)` prepares the app once and returns the function that answers a request, with no port bound.
Everything the app reads — the config, the interpreter paths, the run database directory — is resolved when it prepares, and an unreadable config refuses there rather than on somebody's first request.

`options.root` names the directory the app is prepared from and defaults to the directory holding the handler.
It is resolved to an absolute path before anything is joined onto it:
the config, the dodo file paths, the virtual environment and `.doit-db/` are all derived from it, and a relative value would otherwise resolve them against whatever directory the caller happened to be in.
`options.configPath` overrides where the config is read from.

The handler answers paths relative to its own mount point.
A host that serves it under a prefix hands it requests with that prefix removed — which is what Express does for `use(prefix, handler)`.
Because the page addresses the server relative to itself (2.9), the same page works at `/` and under any such prefix.
A request for the prefix without its trailing slash is redirected to add one, so the page's relative addresses resolve under the prefix rather than beside it.

The entry file is the only thing that binds a port, and it does so only when run directly.

## 2.12 Prerequisites and the run record

A task can require other tasks to have passed first (2.2).
The app learns whether they have from its **run record**, `.doit-db/records.json`, and from the run records of the apps `peerApps` names.

The run record holds one entry per task, keyed by the absolute path of the task's dodo file and the task's name:
its `status` — `running`, `pass` or `fail` — when it last started (`start`), when it last ended (`end`), and when it last passed (`lastPass`), each an ISO time.

- Only a whole-task run started from the page writes it.
  The task clicked is marked running when its child is spawned.
  Every task of the run's file that the run's progress reports (2.5), a dependency included, is marked as that progress says.
- A task that an action reaches through a nested `doit` call of a configured file reports no progress, so it follows that action, as on the page (2.9): it, and every task below it of a configured file, is marked running when the action starts and takes the action's verdict when the action ends.
  The task lists that this needs are read with the parser of 2.4, the same listing the page asks for.
- At `done`, any task the run marked running and nothing ended takes the run's verdict.
- An action run alone writes nothing, and nor does a run of `doit` from a terminal.
- When the app prepares, an entry of its own record still `running` is a run the app never saw end: it becomes `fail`, marked `interrupted`.
- The app writes only its own record, to a temporary file renamed over it, and reads its peers' records each time it checks.

A prerequisite is checked against the newest entry for its key across this app's record and its peers', newest by its later of `start` and `end`.
It is **not met** when that entry
- does not exist (`has no run on record`),
- is `running` (`is still running, since …`),
- is `interrupted` (`did not finish - the app stopped while it ran, from …`),
- is `fail` (`failed at …`),
- last passed before today's local midnight (`last passed at …, before today`), or
- is out of date (`is out of date: {task} last passed at …, before its prerequisite {prerequisite} passed at …`).

A prerequisite is out of date when a task up its chain passed after a task that requires it.
The chain is followed through the `requires` of this app's own config: from the prerequisite, each of its prerequisites is compared with it by `lastPass`, and the walk goes on up from each that is not newer.
The first link where a prerequisite passed after the task that requires it is the one the reason names.
A task of a file this app does not configure has no `requires` here, and ends the chain; a task met twice ends it too, so a cycle in `requires` stops.
A task without a `lastPass` does not make the one below it out of date.

Times in a reason are local, `YYYY-MM-DD HH:MM`.
A prerequisite that is neither a name nor `{ file, task }` is not met either.

Only the task clicked is checked.
A task it runs below it — a dependency, or a task of a nested call — is not.

A prerequisite's file is only a key into the records: it is never read, listed or run (4.2).

---

# 3 Design

## 3.1 Shape

An Express server that spawns Python.
The server owns process lifecycle, streaming and validation; it holds no knowledge of what a task does.
Everything about the automation itself lives in the dodo files, which are the app's input rather than part of it.

The app is a control surface for `doit`, and deliberately not a re-implementation of it: it never decides whether a task is up to date, never orders tasks, and never runs an action itself.
It starts `doit` and relays what comes back — for one action as for a whole task, since an action run alone is still a task that doit runs (2.5).
To report how far a run has got, it wraps each task and action doit loads, inside the process it starts, with a note of when it starts and how it ends.
The wrapper calls the original and changes nothing about how it runs.

It reads an action in exactly one way, and only for display: the parser recognises an action that is itself one `doit` call, so the page can show the tasks it starts (2.4, 2.9).
That reading changes nothing about how the action runs.

## 3.2 Components

| # | Component | File | One job |
|---|---|---|---|
| 1 | App config | `app.config.json` | Name the dodo files and, per file, which tasks are offered and in what order. |
| 2 | Interpreter resolver | `app.js` — `findExecutable`, `childEnv` | Decide which Python every child runs — and so which doit — and the environment it runs in. |
| 3 | Task parser | `app.js` — `GET /api/tasks` and its Python child | Report the tasks a dodo file defines, as `doit` would see them — every action, and the tasks an action calls `doit` for. |
| 4 | Task runner | `app.js` — `POST /api/run/:task`, the run record | Start one task, or one of its actions, and stream its output — and a task's progress — to a finished verdict; record what a whole task's run reached, and refuse a task whose prerequisites are not met. |
| 5 | Stdin relay | `app.js` — `POST /api/input/:task`, `runningProcesses` | Deliver a keystroke to a task that is waiting for one. |
| 6 | Run database allocator | `app.js` — `dbFileFor`, `.doit-db` | Give every task, and every action run alone, a database of its own so concurrent runs never contend. |
| 7 | Request handler | `app.js` — `createApp` | Prepare the app once and answer its requests, without binding a port. |
| 8 | Server entry | `server.js` | Own the address. |
| 9 | Page shell | `public/index.html` — markup and styling | The page's structure and its appearance. |
| 10 | Page behaviour | `public/index.html` — the inline script | Load the task tree, expand it on demand, and drive every node of a run target through its states. |
| 11 | Runnable folder | `package.json`, `.gitignore` | Make the folder installable and startable by someone who was not there when it was written. |

**Boundaries, and what crossing one would break:**

- **2 ↔ 3, 4.**
  Nothing but the resolver decides an interpreter path.
  A second place choosing one is how the page ends up running a different Python from the tasks' own actions.
- **3 ↔ 4.**
  The parser reports; the runner acts.
  The parser must never start `doit`, or listing a file would have side effects.
  The runner reads the action it runs from the dodo file itself; it never takes one from the parser's answer or from the request.
- **4 ↔ 5.**
  The runner owns the child's lifetime; the relay only writes to a child the runner is holding.
  A relay that could start something would have no validation behind it.
- **4 ↔ 6.**
  The runner asks for a database path and does not construct one.
  The rule about one process per database (2.7) lives in exactly one place.
- **7 ↔ 8.**
  The handler binds nothing; the entry owns the address.
  This is what makes 2.11 possible, and it is invisible in a reading — an unguarded bind only shows when the file is required by something else.
- **9 ↔ 10.**
  The shell holds no task data; every node is built at runtime from the API.

Components 9 and 10 share a file — `public/index.html` carries markup, styling and the script together.
That is recorded as a deviation in 4.3 rather than presented as a design: they are two components with one job each, and the single file is where they happen to live.

## 3.3 App dir layout

    apps/InvForgeCtl/
      server.js            component 8
      app.js               components 2–7   — at the root, beside server.js app.config.json      component 1   — written at assembly from the configured values package.json         component 11 package-lock.json    component 11  — the resolved dependency tree .gitignore           component 11 public/
        index.html         components 9, 10
      node_modules/        installed, not source; never assembled, never committed .doit-db/            data written by the app, records.json included; never assembled, never committed

`node_modules/` and `.doit-db/` are the two directories assembly must leave untouched.
The first is the result of an install, the second is the app's own state.

---

# 4 Coding

## 4.1 Dependencies

Node: `express ^4.21.0`, plus the built-ins `child_process`, `path` and `fs`.
The config is JSON and is parsed with the built-in parser.
Python: whatever the resolved interpreter provides, plus `doit`, all from the workspace virtual environment.

Every run reaches doit through its Python API (2.5).
A whole task uses `doit.doit_cmd.DoitMain` with `doit.cmd_base.ModuleTaskLoader` over the dodo module; one action uses `DoitMain` with doit's documented custom loader, `doit.cmd_base.TaskLoader2` and `doit.task.dict_to_task`.
Progress wraps `Task.execute(stream)` and each action's `execute(out, err)`, and judges a result by `doit.exceptions.BaseFail`.
doit 0.37 provides all of these.
A doit release that changed any of them would break runs, or their progress, and this paragraph is where to look.
`ModuleTaskLoader` is not used for one action: it orders tasks by reading each task creator's source lines, and a creator made at run time has none.

The app therefore requires `npm install` before it runs.
This is a departure from the other apps in this workspace and is recorded in 4.3.

The page loads nothing external: no CDN, no font fetched at load, no script or stylesheet from another origin.
Everything it needs is in its one file.

## 4.2 Guards

1. **A task name must match `^[a-zA-Z0-9_-]+$`**, checked before any spawn, on both the run and the input endpoints.
   It is what keeps a name supplied by a browser from becoming an argument or a shell fragment.
2. **A `file` must be one of the configured `path` values**, compared as a whole string.
   A path is never resolved from what the browser sent and then trusted.
3. **Every value reaching the page is escaped**, including task output, which is arbitrary program output.
4. **A spawn failure answers once.**
   `error` is followed by `close`, and the second must not write to a response the first already finished.
5. **A disconnected client kills its child.**
   A run outlives its page only by accident otherwise.
6. **A dodo file is trusted input; the browser is not.**
   Listing a file imports and executes it (2.4), so the allow-list of 2.2 is what stands between a browser and arbitrary code — which is why the guard is the configured list rather than a path check.
7. **The server binds a local port and must stay local.**
   Every task runs with the user's full filesystem access; this app is not safe to expose beyond the machine.

8. **Requiring the entry file binds no port** (2.1, 2.11).
   A port is bound only when the entry file is run directly.
9. **Every address the page emits is relative to the page** — `./api/...`, never `/api/...` (2.9).
   A rooted address only fails once the app is served under a path, which is the moment something else has come to depend on it.
10. **An action index must match `^[0-9]+$`**, checked before any spawn on both the run and the input endpoints, and **the action it names is read from the dodo file**, never from the request (2.5).
    The browser chooses which action runs, never what it runs.
11. **Progress is read only from the runner's own pipe, and validated line by line** (2.5).
    A line whose task fails the pattern of guard 1, whose action is not a whole number, or whose state is unknown is dropped.
    Nothing a task prints is read as progress, and the actions' own processes do not inherit the pipe.
12. **A prerequisite's file is a key, never an input** (2.12).
    It is looked up in the run records and is never read, listed or run, so `requires` can name a file that is not configured without widening guard 6.
    A peer's record is read as data and never written.

None of these is widened to make a change work.
A change blocked by one is the wrong change.

## 4.3 Deviations from the workspace's app standard

The other apps assembled in this workspace are standard-library-only Node servers that publish a mountable handler, keep their bind behind a direct-start check, address the server relative to the page, and carry every setting in a config file.
DodoCtl, which began as InvCtl, predates that shape.
Where it still departs from it, the departure is recorded here, deliberately, rather than removed: each is a decision separate from documenting the app.

| # | Deviation | Consequence |
|---|---|---|
| 1 | Depends on `express`; carries `node_modules/` | The folder is not runnable from a bare copy; it needs an install first. |
| 2 | Markup, styling and behaviour share one file | Components 9 and 10 cannot be changed independently of one another. |

Each of these is a real limitation, not a matter of taste, and each is what it would cost to adopt the standard shape.
None of them affects what the app does today.

Three earlier deviations were removed on 2026-09-16, as one decision: the app now publishes a mountable handler (2.11), its bind is guarded so that requiring the entry file starts nothing (2.1), and its page addresses the server relative to itself (2.9).
They were taken together because each is only part of being mountable without the other two.

Later the same day the app config became `app.config.json`, which removed two more: the port moved from a constant in the source into the config (2.1, 2.2), and `js-yaml` was dropped because nothing reads YAML any more (4.1).
`express` remains.

## 4.4 Per-component verification

One row per component of 3.2.
This table is the only definition of "proved" this design has.

| Component | Proved by |
|---|---|
| **App config** | The assembled `app.config.json` parses as JSON and carries `title`, `serverPort` and `doDoFiles` under those names. `GET /api/app` answers the `title`. The tree's top level offers exactly the tasks the page's file's `tasks` list names, in that order, and a contained task of any configured file is offered only if that file's list names it. A name in a list that the dodo file does not define is absent rather than an error. `requires` and `peerApps`, when present, reach the app unchanged. Changing the file and reloading the page changes nothing until the server is restarted. |
| **Interpreter resolver** | With the workspace virtual environment present, the resolved Python is the one inside it, and the doit every run uses is that Python's own. A task whose own action calls `python` or `doit` resolves to the same environment. A Python that a task's action starts sees `PYTHONUNBUFFERED=1`. With a resolvable interpreter absent, the failure reaches the page as an error rather than taking the server down. |
| **Task parser** | `GET /api/tasks` for each configured file returns its tasks, each carrying `name`, `actions` and `task_dep`, filtered and ordered by 2.2. Every action is listed in the task's own order with its `kind` and `text`, a callable included. An action that is one `doit` call carries `invokes`, with the configured `path` of the file it resolves to, or `null` for a file that is not configured. An unconfigured `file` returns `400 Invalid dodo file`. A file whose import fails returns `500` carrying the child's stderr. Listing a file starts no task. |
| **Task runner** | While a run lasts, a `procs` frame carries the command line of a process two nested calls below it, and stops coming after `done`. `POST /api/run/{task}` streams `stdout` frames and ends with exactly one `done` — `Pass` for a task that exits 0, `Fail` for one that does not, each verified against a task whose outcome is known. A task name failing the pattern of 2.5 returns `400` with nothing spawned. Closing the client kills the child. A stderr carrying `DatabaseException` gains the annotation of 2.5. With `action`, only that action runs: of a probe task whose actions print distinguishable lines, only the chosen one's appears; a callable action runs; a failing one ends `Fail`; an index the task lacks ends `Fail` with a `stderr` frame naming it; and an index failing its pattern returns `400` with nothing spawned. A whole-task run streams `progress` frames — `start`, then `pass` or `fail` — for every task and action it executes, in the order doit runs them, dependencies first; a failing action and its task report `fail`, and nothing after them reports at all. A line written to the progress pipe that fails validation is dropped, and a task's printed output is never read as progress. doit's own `.  task` lines arrive as they are written. With a probe file whose tasks require one another, against probe apps that are each other's peers: a task whose prerequisite has no run, is running, failed, was interrupted, passed before today, or is out of date because a task two links up its chain passed again returns `409` with that reason, naming the link, and spawns nothing; a chain that leaves for a file this app does not configure, or that is a cycle, ends; `force=1` runs it; once the prerequisite passes, the task runs. A whole-task run writes its task, its dependencies and the tasks of a nested call into the run record, a nested call that fails included; an action run alone leaves the record unchanged; a task of one app whose prerequisite passed through a nested call of its peer runs. |
| **Stdin relay** | A task that waits for input continues after `POST /api/input/{task}`, and its output resumes in the same stream. So does an action run that waits, after `POST /api/input/{task}?action={n}`. The same call for a task that is not running returns `404`. A task name or an index failing its pattern returns `400`. |
| **Run database allocator** | Two tasks started together both run to a verdict, and each writes its own file under `.doit-db/`. So do a task and one of its own actions started together. None reports a `DatabaseException`. The directory is unchanged by assembly. |
| **Request handler** | Requiring `app.js` and calling `createApp()` binds no port, and the function it returns answers `GET /api/dodo-files` with no server listening. Called with a relative `root`, it reads the same config and lists the same tasks as with an absolute one. Mounted by an Express host under a path prefix, the page loads from that prefix and renders the task tree, every call going through the prefix. An unreadable config makes `createApp()` throw. |
| **Server entry** | `node server.js` logs the line of 2.1 and answers on the configured `serverPort`. Requiring `server.js` returns with nothing listening. |
| **Page shell** | The page's elements match [Wireframe.md](Wireframe.md) — read off the running page, not the markup. The page requests no external resource. |
| **Page behaviour** | Each state of [Wireframe.md](Wireframe.md) reached on a running app and read off the live DOM: the tree on load; a dependency expanded; a task invoked from another file expanded; a leaf not offered; a cycle; Expand all; Collapse all; log open; running; Pass; Fail; an action run alone; one run shown on every node of its run target; each run target below a run shown `Running` as the run reaches it and `Pass` or `Fail` as it ends, with a log line naming the run; a task invoked through a nested `doit` call following its action; a leaf action two nested calls down shown `Running` from the process list while it runs, with the actions before it `Pass`; a task two nested calls down shown `Running` with its calling action while it runs, and the actions before it `Pass`; a failure two nested calls down shown `Fail` on the failing action and on each task above it, with the actions before it `Pass`; everything below back to idle when the run starts again; and what a failed run never reached left idle; an action that is its task's only child, drawn as text alone; a task refused for its prerequisites shown `Blocked`, with the reasons in its log and Run anyway, which runs it; and a `file` query parameter ignored. Reaching a run state is done against a dodo file written for the purpose — never by starting a task of this workspace, which does real work. |
| **Runnable folder** | After `npm install` in a copy of the assembled directory, `node server.js` comes up and serves the page. The assembled directory matches 3.3, and `node_modules/` and `.doit-db/` are exactly as they were before assembly ran. |
