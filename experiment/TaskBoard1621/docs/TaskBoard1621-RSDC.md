# TaskBoard1621 - RSDC

> [[RSDC-Standard]]  `2026-11-28`  `ff9f1b920853`
> [[data-types]]  `2026-11-26`  `8517344bb56a`
> [[RSDC-App-tmp]]  `2026-12-03`  `3f7421ea03c7`
> [[ASD-STE100_ISSUE9.pdf]]  `2026-12-03`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-03`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: browser, filter, history, icon, child process, header note, hub, JSON, kernel, Markdown, mermaid, model, port, row, stdin, stdout, subsection, task, task summary, technical word, timeout, workspace.

- **App**: TaskBoard1621 — a page that shows each task of the task summary of the workspace as one row, with its number, its title and its status.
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

- **The user** — a person who works in the workspace, and who must see all the tasks and their status quickly.
- **Callers** — each program or page that calls the app for the user: the page that a person uses, an AI agent, or a script.

## 1.2 Core Vision

The user opens one page, and sees each task of the workspace as one row.
Each row gives the number, the title and the status of one task.
The user can also see the number of the tasks of each status, and can show only the tasks of one status.
The app shows the tasks as the task summary gives them, and changes no task.

## 1.3 Current Pain Points

Today the user opens the task summary, a Markdown file, and reads its tables as text.
The app shows the same tasks on a page, on the computer of the user.
The app does not change a task, and it does not show the text of a task file.

- **The task summary has more than one table.**
  The user must find the table that has all the tasks, and can read a table that has only some tasks.
- **A row of a Markdown table is long text.**
  The number, the title and the status are between other columns, and the user can read the incorrect column.
- **A status is only an icon.**
  The user must find the meaning of each icon in the legend at the end of the file.
- **The user must count the tasks of one status manually.**
  The table of all the tasks has some hundred rows, and the user can count incorrectly.
- **The tasks of one status are between the tasks of the other statuses.**
  To find the tasks that are not complete, the user must read all the rows.

## 1.4 System Goals

- **All the tasks, one row each** — the app shows each task of the table of all the tasks, and only those tasks, with one row for each task.
- **Status in words** — each row gives the status icon and its name.
- **Status at a glance** — the user sees the number of the tasks of each status, and can show only the tasks of one status.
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
- **User** — the user of 1.1, the person who uses the page.
- **Task** — one item of work of the workspace, identified by its number, for example `162` or `162.1`.
- **Status** — the state of a task, given as one icon: ⬜, 🔄, ⏸, ✅ or ⊘.
- **Refusal** — an outcome that gives a message and an error code, and no row.

## 2.2 Artifact Types

Each type of data that the app uses: its definition, its purpose, and the content that it must have.
The data is of three types:

- **external inputs**, which come from a source external to the app, and stay after each call.
- **records**, which the app writes and keeps after the call that wrote them.
- **one-run data**, which stays only for one run, and which can come from all sources.
  For the app, a run is one call.

**External inputs**

- **App config** — the file `app.config.json` in the directory of the app.
  It gives the title, the host, the port, the Python that runs the kernel, the task summary and the time limit of a call.
- **Task summary** — the Markdown file that the field `summaryFile` of the app config gives, relative to the directory of the app.
  Its section `## 3. 所有 Task` has a table with one row for each task, and the columns `Task`, `Title` and `Status`.

**Records**

- The app writes no record.

**One-run data**

- **The request** — the data that a caller sends in one call: a request for the tasks, with no other data.
- **The outcome** — the answer of the app to that call: the list of the rows and their number, or a refusal.

## 2.3 System Context

