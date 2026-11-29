# UnitConv173 - RSDC

> [[RSDC-Standard]]  `2026-11-28`  `ff9f1b920853`
> [[data-types]]  `2026-11-26`  `8517344bb56a`
> [[RSDC-App-tmp]]  `2026-11-27`  `7659efa1392b`
> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-26`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-26`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: absolute zero, browser, button, child process, decimal, factor, header note, hub, JSON, kernel, mermaid, model, port, significant digit, stdin, stdout, subsection, technical word, timeout.

- **App**: UnitConv173 — a page that converts one value from one unit to a different unit of the same quantity: length, weight or temperature.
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

- **The user** — a person who must change a length, a weight or a temperature from one unit to a different unit, some times each day, and who needs a correct value immediately.
- **Callers** — each program or page that calls the app for the user: the page that a person uses, an AI agent, or a script.

## 1.2 Core Vision

The user types one value, selects two units of the same quantity, and gets the converted value.
The app makes sure that each value it shows is a correct conversion.
When the value is not a possible quantity, the app tells the user this, and shows no number.

## 1.3 Current Pain Points

Today the user finds a conversion factor in a table or on a web site, and calculates the value manually, or uses an online converter.
The app does this work on the computer of the user, with no connection to a different site.
The app does not convert between units of two different quantities, and it does not convert more than one value in one operation.

- **A factor from a table can be incorrect, or can be for a different unit.**
  The user cannot easily see this error, and uses an incorrect value.
- **A temperature conversion is not only a multiplication.**
  When the user calculates it manually, the user can forget the offset, and get an incorrect value.
- **An online converter shows a number for each value that the user types.**
  A temperature below absolute zero is not possible, but such a converter can show a number for it, and the user then thinks that the value is correct.
- **To convert a value back, the user must select the two units again.**
  This is two selections for each conversion back, and the user can select an incorrect unit.

## 1.4 System Goals

- **Correct conversion** — for each value and each pair of units of one quantity, the app gives the value that the standard definition of the two units gives.
- **No number for an impossible temperature** — for a temperature below absolute zero, the app gives a message that tells this, and no number.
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
- **Quantity** — one of the three types of measurement that the app converts: length, weight and temperature.
- **Unit** — one unit of a quantity, identified by its symbol, for example `m` for the metre or `C` for the degree Celsius.
- **Absolute zero** — the lowest temperature that is possible: 0 K, −273.15 °C and −459.67 °F.
- **Refusal** — an outcome that gives a message and an error code, and no converted value.

## 2.2 Artifact Types

Each type of data that the app uses: its definition, its purpose, and the content that it must have.
The data is of three types:

- **external inputs**, which come from a source external to the app, and stay after each call.
- **records**, which the app writes and keeps after the call that wrote them.
- **one-run data**, which stays only for one run, and which can come from all sources.
  For the app, a run is one call.

**External inputs**

- **App config** — the file `app.config.json` in the directory of the app.
  It gives the title, the host, the port, the Python that runs the kernel, and the limits of a call.

**Records**

- The app writes no record.

**One-run data**

- **The request** — the data that a caller sends in one call: the quantity, the value as text, the from unit and the to unit, or a request for the list of the quantities and their units.
- **The outcome** — the answer of the app to that call: the converted value with a line of text that shows the conversion, or a refusal, or the list of the quantities and their units.

## 2.3 System Context

