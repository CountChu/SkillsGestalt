# AppDock - RSDC

> [[RSDC-Standard]]  `2026-11-28`  `ff9f1b920853`
> [[data-types]]  `2026-11-26`  `8517344bb56a`
> [[RSDC-App-tmp]]  `2026-12-01`  `55812fdf8fa3`
> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-26`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-26`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: body, browser, button, byte, child process, digit, dock, fixture, Forge, header note, host, hub, JSON, kernel, mermaid, model, mount, overview page, port, prefix, query parameter, queue, registration, registry, stdin, stdout, subsection, tab, technical word, timeout.

- **App**: AppDock — one program that runs many docks: each Forge registers its docks and apps, and each dock serves its buttons and apps.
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

- **The user** — a person who has some workspaces on one computer, each with its own apps.
  The user opens these apps some times each day from one page of buttons.
- **Callers** — each program or page that calls the app for the user: the page that a person uses, an AI agent, or a script.
- **The Forge** — a workspace of the user, with its own apps, that tells the app which apps it has and where they are.

## 1.2 Core Vision

The user opens one page of buttons, and each button opens one app.
The user does not start each app first, and does not keep one server for each workspace.
Each workspace tells one program its apps, and that program serves them all.
When the user starts the computer again, the same buttons and the same apps are there, and no workspace must tell its apps again.

## 1.3 Current Pain Points

Today each workspace has its own hub: a copy of one starting program, with its own list of apps and its own port.
The app takes over the work of these hubs: one program keeps the lists of all the workspaces, and serves their apps.
The app does not start or stop the server of an app, and it does not install an app.

- **Each workspace has its own copy of the hub.**
  When the hub changes, the user must change each copy, and the copies become different.
- **Two workspaces can use the same port, or put two apps at one address.**
  The user sees this only when a page opens the incorrect app, or does not open.
- **The list of apps is in a file of the hub.**
  To add an app, the user must change that file and start the hub again.
- **A workspace that the user does not use today keeps its hub open.**
  The user has more servers open than the user needs.

## 1.4 System Goals

- **One program for all the workspaces** — one program serves the pages of buttons and the apps of all the workspaces of one computer.
- **A conflict is refused, not hidden** — when two workspaces want one port or one address, the second gets a refusal that names the two workspaces, and nothing changes.
- **Registered one time, open after each start** — a workspace tells its apps one time, and the app opens them again after each start.
- **One bad app does not stop the others** — when one app cannot open, the page and the other apps continue to operate.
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
- **User** — the user of 1.1, the person who opens the overview page and the dock pages.
- **Forge** — the Forge of 1.1: a caller that sends the registration of its docks and its apps.
  Its name is the last part of the path of its registration route.
- **Control port** — the port of the app itself, which serves the overview page and the registration routes.
- **Dock** — a port that the app opens for one or more Forges.
  It serves one page of buttons, one button for each app of the dock, and the mounted apps of the dock.
- **Overview page** — the page of the control port.
  It has two modes: the mode Docks, with one row for each dock, and the mode All apps, with the buttons of all the docks.
- **Mode** — the data that the overview page shows: the mode Docks or the mode All apps.
  The address of the page gives the mode, thus the mode stays when the user opens the address again.
  This document uses the word view for a diagram of the C4 model, thus the overview page has modes and not views.
- **Mount** — an app of a dock that the dock serves itself, below the path of its link.
  The dock removes this path prefix from each request, and gives the request to the request handler of the mounted app.
- **Link** — an app of a dock that has no app directory.
  Its button opens its address, and the dock serves nothing for it.
- **Conflict** — a registration that agrees with its shape, but that cannot be served with the registrations of the other Forges.
- **Refusal** — an answer with an error status and the list `problems` or the list `conflicts`, and no change to the registry.

## 2.2 Artifact Types

Each type of data that the app uses: its definition, its purpose, and the content that it must have.
The data is of three types:

- **external inputs**, which come from a source external to the app, and stay after each call.
- **records**, which the app writes and keeps after the call that wrote them.
- **one-run data**, which stays only for one run, and which can come from all sources.
  For the app, a run is one call.

**External inputs**

- **App config** — the file `app.config.json` in the directory of the app.
  It gives the title, the control port, the location of the registry and the commands that can start Python.
- **Mounted app** — the directory of an app that a registration names, with the file `app.js` that exports `createApp(options)`.
  The app reads it when it opens the dock of the app, and does not change it.

**Records**

- **Registry** — the registrations of all the Forges, in the file that `registry` of the app config gives.
  The app reads it at each start, and writes it fully after each registration and each removal that it accepts.
  It is not in git, because it gives the directories of one computer.

**One-run data**

- **The request** — the data that a caller sends in one call: the name of a Forge, and for a registration its docks and its apps.
  For a dock, the request is a request of a page or of a mounted app.
- **The decision** — the new registry and the plan of the docks, or a refusal, that the app gives for one request.
- **The outcome** — the answer of the app to that call: the docks of the Forge with the state of each mount, a refusal, or a page.

## 2.3 System Context

