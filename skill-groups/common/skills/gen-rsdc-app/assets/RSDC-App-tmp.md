# {APP} - RSDC

> Version: 261121
> [[RSDC-Standard]]  `2026-11-28`  `ff9f1b920853`
> [[data-types]]  `2026-12-13`  `3745c7e1c995`
> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-26`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: child process, header note, kernel, model, package, password, secret, stdin, stdout, subsection, technical word, timeout.

> **This is the template, not a document.**
> Fill each `{PLACEHOLDER}` from the app's own source and from the results of its runs.
> If a filled document has a placeholder, it has a part that no person and no agent wrote.

> Some blocks show one stage, one type of data, one route or one component.
> Write one such block for each item of that type that the app has.
> If the app has no content for an **Optional** section, keep its heading.
> Below the heading, write only the line `The app has none.`
> Thus, the numbers of the subsequent sections do not change.

> `RSDC-App-tmp-tw.md` is the twin of this file, line for line.
> For each sentence that an RSDC gets from this file, the twin gives the text that the RSDC twin uses.
> The shape comes only from this file.

> A filled document gives a link to this file in its header quote, directly below `> [[data-types]]` and above the two STE links: `> [[RSDC-App-tmp]]`.
> `depends_on.py` records the fingerprint of this file after that link.
> With that line, the twin of the document finds the text of these sentences.
> Also, with that line, each subsequent change to this file shows.

> The standard that this shape follows is `{skillGroups.common}/references/RSDC-Standard.md`, at **Version** 261121.
> That is the last version that this shape agrees with.
> After each link to the standard above, the header quote records the fingerprint of the content that this shape agrees with.
> This template does not give the rules of the standard again.
> Its 2.3 is the System Context of the standard, the view `SystemContext` of the C4 model.
> Its 2.4 is the Dataflow of the standard, a read/write table.

> Each diagram is a view of `c4/workspace.dsl`, the C4 model adjacent to this document.
> Embed each view as `structurizr export -w c4/workspace.dsl -f mermaid` writes it, and do not change it.
> If a person makes or edits a diagram manually, the diagram is a second copy of the C4 model.
> Then that diagram becomes different from the code.

> The document is in STE, as the standard tells.
> Keep the two links in the header quote, to the STE specification and to the STE rules of this repository.
> Also keep the STE header note.
> In the `Technical words:` line, give each technical word that the document uses.

> When you complete the document, remove the blocks from the line "This is the template, not a document." to this line.
> Also remove each other line that starts with `>`.
> Also remove the `> Version:` line.
> Do not remove the links in the header quote or the STE header note.

- **App**: {APP} — {THE_APP_IN_PLAIN_WORDS}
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

- **{THE_USER}** — {WHO_USES_THE_APP_HOW_OFTEN_AND_WHAT_THEY_NEED}
- **Callers** — each program or page that calls the app for {THE_USER}: the page that a person uses, an AI agent, or a script.

## 1.2 Core Vision

{WHAT_THE_APP_ACHIEVES_AND_WHY_IT_MATTERS}

## 1.3 Current Pain Points

{HOW_IT_IS_DONE_TODAY_AND_WHAT_THE_APP_TAKES_OVER_FROM_IT}
{WHAT_OF_IT_IS_DELIBERATELY_NOT_CARRIED_OVER}

> Write each item below as a problem that the user has.
> Do not write it as a missing function, because a missing function gives the solution before the problem.

- **{AN_OBSTACLE_IN_THE_CURRENT_PROCESS}**
  {THE_INEFFICIENCY_OR_MUDDLED_LOGIC_IT_CAUSES}

## 1.4 System Goals

> Give each goal a short name that is different from the names of the other goals.
> The table of the goals refers to each goal by its name.

- **{GOAL}** — {A_PROPERTY_THE_APP_MUST_HAVE_THAT_SOMEONE_ELSE_COULD_CHECK}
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

> Give the definition of each noun one time.
> If a different section gives the definition of a term again, the term has a second definition, and the two definitions become different.
>
> Name no data in a definition.
> The section Artifact Types, after this section, gives the definitions of the data.

- **Caller** — a caller of 1.1, in the role that this chapter gives it.
  It is a program or a page that calls a route of the app.
- **Hub** — the hub of 1.4, in the role that this chapter gives it.
  It is a program that serves the app, below a path prefix that it selects.
  It is not the app's own server.
- **{PERSON}** — {A_PERSON_OF_1_1}, in the role that this chapter gives it.
- **{TERM}** — {ITS_ONE_DEFINITION}

## 2.2 Artifact Types

Each type of data that the app uses: its definition, its purpose, and the content that it must have.
The data is of three types:

- **external inputs**, which come from a source external to the app, and stay after each call.
  A record that a previous run wrote is an external input for a run that only reads it.
- **records**, which the app writes and keeps after the call that wrote them.
- **one-run data**, which stays only for one run, and which can come from all sources.
  For the app, a run is one call.

**External inputs**

> Name a group only when the read/write table shows some inputs in one row.
> If not, give each input as one item.
>
> Give the location of each input as a location that the configuration of the app gives.
> Do not give it as an absolute path on one computer.

*{INPUT_GROUP}* — the inputs below, with the name **{INPUT_GROUP}** for all of them: {WHAT_THE_GROUP_IS}.
They are below {THE_LOCATIONS_THE_CONFIGURATION_NAMES}.

- **{EXTERNAL_INPUT}** — {WHAT_IT_IS_WHERE_IT_LIES_WHAT_IT_IS_FOR_AND_WHAT_ITS_CONTENT_MUST_BE}

**Records**

- **{RECORD}** — {WHAT_IT_IS_WHAT_IT_IS_FOR_AND_WHAT_ITS_CONTENT_MUST_BE}

**One-run data**

- **The request** — the data that a caller sends in one call: {WHAT_THE_REQUEST_HOLDS}.
- **The outcome** — the answer of the app to that call: {WHAT_THE_OUTCOME_HOLDS}.

## 2.3 System Context

The persons and programs that use the app, and the external systems that the app connects to: the view `SystemContext` of `c4/workspace.dsl`.

> Embed the view as the first block of this template tells.
> Give each person and each external system of the view the name that 2.1 or 2.2 gives it.
> If the C4 model gives a different name, agree on one name with the user.
> Then change the C4 model, 2.1 or 2.2 to that name, before you embed the view.

```mermaid
{SYSTEM_CONTEXT_VIEW}
```

## 2.4 Dataflow

How data moves between the activities of the app.
This section gives the stages, and the data that each stage reads and writes.
It also gives the writer of each piece of data, and the stages and roles that can read it.
It also gives the sequence that the data causes.
A call has these stages, in this sequence:

- **{STAGE_1}** {WHAT_IT_DOES}
- **{STAGE_2}** {WHAT_IT_DOES}

### Read/Write Table

Each row is one piece of data.
This table is the one location that gives the data that each stage reads and writes.
For each piece of data, it is also the one location that gives the type, the writer, and each stage or role that reads it.
No diagram gives this information again.

> Write one row for each piece of data that a call uses.
> Use the name that 2.1 or 2.2 gives the data, with no change.
> Name only the data that a run reads or writes.
> When a document refers to a different document, no data moves.
> The table uses the names of the data and of the stages, and the C4 model uses the names of the code.
> The two names can be different, and `check-rsdc` finds the pairs by their file paths.

- **Type** — an external input, one-run data or a record, as 2.2 gives their definitions.
- **Written by** — each stage or role that writes it.
  An external input has no writer.
  A role that changes an external input manually is in brackets.
  For a record of a previous run, give in brackets the writer of the previous run.
  Also tell how the run finds the record.
- **Made from** — for a record only: the data that the writer puts into the record, or uses to make its content.
  The writer reads each piece of data that this column names.
  Data that only controls the writer (for example, {AN_EXAMPLE_FROM_THIS_TABLE}) is not in this column.
- **Read by** — each stage or role that reads it.
  A stage that reads a record and also writes it is in the two columns: it edits the record in turn.

| Data | Type | Written by | Made from | Read by |
|---|---|---|---|---|
| {EXTERNAL_INPUT} | external input | — | — | {STAGE_1} |
| request | one-run data | caller | — | {STAGE_1} |
| {RECORD} | record | {STAGE_1} | request | {STAGE_2} |
| outcome | one-run data | {STAGE_2} | — | caller |

The roles external to the app: {EACH_ROLE_WITH_WHAT_IT_SUPPLIES_AND_WHAT_IT_READS}.

### Data Read/Write Rules

This section gives the information about the data of the table that the table cannot show.
For each piece of data, it tells where the data applies, and if the writer writes the data fully.
It also tells if the data stays the same after the writer writes it, and which stage or role removes it:

- **External inputs** have no stage as their writer, and each stage that reads one only reads it.
- **The request and the outcome** stay only during the call.
  {WHAT_OF_THEM_A_RECORD_KEEPS}
  No other item keeps them, thus no item removes them.
- **{RECORD}**
  {WHETHER_WRITTEN_WHOLE_READ_ONLY_ONCE_WRITTEN_AND_WHO_DELETES_IT}

> A record that the app writes can have a second writer that does not read the record first.
> In that condition, keep the paragraph below and name the record.
> If not, remove the paragraph.
> If each subsequent writer of a record also reads the record, the writers edit it in turn.
> This is not a defect, thus do not write the paragraph.

**A defect by the one-writer rule.**
Each record that the app writes must have one writer.
More than one writer is correct only if each subsequent writer also reads the record.
Then each subsequent writer edits the data that the previous writer wrote.
If not, when one stage runs again, it erases the result of a different stage, and no message tells you.
{THE_RECORD_WITH_TWO_WRITERS_WHAT_IT_COSTS_AND_WHAT_WOULD_REMOVE_IT}

> If a stage reads data that has no source, keep the paragraph below and name the data.
> Data has no source when it is not an external input, no external role supplies it, and no stage writes it.
> If no data is of this type, remove the paragraph.

**A defect by the has-a-source rule.**
Data that a stage reads must be an external input, or an external role must supply it, or a stage must write it.
If not, no part of the app makes the data.
Then you find the problem only when the data is missing for the first time.
{THE_DATA_WITH_NO_SOURCE_WHAT_IT_COSTS_AND_WHAT_WOULD_SUPPLY_IT}

### Order Imposed by the Data

- **{STAGE_1} before {STAGE_2}** — {THE_DATA_THAT_IMPOSES_IT}
- No stage reads what a later stage writes.

### Exception Paths

> For each path, also give the outcome of the call.
> An empty answer, an error code or a timeout is also an outcome that the caller gets.

- **Ending with nothing written** — {WHEN_A_CALL_WRITES_NOTHING_AND_WHAT_IT_LEAVES}
- **Stopping midway** — {WHEN_A_CALL_STOPS_PART_WAY_AND_WHAT_IT_LEAVES}
- **Re-entering midway** — {WHICH_STAGE_RUNS_ALONE_AND_WITH_WHAT_RESULT}

> This section does not show the work in a stage.
> The Design gives the work in a stage, in its Execution Flow.
> A sequence in a stage, or data that its parts give to each other, can be a rule that a check depends on.
> Then write that rule as a sentence, as a person sees it from a position external to the stage.
> Put it with the rules of its type: a Derivation Rule, an Invariant, or an exception path above.

## 2.5 Naming and Data Structures

How the app gives names to the data that it writes or reads, and the structure of that data.

- **{DATA}** — {ITS_NAME_AND_ENCODING}

> Keep the line below only in one of these conditions:
> - A name follows a rule that the program or the person that reads it depends on, for example a separator or a date format.
> - The app reads a value from a name or from a header.

{EACH_NAMING_OR_PARSING_RULE_AND_WHAT_BREAKS_WHEN_IT_IS_BROKEN}

{DATA}'s fields:

> Keep the Part column only when two stages write one record.

| Field | Meaning | Part |
|---|---|---|
| `{FIELD}` | {WHAT_IT_HOLDS} | {THE_STAGE_THAT_WRITES_IT} |

> A code label is a contract.
> Write each code label accurately, as the source of the app writes it.
> Each program or person that reads a code label compares it accurately with the values that it knows.
> Thus, if one character of a code label is different, no program and no person knows the value.

The fields that hold code labels, with all the code labels that each field can hold:

| Field | Values |
|---|---|
| `{FIELD}` | {EVERY_VALUE_IT_MAY_HOLD} |

{THE_PRECISION_OF_EVERY_NUMBER_WRITTEN}

## 2.6 Config Schemas

> The table has no Default column.
> A default value replaces the missing value, and no message tells you that the app used it.
> If the code supplies a default value, do not add a Default column.

> Give the default value in 2.7, and give it as a defect in the section Defects.
> Do not refer to the section Defects in 2.7: the defect refers to 2.7.

The fields that the configuration file of the app must have, and the constraints between them.
The app reads its own `app.config.json` and no other configuration file.
If the file does not have a field, the app gives a message that the field is missing.
The app does not supply a value for the field.
{WHAT_THE_APP_DOES_WITH_A_FILE_THAT_BREAKS_ITS_SCHEMA}

The fields of `app.config.json`:

| Field | Meaning | Allowed values | What changing it costs |
|---|---|---|---|
| `{FIELD}` | {WHAT_IT_MEANS} | {WHAT_IT_MAY_HOLD_AND_WHICH_FIELDS_IT_DEPENDS_ON} | {WHAT_A_CHANGE_TO_IT_CHANGES} |

## 2.7 Derivation Rules

> **Optional.**
> Only when the app uses a value that it does not see directly.
>
> In an example, use values that are not from the current documents.
> A number from the current documents becomes incorrect when the documents change.

How the app gets each value that it does not see directly.

### {DERIVED_VALUE}

- {WHERE_IT_COMES_FROM_IN_ORDER_OF_PREFERENCE_AND_WHY}
- {WHAT_MUST_NEVER_STAND_IN_FOR_IT}
- {HOW_IT_IS_MARKED_WHEN_NO_SOURCE_ANSWERS}

## 2.8 Presentation Contract

This section tells the data that the app can show, and the persons who can see it.
It also tells which procedures it must be possible for the user to start.
Last, it tells if the data that the user sees agrees with the operation that the app does.

**What the app's output makes plain**

- **{WHAT_IT_MUST_MAKE_PLAIN}**
  {HOW_AND_WHAT_GOES_WRONG_IF_IT_DOES_NOT}

**The questions every presentation answers**

> Give an answer to each question.
> "There is none" is a correct answer, but you must give an answer to each question.

1. *Which data does the user see when there is no result?
   Where does the app show the number of the items that it did not use?*
   {ANSWER}
2. *Which flows can the user start?
   For the flows that the user cannot start, which is the cause?*
   {ANSWER}
3. *Did a person see that each retrieval operates correctly in the user's own environment?*
   {ANSWER}
4. *If a person can also get the material from a location that is not this app, does the app give that address?*
   {ANSWER}
5. *After the user makes the view smaller, does the number on the screen agree with the items of the next step?*
   {ANSWER}
6. *Which limit does the app put on the number of items for one step?
   How does the app reject a larger number, and can the step stop before it does all the items?*
   {ANSWER}
7. *Which step must a user do after the app rejects a request of the user?*
   {ANSWER}
8. *Which persons can get access to the app with its default configuration?
   Who knows when that access becomes larger?*
   {ANSWER}

## 2.9 HTTP API

Each route that a caller — the page, an AI agent, a script — can call over HTTP.
It also gives the stages of 2.4 that each call runs.

A caller gets access to the app only through these routes, or through the handler that a hub mounts.
A caller does not import a different module of the app, and does not read its internal files.

- `{METHOD} {ROUTE}` — runs {THE_STAGES_IT_RUNS}.
  - **Takes** — {WHAT_ITS_REQUEST_HOLDS}
  - **Answers** — {WHAT_ITS_OUTCOME_HOLDS}
  - **Refuses** — {WHAT_IT_REFUSES_AND_WITH_WHAT}
- `GET /healthz` — runs no stage.
  - **Takes** — no data
  - **Answers** — the values that the app found when it started
  - **Refuses** — no request: the answer has no secret

**Guards**

> Each list of permitted values and each limit is a guard.
> For each guard, tell the values that it accepts and the values that it rejects.
> Also tell the result for a value that is accurately at the limit.
> Also tell the answer that the guard gives when it rejects a value, and the routes that the guard controls.
> The Refuses item of each route that the guard controls names the guard.
> If the document does not tell which values a guard rejects, a subsequent change can let more values through it, and no person sees that.

- **{GUARD}** — {WHAT_IT_ALLOWS_WHAT_IT_REFUSES_WITH_WHAT_ANSWER_AND_WHICH_ROUTES}

## 2.10 Mountable Handler

How a hub serves the app: when the hub starts, it requires `app.js` and calls `createApp(options)` one time.

- `mountedAt` — the path prefix below which the app gets requests.
  The hub removes this prefix from each request before the request gets to the handler.
- `{ANY_FURTHER_OPTION}` — {WHAT_IT_DOES}

> The hub always gives `mountedAt`, thus keep its item.
> If the handler does not read `mountedAt`, also tell how the handler answers the requests below each path prefix.

It gives the `(req, res)` handler, or a promise of that handler.
That handler serves the routes of 2.9, with their guards, as the app's own server does.
If a program loads `app.js`, no part of the app starts.
{WHAT_HAPPENS_WHEN_IT_CANNOT_PREPARE}

## 2.11 Invariants

Rules that apply in each stage and each route, with no exception:

- **{A_RULE}**
  {WHAT_BREAKS_WHEN_IT_IS_BROKEN}

The goals of 1.4, and the rules that keep them:

| Goal | Carried by |
|---|---|
| {GOAL} | {THE_SECTIONS_AND_RULES_THAT_CARRY_IT} |
| Opens from the hub, runs alone | 2.10 Mountable Handler |

# 3. Design — "How is the system structured?"

This chapter gives the design that lets the app obey chapter 2.
It gives the containers and the components, and how each component does its work.
It also gives the locations of the files, and the shape that each capability has for the user.

## 3.1 Containers

The runtimes and the data files of the app, and the persons and programs that use them: the view `Containers` of `c4/workspace.dsl`.

> Embed the view as the first block of this template tells.

```mermaid
{CONTAINERS_VIEW}
```

## 3.2 Components

The components of each container that has components.
A container with no components has no view here, for example a data file.

> Write one subsection for each container with components, and give it the name of the container.
> In it, embed the Component view of the container, as the first block of this template tells.
> If a view is too large to read, divide it into some views in `c4/workspace.dsl`, and embed each of them.
> Each component of the large view must be in one of the new views.

### {CONTAINER}

The view `{COMPONENT_VIEW}`.

```mermaid
{COMPONENT_VIEW_EXPORTED}
```

## 3.3 Core Component Responsibilities

One list item for each component, with its file, the stages of 2.4 that it does, its one task and its boundary.
A change that goes across the boundary is a change to two components.
One of the components does each stage of 2.4.
If no component does a stage, no person wrote the code for that activity.

- **{COMPONENT}**, the file `{FILE}` — does {ITS_STAGES} of 2.4, and is in the view `{COMPONENT_VIEW}` of 3.2.
  Its one task: {ITS_ONE_JOB}.
  Its boundary: {WHAT_A_CHANGE_CROSSING_IT_WOULD_BREAK}.

> If a component has more than one file, write "the files", and put each file between its own backticks.
> An example is: the files `public/index.html` and `public/page.js`.

How the components interact: {WHAT_PASSES_BETWEEN_THE_COMPONENTS_AND_THROUGH_WHAT}

> Tell the data that goes between the components, and how it goes.
> It can be one of these:
> - the request that a route receives, and its answer
> - the stdin and the stdout of a child process
> - a record of 2.4 that one component writes and a different component reads.

**Node serves and spawns, and Python decides.**

> Tell which decisions the server can make, and which decisions are for the Python kernel.
> The server can select the route of a request, serve the answer, spawn each child process and send data to the kernel.
> The Python kernel makes all the decisions of the app's own logic.

{WHERE_THE_LINE_SITS_FOR_THIS_APP}
The server parses no part of the logic of the app, thus, if you replace the kernel, you change the app.

## 3.4 Execution Flow

For each component of 3.3, how it does its work at run time.
Give its steps in their sequence, with the names that the code gives them.
Also give each branch, each retry and the parallel work.
Also give each sequence that the code selects, and that the data does not cause.
The sequence of the calls of each flow that the user can start is a dynamic view of `c4/workspace.dsl`.
This section refers to the rules of chapter 2, and does not give them again.

> Write one row for each flow of question 2 of 2.8 that the user can start.
> A flow that stays on its page and calls no route has no dynamic view.
> For that flow, write `—` in its cell.

| Flow the user can start | Dynamic view |
|---|---|
| {FLOW} | `{DYNAMIC_VIEW}` |

> Write one subsection for each component.

### {COMPONENT}

1. {ITS_STEPS_IN_ORDER}

## 3.5 Directory Structure

Where the files of the app are in the file system, and the rules that put them in layers.
{HOW_THE_FILES_ARE_LAYERED_AND_WHY}

> Write one list item for each file.
> Only then can a person or an agent find the difference between a missing file and a file with a new name.
> For a file that 3.3 gives, give only its component.
> The task of that file is in 3.3.

- `{FILE}` — {WHAT_IT_IS_FOR}

**What is relocatable, and what that costs.**
{WHAT_MAY_MOVE_AND_WHAT_BREAKS_WHEN_IT_DOES}
You can copy the full directory to a different location, and run it there with no change.
This is possible because the app reads only the `app.config.json` of 2.6.
It calculates each path from its own directory.

## 3.6 Presentation Form

This section gives each "the user must be able to…" of 2.8, with the component that supplies it.
It also gives the shape that it has for a person (a control, a page or a shortcut), and how many there are.
It also gives the name that the user knows it by.

> Each row is one flow of question 2 of 2.8 that the user can start.
> If a row agrees with none of these flows, it is a capability that no person agreed to.
> Write the rule for it, or remove the row.

> A flow of question 2 that the user cannot start can have no entrance, thus it is not in the table.
> A rule that only tells which data the app must not show, or to which persons, also can have no entrance.
> Thus such a rule is also not in the table.

> Some controls only change how much the page shows, or how the page shows it, for example "expand all" or "collapse all".
> Such a control is not a capability if each check stays correct when you remove the control.
> Such a control is not in the table.
> If the app has such controls, tell this below the table.
> Then a subsequent person or agent that reads the document does not "repair" them as controls that are missing from the table.

> A name that the user sees is only in the Name the user sees column.
> The name does not tell the operation, the layout, the position or the style of the control.
> Chapter 4 gives them.
> The Component column has the names of the components of 3.3.

| Capability | Component | Form | Name the user sees |
|---|---|---|---|
| {CAPABILITY} | {COMPONENT} | {ITS_FORM_AND_HOW_MANY} | {LABEL_AS_SHOWN} |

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

> These are some of them, where they apply:
>
> - **Config-driven** — the `app.config.json` of the app controls its logic, and the code does not.
> - **AI-First** — each outcome tells the items that the app found, and where it found them.
>   Thus the agent that sends the request can do the next step, and need not read the code.
> - **No default for an input value**
> - **No prompt at run time**

> A guideline can keep a rule of chapter 2, for example the rule that each location comes from the configuration.
> That guideline refers to the rule, and tells how the code keeps it.
> It does not give the rule again.

- **`server.js` keeps its `listen` behind `require.main === module`, and `app.js` exports `createApp(options)`.**
  If not, when the hub of 2.10 loads the app, the app starts a second server adjacent to the server of the hub.
- **Every address the page emits is relative to the page: `./api/x`, never `/api/x`.**
  If not, a problem occurs when the hub serves the app below the prefix of 2.10.
  Then the page sends requests to the root of the hub, not to the app.
- **{A_GUIDELINE}**
  {WHAT_BREAKS_WITHOUT_IT}

## 4.2 Implementation Guidelines and Tools

- Node {NODE_VERSION} or a subsequent version, Python {PYTHON_VERSION} or a subsequent version.
- **Node and Python use their standard libraries only.**
  No `npm install`, no `pip install`, no CDN, and no font that the page downloads when it opens.
  The app must run on a computer that has no installed packages.
- {THE_PROGRAMMING_STYLE_SUCH_AS_TYPE_HINTS}
- {THE_ENCODING_OF_WHAT_IS_WRITTEN}

## 4.3 Safety and Robustness

> These are some of them, where they apply:
> - the result if two calls write the same record at the same time, and the part that prevents this result
> - how the app examines each input against its contract before it writes data.

- **No secret on a command line.**
  Each other process can read a list of the processes, thus a password gets to Python only on `stdin`.
- **The guards of 2.9 are enforced again inside the Python kernel.**
  If not, when one route does not do a check, the server sends requests to the network behind it.
- **Every value that reaches the page is escaped, both quote forms included.**
  If not, a value from a request or from a file runs as markup in the page.
- **{A_SAFEGUARD}**
  {WHAT_BREAKS_WITHOUT_IT}

## 4.4 Platform Traps

> **Optional.**
> Do not write this section before such a problem occurs.
>
> For each problem, give the incorrect result that showed it.
> A rule that gives its cause stays when a person writes the section again.
> If a rule does not give its cause, the first person who finds it not easy removes it.

Only the problems that gave a result that a person thought was correct, but that was incorrect:

- **{THE_TRAP}**
  {THE_CASE_IT_HAPPENED_ON_AND_WHAT_NOW_PREVENTS_IT}

## 4.5 Verification Obligations

Each rule that this document gives, how a person shows that the rule is correct, and who shows it.
Each component of 3.3 is in one row or more.
This is necessary because no person can show that a component operates correctly if no row shows it.
To show that a rule is correct, a person must see the app do the operation that the rule tells.
It is not sufficient to read the code that must do that operation.

| Claim | Rule | Proven by | Performed by |
|---|---|---|---|
| {A_CLAIM} | {ITS_SECTION} | {THE_OBSERVATION_AND_THE_DATA_IT_WAS_MADE_ON} | {WHO_SHOWS_IT} |
| {A_CLAIM_NOT_YET_PROVEN} | {ITS_SECTION} | — | *not verified*: {WHAT_HAS_BEEN_READ_SO_FAR} |

> When the table has no row that is "not verified", remove the paragraph below.

**The rows not verified** are the checks that a person or an agent must write.
{HOW_EACH_COULD_BE_MADE_MECHANICAL}

## 4.6 Defects

Each location where the app does an operation that chapter 2 tells it not to do.
Give each one with the location where a person saw it, and the problems that it causes:

- **{A_DEFECT}**
  {WHERE_IT_WAS_OBSERVED_AND_WHAT_IT_COSTS}

> If there is no defect, replace the list with one line: None known.
