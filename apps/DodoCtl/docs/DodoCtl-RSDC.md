# DodoCtl - RSDC

> [[RSDC-Standard]]  `2026-12-13`  `ff9f1b920853`
> [[data-types]]  `2026-12-13`  `3745c7e1c995`
> [[RSDC-App-tmp]]  `2026-12-13`  `fc8ad4cb70ad`
> [[ASD-STE100_ISSUE9.pdf]]  `2026-12-13`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: attribute, body, browser, button, chain, child process, comment, database, dependency, digit, file descriptor, frame, handler, index, integer, interpreter, JSON, kernel, loader, log, memory, midnight, millisecond, model, newline, node, package, parser, pipe, port, prefix, progress, query parameter, runner, schema, shell, stderr, stdin, stdout, stream, task, terminal, toggle, tree, unit test, venv, workspace, wrapper.

- **App**: DodoCtl — one page that shows the tasks of one workspace as a tree.
  It runs a task or one action, and shows the output during the run.
- **Started with**: `node server.js`
- **Authority**: if the code of the app does not agree with this document, change the code.

# 1. Requirements — "What problem does this solve?"

This chapter gives the goals of the app and the problems of the user that the app is a solution to.
It uses the user's own terms.
It does not give the design of the app.
Thus it names no component, library, route or identifier from the app's own source.
Also, it gives no value that a run measures.

The chapter can name the procedure that the app replaces, also when that procedure is a program.
It can also name the problems that that procedure causes for the user.
These are problems of the user, thus they are in this chapter.

## 1.1 Target Users

- **The user** — the analyst who runs one workspace on one computer.
  The user runs the tasks of the workspace some times each day, for example reports and the data of the dashboards.
  The user must see which tasks there are, and start one with one click.
  The user must also read the output during the run, and answer a task that waits for a key.
- **Callers** — each program or page that calls the app for the user: the page that a person uses, an AI agent, or a script.
- **The maintainer** — the person who puts a copy of the app into each workspace, with the name and the tasks of that workspace.

## 1.2 Core Vision

The user opens one page, and sees the tasks of the workspace as a tree.
A task shows the tasks that it starts, also when they are in a different file, and each status shows how far a run got.
The user starts a task, or only one of its steps, with one click, and reads the output on the page while it runs.

A task can name the tasks that must pass before it, also the tasks of a different workspace.
When one of them did not pass, the page does not run the task, and tells the cause.
Then the user can run the task all the same.
The app starts the task runner of the workspace and shows the result.
But the app does not do the work of the task runner.

## 1.3 Current Pain Points

Today the user opens a terminal, and starts the Python environment of the workspace.
Then the user goes to the correct directory, and types the name of the task from memory.
The user keeps one terminal for each long task, and reads the output in the terminal.
The app takes over the start of a task, the output, and the answer to a task that waits.
The app does not examine if a task is current, and does not put the tasks in a sequence.
It also does not run a step of a task: the task runner of the workspace continues to do this work.

- **The user must know the name of each task.**
  The user cannot see which tasks there are, or which tasks a task starts, before the user runs it.
- **A task that waits for a key is in a terminal that the user must find again.**
  While the user does not answer, the task does not continue.
- **Two tasks at the same time stop each other.**
  The task runner keeps one database, and a second run that opens it stops with an error that the user cannot read.
- **The user does not know if the tasks that a task needs gave a pass today.**
  When the user runs a task after a task with a failure, the task uses data that is not current or not there.

## 1.4 System Goals

- **One click for one task** — the user starts a task, or one step of a task, from the page, with no command line.
- **The output while it runs** — the page shows the output of a run when the task writes it, not at the end.
- **Two runs do not stop each other** — two tasks that run at the same time get a verdict each.
- **A task waits for its prerequisites** — the page does not start a task if a prerequisite did not pass today.
  It tells which prerequisite, and the cause.
- **One configuration for each workspace** — each workspace gives the app its name, its port and its dodo files in one file, and the code stays the same.
- **Opens from the hub, runs alone** — the hub is the one location where a user opens the apps.
  A user opens the app from the hub, and does not start the app first.
  Also, the app runs independently, with no change.

# 2. Specification — "What are the system rules?"

This chapter gives the external operation of the app, which a caller can see.
It tells the data that a caller can see, the requests that a caller can send, and the requests that the app rejects.
The person or the agent that reads the document examines the app against this chapter.
Thus, if a sentence of this chapter is incorrect, a person who uses the app can find the error.
The chapter names the routes that a caller calls, and the handler that a hub mounts, because their names are contracts.
It names no other part of the design.

## 2.1 Terminology

Each noun that the subsequent sections use, if no subsequent section gives its definition.
This section gives the definition of each of these nouns one time.

- **Caller** — a caller of 1.1, in the role that this chapter gives it.
  It is a program or a page that calls a route of the app.
- **Hub** — the hub of 1.4, in the role that this chapter gives it.
  It is a program that serves the app, below a path prefix that it selects.
  It is not the app's own server.
- **User** — the user of 1.1, the person who opens the page, runs the tasks and answers them.
- **Maintainer** — the maintainer of 1.1, who writes the app config of a workspace and puts the app into it.
- **doit** — the task runner of the Python environment of the workspace.
  It runs a task with its dependencies, and gives the verdict of each action.
- **Task** — a function `task_<name>` of a dodo file that gives doit the actions and the dependencies of one task.
  The app shows a task by its name with no `task_`.
- **Action** — one step of a task: a command, or a Python function that doit calls.
  The position of an action in its task, from 0, is its index.
- **Dependency** — a task that doit runs before a task, because the task names it in `task_dep`.
- **Nested call** — an action that is only one doit command, for example `doit -f task.py crawl_1`.
  It starts the tasks that it names, in their dodo file.
- **Offered task** — a task that the app config names for its dodo file.
  The app shows and runs only offered tasks.
- **Task run** — a run of the full task, with its dependencies, by doit.
- **Action run** — a run of one action of a task, alone, by doit.
- **Verdict** — `Pass` when doit ends with exit code 0, and `Fail` for all other ends.
- **Prerequisite** — a task that must pass before a task run of a different task can start.
  It can be in the same dodo file, in a different dodo file, or in a dodo file that a peer app runs.
- **Peer app** — a different copy of the app, in a different workspace.
  The app reads its run record.
- **Run target** — a dodo file, a task and, for an action, its index: the item that one run runs.
- **Blocked** — the state of a run target whose task run the app refused because a prerequisite is not met.
- **Workspace venv** — the Python environment of the workspace, which has the `doit` package.
  The field `python` of the app config gives the path of its Python.
- **ps** — the program of the operating system that gives the list of the processes.
- **Forge workspace** — a workspace that gets a copy of the app, with its own app config, from the block `dodoCtl` of its `config.yaml`.

## 2.2 Artifact Types

Each type of data that the app uses: its definition, its purpose, and the content that it must have.
The data is of three types:

- **external inputs**, which come from a source external to the app, and stay after each call.
  A record that a previous run wrote is an external input for a run that only reads it.
- **records**, which the app writes and keeps after the call that wrote them.
- **one-run data**, which stays only for one run, and which can come from all sources.
  For the app, a run is one call.

**External inputs**

- **App config** — the file `app.config.json` in the app directory.
  It gives the title, the port, the Python, the dodo files with their offered tasks and their prerequisites, and the peer apps.
- **Dodo file** — a Python file of the workspace that the app config names in `doDoFiles`, with its tasks.
  The app reads it when it lists the tasks and when doit runs a task, and does not change it.
  The app imports it, thus the app runs the code at the top level of the file.
- **Peer run record** — the run record of a peer app, in `.doit-db/records.json` below each directory of `peerApps`.
  The peer app wrote it in its previous runs, and the app only reads it.
  Thus, it is a record of a previous run, and an external input of the app.

**Records**

- **Run record** — the file `.doit-db/records.json` in the app directory.
  It has one entry for each task that a task run got to.
  The entry gives the last start, the last end, the last status and the last pass of the task.
- **Run database** — one doit database file for each task and one for each action run, in `.doit-db/` of the app directory.
  doit writes it, and only doit reads it.

**One-run data**

- **The request** — the data that a caller sends in one call: a dodo file, a task, an action index, the word `force`, or a line of input.
- **The task list** — the tasks of one dodo file, with their actions, their dependencies and their nested calls.
  The app reads it from the dodo file for one call.
- **The outcome** — the answer of the app to that call: the dodo files, the title, a task list, a refusal, or the stream of a run.

## 2.3 System Context

