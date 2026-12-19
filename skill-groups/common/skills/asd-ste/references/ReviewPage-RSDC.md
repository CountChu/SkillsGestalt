# ReviewPage - RSDC

> [[RSDC-Standard]]  `2026-11-28`  `ff9f1b920853`
> [[data-types]]  `2026-12-13`  `3745c7e1c995`
> [[RSDC-App-tmp]]  `2026-12-13`  `fc8ad4cb70ad`
> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-27`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: absolute, asd-ste, body, box, browser, browser pane, build, button, byte-order mark, darker, decode, description, desktop app, digit, divider, draft, editor, English, escape, hexadecimal, hint, HTML fragment, index, invariant, letter, loopback address, lowercase, newline, package, parent, parser, password, pixel, pointer, port, probe, Python, redirect, relative, Review Builder, review server, Review Server, save, schema, scroll, secret, static server, strict mode, tab bar, toggle button, tooltip, virtual environment, window.

- **App**: the review page of the `asd-ste` skill.
  It puts an STE draft adjacent to the file that the draft writes again, with the two TW twins.
  It is for the person who examines the draft, and it keeps the mark that the reviewer gives to each item of the review notes.
- **Started with**: `node review_server.js`, which serves each review page that Step 6 of `asd-ste` builds with `make_review.py`.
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

- **The reviewer** — the person who gives the approval of an STE draft before the draft replaces the file that it writes again.
  The reviewer examines one draft at a time, and can need more than one session for one draft.
  The reviewer must see each change adjacent to the text that it changes, in English and in 繁體中文.
  The reviewer must also know which points have a decision.
- **Callers** — each program or page that calls the app for the reviewer: the page that a person uses, an AI agent, or a script.

## 1.2 Core Vision

A reviewer reads a draft and its source as a person reads code when the person examines it.
The two texts are adjacent, and the reviewer goes directly to each position that the agent wants the reviewer to examine.
The reviewer puts a mark on each point, and the mark stays until the point changes.
The work of the reviewer then ends in a decision that the reviewer and the agent can read.
The decision tells which parts are correct, which parts must change, and which parts the agent must tell about first.

## 1.3 Current Pain Points

Before this page, the reviewer examined a draft in the chat and in two editor windows.
The points of the agent and the answers of the reviewer were only in the chat.
The page lets the reviewer compare the texts, and keeps the record of the decision on each point.
The decision to replace the source stays with the reviewer, in the chat.

- **A point names a line, and the reviewer must find it.**
  Each point of the agent refers to lines in a maximum of four files.
  The reviewer finds each line manually, in the correct file, in English or in 繁體中文.
- **Two long files on the screen do not stay aligned.**
  The reviewer can read a source and its draft together only when the reviewer scrolls the two files manually, one section at a time.
- **The chat did not keep a decision from one session to the next.**
  The record of each point (accepted, rejected or not clear to the reviewer) was only in the chat.
  Thus a second session started with no record.
  Also, the reviewer could not tell a point that the agent wrote again from a point that had a decision.
- **When the reviewer agreed with a change, the only mark looked the same as an approval.**
  A reviewer who agreed that a draft must change had no mark for it.
  The only mark was "approved", and it let the draft replace the source with no change.

## 1.4 System Goals

- **One place to compare** — the source, the draft and their two twins are on one page, and one click opens the lines of a point.
- **Each column on its own** — each file scrolls independently, and it can follow the other file one section at a time when the reviewer selects it.
- **A mark per point that lasts** — the mark of the reviewer on each point stays after a new build of the page.
  Only a point that changed does not keep its mark.
- **Unambiguous marks** — the four marks tell "correct as it is", "tell me first", "change it" and "not examined".
  The page tells which mark a change gets, and that an approval replaces the full source.
- **Every review at a glance** — one page shows each draft that a reviewer examines, and how many of its items have a mark.
- **Nothing installed, nothing exposed** — the page operates on a computer that has no installed packages, and only that computer can get access to it.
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
- **Reviewer** — the reviewer of 1.1: the person who opens a review page and puts a mark on its items.
- **Run directory** — one Checkpoint Dir of `asd-ste`: the directory that holds all the files that one run of `asd-ste` wrote.
  The review page is one of these files.
- **Workspace root** — the root of the workspace where a person or an agent starts a program of the app.
  It is the directory that the program gets as an argument.
  If the program gets no directory, it is the nearest directory, from the current directory up, that has a `config.yaml` with `skillGroups`.
  The program does not find it from the directory of its own file.
  This is because a workspace can read the skill group of the app from a different workspace, where the skill group is.
- **Review root** — the directory that contains the run directories that the app serves.
  It is `checkpoints/asd-ste` below the workspace root, if the server gets no other directory.
  If the review root is a relative path, the program reads it from the workspace root.
- **Item** — one list item of the review notes.
  Each list item below it is also an item.
  An item with items below it is only the title of these items, and it has no review status.
- **Review status** — the mark of an item: pending, approved, to be explained or rejected.
  Approved tells that the draft is correct at that point as it is.
  Rejected tells that the draft must change at that point.
  This is also correct when the reviewer agrees with the change that the item recommends, or wants different words.
  It is also correct when the reviewer wants the words of the source again.
  To be explained tells that the reviewer does not know how the agent did the item, and the agent tells it in the chat.
- **Line reference** — how the review notes name lines: line N, a range N-M or a list N,M of one of four files.
- **Tab** — one of the three views of the page: English, 中文, and the draft with its TW twin, line by line.

## 2.2 Artifact Types

Each type of data that the app uses: its definition, its purpose, and the content that it must have.
The data is of three types:

- **external inputs**, which come from a source external to the app, and stay after each call.
  A record that a previous run wrote is an external input for a run that only reads it.
- **records**, which the app writes and keeps after the call that wrote them.
- **one-run data**, which stays only for one run, and which can come from all sources.
  For the app, a run is one call.

**External inputs**

*The four files* — the inputs below, with the name **the four files** for all of them.
They are the texts that the page puts adjacent to each other.
They are at the locations that the build call names, and `asd-ste` keeps them adjacent to the source.

- **Source file** — the English Markdown file that the draft writes again.
  The app only reads it.
- **STE draft** — the draft in STE that can replace the source.
  The app only reads it.
- **Source twin** — the 繁體中文 TW twin of the source.
  The app only reads it.
- **Draft twin** — the TW twin of the draft.
  It agrees with the draft line for line.
  The one exception is the paragraph that a twin adds below a frontmatter, which refers back to its English file.

The other inputs are in the run directory:

- **Run checkpoint** — the step files of the run of the draft.
  The step file of the STE check must hold its verdict and the warnings that stay.
  The step file of the step that writes the draft, if there is one, holds the sentences that keep the words of the source.
- **Review notes** — the points that the agent tells the reviewer to examine.
  They are an HTML fragment of headings and lists, in 繁體中文, and they give each line as a line reference.

**Records**

- **Review page** — the page that one build writes into the run directory.
  It holds the four files on three tabs, and the data that the run checkpoint and the draft give about the draft.
  It also holds the review notes, with a status box on each item that has no item below it.
  It also holds the review statuses at the time of the build.
- **Review statuses** — the record, in the run directory, of the review status of each item that is not pending.
  It holds the text of the item at the time of its mark, and the time of the last save.
  If a run directory has no review statuses, a build can start from the review statuses of a previous run directory of the same source.

**One-run data**

- **The request** — the data that a caller sends in one call: the four files, the run checkpoint, the review notes and the review statuses for a build.
  For the server, it is a route, and for a save, it is the full set of marks on the page.
- **The outcome** — the answer of the app to that call.
  For a build, it is the review page and a summary of it, or the cause when the app did not write the page.
  For the server, it is a page, an index, the review statuses, the counts of a save, or the cause when it rejects the request.

## 2.3 System Context

The persons and programs that use the app, and the external systems that the app connects to: the view `SystemContext` of `c4/workspace.dsl`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["System Context View: ReviewPage"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>Reviewer</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>The person who opens a review<br />page and marks its items.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Caller</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The agent that builds a<br />review page and starts the<br />server.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>The four files</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The source file, the STE<br />draft and their two TW twins,<br />which a build sets side by<br />side.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>Run checkpoint</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The step files of the draft's<br />run, with the STE check's<br />verdict.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff
    5("<div style='font-weight: bold'>Review notes</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The points the reviewer is<br />asked to judge, as an HTML<br />fragment.</div>")
    style 5 fill:#999999,stroke:#6b6b6b,color:#ffffff
    6("<div style='font-weight: bold'>Workspace root</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The config.yaml with<br />skillGroups that marks the<br />root of the workspace.</div>")
    style 6 fill:#999999,stroke:#6b6b6b,color:#ffffff
    7("<div style='font-weight: bold'>ReviewPage</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Sets an STE draft beside the<br />file it rewrites, with the<br />two TW twins, and keeps the<br />mark a reviewer gives each<br />item of the review notes.</div>")
    style 7 fill:#1168bd,stroke:#0b4884,color:#ffffff

    2-. "<div>Runs it to build a review<br />page</div><div style='font-size: 70%'>[Command line]</div>" .->7
    7-. "<div>Reads the four files</div><div style='font-size: 70%'>[File read]</div>" .->3
    7-. "<div>Reads the STE check's verdict</div><div style='font-size: 70%'>[File read]</div>" .->4
    7-. "<div>Reads the review notes</div><div style='font-size: 70%'>[File read]</div>" .->5
    7-. "<div>Finds the workspace root</div><div style='font-size: 70%'>[File read]</div>" .->6
    1-. "<div>Opens a review page and marks<br />its items</div><div style='font-size: 70%'></div>" .->7

  end
```

