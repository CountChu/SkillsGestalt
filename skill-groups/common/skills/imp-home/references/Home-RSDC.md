# Home - RSDC

> [[RSDC-Standard]]  `2026-11-28`  `ff9f1b920853`
> [[data-types]]  `2026-11-28`  `8517344bb56a`
> [[RSDC-App-tmp]]  `2026-11-28`  `7659efa1392b`
> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-28`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: absolute, anchor, attribute, bind, border, browser, browser tab, button, class, comment, console, dead count, delegate, double quote, element, element inventory, emit, escape, factory, failure, fetch, filesystem, filter, fragment, framework, global, grid, health, Home, host, hover, href, image, index, integer, invariant, kernel, launcher, lifecycle, loopback address, mountable, network share, origin, package, panel, parent, plain text, port, projected view, redirect, registry, rejection, relative, render, resolve, schema, scheme, secret, service, slash, strict mode, stylesheet, Stylesheet, throw, tick, timestamp, typeface, uncaught exception, unhandled rejection, web font.

- **App**: Home — one page of buttons, one for each app that a reader can want.
  Home can also serve some of these apps below its own address.
- **Started with**: `node server.js`
- **Authority**: if the code of the app does not agree with this document, change the code.
  Write a new rule about the operation of the hub in this document first, and not directly in the code.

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

- **A reader** — a person who uses a set of small local apps.
  This person must not need to know the port on which each of these apps answers.
  The reader opens the hub only to open one of these apps, and not to read the page of the hub.
- **Callers** — each program or page that calls the app for a reader: the page that a person uses, an AI agent, or a script.

## 1.2 Core Vision

The reader must know only one address, not some addresses.
A reader opens the hub and goes to each app from it, and does not know the port of the apps.
This document gives a hub **in general**: its name, port, title and buttons all come from its configuration.
No section below names a specified hub, directory, port, title, label or URL.
This is because a design that names one hub gives only that hub.

## 1.3 Current Pain Points

At this time, a person goes to each small app at its own host and port.
Persons send these addresses in messages, or keep them in a list of links.
The hub replaces that list: it is the one address, and each app is a button on it.
The hub does not keep a list of links that a person opens as a file.
It also does not keep a different page for each set of apps.
These two are decisions of the design.

- **Each app is only a host and a port.**
  Persons send these addresses in messages, and an address becomes incorrect when its app moves.
- **We tried an HTML page with a list of links, and it did not operate correctly.**
  A person cannot give a page that opens over `file://` to a different person as a URL.
  On a page that a server sends over `http`, each `file://` button does not operate, and the page does not tell you.
  Thus the same list always has one of these two errors, and the error depends on how you open the list.
- **No part tells the purpose of an app.**
  A port number does not show the difference between two apps.
- **Each app is one more server that a person must start.**
  One address does not help if you must start some processes to go to the apps.
  A button to a port that no person started looks the same as a button to a port that moved.
- **A second hub was a second copy of the first hub.**
  Each new hub had its own page, its own server and its own set of rules.
  Thus a repair to one hub did not go to the other hubs.

## 1.4 System Goals

- **One page, one address** — one page, at one address, shows each app that a reader can want.
- **The links are configuration, never code** — to add a button, you add a line of configuration.
- **The hub itself is configuration too** — no part of the code knows the difference between two hubs.
- **Never claim a button works when it cannot** — there is one exception, and it is a decision of the design.
  A link that the page cannot open looks the same as all the other links, for a cause that the specification gives.
- **Nothing to install** — the hub starts on a computer where no person installed a program for it.
  Its page loads no file from a different location.
- **Least exposure by default** — the hub answers only the computer where it runs, until a person makes a decision to make the access larger.
- **An app may be served by the hub itself** — a reader goes to the app, and no second server must run.
  Also, the app can continue to run independently, with all its functions.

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
- **Hub** — the hub of 1.2, in the role that this chapter gives it.
  It is the program that this document gives.
  It serves a page of buttons, and it can serve an app below a path prefix that it selects.
- **Reader** — the reader of 1.1, in the role that this chapter gives it.
  The reader is the person at the page of the hub, who selects an app by its button.
- **Client** — a caller that is not the page.
  It is a script or an AI agent that sends a request to the hub to find if the hub runs, and reads the answer.
- **Assembler** — the person or the skill that writes the configuration of the hub.
  It is the skill that makes and updates the hub, or a person who edits the file manually.
- **Mount** — a link to an app that the hub serves, below a path of its own address.
  The hub does not link to the own port of that app.
- **Mount prefix** — the path below which a mount answers.
  If the path of a request is below it, the request goes to the mounted app.
- **Mounted app** — the app that a mount serves.
  It is a different system, which the hub loads and gives requests to.
  It can also run independently on its own port.
- **Dead link** — a link that the page cannot open.
  At this time, this is a link with an address that starts with `file://`.
  A browser blocks it on a page that comes over `http`, and does not tell you.
- **Owner skill** — the skill that assembles a mounted app.
  Run it to assemble or repair that app.

## 2.2 Artifact Types

Each type of data that the app uses: its definition, its purpose, and the content that it must have.
The data is of three types:

- **external inputs**, which come from a source external to the app, and stay after each call.
- **records**, which the app writes and keeps after the call that wrote them.
- **one-run data**, which stays only for one run, and which can come from all sources.
  For the app, a run is one call.

The Prepared mounts are the one exception: they stay while the hub runs.

**External inputs**

- **App config** — the configuration of the hub, in the `app.config.json` adjacent to `server.js`.
  It has the title, the port on which the hub answers, the link list, and the time when the assembler assembled the hub.
  The link list has each button, in sequence.
  Each button has a label, an address, an optional note and, for a mount, the location of the mounted app.
  The assembler writes it, and the hub does not write it.
- **Mount module** — the `app.js` in the directory of a mounted app.
  It is a file of the mounted app, which the hub loads to get the handler that it gives requests to.
  It is a part of the mounted app, and its owner skill writes it.
  The hub only loads it.

**Records**

The hub writes no record: no data that it makes stays after the call that made it.

**One-run data**

- **The request** — the data that a caller sends in one call: a method and a path.
  It also has the data that the route of a mounted app accepts.
  The hub reads only the path and its query.
- **The outcome** — the answer of the app to that call.
  It is the Hub page, the stylesheet, the Health answer, a Mounted answer, a redirect, the Mount failure page, or a Refusal.