The persons and programs that use the app, and the external systems that the app connects to: the view `SystemContext` of `c4/workspace.dsl`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["System Context View: DodoCtl"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>A person who opens the page,<br />expands the task tree, runs a<br />task or one action, and types<br />input for a running task.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    10("<div style='font-weight: bold'>DodoCtl</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Shows the tasks of the<br />configured dodo files as a<br />tree, runs a task or one<br />action through doit, and<br />holds back a task whose<br />prerequisites did not pass.</div>")
    style 10 fill:#1168bd,stroke:#0b4884,color:#ffffff
    2["<div style='font-weight: bold'>Maintainer</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>A person who assembles the<br />app into the app directory of<br />a Forge workspace.</div>"]
    style 2 fill:#08427b,stroke:#052e56,color:#ffffff
    3("<div style='font-weight: bold'>Dodo file</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The dodo files of the user<br />that the configuration names,<br />with their task functions and<br />actions.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>doit</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The task runner of the Python<br />environment, which runs a<br />task with its dependencies<br />and judges each action.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff
    5("<div style='font-weight: bold'>Workspace venv</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The Python that the python<br />key of the configuration<br />names, or else python3 or<br />python on the path, with the<br />doit package; a configured<br />Python puts its directory<br />first on the path of each<br />child.</div>")
    style 5 fill:#999999,stroke:#6b6b6b,color:#ffffff
    6("<div style='font-weight: bold'>Peer app</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Other DodoCtl directories<br />whose run records the app<br />reads for the prerequisites.</div>")
    style 6 fill:#999999,stroke:#6b6b6b,color:#ffffff
    7("<div style='font-weight: bold'>ps</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The process list of the<br />operating system.</div>")
    style 7 fill:#999999,stroke:#6b6b6b,color:#ffffff
    8("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that requires<br />app.js and serves the app<br />under a path of its own.</div>")
    style 8 fill:#999999,stroke:#6b6b6b,color:#ffffff
    9("<div style='font-weight: bold'>Forge workspace</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A workspace whose config.yaml<br />gives the dodoCtl block, and<br />which gets the assembled app<br />directory.</div>")
    style 9 fill:#999999,stroke:#6b6b6b,color:#ffffff

    1-. "<div>Opens the page, expands the<br />tree, runs a task or an<br />action, and sends input</div><div style='font-size: 70%'></div>" .->10
    2-. "<div>Runs the build script</div><div style='font-size: 70%'></div>" .->10
    8-. "<div>Requires app.js and calls<br />createApp</div><div style='font-size: 70%'>[Node.js require]</div>" .->10
    10-. "<div>Finds the configured Python<br />or python3 on the path, asks<br />its version and its doit, and<br />starts each child with it</div><div style='font-size: 70%'>[Process]</div>" .->5
    10-. "<div>Lists the processes under a<br />run each second</div><div style='font-size: 70%'>[Process]</div>" .->7
    10-. "<div>Reads the run records of each<br />peer app</div><div style='font-size: 70%'>[File read]</div>" .->6
    10-. "<div>Imports the dodo file and<br />calls each task function</div><div style='font-size: 70%'>[Python import]</div>" .->3
    10-. "<div>Runs the task with its<br />dependencies</div><div style='font-size: 70%'>[Python import]</div>" .->4
    4-. "<div>Writes the database of the<br />run</div><div style='font-size: 70%'>[File write]</div>" .->10
    10-. "<div>Reads the dodoCtl block and<br />writes the assembled app<br />directory</div><div style='font-size: 70%'>[File read and write]</div>" .->9

  end
```

## 2.4 Dataflow

How data moves between the activities of the app.
This section gives the stages, and the data that each stage reads and writes.
It also gives the writer of each piece of data, and the stages and roles that can read it.
It also gives the sequence that the data causes.
A call has these stages, in this sequence:

- **Prepare** reads the app config, finds the Python, and reads the run record, one time when the app starts.
- **Relay** gets a request, does the guards, finds the dodo file in the app config, and answers the dodo files and the title.
- **List** imports a dodo file in a child process, and gives its task list.
  It keeps only the offered tasks, in the sequence of the app config.
- **Check** compares the prerequisites of a task with the run record and the peer run records, before a task run.
- **Run** starts doit for a task run or an action run, with a run database for that run.
  It streams the output, the progress, the processes and the verdict.
- **Record** writes the start and the verdict of each task that a task run got to into the run record.
  When the app starts, it also marks each task that stays `running` as `fail` and `interrupted`.
- **Input** writes a line of the request to the stdin of a running task.

### Read/Write Table

Each row is one piece of data.
This table is the one location that gives the data that each stage reads and writes.
For each piece of data, it is also the one location that gives the type, the writer, and each stage or role that reads it.
No diagram gives this information again.

- **Type** — an external input, one-run data or a record, as 2.2 gives their definitions.
- **Written by** — each stage or role that writes it.
  An external input has no writer.
  A role that changes an external input manually is in brackets.
  For a record of a previous run, give in brackets the writer of the previous run.
  Also tell how the run finds the record.
- **Made from** — for a record only: the data that the writer puts into the record, or uses to make its content.
  The writer reads each piece of data that this column names.
  Data that only controls the writer (for example, the app config) is not in this column.
- **Read by** — each stage or role that reads it.
  A stage that reads a record and also writes it is in the two columns: it edits the record in turn.

| Data | Type | Written by | Made from | Read by |
|---|---|---|---|---|
| App config | external input | (maintainer) | — | Prepare, Relay, List, Check, Record |
| Dodo file | external input | (user) | — | List, Run |
| Peer run record | external input | (peer app) | — | Check |
| request | one-run data | caller | — | Relay, Check, Run, Input |
| task list | one-run data | List | — | Relay, Record |
| Run record | record | Record | outcome, task list | Prepare, Check, Record |
| Run database | record | Run | — | Run |
| outcome | one-run data | Relay, Check, Run | — | caller, Record, user |

The roles external to the app: the caller supplies the request and reads the outcome.
The user reads the page, and writes the dodo files between two runs.
The maintainer writes the app config between two starts of the app.
The peer app writes the peer run record in its previous runs, with its stage Record.
The app finds that record at `.doit-db/records.json` below each directory of `peerApps`.

### Data Read/Write Rules

This section gives the information about the data of the table that the table cannot show.
For each piece of data, it tells where the data applies, and if the writer writes the data fully.
It also tells if the data stays the same after the writer writes it, and which stage or role removes it:

- **External inputs** have no stage as their writer, and each stage that reads one only reads it.
- **The request and the outcome** stay only during the call.
  The run record keeps the start, the end and the verdict of a task run, and of each task that it reached.
  No other item keeps them, thus no item removes them.
- **The task list** stays only during the call.
  For each task run, Record gets from List the task list of each dodo file that the run got to.
- **The run record** has one writer, Record.
  Prepare reads it one time when the app starts, and keeps it in memory.
  Record changes the copy in memory, and writes the full file to a temporary file.
  Then it changes the name of that file to the name of the run record.
  Thus a stop during a write leaves the previous run record.
  No stage removes an entry, but the user can remove the file.
- **Check reads the entries that Record wrote in previous calls.**
  When Check refuses the call, the call only reads the run record.
  For that call, the run record is a record of a previous run, thus an external input, as 2.2 tells.
  Record of a previous call wrote it, and Prepare found it at `.doit-db/records.json` of the app directory.
- **The run database** gets one file for each task and each action that a person ran one time or more.
  doit writes it, and no stage of the app reads it or removes it.
  The directory `.doit-db/` is data, and an assembly must not write over it.
- **The peer run record** is read again at each check, and the app does not write it.

### Order Imposed by the Data

- **Prepare before all other stages** — each stage uses the app config and the run record that Prepare read.
- **Relay before List, Check, Run and Input** — each of them gets the dodo file and the task that Relay examined.
- **Check before Run** — Run starts a task run only when each prerequisite is met, or when the request has `force`.
- **Run before Record** — Record writes the progress and the verdict that Run gives.
  At the start of the app, Record marks the entries that Prepare read.
- **Run before Input** — Input writes only to a task that Run started and that did not end.
- No stage reads what a later stage writes.

### Exception Paths

- **Ending with nothing written** — a request that a guard of Relay refuses gets status 400, and nothing starts.
  A dodo file that List cannot import gives status 500 with the error of Python.
  A task run that Check refuses gets status 409 with each prerequisite that is not met, and the run record does not change.
  An input for a task that does not run gets status 404.
- **Stopping midway** — when the caller closes the connection, Run stops the child process of the run.
  A process that an action of the task started continues to its end.
  Record then writes no verdict, and the task stays `running` until the next start of the app.
  When the Python cannot start, the stream gives the error on stderr and ends with `Fail`.
- **Re-entering midway** — at each start, Prepare marks each task that is still `running` as `fail` and `interrupted`.
  A prerequisite in that state is not met until it passes again.
  A run target runs again only when a person clicks Run again.

## 2.5 Naming and Data Structures

How the app gives names to the data that it writes or reads, and the structure of that data.

- **The app config** — a JSON object in UTF-8.
- **The run record** — a JSON object in UTF-8, with two spaces of indent, from a key to an entry.
- **The run database** — `.doit-db/{dodo}-{task}.db` for a task, and `.doit-db/{dodo}-{task}-action{n}.db` for an action run, where `{dodo}` is the name of the dodo file with no `.py`.
- **A task name** — the name of the function with no `task_`.
  In `tasks` and in `requires` of the app config, a task has the name of its function, with `task_`.

The key of an entry of the run record is the absolute path of the dodo file, then `::`, then the task name.
Thus the key of one task is the same in the app and in each peer app only when they give the same absolute path.
A move of a workspace changes each key, and each prerequisite then has no run on record.

An entry of the run record:

| Field | Meaning |
|---|---|
| `status` | the last status of the task |
| `start` | the time when the task last started |
| `end` | the time when the task last ended |
| `lastPass` | the time when the task last passed |
| `interrupted` | `true` when the app stopped during the run |

An item of the task list:

| Field | Meaning |
|---|---|
| `name` | the task name |
| `actions` | each action, in the sequence of the task: `kind`, `text` and, for a nested call, `invokes` |
| `task_dep` | the dependencies, in the sequence of the task |

The `invokes` of a nested call has `file`, `as` and `tasks`:
- `file` is the path in the app config of the dodo file that the call starts.
  It is `null` when the app config does not name that file.
- `as` is the file as the action writes it.
- `tasks` is the task names of the call.

A frame of the stream is one line, `data: ` and a JSON object, then an empty line.

The fields that hold code labels, with all the code labels that each field can hold:

| Field | Values |
|---|---|
| `status` of the run record | `running`, `pass`, `fail` |
| `kind` of an action | `cmd`, `python` |
| `type` of a frame | `stdout`, `stderr`, `progress`, `procs`, `done` |
| `state` of a progress frame | `start`, `pass`, `fail` |
| `status` of a `done` frame | `Pass`, `Fail` |
| `error` of a refusal | `Invalid task name`, `Invalid action index`, `Invalid dodo file`, `Prerequisites not met`, `No running process for this task`, `Invalid JSON from parser` |

Each time in the run record is in UTC, in ISO 8601, to the millisecond.
Each time in the cause of a prerequisite is local time, `YYYY-MM-DD HH:MM`.

## 2.6 Config Schemas

The fields that the configuration file of the app must have, and the constraints between them.
The app reads its own `app.config.json` and no other configuration file.
If the file does not have a field, the app gives a message that the field is missing.
The app does not supply a value for the field.
The app does not start when the file is not JSON.
The app does not examine the fields, and gives no message for a field that is missing or has an incorrect type.

The fields of `app.config.json`:

| Field | Meaning | Allowed values | What changing it costs |
|---|---|---|---|
| `title` | the name of the app in its workspace, which the page shows in its title and heading | text | nothing but the name that a person sees |
| `port` | the port on which `node server.js` gets requests | an integer that no other program uses | a start again, and each link to the previous port stops |
| `python` | the Python that runs each child process, relative to the app directory or absolute | a path to a Python that has the `doit` package, or `null` for the Python of `PATH` | which doit runs each task, and which environment each action gets |
| `doDoFiles` | the dodo files, each with `path`, `tasks` and an optional `requires` | a list of one or more entries | the tasks that the page shows and runs |
| `doDoFiles[].path` | the dodo file, relative to the app directory | a path to a Python file | the dodo file that the page shows; the first entry is the default file |
| `doDoFiles[].tasks` | the offered tasks of the file, in the sequence that the page shows them | a list of function names with `task_` | the tasks that the page shows; a name that the file does not have is not shown, with no message |
| `doDoFiles[].requires` | for a task, the list of its prerequisites | a JSON object from a function name with `task_` to a list; each item is a task name of the same file, or `{ file, task }` with `file` relative to the app directory | which task runs Check refuses |
| `peerApps` | the directories of the peer apps, relative to the app directory | a list of paths | the run records that Check reads |

The app reads the file one time, when it starts.
A change to the file has no effect until the next start.
A different app of the workspace also reads `doDoFiles` from this file, to draw the flow of the tasks.
Thus a change to the name of a key, or a move of the file, also stops that app.

The field `port` had the name `serverPort` before.
The name `port` is the name that each app of the workspace uses for its port.
An app config that has only `serverPort` gets a port that the operating system selects.
Before, the code gave the path to the workspace venv, and now the field `python` gives it.
Thus a copy of the app in a different directory uses the Python that its app config gives.

## 2.7 Derivation Rules

How the app gets each value that it does not see directly.

### The Python that runs each child process

- When the app config gives `python`, the app uses that path, relative to the app directory or absolute, with no change.
  When that file is not there, each list and each run shows the error of the start, and not the result of a different Python.
- When `python` is `null` or not there, the app looks in each directory of `PATH`.
  In each directory, it uses `python3`, and then `python`.
  When it finds no Python, it uses the name `python3` with no change.
- The server usually starts from a terminal where the workspace venv is not active, and on macOS a bare `python` is not there.
  Thus the app config gives the path of the Python.
  Before, the app looked in `../../.venv/bin` from the app directory, and a copy in a different directory used the Python of `PATH` with no message.
- This is the only interpreter that the app starts, and each run gets doit from the `doit` package of that Python.
- Each child process gets `PYTHONUNBUFFERED=1`.
  With a `python` from the app config, the directory of that Python is first in `PATH` of each child process.
  When that directory is `bin` of a venv, each child process also gets `VIRTUAL_ENV`.
  Thus a `python` or a `doit` in an action of a task uses the same environment, and a nested doit writes its lines immediately.

### The dodo file of a request and of the page

- A request that gives no `file` uses the first entry of `doDoFiles`.
- The page uses the entry whose `path` the query parameter `file` of its address gives, with the same text.
  For each other value, and with no `file`, it uses the first entry.

### The defaults that the code supplies

- With no `title`, the app uses `DodoCtl`.
- With no `doDoFiles`, the app uses an empty list, and the page shows no task.
- With no `peerApps`, the app reads only its own run record.
- With no `port`, the server gets requests on a port that the operating system selects.
- With no `python`, the app uses the Python of `PATH`, as for `null`.

### If a prerequisite is met

- Check takes the newest entry of the prerequisite from the run record and from each peer run record.
  The newest entry is the one with the later of its `start` and its `end`.
- A prerequisite is not met when its entry:
  - is not there: `has no run on record`
  - is `running`: `is still running, since …`
  - is `interrupted`: `did not finish - the app stopped while it ran, from …`
  - is `fail`: `failed at …`
  - last passed before the local midnight of today: `last passed at …, before today`
  - is out of date: `is out of date: {task} last passed at …, before its prerequisite {prerequisite} passed at …`
- A prerequisite is out of date when a task above it in its chain got a pass after the task that needs it.
  Check follows the chain through the `requires` of this app config only.
  It stops at a task of a dodo file that this app config does not name.
  It also stops at a task that it found before, and at a task with no `lastPass`.
- A prerequisite that is not a name and not `{ file, task }` is not met: `is not a prerequisite this app can read`.
- Check examines only the task that the person clicked.
  It does not examine a dependency or a task of a nested call below it.

## 2.8 Presentation Contract

This section tells the data that the app can show, and the persons who can see it.
It also tells which procedures it must be possible for the user to start.
Last, it tells if the data that the user sees agrees with the operation that the app does.

**What the app's output makes plain**

- **The tasks as a tree.**
  The top level is the offered tasks of the dodo file of the page, in the sequence of the app config.
  Below a task are its dependencies, and then its actions.
  Below a nested call are the tasks that it starts, also from a different dodo file.
  If the page shows only a list, the user cannot see which tasks a task starts.
- **The tasks that the app does not run.**
  A task that is not offered, and each task of a dodo file that the app config does not name, shows `not offered`, with no Run.
  A task that is also above itself shows `cycle`, thus a loop in the dodo files does not become a loop on the page.
- **The status of each run target.**
  Each run target shows `—`, `Running`, `Pass`, `Fail` or `Blocked`.
  All the nodes of one run target show the same status and the same log.
  This is also correct for a node that the page shows after the run started.
- **How far a run got.**
  A run shows each task and each action below it as `Running` when the run gets to it, and then as `Pass` or `Fail`.
  The page gets this from the progress of the task run, from the lines of a nested doit, and from the processes of the run.
  A task of a nested call shows `Running` when its action starts, and the verdict of its action when the action ends.
  When a nested call starts some tasks and gives `Fail`, the page cannot know which task gave the failure, and they go back to `—`.
  If the page shows only the verdict at the end, the user cannot see which step a long task is on.
- **The output while the task writes it.**
  The log of a run gets each part of stdout and stderr when it comes, and stderr has a different color.
  A target below a run shows one line that names the run, and the output stays in the log of the run.
- **The cause of a refusal.**
  A task run that Check refuses shows `Blocked`, each prerequisite that is not met with its cause, and the button Run anyway.
  If the page shows `Fail`, the user thinks that the task ran and failed.
- **A run database that another doit uses.**
  When stderr has `DatabaseException`, the log gets one more line that names the database file.
  The line tells that doit lets one process use the database at a time.

**The questions every presentation answers**

1. *Which data does the user see when there is no result?
   Where does the app show the number of the items that it did not use?*
   With no offered task, the tree is empty.
   When the task list does not load, the tree shows `Failed to load tasks:` and the error.
   A run with no output shows an empty log and its verdict.
   The page does not show the number of the tasks of a dodo file that are not offered.
2. *Which flows can the user start?
   For the flows that the user cannot start, which is the cause?*
   The user can start these flows, and each of them is necessary:
   - open the page
   - open a node of the tree
   - run a task
   - run a blocked task all the same
   - run one action
   - send a line of input.

   The user cannot change the app config, the dodo files or the run record from the page.
   An action that is the only child of its task, and does not open, has no Run.
   The Run of its task does the same work.
3. *Did a person see that each retrieval operates correctly in the user's own environment?*
   The app gets no data from a network.
   It reads the dodo files and the run records of this computer.
   A person saw the page of the trial configuration, `tests/fixtures/dodo.py` with two tasks, in a browser.
4. *If a person can also get the material from a location that is not this app, does the app give that address?*
   There is none: the output of a task is only in the stream of its run.
5. *After the user makes the view smaller, does the number on the screen agree with the items of the next step?*
   There is none: the page shows no number, and a closed node keeps its runs.
6. *Which limit does the app put on the number of items for one step?
   How does the app reject a larger number, and can the step stop before it does all the items?*
   The app puts no limit on the number of tasks, of runs at the same time, or on the size of a log.
   The server runs one run target at a time, because it keeps one child process for each task name.
   A task run stops at the first action that fails, as doit stops it.
7. *Which step must a user do after the app rejects a request of the user?*
   For `Blocked`, the user runs the prerequisite, or clicks Run anyway.
   For a dodo file that does not import, the user corrects the file and opens the page again.
   For `Fail`, the user reads the log.
8. *Which persons can get access to the app with its default configuration?
   Who knows when that access becomes larger?*
   The server gets requests on all the network interfaces of the computer, on `port`.
   Each task runs with the access of the user to the files of the computer, thus the app is not safe on a network.
   Nothing tells a person that other computers can get access.

## 2.9 HTTP API

Each route that a caller — the page, an AI agent, a script — can call over HTTP.
It also gives the stages of 2.4 that each call runs.

A caller gets access to the app only through these routes, or through the handler that a hub mounts.
A caller does not import a different module of the app, and does not read its internal files.

- `GET /`, `GET /index.html` — runs no stage.
  - **Takes** — the optional query parameter `file`, which the page reads
  - **Answers** — the page, from `public/`
  - **Refuses** — a path that `public/` does not have, with status 404 and `{ "error": "Not found" }`.
    A path that goes out of `public/`, or a name that starts with `.`, gets the same answer.
- `GET /api/dodo-files` — runs Relay.
  - **Takes** — no data
  - **Answers** — the `doDoFiles` of the app config, with no change
  - **Refuses** — no request
- `GET /api/app` — runs Relay.
  - **Takes** — no data
  - **Answers** — `{ "title": ... }`
  - **Refuses** — no request
- `GET /api/tasks?file={path}` — runs Relay and List.
  - **Takes** — `file`, a configured path, or no `file` for the first
  - **Answers** — the task list of the offered tasks, in the sequence of the app config
  - **Refuses** — the guard **Dodo file** with status 400.
    A dodo file that does not import gives status 500 with the stderr of Python.
    A Python that cannot start gives status 500, `Cannot run {python}: {message}`.
    Output of the child process that is not JSON gives status 500, `Invalid JSON from parser`.
- `POST /api/run/{task}?file={path}&action={n}&force=1` — runs Relay, Check, Run and Record.
  - **Takes** — the task name, `file`, and the optional `action` and `force`.
    With `action`, the app does an action run, and Check and Record do not operate.
    With `force=1`, Check does not operate.
  - **Answers** — a stream of `text/event-stream`, with frames `stdout`, `stderr`, `progress`, `procs`, and one `done` at the end.
    A `progress` frame comes only from a task run: a task or an action of its dodo file started or ended.
    A `procs` frame gives the command lines of all the processes below the run, about one time each second, only when they change.
  - **Refuses** — the guards **Task name**, **Action index** and **Dodo file** with status 400.
    A task run with a prerequisite that is not met gets status 409, `{ error: "Prerequisites not met", unmet: [{ file, task, reason }] }`.
    An index that the task does not have ends the stream with a `stderr` frame and `Fail`.
    A task that the dodo file does not have also ends the stream in this procedure.
- `POST /api/input/{task}?action={n}` — runs Relay and Input.
  - **Takes** — the task name, the optional `action`, and a JSON body `{ "text": ... }`
  - **Answers** — `{ "ok": true }`.
    With no `text`, the app writes one newline.
  - **Refuses** — the guards **Task name** and **Action index** with status 400.
    With no running child process for that task, status 404, `No running process for this task`.
    A body that is not a JSON object gets status 400, `Invalid JSON body`.
- `GET /healthz` — runs no stage.
  - **Takes** — no data
  - **Answers** — the values that the app found when it started: `title`, `port`, `root`, `configPath`, `doDoFiles`, `peerApps`, `node`, `assembledAt` and `preparedAt`.
    It also gives `python`, with `configured`, `cmd`, `from`, `venv`, `version`, `doit` and `error`.
    Thus a person sees which Python runs the tasks, and if it has doit, before a run gives `Fail`.
  - **Refuses** — no request: the answer has no secret

A route or a method that this list does not have gets status 404 and `{ "error": "Not found" }`.

**Guards**

- **Task name** — accepts a name of one or more characters `a-z`, `A-Z`, `0-9`, `_` and `-`.
  It refuses all other names, with status 400 and `Invalid task name`, before a child process starts.
  It controls `POST /api/run/{task}` and `POST /api/input/{task}`.
  It also drops each progress line whose task does not agree with it.
- **Action index** — accepts `action` that has one or more digits `0-9`, or no `action`.
  It refuses all other values, with status 400 and `Invalid action index`, before a child process starts.
  It controls `POST /api/run/{task}` and `POST /api/input/{task}`.
  The app reads the action from the dodo file, and not from the request.
  Thus the browser selects which action runs, but not the command that it runs.
- **Dodo file** — accepts a `file` that is the same text as a `path` of `doDoFiles`, or no `file`.
  It refuses all other values, with status 400 and `Invalid dodo file`.
  It controls `GET /api/tasks` and `POST /api/run/{task}`.
  A list of the tasks imports the file and runs its code.
  Thus this list keeps a browser from a run of a different file, and a check of the path does not.
- **Prerequisites** — accepts a task run when each prerequisite of the task is met, as 2.7 tells, or when the request has `force=1`.
  It refuses it with status 409 and `unmet`.
  It controls `POST /api/run/{task}` with no `action`.
  The file of a prerequisite is only a key of the run record: the app does not read it, list it or run it.

## 2.10 Mountable Handler

How a hub serves the app: when the hub starts, it requires `app.js` and calls `createApp(options)` one time.

- `mountedAt` — the path prefix below which the app gets requests.
  The hub removes this prefix from each request before the request gets to the handler.
- `root` — the directory from which the app reads the app config, the dodo files, a relative `python` and `.doit-db/`.
  The app makes it an absolute path first.
  Without it, the directory of `app.js` is the root.
- `configPath` — a different `app.config.json`.

The handler does not read `mountedAt`.
It answers each request by the path that stays after the hub removed the prefix.
The page sends each request to an address relative to itself, thus the page operates below each prefix.

It gives the `(req, res)` handler.
The handler uses only the standard library of Node: a hub gives it the `req` and the `res` of `node:http`, and installs no package.
That handler serves the routes of 2.9, with their guards, as the app's own server does.
If a program loads `app.js`, no part of the app starts.
When `createApp` cannot read the app config, or the app config is not JSON, it stops with the error and gives no handler.
`createApp` makes `.doit-db/` and reads the run record before it gives the handler.

## 2.11 Invariants

Rules that apply in each stage and each route, with no exception:

- **The app starts doit, and does not do the work of doit.**
  It does not examine if a task is current, and does not put the tasks in a sequence.
  It also does not run an action.
  If it does, the page and the command line give two different results for one task.
- **A dodo file is trusted input, and the browser is not.**
  The app imports and runs a dodo file only when the app config names it.
  If not, a browser can make the app run code from a file that the browser selects.
- **A list of the tasks starts no task.**
  If it does, a person who only opens a node runs a task.
- **Each run gets a run database of its own.**
  doit lets one process use one database at a time.
  If two runs use one database, the second stops with `DatabaseException`.
  This is correct only while no task uses `file_dep` or `targets`, because then the database keeps no data that two tasks must share.
- **A run target runs one time at a time.**
  The server keeps one child process for each task name, `{task}` or `{task}#{n}`, and not for each run or dodo file.
  A second run of the same task name replaces the first child process in that list, and its input goes to the second.
  Two dodo files with the same task name share this name.
- **The heading of the page names only a configured dodo file.**
  If not, the heading names a file that the app refused.
- **Each value from a task, its name, its actions and its output, goes to the page as text.**
  If not, the output of a task runs as markup in the page.

The goals of 1.4, and the rules that keep them:

| Goal | Carried by |
|---|---|
| One click for one task | 2.9 `POST /api/run/{task}`, 2.8 the tasks as a tree |
| The output while it runs | 2.9 the stream of a run, 2.8 the output while the task writes it |
| Two runs do not stop each other | 2.4 the run database, the fourth rule above |
| A task waits for its prerequisites | 2.7 if a prerequisite is met, 2.9 Prerequisites guard |
| One configuration for each workspace | 2.6 Config Schemas |
| Opens from the hub, runs alone | 2.10 Mountable Handler |

# 3. Design — "How is the system structured?"

This chapter gives the design that lets the app obey chapter 2.
It gives the containers and the components, and how each component does its work.
It also gives the locations of the files, and the shape that each capability has for the user.

## 3.1 Containers

The runtimes and the data files of the app, and the persons and programs that use them: the view `Containers` of `c4/workspace.dsl`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Container View: DodoCtl"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>A person who opens the page,<br />expands the task tree, runs a<br />task or one action, and types<br />input for a running task.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2["<div style='font-weight: bold'>Maintainer</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>A person who assembles the<br />app into the app directory of<br />a Forge workspace.</div>"]
    style 2 fill:#08427b,stroke:#052e56,color:#ffffff
    3("<div style='font-weight: bold'>Dodo file</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The dodo files of the user<br />that the configuration names,<br />with their task functions and<br />actions.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>doit</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The task runner of the Python<br />environment, which runs a<br />task with its dependencies<br />and judges each action.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff
    5("<div style='font-weight: bold'>Workspace venv</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The Python that the python<br />key of the configuration<br />names, or else python3 or<br />python on the path, with the<br />doit package; a configured<br />Python puts its directory<br />first on the path of each<br />child.</div>")
    style 5 fill:#999999,stroke:#6b6b6b,color:#ffffff
    6("<div style='font-weight: bold'>Peer app</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Other DodoCtl directories<br />whose run records the app<br />reads for the prerequisites.</div>")
    style 6 fill:#999999,stroke:#6b6b6b,color:#ffffff
    7("<div style='font-weight: bold'>ps</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The process list of the<br />operating system.</div>")
    style 7 fill:#999999,stroke:#6b6b6b,color:#ffffff
    8("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that requires<br />app.js and serves the app<br />under a path of its own.</div>")
    style 8 fill:#999999,stroke:#6b6b6b,color:#ffffff
    9("<div style='font-weight: bold'>Forge workspace</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A workspace whose config.yaml<br />gives the dodoCtl block, and<br />which gets the assembled app<br />directory.</div>")
    style 9 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 10 ["DodoCtl"]
      style 10 fill:#ffffff,stroke:#0b4884,color:#0b4884

      11("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML in a browser]</div><div style='font-size: 80%; margin-top:10px'>The page in the browser: the<br />task tree with its Run, Run<br />anyway and Log buttons, and<br />the input row.</div>")
      style 11 fill:#438dd5,stroke:#2e6295,color:#ffffff
      13("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>The process that serves the<br />page and the API, starts the<br />Python children and keeps the<br />run records.</div>")
      style 13 fill:#438dd5,stroke:#2e6295,color:#ffffff
      16("<div style='font-weight: bold'>Python children</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python 3]</div><div style='font-size: 80%; margin-top:10px'>The Python processes that the<br />server starts: the parser of<br />a dodo file, and the runners<br />of a task or of one action.</div>")
      style 16 fill:#438dd5,stroke:#2e6295,color:#ffffff
      20("<div style='font-weight: bold'>Build script</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python 3, PyYAML]</div><div style='font-size: 80%; margin-top:10px'>The script that assembles the<br />app into the app directory of<br />a Forge workspace.</div>")
      style 20 fill:#438dd5,stroke:#2e6295,color:#ffffff
      22[("<div style='font-weight: bold'>App config</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The title, the port, the<br />Python, the dodo files with<br />their offered tasks and<br />prerequisites, and the peer<br />apps.</div>")]
      style 22 fill:#438dd5,stroke:#2e6295,color:#ffffff
      23[("<div style='font-weight: bold'>Run database</div><div style='font-size: 70%; margin-top: 0px'>[Container: doit database files]</div><div style='font-size: 80%; margin-top:10px'>One doit database file for<br />each task and for each action<br />run alone.</div>")]
      style 23 fill:#438dd5,stroke:#2e6295,color:#ffffff
      24[("<div style='font-weight: bold'>Run record</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The run record of each task:<br />when it last started, when it<br />last ended, how, and when it<br />last passed.</div>")]
      style 24 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    1-. "<div>Opens the page, expands the<br />tree, runs a task or an<br />action, and sends input</div><div style='font-size: 70%'></div>" .->11
    2-. "<div>Runs the build script</div><div style='font-size: 70%'></div>" .->20
    11-. "<div>Asks for the dodo files, the<br />title, the tasks, a run and<br />input</div><div style='font-size: 70%'>[HTTP, JSON and server-sent events]</div>" .->13
    8-. "<div>Requires app.js and calls<br />createApp</div><div style='font-size: 70%'>[Node.js require]</div>" .->13
    13-. "<div>Reads the port and the title</div><div style='font-size: 70%'>[File read]</div>" .->22
    13-. "<div>Finds the configured Python<br />or python3 on the path, asks<br />its version and its doit, and<br />starts each child with it</div><div style='font-size: 70%'>[Process]</div>" .->5
    13-. "<div>Starts the parser of one dodo<br />file and reads its task list</div><div style='font-size: 70%'>[Process, JSON on stdout]</div>" .->16
    13-. "<div>Lists the processes under a<br />run each second</div><div style='font-size: 70%'>[Process]</div>" .->7
    13-. "<div>Makes the directory and gives<br />each run its own database<br />file</div><div style='font-size: 70%'>[File system]</div>" .->23
    13-. "<div>Reads the run records at the<br />start, and writes each start<br />and verdict of a whole task</div><div style='font-size: 70%'>[File read and write]</div>" .->24
    13-. "<div>Reads the run records of each<br />peer app</div><div style='font-size: 70%'>[File read]</div>" .->6
    16-. "<div>Imports the dodo file and<br />calls each task function</div><div style='font-size: 70%'>[Python import]</div>" .->3
    16-. "<div>Runs the task with its<br />dependencies</div><div style='font-size: 70%'>[Python import]</div>" .->4
    4-. "<div>Writes the database of the<br />run</div><div style='font-size: 70%'>[File write]</div>" .->23
    20-. "<div>Reads the dodoCtl block and<br />writes the assembled app<br />directory</div><div style='font-size: 70%'>[File read and write]</div>" .->9

  end
```

## 3.2 Components

The components of each container that has components.
A container with no components has no view here, for example a data file.

### Pages

The view `Components-public`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: DodoCtl - Pages"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>A person who opens the page,<br />expands the task tree, runs a<br />task or one action, and types<br />input for a running task.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff

    subgraph 10 ["DodoCtl"]
      style 10 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 11 ["Pages"]
        style 11 fill:#ffffff,stroke:#2e6295,color:#2e6295

        12("<div style='font-weight: bold'>Index</div><div style='font-size: 70%; margin-top: 0px'>[Component: HTML, JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Draws the task tree, starts a<br />run, follows its stream onto<br />every node it reaches, and<br />sends input.</div>")
        style 12 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      13("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>The process that serves the<br />page and the API, starts the<br />Python children and keeps the<br />run records.</div>")
      style 13 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    1-. "<div>Opens the page, expands the<br />tree, runs a task or an<br />action, and sends input</div><div style='font-size: 70%'></div>" .->12
    12-. "<div>Asks for the dodo files, the<br />title, the tasks, a run and<br />input</div><div style='font-size: 70%'>[HTTP, JSON and server-sent events]</div>" .->13

  end
```

### Node server

The view `Components-node`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: DodoCtl - Node server"]
    style diagram fill:#ffffff,stroke:#ffffff

    5("<div style='font-weight: bold'>Workspace venv</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The Python that the python<br />key of the configuration<br />names, or else python3 or<br />python on the path, with the<br />doit package; a configured<br />Python puts its directory<br />first on the path of each<br />child.</div>")
    style 5 fill:#999999,stroke:#6b6b6b,color:#ffffff
    6("<div style='font-weight: bold'>Peer app</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Other DodoCtl directories<br />whose run records the app<br />reads for the prerequisites.</div>")
    style 6 fill:#999999,stroke:#6b6b6b,color:#ffffff
    7("<div style='font-weight: bold'>ps</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The process list of the<br />operating system.</div>")
    style 7 fill:#999999,stroke:#6b6b6b,color:#ffffff
    8("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that requires<br />app.js and serves the app<br />under a path of its own.</div>")
    style 8 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 10 ["DodoCtl"]
      style 10 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 13 ["Node server"]
        style 13 fill:#ffffff,stroke:#2e6295,color:#2e6295

        14("<div style='font-weight: bold'>Server</div><div style='font-size: 70%; margin-top: 0px'>[Component: JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Reads the port and the title,<br />calls createApp and listens<br />with its handler on<br />node:http.</div>")
        style 14 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
        15("<div style='font-weight: bold'>App</div><div style='font-size: 70%; margin-top: 0px'>[Component: JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Serves the page, the API and<br />the health answer, checks the<br />prerequisites, starts the<br />Python children, streams a<br />run and writes the run<br />records.</div>")
        style 15 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      11("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML in a browser]</div><div style='font-size: 80%; margin-top:10px'>The page in the browser: the<br />task tree with its Run, Run<br />anyway and Log buttons, and<br />the input row.</div>")
      style 11 fill:#438dd5,stroke:#2e6295,color:#ffffff
      16("<div style='font-weight: bold'>Python children</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python 3]</div><div style='font-size: 80%; margin-top:10px'>The Python processes that the<br />server starts: the parser of<br />a dodo file, and the runners<br />of a task or of one action.</div>")
      style 16 fill:#438dd5,stroke:#2e6295,color:#ffffff
      22[("<div style='font-weight: bold'>App config</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The title, the port, the<br />Python, the dodo files with<br />their offered tasks and<br />prerequisites, and the peer<br />apps.</div>")]
      style 22 fill:#438dd5,stroke:#2e6295,color:#ffffff
      23[("<div style='font-weight: bold'>Run database</div><div style='font-size: 70%; margin-top: 0px'>[Container: doit database files]</div><div style='font-size: 80%; margin-top:10px'>One doit database file for<br />each task and for each action<br />run alone.</div>")]
      style 23 fill:#438dd5,stroke:#2e6295,color:#ffffff
      24[("<div style='font-weight: bold'>Run record</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The run record of each task:<br />when it last started, when it<br />last ended, how, and when it<br />last passed.</div>")]
      style 24 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    11-. "<div>Asks for the dodo files, the<br />title, the tasks, a run and<br />input</div><div style='font-size: 70%'>[HTTP, JSON and server-sent events]</div>" .->15
    8-. "<div>Requires app.js and calls<br />createApp</div><div style='font-size: 70%'>[Node.js require]</div>" .->15
    14-. "<div>Calls createApp and listens<br />with its handler</div><div style='font-size: 70%'>[Node.js require]</div>" .->15
    14-. "<div>Reads the port and the title</div><div style='font-size: 70%'>[File read]</div>" .->22
    15-. "<div>Reads the title, the Python,<br />the dodo files, their tasks<br />and prerequisites, and the<br />peer apps</div><div style='font-size: 70%'>[File read]</div>" .->22
    15-. "<div>Finds the configured Python<br />or python3 on the path, asks<br />its version and its doit, and<br />starts each child with it</div><div style='font-size: 70%'>[Process]</div>" .->5
    15-. "<div>Starts the parser of one dodo<br />file and reads its task list</div><div style='font-size: 70%'>[Process, JSON on stdout]</div>" .->16
    15-. "<div>Lists the processes under a<br />run each second</div><div style='font-size: 70%'>[Process]</div>" .->7
    15-. "<div>Makes the directory and gives<br />each run its own database<br />file</div><div style='font-size: 70%'>[File system]</div>" .->23
    15-. "<div>Reads the run records at the<br />start, and writes each start<br />and verdict of a whole task</div><div style='font-size: 70%'>[File read and write]</div>" .->24
    15-. "<div>Reads the run records of each<br />peer app</div><div style='font-size: 70%'>[File read]</div>" .->6

  end
```

### Python children

The view `Components-python`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: DodoCtl - Python children"]
    style diagram fill:#ffffff,stroke:#ffffff

    3("<div style='font-weight: bold'>Dodo file</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The dodo files of the user<br />that the configuration names,<br />with their task functions and<br />actions.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>doit</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The task runner of the Python<br />environment, which runs a<br />task with its dependencies<br />and judges each action.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 10 ["DodoCtl"]
      style 10 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 16 ["Python children"]
        style 16 fill:#ffffff,stroke:#2e6295,color:#2e6295

        17("<div style='font-weight: bold'>Dodo parser</div><div style='font-size: 70%; margin-top: 0px'>[Component: Python]</div><div style='font-size: 80%; margin-top:10px'>Imports one dodo file, calls<br />each task function and prints<br />the tasks with their actions<br />and nested doit calls as<br />JSON.</div>")
        style 17 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
        18("<div style='font-weight: bold'>Task runner</div><div style='font-size: 70%; margin-top: 0px'>[Component: Python]</div><div style='font-size: 80%; margin-top:10px'>Runs one whole task through<br />doit, and reports the start<br />and the verdict of each task<br />and action on fd 3.</div>")
        style 18 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
        19("<div style='font-weight: bold'>Action runner</div><div style='font-size: 70%; margin-top: 0px'>[Component: Python]</div><div style='font-size: 80%; margin-top:10px'>Runs one action of a task<br />through doit, as a task of<br />that one action under the<br />same name.</div>")
        style 19 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      13("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>The process that serves the<br />page and the API, starts the<br />Python children and keeps the<br />run records.</div>")
      style 13 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    13-. "<div>Starts the parser of one dodo<br />file and reads its task list</div><div style='font-size: 70%'>[Process, JSON on stdout]</div>" .->17
    13-. "<div>Starts a whole task, reads<br />its output and progress, and<br />writes input to it</div><div style='font-size: 70%'>[Process, stdin, stdout, stderr and fd 3]</div>" .->18
    13-. "<div>Starts one action, reads its<br />output, and writes input to<br />it</div><div style='font-size: 70%'>[Process, stdin, stdout and stderr]</div>" .->19
    17-. "<div>Imports the dodo file and<br />calls each task function</div><div style='font-size: 70%'>[Python import]</div>" .->3
    18-. "<div>Loads the dodo module</div><div style='font-size: 70%'>[Python import]</div>" .->3
    18-. "<div>Runs the task with its<br />dependencies</div><div style='font-size: 70%'>[Python import]</div>" .->4
    19-. "<div>Loads the dodo module</div><div style='font-size: 70%'>[Python import]</div>" .->3
    19-. "<div>Runs one action as a task of<br />its own</div><div style='font-size: 70%'>[Python import]</div>" .->4

  end
```

### Build script

The view `Components-build`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: DodoCtl - Build script"]
    style diagram fill:#ffffff,stroke:#ffffff

    2["<div style='font-weight: bold'>Maintainer</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>A person who assembles the<br />app into the app directory of<br />a Forge workspace.</div>"]
    style 2 fill:#08427b,stroke:#052e56,color:#ffffff

    9("<div style='font-weight: bold'>Forge workspace</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A workspace whose config.yaml<br />gives the dodoCtl block, and<br />which gets the assembled app<br />directory.</div>")
    style 9 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 10 ["DodoCtl"]
      style 10 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 20 ["Build script"]
        style 20 fill:#ffffff,stroke:#2e6295,color:#2e6295

        21("<div style='font-weight: bold'>Build app</div><div style='font-size: 70%; margin-top: 0px'>[Component: Python]</div><div style='font-size: 80%; margin-top:10px'>Copies the components, keeps<br />node_modules and .doit-db,<br />and writes app.config.json<br />from the dodoCtl block.</div>")
        style 21 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

    end

    2-. "<div>Runs the build script</div><div style='font-size: 70%'></div>" .->21
    21-. "<div>Reads the dodoCtl block and<br />writes the assembled app<br />directory</div><div style='font-size: 70%'>[File read and write]</div>" .->9

  end
```

## 3.3 Core Component Responsibilities

One list item for each component, with its file, the stages of 2.4 that it does, its one task and its boundary.
A change that goes across the boundary is a change to two components.
One of the components does each stage of 2.4.
If no component does a stage, no person wrote the code for that activity.

- **Server**, the file `server.js` — does a part of Prepare of 2.4, and is in the view `Components-node` of 3.2.
  Its one task: it reads `port` and `title`, gets the handler of App, and listens with `node:http`.
  Its boundary: it serves no route itself.
  A route added here is a route that a hub does not serve.
- **App**, the file `app.js` — does Prepare, Relay, Check, Record and Input of 2.4, and is in the view `Components-node` of 3.2.
  It also does a part of List and a part of Run.
  Its one task: it reads the app config, selects the route of each request, does the guards, and starts each child process.
  It also serves the files of `public/`, streams a run, keeps the child processes, and writes the run record.
  Its boundary: it reads no dodo file, and runs no action.
  A dodo file that the server reads is a file that doit does not see in the same way.
- **Dodo parser**, the program `app.js#parseDodo` — does a part of List of 2.4, and is in the view `Components-python` of 3.2.
  Its one task: it imports one dodo file, calls each `task_` function, and writes each task with its actions on stdout as JSON.
  Its boundary: it starts no doit.
  A list that starts doit is a list that runs a task.
- **Task runner**, the program `app.js#TASK_RUNNER` — does a part of Run of 2.4, for a task run, and is in the view `Components-python` of 3.2.
  Its one task: it runs one task through doit, and writes the start and the verdict of each task and action on its fourth pipe.
  Its boundary: its wrappers call the initial functions of doit and change nothing in a run.
- **Action runner**, the program `app.js#ACTION_RUNNER` — does a part of Run of 2.4, for an action run, and is in the view `Components-python` of 3.2.
  Its one task: it reads action `{n}` of the task from the dodo file.
  Then it gives doit a task of that one action, with the same name.
  Its boundary: it reads the action from the dodo file, and not from the request.
- **Index**, the file `public/index.html` — does no stage of 2.4, and is in the view `Components-public` of 3.2.
  Its one task: it shows the tree, starts each task or action that a person selects, and shows the stream on each node.
  Its boundary: it gets each task from the routes of 2.9, and keeps no other task data.
- **Build app**, the file `build/build_app.py` — does no stage of 2.4, and is in the view `Components-build` of 3.2.
  Its one task: it copies the app into the app directory of a Forge workspace.
  It also writes `app.config.json` from the block `dodoCtl` of the `config.yaml` of that workspace.
  Its boundary: it does not write, remove or go into `node_modules/` and `.doit-db/`.

How the components interact: Server gives each request to the handler of App.
Index calls the routes of 2.9, and reads the stream of a run.
App starts each Python child with its program as an argument of `-c`, and its values as arguments.
Dodo parser gives the task list on stdout.
Task runner and Action runner give the output on stdout and stderr, and Task runner gives the progress on a fourth pipe.
App writes the input of a run on the stdin of its child process.

**Node serves and spawns, and Python decides.**

The server selects the route, does the guards, and starts each child process.
It also reads the progress, the processes and the output of a run, and sends them as frames.
But the server also does some of the logic of the app.
It keeps the offered tasks in the sequence of the app config, examines if a prerequisite is met, and writes the run record.
doit and the Python children select each task and each action, and give each verdict.
The server parses no part of the logic of the app, thus, if you replace the kernel, you change the app.

## 3.4 Execution Flow

For each component of 3.3, how it does its work at run time.
Give its steps in their sequence, with the names that the code gives them.
Also give each branch, each retry and the parallel work.
Also give each sequence that the code selects, and that the data does not cause.
The sequence of the calls of each flow that the user can start is a dynamic view of `c4/workspace.dsl`.
This section refers to the rules of chapter 2, and does not give them again.

| Flow the user can start | Dynamic view |
|---|---|
| Open the page | `Dynamic-index-load` |
| Open a node of the tree | `Dynamic-index-load` |
| Run a task | `Dynamic-index-runTask` |
| Run a blocked task all the same | `Dynamic-index-runTask` |
| Run one action | `Dynamic-index-runAction` |
| Send a line of input | `Dynamic-index-send` |

When the page has the task list of a dodo file, a node of that file uses that list, and calls no route.

### Server

1. `main` reads `port` and `title` from `app.config.json`.
2. It calls `createApp` with the directory of `server.js` and the path of the app config.
3. It gives the handler to `http.createServer`, listens on `port`, and writes `{title} running at http://localhost:{port}`.
4. `main` runs only when `require.main === module`.

### App

1. `createApp` makes `root` absolute, reads the app config, and calls `findPython` with the field `python`, as 2.7 tells.
   `probePython` gets the version of that Python and the version of its `doit`, for `/healthz`.
2. It makes `.doit-db/`, reads the run record with `readRecords`, and marks each `running` entry as `fail` and `interrupted`.
3. `handler` selects the route by the method and by the path before `?`, and reads the query with `URLSearchParams`.
   A `GET` of a path that is not below `/api/` goes to `serveStatic`, which sends a file of `public/`.
4. For `GET /api/tasks`, `findDoDoEntry` does the guard Dodo file, and `parseDodo` starts Dodo parser.
   Then the route keeps the offered tasks in the sequence of `tasks`, and gives each `invokes` its configured path, or `null`.
5. For `POST /api/run/{task}`, the route does the guards Task name, Action index and Dodo file.
   With no `action` and no `force=1`, `unmetPrerequisites` does Check, with `latestRecord` and `staleLink`.
6. `dbFileFor` gives the run database, and the route starts the child process with `spawn`.
   The child process of a task run has four pipes, and that of an action run has three.
   `runningProcesses` keeps the child process by `runKey`.
7. For a task run, `recorderFor` writes `running` for the task, and writes each `progress` frame into the run record, in the sequence of the frames.
   For an action of a nested call, it gets the task list of that dodo file from Dodo parser.
   Then it marks each task below the call with the state of the action.
   At `done`, each task that it marked `running` gets the verdict of the run.
8. `progressFrame` reads each line of the fourth pipe, and drops a line that is not correct.
9. `readProcs` runs `ps -axo pid=,ppid=,args=` each second, keeps the processes below the child process, and sends a `procs` frame when they change.
10. Each part of stdout and stderr goes out as a frame.
    When stderr has `DatabaseException`, the route sends one more `stderr` frame with the line of 2.8.
11. `finish` sends `done` one time.
    A child process that cannot start gives `error` and `close`, and only the first ends the stream.
12. When the caller closes the connection before `done`, the route stops the child process.
13. For `POST /api/input/{task}`, `readJsonBody` reads the body, and the route finds the child process by `runKey`.
    Then it writes the text on the stdin of that child process.

### Dodo parser

1. It goes to the directory of the dodo file, and imports the file with `importlib`.
2. It calls each function whose name starts with `task_`, in the sequence of their names.
3. For each action, `describe` gives `cmd` for a string or a list of strings, and `python` for each other action.
4. `invokes` reads a `cmd` that is only one `doit` command.
   The command has `doit`, an optional `run`, an optional `-f` or `--file` with a file, and one or more task names.
   A different word that starts with `-`, a shell character, or no task name gives no `invokes`.
5. It writes the list as JSON on stdout.

### Task runner

1. It loads the dodo file with `get_module` of doit, which puts the directory of the file first on `sys.path`.
2. `Reporting`, a `ModuleTaskLoader`, loads each task of the file, and `wrap` wraps its `execute`.
   When a task starts, `wrap_action` wraps the `execute` of each of its actions.
3. Each wrapper writes `start`, then calls the initial function, then writes `pass` or `fail` by `BaseFail`, on file descriptor 3.
4. `DoitMain` runs the task with `--db-file`, and its exit code goes back to the server.

### Action runner

1. It loads the dodo file with `get_module`, and calls the function of the task.
2. It stops with a message when the file has no such task, or when the task is not one task.
   It also stops when the task has no action `{n}`.
3. It makes a task with the same name, only action `{n}`, and the `verbosity` of the task.
4. `OneAction`, a `TaskLoader2`, gives that task and the `DOIT_CONFIG` of the dodo file to `DoitMain`, with `--db-file`.

### Index

1. `loadPageFile` gets the dodo files and the title, and selects the dodo file of the page, as 2.7 tells.
2. `loadTasks` gets the task list, shows each offered task with `taskNode`, and opens each top-level task one level.
3. `buildTask` shows the dependencies, and then the actions, when a node opens.
   `containedNode` shows a task that is not offered, or that is above itself, as a node with no children.
   `taskListOf` gets the task list of each dodo file one time, and keeps it.
4. `startRun` sends the run, and reads the frames of the stream.
   A status of 409 makes the run target `Blocked`.
5. `descendantsOf` finds each run target below the run from the task lists, and `settleUnder` sets each of them.
6. A `progress` frame goes to `applyProgress`.
   A line `.  {task}` of stdout goes to `liveStart`, and a `procs` frame goes to `applyProcs`, with `commandIsAction`.
7. When the run fails, `failurePairs` reads the lines `TaskFailed - taskid:` and `Command failed:` of the output, and `readCall` marks the action that failed.
8. `sendInput` sends the text of the input row.
9. `expandAll` and `collapseAll` open and close the nodes, and run no task.

### Build app

1. `find_workspace` finds the nearest directory above, with a `config.yaml` that has `skillGroups`, or uses `--workspace`.
2. `load_skill_config` reads the block `dodoCtl`, and `assert_required_keys` stops when `title`, `serverPort` or `doDoFiles` is missing.
3. It copies each component to the app directory, and does not touch `node_modules/` and `.doit-db/`.
4. It writes `app.config.json`, reads it again, and stops when a key or a value is different.

## 3.5 Directory Structure

Where the files of the app are in the file system, and the rules that put them in layers.
The files at the root start and serve the app.
`public/` is the page, `build/` is the assembly into a Forge workspace, and `docs/` is the documents.
`tests/` is the unit tests and the trial dodo file.
The Python children are text in `app.js`, and not files.
`app.js#TASK_RUNNER` is the text `TASK_RUNNER` in `app.js`.

- `server.js` — Server
- `app.js` — App, and the text of Dodo parser, Task runner and Action runner
- `public/index.html` — Index
- `build/build_app.py` — Build app
- `app.config.json` — the app config of 2.6, for a trial in this directory, with `python` set to `null`
- `start.cmd` — starts `node server.js` in this directory on Windows
- `README.txt` — how to start the app and how to run its unit tests, for a person who did not write the app
- `tests/app.test.js` — the unit tests of App, Dodo parser, Task runner and Action runner, with `node:test`
- `tests/server.test.js` — the unit tests of Server, with `node:test`
- `tests/fixtures/dodo.py` — a dodo file with two tasks, `hello` and `after`, for a trial
- `.gitignore` — keeps `.doit-db/` out of git
- `.doit-db/` — the run record and the run database of 2.2, not in git
- `.imp-app.json` — the record of the commands that changed the app
- `docs/` — this document, its twin, the wireframe and the C4 model

**What is relocatable, and what that costs.**
A move of the app directory changes the keys of the run record, and each prerequisite then has no run on record.
You can copy the full directory to a different location, and run it there with no change.
This is possible because the app reads only the `app.config.json` of 2.6.
It calculates each path from its own directory.

A copy in a different directory needs no installed package.
It uses the Python that `python` gives, thus a relative `python` must be correct from the new directory.
With `python` set to `null`, it uses the Python of `PATH`.

## 3.6 Presentation Form

This section gives each "the user must be able to…" of 2.8, with the component that supplies it.
It also gives the shape that it has for a person (a control, a page or a shortcut), and how many there are.
It also gives the name that the user knows it by.

| Capability | Component | Form | Name the user sees |
|---|---|---|---|
| Open the page | Index | one page with one tree | the title of the app config |
| Open a node of the tree | Index | one toggle on each node that has children | `▸` and `▾` |
| Run a task | Index | one button on each node of a task | `Run` |
| Run a blocked task all the same | Index | one button on each node of a blocked task | `Run anyway` |
| Run one action | Index | one button on each node of an action, but not on the only action of a task, when that action does not open | `Run` |
| Send a line of input | Index | one text field and one button below each node of a running target | `Send` |

The buttons `Expand all` and `Collapse all`, and the button `Log` of each node, are not in the table.
They change only which part of the page you see, and each check stays correct when you remove them.

# 4. Coding — "How should the code be written?"

This chapter keeps the quality of the code high, and keeps the operation of the app the same on each platform.
It gives these items:

- the rules that the code obeys
- the tools that the code can use
- how the code stays safe
- the problems that occurred before
- how a person shows that the app obeys each rule
- the problems that stay.

## 4.1 Key Development Guidelines

- **`server.js` keeps its `listen` behind `require.main === module`, and `app.js` exports `createApp(options)`.**
  If not, when the hub of 2.10 loads the app, the app starts a second server adjacent to the server of the hub.
- **Every address the page emits is relative to the page: `./api/x`, never `/api/x`.**
  If not, a problem occurs when the hub serves the app below the prefix of 2.10.
  Then the page sends requests to the root of the hub, not to the app.
- **Only `findPython` selects an interpreter.**
  If a second location selects one, the page runs a different Python from the actions of the tasks.
- **Only `dbFileFor` makes the path of a run database.**
  Then the rule of one process for each database is in one location.
- **Progress comes only on the fourth pipe, never in the output.**
  Thus nothing that a task writes can look like progress, and the processes of the actions do not get the pipe.
- **Each run of a Python child gets doit through the Python interface of doit, and not through a `doit` command.**
  Thus one interpreter decides which doit runs.
- **No workspace, dodo file or port is in the code.**
  The app knows each of them only from the app config.

## 4.2 Implementation Guidelines and Tools

- Node 22 or a subsequent version, Python 3.10 or a subsequent version.
- **Node and Python use their standard libraries only.**
  No `npm install`, no `pip install`, no CDN, and no font that the page downloads when it opens.
  The app must run on a computer that has no installed packages.
- The Python of the workspace venv has doit 0.37.
  A task run uses `doit.doit_cmd.DoitMain` with `doit.cmd_base.ModuleTaskLoader`.
  An action run uses `DoitMain` with `doit.cmd_base.TaskLoader2` and `doit.task.dict_to_task`.
  The progress wraps `Task.execute(stream)` and the `execute(out, err)` of each action, and gives the verdict by `doit.exceptions.BaseFail`.
  A release of doit that changes one of them stops the runs or their progress.
- The server uses CommonJS modules, and the page is one HTML file with its style and its script.
- The server uses `node:http`, and the app serves the files of `public/`.
  Before, the app used the package `express` for the routes, the JSON body and the files of `public/`.
  That package needed `npm install` in each copy, thus now the app does these three operations.
- The unit tests use `node:test` and `node:assert`, and run with `node --test tests/app.test.js tests/server.test.js`.
  The tests that run a task need a Python with the `doit` package on `PATH`.
  Without it, these tests do not run, and each one gives the cause.
  The tests read the port from `app.config.json`, and do not change it.
- The app config, the run record and each frame are JSON in UTF-8.

## 4.3 Safety and Robustness

- **No secret on a command line.**
  Each other process can read a list of the processes, thus a password gets to Python only on `stdin`.
- **The guards of 2.9 are enforced again inside the Python kernel.**
  If not, when one route does not do a check, the server sends requests to the network behind it.
- **Every value that reaches the page is escaped, both quote forms included.**
  If not, a value from a request or from a file runs as markup in the page.
- **The page puts each value of a task into the page as text, and never into an attribute of markup.**
  `escapeHtml` does not change the quote characters, thus it is safe only for text.
- **A child process that cannot start answers one time.**
  `error` and `close` come both, and the second must not write to an answer that the first ended.
- **A closed connection stops its child process.**
  If not, a run continues after its page closed, and nobody reads its output.
- **Record writes the run record to a temporary file, and then changes the name of that file.**
  If not, a stop during a write leaves a run record that is not JSON, and each prerequisite has no run on record.
- **The server must stay on this computer.**
  Each task runs with the access of the user to all the files, thus the app is not safe on a network.
- **Do not make a guard wider to let a change operate.**
  A change that a guard stops is an incorrect change.

## 4.4 Platform Traps

Only the problems that gave a result that a person thought was correct, but that was incorrect:

- **doit keeps one database, and its database lets one process use it at a time.**
  A task that started during the run of a different task stopped with `DatabaseException: [Errno 35] Resource temporarily unavailable`.
  A task whose actions start doit again stopped in the same way.
  Now each task and each action run has its own database file, and a nested call uses the default database of its own directory.
- **`ModuleTaskLoader` reads the lines of the source of each task function, to put the tasks in a sequence.**
  A task function that the action runner makes in `-c` has no source lines.
  Thus the action run uses `TaskLoader2`, the custom loader that doit gives.
- **Python writes its output in blocks when stdout is a pipe.**
  The line `.  {task}` of a nested doit then came when the task next wrote, and not when it started.
  Now the two runners start with `-u`, and each child process gets `PYTHONUNBUFFERED=1`, which a nested doit also gets.

## 4.5 Verification Obligations

Each rule that this document gives, how a person shows that the rule is correct, and who shows it.
Each component of 3.3 is in one row or more.
This is necessary because no person can show that a component operates correctly if no row shows it.
To show that a rule is correct, a person must see the app do the operation that the rule tells.
It is not sufficient to read the code that must do that operation.

| Claim | Rule | Proven by | Performed by |
|---|---|---|---|
| Server starts nothing when a program requires `server.js` or `app.js`, and listens on `port` with its start line when it runs | 2.10, 4.1 | `requiring server.js starts nothing`; `node server.js listens on the port of app.config.json and answers /healthz` | the unit test, 2026-12-13: pass |
| App answers `GET /api/dodo-files` and `GET /api/app` from the app config, through the handler of `createApp` with no port | 2.9, 2.10 | `createApp returns a handler that answers /api/app and /api/dodo-files with no port bound` | the unit test, 2026-12-13: pass |
| App answers `GET /healthz` with the port, the dodo files and the Python that it found | 2.9 | `/healthz answers what the app resolved: the port, the dodo files and the Python` | the unit test, 2026-12-13: pass |
| App uses the `python` of the app config with no change, and the Python of `PATH` for `null`; a Python from the app config in a venv puts its directory first in `PATH` of each child process | 2.6, 2.7 | `python null finds python3 or python on PATH`; `python of the app config, relative to the app directory, is the Python of the runs, and its venv goes first on PATH`; `a python of the app config that is not there is used as it is, and the list gives its error` | the unit test, 2026-12-13: pass |
| App sends only the files of `public/`, and refuses each other path with 404 | 2.9 | `/ and /index.html answer the page from public/, and a path outside it is not there` | the unit test, 2026-12-13: pass |
| App refuses a task name, an index and a dodo file that the guards do not accept, with status 400 | 2.9 Task name, Action index, Dodo file | `the guards refuse a task name, an index and a dodo file with 400` | the unit test, 2026-12-13: pass; the test does not show that no child process starts |
| Dodo parser gives each task with each action, `kind`, `text` and `invokes`, and App keeps only the offered tasks in the sequence of the app config | 2.5, 2.9 | `the list gives the offered tasks in the order of the app config, with kind, text and invokes, and runs no action` | the unit test, 2026-12-13: pass |
| A dodo file that does not import gives status 500 with the stderr of Python, and a list starts no task | 2.9, 2.11 | `a dodo file that does not import gives 500 with the stderr of Python`; the list test, whose action that writes a file does not run | the unit test, 2026-12-13: pass |
| Task runner streams `stdout`, `progress` frames in the sequence of doit, and one `done` with `Pass` or `Fail` | 2.9, 2.8 | `a task run streams stdout, progress and one done, and writes the run record`; `a task that fails ends with Fail, and the run record says fail` | the unit test, 2026-12-13: pass |
| Action runner runs only action `{n}`, and an index that the task does not have ends with a `stderr` frame and `Fail` | 2.9 | `an action run runs only action n, and writes no run record` | the unit test, 2026-12-13: pass |
| App refuses a task run with a prerequisite that is not met, with 409 and the cause, for each cause of 2.7, and `force=1` runs it | 2.7, 2.9 Prerequisites | `a task run with a prerequisite that has no run on record is refused with 409`; `each cause of a prerequisite that is not met gives its reason`; `the newer record of a peer app counts`; `force=1 runs a task whose prerequisite is not met` | the unit test, 2026-12-13: pass; the cause `is still running` has no test |
| A task run writes its task, its dependencies and the tasks of a nested call into the run record, and an action run writes no entry | 2.4, 2.5 | `a task run writes the tasks of a nested doit call into the run record`; `an action run runs only action n, and writes no run record` | the unit test, 2026-12-13: pass; the dependencies of a task have no test |
| A task that is `running` when the app starts becomes `fail` and `interrupted` | 2.4 Re-entering midway | `a task that is running when the app prepares becomes fail and interrupted` | the unit test, 2026-12-13: pass |
| Two runs started together get a verdict each, each with a different database file, and no run gives `DatabaseException` | 2.11, 4.4 | `two runs started together each get a verdict and a database file of their own` | the unit test, 2026-12-13: pass |
| A line of input gets to a task that waits, and the same call for a task that does not run gets 404 | 2.9 | `a line of input gets to a task that waits for it`; `input for a task that does not run gets 404` | the unit test, 2026-12-13: pass |
| A closed connection stops the child process of its run | 2.4 Stopping midway, 4.3 | `a closed connection stops the child process of its run` | the unit test, 2026-12-13: pass |
| Index shows the tree, the status of each run target on each of its nodes, `Blocked` with Run anyway, and the output while it comes | 2.8 | the page with the trial app config and with a test dodo file: `Listed`, `Blocked`, Run anyway, `Pass`, `Fail`, `Running` with the input row | a browser, 2026-12-13 |
| Index shows each target below a run as the run gets to it, also through a nested call | 2.8 | a run of a task with dependencies, and a run of a task whose action is a nested call, on a test dodo file | a browser, 2026-12-13 |
| The page puts the output of a task into the page as text | 2.11, 4.3 | a task that writes `<b id=injected>bold</b>`: the log shows the text, and `document.getElementById('injected')` gives `null` | a browser, 2026-12-13 |
| Mounted by a hub below a prefix, the page loads and sends each request through the prefix | 2.10, 4.1 | `a hub that strips its prefix serves the page and the API below it`; `every address that the page uses is relative to the page` | the unit test, 2026-12-13: pass |
| Build app writes `app.config.json` from the block `dodoCtl`, and does not touch `node_modules/` and `.doit-db/` | 3.3, 2.4 | — | *not verified*: `build/build_app.py` read |

**The row not verified** is the check that a person or an agent must write.
A unit test with `unittest` can run `build/build_app.py` with `--dry-run` on a test workspace.
The unit tests of `node:test` prepare the app on a temporary directory of their own, with a dodo file of test tasks.
Thus they do not write the run record of the app directory.
The states of the page need a browser, on a copy of the app on a different port.

## 4.6 Defects

Each location where the app does an operation that chapter 2 tells it not to do.
Give each one with the location where a person saw it, and the problems that it causes:

- **The server decides the logic of the app.**
  `app.js` keeps the offered tasks, decides each prerequisite, and writes the run record, against 3.3.
  The Python children are text in `app.js`, not files, thus no unit test of Python can call them.
- **The guards of 2.9 are only in the server.**
  The Python children get the values that the server examined, and do not examine the task name or the dodo file again, against 4.3.
- **The app does not examine the schema of the app config.**
  With no `port`, the server gets requests on a port that the operating system selects, against 2.6.
  The app uses the defaults of 2.7 for `title`, `doDoFiles` and `peerApps`, and gives no message.
- **The server gets requests on all the network interfaces.**
  `server.js` gives `listen` no host, against 4.3, and a different computer of the network can run a task.
- **The input row shows for each run, on each node of its run target.**
  The page cannot know if a task reads stdin.
  It was seen on 2026-10-07, on probe dodo files.
- **A closed page stops the child process of a run, but not the processes that an action of it started.**
  They continue to their end, and no person reads their output.
  It was seen on 2026-10-07 with a probe action `sleep 6`, for a task run and for an action run.
- **Two processes of the app that use one app directory each keep a copy of the run record in memory.**
  An example is the app's own server and a hub that mounts the same directory.
  Each process writes its full copy, and does not read the file again first.
  Thus a write erases the entries that the other process wrote, and a prerequisite that passed shows `has no run on record`.
  One process for each app directory prevents this result, and a read of the file before each write removes it.
- **The script of the page tells that it does not read the query parameter `file`, but it reads it.**
  The comment above `currentFile` in `public/index.html` is incorrect, and 2.7 gives the operation of the code.
- **Build app copies `package.json` and `package-lock.json`, and requires `serverPort`.**
  `build/build_app.py` stops with `missing component` because these two files are not there, against 3.5.
  When they are there, it writes an app config with `serverPort` and with no `port`, against 2.6.
  It also keeps `node_modules/`, which the app does not use now.