## 2.4 Dataflow

How data moves between the activities of the app.
This section gives the stages, and the data that each stage reads and writes.
It also gives the writer of each piece of data, and the stages and roles that can read it.
It also gives the sequence that the data causes.
A call has these stages, in this sequence:

- **Build the page** examines each line reference against the four files.
  Then it writes the review page, with the review statuses that the build started from.
- **Show the page** gives the review page, or the index of all the review pages.
  The index shows the number of the items of each review page with each review status.
- **Read the statuses** gives the page the review statuses of the last save.
  Thus the reviewer sees the newest marks, and not the marks of the build.
  If the run directory has no review statuses, the page keeps the marks of its build.
  Then the first save of the page writes them into the run directory.
- **Save the statuses** examines the marks that a page sends against the items of that review page.
  Then it writes them as the review statuses.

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
  Data that only controls the writer (for example, the verdict of the run checkpoint, or the review page that a save examines its keys against) is not in this column.
- **Read by** — each stage or role that reads it.
  A stage that reads a record and also writes it is in the two columns: it edits the record in turn.

| Data | Type | Written by | Made from | Read by |
|---|---|---|---|---|
| the four files | external input | — | — | Build the page |
| Run checkpoint | external input | — | — | Build the page |
| Review notes | external input | — | — | Build the page |
| request | one-run data | caller | — | Build the page, Show the page, Read the statuses, Save the statuses |
| Review page | record | Build the page | the four files, Review notes, Review statuses | Show the page, Save the statuses |
| Review statuses | record | Save the statuses | request | Build the page, Show the page, Read the statuses |
| outcome | one-run data | Build the page, Show the page, Read the statuses, Save the statuses | — | caller |

The roles external to the app: the caller, which supplies the request and reads the outcome.
The caller is the agent that builds a page, or the page of the reviewer that shows, reads and saves.

### Data Read/Write Rules

This section gives the information about the data of the table that the table cannot show.
For each piece of data, it tells where the data applies, and if the writer writes the data fully.
It also tells if the data stays the same after the writer writes it, and which stage or role removes it:

- **External inputs** have no stage as their writer, and each stage that reads one only reads it.
- **The request and the outcome** stay only during the call.
  The review statuses keep the marks of the request of a save.
  The review page keeps only the paths that a request names.
  No other item keeps them, thus no item removes them.
- **Review page** — Build the page writes it fully, and each build replaces the last one.
  No stage changes it after the build, and the app does not remove it.
- **Review statuses** — Save the statuses writes them fully, and each save replaces the full set with the set that the page sent.
  The app does not remove them.
  Build the page reads them and does not write them, thus a new build keeps all the marks.

### Order Imposed by the Data

- **Build the page before Show the page, Read the statuses and Save the statuses** — these stages show the review page, or examine keys against it, and a build wrote it.
  A run directory with no review page has no page to show, and rejects a save.
- **Save the statuses before Read the statuses and the next Build the page** — the two stages give back the marks of the last save.
- No stage reads what a later stage writes.

### Exception Paths

- **Ending with nothing written** — a build writes no page in these conditions:
  - A line reference names no line of its file.
  - The build cannot read a file.
  - The run checkpoint has no result of the STE check.

  Then the review page of the last build stays the same, and the outcome names each incorrect line reference, or the file.
  If a guard rejects a save, the save writes no data, and its outcome tells the cause.
- **Stopping midway** — there is none.
  A build writes the review page in one write at its end.
  A save writes the review statuses to a temporary file, and then puts that file in the correct location.
  Thus no build and no save makes a record that is not complete.
- **Re-entering midway** — Build the page runs independently at all times, and keeps the mark of each item that did not change.
  The page that the reviewer sees at that time shows the previous build until the reviewer opens it again.

## 2.5 Naming and Data Structures

How the app gives names to the data that it writes or reads, and the structure of that data.

