# {SYSTEM} - RSDC

> Version: 261121
> [[RSDC-Standard]]  `2026-11-28`  `ff9f1b920853`
> [[data-types]]  `2026-12-13`  `3745c7e1c995`
> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-26`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: header note, model, subsection, technical word.

> **This is the template, not a document.**
> Fill each `{PLACEHOLDER}` from the system's own programs and from the data of their runs.
> If a filled document has a placeholder, it has a part that no person and no agent wrote.

> Some blocks show one stage, one type of data, one program or one module.
> Write one such block for each item of that type that the system has.
> If the system has no content for an **Optional** section, do not write that section.
> Then give the next numbers to the subsequent sections.

> `RSDC-Skill-System-tmp-tw.md` is the twin of this file, line for line.
> For each sentence that an RSDC gets from this file, the twin gives the text that the RSDC twin uses.
> The shape comes only from this file.

> A filled document gives a link to this file in its header quote, directly below `> [[data-types]]` and above the two STE links: `> [[RSDC-Skill-System-tmp]]`.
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

- **System**: {SYSTEM} — {THE_SYSTEM_IN_PLAIN_WORDS}
- **Run as**: `python <program> <arguments>`
- **Authority**: if the code of the system does not agree with this document, change the code.

# 1. Requirements — "What problem does this solve?"

This chapter gives the goals of {THE_SYSTEM} and the problems of the user that {THE_SYSTEM} is a solution to.
It does not give the design of {THE_SYSTEM}.
Thus it names no technology, no architecture, no file and no program.
Also, it gives no value that a run measures.

The chapter can name the procedure that {THE_SYSTEM} replaces, also when that procedure is a program.
It can also name the problems that that procedure causes for the user.
These are problems of the user, thus they are in this chapter.

## 1.1 Target Users

- **{THE_USER}** — {WHO_ACTS_ON_THE_RESULTS_HOW_OFTEN_AND_WHAT_THEY_NEED}
- **Callers** — each agent or person that runs {THE_SYSTEM} for {THE_USER}: an AI agent that follows a procedure, or a person.
  A caller makes a text that {THE_USER} reads from the items that {THE_SYSTEM} finds.

## 1.2 Core Vision

{WHAT_THE_SYSTEM_ACHIEVES_AND_WHY_IT_MATTERS}

## 1.3 Current Pain Points

{HOW_IT_IS_DONE_TODAY_AND_WHAT_THE_SYSTEM_TAKES_OVER_FROM_IT} {WHAT_OF_IT_IS_DELIBERATELY_NOT_CARRIED_OVER}

> Write each item below as a problem that the user has.
> Do not write it as a missing function, because a missing function gives the solution before the problem.

- **{AN_OBSTACLE_IN_THE_CURRENT_PROCESS}**
  {THE_INEFFICIENCY_OR_MUDDLED_LOGIC_IT_CAUSES}

## 1.4 System Goals

> Give each goal a short name that is different from the names of the other goals.
> The table of the goals refers to each goal by its name.

- **{GOAL}** — {A_PROPERTY_THE_SYSTEM_MUST_HAVE_THAT_SOMEONE_ELSE_COULD_CHECK}
- **No tokens** — {THE_SYSTEM} makes its decisions only by rules that do not change, and no part of it reads prose or gets information from prose.
  Thus the same inputs always give the same result, and a run uses no tokens.

# 2. Specification — "What are the system rules?"

This chapter gives the data of {THE_SYSTEM}, and how data moves between its stages.
It also gives the names and the structure of its records, and how it gets each value that it needs.
It also gives the information that its output must make clear.
The person or the agent that reads the document examines {THE_SYSTEM} against this chapter.
Thus, if a sentence of this chapter is incorrect, a person who runs {THE_SYSTEM} can find the error.
The chapter names the programs that a caller runs, and the modules that procedures external to the system also load.

It also names the constants that hold copies of rules, because the names of these items are contracts.
It names no other part of the design.

## 2.1 Terminology

Each noun that the subsequent sections use, if no subsequent section gives its definition.
This section gives the definition of each of these nouns one time.

> Give the definition of each noun one time.
> If a different section gives the definition of a term again, the term has a second definition, and the two definitions become different.
>
> Name no data in a definition.
> The section Artifact Types, after this section, gives the definitions of the data.

> Keep the terms {THE_SOURCE_DOCUMENTS} and Keeper only when the programs copy some rules as constants or functions.
> Those rules are in a text for persons, for example a plan.

- **Caller** — a caller of 1.1, in the role that this chapter gives it.
  It is each agent or person that runs the programs.
- **Run directory** — the directory that the caller gives for a run.
  Each item that the run writes goes into this directory.
- **{THE_SOURCE_DOCUMENTS}** — {WHAT_THEY_ARE}: prose, which no program can read.
- **Keeper** — the person or the agent that keeps the copies of rules in the programs the same as {THE_SOURCE_DOCUMENTS}.
  The keeper does this manually, and not during a run.
- **{PERSON}** — {A_PERSON_OF_1_1}, in the role that this chapter gives it.
- **{TERM}** — {ITS_ONE_DEFINITION}

> A program can make the run directory from a location of its own.
> Then write this, and give the constant of the program that sets it.
> Do not write the path of the skill.
> Also give it as a defect in the section Defects.
> Do not refer to the section Defects here: the defect refers to this section.

## 2.2 Artifact Types

Each type of data that {THE_SYSTEM} uses: its definition, its purpose, and the content that it must have.
{THE_SCOPE_OF_ONE_RUN}
The data is of three types:

- **external inputs**, which come from a source external to the system, and stay after each run.
  A record that a previous run wrote is an external input for a run that only reads it.
- **records**, which the system writes and keeps after the run that wrote them.
- **one-run data**, which stays only for one run, and which can come from all sources.

**External inputs**

> Name a group only when the read/write table shows some inputs in one row.
> If not, give each input as one item.
>
> Give the location of each input as a location that the caller gives.
> Do not give it as an absolute path on one computer.

> When the programs copy rules from {THE_SOURCE_DOCUMENTS}, give the copies as one external input, with the name {COPIES}.
> The copies are in the programs, and the keeper writes them, but not during a run.

*{INPUT_GROUP}* — the inputs below, with the name **{INPUT_GROUP}** for all of them: {WHAT_THE_GROUP_IS}.
They are below {THE_LOCATIONS_THE_CALLER_NAMES}.

- **{EXTERNAL_INPUT}** — {WHAT_IT_IS_WHERE_IT_LIES_WHAT_IT_IS_FOR_AND_WHAT_ITS_CONTENT_MUST_BE}

**Records**

- **{RECORD}** — {WHAT_IT_IS_WHAT_IT_IS_FOR_AND_WHAT_ITS_CONTENT_MUST_BE}

**One-run data**

- **The request** — the data that the caller gives to a run: {WHAT_THE_REQUEST_HOLDS}.
- **The outcome** — the data that each program gives back when it stops: its exit status, and the lines that it prints.

## 2.3 System Context

The persons and programs that use the system, and the external systems that the system connects to: the view `SystemContext` of `c4/workspace.dsl`.

> Embed the view as the first block of this template tells.
> Give each person and each external system of the view the name that 2.1 or 2.2 gives it.
> If the C4 model gives a different name, agree on one name with the user.
> Then change the C4 model, 2.1 or 2.2 to that name, before you embed the view.

```mermaid
{SYSTEM_CONTEXT_VIEW}
```

## 2.4 Dataflow

How data moves between the activities of {THE_SYSTEM}.
This section gives the stages, and the data that each stage reads and writes.
It also gives the writer of each piece of data, and the stages and roles that can read it.
It also gives the sequence that the data causes.
A run has these stages, in this sequence:

- **{STAGE_1}** {WHAT_IT_DOES}
- **{STAGE_2}** {WHAT_IT_DOES}

### Read/Write Table

Each row is one piece of data.
This table is the one location that gives the data that each stage reads and writes.
For each piece of data, it is also the one location that gives the type, the writer, and each stage or role that reads it.
No diagram gives this information again.

> Write one row for each piece of data that a run uses.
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
| {RECORD} | record | {STAGE_1} | request | {STAGE_2}, caller |
| outcome | one-run data | {STAGE_1}, {STAGE_2} | — | caller |

The roles external to the system: {EACH_ROLE_WITH_WHAT_IT_SUPPLIES_AND_WHAT_IT_READS}.

### Data Read/Write Rules

This section gives the information about the data of the table that the table cannot show.
For each piece of data, it tells where the data applies, and if the writer writes the data fully.
It also tells if the data stays the same after the writer writes it, and which stage or role removes it:

- **External inputs** have no stage as their writer, and each stage that reads one only reads it.
- **The request and the outcome** stay only during the run.
  {WHAT_OF_THEM_A_RECORD_KEEPS}
  No other item keeps them, thus no item removes them.
- **{RECORD}**
  {WHETHER_WRITTEN_WHOLE_READ_ONLY_ONCE_WRITTEN_AND_WHO_DELETES_IT}

> A record that the system writes can have a second writer that does not read the record first.
> In that condition, keep the paragraph below and name the record.
> If not, remove the paragraph.
> If each subsequent writer of a record also reads the record, the writers edit it in turn.
> This is not a defect, thus do not write the paragraph.

**A defect by the one-writer rule.**
Each record that the system writes must have one writer.
More than one writer is correct only if each subsequent writer also reads the record.
Then each subsequent writer edits the data that the previous writer wrote.
If not, when one stage runs again, it erases the result of a different stage, and no message tells you.
{THE_RECORD_WITH_TWO_WRITERS_WHAT_IT_COSTS_AND_WHAT_WOULD_REMOVE_IT}

> If a stage reads data that has no source, keep the paragraph below and name the data.
> Data has no source when it is not an external input, no external role supplies it, and no stage writes it.
> If no data is of this type, remove the paragraph.

**A defect by the has-a-source rule.**
Data that a stage reads must be an external input, or an external role must supply it, or a stage must write it.
If not, no part of the system makes the data.
Then you find the problem only when the data is missing for the first time.
{THE_DATA_WITH_NO_SOURCE_WHAT_IT_COSTS_AND_WHAT_WOULD_SUPPLY_IT}

### Order Imposed by the Data

- **{STAGE_1} before {STAGE_2}** — {THE_DATA_THAT_IMPOSES_IT}
- No stage reads what a later stage writes.

### Exception Paths

> For each path, also give the outcome of the run: the exit status, and the lines that the run prints.
> An exit status of 0 with no printed line is also an outcome that the caller gets.

- **Ending with nothing written** — {WHEN_A_RUN_WRITES_NOTHING_AND_WHAT_IT_LEAVES}
- **Stopping midway** — {WHEN_A_RUN_STOPS_PART_WAY_AND_WHAT_IT_LEAVES}
- **Re-entering midway** — {WHICH_STAGE_RUNS_ALONE_AND_WITH_WHAT_RESULT}

> This section does not show the work in a stage.
> The Design gives the work in a stage, in its Execution Flow.
> A sequence in a stage, or data that its parts give to each other, can be a rule that a check depends on.
> Then write that rule as a sentence, as a person sees it from a position external to the stage.
> Put it with the rules of its type: a Derivation Rule, an Invariant, or an exception path above.

## 2.5 Naming and Data Structures

How {THE_SYSTEM} gives names to the data that it writes or reads, and the structure of that data.

- **Run directory** — {WHAT_LIES_IN_IT_AND_WHICH_RUNS_SHARE_ONE}
- **{DATA}** — {ITS_NAME_AND_ENCODING}

> Keep the line below only in one of these conditions:
> - A name follows a rule that the program or the person that reads it depends on, for example a separator or a date format.
> - A program reads a value from a name or from a header.

{EACH_NAMING_OR_PARSING_RULE_AND_WHAT_BREAKS_WHEN_IT_IS_BROKEN}

{DATA}'s fields:

> Keep the Part column only when two stages write one record.

| Field | Meaning | Part |
|---|---|---|
| `{FIELD}` | {WHAT_IT_HOLDS} | {THE_STAGE_THAT_WRITES_IT} |

> A code label is a contract.
> Write each code label accurately, as the source of the system writes it.
> Each program or person that reads a code label compares it accurately with the values that it knows.
> Thus, if one character of a code label is different, no program and no person knows the value.

The fields that hold code labels, with all the code labels that each field can hold:

| Field | Values |
|---|---|
| `{FIELD}` | {EVERY_VALUE_IT_MAY_HOLD} |

{THE_PRECISION_OF_EVERY_NUMBER_WRITTEN}

## 2.6 Config Schemas

> **Optional.**
> Only when a program reads a configuration file.
> That file is an external input of 2.2, and this section gives it the name that 2.2 gives it.

> The table has no Default column.
> If the file does not have a field, the program gives a message that the field is missing.
> The code does not supply a value for the field.
> A default value replaces the missing value, and no message tells you that the program used it.
> If the code supplies a default value, do not add a Default column.

> Give the default value in 2.7, and give it as a defect in the section Defects.
> Do not refer to the section Defects in 2.7: the defect refers to 2.7.

The fields that each configuration file that {THE_SYSTEM} reads must have, and the constraints between them.
{WHAT_A_PROGRAM_DOES_WITH_A_FILE_THAT_BREAKS_ITS_SCHEMA}

The fields of {CONFIG_FILE}:

| Field | Meaning | Allowed values | What changing it costs |
|---|---|---|---|
| `{FIELD}` | {WHAT_IT_MEANS} | {WHAT_IT_MAY_HOLD_AND_WHICH_FIELDS_IT_DEPENDS_ON} | {WHAT_A_CHANGE_TO_IT_CHANGES} |

## 2.7 Derivation Rules

> **Optional.**
> Only when {THE_SYSTEM} uses a value that it does not see directly.
>
> In an example, use values that are not from the current documents.
> A number from the current documents becomes incorrect when the documents change.
>
> When 2.1 gives no definition of {THE_SOURCE_DOCUMENTS}, remove the second line of the first paragraph below.

How {THE_SYSTEM} gets each value that it does not see directly.
{HOW_A_RULE_CITES_THE_PASSAGE_ITS_COPY_COMES_FROM}

### {DERIVED_VALUE}

- {WHERE_IT_COMES_FROM_IN_ORDER_OF_PREFERENCE_AND_WHY}
- {WHAT_MUST_NEVER_STAND_IN_FOR_IT}
- {HOW_IT_IS_MARKED_WHEN_NO_SOURCE_ANSWERS}

## 2.8 Presentation Contract

{THE_SYSTEM} shows data, not a report: {ITS_RECORDS}, and the outcome of each program.
The person or the agent that makes a text for {THE_USER} from this data selects the shape and the content of that text.
This section gives the information that the data must make clear.
Thus a text that agrees with the data gives only correct information to the person who reads it.

**What {RECORD} makes plain**

- **{WHAT_IT_MUST_MAKE_PLAIN}**
  {HOW_AND_WHAT_GOES_WRONG_IF_IT_DOES_NOT}

**The questions every presentation answers**

> Give an answer to each question.
> "There is none" is a correct answer, but you must give an answer to each question.

1. *Which data do the records and the outcome give when there is no result?
   Where does the system give the number of the items that it did not use?*
   {ANSWER}
2. *Which programs can the caller start?
   For the programs that the caller cannot start, which is the cause?*
   {ANSWER}
3. *Did a person see that the system reads each input correctly in the caller's own environment?*
   {ANSWER}
4. *If the data is also available external to the system, can the system give that address?*
   {ANSWER}
5. *After the caller makes the number of items smaller, do the numbers in the record agree with the next step?*
   {ANSWER}
6. *Which limit does the system put on the number of items in one batch?
   How does the system reject a larger number, and can the result be a record that the system did not fully write?*
   {ANSWER}
7. *Which step must a caller do after the system rejects a request of the caller?*
   {ANSWER}
8. *Which persons and programs can get the output with the default configuration?
   Who knows when that access becomes larger?*
   {ANSWER}

## 2.9 CLI

Each program is a Python script, and its caller runs it as `python <program> <arguments>`.
The command line is the only procedure through which a caller gets access to the system.
The caller gives arguments to a program, and then reads the exit status, the printed lines and the written records.
The caller does not import a program to call its functions.

{THE_PROGRAMS_AND_SHARED_MODULES_THERE_ARE} do the work that a program can do.
The request of 2.2 comes as the arguments of the programs: {WHICH_PROGRAM_TAKES_WHICH_OF_ITS_VALUES}.
Each location that a program reads also comes as an argument, and no program uses a location of its own.
If a program finds its inputs from its own location, the program stops when a person moves it to a different location.

> If a program uses a location of its own, remove the two sentences above.
> Write which program uses which location, and give it as a defect in the section Defects.
> Do not refer to the section Defects here: the defect refers to this section.

- **{COMPONENT_1}**, the program `{FILE_1}` — it calculates the results of {STAGE_1}.
  - **Invocation** — `python {FILE_1} {EVERY_ARGUMENT}`
  - **Standard output** — {WHAT_IT_PRINTS}
  - **Exit status** — {EACH_CODE_AND_WHEN}
  - **Refuses** — {WHAT_IT_REFUSES_AND_WITH_WHAT_EXIT_STATUS}
- **{COMPONENT_2}**, the program `{FILE_2}` — it calculates the results of {STAGE_2}.
  - **Invocation** — `python {FILE_2} {EVERY_ARGUMENT}`
  - **Standard output** — {WHAT_IT_PRINTS}
  - **Exit status** — {EACH_CODE_AND_WHEN}
  - **Refuses** — {WHAT_IT_REFUSES_AND_WITH_WHAT_EXIT_STATUS}

> If one sentence cannot give all the stages of a program, write `— it calculates the results of {N} stages.`
> Then give the stages on the next line: `These stages are {STAGE_1}, {STAGE_2} and {STAGE_3}.`

- **{SHARED_MODULE}**, the module `{SHARED_MODULE_FILE}` — {WHAT_IT_DOES}.
  Procedures external to the system also load it: {WHO_ELSE_LOADS_IT}.
  Thus it is an interface of its own, and only these functions are a contract with those procedures:
  - `{FUNCTION_AND_ITS_ARGUMENTS}` — {WHAT_IT_RETURNS}

> Keep the list item of the module only when a procedure external to the system loads the module.
> A module that only the programs load is in the system, and this section does not name it.
> 3.3 names it.

## 2.10 Rule Constants

> **Optional.**
> Only when the programs copy some rules as constants or functions.
> Those rules are in a text for persons, for example a plan.

The {COPIES} of 2.2, as the programs of 2.9 hold them: constants and functions that have names.
Each of them is a copy of one part of {THE_SOURCE_DOCUMENTS}.
Each name is part of a contract with the keeper.
If a person gives a constant a different name, the keeper cannot find the constant.
Then the copy in that constant becomes incorrect, and no person sees this.

The copies come from these sections of {THE_SOURCE_DOCUMENTS}:

- `{SOURCE_DOCUMENT}` — {THE_SECTIONS_ITS_COPIES_COME_FROM}

| Constant | Kept in | Mirrors |
|---|---|---|
| `{CONSTANT}` | {COMPONENT_1} | {THE_PASSAGE_IT_COPIES} |

{WHICH_CONSTANTS_ARE_KEPT_IN_TWO_PROGRAMS_AND_WHAT_IS_DELIBERATELY_NOT_A_COPY}

## 2.11 Invariants

Rules that apply in each stage, with no exception:

- **{A_RULE}**
  {WHAT_BREAKS_WHEN_IT_IS_BROKEN}
- **No LLM, anywhere.**
  Each stage is a program: the same inputs give the same records, and a run uses no tokens.
  If a stage needs an LLM, it makes a decision that no person can make again.

The goals of 1.4, and the rules that keep them:

| Goal | Carried by |
|---|---|
| {GOAL} | {THE_SECTIONS_AND_RULES_THAT_CARRY_IT} |
| No tokens | 2.9, where a program calculates the results of each stage, and the rule "No LLM, anywhere" above |

# 3. Design — "How is the system structured?"

This chapter gives the containers of the system, the components that do the stages of 2.4, and how each component does its work.
It has no Directory Structure.
The person or the agent that runs the programs tells their locations.
Each location gets to a program as an argument, thus no part of this chapter depends on the locations.

It also has no Presentation Form.
A person uses no control of the system's own, because 2.9 gives the command line and the data that it gives back.
The person or the agent that shows the data selects the shape of the data that a person sees, as 2.8 tells.

> No section gives a step of an agent or of an LLM.
> The system is only its programs.

## 3.1 Containers

The programs and the data files of the system, and the persons and programs that use them: the view `Containers` of `c4/workspace.dsl`.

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

One list item for each component, with its file, the view of 3.2 that shows it, its one task and its boundary.
These are each component that 2.9 names, and each component that no item external to the system calls.
A change that goes across the boundary is a change to two components.
One of the components does each stage of 2.4.
If no component does a stage, no person wrote the code for that activity.

- **{COMPONENT_1}**, the file `{FILE_1}` — the program of 2.9 that does {STAGE_1}, and that is in the view `{COMPONENT_VIEW}`.
  Its one task: {ITS_ONE_JOB}.
  Its boundary: {WHAT_A_CHANGE_CROSSING_IT_WOULD_BREAK}.
- **{COMPONENT_2}**, the file `{FILE_2}` — the program of 2.9 that does {STAGE_2}, and that is in the view `{COMPONENT_VIEW}`.
  Its one task: {ITS_ONE_JOB}.
  Its boundary: {WHAT_A_CHANGE_CROSSING_IT_WOULD_BREAK}.

> If one sentence cannot give all the stages of a component, write `the program of 2.9 that does {N} stages`.
> Then give the stages on the next line: `These stages are {STAGE_1}, {STAGE_2} and {STAGE_3}.`

- **{SHARED_MODULE}**, the file `{SHARED_MODULE_FILE}` — the module of 2.9, which {WHICH_PROGRAMS_LOAD_IT} and procedures external to the system load.
  It is in the view `{COMPONENT_VIEW}`.
  Its one task: {ITS_ONE_JOB}.
  Its boundary: {WHAT_A_CHANGE_CROSSING_IT_WOULD_BREAK}.
- **{MODULE}**, the module `{MODULE_FILE}` — {WHICH_PROGRAMS_LOAD_IT} load it, and no item external to the system loads it.
  Thus you can change the structure of its functions, and 2.9 does not change.
  It is in the view `{COMPONENT_VIEW}`.
  Its one task: {ITS_ONE_JOB}.
  Its boundary: {WHAT_A_CHANGE_CROSSING_IT_WOULD_BREAK}.

> Give each component the files that the C4 model gives as its `source`, each in backticks, before the dash.
> With these files, `check-rsdc` finds the pairs of components of the RSDC and of the C4 model.

> A program that does only a part of a stage tells this, as `the first part of {STAGE}`.
> The data that the stage reads and writes is not necessary for that program.
> The remaining part of the stage, external to the system, reads and writes that data.

> If 2.9 names a module that procedures external to the system load, keep the list item of that module.
> For each module that only the programs load, write a list item as the last list item.
> Remove each type of component that the system does not have.

How the components interact: {WHAT_PASSES_BETWEEN_THE_COMPONENTS_AND_THROUGH_WHAT}

> Tell the data that goes between the components, and how it goes.
> If no program calls a different program, also tell this.
> It can be one of these:
> - a record of 2.4 that one program writes and a different program reads
> - a module that the programs load.

## 3.4 Execution Flow

For each program of 3.3, how it does its work at run time.
Give its steps in their sequence, with the names that the code gives them.
Also give each branch, each retry and the parallel work.
Also give each sequence that the program selects, and that the data does not cause.
The sequence of the calls of each command of 2.9 is a dynamic view of `c4/workspace.dsl`.
This section refers to the rules of chapter 2, and does not give them again.

> Write one row for each command of 2.9.

| Command of 2.9 | Dynamic view |
|---|---|
| {COMMAND} | `{DYNAMIC_VIEW}` |

> Write one subsection for each program.
> A module does no work of its own at run time.
> The steps of the programs that load the module give the work of the module.

### {COMPONENT_1}

1. {ITS_STEPS_IN_ORDER}

### {COMPONENT_2}

1. {ITS_STEPS_IN_ORDER}

# 4. Coding — "How should the code be written?"

This chapter keeps the quality of the code high, and keeps the operation of the programs the same on each platform.
It gives these items:

- the rules that the code obeys
- the tools that the code can use
- how the code stays safe
- the problems that occurred before
- how a person shows that the programs obey each rule
- the problems that stay.

## 4.1 Key Development Guidelines

> These are some of them, where they apply:

> - **Config-driven** — when the system reads a configuration file, the file controls its logic, and the code does not.
> - **AI-First** — each line that a program prints tells the items that the program found, and where it found them.
>   Thus the agent that calls the program can do the next step, and need not read the code.
> - **No default for an input value**
> - **No prompt at run time**
> - **Rule values only in the named constants of the Rule Constants section**

> A guideline can keep a rule of chapter 2, for example the rule that each location comes as an argument.
> That guideline refers to the rule, and tells how the code keeps it.
> It does not give the rule again.

- **{A_GUIDELINE}**
  {WHAT_BREAKS_WITHOUT_IT}

## 4.2 Implementation Guidelines and Tools

- Use Python {PYTHON_VERSION} or a subsequent version, from the `.venv` of the workspace.
- {EACH_LIBRARY_AND_WHAT_IT_IS_FOR}
- {THE_PROGRAMMING_STYLE_SUCH_AS_TYPE_HINTS}
- {THE_ENCODING_OF_WHAT_IS_WRITTEN}

## 4.3 Safety and Robustness

> These are some of them, where they apply:
> - the result if two runs write the same record at the same time, and the part that prevents this result
> - how the system examines each input against its contract before it writes data.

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
To show that a rule is correct, a person must see the system do the operation that the rule tells.
It is not sufficient to read the code that must do that operation.

| Claim | Rule | Proven by | Performed by |
|---|---|---|---|
| {A_CLAIM} | {ITS_SECTION} | {THE_OBSERVATION_AND_THE_DATA_IT_WAS_MADE_ON} | {WHO_SHOWS_IT} |
| {A_CLAIM_NOT_YET_PROVEN} | {ITS_SECTION} | — | *not verified*: {WHAT_HAS_BEEN_READ_SO_FAR} |

> When the table has no row that is "not verified", remove the paragraph below.

**The rows not verified** are the checks that a person or an agent must write.
{HOW_EACH_COULD_BE_MADE_MECHANICAL}

## 4.6 Defects

Each location where the programs do an operation that chapter 2 tells them not to do.
Give each one with the location where a person saw it, and the problems that it causes:

- **{A_DEFECT}**
  {WHERE_IT_WAS_OBSERVED_AND_WHAT_IT_COSTS}

> If there is no defect, replace the list with one line: None known.