The persons and programs that use the app, and the external systems that the app connects to: the view `SystemContext` of `c4/workspace.dsl`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["System Context View: UnitConv173"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>Converts a value on the page.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that mounts the<br />request handler of the app<br />under a path of its own.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>UnitConv173</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Converts one value between<br />two units of length, of<br />weight or of temperature, and<br />refuses a temperature below<br />absolute zero.</div>")
    style 3 fill:#1168bd,stroke:#0b4884,color:#ffffff

    1-. "<div>Converts a value</div><div style='font-size: 70%'></div>" .->3
    2-. "<div>Mounts the request handler</div><div style='font-size: 70%'>[JavaScript]</div>" .->3

  end
```

## 2.4 Dataflow

How data moves between the activities of the app.
This section gives the stages, and the data that each stage reads and writes.
It also gives the writer of each piece of data, and the stages and roles that can read it.
It also gives the sequence that the data causes.
A call has these stages, in this sequence:

- **Relay** gets the request of the caller, examines that it is a JSON object of a permitted size, and gives the request to Decide.
- **Decide** examines the quantity, the units and the value, and writes the outcome: the converted value, a refusal, or the list of the units.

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
| request | one-run data | caller | — | Relay, Decide |
| outcome | one-run data | Decide | — | Relay, caller |

The roles external to the app: the caller supplies the request and reads the outcome.
The user can change the app config manually between two starts of the app.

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

### Order Imposed by the Data

- **Relay before Decide** — Decide reads the request that Relay gives it.
- No stage reads what a later stage writes.

### Exception Paths

- **Ending with nothing written** — each call ends with nothing written, because the app writes no record.
  A request that is not a JSON object gets status 400 and a refusal with the code `bad_request`, and Decide does not run.
  A request with an unknown quantity, a unit of a different quantity, a value that is not a finite number, or a temperature below absolute zero gets status 200 and a refusal from Decide.
- **Stopping midway** — when Decide does not answer in the time that the app config gives, Relay stops it, and the caller gets a refusal with the code `kernel_failed`.
  When the app found no Python when it started, each request of the units or of a conversion gets status 503 and a refusal with the code `no_python`.
- **Re-entering midway** — no stage runs alone: each call runs Relay and then Decide again, with no data from a previous call.

## 2.5 Naming and Data Structures

How the app gives names to the data that it writes or reads, and the structure of that data.

- **The request** — a JSON object in UTF-8.
- **The outcome** — a JSON object in UTF-8, with the field `ok` in each outcome.

The request's fields:

| Field | Meaning |
|---|---|
| `quantity` | the quantity of the two units |
| `value` | the value to convert, as text: a decimal number, with an optional sign and an optional exponent |
| `from` | the unit of the value |
| `to` | the unit of the converted value |

The outcome's fields:

| Field | Meaning |
|---|---|
| `ok` | `true` when the outcome has a converted value or the list of the units, `false` for a refusal |
| `quantity`, `from`, `to` | the values of the request, when `ok` is `true` |
| `value` | the value of the request as a number |
| `result` | the converted value, as a number; a refusal does not have this field |
| `text` | one line that shows the value, its unit, the converted value and its unit |
| `quantities` | the list of the quantities, each with its `id`, its `label` and its `units`, each unit with its `id` and its `name` |
| `error` | the code of a refusal |
| `message` | a sentence for the user that tells why the app refused the request |

The fields that hold code labels, with all the code labels that each field can hold:

| Field | Values |
|---|---|
| `quantity` | `length`, `weight`, `temperature` |
| `from`, `to` for `length` | `mm`, `cm`, `m`, `km`, `in`, `ft`, `yd`, `mi` |
| `from`, `to` for `weight` | `mg`, `g`, `kg`, `t`, `oz`, `lb` |
| `from`, `to` for `temperature` | `C`, `F`, `K` |
| `error` | `bad_request`, `bad_quantity`, `bad_unit`, `bad_value`, `below_absolute_zero`, `kernel_failed`, `no_python`, `too_large`, `method`, `not_found` |

The app keeps 12 significant digits of each converted value and of each value in `text`, and rounds to the nearest value.
Thus, 0.3 m in metres is `0.3`, and 10 cm in metres is `0.1`, with no digit that comes only from the binary form of the number.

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
| `python` | the Python that runs the kernel | `null`, to find `python3` and then `python`, or the path of a Python 3 | a Python that does not start makes each conversion a refusal with `no_python` |
| `maxRequestBytes` | the largest request body that Relay accepts | a positive integer of bytes | a smaller value refuses more requests with `too_large` |
| `kernelTimeoutMs` | the longest time, in milliseconds, that one call of Decide can use | a positive integer | a smaller value can stop a slow computer with `kernel_failed` |

## 2.7 Derivation Rules

How the app gets each value that it does not see directly.

### The Python that runs the kernel

- The app uses the `python` of 2.6 when it is not `null`, because the user selected it.
  Else it uses the first of `python3` and `python` that starts and gives its version, because a computer can have one of the two names only.
- The app must not use a Python that did not start: a name on the path that does not start is not a Python.
- When no Python starts, `/healthz` gives `"ok": false` and `"python": null`, and each conversion gets a refusal with the code `no_python`.

## 2.8 Presentation Contract

This section tells the data that the app can show, and the persons who can see it.
It also tells which procedures it must be possible for the user to start.
Last, it tells if the data that the user sees agrees with the operation that the app does.

**What the app's output makes plain**

- **A refusal is not a value.**
  The page shows the message of a refusal in a different area from a converted value, and removes the previous converted value.
  If the page shows a refusal as a number, or keeps the previous value, the user uses a value that the app did not calculate.
- **The units of the converted value.**
  The line of the outcome gives the unit of each of the two values.
  If it does not, the user can read a value in the incorrect unit.
- **A swap converts again.**
  After a swap, the page shows the outcome for the swapped units, also when that outcome is a refusal, for example −300 °F that becomes −300 °C.
  If the page keeps the previous value, the user reads a value in the incorrect unit.

**The questions every presentation answers**

1. *Which data does the user see when there is no result?
   Where does the app show the number of the items that it did not use?*
   When there is no result, the page shows the message of the refusal, and no number.
   Each request has one value, thus there is no number of items that the app did not use.
2. *Which flows can the user start?
   For the flows that the user cannot start, which is the cause?*
   The user must be able to open the page and see the quantities and their units, and must be able to convert one value.
   The user must also be able to swap the from unit and the to unit, and get the conversion of the same value in the swapped units, with one action.
   There is no flow that the user cannot start.
3. *Did a person see that each retrieval operates correctly in the user's own environment?*
   The app gets no data from a different location.
   The list of the units comes from the app itself, and a person saw it on the page on this computer.
4. *If a person can also get the material from a location that is not this app, does the app give that address?*
   There is none: the units and their factors are standard definitions, and the app gives no external address.
5. *After the user makes the view smaller, does the number on the screen agree with the items of the next step?*
   There is none: the page has no view that the user can make smaller.
6. *Which limit does the app put on the number of items for one step?
   How does the app reject a larger number, and can the step stop before it does all the items?*
   One step converts one value.
   A value of more than 40 characters gets a refusal with the code `bad_value`, and a request body larger than `maxRequestBytes` gets status 413 with the code `too_large`.
   A step cannot stop before its end with a part of a result.
7. *Which step must a user do after the app rejects a request of the user?*
   The user reads the message, changes the value or the units, and converts again.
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
- `GET /api/units` — runs Relay and Decide.
  - **Takes** — no data
  - **Answers** — the outcome with `quantities`
  - **Refuses** — a different method, with status 405 and the code `method`.
    No Python, with status 503 and the code `no_python`
- `POST /api/convert` — runs Relay and Decide.
  - **Takes** — the request of 2.5, as JSON
  - **Answers** — status 200 with the outcome: the converted value, or a refusal
  - **Refuses** — through the guards below: **Body size**, **JSON object**, **Quantity and units**, **Value** and **Absolute zero**.
    A different method, with status 405 and the code `method`
- `GET /healthz` — runs no stage.
  - **Takes** — no data
  - **Answers** — the values that the app found when it started
  - **Refuses** — no request: the answer has no secret

**Guards**

- **Body size** — accepts a body of `maxRequestBytes` bytes or less, and also a body of accurately that size.
  Refuses a larger body with status 413 and the code `too_large`.
  It controls `POST /api/convert`.
- **JSON object** — accepts a body that is one JSON object.
  Refuses other JSON, for example an array, and text that is not JSON, with status 400 and the code `bad_request`.
  It controls `POST /api/convert`.
- **Quantity and units** — accepts only the code labels of 2.5, and two units of the same quantity.
  Refuses an unknown quantity with `bad_quantity`, and a unit that is not of the quantity with `bad_unit`, both with status 200.
  It controls `POST /api/convert`.
- **Value** — accepts a decimal number of 1 to 40 characters that gives a finite value.
  Refuses an empty value, text that is not a number, `NaN`, an infinite value, a value longer than 40 characters and a value that has no finite result, with `bad_value` and status 200.
  A value of accurately 40 characters is accepted.
  It controls `POST /api/convert`.
- **Absolute zero** — for temperature, accepts a value equal to or larger than absolute zero in the unit of the value: −273.15 for `C`, −459.67 for `F` and 0 for `K`.
  A value accurately at absolute zero converts.
  It refuses a smaller value with `below_absolute_zero`, status 200, a message that tells that the value is below absolute zero, and no `result`.
  It controls `POST /api/convert`.

## 2.10 Mountable Handler

How a hub serves the app: when the hub starts, it requires `app.js` and calls `createApp(options)` one time.

- `mountedAt` — the path prefix below which the app gets requests.
  The hub removes this prefix from each request before the request gets to the handler.
- `appDir` — the directory of the app, where the handler finds `app.config.json`, the page and the kernel.
  When it is missing, the directory of `app.js`.
- `config` — the content of `app.config.json`, when the hub read it before.
  When it is missing, the handler reads the file.

The handler does not read `mountedAt`.
It answers each request by the path that stays after the hub removed the prefix, and the page sends each request to an address relative to itself, thus the page operates below each prefix.

It gives the `(req, res)` handler, or a promise of that handler.
That handler serves the routes of 2.9, with their guards, as the app's own server does.
If a program loads `app.js`, no part of the app starts.
When `app.config.json` is missing or is not valid JSON, `createApp` stops with the error, and gives no handler.

## 2.11 Invariants

Rules that apply in each stage and each route, with no exception:

- **Each outcome of a conversion has `ok`, and a refusal has no `result`.**
  If a refusal has a number, a caller can show that number as a converted value.
- **The app writes no file.**
  If it writes a file, a copy of the app to a different directory takes data with it that no section of this document tells about.
- **Decide does each examination again, whatever Relay did.**
  If Decide depends on Relay for an examination, a hub that calls Decide through a different relay gets values that no guard examined.

The goals of 1.4, and the rules that keep them:

| Goal | Carried by |
|---|---|
| Correct conversion | 2.5 precision, 2.9 Quantity and units and Value guards |
| No number for an impossible temperature | 2.9 Absolute zero guard, the first rule above |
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

  subgraph diagram ["Container View: UnitConv173"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>Converts a value on the page.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that mounts the<br />request handler of the app<br />under a path of its own.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 3 ["UnitConv173"]
      style 3 fill:#ffffff,stroke:#0b4884,color:#0b4884

      11[("<div style='font-weight: bold'>App config</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The title, the host, the<br />port, the Python and the<br />limits of the app.</div>")]
      style 11 fill:#438dd5,stroke:#2e6295,color:#ffffff
      4("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML, CSS, JavaScript]</div><div style='font-size: 80%; margin-top:10px'>The page in the browser that<br />fills the unit lists and<br />shows each answer.</div>")
      style 4 fill:#438dd5,stroke:#2e6295,color:#ffffff
      6("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>Serves the page and relays<br />each request to the Python<br />kernel.</div>")
      style 6 fill:#438dd5,stroke:#2e6295,color:#ffffff
      9("<div style='font-weight: bold'>Python scripts</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python]</div><div style='font-size: 80%; margin-top:10px'>Holds every unit and factor,<br />and decides each conversion.</div>")
      style 9 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    1-. "<div>Converts a value</div><div style='font-size: 70%'></div>" .->4
    4-. "<div>Requests the units and each<br />conversion</div><div style='font-size: 70%'>[HTTP, JSON]</div>" .->6
    6-. "<div>Reads the settings</div><div style='font-size: 70%'>[JSON file]</div>" .->11
    6-. "<div>Starts the kernel for each<br />request</div><div style='font-size: 70%'>[Child process, JSON on stdin]</div>" .->9
    2-. "<div>Mounts the request handler</div><div style='font-size: 70%'>[JavaScript]</div>" .->6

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

  subgraph diagram ["Component View: UnitConv173 - Pages"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>User</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>Converts a value on the page.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff

    subgraph 3 ["UnitConv173"]
      style 3 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 4 ["Pages"]
        style 4 fill:#ffffff,stroke:#2e6295,color:#2e6295

        5("<div style='font-weight: bold'>Index</div><div style='font-size: 70%; margin-top: 0px'>[Component: HTML, JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Sends one conversion to the<br />server, swaps the two units,<br />and shows the result or the<br />message.</div>")
        style 5 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      6("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>Serves the page and relays<br />each request to the Python<br />kernel.</div>")
      style 6 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    1-. "<div>Converts a value</div><div style='font-size: 70%'></div>" .->5
    5-. "<div>Requests the units and each<br />conversion</div><div style='font-size: 70%'>[HTTP, JSON]</div>" .->6

  end
```

### Node server

The view `Components-node`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: UnitConv173 - Node server"]
    style diagram fill:#ffffff,stroke:#ffffff

    2("<div style='font-weight: bold'>Hub</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>A program that mounts the<br />request handler of the app<br />under a path of its own.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 3 ["UnitConv173"]
      style 3 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 6 ["Node server"]
        style 6 fill:#ffffff,stroke:#2e6295,color:#2e6295

        7("<div style='font-weight: bold'>Server</div><div style='font-size: 70%; margin-top: 0px'>[Component: JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Listens on the host and the<br />port of the app config.</div>")
        style 7 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
        8("<div style='font-weight: bold'>App</div><div style='font-size: 70%; margin-top: 0px'>[Component: JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Answers each request: the<br />page, the health check, the<br />units and a conversion.</div>")
        style 8 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      11[("<div style='font-weight: bold'>App config</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The title, the host, the<br />port, the Python and the<br />limits of the app.</div>")]
      style 11 fill:#438dd5,stroke:#2e6295,color:#ffffff
      4("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML, CSS, JavaScript]</div><div style='font-size: 80%; margin-top:10px'>The page in the browser that<br />fills the unit lists and<br />shows each answer.</div>")
      style 4 fill:#438dd5,stroke:#2e6295,color:#ffffff
      9("<div style='font-weight: bold'>Python scripts</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python]</div><div style='font-size: 80%; margin-top:10px'>Holds every unit and factor,<br />and decides each conversion.</div>")
      style 9 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    4-. "<div>Requests the units and each<br />conversion</div><div style='font-size: 70%'>[HTTP, JSON]</div>" .->8
    7-. "<div>Creates the request handler</div><div style='font-size: 70%'>[JavaScript]</div>" .->8
    8-. "<div>Reads the settings</div><div style='font-size: 70%'>[JSON file]</div>" .->11
    8-. "<div>Starts the kernel for each<br />request</div><div style='font-size: 70%'>[Child process, JSON on stdin]</div>" .->9
    2-. "<div>Mounts the request handler</div><div style='font-size: 70%'>[JavaScript]</div>" .->8

  end
```

### Python scripts

The view `Components-scripts`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: UnitConv173 - Python scripts"]
    style diagram fill:#ffffff,stroke:#ffffff

    subgraph 3 ["UnitConv173"]
      style 3 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 9 ["Python scripts"]
        style 9 fill:#ffffff,stroke:#2e6295,color:#2e6295

        10("<div style='font-weight: bold'>Convert</div><div style='font-size: 70%; margin-top: 0px'>[Component: Python]</div><div style='font-size: 80%; margin-top:10px'>Answers one units or convert<br />request from stdin with JSON<br />on stdout.</div>")
        style 10 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      6("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>Serves the page and relays<br />each request to the Python<br />kernel.</div>")
      style 6 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    6-. "<div>Starts the kernel for each<br />request</div><div style='font-size: 70%'>[Child process, JSON on stdin]</div>" .->10

  end
```

## 3.3 Core Component Responsibilities

One list item for each component, with its file, the stages of 2.4 that it does, its one task and its boundary.
A change that goes across the boundary is a change to two components.
One of the components does each stage of 2.4.
If no component does a stage, no person wrote the code for that activity.

- **Index**, the files `public/index.html` and `public/page.js` — does no stage of 2.4, and is in the view `Components-public` of 3.2.
  Its one task: it fills the lists of the quantities and the units from the outcome of `GET /api/units`, swaps the from unit and the to unit, sends one conversion, and shows the outcome.
  Its boundary: it knows no unit and no factor.
  A unit that it adds itself is a unit that Decide refuses.
- **Server**, the file `server.js` — does no stage of 2.4, and is in the view `Components-node` of 3.2.
  Its one task: it reads `app.config.json` and listens on its `host` and `port` with the handler of App.
  Its boundary: it serves no route itself.
  A route added here is a route that a hub does not serve.
- **App**, the file `app.js` — does Relay of 2.4, and is in the view `Components-node` of 3.2.
  Its one task: it selects the route of each request, serves the page, does the guards Body size and JSON object, and starts Convert for each call of the units or of a conversion.
  Its boundary: it makes no decision about a unit or a value.
  A rule of a unit written here is a rule that a different relay does not keep.
- **Convert**, the file `scripts/convert.py` — does Decide of 2.4, and is in the view `Components-scripts` of 3.2.
  Its one task: it holds each quantity, unit and factor, does the guards Quantity and units, Value and Absolute zero, and calculates the outcome.
  Its boundary: it reads only stdin and writes only stdout.
  A file or a network call here makes the app no longer only a calculation.

How the components interact: Index sends the request of a route to App and gets its answer.
App sends one JSON request on the stdin of the child process Convert and reads one JSON outcome on its stdout.
Server gives the requests of its port to App.

**Node serves and spawns, and Python decides.**

The server selects the route, examines only the size of the body and that it is a JSON object, and sends the quantity, the value and the two units to the kernel with no change.
The kernel makes each decision about a quantity, a unit, a value and absolute zero.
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
| Open the page and see the quantities and their units | `Dynamic-index-load` |
| Convert one value | `Dynamic-index-form` |
| Swap the two units and convert again | `Dynamic-index-form` |

### Index

1. `init` gets `./api/units`, puts each quantity in the list `quantity`, and calls `fillUnits`.
2. `fillUnits` puts the units of the selected quantity in the lists `from` and `to`, and selects the second unit in `to`.
3. A change of `quantity` calls `fillUnits` again and hides the result and the message.
   It calls no route.
4. The submit of the form calls `convert`, which posts the four fields to `./api/convert`.
5. The click of `swap` calls `swapSelections`, which swaps the values of `from` and `to`, and then calls `convert`.
6. `show` hides the result and the message, and then shows `text` in `result` when `ok` is `true`, or `message` in `message` when it is not.
   It writes each value with `textContent`.

### Server

1. `start` calls `readConfig`, makes an HTTP server with `createApp`, and calls `listen` with `port` and `host`.
2. `start` runs only when `server.js` is the main module.

### App

1. `createApp` reads the config, calls `findPython` one time, and keeps the time when it started.
2. The handler selects the route by the method and the path.
3. For `POST /api/convert`, it collects the body, stops at `maxRequestBytes`, parses the JSON, and makes a new request with only `op`, `quantity`, `value`, `from` and `to`.
4. `runKernel` starts Convert, writes the request on stdin, and kills the child process after `kernelTimeoutMs`.
5. It parses stdout as JSON, and sends it.
   When stdout is not JSON, it sends a refusal with `kernel_failed`.

### Convert

1. `main` reads stdin as JSON and calls `handle`.
2. `handle` calls `units_catalog` for `op` `units`, and `convert` for `op` `convert`.
3. `convert` finds the quantity and the two units, then `parse_value` parses the value with `Decimal`.
4. For temperature, it compares the value with `ABSOLUTE_ZERO` of the unit, and then converts through kelvin with `to_kelvin` and `from_kelvin`.
   For the other quantities, it multiplies by the factor of the from unit and divides by the factor of the to unit.
5. `tidy` keeps 12 significant digits, and `main` writes the outcome or the refusal on stdout.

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
- `scripts/convert.py` — Convert
- `tests/test_convert.py` — the unit tests of Convert
- `tests/server.test.js` — the unit tests of Server and App
- `start.cmd` — starts the app on Windows
- `README.txt` — how to start the app, and its files
- `docs/` — this document, its twin, the wireframe, the log of the requests and the C4 model

**What is relocatable, and what that costs.**
The full directory can move.
A move of one file out of it breaks the app, because App finds the page, the kernel and the config from its own directory.
You can copy the full directory to a different location, and run it there with no change.
This is possible because the app reads only the `app.config.json` of 2.6.
It calculates each path from its own directory.

## 3.6 Presentation Form

This section gives each "the user must be able to…" of 2.8, with the component that supplies it.
It also gives the shape that it has for a person (a control, a page or a shortcut), and how many there are.
It also gives the name that the user knows it by.

| Capability | Component | Form | Name the user sees |
|---|---|---|---|
| Open the page and see the quantities and their units | Index | one page, and three lists | Unit converter |
| Convert one value | Index | one form with one button | Convert |
| Swap the two units and convert again | Index | one button | Swap |

The list of the quantities only selects the units that the two other lists show.
It is not a capability: each check stays correct when you remove it and type the units of one quantity.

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
- **`public/page.js` keeps `swapSelections` apart from the page, and exports it when Node loads the file.**
  If not, no unit test can call the swap, and a change that breaks it shows only in a browser.
- **Each unit and each factor is in the kernel only.**
  The page gets the units from `GET /api/units`.
  If the page or the server has its own list, the two lists become different, and the page offers a unit that the kernel refuses.
- **The kernel parses the value with `Decimal`, and not with `float`.**
  `float` accepts text such as `1_000` and `infinity`.
  Then the Value guard of 2.9 accepts a value that it must refuse.

## 4.2 Implementation Guidelines and Tools

- Node 22 or a subsequent version, Python 3.10 or a subsequent version.
- **Node and Python use their standard libraries only.**
  No `npm install`, no `pip install`, no CDN, and no font that the page downloads when it opens.
  The app must run on a computer that has no installed packages.
- The kernel uses `from __future__ import annotations` and type hints on its functions.
  The server uses `'use strict'` and CommonJS modules.
- Each request and each outcome is JSON in UTF-8.
  The kernel writes `°` as a character, not as an escape.

## 4.3 Safety and Robustness

- **No secret on a command line.**
  Each other process can read a list of the processes, thus a password gets to Python only on `stdin`.
- **The guards of 2.9 are enforced again inside the Python kernel.**
  If not, when one route does not do a check, the server sends requests to the network behind it.
- **Every value that reaches the page is escaped, both quote forms included.**
  If not, a value from a request or from a file runs as markup in the page.
- **The server sends to the kernel only the five fields of a conversion.**
  If it sends the full body, a caller can set `op` and start an operation of the kernel that no route gives.
- **Each answer has `Cache-Control: no-store` and `X-Content-Type-Options: nosniff`.**
  If not, a browser can keep an old outcome, or read a JSON answer as a script.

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
| Convert converts length and weight by the factors of 2.5, with 12 significant digits | 2.5, 1.4 Correct conversion | `LengthAndWeight` in `tests/test_convert.py`: 1 mi is 1.609344 km, 1 lb is 0.45359237 kg, 10 cm is 0.1 m | unit test |
| Convert converts temperature through kelvin, and absolute zero itself converts | 2.9 Absolute zero | `Temperature.test_boiling_water` and `Temperature.test_absolute_zero_itself_converts` in `tests/test_convert.py` | unit test |
| A temperature below absolute zero gets a refusal with `below_absolute_zero` and no `result` | 2.9 Absolute zero, 2.11 | `Temperature.test_below_absolute_zero_gets_a_message_not_a_number` and `test_refusal_answer_carries_no_number`; `POST /api/convert` with −300 °C answered `"error":"below_absolute_zero"` and no `result` | unit test; HTTP request |
| Convert refuses an unknown quantity, a unit of a different quantity and each value that is not a finite number | 2.9 Quantity and units, Value | `test_unit_of_another_quantity_is_refused`, `test_unknown_quantity_is_refused`, `test_bad_values_are_refused`, `test_overflow_is_refused` | unit test |
| App relays a conversion and the units to Convert, and refuses a body that is not JSON or is too large | 2.9 Body size, JSON object | `tests/server.test.js`: `a conversion is relayed to the kernel`, `units come from the kernel`, `a body that is not JSON is refused`, `a body that is too large is refused` | unit test |
| `/healthz` gives the port, the Python and the time when the app started | 2.9, 2.7 | `healthz says what was resolved` in `tests/server.test.js` | unit test |
| Server starts nothing when a program requires it, and App answers with no port bound | 2.10, 4.1 | `requiring server.js starts nothing` in `tests/server.test.js`; `createApp()` answered `GET /healthz` with status 200 with no port bound | unit test; HTTP request |
| Index sends each request to an address relative to itself | 4.1 | `page addresses are relative to the page` in `tests/server.test.js` | unit test |
| Index shows a refusal in the message area, with no number, and removes the previous result | 2.8 | the page in a browser: −300 °C showed the message and hid the result | a person who uses the page in a browser |
| Index swaps the from unit and the to unit and converts again, also when the swapped value is refused | 2.8 | `swapSelections swaps the from unit and the to unit` and `the page has a Swap button that converts again` in `tests/server.test.js`; the page in a browser: metre to foot, then Swap showed `1 ft = 0.3048 m`, and −300 °F to °C, Swap showed the refusal with the result hidden | unit test; a person who uses the page in a browser |
| A value of accurately 40 characters is accepted, and a body of accurately `maxRequestBytes` bytes is accepted | 2.9 Value, Body size | — | *not verified*: the tests examine 41 characters and 5000 bytes only |
| A missing field of `app.config.json` gets a message | 2.6 | — | *not verified*: the code reads each field with no examination |

**The rows not verified** are the checks that a person or an agent must write.
A unit test can convert a value of 40 characters, and post a body of accurately `maxRequestBytes` bytes.
A unit test can call `createApp` with a config that has no `port`, and expect an error.

## 4.6 Defects

Each location where the app does an operation that chapter 2 tells it not to do.
Give each one with the location where a person saw it, and the problems that it causes:

- **A missing field of `app.config.json` gets no message (2.6).**
  In `app.js`, a missing `maxRequestBytes` becomes 2048 and a missing `kernelTimeoutMs` becomes 5000, with no message.
  In `server.js`, a missing `port` or `host` goes to `listen` as `undefined`, and the server then listens on a random port of each address of the computer.
  The user sees no error, and the app can be open to the network.