- **Run directory** — a directory directly below the review root.
  Its name has only letters, digits, `.`, `_` and `-`.
  `asd-ste` gives it the name `{yymmdd}.{N}`, the Run Number of its run, and its `step_0.yaml` names the source as `source_file`.
- **Review page** — `step_6-review.html` in the run directory, UTF-8 HTML.
- **Review notes** — `step_6-notes.html` in the run directory, UTF-8 HTML.
- **Review statuses** — `step_6-status.json` in the run directory, UTF-8 JSON.
- **Run checkpoint** — `step_3.yaml`, and `step_2.yaml` if there is one, in the run directory.
- **Line reference** — `{{en-o:N}}` for the source file, `{{en-d:N}}` for the STE draft, `{{tw-o:N}}` for the source twin and `{{tw-d:N}}` for the draft twin.
  `N-M` is a range and `N,M` is a list, as in `{{tw-d:7,9-10}}`.
  In the review notes, `{{` and `}}` are only for line references.
  If the text between them is not a line reference, the build stops.
- **Item key** — 12 lowercase hexadecimal characters that identify an item.

The app gives each line a number as an editor does.
A newline at the end of the file ends the last line, and does not start a new line.
A byte-order mark before the first line is not a part of that line.
The app connects an item to its saved mark only by its item key.
Thus, if a program calculates a key in a different procedure, the app finds none of the marks.

The fields of the review statuses:

| Field | Meaning |
|---|---|
| `version` | the layout of the record |
| `updated` | the local time of the last save |
| `items` | one entry for each item that is not pending, by item key |
| `items.{key}.s` | the review status of the item |
| `items.{key}.text` | the text of the item at the time of its mark, a maximum of 120 characters |

The fields that hold code labels, with all the code labels that each field can hold:

| Field | Values |
|---|---|
| `version` | `1` |
| `items.{key}.s` | `v` approved, `?` to be explained, `x` rejected |

The app writes `updated` to the second, as `yyyy-mm-dd HH:MM:SS`.

## 2.6 Config Schemas

The app reads no configuration file, thus it has no schema.
The server only reads if a `config.yaml` has `skillGroups`, to find the workspace root.
The data of a configuration file is on the command line, as a part of how a person or an agent starts each program.
This data is the workspace root, the review root, the port and the address for the server, and the paths of a build.

If the command line does not give a value, the server uses the workspace root that it finds, and the review root `checkpoints/asd-ste`.
It then also uses the port 8790 and the address 127.0.0.1.
Also, a build then uses the workspace root that it finds, and gives the page the title of the source file.

## 2.7 Derivation Rules

How the app gets each value that it does not see directly.

### Item Key

- The app calculates the key of an item from three values:
  the heading above the item, the key of its parent item, and its own text without the items below it.
  In each of the three values, each sequence of spaces becomes one space.
- If two items have the same three values, their sequence identifies them: the first one has the count 0.
- The key is the first 12 hexadecimal characters of the SHA-1 of the three values and the count, put together.
- Thus an item keeps its key and its mark while the item, its heading and its parents stay the same.
  If one of them changes, the item is a new item, and its status is pending.

### Where a Column Is

- Each column, and the line-by-line tab, shows the chapter and the section where it is.
  These are the last level-1 heading above the top edge of the column, and the last level-2 heading after it.
- A column above its first heading shows no heading.

### How Far a Review Is

- The counts on a page and on the index count the items of the review page, not the review statuses.
  If the page does not have the item of a saved mark at this time, no count includes that mark.
- The pending count is the number of the items of the page that have no other mark.
- An item with items below it has no status box, and no count includes it.

## 2.8 Presentation Contract

This section tells the data that the app can show, and the persons who can see it.
It also tells which procedures it must be possible for the user to start.
Last, it tells if the data that the user sees agrees with the operation that the app does.

**What the app's output makes plain**

- **Which column a line number points to.**
  A line number in a point has a pointer in the direction of its column.
  The pointer is before the number on the left, and after the number on the right.
  Its tooltip names the tab, the column and the file.
  If it does not have the pointer, line 9 of the source and line 9 of the draft look the same.
- **Which lines a point has shown.**
  Each line that the reviewer opens from one item gets a color, and the last line gets a darker color.
  The lines keep their color until the reviewer opens a line from a different item.
  If not, the reviewer cannot compare the lines that one point names.
- **What each mark means, and that a change takes the rejected mark.**
  The page shows the sequence of the marks, and gives the definition of each mark.
  Approved accepts the draft as it is, and does not keep the words of the source.
  The reviewer can agree with the change that an item recommends, or want different words or the words of the source.
  In each of these conditions, the item gets the rejected mark.

  The page also tells that the approval of the draft replaces the full source with the draft.
  If not, the reviewer can think that approved keeps the source words, and an approval then lets the draft replace the source with no change.
- **Whether a mark is saved.**
  A page that the app serves tells about each save, or tells the cause when the save did not occur.
  A page that a person opens as a file tells that the page saves no mark.
- **Where the headings do not match.**
  The source and the draft can have different headings, or the same headings in a different sequence.
  Then the page shows a list of these headings above the columns.
  This is necessary because the columns that follow each other then make pairs of sections only by their sequence.

**The questions every presentation answers**

1. *Which data does the user see when there is no result?
   Where does the app show the number of the items that it did not use?*
   A build that writes no page gives each incorrect line reference, and the reviewer sees the last page that a build wrote.
   An index with no review page tells that there is none.
   The index shows a review page that a build wrote before the items had marks, with no counts and a note to build it again.
   The app uses all the items, thus there is no such number.
2. *Which flows can the user start?
   For the flows that the user cannot start, which is the cause?*
   The reviewer can open a line from a point, select a different tab, and make the columns follow each other.
   The reviewer can also change the dimensions of the two areas, and put a mark on an item.
   Also, the reviewer can open the index, and a page from it.

   The reviewer cannot build a page or build it again, and cannot start or stop the server from the page.
   This is because the agent builds the page from review notes that only the agent writes, and starts the server in the same step.
3. *Did a person see that each retrieval operates correctly in the user's own environment?*
   Yes, for the build and for each route, on macOS with Node 22 and Python 3.9.
   An agent saw the clicks of the page in a browser, in the browser pane of the desktop app.
4. *If a person can also get the material from a location that is not this app, does the app give that address?*
   The four files are the files of the reviewer.
   The page names each file at the top of its column and in the tooltip of each line number.
   But it does not give a link to the files.
5. *After the user makes the view smaller, does the number on the screen agree with the items of the next step?*
   The user cannot make a view smaller.
   Each tab shows full files, and the counts always include all the items of the page.
6. *Which limit does the app put on the number of items for one step?
   How does the app reject a larger number, and can the step stop before it does all the items?*
   There is no step for many items: a click puts a mark on one item, and each save sends the full set of the page.
   The app rejects a set that is larger than 1 MiB, and no save makes a record that is not complete (2.4).