The persons and programs that use the app, and the external systems that the app connects to: the view `SystemContext` of `c4/workspace.dsl`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["System Context View: TaskBoard1621"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>Reads the tasks on the page.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Task summary</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The Markdown file of the<br />workspace that lists all the<br />tasks in a table.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that mounts the<br />request handler of the app<br />under a path of its own.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>TaskBoard1621</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Shows each task of the task<br />summary file of the workspace<br />as one row, with its number,<br />its title and its status.</div>")
    style 4 fill:#1168bd,stroke:#0b4884,color:#ffffff

    1-. "<div>Reads the tasks</div><div style='font-size: 70%'></div>" .->4
    4-. "<div>Reads the table of all the<br />tasks</div><div style='font-size: 70%'>[File read]</div>" .->2
    3-. "<div>Mounts the request handler</div><div style='font-size: 70%'>[JavaScript]</div>" .->4

  end
```

## 2.4 Dataflow

How data moves between the activities of the app.
This section gives the stages, and the data that each stage reads and writes.
It also gives the writer of each piece of data, and the stages and roles that can read it.
It also gives the sequence that the data causes.
A call has these stages, in this sequence:

- **Relay** gets the request of the caller, and gives a request for the tasks to Decide, with the task summary of the app config.
- **Decide** reads the task summary, and writes the outcome: the rows of the tasks, or a refusal.

### Read/Write Table

Each row is one piece of data.
This table is the one location that gives the data that each stage reads and writes.
For each piece of data, it is also the one location that gives the type, the writer, and each stage or role that reads it.
No diagram gives this information again.

- **Type** — an external input, one-run data or a record, as 2.2 gives their definitions.
- **Written by** — each stage or role that writes it.
  An external input has no writer.
  A role that changes an external input manually is in brackets.
- **Made from** — for a record only: the data that the writer puts into the record, or uses to make its content.
  The writer reads each piece of data that this column names.
  Data that only controls the writer (for example, the app config) is not in this column.
- **Read by** — each stage or role that reads it.
  A stage that reads a record and also writes it is in the two columns: it edits the record in turn.

| Data | Type | Written by | Made from | Read by |
|---|---|---|---|---|
| app config | external input | (user) | — | Relay |
| task summary | external input | (user) | — | Decide |
| request | one-run data | caller | — | Relay |
| outcome | one-run data | Decide | — | Relay, caller |

The roles external to the app: the caller supplies the request and reads the outcome.
The user can change the app config manually between two starts of the app.
The user changes the task summary when a task changes, and the next call reads the change.

### Data Read/Write Rules

This section gives the information about the data of the table that the table cannot show.
For each piece of data, it tells where the data applies, and if the writer writes the data fully.
It also tells if the data stays the same after the writer writes it, and which stage or role removes it:

- **External inputs** have no stage as their writer, and each stage that reads one only reads it.
- **The request and the outcome** stay only during the call.
  The app keeps no part of them.
  No other item keeps them, thus no item removes them.
- **The app config** is read one time, when the app starts.
  A change to it has no effect until the app starts again.
- **The task summary** is read again in each call.
  Thus, a change to it shows at the next call, with no new start of the app.

### Order Imposed by the Data

- **Relay before Decide** — Decide reads the task summary that Relay gives it from the app config.
- No stage reads what a later stage writes.

### Exception Paths

- **Ending with nothing written** — each call ends with nothing written, because the app writes no record.
  When the task summary cannot be read, Decide gives a refusal with the code `no_summary`.
  When the task summary has no table of all the tasks, or that table has no task, Decide gives a refusal with the code `no_tasks`.
- **Stopping midway** — when Decide does not answer in the time that the app config gives, Relay stops it.
  Then the caller gets a refusal with the code `kernel_failed`.
  When the app found no Python when it started, each request for the tasks gets status 503 and a refusal with the code `no_python`.
- **Re-entering midway** — no stage runs alone: each call runs Relay and then Decide again, with no data from a previous call.

## 2.5 Naming and Data Structures

How the app gives names to the data that it writes or reads, and the structure of that data.

- **The request** — a `GET` request with no body.
  Relay gives Decide the JSON object `{"op": "tasks"}` in UTF-8.
- **The outcome** — a JSON object in UTF-8, with the field `ok` in each outcome.

The outcome's fields:

| Field | Meaning |
|---|---|
| `ok` | `true` when the outcome has the rows, `false` for a refusal |
| `tasks` | the list of the rows, in the sequence of the table of all the tasks |
| `count` | the number of the rows |
| `counts` | the number of the rows of each status, one item for each status, in the sequence in which the statuses first occur in the rows |
| `error` | the code of a refusal |
| `message` | a sentence for the user that tells why the app refused the request |

The fields of each row:

| Field | Meaning |
|---|---|
| `number` | the number of the task, from the text `[[Task N]]` of the column `Task` |
| `title` | the text of the column `Title` |
| `status` | the status icon of the column `Status` |
| `statusLabel` | the name of the status icon |

The fields of each item of `counts`:

| Field | Meaning |
|---|---|
| `status` | the status icon, as in the rows |
| `statusLabel` | the name of the status icon |
| `count` | the number of the rows with this status |

The fields that hold code labels, with all the code labels that each field can hold:

| Field | Values |
|---|---|
| `status` | `⬜`, `🔄`, `⏸`, `✅`, `⊘`, or the text of the column when it has no known icon |
| `statusLabel` | `尚未開始`, `進行中`, `等待中`, `完成`, `取消`, `未知` |
| `error` | `bad_op`, `no_summary`, `no_tasks`, `kernel_failed`, `no_python`, `method`, `not_found` |

## 2.6 Config Schemas

The fields that the configuration file of the app must have, and the constraints between them.
The app reads its own `app.config.json` and no other configuration file.
If the file does not have a field, the app gives a message that the field is missing.
The app does not supply a value for the field.
When the file is not valid JSON, the app does not start, and Node shows the error of the parser.

The fields of `app.config.json`:

| Field | Meaning | Allowed values | What changing it costs |
|---|---|---|---|
| `title` | the name of the app in `/healthz` and in the line that the server writes when it starts | text | nothing but the name that a person sees |
| `host` | the address on which the server gets requests | an IP address; `127.0.0.1` lets only this computer get access | a different address lets more computers get access |
| `port` | the port of the server | a free port, 1 to 65535 | each bookmark and each hub entry must change to the new port |
| `python` | the Python that runs the kernel | `null`, to find `python3` and then `python`, or the path of a Python 3 | a Python that does not start makes each request a refusal with `no_python` |
| `summaryFile` | the task summary, relative to the directory of the app | the path of a Markdown file | a different file shows the tasks of a different workspace |
| `kernelTimeoutMs` | the longest time, in milliseconds, that one call of Decide can use | a positive integer | a smaller value can stop a slow computer with `kernel_failed` |

## 2.7 Derivation Rules

How the app gets each value that it does not see directly.

### The Python that runs the kernel

- The app uses the `python` of 2.6 when it is not `null`, because the user selected it.
  Else it uses the first of `python3` and `python` that starts and gives its version.
  This is because a computer can have one of the two names only.
- The app must not use a Python that did not start: a name on the path that does not start is not a Python.
- When no Python starts, `/healthz` gives `"ok": false` and `"python": null`, and each request for the tasks gets a refusal with the code `no_python`.

### The rows of the tasks

- Decide reads only the section with the heading `## 3. 所有 Task`.
  The other tables of the task summary show only some tasks, and the same task can be in two tables.
- A row is a task only when its column `Task` has the text `[[Task N]]`.
  The number of the row is `N`, with no tree mark, for example `162.1` from `└─ [[Task 162.1]]`.
- The status of a row is the first known icon in its column `Status`.
  When the column has no known icon, the status is the text of the column, and its name is `未知`.

### The number of the tasks of each status

- Decide counts the rows of each status, and the sum of the counts is the number of the rows.
- A status that no row has gets no item.
  Thus, the page shows only the statuses that the workspace uses.
- Decide counts all the rows, and the filter of the page does not change the counts.
  This is because the counts tell the state of the workspace, and the filter only selects the rows that the user reads.

## 2.8 Presentation Contract

This section tells the data that the app can show, and the persons who can see it.
It also tells which procedures it must be possible for the user to start.
Last, it tells if the data that the user sees agrees with the operation that the app does.

**What the app's output makes plain**

- **A refusal is not an empty list.**
  The page shows the message of a refusal, and shows no table.
  If the page shows an empty table, the user thinks that the workspace has no task.
- **The number of the rows.**
  Below the table, the page gives the number of the tasks that it shows.
  The user can compare this number with the task summary.
  When the filter shows only some rows, the line gives the number of the rows shown and the number of all the rows.
  If the line gives only the rows shown, the user thinks that the workspace has fewer tasks.
- **The counts of each status are for all the tasks.**
  Above the table, the page gives the number of the tasks of each status, also when the filter shows only one status.

**The questions every presentation answers**

1. *Which data does the user see when there is no result?
   Where does the app show the number of the items that it did not use?*
   When there is no result, the page shows the message of the refusal, and no table.
   The app does not count the rows of the other tables.
   Each task of those tables is also in the table of all the tasks.
2. *Which flows can the user start?
   For the flows that the user cannot start, which is the cause?*
   The user must be able to open the page and see each task as one row.
   The user must also see the number of the tasks of each status, and can show only the tasks of one status.
   There is no flow that the user cannot start.
3. *Did a person see that each retrieval operates correctly in the user's own environment?*
   The app reads one file of this computer.
   A request to the route of the tasks gave 295 rows, and the table of all the tasks has 295 rows.
   No person saw the page in a browser.
4. *If a person can also get the material from a location that is not this app, does the app give that address?*
   The page does not give the path of the task summary.
   `/healthz` gives the field `summaryFile` of the app config.
5. *After the user makes the view smaller, does the number on the screen agree with the items of the next step?*
   The filter makes the view smaller, and the line below the table gives the number of the rows shown.
   The page has no next step: the user only reads the rows.
6. *Which limit does the app put on the number of items for one step?
   How does the app reject a larger number, and can the step stop before it does all the items?*
   The app puts no limit on the number of the rows.
   A step can stop before its end only when Decide does not answer in `kernelTimeoutMs`, and then it gives no row.
7. *Which step must a user do after the app rejects a request of the user?*
   The user reads the message, corrects the task summary or the field `summaryFile`, and opens the page again.
8. *Which persons can get access to the app with its default configuration?
   Who knows when that access becomes larger?*
   With `host` `127.0.0.1`, only the persons who use this computer.
   Access becomes larger only when a person changes `host` in `app.config.json`, and that person knows it.

## 2.9 HTTP API

Each route that a caller — the page, an AI agent, a script — can call over HTTP.
It also gives the stages of 2.4 that each call runs.

A caller gets access to the app only through these routes, or through the handler that a hub mounts.
A caller does not import a different module of the app, and does not read its internal files.

- `GET /`, `GET /index.html`, `GET /app.css`, `GET /page.js` — runs no stage.
  - **Takes** — no data
  - **Answers** — the page, its style sheet and its script
  - **Refuses** — each other path, with status 404 and the code `not_found`
- `GET /api/tasks` — runs Relay and Decide.
  - **Takes** — no data
  - **Answers** — status 200 with the outcome: the rows, or a refusal
  - **Refuses** — through the guard below: **Fixed file**.
    A different method, with status 405 and the code `method`.
    No Python, with status 503 and the code `no_python`
- `GET /healthz` — runs no stage.
  - **Takes** — no data
  - **Answers** — the values that the app found when it started, and if the task summary is there
  - **Refuses** — no request: the answer has no secret

**Guards**

- **Fixed file** — accepts no path, no file name and no query from the caller.
  Decide reads only the file that `summaryFile` of the app config gives.
  It controls `GET /api/tasks`.

## 2.10 Mountable Handler

How a hub serves the app: when the hub starts, it requires `app.js` and calls `createApp(options)` one time.

- `mountedAt` — the path prefix below which the app gets requests.
  The hub removes this prefix from each request before the request gets to the handler.
- `appDir` — the directory of the app, where the handler finds `app.config.json`, the page and the kernel.
  When it is missing, the directory of `app.js`.
- `config` — the content of `app.config.json`, when the hub read it before.
  When it is missing, the handler reads the file.

The handler does not read `mountedAt`.
It answers each request by the path that stays after the hub removed the prefix.
The page sends each request to an address relative to itself, thus the page operates below each prefix.

It gives the `(req, res)` handler, or a promise of that handler.
That handler serves the routes of 2.9, with their guards, as the app's own server does.
If a program loads `app.js`, no part of the app starts.
When `app.config.json` is missing or is not valid JSON, `createApp` stops with the error, and gives no handler.

## 2.11 Invariants

Rules that apply in each stage and each route, with no exception:

- **Each outcome has `ok`, and a refusal has no `tasks`.**
  If a refusal has rows, a caller can show them as the tasks of the workspace.
- **The app writes no file.**
  If it writes a file, it can change the task summary that the user keeps.
- **Only the app config selects the task summary.**
  If a caller can give a path, the app can show each file that the computer has.

The goals of 1.4, and the rules that keep them:

| Goal | Carried by |
|---|---|
| All the tasks, one row each | 2.7 The rows of the tasks |
| Status in words | 2.5 `statusLabel`, 2.7 The rows of the tasks |
| Status at a glance | 2.5 `counts`, 2.7 The number of the tasks of each status, 2.8 |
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

  subgraph diagram ["Container View: TaskBoard1621"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>Reads the tasks on the page.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Task summary</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The Markdown file of the<br />workspace that lists all the<br />tasks in a table.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that mounts the<br />request handler of the app<br />under a path of its own.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 4 ["TaskBoard1621"]
      style 4 fill:#ffffff,stroke:#0b4884,color:#0b4884

      10("<div style='font-weight: bold'>Python scripts</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python]</div><div style='font-size: 80%; margin-top:10px'>Reads the task summary file<br />and decides each row.</div>")
      style 10 fill:#438dd5,stroke:#2e6295,color:#ffffff
      12[("<div style='font-weight: bold'>App config</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The title, the host, the<br />port, the Python, the task<br />summary file and the time<br />limit of the app.</div>")]
      style 12 fill:#438dd5,stroke:#2e6295,color:#ffffff
      5("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML, CSS, JavaScript]</div><div style='font-size: 80%; margin-top:10px'>The page in the browser that<br />shows the tasks as a table.</div>")
      style 5 fill:#438dd5,stroke:#2e6295,color:#ffffff
      7("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>Serves the page and relays<br />each request for the tasks to<br />the Python kernel.</div>")
      style 7 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    1-. "<div>Reads the tasks</div><div style='font-size: 70%'></div>" .->5
    5-. "<div>Requests the tasks</div><div style='font-size: 70%'>[HTTP, JSON]</div>" .->7
    7-. "<div>Reads the settings</div><div style='font-size: 70%'>[JSON file]</div>" .->12
    7-. "<div>Starts the kernel for each<br />tasks request</div><div style='font-size: 70%'>[Child process, JSON on stdin]</div>" .->10
    10-. "<div>Reads the table of all the<br />tasks</div><div style='font-size: 70%'>[File read]</div>" .->2
    3-. "<div>Mounts the request handler</div><div style='font-size: 70%'>[JavaScript]</div>" .->7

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

  subgraph diagram ["Component View: TaskBoard1621 - Pages"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>Reads the tasks on the page.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff

    subgraph 4 ["TaskBoard1621"]
      style 4 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 5 ["Pages"]
        style 5 fill:#ffffff,stroke:#2e6295,color:#2e6295

        6("<div style='font-weight: bold'>Index</div><div style='font-size: 70%; margin-top: 0px'>[Component: HTML, JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Requests the tasks from the<br />server, shows the counts of<br />each status, filters the rows<br />by status, and shows each<br />task as one row or the<br />message.</div>")
        style 6 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      7("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>Serves the page and relays<br />each request for the tasks to<br />the Python kernel.</div>")
      style 7 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    1-. "<div>Reads the tasks</div><div style='font-size: 70%'></div>" .->6
    6-. "<div>Requests the tasks</div><div style='font-size: 70%'>[HTTP, JSON]</div>" .->7

  end
```

### Node server

The view `Components-node`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: TaskBoard1621 - Node server"]
    style diagram fill:#ffffff,stroke:#ffffff

    3("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that mounts the<br />request handler of the app<br />under a path of its own.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 4 ["TaskBoard1621"]
      style 4 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 7 ["Node server"]
        style 7 fill:#ffffff,stroke:#2e6295,color:#2e6295

        8("<div style='font-weight: bold'>Server</div><div style='font-size: 70%; margin-top: 0px'>[Component: JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Listens on the host and the<br />port of the app config.</div>")
        style 8 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
        9("<div style='font-weight: bold'>App</div><div style='font-size: 70%; margin-top: 0px'>[Component: JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Answers each request: the<br />page, the health check and<br />the tasks.</div>")
        style 9 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      10("<div style='font-weight: bold'>Python scripts</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python]</div><div style='font-size: 80%; margin-top:10px'>Reads the task summary file<br />and decides each row.</div>")
      style 10 fill:#438dd5,stroke:#2e6295,color:#ffffff
      12[("<div style='font-weight: bold'>App config</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The title, the host, the<br />port, the Python, the task<br />summary file and the time<br />limit of the app.</div>")]
      style 12 fill:#438dd5,stroke:#2e6295,color:#ffffff
      5("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML, CSS, JavaScript]</div><div style='font-size: 80%; margin-top:10px'>The page in the browser that<br />shows the tasks as a table.</div>")
      style 5 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    5-. "<div>Requests the tasks</div><div style='font-size: 70%'>[HTTP, JSON]</div>" .->9
    8-. "<div>Creates the request handler</div><div style='font-size: 70%'>[JavaScript]</div>" .->9
    9-. "<div>Reads the settings</div><div style='font-size: 70%'>[JSON file]</div>" .->12
    9-. "<div>Starts the kernel for each<br />tasks request</div><div style='font-size: 70%'>[Child process, JSON on stdin]</div>" .->10
    3-. "<div>Mounts the request handler</div><div style='font-size: 70%'>[JavaScript]</div>" .->9

  end
```

### Python scripts

The view `Components-scripts`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: TaskBoard1621 - Python scripts"]
    style diagram fill:#ffffff,stroke:#ffffff

    2("<div style='font-weight: bold'>Task summary</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The Markdown file of the<br />workspace that lists all the<br />tasks in a table.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 4 ["TaskBoard1621"]
      style 4 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 10 ["Python scripts"]
        style 10 fill:#ffffff,stroke:#2e6295,color:#2e6295

        11("<div style='font-weight: bold'>Tasks</div><div style='font-size: 70%; margin-top: 0px'>[Component: Python]</div><div style='font-size: 80%; margin-top:10px'>Answers one tasks request<br />from stdin with the rows of<br />the task summary file and the<br />counts of each status as JSON<br />on stdout.</div>")
        style 11 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      7("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>Serves the page and relays<br />each request for the tasks to<br />the Python kernel.</div>")
      style 7 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    7-. "<div>Starts the kernel for each<br />tasks request</div><div style='font-size: 70%'>[Child process, JSON on stdin]</div>" .->11
    11-. "<div>Reads the table of all the<br />tasks</div><div style='font-size: 70%'>[File read]</div>" .->2

  end
```

## 3.3 Core Component Responsibilities

One list item for each component, with its file, the stages of 2.4 that it does, its one task and its boundary.
A change that goes across the boundary is a change to two components.
One of the components does each stage of 2.4.
If no component does a stage, no person wrote the code for that activity.

- **Index**, the files `public/index.html` and `public/page.js` — does no stage of 2.4, and is in the view `Components-public` of 3.2.
  Its one task: it gets the outcome of `GET /api/tasks`, and shows the counts, the filter and each row, or the message of a refusal.
  Its boundary: it knows no rule of the task summary.
  The filter only selects rows from the rows that it got, and it calculates no count of a status.
  A rule that it adds itself is a rule that a different caller does not get.
- **Server**, the file `server.js` — does no stage of 2.4, and is in the view `Components-node` of 3.2.
  Its one task: it reads `app.config.json` and listens on its `host` and `port` with the handler of App.
  Its boundary: it serves no route itself.
  A route added here is a route that a hub does not serve.
- **App**, the file `app.js` — does Relay of 2.4, and is in the view `Components-node` of 3.2.
  Its one task: it selects the route of each request, serves the page, and starts Tasks for each request for the tasks.
  Its boundary: it makes no decision about a task.
  A rule of a task written here is a rule that a different relay does not keep.
- **Tasks**, the file `scripts/tasks.py` — does Decide of 2.4, and is in the view `Components-scripts` of 3.2.
  Its one task: it reads the task summary, finds the table of all the tasks, and makes one row for each task.
  It also counts the rows of each status.
  Its boundary: it reads only stdin, its environment and the task summary, and writes only stdout.
  A write here lets the app change the task summary.

How the components interact: Index sends the request of a route to App and gets its answer.
App sends one JSON request on the stdin of the child process Tasks, with the path of the task summary in its environment.
App reads one JSON outcome on its stdout.
Server gives the requests of its port to App.

**Node serves and spawns, and Python decides.**

The server selects the route, finds the path of the task summary from the app config, and sends only the operation to the kernel.
The kernel makes each decision about a section, a row, a number and a status.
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
| Open the page and see each task as one row, and the counts of each status | `Dynamic-index-load` |
| Show only the tasks of one status | — : the filter stays in the page and calls no route |

### Index

1. When the page opens, `page.js` gets `./api/tasks`.
2. When `ok` is `true`, `render` writes `countsHtml` of `counts` into `statusCounts`, and puts one option for each status of `statusOptions` into `statusFilter`.
   Then it shows `statusCounts`, `filterBar` and the table `tasks`, and calls `renderRows`.
3. When `ok` is not `true`, or the request gets no answer, `showMessage` writes the message into `message`, and the table stays hidden.
4. `renderRows` writes into `rows` one row for each task that `filterRows` keeps for the value of `statusFilter`.
   It writes `countText` of the rows shown and of all the rows into `count`.
5. A change of `statusFilter` calls `renderRows` again, and calls no route.
6. `escapeHtml` escapes each value before the page writes it.

### Server

1. `start` calls `readConfig`, makes an HTTP server with `createApp`, and calls `listen` with `port` and `host`.
2. `start` runs only when Node starts `server.js` directly.

### App

1. `createApp` reads the config, calls `findPython` one time, finds the path of `summaryFile` from the app directory, and keeps the time when it started.
2. The handler selects the route by the method and the path.
3. For `GET /api/tasks`, `runKernel` starts Tasks with the path of the task summary in `TASKBOARD_SUMMARY_FILE`, and writes `{"op": "tasks"}` on stdin.
4. `runKernel` kills the child process after `kernelTimeoutMs`.
5. It parses stdout as JSON, and sends it.
   When stdout is not JSON, it sends a refusal with `kernel_failed`.

### Tasks

1. `main` reads stdin as JSON, and gets the path of the task summary from `TASKBOARD_SUMMARY_FILE`.
2. `handle` gives a refusal for an operation that is not `tasks`, and reads the file.
3. `parse_summary` finds the section `## 3. 所有 Task`, reads the header row of its table, and skips the separator row.
4. For each row, it finds `[[Task N]]` in the column `Task`, and calls `status_of` for the column `Status`.
5. `count_by_status` counts the rows of each status, and `handle` puts the result into `counts`.
6. `main` writes the outcome or the refusal on stdout.

## 3.5 Directory Structure

Where the files of the app are in the file system, and the rules that put them in layers.
The files at the root start and serve the app.
`public/` is what the browser loads.
`scripts/` is the kernel.
`tests/` is the unit tests.
`docs/` is the documents.

- `server.js` — Server
- `app.js` — App
- `app.config.json` — the app config of 2.6
- `public/index.html`, `public/page.js` — Index
- `public/app.css` — the style sheet of the page
- `scripts/tasks.py` — Tasks
- `tests/test_tasks.py` — the unit tests of Tasks
- `tests/server.test.js` — the unit tests of Server and App
- `start.cmd` — starts the app on Windows
- `README.txt` — how to start the app, and its files
- `docs/` — this document, its twin, the wireframe, the history of the requests and the C4 model

**What is relocatable, and what that costs.**
The full directory can move.
A move of one file out of it breaks the app, because App finds the page, the kernel and the config from its own directory.
When the directory moves, `summaryFile` must change, because it is relative to the directory of the app.
This is possible because the app reads only the `app.config.json` of 2.6.
It calculates each path from its own directory.

## 3.6 Presentation Form

This section gives each "the user must be able to…" of 2.8, with the component that supplies it.
It also gives the shape that it has for a person (a control, a page or a shortcut), and how many there are.
It also gives the name that the user knows it by.

| Capability | Component | Form | Name the user sees |
|---|---|---|---|
| Open the page and see each task as one row | Index | one page with one table of three columns | TaskBoard1621 |
| See the number of the tasks of each status | Index | one list above the table, one item for each status | the icon and the name of each status |
| Show only the tasks of one status | Index | one select above the table | Status |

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
- **Each rule of the task summary is in the kernel only.**
  If the page or the server reads the task summary, the two readers become different.

## 4.2 Implementation Guidelines and Tools

- Node 20 or a subsequent version, Python `3.9` or a subsequent version.
- **Node and Python use their standard libraries only.**
  No `npm install`, no `pip install`, no CDN, and no font that the page downloads when it opens.
  The app must run on a computer that has no installed packages.
- The server uses `'use strict'` and CommonJS modules.
- Each request and each outcome is JSON in UTF-8.
  The kernel writes each icon and each name as characters, not as escapes.

## 4.3 Safety and Robustness

- **No secret on a command line.**
  Each other process can read a list of the processes, thus a password gets to Python only on `stdin`.
- **The guards of 2.9 are enforced again inside the Python kernel.**
  The kernel reads only the path that the server gives in its environment, and the request has no path.
- **Every value that reaches the page is escaped, both quote forms included.**
  If not, a title in the task summary runs as markup in the page.
- **Each answer has `Cache-Control: no-store` and `X-Content-Type-Options: nosniff`.**
  If not, a browser can keep a previous list of the tasks, or read a JSON answer as a script.

## 4.4 Platform Traps

The app has none.

## 4.5 Verification Obligations

Each rule that this document gives, how a person shows that the rule is correct, and who shows it.
Each component of 3.3 is in one row or more.
This is necessary because no person can show that a component operates correctly if no row shows it.
To show that a rule is correct, a person must see the app do the operation that the rule tells.
It is not sufficient to read the code that must do that operation.

| Claim | Rule | Proven by | Performed by |
|---|---|---|---|
| Tasks reads only the section of all the tasks, and gives the number of each row with no tree mark | 2.7 The rows of the tasks, 1.4 All the tasks, one row each | `test_reads_only_the_all_tasks_section` and `test_each_row_has_number_title_and_status` in `tests/test_tasks.py`; the page showed 295 rows, and the table of all the tasks has 295 rows | unit test; the page in a browser |
| Tasks gives the name of each status icon, and `未知` for an unknown icon | 2.5, 1.4 Status in words | `test_each_row_has_number_title_and_status` and `test_unknown_status_is_named_unknown` in `tests/test_tasks.py` | unit test |
| Tasks counts the rows of each status, and the sum of the counts is the number of the rows | 2.7 The number of the tasks of each status, 1.4 Status at a glance | `CountByStatusTest` in `tests/test_tasks.py`; the page showed `✅ 完成：277`, `⬜ 尚未開始：12`, `🔄 進行中：1` and `⊘ 取消：5`, with a sum of 295 | unit test; the page in a browser |
| Tasks gives a refusal for a missing file and for an unknown operation | 2.4 Exception Paths | `test_missing_file_is_an_error_not_a_crash` and `test_unknown_op_is_refused` in `tests/test_tasks.py` | unit test |
| App relays the rows and the counts of the task summary that the app config gives, and refuses a different method | 2.9 Fixed file, 2.11 | `api/tasks relays the kernel rows for a summary file set by config` and `api/tasks refuses a POST and an unknown route is 404` in `tests/server.test.js`; `GET /api/tasks` gave `"count": 295` | unit test; HTTP request |
| `/healthz` gives the port, the Python and if the task summary is there | 2.9, 2.7 | `healthz says what the app resolved` in `tests/server.test.js`; `/healthz` gave `"summaryFound":true` | unit test; HTTP request |
| Server starts nothing when a program requires it, and App answers with no port bound | 2.10, 4.1 | `requiring server.js starts nothing` in `tests/server.test.js`; `createApp()` answered `/healthz` with status 200 with no port bound | unit test; HTTP request |
| Index sends each request to an address relative to itself | 4.1 | `the page uses addresses relative to itself` in `tests/server.test.js`; the page loaded only `app.css`, `page.js` and `./api/tasks` from the server origin | unit test; the page in a browser |
| Index shows each task as one row, and shows the message of a refusal with no table | 2.8 | the page showed 295 rows; on a copy with no task summary, it showed `The task summary file cannot be read.` and no table | the page in a browser |
| Index shows only the rows of the selected status, and the line gives the rows shown and all the rows | 2.8, 1.4 Status at a glance | `the filter keeps only the rows of the selected status, and the empty selection keeps all` in `tests/server.test.js`; `⬜ 尚未開始` showed 12 rows and `顯示 12 個，共 295 個 task。`, and `⊘ 取消` showed 5 rows | unit test; the page in a browser |
| Index shows the counts of each status above the table, escaped, and the same counts when the filter shows one status | 2.8, 4.3 | `the number of tasks of each status is shown above the table, escaped` in `tests/server.test.js` | unit test; the counts with a filter are *not verified* |
| A missing field of `app.config.json` gets a message | 2.6 | — | *not verified*: the code does not examine each field |

**The rows not verified** are the checks that a person or an agent must write or do.
A person can select one status in the filter, and compare the counts with the counts of all the rows.
A unit test can call `createApp` with a config that has no `port`, and examine that it gives an error.

## 4.6 Defects

Each location where the app does an operation that chapter 2 tells it not to do.
Give each one with the location where a person saw it, and the problems that it causes:

- **A missing field of `app.config.json` gets no message (2.6).**
  In `app.js`, a missing `kernelTimeoutMs` becomes 5000, with no message.
  A missing `summaryFile` becomes the directory of the app, and each request gets the refusal `no_summary`.
  In `server.js`, a missing `port` or `host` goes to `listen` as `undefined`.
  Then the server listens on a random port of each address of the computer.
  The user sees no error, and the app can be open to the network.
- **The empty list of the counts shows before the page gets the rows, and after a refusal (2.8).**
  In `public/app.css`, `#statusCounts { display: flex }` replaces the `hidden` attribute of the list.
  The page in a browser showed the list in the state of a refusal, with no item.
  The user sees an empty area above the message, but no incorrect number.