The persons and programs that use the app, and the external systems that the app connects to: the view `SystemContext` of `c4/workspace.dsl`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["System Context View: AppDock"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>A person who opens the<br />overview page or a dock page<br />and chooses an app by its<br />button.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Forge</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A workspace that registers,<br />reads and removes its docks<br />and apps through the<br />registration API.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Mounted app</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>An app whose app.js AppDock<br />requires, and to which a dock<br />hands each request under the<br />path of its href.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that requires the<br />app.js of AppDock and serves<br />its control surface under a<br />path of its own.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff
    5("<div style='font-weight: bold'>AppDock</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Runs many docks in one<br />program: each Forge registers<br />its docks and apps over HTTP,<br />and each dock serves a page<br />of buttons and its mounted<br />apps.</div>")
    style 5 fill:#1168bd,stroke:#0b4884,color:#ffffff

    1-. "<div>Opens the overview page or a<br />dock page, and chooses an app</div><div style='font-size: 70%'></div>" .->5
    2-. "<div>Registers, reads and removes<br />its docks and apps</div><div style='font-size: 70%'>[HTTP, JSON]</div>" .->5
    4-. "<div>Requires app.js and calls<br />createApp</div><div style='font-size: 70%'>[Node.js require]</div>" .->5
    5-. "<div>Requires its app.js, calls<br />createApp and hands it each<br />request under its path</div><div style='font-size: 70%'>[Node.js require]</div>" .->3

  end
```

## 2.4 Dataflow

How data moves between the activities of the app.
This section gives the stages, and the data that each stage reads and writes.
It also gives the writer of each piece of data, and the stages and roles that can read it.
It also gives the sequence that the data causes.
A call has these stages, in this sequence:

- **Relay** gets a request on the control port, examines it, and gives a registration or a removal to Decide with the registrations.
- **Decide** examines the shape of a registration, finds each conflict with the other Forges, and writes the decision.
- **Apply** writes the registry of an accepted decision, opens and closes the docks of the plan, and prepares each mount.
- **Serve** answers each request on a dock port: the page of buttons, the health of the dock, or a mount.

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
| App config | external input | (user) | — | Relay, Apply |
| Mounted app | external input | (Forge) | — | Apply, Serve |
| request | one-run data | caller | — | Relay, Decide, Serve |
| Registry | record | Apply | decision | Relay, Apply |
| decision | one-run data | Decide | — | Relay, Apply |
| outcome | one-run data | Relay, Serve | — | caller, user |

The roles external to the app: the caller and the Forge supply the request and read the outcome.
The user reads the pages, and can change the app config between two starts of the app.
The Forge supplies the directory of each mounted app.

### Data Read/Write Rules

This section gives the information about the data of the table that the table cannot show.
For each piece of data, it tells where the data applies, and if the writer writes the data fully.
It also tells if the data stays the same after the writer writes it, and which stage or role removes it:

- **External inputs** have no stage as their writer, and each stage that reads one only reads it.
- **The request and the outcome** stay only during the call.
  The registry keeps the docks and the apps of an accepted registration, and the time when the app accepted it.
  No other item keeps them, thus no item removes them.
- **The decision** stays only during the call.
  Apply uses it fully, or does not use it when it is a refusal.
- **The registry** is written fully by Apply, first to a temporary file and then by a rename.
  Thus a stop during a write leaves the previous registry.
  Apply reads it at each start, and keeps it until the next decision.
  Only a removal of its Forge removes a registration from it.
  The user can remove the file, and then the app starts with no Forge.

### Order Imposed by the Data

- **Relay before Decide** — Decide reads the request that Relay gives it, with the registrations.
- **Decide before Apply** — Apply reads the decision that Decide writes.
- **Apply before Serve** — Serve answers only on the docks that Apply opened, with the mounts that Apply prepared.
- No stage reads what a later stage writes.

### Exception Paths

- **Ending with nothing written** — a request that a guard of Relay refuses ends in Relay, with no change to the registry.
  From Decide, a registration with a problem of shape gets status 400, and a registration with a conflict gets status 409.
  The registry and the open docks stay as they were.
  A removal of a Forge that is not registered gets status 404.
- **Stopping midway** — when a different program uses its port, Apply keeps the registration and marks the dock as not open.
  The outcome gives the error of the dock, and the other docks open.
  When one mount cannot be prepared, the dock opens without it, and a request below its path gets status 503.
  When a mounted app fails during a request, that request gets status 502, and the dock continues to operate.
- **Re-entering midway** — at each start, Apply opens each dock of the registry again, with no request.
  A dock that was not open is tried again at the next decision.

## 2.5 Naming and Data Structures

How the app gives names to the data that it writes or reads, and the structure of that data.

- **The registration** — a JSON object in UTF-8, with only the keys `docks` and `apps`.
- **The registry** — a JSON object in UTF-8, with `version` 1 and `forges`, a map from the name of each Forge to its registration and `registeredAt`.
- **The outcome** — a JSON object in UTF-8, with the field `ok` in each outcome of a route below `/api/`.

A name of a Forge, of a dock or of an app starts with a letter or a digit.
It has only letters, digits, `_`, `.` and `-`, with a maximum of 64 characters.
Thus a name cannot be a path, and a Forge name in the route cannot get out of the route.

The path of the link of a mount, with no query and no last `/`, is the prefix of the mount.
For example, the link `/notes/?x=1` gives the prefix `/notes`.

A dock's fields:

| Field | Meaning |
|---|---|
| `title` | the title of the dock page |
| `port` | the port of the dock, an integer from 1 to 65535 |

An app's fields:

| Field | Meaning |
|---|---|
| `dock` | the name of a dock of the same registration |
| `label` | the text of the button |
| `href` | the address that the button opens; for a mount, a path that starts with `/` |
| `appDir` | the absolute path of the directory of a mounted app; a link has no `appDir` |
| `note` | optional text below the address on the button |

The fields that hold code labels, with all the code labels that each field can hold:

| Field | Values |
|---|---|
| `kind` of a conflict | `dock port`, `port shared`, `app in two docks`, `same mount path` |
| `version` of the registry | `1` |

Each conflict also has `message`, a sentence that names the Forges, the docks and the apps of the conflict.
The time `registeredAt` is in UTC, in ISO 8601, to the second.

## 2.6 Config Schemas

The fields that the configuration file of the app must have, and the constraints between them.
The app reads its own `app.config.json` and no other configuration file.
If the file does not have a field, the app gives a message that the field is missing.
The app does not supply a value for the field.
The app does not start when the file is not a JSON object, or when a field is missing or has an incorrect type.
Then it gives a message with each problem.

The fields of `app.config.json`:

| Field | Meaning | Allowed values | What changing it costs |
|---|---|---|---|
| `title` | the title of the overview page and of `/healthz` | text | nothing but the name that a person sees |
| `port` | the control port | an integer that no dock uses | each Forge must send its registrations to the new port |
| `registry` | the file of the registry, relative to the directory of the app | a path | the app starts with the registrations of the new file, or with no Forge |
| `pythonCandidates` | the commands that can start Python, in the sequence that the app tries them | a list of one or more commands | a list with no Python 3 stops the start of the app |
| `assembledAt` | the date when the app was assembled, for `/healthz` | text | nothing but the value of `/healthz` |

## 2.7 Derivation Rules

How the app gets each value that it does not see directly.

### The Python that runs the kernel

- The app uses the first command of `pythonCandidates` that starts and gives a version that starts with `Python 3.`.
- The app must not use a command that did not start, or a Python 2.
- When no command gives Python 3, the app does not start, and gives a message with the list of the commands.

### The control port

- The app uses the port of the command line when the command line gives one, and else the `port` of the app config.

### The title and the port of a shared dock

- Two Forges can register one dock, with the same port.
  The dock page then shows the buttons of the two Forges.
- The title of the dock is the title that the first Forge gives, in the sequence of the names of the Forges.
  A different title from a different Forge is not a conflict, and the dock page does not show it.

### The prefix of a mount

- The prefix comes from the path of the `href` of the app, as 2.5 gives.
- A request to the prefix with no last `/` gets status 308 to the prefix with `/`, with its query.
  Thus the relative addresses of the mounted app stay below the prefix.

## 2.8 Presentation Contract

This section tells the data that the app can show, and the persons who can see it.
It also tells which procedures it must be possible for the user to start.
Last, it tells if the data that the user sees agrees with the operation that the app does.

**What the app's output makes plain**

- **The state of each dock.**
  The overview page shows `up` for an open dock.
  For a dock that is not open, it shows the error, for example that its port is in use.
  If it does not, the user sees no button and does not know why.
- **The mounts that did not open.**
  The overview page shows the number of the mounts of a dock that are not mounted, with the prefix and the error of each.
  The dock page shows the button of such a mount as it shows each other button.
  Thus the overview page is the one location that shows the cause.
- **The address and the Forge of each button.**
  Each button shows its label, its address, its optional note and the Forge that registered it.
  An incorrect address or port is the most usual problem, and the user cannot find it when the page does not show the address.
- **The apps of all the docks on one page.**
  The user wants to see the apps of all the docks at one time, and open each app from the overview page.
  Before this mode, the user opened each dock page one at a time to find an app.
  The mode All apps shows one part for each dock, with its title, its port, its state and the buttons of its apps.
  A button of a mount opens the mount on the port of its dock.
  A button of a link opens the address of the link.
- **The tab of each app.**
  The user opens many apps from one page of buttons.
  Before this change, a button opened its app in the tab of the page of buttons.
  Thus the page of buttons closed, and the user went back to it to open a different app.
  Now each button opens its app in a different tab, and the page of buttons stays open.
  The links of the docks and of the two modes stay in the tab of the page, because they do not open an app.
- **One tab for each app.**
  When the user selects the button of an app again, the browser uses the tab of that app again.
  The dock page and the mode All apps use the same tab for one app.
  Thus the number of the tabs does not increase at each selection.
  But the browser opens the address again in that tab, thus the app shows its first page again.
  The user did not select a new tab at each selection, because one tab for each app is sufficient.
- **The limits of the two modes.**
  The mode Docks stays the default, because it shows the state of each dock in one table.
  The mode Docks shows no app.
  The mode All apps shows no name, no Forge list and no number of the apps of a dock.
  Thus the user changes the mode to see the other data.
  The mode is in the address and not in a script, thus each change of the mode is one more request to the control port.
- **The query parameter of a previous version.**
  An address with the query parameter `view` of a previous version shows the mode Docks, because the app reads only the query parameter `mode`.
- **The buttons that do not open an app.**
  In the mode All apps, a button of a dock that is not open is gray and does not open.
  The user sees the app, but cannot open it until the dock opens.
  A button of a mount that is not mounted opens the error page of the mount, as on the dock page.
- **The Forges of each conflict.**
  A refusal with status 409 names each Forge, dock and app of the conflict.
  If it does not, the Forge cannot know which registration it must change.

**The questions every presentation answers**

1. *Which data does the user see when there is no result?
   Where does the app show the number of the items that it did not use?*
   With no Forge, the two modes show a line that tells that no Forge is registered, and how a Forge registers.
   Each dock with no app shows that it has no app, on the dock page and in the mode All apps.
   The overview page shows the number of the docks and of the Forges.
   For each dock, it shows the number of the mounts that are not mounted.
2. *Which flows can the user start?
   For the flows that the user cannot start, which is the cause?*
   The user must be able to open the overview page, open a dock page from its port, and open an app from its button.
   The user can also change the mode, and open an app from the mode All apps.
   The user cannot register, change or remove a Forge from a page: only a Forge does this, through the registration routes.
   This is by design, because a registration makes the app load code from a directory.
3. *Did a person see that each retrieval operates correctly in the user's own environment?*
   The app gets no data from a different location.
   On this computer, a person saw the overview page in a browser with no Forge, and then with two test Forges and four docks.
   The person also saw a dock whose port was in use, a dock with no app, and a mount that did not open.
   In a copy of the app on a different port, a person saw the mode All apps with two test Forges and four docks.
   A button of a mount opened the mount, and a button of a dock that was not open did not open.

   In a copy of the app, a person selected the button `Hello A` two times in the mode All apps, and then on the dock page.
   The browser opened one tab for `Hello A`, and used it again each time.
4. *If a person can also get the material from a location that is not this app, does the app give that address?*
   Yes: each button of a link opens the address of the link, and each button shows that address.
5. *After the user makes the view smaller, does the number on the screen agree with the items of the next step?*
   There is none: the user cannot make a list smaller on a page.
   The mode All apps shows each app of each dock.
6. *Which limit does the app put on the number of items for one step?
   How does the app reject a larger number, and can the step stop before it does all the items?*
   One registration has the docks and the apps of one Forge, in a body of 1 MB or less.
   A larger body gets status 413, and the connection closes after the answer.
   A registration is accepted fully or refused fully.
   A dock or a mount that cannot open does not stop the registration, as the exception paths of 2.4 give.
7. *Which step must a user do after the app rejects a request of the user?*
   The Forge reads `problems` or `conflicts`, changes its registration or the registration of the other Forge, and sends it again.
   For a dock that is not open, the user stops the program on the port, or the Forge registers a different port.
8. *Which persons can get access to the app with its default configuration?
   Who knows when that access becomes larger?*
   The app gets requests only on `127.0.0.1`, thus only the persons and programs of this computer.
   A start with a different host makes the overview page, `/healthz` and each dock open to other computers.
   The server tells this in the lines that it writes when it starts, and the person who starts it knows it.
   The registration routes do not become open: they accept a request only from this computer, also after such a start.

## 2.9 HTTP API

Each route that a caller — the page, an AI agent, a script — can call over HTTP.
It also gives the stages of 2.4 that each call runs.

A caller gets access to the app only through these routes, or through the handler that a hub mounts.
A caller does not import a different module of the app, and does not read its internal files.

On the control port:

- `GET /`, `GET /index.html`, `GET /app.css` — runs no stage.
  - **Takes** — for the page, the optional query parameter `mode`
  - **Answers** — the overview page and its style sheet.
    With `mode=apps`, the page is in the mode All apps.
    With each other value of `mode`, or with no `mode`, the page is in the mode Docks.
    The app does not read the query parameter `view` of a previous version, thus `/?view=apps` gives the mode Docks.
  - **Refuses** — each other path, with status 404
- `GET /api/forges` — runs Relay.
  - **Takes** — no data
  - **Answers** — `forges`, the registrations of all the Forges, and `docks`, the state of each dock and each mount
  - **Refuses** — through the guards **Address** and **Origin**.
    A different method, with status 405
- `POST /api/forges/<forge>` — runs Relay, Decide and Apply.
  - **Takes** — the registration of 2.5, as `application/json`
  - **Answers** — status 200 with `docks`: each dock of the Forge with its error, and the state of each mount of the Forge
  - **Refuses** — through the guards below: **Address**, **Forge name**, **Origin**, **Content type**, **Body**, **Shape** and **Conflicts**
- `DELETE /api/forges/<forge>` — runs Relay, Decide and Apply.
  - **Takes** — no data
  - **Answers** — status 200 with `removed` `true`
  - **Refuses** — through the guards **Address**, **Forge name** and **Origin**.
    A Forge that is not registered, with status 404
- `GET /api/forges/<forge>` — runs Relay.
  - **Takes** — no data
  - **Answers** — the registration of the Forge, and the state of its docks
  - **Refuses** — through the guards **Address**, **Forge name** and **Origin**.
    A Forge that is not registered, with status 404.
    A different method on the route of a Forge, with status 405
- `GET /healthz` — runs no stage.
  - **Takes** — no data
  - **Answers** — the values that the app found when it started
  - **Refuses** — no request: the answer has no secret

On each dock port:

- `GET /`, `GET /index.html`, `GET /app.css` — runs Serve.
  - **Takes** — no data
  - **Answers** — the dock page and its style sheet
  - **Refuses** — each other path that is not below a prefix, with status 404
- Each method on `<prefix>/` and below it — runs Serve.
  - **Takes** — the request of the mounted app
  - **Answers** — the answer of the mounted app, which gets the path with no prefix
  - **Refuses** — a mount that is not mounted, with status 503 and the error.
    A failure of the mounted app, with status 502.
    The path `<prefix>` with no last `/`, with status 308, as 2.7 gives
- `GET /healthz` — runs Serve.
  - **Takes** — no data
  - **Answers** — the name, the title and the port of the dock, its Forges, and the state of each mount
  - **Refuses** — no request: the answer has no secret

**Guards**

- **Address** — accepts a request from this computer: from the address `127.0.0.1`, `::1` or `::ffff:127.0.0.1`.
  Refuses a request from each other address with status 403 and the problem `the registration API takes requests only from this computer`.
  The guard also refuses a request that this computer sends to its own network address, because that request does not come from `127.0.0.1`.
  It controls `GET /api/forges` and each method on each path below `/api/forges/`, before each other guard.
- **Forge name** — accepts a name as 2.5 gives it.
  Refuses a different path below `/api/forges/` with status 400.
  It controls each route of a Forge.
- **Origin** — accepts a request with no `Origin` header, or with the origin `http://127.0.0.1:<control port>` or `http://localhost:<control port>`.
  Refuses each other origin with status 403.
  It controls `GET /api/forges` and each route of a Forge.
- **Content type** — accepts a `POST` whose type is `application/json`, with or without parameters.
  Refuses each other type with status 403.
  It controls `POST /api/forges/<forge>`.
- **Body** — accepts a body of 1 MB or less that is JSON.
  Refuses text that is not JSON with status 400.
  Refuses a larger body with status 413, the problem `the body is larger than 1 MB` and the header `connection: close`.
  The app reads a body of 16 MB or less to its end before it answers, thus the caller gets the answer.
  When the body or its `Content-Length` is larger than 16 MB, the app answers immediately, and the caller can get no answer.
  It controls `POST /api/forges/<forge>`.
- **Shape** — accepts a registration with the fields of 2.5 and no other key, and with one dock or more.
  Each dock must have a title and a port from 1 to 65535 that is not the control port.
  Each app must have a dock of the same registration, a label and an address.
  A mount must have an absolute `appDir` and an address that is a path, and its prefix must not be `/`, `/index.html`, `/app.css` or `/healthz`.
  Refuses each problem with status 400 and `problems`, a list with one sentence for each problem.
  It controls `POST /api/forges/<forge>`.
- **Conflicts** — refuses a registration that makes one of these conflicts with the registrations of the other Forges, with status 409 and `conflicts`:
  - `dock port` — one dock name with two ports.
  - `port shared` — one port for two dock names.
  - `app in two docks` — one `appDir` in two docks.
  - `same mount path` — two mounts at one prefix of one dock.

  A registration that replaces the previous registration of the same Forge is not a conflict with that registration.
  It controls `POST /api/forges/<forge>`.

## 2.10 Mountable Handler

How a hub serves the app: when the hub starts, it requires `app.js` and calls `createApp(options)` one time.

- `mountedAt` — the path prefix below which the app gets requests.
  The hub removes this prefix from each request before the request gets to the handler.
- `port` — the control port, when it is not the `port` of the app config.
  The guard **Origin** of 2.9 uses it.
- `host` — the address on which the docks get requests, or `127.0.0.1` when it is missing.
- `registry` — a different file of the registry.
- `configPath` — a different `app.config.json`.

The handler reads `mountedAt` only to write it in its log.
It answers each request by the path that stays after the hub removed the prefix.
The guard **Address** reads the address of the connection that the hub gets.
The overview page sends each request to an address relative to itself, thus the page operates below each prefix.

It gives the `(req, res)` handler, or a promise of that handler.
That handler serves the routes of 2.9, with their guards, as the app's own server does.
If a program loads `app.js`, no part of the app starts.
When `createApp` cannot prepare, it stops with the error and gives no handler.
This occurs when the app config breaks 2.6, when no Python 3 starts, or when the registry is not correct.
`createApp` opens the docks of the registry before it gives the handler, and the handler has `close()`, which closes each dock.

## 2.11 Invariants

Rules that apply in each stage and each route, with no exception:

- **A refusal changes nothing.**
  If a refused registration changes the registry or a dock, the Forge thinks that its previous registration is in use, and it is not.
- **A registration replaces only the previous registration of the same Forge.**
  If it changes the registration of a different Forge, one workspace can remove the apps of a different workspace.
- **Only one registration or removal is done at one time.**
  If two are done at the same time, the second writes the registry over the first, and the registration of one Forge disappears.
- **The registry and the open docks agree after each accepted decision.**
  If they do not, the next start opens docks that the user did not see before.
- **One dock or one mount that cannot open does not stop the other docks and mounts.**
  If it does, one bad app of one workspace closes the apps of all the workspaces.

The goals of 1.4, and the rules that keep them:

| Goal | Carried by |
|---|---|
| One program for all the workspaces | 2.4 stages Apply and Serve, 2.9 routes of the control port and of each dock |
| A conflict is refused, not hidden | 2.9 Conflicts guard, the first rule above |
| Registered one time, open after each start | 2.2 Registry, 2.4 Re-entering midway |
| One bad app does not stop the others | 2.4 Stopping midway, the last rule above |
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

  subgraph diagram ["Container View: AppDock"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>A person who opens the<br />overview page or a dock page<br />and chooses an app by its<br />button.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Forge</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A workspace that registers,<br />reads and removes its docks<br />and apps through the<br />registration API.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Mounted app</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>An app whose app.js AppDock<br />requires, and to which a dock<br />hands each request under the<br />path of its href.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that requires the<br />app.js of AppDock and serves<br />its control surface under a<br />path of its own.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 5 ["AppDock"]
      style 5 fill:#ffffff,stroke:#0b4884,color:#0b4884

      10("<div style='font-weight: bold'>Python scripts</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python 3]</div><div style='font-size: 80%; margin-top:10px'>The registry kernel that the<br />server starts for each<br />request that reads or changes<br />the registry.</div>")
      style 10 fill:#438dd5,stroke:#2e6295,color:#ffffff
      12[("<div style='font-weight: bold'>App config</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The title, the control port,<br />the path of the registry and<br />the Python commands.</div>")]
      style 12 fill:#438dd5,stroke:#2e6295,color:#ffffff
      13[("<div style='font-weight: bold'>Registry</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The registrations of the<br />Forges, which the server<br />writes after each change and<br />reads at each start.</div>")]
      style 13 fill:#438dd5,stroke:#2e6295,color:#ffffff
      6("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML in a browser]</div><div style='font-size: 80%; margin-top:10px'>The overview page and the<br />dock pages in the browser,<br />with their style sheet.</div>")
      style 6 fill:#438dd5,stroke:#2e6295,color:#ffffff
      7("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>The process that serves the<br />control port and each dock<br />port, and mounts the apps.</div>")
      style 7 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    1-. "<div>Opens the overview page or a<br />dock page, and chooses an app</div><div style='font-size: 70%'></div>" .->6
    6-. "<div>Asks for a page, the style<br />sheet and a mounted app</div><div style='font-size: 70%'>[HTTP]</div>" .->7
    2-. "<div>Registers, reads and removes<br />its docks and apps</div><div style='font-size: 70%'>[HTTP, JSON]</div>" .->7
    4-. "<div>Requires app.js and calls<br />createApp</div><div style='font-size: 70%'>[Node.js require]</div>" .->7
    7-. "<div>Reads the title, the control<br />port, the registry path and<br />the Python commands</div><div style='font-size: 70%'>[File read]</div>" .->12
    7-. "<div>Sends a register, remove or<br />plan request and gets the<br />answer</div><div style='font-size: 70%'>[Process, JSON on stdin and stdout]</div>" .->10
    7-. "<div>Reads the registrations at<br />the start, and writes them<br />after each change</div><div style='font-size: 70%'>[File read and write]</div>" .->13
    7-. "<div>Requires its app.js, calls<br />createApp and hands it each<br />request under its path</div><div style='font-size: 70%'>[Node.js require]</div>" .->3

  end
```

## 3.2 Components

The components of each container that has components.
A container with no components has no view here, for example a data file.

### Node server

The view `Components-node`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: AppDock - Node server"]
    style diagram fill:#ffffff,stroke:#ffffff

    2("<div style='font-weight: bold'>Forge</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A workspace that registers,<br />reads and removes its docks<br />and apps through the<br />registration API.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Mounted app</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>An app whose app.js AppDock<br />requires, and to which a dock<br />hands each request under the<br />path of its href.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that requires the<br />app.js of AppDock and serves<br />its control surface under a<br />path of its own.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 5 ["AppDock"]
      style 5 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 7 ["Node server"]
        style 7 fill:#ffffff,stroke:#2e6295,color:#2e6295

        8("<div style='font-weight: bold'>Server</div><div style='font-size: 70%; margin-top: 0px'>[Component: JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Reads the command line, makes<br />the control surface and<br />listens on the control port.</div>")
        style 8 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
        9("<div style='font-weight: bold'>App</div><div style='font-size: 70%; margin-top: 0px'>[Component: JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Serves the overview page and<br />the registration API, writes<br />the registry, and opens the<br />dock ports with their mounts.</div>")
        style 9 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      10("<div style='font-weight: bold'>Python scripts</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python 3]</div><div style='font-size: 80%; margin-top:10px'>The registry kernel that the<br />server starts for each<br />request that reads or changes<br />the registry.</div>")
      style 10 fill:#438dd5,stroke:#2e6295,color:#ffffff
      12[("<div style='font-weight: bold'>App config</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The title, the control port,<br />the path of the registry and<br />the Python commands.</div>")]
      style 12 fill:#438dd5,stroke:#2e6295,color:#ffffff
      13[("<div style='font-weight: bold'>Registry</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The registrations of the<br />Forges, which the server<br />writes after each change and<br />reads at each start.</div>")]
      style 13 fill:#438dd5,stroke:#2e6295,color:#ffffff
      6("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML in a browser]</div><div style='font-size: 80%; margin-top:10px'>The overview page and the<br />dock pages in the browser,<br />with their style sheet.</div>")
      style 6 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    6-. "<div>Asks for a page, the style<br />sheet and a mounted app</div><div style='font-size: 70%'>[HTTP]</div>" .->9
    2-. "<div>Registers, reads and removes<br />its docks and apps</div><div style='font-size: 70%'>[HTTP, JSON]</div>" .->9
    4-. "<div>Requires app.js and calls<br />createApp</div><div style='font-size: 70%'>[Node.js require]</div>" .->9
    8-. "<div>Calls createApp and listens<br />with its handler</div><div style='font-size: 70%'>[Node.js require]</div>" .->9
    9-. "<div>Reads the title, the control<br />port, the registry path and<br />the Python commands</div><div style='font-size: 70%'>[File read]</div>" .->12
    9-. "<div>Sends a register, remove or<br />plan request and gets the<br />answer</div><div style='font-size: 70%'>[Process, JSON on stdin and stdout]</div>" .->10
    9-. "<div>Reads the registrations at<br />the start, and writes them<br />after each change</div><div style='font-size: 70%'>[File read and write]</div>" .->13
    9-. "<div>Requires its app.js, calls<br />createApp and hands it each<br />request under its path</div><div style='font-size: 70%'>[Node.js require]</div>" .->3

  end
```

### Python scripts

The view `Components-scripts`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: AppDock - Python scripts"]
    style diagram fill:#ffffff,stroke:#ffffff

    subgraph 5 ["AppDock"]
      style 5 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 10 ["Python scripts"]
        style 10 fill:#ffffff,stroke:#2e6295,color:#2e6295

        11("<div style='font-weight: bold'>Registry kernel</div><div style='font-size: 70%; margin-top: 0px'>[Component: Python]</div><div style='font-size: 80%; margin-top:10px'>Checks the shape of a<br />registration, finds the<br />conflicts and gives the plan<br />of the docks.</div>")
        style 11 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      7("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>The process that serves the<br />control port and each dock<br />port, and mounts the apps.</div>")
      style 7 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    7-. "<div>Sends a register, remove or<br />plan request and gets the<br />answer</div><div style='font-size: 70%'>[Process, JSON on stdin and stdout]</div>" .->11

  end
```

## 3.3 Core Component Responsibilities

One list item for each component, with its file, the stages of 2.4 that it does, its one task and its boundary.
A change that goes across the boundary is a change to two components.
One of the components does each stage of 2.4.
If no component does a stage, no person wrote the code for that activity.

- **Server**, the file `server.js` — does no stage of 2.4, and is in the view `Components-node` of 3.2.
  Its one task: it reads `--port` and `--host` from the command line, gets the handler of App, and listens on the control port.
  Its boundary: it serves no route itself, and opens no dock.
  A route added here is a route that a hub does not serve.
- **App**, the file `app.js` — does Relay, Apply and Serve of 2.4, and is in the view `Components-node` of 3.2.
  Its one task: it reads the app config and selects the route of each request.
  It does the guards Address, Forge name, Origin, Content type and Body.
  It also starts Registry kernel, writes the registry, opens and closes the docks, and gives each request of a mount to its mounted app.
  Its boundary: it makes no decision about the shape of a registration or about a conflict.
  A rule of a registration written here is a rule that the kernel and its unit tests do not see.
- **Registry kernel**, the file `scripts/registry.py` — does Decide of 2.4, and is in the view `Components-scripts` of 3.2.
  Its one task: it does the guards Shape and Conflicts, and gives the new registry and the plan of the docks.
  Its boundary: it reads only stdin and writes only stdout.
  It opens no file, no port and no directory of an app: it examines that `appDir` is absolute, and not that the directory is there.

How the components interact: Server gives each request of the control port to the handler of App.
App sends one JSON request, with the registry and the control port, on the stdin of the child process Registry kernel.
It reads one JSON decision on its stdout.
App then writes the registry of the decision and opens the docks of its plan.

**Node serves and spawns, and Python decides.**

The server selects the route, and examines the address of the caller and the name of the Forge.
It also examines the origin, the type and the size of the body, and parses the JSON.
It sends the registration to the kernel with no change.
The kernel makes each decision about the shape of a registration, about each conflict, and about the docks and the prefixes of the plan.
The server only writes the registry that the kernel gives, and opens the docks of the plan.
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
| Open the overview page | — |
| Open a dock page | — |
| Open an app from its button | `Dynamic-app-mount` |

The overview page and the dock page are made from the data that the server keeps, and call no other container.
A button of a link opens a different address, and the app does no operation for it.

### Server

1. `main` calls `parseArgs`, and then `createApp` with the port and the host of the command line.
2. When `createApp` stops with an error, `main` writes the error, and the process ends with code 2.
3. `main` listens on the control port, and writes the Python, the registry, each dock with its state, and the control port.
   When the port is in use, the process ends with code 3.
4. After `listen`, an uncaught error of a mounted app is written to the log, and the server continues.
5. `SIGINT` and `SIGTERM` call `close` of the handler, which closes each dock, and then the server stops.

### App

1. `createApp` calls `readAppConfig`, then `findPython`, then `readRegistry`.
2. It calls `kernelSync` with the action `plan`, and `Docks.apply` opens each dock of the plan.
3. For each request, the handler selects the route by the path, and then by the method.
   For `/`, it reads the query parameter `mode`, and `renderOverview` makes the mode Docks or the mode All apps.
   `renderAllApps` makes one section for each dock, and `appAddress` gives the address of each button.
   On the dock page and in the mode All apps, `appTarget` gives the name of the tab of each button.
   It gives no address to a button of a dock with an error.
4. For `/api/forges` and each path below it, `fromThisComputer` does the guard Address first, with the addresses of `LOCAL`.
   For `GET /api/forges` and each route of a Forge, `refuseForeign` does the guards Origin and Content type.
   For a `POST`, `readBody` keeps the body to `BODY_LIMIT`, 1 MB.
   After `BODY_LIMIT`, it discards the data, and reads to the end of the body, to `DRAIN_LIMIT`, 16 MB.
   When the body or its `Content-Length` is larger than `DRAIN_LIMIT`, it stops immediately.
   Then `sendTooLarge` answers 413 with `connection: close`.
5. `serial` puts each registration and each removal in one queue.
   `change` calls `kernel` with the action `register` or `remove`, and returns a refusal with no change.
6. For an accepted decision, `writeRegistry` writes a temporary file and renames it, and then `Docks.apply` makes the open docks agree with the plan.
7. `Docks.apply` closes each dock that is not in the plan or that has a different port.
   Then, for each dock of the plan, it calls `prepareMount` for each app with `appDir`.
8. `prepareMount` requires `app.js` and calls `createApp` of the mounted app one time for each directory and prefix, and keeps the handler.
   A failure becomes the error of the mount, and the dock continues.
9. `listen` opens the port of a dock, and a port in use becomes the error of the dock.
   A dock with an error is tried again at the next `Docks.apply`.
   The handler of each mount stays until the app stops.
   Thus a change to the code of a mounted app has an effect only after the next start.
10. On a dock port, `handlerFor` calls `matchMount`, which tries the longest prefix first.
    Then `delegate` removes the prefix and calls the handler of the mount.
    Else it answers the dock page, the style sheet or `/healthz`.

### Registry kernel

1. `main` reads stdin as JSON and calls `handle`.
2. `handle` calls `check_registry`, and then does the action: `plan`, `remove` or `register`.
3. For `register`, `check_payload` gives each problem of shape, and then `find_conflicts` compares the new registry with the registrations of the other Forges.
4. `plan` gives each dock one time, with its Forges in name sequence, and the prefix of each mount from `mount_prefix`.
5. `main` writes the decision on stdout.

## 3.5 Directory Structure

Where the files of the app are in the file system, and the rules that put them in layers.
The files at the root start and serve the app.
`public/` is the style sheet that the pages load.
`scripts/` is the kernel, `tests/` is the unit tests, and `docs/` is the documents.
The markup of the pages is in `app.js`, and not in `public/`.

- `server.js` — Server
- `app.js` — App
- `app.config.json` — the app config of 2.6
- `public/app.css` — the style sheet of the overview page and of the dock pages
- `scripts/registry.py` — Registry kernel
- `tests/test_registry.py` — the unit tests of Registry kernel
- `tests/app.test.js` — the unit tests of Server and App, on free ports and a temporary registry
- `tests/fixtures/hello-a/app.js`, `tests/fixtures/hello-b/app.js`, `tests/fixtures/hello-c/app.js` — three mounted apps for the unit tests
- `registry.local.json` — the registry of 2.2, which is not in git
- `.gitignore` — keeps the registry and its temporary file out of git
- `start.cmd` — starts the app on Windows
- `README.txt` — how to start the app, how a Forge registers, and how to run the unit tests
- `docs/` — this document, its twin, the wireframe, the log of the requests and the C4 model

**What is relocatable, and what that costs.**
A move of one file out of it breaks the app, because App finds its files from its own directory.
A move of a mounted app needs a new registration of its Forge, because the registry gives absolute directories.
You can copy the full directory to a different location, and run it there with no change.
This is possible because the app reads only the `app.config.json` of 2.6.
It calculates each path from its own directory.

## 3.6 Presentation Form

This section gives each "the user must be able to…" of 2.8, with the component that supplies it.
It also gives the shape that it has for a person (a control, a page or a shortcut), and how many there are.
It also gives the name that the user knows it by.

| Capability | Component | Form | Name the user sees |
|---|---|---|---|
| Open the overview page | App | one page with two modes: one table, or one section for each dock | the title of the app config |
| Change the mode | App | one line of two links below the number of the docks, with the current mode in bold and with no link | `Docks` and `All apps` |
| Open a dock page | App | one link for each dock, in the column Port of the mode Docks, and below the title of each dock in the mode All apps | the port of the dock |
| Open an app from its button | App | one button for each app of the dock, on the dock page, and one button for each app of each dock, in the mode All apps; each app opens in one tab of its own | the label of the app |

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
- **The link of a dock in the overview page is absolute, with the host and the port of the dock.**
  A dock is a different port, thus no relative address can open it.
  For the same cause, a button of a mount in the mode All apps is absolute, with the host and the port of its dock.
  A button of a link keeps the address of the link.
- **The `target` of each button of an app is the name of that app, and not `_blank`.**
  For a mount, the name is `app`, the port of its dock and its path, for example `app 9101/hello-a/`.
  For a link, the name is `app` and the address of the link.
  The dock page and the mode All apps must make the same name for one app.
  If not, the two pages open two tabs for one app.
  A button of a dock that is not open, the link of a dock and the links of the modes have no `target`.
- **The address of the overview page gives the mode, and the page has no script.**
  A link changes the mode, thus the page continues to be markup and one style sheet.
- **Each rule of a registration is in the kernel only.**
  If the server examines a field of a registration, the two examinations become different.
  Also, the unit tests of the kernel do not see the rule of the server.
- **No Forge, no dock and no port is in the code or in the app config.**
  The app knows each of them only from a registration.
  If the code has one, a Forge cannot change it without a change to the app.

## 4.2 Implementation Guidelines and Tools

- Node 22 or a subsequent version, Python 3.10 or a subsequent version.
- **Node and Python use their standard libraries only.**
  No `npm install`, no `pip install`, no CDN, and no font that the page downloads when it opens.
  The app must run on a computer that has no installed packages.
- The server uses `'use strict'` and CommonJS modules, and requires each mounted app with `require`.
- Each request, each decision and the registry are JSON in UTF-8.
  The kernel writes each character as a character, not as an escape.

## 4.3 Safety and Robustness

- **No secret on a command line.**
  Each other process can read a list of the processes, thus a password gets to Python only on `stdin`.
- **The guards of 2.9 are enforced again inside the Python kernel.**
  If not, when one route does not do a check, the server sends requests to the network behind it.
- **Every value that reaches the page is escaped, both quote forms included.**
  If not, a value from a request or from a file runs as markup in the page.
- **A registration loads code, thus the registration routes accept a request only from this computer.**
  A start with a different host makes the control port open to other computers.
  A program on a different computer sends no `Origin`, thus the guard Origin does not stop it.
  Without the guard Address, that program can make the app load code from a directory that it selects.
- **A registration loads code, thus the routes of a Forge accept only JSON and only the origin of the control port.**
  A web page in a browser can send a form to a local port.
  But it cannot send `application/json` to a different origin without the agreement of that port.
  Without the guards Origin and Content type, a web page can make the app load code from a directory that it selects.
- **One registration at a time.**
  The queue of App keeps two Forges from writing the registry at the same time.
- **The registry is written to a temporary file and then renamed.**
  If not, a stop during a write leaves a registry that is not JSON, and the next start stops.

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
| Registry kernel lets two Forges share one dock with one port, and the title of the first Forge stays | 2.7, 2.9 Conflicts | `RegisterTest.test_two_forges_share_a_dock` in `tests/test_registry.py` | unit test |
| A registration replaces only the previous registration of its Forge, and a removal removes only its Forge | 2.11 | `RegisterTest.test_a_new_registration_replaces_the_old_one` and `RegisterTest.test_remove` | unit test |
| Registry kernel refuses each of the four conflicts with 409, and a conflict changes nothing | 2.9 Conflicts, 2.11 | `ConflictTest` in `tests/test_registry.py`: five tests | unit test |
| Registry kernel refuses each problem of shape with 400 and one sentence for each problem | 2.9 Shape, 2.5 | `ShapeTest` in `tests/test_registry.py`: six tests | unit test |
| Registry kernel reads only stdin and writes only stdout, and refuses text that is not JSON | 3.3, 2.5 | `ProcessTest.test_round_trip` and `ProcessTest.test_not_json` | unit test |
| App opens the docks of two Forges, each mount answers with no prefix, and a prefix with no last `/` gets 308 | 2.9, 2.7, 2.4 | `two Forges register two docks, and each mount answers` in `tests/app.test.js`; on this computer, `GET /hello-a/x` on the port of the dock answered the mounted app with the path `/x` | unit test; HTTP request |
| App answers a conflict with 409, names the Forge, and does not change the registry or a dock | 2.9 Conflicts, 2.11 | `a conflict answers 409, names it, and changes nothing` in `tests/app.test.js` | unit test |
| Server and App open each dock of the registry again after a start | 2.4 Re-entering midway, 1.4 | `a restart opens each dock of the registry again` in `tests/app.test.js` | unit test |
| A removal closes a dock with no app left, and a second removal gets 404 | 2.9, 2.4 | `DELETE closes a dock that has no app left` in `tests/app.test.js` | unit test |
| A dock whose port is in use is registered, marked as not open, and shown on the overview page | 2.4 Stopping midway, 2.8 | `a dock whose port is taken is registered and marked as not open` in `tests/app.test.js`; the overview page in a browser showed the error of the dock in its row | unit test; a person who uses the page in a browser |
| App refuses a different type, a different origin, text that is not JSON and a name that is not a name, and writes no registry | 2.9 Content type, Origin, Body, Forge name | `a registration is taken only as JSON from this machine` in `tests/app.test.js` | unit test |
| A mount with no `app.js` is not mounted, its path gets 503, and the dock page continues to answer | 2.4 Stopping midway, 2.8 | `an app with no app.js is not mounted, and the dock still answers` in `tests/app.test.js`; the overview page in a browser showed the mount that is not mounted, with its prefix and error | unit test; a person who uses the page in a browser |
| Server starts nothing when a program requires `app.js`, and `createApp` answers with no port bound | 2.10, 4.1 | `createApp()` answered `/healthz` with no port bound | HTTP request |
| The overview page shows the state of each dock, the mounts that are not mounted, and the line for no Forge | 2.8 | the overview page in a browser at 1280 by 720, with two test Forges: `up` in green, `port 9103 is in use by a different program` in red, `1 app(s) not mounted` with the prefix and the error; with no Forge, `No Forge is registered.` | a person who uses the page in a browser |
| Each button of a dock page shows its label, its address, its optional note and its Forge, and a dock with no app shows its line | 2.8 | the dock pages in a browser at 1280 by 720: the button `Hello A` showed `/hello-a/`, `the first fixture` and `ProbeA`; an empty dock showed `No app is in this dock.` | a person who uses the page in a browser |
| The overview page has two modes: the mode Docks is the default and the mode of an unknown value and of `/?view=apps`, and the mode All apps shows each app of each dock | 2.8, 2.9 | `the overview page has two modes, and the mode apps shows each app of each dock` in `tests/app.test.js`; in a copy of the app, in a browser at 1280 by 720, with two test Forges: the link `All apps` opened `./?mode=apps`, the button `Hello A` opened the mount on the port of its dock, the link `Docks` opened the table, and `/?view=apps` gave the table | unit test; a person who uses the page in a browser |
| In the mode All apps, the buttons of a dock that is not open do not link | 2.8 | `in the mode apps, the buttons of a dock that is not open do not link` in `tests/app.test.js`; in a copy of the app, in a browser, the button `Hello B` of a dock with its port in use was gray, had no address, and opened nothing | unit test; a person who uses the page in a browser |
| Each button of an app opens its app in one tab of its own, the dock page and the mode All apps use the same tab for one app, and the other links stay in the tab of the page | 2.8, 4.1 | `an app button opens its app in a tab named for the app, the same on the dock page and in the mode apps` in `tests/app.test.js`; in a copy of the app, in a browser at 1280 by 720, with two test Forges: two choices of `Hello A` in the mode All apps and one on the dock page gave one tab for `Hello A` | unit test; a person who uses the page in a browser |
| App answers a body larger than 1 MB with status 413 and its problem, and writes no registry | 2.9 Body | `a body over 1 MB gets the answer 413, and nothing is registered` in `tests/app.test.js`; on this computer, a body of 1048673 bytes got status 413 with `the body is larger than 1 MB` | unit test; HTTP request |
| App refuses each method of the registration routes from a different address with 403, and the overview routes stay open | 2.9 Address, 2.8, 4.3 | `the registration API takes requests only from this computer` in `tests/app.test.js`; on this computer, with a start on the host `0.0.0.0`, `/api/forges` from the network address of this computer got 403, and `/` got 200 | unit test; HTTP request |
| App refuses `GET /api/forges` with a different origin | 2.9 Origin | `GET /api/forges checks the Origin` in `tests/app.test.js`; on this computer, the origin `https://evil.example` got 403, and no origin got 200 | unit test; HTTP request |
| A mounted app that fails during a request gets 502, and the dock continues | 2.4 Stopping midway | — | *not verified*: no fixture fails during a request |
| A missing field of `app.config.json` gets a message, and the app does not start | 2.6 | — | *not verified*: `readAppConfig` names each problem, but no unit test calls it with a bad file |

**The rows not verified** are the checks that a person or an agent must write.
A fixture can stop with an error in its handler.
Then a unit test can examine status 502, and then status 200 from a different mount of the same dock.
A unit test can call `readAppConfig` with a file that has no `port`, and expect the problem `port is missing`.

## 4.6 Defects

Each location where the app does an operation that chapter 2 tells it not to do.
Give each one with the location where a person saw it, and the problems that it causes.

The app has none.