- **Prepared mounts** — the data that the hub keeps for each mount, from its start to its stop.
  It is the mount prefix, the label, the directory and the owner skill.
  It also has the handler that the Mount module gave, or the cause that there is no handler.
- **Hub page** — the page that a reader opens.
  It has the title, a summary of one line, and one button for each entry of the link list, in its sequence.
- **Health answer** — the values that the hub found when it started, for a client that examines if the hub runs.
  It has the title, the number of links and the number of dead links.
  It also has each mount, and if the hub prepared it, and the time when the assembler assembled the hub.
- **Delegated request** — the request as a mounted app gets it, with its mount prefix removed.
- **Mounted answer** — the answer of a mounted app to a Delegated request.
  The hub gives it to the caller, and does not read it.
- **Mount failure page** — the page that the hub sends at the mount prefix of a mount that it could not prepare.
  It tells which app is missing, from which directory, and who assembles it.
- **Refusal** — the answer to a request that the hub does not or cannot answer: a status, and the cause in words.

## 2.3 System Context

The persons and programs that use the app, and the external systems that the app connects to: the view `SystemContext` of `c4/workspace.dsl`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["System Context View: Home"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>Reader</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>A person who opens the page<br />and chooses an app by its<br />button.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Client</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A script or an agent that<br />asks the hub whether it is<br />up.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Mounted app</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Another app whose app.js the<br />hub requires and hands every<br />request under its prefix.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>Home</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Serves one page of buttons,<br />one for each app, and serves<br />some of those apps under its<br />own address.</div>")
    style 4 fill:#1168bd,stroke:#0b4884,color:#ffffff

    1-. "<div>Opens the page and chooses an<br />app</div><div style='font-size: 70%'></div>" .->4
    2-. "<div>Asks whether the hub is up</div><div style='font-size: 70%'>[HTTP]</div>" .->4
    4-. "<div>Requires its app.js and hands<br />it each request under its<br />prefix</div><div style='font-size: 70%'>[Node.js require]</div>" .->3

  end
```

## 2.4 Dataflow

How data moves between the activities of the app.
This section gives the stages, and the data that each stage reads and writes.
It also gives the writer of each piece of data, and the stages and roles that can read it.
It also gives the sequence that the data causes.
The hub has these stages:

- **Prepare the mounts** loads the Mount module of each mount in the App config, one time when the hub starts.
  Then it keeps the Prepared mounts.
- **Delegate to a mount** gives a request to a mounted app, if the path of the request is below the mount prefix of that app.
  It removes the prefix first.
  For a mount that the hub could not prepare, it gives the answer, and not the app.
- **Render the page** makes the Hub page from the link list of the App config.
- **Report health** answers a client with the Health answer.

Prepare the mounts runs one time, before the hub answers a request.
Then each request runs a maximum of one of the other three stages: the stage that its path selects.
The hub rejects a request that no stage accepts.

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
  Data that only controls the writer (for example, the App config) is not in this column.
- **Read by** — each stage or role that reads it.
  A stage that reads a record and also writes it is in the two columns: it edits the record in turn.

| Data | Type | Written by | Made from | Read by |
|---|---|---|---|---|
| App config | external input | (assembler) | — | Prepare the mounts, Render the page, Report health |
| Mount module | external input | — | — | Prepare the mounts |
| request | one-run data | reader, client | — | Delegate to a mount, Render the page, Report health |
| Prepared mounts | one-run data | Prepare the mounts | — | Delegate to a mount, Report health |
| Delegated request | one-run data | Delegate to a mount | — | mounted app |
| Mounted answer | one-run data | mounted app | — | reader |
| Mount failure page | one-run data | Delegate to a mount | — | reader |
| Hub page | one-run data | Render the page | — | reader |
| Health answer | one-run data | Report health | — | client |
| Refusal | one-run data | Delegate to a mount, Render the page | — | reader, client |

The roles external to the app: the reader, a client, the assembler and the mounted app.
The reader supplies a request, and reads the Hub page, a Mounted answer, the Mount failure page or a Refusal.
A client supplies a request, and reads the Health answer or a Refusal.
The assembler writes the App config manually.
The mounted app reads a Delegated request, and supplies the Mounted answer.
The hub writes no record, thus no row is a record.

### Data Read/Write Rules

This section gives the information about the data of the table that the table cannot show.
For each piece of data, it tells where the data applies, and if the writer writes the data fully.
It also tells if the data stays the same after the writer writes it, and which stage or role removes it:

- **External inputs** have no stage as their writer, and each stage that reads one only reads it.
- **The App config** — Render the page reads it at each request that it answers.
  Thus a change to the link list goes to the Hub page at the next request.
  If the file does not agree with its schema at that request, the hub rejects only that request, and continues to answer.
  Only Prepare the mounts reads the mounts of the file.
  Report health uses the title of the file only as the hub found it at its start.
  Thus a mount that you add, remove or move, and the title in the Health answer, change only when the hub starts again.
- **The Mount module** — Prepare the mounts loads it one time.
  A change to it goes to the hub when the hub starts again.
- **The Prepared mounts** — Prepare the mounts writes them one time, before the hub answers a request.
  It does not write them again while the hub runs.
  Delegate to a mount and Report health only read them.
  They stop when the process stops.
- **The request and the outcome** stay only during the call.
  No record keeps them, because the hub writes no record.
  No other item keeps them, thus no item removes them.
- **The Mounted answer** — it is the data of the mounted app: the hub does not read it, and does not change it.

### Order Imposed by the Data

- **Prepare the mounts before Delegate to a mount** — the Prepared mounts.
  A request goes to a mount only after the hub prepares all the mounts.
  Thus the hub knows each mount that it could not prepare before a request comes.
- **Prepare the mounts before Report health** — the Prepared mounts: the Health answer shows each mount as the hub prepared it.
- **A mount prefix before the hub's own routes** — this is not from the data, but it is a rule.
  If the path of a request is below a mount prefix, the request goes to Delegate to a mount.
  This is also correct when the remaining part of its path is different.
  Thus all the paths below its prefix are for the mounted app.
- No stage reads what a later stage writes.

### Exception Paths

- **Ending with nothing written** — each call ends in this condition, because the hub writes no record.
  The difference is the answer that the caller gets:
  - **Not a route** — the hub rejects with 404 a path that is not a route of the hub and is not below a mount prefix.
  - **A bare mount prefix** — the prefix of a prepared mount, without its last slash.
    The hub sends a 308 redirect to the same path with the slash, and keeps the query.
    It gives no request to the mount.
  - **A mount that the hub could not prepare** — its prefix answers with the Mount failure page, with the status 503.
    The hub and all the other mounts continue to answer.
  - **The stylesheet missing** — the hub rejects a request for it with 500, and names the missing file.
  - **The App config broken while the hub runs** — the hub rejects a request for the Hub page with 500, and names each problem.
    All the other routes continue to answer.
- **Stopping midway** — a failure occurs in a mounted app while it answers.
  A throw, or a rejected promise that its handler gives back, gets the answer 502 at its prefix, which names the app.
  The hub and all the other mounts continue to answer.
  If the mounted app started its answer before the failure, the hub can only close the connection.

  The hub also records a failure that it did not get from the handler, and continues to run.
  Examples are a throw on a subsequent tick, and a promise that the handler starts and does not give back.
  The hub does not connect such a failure to a mount, because the hub answered the request of that failure before.
- **Re-entering midway** — no stage runs again in the middle of a call.
  Each request starts from its path, and the Prepared mounts change only when the hub starts again.

## 2.5 Naming and Data Structures

How the app gives names to the data that it writes or reads, and the structure of that data.

- **App config** — `app.config.json` adjacent to `server.js`: a JSON object in UTF-8.
- **Hub page** — the answer to `/` and `/index.html`: HTML in UTF-8, with no script.
- **Health answer** — the answer to `/healthz`: a JSON object in UTF-8.
- **Mount failure page** — HTML in UTF-8, which the hub sends at a mount prefix with 503.
- **Refusal** — plain text in UTF-8.

The structure of the App config is below.
Its schema, in the next section, tells the values that each field must hold.

```
appConfig = {title, port, links, assembledAt}
links     = [{label, href, note?, mount?}]
mount     = {appDir, skill?}
```

`assembledAt` is `yyyy-MM-dd HH:mm:ss`, and it is the only timestamp of the hub.
No other item records when the assembler made the hub.

The Health answer's fields:

| Field | Meaning |
|---|---|
| `ok` | always `true`: if the hub answers, the hub runs |
| `title` | the title of the hub, as the hub found it at its start |
| `links` | the number of entries in the link list |
| `dead` | the number of these entries that are dead links |
| `mounts` | one object for each mount: `prefix`, `label`, `ok` (if the hub prepared it) and `error` (the cause, if the hub did not prepare it) |
| `assembledAt` | the `assembledAt` of the App config |

## 2.6 Config Schemas

The fields that the configuration file of the app must have, and the constraints between them.
The app reads its own `app.config.json` and no other configuration file.
In these conditions, the hub stops before it listens:

- The file is missing, or it is not JSON.
- The file does not have `title`, `port`, `links` or `assembledAt`.
- One of these fields has a different type.

Then the hub names each problem, and stops with exit code 2.
If the file does not have a field, the app gives a message that the field is missing.
The app does not supply a value for the field.

`--title` and `--port` on the command line replace the `title` and the `port` of the file.
`--host` is the only procedure to bind the hub to more than the loopback address.
A value from the command line is for one run only: it does not replace a field that the file does not have.
The assembler writes the file, and it rejects these items:

- a link entry without a `label` or an `href`
- a mount with an `href` that is not a path on this origin
- a mount prefix that is one of the hub's own routes, or that two mounts use.

The fields of `app.config.json`:

| Field | Meaning | Allowed values | What changing it costs |
|---|---|---|---|
| `title` | the heading of the Hub page and the name on its browser tab | all text; `--title` replaces it | the next request for the Hub page; the Health answer at the next start |
| `port` | the port on which the hub answers | a port, as an integer; `--port` replaces it | a new start of the hub |
| `links` | the link list: each button, in the sequence that the page shows them | a list of link entries, each with a `label` and an `href` | the next request for the Hub page; a mount at the next start |
| `links[].label` | the label of the button | text that is not empty | the next request for the Hub page |
| `links[].href` | the location to which the button goes, which the button shows with no change; for a mount, a path on this origin, which is the mount prefix | all addresses; for a mount, a path that starts with `/`, that is not one of the hub's own routes, and that is not the prefix of a different mount | the next request for the Hub page; a mount at the next start |
| `links[].note` | the purpose of the app, which the page shows below the button | text; optional | the next request for the Hub page |
| `links[].mount.appDir` | the directory of the mounted app, where its Mount module is | an absolute path | a new start of the hub |
| `links[].mount.skill` | the owner skill; with it, a failure can tell who to go to, and not only the missing item | the name of a skill; optional | a new start of the hub |
| `assembledAt` | the time when the assembler assembled the hub | text, as `yyyy-MM-dd HH:mm:ss` | a new start of the hub |

**A mount names its owner skill, not its location.**
The assembler writes the `appDir` and the `skill` of a mount from a registry that a person examined.
It finds them by the name of the item that assembles the app.
It does not find them from a path that a person gives at the time of the request.

A person who gives a path must know that path and keep it correct.
A person who gives a name does not need to do this, because the location of an app is for the item that assembles it.
A path that a person gives at the time of the request is input that no person examined, and it goes to the filesystem.
The assembler rejects a name that is not in the registry, and tells the item to add.

The registry also has the default label, href and note of each app.
Thus the name of a mount is sufficient to make a full link entry.

**A mount is the only item for which the hub goes out of its own directory.**
You can move a hub with no mounts as one unit.
You can move a hub with mounts only together with the directories that it mounts.
If you copy each mounted app into the hub, the copies do not stay current, and no message tells you.
A copy that is not current is much less easy to see than a path that does not resolve.

## 2.7 Derivation Rules

How the app gets each value that it does not see directly.

### A mount prefix

- The path of the `href` of the mount, with its query, its fragment and a last slash removed.
  It has one source: the address that the button shows.
- Not a path from the request, and not only `/`.
- An `href` that is not a path on this origin gives no mount prefix.
  Then the hub does not prepare the mount, and the Health answer gives the cause.

### The dead count

- The link entries with an `href` that has the scheme `file`, which the hub counts in the App config.
- Not a test that examines if a link answers.
  The hub cannot know how the reader went to the page.
  Also, a person can open the same link list directly from a file, and there such a link operates.
- The Health answer and the assembler give it, but the Hub page does not show it.

## 2.8 Presentation Contract

This section tells the data that the app can show, and the persons who can see it.
It also tells which procedures it must be possible for the user to start.
Last, it tells if the data that the user sees agrees with the operation that the app does.

All the persons who go to the hub see all of it.
The hub does not identify the persons, and it shows only its configuration.

This document tells the operation of the hub and the data that it tells a reader.
It does not tell how the hub looks.
A color, a hover state, a border or a typeface is a property of the elements of the page.
The decision about it goes with these elements, not in this document.
The test: paint the buttons in a different color, and if a sentence becomes incorrect, it must not be in this document.

**What the app's output makes plain**

- **One page: a heading, a summary of one line, and the buttons in the sequence of the link list.**
  There are no panels, no filters and no controls: the only operation of the hub is to open apps.
- **Each button shows its label, its address with no change, and its note if the entry has one, in that sequence.**
  The page always shows the address.
  An incorrect host or port is the only failure of the hub.
  A reader cannot find the cause of a problem that the reader cannot see.
- **The buttons are accurately the entries of the link list, in the same sequence.**
  The page does not add, remove, move or change a button.
  If it does, the page and the configuration do not agree, and no part tells which is correct.
- **All links look the same: the page does not put a mark on a dead link.**
  The hub cannot know how the reader went to the page.
  A person can also open the same link list directly from a file, where that button operates.
  Thus a mark that is correct on one page is incorrect on the other page.

  This causes a problem, which we accept, and which this document tells about.
  A reader who clicks a dead link gets no page and no message that tells the cause, and can click it again.
  The hub keeps this information where it does not change how the page looks.
  The Health answer counts the dead links, and the assembler names them.
- **The hub makes the page when a request comes, not in a step before and not with a script in the browser.**
  Thus the page has no script, and a change to the configuration goes to the page at the next request.
  If not, the page that the hub sends and the configuration can be different.
- **A mount with an app that is not there is a button that operates, to a page that tells the correct cause.**
  The button looks the same as all the other buttons.
  When the reader opens it, the reader sees the Mount failure page.
  That page tells which app is missing, from which directory, and who assembles it.
  Thus the reader gets a cause at the location where the reader went.
  The reader does not see a different button in the grid, and does not need to find the cause of that difference.

**The questions every presentation answers**

1. *Which data does the user see when there is no result?
   Where does the app show the number of the items that it did not use?*
   If the link list has no entry, the page tells that the configuration has no links.
   It also tells that the link list is the location to add them.
   The page shows all the items: it shows a dead link as it shows all the other links.
   The Health answer and the assembler give the dead count.
2. *Which flows can the user start?
   For the flows that the user cannot start, which is the cause?*
   The reader can open each app of the link list by its button, also a mounted app.
   The reader can also go back to the hub from the Mount failure page.
   The page has no control for other operations, because the only operation of the hub is to open apps.

   Only the assembler adds, removes or moves a button, or mounts an app.
   This is a change to the App config, which the reader cannot do from the page.
3. *Did a person see that each retrieval operates correctly in the user's own environment?*
   This document records no run of the hub.
   The hub gets only its own configuration and, at its start, each Mount module.
   The hub cannot know if the app at the address of a link answers.
4. *If a person can also get the material from a location that is not this app, does the app give that address?*
   Yes: each button shows its address with no change, thus a reader can see the location of each app.
   A mounted app also keeps the port that its own design gives it.
5. *After the user makes the view smaller, does the number on the screen agree with the items of the next step?*
   No part makes the view smaller, and no step operates on a set of items.
6. *Which limit does the app put on the number of items for one step?
   How does the app reject a larger number, and can the step stop before it does all the items?*
   No step operates on a set of items, and the hub writes no data.
   Thus no step stops before it does all its items.
7. *Which step must a user do after the app rejects a request of the user?*
   At the Mount failure page, run the owner skill that the page names to assemble the app.
   Then start the hub again.
   A 502 at a mount tells that a failure occurred in the mounted app while it answered.
   The hub and its other mounts continue to answer.
   A 404 tells that the address is not a route of the hub: go back to the page of the hub, and use its buttons.
8. *Which persons can get access to the app with its default configuration?
   Who knows when that access becomes larger?*
   Only the loopback address, `127.0.0.1`.
   `--host` makes the access larger.
   Then, at its start, the hub tells the person at its console that other computers can get access to the hub.
   A mount gets the same access: if the access to the hub becomes larger, the access to each mounted app becomes larger.

## 2.9 HTTP API

Each route that a caller — the page, an AI agent, a script — can call over HTTP.
It also gives the stages of 2.4 that each call runs.

A caller gets access to the hub only through these routes.
A caller does not import a module of the hub, and does not read its files.

- `/`, `/index.html`, with all methods — runs Render the page.
  - **Takes** — no data
  - **Answers** — the Hub page
  - **Refuses** — with 500, and names each problem, when the App config does not agree with its schema at that request
- `/app.css`, with all methods — runs no stage.
  - **Takes** — no data
  - **Answers** — the stylesheet, by its name, which does not change
  - **Refuses** — no request, but if the file is missing, the hub rejects the request with 500
- `/healthz`, with all methods — runs Report health.
  - **Takes** — no data
  - **Answers** — the Health answer
  - **Refuses** — no request: the answer has no secret
- Each path below a mount prefix, with all methods — runs Delegate to a mount.
  - **Takes** — the data that the route of the mounted app accepts
  - **Answers** — the Mounted answer, or 308 for the bare prefix, or the Mount failure page with 503 for a mount that the hub could not prepare
  - **Refuses** — with 502, and names the app, when a failure occurs in the mounted app while it answers
- Each other path — runs no stage.
  - **Takes** — no data
  - **Answers** — no data
  - **Refuses** — all requests, with 404

**Guards**

- **The hub's own routes** — `/`, `/index.html`, `/app.css` and `/healthz` cannot be a mount prefix.
  The assembler rejects such a mount.
  Prepare the mounts also rejects it.
  It shows the mount as not prepared, and names the route that the mount blocks.
  The routes of the hub continue to answer.
- **The longest prefix** — if the path of a request is below two mount prefixes, the request goes to the longer prefix.
  Thus a mount at `/a` does not get the requests of an app at `/a/b`.
  A path is below a prefix when it is the prefix, or the prefix followed by `/`.
  `/ab` is not below `/a`.
- **The bare prefix** — the prefix of a prepared mount, without its last slash.
  The hub sends a 308 redirect to the same path with the slash, and keeps the query.
  The hub does not give the bare prefix to the mount as it is.
  The two paths look almost the same to a reader, but not to a browser.
  A relative address on the page resolves against the parent path in the first path, and against the mount in the second path.
- **One prefix, one mount** — if a mount before it in the link list has the same mount prefix, the hub rejects that prefix for the subsequent mount.
  It shows the subsequent mount as not prepared.
- **No path from the request reaches the filesystem** — the hub reads the stylesheet by its name, which does not change.
  It compares a mount prefix with the list in the configuration, and does not make it from the request.

## 2.10 Mountable Handler

How a hub serves the app: when the hub starts, it requires `app.js` and calls `createApp(options)` one time.
This hub is the hub that serves, and no hub mounts it.
Thus this section gives that contract from the side of the hub: the items that the hub requires from each app that it mounts.

- `mountedAt` — the mount prefix below which the app gets requests.
  The hub removes this prefix from each request before the request gets to the handler.

It gives the `(req, res)` handler, or a promise of that handler.
That handler serves the routes of the mounted app, as the app's own server does.
If a program loads `app.js`, no part of the app starts.

An app is mountable when it obeys these two conditions.
The two are the responsibility of the app, not of the hub:

1. **It exports its request handler.**
   Adjacent to its `server.js`, it has an `app.js` that exports `createApp(options)`.
   It is a factory and not only a handler, because such an app can need to prepare before it can answer.
   For example, one app reads an index from a network share, and a different app reads a projected view.
   Only a handler must do that work at the first request.
   Then a failure at the start becomes a broken page for the first person who comes.
2. **Each address that it emits is relative to its own page.**
   A stylesheet at `/app.css` or a call to `/api/data` resolves against the origin, not against the mount.
   Thus, below a prefix, it goes out of the app.
   `./app.css` and `./api/data` follow the page to each location that serves it.

Its `server.js` keeps only the part that listens on the port, with a guard.
With that guard, when you run `server.js` directly, it serves the app on its own port.
When a program requires it, no part starts.
The two procedures that run it give the same app, not a copy of it.

The hub can examine the first condition, but it cannot examine the second condition.
A missing export shows when the hub prepares the mount.
An incorrect absolute address does not show until a reader loads the page and a request goes out of the mount.
The hub does not make the second condition look correct.
A person shows it when the person examines the page of the mounted app, and does not think that it is correct.

In these conditions, the hub cannot prepare a mount:

- The directory has no `app.js`.
- `app.js` exports no `createApp`.
- The handler is not a function.
- A throw or a rejection occurs while the hub prepares the mount.

Then the hub does not prepare the mount: its prefix answers with the Mount failure page, and the Health answer gives the cause.
The hub and all the other mounts continue to answer.

## 2.11 Invariants

Rules that apply in each stage and each route, with no exception:

- **The App config is the only item that makes two hubs different.**
  The hub has no title, no port, no link and no address of its own: two hubs are the same code that reads two files.
  If not, the name of a hub in the code makes each subsequent hub a copy of the first hub.
- **The hub reads only its own configuration, and runs only the apps that that configuration mounts.**
  It calls no service, opens no network share, and keeps no data of its own.
  A mounted app does the operations that its own design tells.
  The hub does not examine it, and the rules of the mounted app are not rules of the hub.
- **A request does not name a file, and does not name a mount.**
  No string from a caller goes to the filesystem or selects a directory.
- **Least exposure by default.**
  The hub answers only the loopback address, until a person gives a host on the command line.
  The hub tells each wider bind clearly to the person who gave the host.
  A mount gets the same access: if the access to the hub becomes larger, the access to each mounted app becomes larger.
- **If a port is in use, the hub stops, and does not try to get the port.**
  The hub stops with an exit code that is not zero, and tells the cause.
  Thus a reader does not need to find which of two servers answered.
- **Only one item writes a directory.**
  Only one item writes the directory of a hub.
  If two items write it, the item that ran last keeps its change, and the next run of the other item cancels that change.
  No message tells you, because the two items operate correctly.
- **The failure of a mounted app stays in its mount.**
  If some apps are in one process, one failure can stop all of them.
  Thus a failure that the hub answers at one prefix does not stop the hub or a different mount.
  The hub also records a failure that it did not get from a handler, and continues to run.
  It connects that failure to no mount, because the hub answered the request of that failure before.

  This causes a problem, which we accept, and which this document tells about.
  If the hub continues after an error that no part caught, it cannot make sure that its state is correct.
  That is the usual cause for a process to stop in such a condition.
  We accept this problem because the hub keeps no data of its own.
  Also, the other procedure is worse: then an app that the hub only serves can stop all the other apps that the hub serves.
- **A mount only adds, for the hub and for the app.**
  With no mount, the hub is only its page and its own routes.
  An app that the hub mounts continues to operate on its own port as it did before.

The goals of 1.4, and the rules that keep them:

| Goal | Carried by |
|---|---|
| One page, one address | 2.8 one page; 2.9 the Hub page |
| The links are configuration, never code | 2.6 `links`; 2.8 the buttons are accurately the entries of the link list |
| The hub itself is configuration too | 2.6; Invariants, The App config is the only item that makes two hubs different |
| Never claim a button works when it cannot | 2.7 The dead count; 2.8 all links look the same, a mount with an app that is not there |
| Nothing to install | Invariants, The hub reads only its own configuration |
| Least exposure by default | 2.8 question 8; Invariants, Least exposure by default |
| An app may be served by the hub itself | 2.4 Delegate to a mount; 2.9 Guards; 2.10 Mountable Handler; Invariants, The failure of a mounted app stays in its mount, A mount only adds, for the hub and for the app |

# 3. Design — "How is the system structured?"

This chapter gives the design that lets the app obey chapter 2.
It gives the containers and the components, and how each component does its work.
It also gives the locations of the files, and the shape that each capability has for the user.

## 3.1 Containers

The runtimes and the data files of the app, and the persons and programs that use them: the view `Containers` of `c4/workspace.dsl`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Container View: Home"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>Reader</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>A person who opens the page<br />and chooses an app by its<br />button.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Client</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A script or an agent that<br />asks the hub whether it is<br />up.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Mounted app</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Another app whose app.js the<br />hub requires and hands every<br />request under its prefix.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 4 ["Home"]
      style 4 fill:#ffffff,stroke:#0b4884,color:#0b4884

      5("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML in a browser]</div><div style='font-size: 80%; margin-top:10px'>The page of buttons in the<br />browser, with its style<br />sheet.</div>")
      style 5 fill:#438dd5,stroke:#2e6295,color:#ffffff
      6("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>The server that renders the<br />page, answers the health<br />check and delegates to the<br />mounts.</div>")
      style 6 fill:#438dd5,stroke:#2e6295,color:#ffffff
      8[("<div style='font-weight: bold'>App config</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The title, the port and the<br />link list of the hub.</div>")]
      style 8 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    5-. "<div>Asks for the page, the style<br />sheet and a mounted app</div><div style='font-size: 70%'>[HTTP]</div>" .->6
    2-. "<div>Asks whether the hub is up</div><div style='font-size: 70%'>[HTTP]</div>" .->6
    6-. "<div>Reads the title, the port and<br />the link list</div><div style='font-size: 70%'>[File read]</div>" .->8
    6-. "<div>Requires its app.js and hands<br />it each request under its<br />prefix</div><div style='font-size: 70%'>[Node.js require]</div>" .->3
    1-. "<div>Opens the page and chooses an<br />app</div><div style='font-size: 70%'></div>" .->5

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

  subgraph diagram ["Component View: Home - Node server"]
    style diagram fill:#ffffff,stroke:#ffffff

    2("<div style='font-weight: bold'>Client</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A script or an agent that<br />asks the hub whether it is<br />up.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Mounted app</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Another app whose app.js the<br />hub requires and hands every<br />request under its prefix.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 4 ["Home"]
      style 4 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 6 ["Node server"]
        style 6 fill:#ffffff,stroke:#2e6295,color:#2e6295

        7("<div style='font-weight: bold'>Hub server</div><div style='font-size: 70%; margin-top: 0px'>[Component: JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Renders the page from the<br />link list, answers /healthz<br />and hands a mount prefix to<br />its app.</div>")
        style 7 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      5("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML in a browser]</div><div style='font-size: 80%; margin-top:10px'>The page of buttons in the<br />browser, with its style<br />sheet.</div>")
      style 5 fill:#438dd5,stroke:#2e6295,color:#ffffff
      8[("<div style='font-weight: bold'>App config</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The title, the port and the<br />link list of the hub.</div>")]
      style 8 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    5-. "<div>Asks for the page, the style<br />sheet and a mounted app</div><div style='font-size: 70%'>[HTTP]</div>" .->7
    2-. "<div>Asks whether the hub is up</div><div style='font-size: 70%'>[HTTP]</div>" .->7
    7-. "<div>Reads the title, the port and<br />the link list</div><div style='font-size: 70%'>[File read]</div>" .->8
    7-. "<div>Requires its app.js and hands<br />it each request under its<br />prefix</div><div style='font-size: 70%'>[Node.js require]</div>" .->3

  end
```

## 3.3 Core Component Responsibilities

One list item for each component, with its file, the stages of 2.4 that it does, its one task and its boundary.
A change that goes across the boundary is a change to two components.
One of the components does each stage of 2.4.
If no component does a stage, no person wrote the code for that activity.

- **Hub server**, the file `server.js` — does the four stages of 2.4, and is in the view `Components-node` of 3.2.
  The four stages are Prepare the mounts, Delegate to a mount, Render the page and Report health.
  Its one task: to answer each route of 2.9 from the App config and the Prepared mounts.
  It also controls the address: it binds to the address, and tells which computers can get access to it.
  Its boundary: if this component makes a decision about how the page looks, there is a second location to change it.
  Also, if a route reads a file that the request names, the network gets access to the filesystem.

How the components interact: the Hub server makes the Hub page, which loads the Stylesheet, the file `public/app.css`, by an address relative to the page.
The Hub server also serves the Stylesheet when the browser sends a request for it.
The Stylesheet is not a component: it does no stage, and it only tells how the Hub page looks.
If a rule in the Stylesheet tells the operation of the page, and not how it looks, the Hub server does not keep that rule.
The page is not a third component: it has no operation of its own, and it is the output of the Hub server.
A mounted app is also not a component of this system: it is a different system, which a mount connects to.

**Node does all of it, and there is no kernel.**

The Hub server selects the route of each request, makes the page from the link list, serves the Stylesheet and gives the Health answer.
It also loads the mounted apps and gives requests to them.
It starts no process, and makes no decision about the subject of an app.
If you replace a mounted app, you change the app that a reader gets through the hub, but not the hub.

## 3.4 Execution Flow

For each component of 3.3, how it does its work at run time.
Give its steps in their sequence, with the names that the code gives them.
Also give each branch, each retry and the parallel work.
Also give each sequence that the code selects, and that the data does not cause.
The sequence of the calls of each flow that the user can start is a dynamic view of `c4/workspace.dsl`.
This section refers to the rules of chapter 2, and does not give them again.

| Flow the user can start | Dynamic view |
|---|---|
| Open an app of the link list, also a mounted app | `Dynamic-server-mount` |
| Go back to the hub from the Mount failure page | `Dynamic-server-load` |

### Hub server

1. `main` runs each time that a person starts `server.js`.
   No program requires the hub, because no hub mounts it (2.10).
2. `resolveOptions` gets `--port`, `--host` and `--title` through `parseArgs`.
   `readAppConfig` reads `app.config.json` adjacent to `server.js`, and examines each field of 2.6.
   If the file does not agree with the schema, it gives each problem.
   Then `main` starts no part, and the process stops with exit code 2 (2.6).
   If not, the port and the title come from the argument, or from the file when there is no argument.
   The host comes from the argument, or it is the loopback address when there is no argument (2.11).
3. `prepareMounts` runs Prepare the mounts.
   For each link entry with a `mount`, `mountPrefix` gets the mount prefix from its `href` (2.7).
   It rejects a missing prefix, a prefix that is one of the hub's own routes, and a prefix that a different mount has (2.9, Guards).
   Then it requires `app.js` in the directory, calls `createApp` with `mountedAt`, and waits for the result (2.10).
   For a refusal or a failure, it keeps the cause, and the mount stays not prepared.
4. The hub puts the Prepared mounts in sequence, with the longest prefix first.
5. For each request, `matchMount` finds the mount with the prefix that the path is below.
   It does this before the hub examines its own routes (2.4, Order Imposed by the Data).
6. `delegate` answers a mount that has no handler with the Mount failure page from `renderMountFailure`.
   It answers the bare prefix with a 308.
   For all other requests, it removes the prefix, keeps the query and calls the handler.
   A throw, or a rejection of the promise that the handler gives, goes to `mountFailed`.
   `mountFailed` answers 502, or closes the connection if the answer started before the failure (2.4, Exception Paths).
7. `/` and `/index.html` run `readAppConfig` again.
   The hub answers them with `renderPage`, from the title and the link list that it read.
   If the file has a problem, the hub answers with 500 and the problems that `describeProblems` names (2.4, Exception Paths).
   `renderButtons` makes the buttons, and it gives each value to `esc` first.
8. The hub reads `/app.css` from `public/` by its name, which does not change.
   It answers `/healthz` from the values that it found at its start and from the Prepared mounts, and `schemeOf` counts `dead` (2.7).
   It answers all other paths with 404.
9. If the port is in use, the hub tells it, and the process stops with exit code 3 (2.11).
10. When the hub listens, it installs the handlers that record an uncaught exception and an unhandled rejection.
    These handlers keep the hub in operation (2.11).
    Before the hub listens, a failure stops the hub and the hub tells it, because no part must stay in operation at that time.
11. Then the hub shows the title, each link with the dead count, and each mount, and if the hub prepared it.
    It also shows the address that it serves, and which computers can get access to it (2.8, question 8).

## 3.5 Directory Structure

Where the files of the app are in the file system, and the rules that put them in layers.
The files of a hub are at its root and below `public/` and `docs/`.
The Hub server and its configuration are at the root, and the files that the browser loads are below `public/`.
The design documents are below `docs/`, and the hub does not read them.
The configuration of the hub is adjacent to the server, and not above it.
Thus you can move the full directory, and each path in it stays correct.

- `server.js` — the Hub server.
- `public/app.css` — the Stylesheet.
- `app.config.json` — the App config.
- `start.cmd` — a launcher of one line that starts the Hub server on Windows.
- `README.txt` — the items that the hub needs, and how to run it.
- `docs/` — this design document and the element inventory of the page, each with its twin.
- `docs/c4/` — the C4 model with the views that this document embeds: `workspace.dsl` and `views/`.

The directory also holds the record that the assembler keeps of the lifecycle of the hub.
The hub does not read it.
A mount adds no file here: the mounted app stays where its owner skill assembled it, and the hub loads it from there.
Thus this layout is correct for all numbers of apps that the hub serves.
All hubs have this same layout.
Two hubs are different only by their `app.config.json`, and by the changes in their own `docs/` since they started.

**What is relocatable, and what that costs.**
A hub with mounts can move only together with the directories that it mounts, because each `appDir` is absolute (2.6).
If you move a mounted app, its mount stops: until a person writes its `appDir` again, the hub shows it as not prepared.
If the hub has no mount, you can copy the full directory to a different location, and run it there with no change.
This is possible because the app reads only the `app.config.json` of 2.6.
It calculates each path from its own directory.

## 3.6 Presentation Form

This section gives each "the user must be able to…" of 2.8, with the component that supplies it.
It also gives the shape that it has for a person (a control, a page or a shortcut), and how many there are.
It also gives the name that the user knows it by.

| Capability | Component | Form | Name the user sees |
|---|---|---|---|
| Open an app of the link list, also a mounted app | Hub server | one button for each entry of the link list, in its sequence | the label of the entry |
| Go back to the hub from a mount that is not there | Hub server | a link on the Mount failure page | Back to, followed by the title of the hub |

Each row is a flow of question 2 of 2.8, and each flow that the reader can start has a row.
The Health answer is for a client, and has no entrance on the page.
To add or to mount an app is for the assembler, and it also has no entrance.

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

- **The configuration controls the hub: the Hub server and the Stylesheet have no host, port, title, address or name of a hub.**
  The code cannot know which hub it serves, and that is the purpose (2.11).
- **No default for an input value: if the App config does not have a field, the hub tells that the field is missing.**
  The hub does not supply a value.
  If not, a hub with no port answers on a port that no person selected.
  No message tells that the hub used a different value (2.6).
- **The hub loads a mount, and does not start it.**
  The hub requires the `app.js` of the mounted app and calls its factory.
  It does not start a second process, and does not start the own server of that app.
  Thus the hub stays one process, one port and one item to stop (2.10).
- **Each address that the Hub page emits is relative to the page: `./app.css`, not `/app.css`.**
  The Mount failure page is the exception: it answers at all depths below a prefix.
  Thus it links to the hub by `/`, and has its style in the page.
  This is because no one relative address to the Stylesheet is correct at all depths.
- **At its start, a failure stops the hub and the hub tells it, but after the start, a failure stays local.**
  An App config that is not correct stops the hub with a message that names the error.
  A port that is in use also stops the hub (2.6, 2.11).
  When the hub listens, a mount that the hub cannot prepare stops only that mount, and tells it at its own prefix.
  This is because one app that no person assembled is not a cause to remove the other buttons.
- **The two design documents do not name each other.**
  This document and the element inventory of the page each give their own scope.
  Thus a person can read the two documents in all sequences.
  When one of them gets new section numbers, the other document stays correct.

  If a rule in one document needs a cause from the other document, write that cause fully.
  Do not refer to it.
  A section number in a different file is a link that becomes incorrect, and no message tells you.

## 4.2 Implementation Guidelines and Tools

- Node `10` or a subsequent version: the hub needs `URL` as a global and `async` functions.
  No part of the hub sets a version, and this document does not record the versions on which the hub ran.
- **Node uses its standard library only.**
  No `npm install`, no CDN, no web font, no image, and no script in the page.
  The hub must run on a computer that has no installed packages.
- The Hub server has only functions in strict mode, with no framework and no class.
  It starts with a comment.
  The comment tells the decisions that the server makes, and the decisions that it lets the App config make.
- Each page, file and refusal that the hub writes is in UTF-8, tells this in its `content-type`, and has `cache-control: no-store`.
  The hub reads the App config as UTF-8.

## 4.3 Safety and Robustness

- **The hub gets no secret, on its command line or at a different location.**
  Each other process can read a list of the processes, and the hub has no data that needs a secret.
- **Every value that reaches the page is escaped, both quote forms included.**
  The hub escapes `&`, `<`, `>`, `"` and `'` one time, where a value becomes markup.
  It does not think that a value is safe because the value is configuration.
  A value can be in an attribute and also in text, and if the hub does not escape it, it goes out of its attribute.
- **The hub reads the Stylesheet by its name, which does not change, and makes no path from the path of the request.**
  If not, a special path goes to the App config or the documents (2.11).
- **The hub compares a mount prefix with the list in the configuration, and does not make it from the request.**
  If not, a request can select a directory (2.11).
- **The hub catches the throw, the rejection and the loose failure of a mounted app.**
  If not, the failure of one app stops the process, and all the other mounts with it (2.11).
- **When the hub starts, it tells about each bind to a wider address than the loopback address.**
  The person who started it then knows that each mounted app has the same access.

## 4.4 Platform Traps

Only the problems that gave a result that a person thought was correct, but that was incorrect:

- **A browser blocks a `file://` link on a page that comes over `http`, and does not tell you.**
  We found it with a list of links in an HTML page that a server sent over `http`.
  Its `file://` buttons did not operate when a person pushed them, and they looked the same as the buttons that operated.
  The hub shows such a link as it shows all the other links, and counts it in the Health answer (2.8).
  It does not put a mark on it on the page, because on a different page that mark is incorrect.

## 4.5 Verification Obligations

Each rule that this document gives, how a person shows that the rule is correct, and who shows it.
Each component of 3.3 is in one row or more.
This is necessary because no person can show that a component operates correctly if no row shows it.
To show that a rule is correct, a person must see the app do the operation that the rule tells.
It is not sufficient to read the code that must do that operation.

| Claim | Rule | Proven by | Performed by |
|---|---|---|---|
| A missing or broken App config stops the hub before it listens, with exit code 2, and the hub names each problem; an argument does not replace a field that the file does not have | 2.6 | on 2026-11-02, the copy started with seven files: no `port`; no `port`, with `--port`; no `title`, with `--title`; no `links` and no `assembledAt`; `port` as text and `links` not a list; a file that is not JSON; and no file. Each time, it stopped with exit code 2, gave the name of each problem, and did not listen. Each test showed a failure on the previous code that supplied the fields | `test_hub.js`, which `node` runs on a copy of the hub in a temporary directory |
| A change to the App config goes to the page at the next request; if the file becomes broken while the hub runs, the hub rejects only the page | 2.4; 2.8 | on 2026-11-02, the test added a title and a button to the file of the running copy, and the page showed them at the next request. Then the test broke the file, and then removed `title`. The hub answered with 500 and gave the name of the problem, and `/healthz` answered. Each test showed a failure on the previous code that read the file one time | `test_hub.js`, which `node` runs on a copy of the hub in a temporary directory |
| The buttons agree with the App config | 2.8 | on 2026-11-02, the 8 anchors of the page agreed with the labels and the hrefs of the App config, in sequence | `test_hub.js`, which `node` runs on a copy of the hub in a temporary directory |
| Text from the configuration cannot become markup | 4.3 | on 2026-11-02, a label had `<script>`, an href had a double quote, and a note had `</a>` and `'`. The page had 8 anchors and no script, and the hub escaped each value | `test_hub.js`, which `node` runs on a copy of the hub in a temporary directory |
| The Hub page has all its parts, and loads only the Stylesheet | 2.8; 4.1 | on 2026-11-02, the page referred only to its buttons and to `./app.css`, and the page had no script | `test_hub.js`, which `node` runs on a copy of the hub in a temporary directory |
| The dead count is in the Health answer, and not on the page | 2.7; 2.8 | on 2026-11-02, `/healthz` gave `dead` 1 for the one `file://` entry, and the page did not put a mark on it | `test_hub.js`, which `node` runs on a copy of the hub in a temporary directory |
| The hub runs from its own directory | 3.5 | on 2026-11-02, the copy started from its own directory and answered | `test_hub.js`, which `node` runs on a copy of the hub in a temporary directory |
| The Hub server is not for one hub only | 2.11; 4.1 | on 2026-11-02, the same source served a second App config with its own title and its one button | `test_hub.js`, which `node` runs on a copy of the hub in a temporary directory |
| A mounted app answers below its prefix | 2.9; 2.10 | on 2026-11-02, an app at the mount `/ok` answered `/ok/`, and it got `mountedAt` as `/ok` | `test_hub.js`, which `node` runs on a copy of the hub in a temporary directory |
| The hub removes the prefix before the app sees it | 2.9 | on 2026-11-02, `/ok/a/b?q=1` went to the app as `/a/b?q=1` | `test_hub.js`, which `node` runs on a copy of the hub in a temporary directory |
| A bare prefix goes to the mount, not above it | 2.9 Guards | on 2026-11-02, the hub sent a 308 redirect from `/ok?q=1` to `/ok/?q=1` | `test_hub.js`, which `node` runs on a copy of the hub in a temporary directory |
| A missing mount does not break the hub | 2.10; 2.11 | on 2026-11-02, a mount at a directory with no `app.js` answered 503 and gave the name of its owner skill, and a different mount answered after it | `test_hub.js`, which `node` runs on a copy of the hub in a temporary directory |
| A throw of a mounted app stays in its mount | 2.4; 2.11 | on 2026-11-02, a handler that caused a throw got the answer 502, and `/healthz` and a different mount answered after it | `test_hub.js`, which `node` runs on a copy of the hub in a temporary directory |
| A rejected promise of a mounted app stays in its mount | 2.4; 2.11 | on 2026-11-02, a handler that gave a rejected promise got the answer 502, and `/healthz` answered after it | `test_hub.js`, which `node` runs on a copy of the hub in a temporary directory |
| A throw of a mounted app after its answer does not stop the process | 2.11 | on 2026-11-02, a handler answered and then caused a throw on a subsequent tick. The process continued to run, and `/healthz` answered | `test_hub.js`, which `node` runs on a copy of the hub in a temporary directory |
| A rejection that a mounted app does not give back does not stop the process | 2.11 | on 2026-11-02, a handler answered and left a rejected promise that it did not give back. The process continued to run, and `/healthz` answered | `test_hub.js`, which `node` runs on a copy of the hub in a temporary directory |
| A mounted app emits no absolute address | 2.10 | — | *not verified*: the hub cannot make the app obey it, and no person read the page of a mounted app to find one |

**The rows not verified** are the checks that a person or an agent must write.
A program can find an absolute address.
Read the page that the mounted app serves, and find `src`, `href` and fetch paths that start with `/`.
The hub cannot make the app obey this rule, thus this document examines it here, and does not think that it is correct.

## 4.6 Defects

Each location where the app does an operation that chapter 2 tells it not to do.
Give each one with the location where a person saw it, and the problems that it causes:

None known.