7. *Which step must a user do after the app rejects a request of the user?*
   A page that cannot save tells this, and keeps the marks only on the screen.
   Then the user must open the page again from the link of the server.
   If the app rejects a mark because the page does not have its item, the page is not current.
   Then the user must open the page again.
8. *Which persons can get access to the app with its default configuration?
   Who knows when that access becomes larger?*
   Only this computer can get access to it, because the server listens on 127.0.0.1.
   A person can give a different address when the server starts, and no part of the app tells about the larger access.

## 2.9 HTTP API

Each route that a caller — the page, an AI agent, a script — can call over HTTP.
It also gives the stages of 2.4 that each call runs.

A caller gets access to the app only through these routes, or through the handler that a hub mounts.
A caller does not import a different module of the app, and does not read its internal files.

Also, the app has two command-line entrances, which the agent runs:

- **The build** — runs Build the page.
  - **Takes** — the paths of the four files, the run checkpoint, the review notes, the review page to write and, if there is one, the review statuses.
    The build reads a relative path from the workspace root.
    It also gets the workspace root and a title, if the command gives them.
  - **Answers** — the review page, and a summary of it.
    The summary gives its path, and the counts of the sections and the lines.
    It also gives the line references that it found, and the items with each review status.
    The exit status is 0.
  - **Refuses** — a line reference that names no line, with exit status 1 and no page.
    Also, with exit status 2: a file that it cannot read, or a run checkpoint with no result of the STE check.
    It also rejects an incorrect argument, or a relative path with no workspace root, with exit status 2.
- **The server** — starts the routes below.
  With the probe argument, it only tells if a review server answers.
  - **Takes** — the workspace root, the review root, the port and the address, or none of them.
    With the probe, it gets only the port.
  - **Answers** — the process number of the server, its review root and its address.
    Then it runs until a person or an agent stops it.
    A probe gives exit status 0 when a review server answers, 1 when no program answers, and 2 when a different program answers.
  - **Refuses** — a port that a different program uses, with exit status 1.
    Also, with exit status 2: a port that is not in the range, an unknown argument, or no workspace root to serve.

The routes:

- `GET /` — runs Show the page.
  - **Takes** — no data
  - **Answers** — the index: each run directory that holds a review page, with the source that its `step_0.yaml` names, and its items.
    For each run directory, it also gives the number of the items with each review status, and the time of the last save.
    It also tells how to stop the server.
  - **Refuses** — no request
- `GET /{run directory}/` — runs Show the page.
  - **Takes** — the name of the run directory
  - **Answers** — the review page as the last build wrote it.
    For the same address without its last `/`, it gives a redirect to the address with the `/`.
  - **Refuses** — with 404, a name that does not obey the rule for the name of a run directory, or a name with no review page.
    With 405, a different method.
- `GET /{run directory}/status` — runs Read the statuses.
  - **Takes** — the name of the run directory
  - **Answers** — the review statuses.
    If there is no record at this time, or the server cannot read it, it gives no statuses and no time of a save.
  - **Refuses** — the same requests as `GET /{run directory}/`
- `PUT /{run directory}/status` — runs Save the statuses.
  - **Takes** — a JSON body with `items`: the full set of the marks of the page that are not pending
  - **Answers** — the number of the saved marks, the time of the save, and the counts of 2.7
  - **Refuses** — by the guards below:
    - with 400, a body that is not JSON or that holds no items
    - with 400 and no saved data, a key that is not on the review page, or a status that is not a review status
    - a body that is larger than 1 MiB, by a close of the connection
    - with 404, a review page that the server cannot read
    - with 500, a record that the server cannot write
    - with 405, a different method.
- `GET /healthz` — runs no stage.
  - **Takes** — no data
  - **Answers** — the values that the app found when it started
  - **Refuses** — no request: the answer has no secret

**Guards**

- **Loopback address** — the server listens on 127.0.0.1, if a person or an agent does not start it with a different address.
  This guard controls all the routes.
- **Run directory name** — a name that has only letters, digits, `.`, `_` and `-`, with a maximum of one part after it.
  The server gives 404 for all other names, and also for a name that goes out of the review root.
  It gives 400 for a path that it cannot decode.
- **Keys on the page** — a save can name only the item keys that the review page holds.
  If one key is different, the server rejects the full save with 400.
  Thus, after a new build, a save cannot put back the mark of an item that changed.
- **Review statuses** — the status of a save must be `v`, `?` or `x`.
  If a status is different, the server rejects the full save with 400.
- **Body size** — the body of a save can be a maximum of 1 MiB.
  If the body is larger, the server stops it, and closes the connection with no answer.
- **Methods** — a page accepts only GET and HEAD, and the review statuses accept only GET and PUT.
  For all other methods, the server gives 405.
- **Line references** — a build rejects each line reference that names no line of its file.
  It also rejects each text between `{{` and `}}` that is not a line reference.
  Then it writes no page.

## 2.10 Mountable Handler

How a hub serves the app: when the hub starts, it requires `app.js` and calls `createApp(options)` one time.

- `mountedAt` — the path prefix below which the app gets requests.
  The hub removes this prefix from each request before the request gets to the handler.
- `root` — the review root, as the server of the app gets it.

It gives the `(req, res)` handler, or a promise of that handler.
That handler serves the routes of 2.9, with their guards, as the app's own server does.
If a program loads `app.js`, no part of the app starts.
If the handler cannot read the review root, it continues to answer, with an index that shows no review page.

## 2.11 Invariants

Rules that apply in each stage and each route, with no exception:

- **No stage changes an external input.**
  The app only reads the four files, the run checkpoint and the review notes.
  If a page can edit them, the reviewer examines a draft that no person wrote.
- **Each record has one writer.**
  Only Build the page writes the review page, and only Save the statuses writes the review statuses.
  If a record has two writers, a new build can remove marks, or a save can change the page that the reviewer sees.
- **A mark stays only with its own item.**
  An item that changed is pending again.
  If not, a point with new words keeps the decision of the reviewer on the previous words.
- **No page has a link that goes to no line.**
  A build writes the page only when each line reference names a line.
  A page with links that go to no line looks complete, but it is not.
- **The app gets no data from the network.**
  The page and the server need no data from a different computer.
  The page must operate when the computer has no network connection.
- **The page is in 繁體中文.**
  Each label, hint and message on a page and on the index is in 繁體中文, which the reviewer reads.
  Only the file names and the text of the English file are in English.

The goals of 1.4, and the rules that keep them:

| Goal | Carried by |
|---|---|
| One place to compare | 2.2 Review page; 2.8, which column a line number points to |
| Each column on its own | 2.7 Where a Column Is; 2.8, where the headings do not match |
| A mark per point that lasts | 2.7 Item Key; the invariant that a mark stays only with its own item |
| Unambiguous marks | 2.1 Review status; 2.8, what each mark means |
| Every review at a glance | 2.9 `GET /`; 2.7 How Far a Review Is |
| Nothing installed, nothing exposed | 2.9 Loopback address; the invariant that the app gets no data from the network |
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

  subgraph diagram ["Container View: ReviewPage"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>Reviewer</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>The person who opens a review<br />page and marks its items.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Caller</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The agent that builds a<br />review page and starts the<br />server.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>The four files</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The source file, the STE<br />draft and their two TW twins,<br />which a build sets side by<br />side.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>Run checkpoint</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The step files of the draft's<br />run, with the STE check's<br />verdict.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff
    5("<div style='font-weight: bold'>Review notes</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The points the reviewer is<br />asked to judge, as an HTML<br />fragment.</div>")
    style 5 fill:#999999,stroke:#6b6b6b,color:#ffffff
    6("<div style='font-weight: bold'>Workspace root</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The config.yaml with<br />skillGroups that marks the<br />root of the workspace.</div>")
    style 6 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 7 ["ReviewPage"]
      style 7 fill:#ffffff,stroke:#0b4884,color:#0b4884

      10("<div style='font-weight: bold'>Node server</div><div style='font-size: 70%; margin-top: 0px'>[Container: Node.js]</div><div style='font-size: 80%; margin-top:10px'>The server that lists the<br />review pages, serves them and<br />keeps their statuses.</div>")
      style 10 fill:#438dd5,stroke:#2e6295,color:#ffffff
      12("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML and JavaScript in a browser]</div><div style='font-size: 80%; margin-top:10px'>A review page in the browser,<br />with the script that marks<br />its items.</div>")
      style 12 fill:#438dd5,stroke:#2e6295,color:#ffffff
      13[("<div style='font-weight: bold'>Review page</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML file]</div><div style='font-size: 80%; margin-top:10px'>The page one build writes<br />into the run directory.</div>")]
      style 13 fill:#438dd5,stroke:#2e6295,color:#ffffff
      14[("<div style='font-weight: bold'>Review statuses</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The mark of each item that is<br />not pending, with the time of<br />the last save.</div>")]
      style 14 fill:#438dd5,stroke:#2e6295,color:#ffffff
      8("<div style='font-weight: bold'>Python scripts</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python]</div><div style='font-size: 80%; margin-top:10px'>The script that builds the<br />review page.</div>")
      style 8 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    2-. "<div>Runs it to build a review<br />page</div><div style='font-size: 70%'>[Command line]</div>" .->8
    2-. "<div>Starts it, or asks whether it<br />is up</div><div style='font-size: 70%'>[Command line]</div>" .->10
    8-. "<div>Reads the four files</div><div style='font-size: 70%'>[File read]</div>" .->3
    8-. "<div>Reads the STE check's verdict</div><div style='font-size: 70%'>[File read]</div>" .->4
    8-. "<div>Reads the review notes</div><div style='font-size: 70%'>[File read]</div>" .->5
    8-. "<div>Finds the workspace root</div><div style='font-size: 70%'>[File read]</div>" .->6
    8-. "<div>Reads the marks saved last</div><div style='font-size: 70%'>[File read]</div>" .->14
    8-. "<div>Writes the review page</div><div style='font-size: 70%'>[File write]</div>" .->13
    1-. "<div>Opens a review page and marks<br />its items</div><div style='font-size: 70%'></div>" .->12
    12-. "<div>Asks for the index, a page<br />and its statuses, and sends<br />the marks</div><div style='font-size: 70%'>[HTTP]</div>" .->10
    10-. "<div>Reads the page to serve and<br />its item keys</div><div style='font-size: 70%'>[File read]</div>" .->13
    10-. "<div>Reads and writes the review<br />statuses</div><div style='font-size: 70%'>[File read and write]</div>" .->14
    10-. "<div>Finds the review root</div><div style='font-size: 70%'>[File read]</div>" .->6

  end
```

## 3.2 Components

The components of each container that has components.
A container with no components has no view here, for example a data file.

### Python scripts

The view `Components-python`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: ReviewPage - Python scripts"]
    style diagram fill:#ffffff,stroke:#ffffff

    2("<div style='font-weight: bold'>Caller</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The agent that builds a<br />review page and starts the<br />server.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>The four files</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The source file, the STE<br />draft and their two TW twins,<br />which a build sets side by<br />side.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>Run checkpoint</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The step files of the draft's<br />run, with the STE check's<br />verdict.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff
    5("<div style='font-weight: bold'>Review notes</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The points the reviewer is<br />asked to judge, as an HTML<br />fragment.</div>")
    style 5 fill:#999999,stroke:#6b6b6b,color:#ffffff
    6("<div style='font-weight: bold'>Workspace root</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The config.yaml with<br />skillGroups that marks the<br />root of the workspace.</div>")
    style 6 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 7 ["ReviewPage"]
      style 7 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 8 ["Python scripts"]
        style 8 fill:#ffffff,stroke:#2e6295,color:#2e6295

        9("<div style='font-weight: bold'>Review Builder</div><div style='font-size: 70%; margin-top: 0px'>[Component: Python]</div><div style='font-size: 80%; margin-top:10px'>Builds one self-contained<br />review page from the four<br />files, the checkpoint, the<br />notes and the saved statuses.</div>")
        style 9 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      13[("<div style='font-weight: bold'>Review page</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML file]</div><div style='font-size: 80%; margin-top:10px'>The page one build writes<br />into the run directory.</div>")]
      style 13 fill:#438dd5,stroke:#2e6295,color:#ffffff
      14[("<div style='font-weight: bold'>Review statuses</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The mark of each item that is<br />not pending, with the time of<br />the last save.</div>")]
      style 14 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    2-. "<div>Runs it to build a review<br />page</div><div style='font-size: 70%'>[Command line]</div>" .->9
    9-. "<div>Reads the four files</div><div style='font-size: 70%'>[File read]</div>" .->3
    9-. "<div>Reads the STE check's verdict</div><div style='font-size: 70%'>[File read]</div>" .->4
    9-. "<div>Reads the review notes</div><div style='font-size: 70%'>[File read]</div>" .->5
    9-. "<div>Finds the workspace root</div><div style='font-size: 70%'>[File read]</div>" .->6
    9-. "<div>Reads the marks saved last</div><div style='font-size: 70%'>[File read]</div>" .->14
    9-. "<div>Writes the review page</div><div style='font-size: 70%'>[File write]</div>" .->13

  end
```

### Node server

The view `Components-node`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: ReviewPage - Node server"]
    style diagram fill:#ffffff,stroke:#ffffff

    2("<div style='font-weight: bold'>Caller</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The agent that builds a<br />review page and starts the<br />server.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    6("<div style='font-weight: bold'>Workspace root</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The config.yaml with<br />skillGroups that marks the<br />root of the workspace.</div>")
    style 6 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 7 ["ReviewPage"]
      style 7 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 10 ["Node server"]
        style 10 fill:#ffffff,stroke:#2e6295,color:#2e6295

        11("<div style='font-weight: bold'>Review Server</div><div style='font-size: 70%; margin-top: 0px'>[Component: JavaScript]</div><div style='font-size: 80%; margin-top:10px'>Serves the review pages of<br />one review root, lists them,<br />and keeps each page's review<br />statuses.</div>")
        style 11 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

      12("<div style='font-weight: bold'>Pages</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML and JavaScript in a browser]</div><div style='font-size: 80%; margin-top:10px'>A review page in the browser,<br />with the script that marks<br />its items.</div>")
      style 12 fill:#438dd5,stroke:#2e6295,color:#ffffff
      13[("<div style='font-weight: bold'>Review page</div><div style='font-size: 70%; margin-top: 0px'>[Container: HTML file]</div><div style='font-size: 80%; margin-top:10px'>The page one build writes<br />into the run directory.</div>")]
      style 13 fill:#438dd5,stroke:#2e6295,color:#ffffff
      14[("<div style='font-weight: bold'>Review statuses</div><div style='font-size: 70%; margin-top: 0px'>[Container: JSON file]</div><div style='font-size: 80%; margin-top:10px'>The mark of each item that is<br />not pending, with the time of<br />the last save.</div>")]
      style 14 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    2-. "<div>Starts it, or asks whether it<br />is up</div><div style='font-size: 70%'>[Command line]</div>" .->11
    12-. "<div>Asks for the index, a page<br />and its statuses, and sends<br />the marks</div><div style='font-size: 70%'>[HTTP]</div>" .->11
    11-. "<div>Reads the page to serve and<br />its item keys</div><div style='font-size: 70%'>[File read]</div>" .->13
    11-. "<div>Reads and writes the review<br />statuses</div><div style='font-size: 70%'>[File read and write]</div>" .->14
    11-. "<div>Finds the review root</div><div style='font-size: 70%'>[File read]</div>" .->6

  end
```

## 3.3 Core Component Responsibilities

One list item for each component, with its file, the stages of 2.4 that it does, its one task and its boundary.
A change that goes across the boundary is a change to two components.
One of the components does each stage of 2.4.
If no component does a stage, no person wrote the code for that activity.

- **Review Builder**, the file `make_review.py` — does Build the page of 2.4, and is in the view `Components-python` of 3.2.
  Its one task: it makes one review page, which contains all its parts.
  It makes the page from the four files, the run checkpoint, the review notes and the review statuses.
  Its boundary: it writes the page and does not serve it.
  If a change makes it read the server, or makes the page read the four files, the page gets two writers.
  - It also writes the Page Script into each review page.
    The Page Script operates the page (the tabs, the columns, the line links and the marks), reads the statuses, and sends the marks of the reviewer to the server that served the page.
    The Page Script selects the next mark and sends the full set.
    The server, and not the Page Script, examines if a mark is correct.
- **Review Server**, the file `review_server.js` — does Show the page, Read the statuses and Save the statuses of 2.4.
  It is in the view `Components-node` of 3.2.
  Its one task: it serves the review pages of one review root, shows a list of them, and keeps the review statuses of each page.
  Its boundary: it does not build a page and does not change a page.
  If a change makes it write a page again, it becomes a second writer of the review page.

How the components interact: the Review Builder and the Review Server do not call each other.
Two items go between them.
The first is the review page: the Review Builder writes it, and the server serves it and reads the item keys from it.
The second is the review statuses: the server writes them, and the Review Builder reads them at the next build.
The Page Script gets access to the server only through the routes of 2.9, by addresses relative to the page.
The one exception is `/healthz`.

**Python builds, and Node serves and keeps the marks.**

The Review Builder makes all the decisions about a page: its layout, its item keys, and which line references are correct.
The Review Server only selects the marks to keep.
It reads the item keys from the page, and examines each mark against them and against the four review statuses.
The two components do not start each other: the agent runs the build, and starts the server one time for all the review pages.

## 3.4 Execution Flow

For each component of 3.3, how it does its work at run time.
Give its steps in their sequence, with the names that the code gives them.
Also give each branch, each retry and the parallel work.
Also give each sequence that the code selects, and that the data does not cause.
The sequence of the calls of each flow that the user can start is a dynamic view of `c4/workspace.dsl`.
This section refers to the rules of chapter 2, and does not give them again.

| Flow the user can start | Dynamic view |
|---|---|
| Open a line that a point names | — |
| Select one of the three views | — |
| Make the two columns follow each other | — |
| Change the dimensions of the notes and the files | — |
| Put a mark on an item | `Dynamic-reviewServer-status` |
| See all the review pages and open one | `Dynamic-reviewServer-index` |

### Review Builder

1. `main` reads each relative path from the workspace root that `workspace_root` finds.
   It makes sure that each of the four files is a file, and reads them with `read_lines`.
2. It loads the run checkpoint with PyYAML: `step_3.yaml` and `step_2.yaml` in the run directory that `--checkpoint` names.
   It stops when there is no `step_3.yaml` (2.9).
3. It makes the English tab and the 中文 tab with `pane`.
   `pane` divides each file at its level-1 headings with `sections`, and shows each line with `render`, with each fenced block folded.
   It makes the line-by-line tab with `line_pane`, which does not put in pairs the lines of the twin that refer to its English file.
   `pairing_block` finds these lines.
4. It makes a list of the data that the run checkpoint and the draft give, with `facts`.
5. `check_refs` examines each line reference in that list and in the review notes against the lines that the tabs show.
   If one line reference is incorrect, the build stops with exit status 1, before it writes a file.
6. `item_keys` calculates the key of each item (2.7), with the parser `_Items`.
   If the parser does not see all the list items, no item gets a status box, and the build gives a warning.
7. `read_statuses` gets the marks of `--status` for the keys of this page.
8. `add_status_boxes` puts a status box on each item that has no item below it, and `link_refs` makes each line reference into a link.
   The build then puts the page together with its style and the Page Script, and writes it in one write.

**The Page Script it writes**, when the page is open in a browser:

1. `show` changes the tab.
   While the follow control is on, `follow` scrolls the other column to the same position in the same section.
2. When the reviewer clicks a line link, `mark` marks the line, opens a folded block that holds the line, and scrolls to it.
   A link in a different item removes the marks of the last item.
3. When the reviewer pulls the divider, or uses the arrow keys on it, the two areas change their dimensions.
   `where` writes the chapter of each column.
4. The status part shows the marks of the build.
   Then `load` gets the review statuses from the server.
   It uses them, and not the marks of the build, only when they have the time of a save.
   A person can open the page as a file, or the server can stop its answers.
   Then the page keeps the marks of the build, and tells that it saves no mark.
5. A click on a status box changes it to the next mark, and `save` sends the full set when the server served the page.

### Review Server

1. `main` reads the arguments with `parseArgs`.
   `parseArgs` reads the review root from the workspace root that `workspaceRoot` finds with `isWorkspaceConfig`.
   With the probe, `probe` sends a request to `/healthz` and stops.
2. If not, the server listens.
   If a different program uses the port, the server stops with exit status 1.
3. `handler` decodes the path.
   It answers `/` with `indexPage`, which names the source of each run directory with `sourceOf`, and it answers `/healthz` directly.
   Before all other work, it examines the name of the run directory and its review page.
4. `saveStatus` does a save.
   `readBody` reads a maximum of 1 MiB, and `pageKeys` reads the item keys from the review page.
   Then `saveStatus` examines each mark, writes the record to a temporary file, and gives the file the correct name.

## 3.5 Directory Structure

Where the files of the app are in the file system, and the rules that put them in layers.
The two programs of the app are in the `asd-ste` skill.
The files that they write are in each run directory below the review root, and git does not record them.

- `skill-groups/common/skills/asd-ste/scripts/make_review.py` — the Review Builder.
- `skill-groups/common/skills/asd-ste/scripts/review_server.js` — the Review Server.
- `checkpoints/asd-ste/{run directory}/step_6-review.html` — the review page.
- `checkpoints/asd-ste/{run directory}/step_6-status.json` — the review statuses.
- `checkpoints/asd-ste/{run directory}/step_6-notes.html`, `step_2.yaml` and `step_3.yaml` — the review notes and the run checkpoint, which `asd-ste` writes.
- `checkpoints/asd-ste/{run directory}/step_0.yaml` — the source of the run, which the index names.

**What is relocatable, and what that costs.**
A person can move the two programs together or independently, because one program does not name the path of the other.
Also, the build gets each path that it reads and writes as an argument, and reads a relative path from the workspace root.
The server reads the review root from the workspace root, and not from the directory of its own file.
Thus the file of the server can be in a skill group that a different workspace reads from its location.
If a person starts the server in a directory that is not in a workspace, the server finds no workspace root, and stops.

## 3.6 Presentation Form

This section gives each "the user must be able to…" of 2.8, with the component that supplies it.
It also gives the shape that it has for a person (a control, a page or a shortcut), and how many there are.
It also gives the name that the user knows it by.

| Capability | Component | Form | Name the user sees |
|---|---|---|---|
| Open a line that a point names | Review Builder | one link for each line, range or list item in a point | `◄ 9`, `10 ►` |
| Select one of the three views | Review Builder | three buttons in the tab bar | **English**, **中文**, **草稿英中逐行** |
| Make the two columns follow each other | Review Builder | one toggle button at the right of the tab bar, off at the start, and not available on the line-by-line tab | **同步捲動** |
| Change the dimensions of the notes and the files | Review Builder | one divider, which the reviewer pulls or moves with the arrow keys | — |
| Put a mark on an item | Review Builder | one box at the start of each item that has no item below it, which changes to the next mark at each click | `[ ]`, `[v]`, `[?]`, `[x]` |
| See all the review pages and open one | Review Server | one page, with one row and one link for each review page | **asd-ste 審核** |

Some rules of 2.8 only tell which data the app can show.
These rules are about:

- the pointer and the tooltip of a line number
- the marks of the lines of a point
- the definition of each mark
- the save of a mark
- the headings that do not agree.

They give no capability, thus they have no row here.

Also, the counts of the marks and the hints above the notes have no row.
They tell the reviewer about the data on the page, and if you remove them, the reviewer keeps all the capabilities.
The reviewer opens a folded block with a click on its summary, as in all browsers.
It only shows more data, and it is not a capability.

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
- **One page contains all its parts.**
  The review page contains its style, its script and the marks of its build.
  Thus it also operates when a person opens it as a file, with no server and no network (2.11).
- **One program calculates the item key.**
  Only the Review Builder calculates keys, and the server reads them from the page and does not calculate them again.
  If two programs calculate the keys, the two results can become different, and the app finds none of the marks (2.5).
- **No prompt at run time.**
  The two programs get all their data as arguments, and they show the operations that they did.
  The agent that runs them reads the output.

## 4.2 Implementation Guidelines and Tools

- Node 22 or a subsequent version, Python 3.9 or a subsequent version.
- **Node and Python use their standard libraries only.**
  No `npm install`, no `pip install`, no CDN, and no font that the page downloads when it opens.
  The app must run on a computer that has no installed packages.
- The Review Builder also needs PyYAML to read the run checkpoint, and the virtual environment of the workspace has it.
- The Review Builder uses type hints, and the Review Server is JavaScript in strict mode, with no library.
- All the files that the app writes are UTF-8, with LF line ends.

## 4.3 Safety and Robustness

- **No secret on a command line.**
  Each other process can read a list of the processes, thus a password gets to Python only on `stdin`.
- **Every value that reaches the page is escaped, both quote forms included.**
  If not, a value from a request or from a file runs as markup in the page.
  The Review Builder escapes each line of the four files and each title.
  The review notes are the HTML of the agent, and the Review Builder uses them with no change.
- **The server examines the full save before it writes data.**
  If one key or one status is incorrect, the server rejects the save.
  Thus a record does not have a part from before the save and a part from after it.
- **The server writes the review statuses to a temporary file, and then gives that file its correct name.**
  If the server stops during a write, the last record stays complete.

## 4.4 Platform Traps

Only the problems that gave a result that a person thought was correct, but that was incorrect:

- **A local page cannot keep data in the browser pane of the desktop app.**
  The browser pane loads a local HTML file as a `data:` address, where the browser keeps no data.
  Thus, each time that a page loaded, the marks that it kept in the browser were not there.
  As a result, a server keeps the marks and writes them to a file.
- **A server that found its workspace above its own file served the runs of a different workspace.**
  On 2026-11-09, a person started a server from the InvestForge root, which reads this skill group from SkillsGestalt.
  That server gave the `checkpoints/asd-ste` of SkillsGestalt as its review root.
  Thus the server finds the workspace root from the current directory (2.1).

## 4.5 Verification Obligations

Each rule that this document gives, how a person shows that the rule is correct, and who shows it.
Each component of 3.3 is in one row or more.
This is necessary because no person can show that a component operates correctly if no row shows it.
To show that a rule is correct, a person must see the app do the operation that the rule tells.
It is not sufficient to read the code that must do that operation.

| Claim | Rule | Proven by | Performed by |
|---|---|---|---|
| The Review Builder writes the page and its summary when each line reference names a line | 2.9 the build | four test files of 15 lines and three items: exit 0, 3 sections in each file, 4 line references, 3 items pending | agent, 2026-11-01 |
| The Review Builder writes no page when a line reference names no line | 2.11; 2.9 Line references | `{{en-d:99}}` in a draft of 15 lines: exit 1, a `[FAIL]` line, and no page | agent, 2026-11-01 |
| The Review Builder rejects a missing file, and a run checkpoint with no result of the STE check | 2.9 the build | a missing draft, and a run checkpoint with no `step_3`: exit 2 for each | agent, 2026-11-01 |
| The Review Builder reads the run checkpoint from the step files of a run directory | 2.5 Run checkpoint | a run directory with `step_3.yaml` and with no `step_2.yaml`: exit 0, and the page is written | agent, 2026-11-06 |
| The Review Builder reads a relative path from the workspace root | 2.9 the build; 2.1 Workspace root | a build from a directory below a test workspace, with each path relative to its root: exit 0, the page in the run directory, and no file in the directory of the build. In a directory that is not in a workspace: exit 2. With all paths absolute: exit 0 | agent, 2026-11-09 |
| A new build keeps the marks of the items that did not change, and only those marks | 2.7 Item Key; 2.11 | `--status` with one known key and one unknown key: one approved, two pending. One item with new words: only its key changed | agent, 2026-11-01 |
| Line numbers have their pointers | 2.8 | the test page: `◄ 3` for the source, `3 ►` and `7 ►` for the drafts | agent, 2026-11-01 |
| The Review Server shows each review page with its counts, and marks one that a build wrote before the marks | 2.9 `GET /`; 2.7 How Far a Review Is | a review root with two run directories, and one page with no status box: the counts, and the note to build it again | agent, 2026-11-01 |
| The Review Server finds its review root below the workspace root, and names the source of each run directory on the index | 2.1 Workspace root; 3.5; 2.9 `GET /` | servers started below a test workspace, adjacent to a `config.yaml` with no `skillGroups`, and from the InvestForge root: `/healthz` gives `checkpoints/asd-ste` below the root of that workspace. A server started in a directory that is not in a workspace stops with exit 2. `/` shows the two runs with their `source_file` | agent, 2026-11-09 |
| The Review Server serves a page, gives a redirect for the address without its last `/`, and rejects the other requests | 2.9 Guards | 200; 301; POST 405; DELETE 405; a directory with no page 404; a different part 404; `..%2f..%2fetc` 404; a path that the server cannot decode 400 | agent, 2026-11-01 |
| The Review Server saves correct marks fully, and rejects incorrect marks with no saved data | 2.9 `PUT`; 4.3 | one `?` saved and read back. An unknown key, a status `y`, a body that is not JSON, and a body with no items: 400 for each | agent, 2026-11-01 |
| The Review Server closes the connection on a body that is larger than 1 MiB | 2.9 Body size | a body of 1.1 MB: the connection closes, and there is no answer | agent, 2026-11-01 |
| The probe, and a port that a different program uses | 2.9 the server | no program: exit 1. A review server: exit 0. A different program: exit 2. A second server on the same port: exit 1. Port 70000: exit 2 | agent, 2026-11-01 |
| The Page Script changes the tab, makes the columns follow each other, marks the lines of a point, and shows the chapter of each column | 2.7 Where a Column Is; 2.8 | a test page and the page of RSDC-Standard in the browser, at 1280×800 and at a width of 700 pixels | agent, 2026-10-13 ([[Task 40]] items 1, 5, 7) |
| The Page Script changes a mark through the four marks in their sequence, saves each click, and keeps the marks after the page opens again | 2.1 Review status; 2.4 Save the statuses | the test page in the browser, which the Review Server serves: `[v]`, `[?]`, `[x]`, `[ ]`, each in the record | agent, 2026-10-13 ([[Task 40]] items 3, 8) |
| A page that a build made from the statuses of a previous run keeps them while its run directory has no statuses, and its first save writes them there | 2.4 Read the statuses | a page that a build made with the `--status` of a previous run directory, which the server serves for a run directory with no record, in the browser pane: the page shows the previous `[v]`, and one click saved the two marks into its own record | agent, 2026-11-06 |
| A page that a person opens as a file shows the marks of its build, and tells that it saves no mark | 2.8 | the test page opened as a file, and the test page from a static server that has no status route | agent, 2026-10-18 ([[Task 40]] item 9) |
| The page tells that the reviewer gives the rejected mark when the reviewer agrees with a change | 2.8 | the page of a test rule file from the Review Server, and from a static server | agent, 2026-10-18 ([[Task 40]] item 9) |
| A hub can mount the app | 2.10 | — | *not verified*: there is no `app.js` |

**The rows not verified** are the checks that a person or an agent must write.
The row of the hub becomes a test when there is an `app.js`.
The test requires `app.js`, and calls `createApp` with a prefix and a test review root.
Then it sends a request to each route of 2.9 below the prefix.
A person saw the rows with a date before 2026-11-01 in a browser.
A script that operates a browser can do these checks again.

## 4.6 Defects

Each location where the app does an operation that chapter 2 tells it not to do.
Give each one with the location where a person saw it, and the problems that it causes:

- **No handler a hub can mount.**
  There is no `app.js`, and `review_server.js` calls `listen` when a program loads it.
  Thus a hub cannot serve the review pages (2.10), and the app does not obey the goal "Opens from the hub, runs alone".
- **Two addresses are absolute.**
  The Page Script sends a request to `/healthz`, and the index gives the link of each page as `/{run directory}/`.
  When a hub serves the app below its prefix, the two addresses go to the root of the hub, and not to the app (4.1).
- **A second open copy of a page erases the first one's marks.**
  Each save replaces the full set with the set of one page.
  An agent saw this on 2026-11-01: a save of one mark, and then a save of a different mark, kept only the second mark.
  A reviewer can put marks in two tabs, or in a page that opened before a different save.
  Then a save removes some marks, and no sign shows it.
- **A body over 1 MiB gets no answer.**
  The server closes the connection, and does not answer 400, as an agent saw on 2026-11-01.
  Then the page tells only that the server did not answer.
- **A probe does not tell which workspace a review server serves.**
  One server on the port serves the review root of the workspace where it started (2.1).
  A probe gives exit 0 for each review server (2.9).
  On 2026-11-09, a probe from SkillsGestalt gave exit 0 for a server that started from the InvestForge root.
  A link to that server goes to the runs of the other workspace.
  The probe shows the review root that the server got, and this shows the problem.
- **A person can give a different address to listen on, and no part of the app tells about it.**
  The server accepts each address that it gets, but the description of the server tells that it uses the loopback address only.
  If it starts on a different address, it serves each review page to the network with no warning (2.8, question 8).
