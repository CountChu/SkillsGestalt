# Skill Compiler - RSDC

> [[RSDC-Standard]]  `2026-11-28`  `ff9f1b920853`
> [[data-types]]  `2026-11-28`  `8517344bb56a`
> [[RSDC-Skill-System-tmp]]  `2026-11-28`  `90da18f8ef10`
> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-28`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: absolute, automation, builder, byte, byte-order mark, checkout, checkpoint, classification, classify, client, compilation, compile, compiler, credential, declare, decode, description, developer, digest, digit, docstring, encode, executable, fail, flag, freshness, guess, headless, helper, hex, hexadecimal, integrate, interpreter, introspect, key store, line ending, literal, LLM, log, lowercase, memory, natural language, offset, option, parameter, parent, parser, pass, phase, prove, Python, raise, refusal, relative, render, scheduler, schema, service, SkillCompiler, stale, step inventory, success, terminal, type hint, verification, verify, working directory.

- **System**: SkillCompiler — the skill compiler.
  It compiles the workflow of a skill into a headless Python script, thus the steps that a program can do operate without an LLM.
  It also examines the script that it writes.
- **Run as**: `python <program> <arguments>`
- **Authority**: if the code of the system does not agree with this document, change the code.

# 1. Requirements — "What problem does this solve?"

This chapter gives the goals of the skill compiler and the problems of the user that the skill compiler is a solution to.
It does not give the design of the skill compiler.
Thus it names no technology, no architecture, no file and no program.
Also, it gives no value that a run measures.

The chapter can name the procedure that the skill compiler replaces, also when that procedure is a program.
It can also name the problems that that procedure causes for the user.
These are problems of the user, thus they are in this chapter.

## 1.1 Target Users

- **AI automation agents** — AI agents that read the definition of a skill and change it into a script that runs independently.
- **Automation workflow users** — developers and terminal users who run the tasks of the same skill again and again.
  They want each run to use the minimum number of tokens.
- **Callers** — each agent or person that runs a compiled skill for these users: an AI agent that follows a procedure, or a person.
  A caller makes a text that these users read from the items that the compiled skill finds.

## 1.2 Core Vision

The skill compiler compiles the natural language of a skill into automation scripts that are deterministic and that run independently.
Thus a task that runs again and again uses a much smaller number of tokens.
At the same time, the skill compiler keeps the logic of the operation fully isolated from the user interfaces.
Thus it is easy to integrate the automation system, easy to extend it, and easy to prevent incorrect use.

## 1.3 Current Pain Points

At this time, a skill runs only through an agent.
At each run, an LLM reads the steps of the skill in natural language again and does each step.
It does the steps that a program can do, and also the steps that need a decision.

The skill compiler does the steps that a program can do, after the workflow of a skill becomes stable.
It does not do the steps that need an LLM: it gives them back to the user or to an agent.
This is a decision of the design.
It also does not correct a workflow: that work stays with the skill.

- **Cost and performance waste** — each run of a skill depends on an LLM that reads long instructions in natural language again.
  Thus each run uses many tokens, and the answer is slow.
- **Large scripts with connected parts** — some usual scripts operate on automatic schedules and also with a person.
  These scripts frequently mix the logic that shows the interface and that waits for input with the logic of the operation.
  Thus it is not easy to keep the system correct, or to extend it to platforms, for example Web, GUI and TUI.
- **No clear boundary between full automation and part automation** — usual scripts cannot do tasks where an LLM must find the sense of a text.
  But workflows that only an LLM operates have no points where they stop.
  Thus, when a person must make sure that a step is correct, it is not easy for the user to stop the workflow.
- **A skill and its compiled script become different, and no message tells you** — the definition of a skill in natural language can change after the compiler compiles it.
  Then no part shows that the compiled script does an operation that the definition does not tell now.
  Thus a script that is not current continues to run, and looks current.

## 1.4 System Goals

- **Behavioral equivalence** — compilation must change only the number of tokens that a workflow uses.
  The compiled script must give the same results as the skill when an agent runs it.
- **Double-boundary recognition** — the system must find the properties of the steps in two dimensions:
  - **Execution dimension** — find the difference between Automated flows, which can run headless, and Interactive flows, which need a person or an Agent.
  - **Cognitive dimension** — find the difference between Deterministic program logic and Cognitive decisions about the sense of a text, which need an LLM.
- **Execution apart from interaction** — the system must keep the task logic that can run automatically clearly isolated from the flows where a person has a part.
  In these flows, a person gives input, makes sure that a step is correct, or gives help.
- **Self-describing steps** — the system must tell the task steps, the necessary inputs and the boundaries of the operation clearly, in a structure.
  Thus external tools or Agents can help users through the workflow.
- **Traceable freshness** — the system must find if a compiled script agrees with the current definition of the skill.
  Thus no person thinks that a script from a definition that is not current is current.
- **Stable before compiling** — the compiler compiles a skill only after its workflow is stable.
  This is because the purpose of compilation is to use no more tokens for work that is stable.

  If the results of a compiled script are too different from the necessary results, go back to the skill.
  Change the skill, and run it as a skill until it is stable again.
  Only then compile it into a new version of the script.
  A person does not correct the workflow in the compiled script.
- **No tokens** — each step that can run automatically becomes logic that does not change and that does not need an LLM.
  A compiled script makes its decisions only by rules that do not change, and no part of it reads prose or gets information from prose.
  Thus the same inputs always give the same result, and a call uses no tokens.
  The system uses tokens only when the compiler compiles a skill, one time for each version of the skill.

# 2. Specification — "What are the system rules?"

This chapter gives the data of the skill compiler, and how data moves between its stages.
It also gives the names and the structure of its records, and how it gets each value that it needs.
It also gives the information that its output must make clear.

The person or the agent that reads the document examines the skill compiler against this chapter.
Thus, if a sentence of this chapter is incorrect, a person who runs the skill compiler can find the error.
The chapter names the programs that a caller runs, and the fields that a program reads from a Compiled Script, because their names are contracts.
It names no other part of the design.

## 2.1 Terminology

Each noun that the subsequent sections use, if no subsequent section gives its definition.
This section gives the definition of each of these nouns one time.

- **Caller** — a caller of 1.1, in the role that this chapter gives it.
  It is each agent or person that runs the programs.
  It is a person who runs a program from a terminal, a user interface with a person behind it, a scheduler, or an Agent.
  A caller is external to the system.
  It selects the Step Action to run, and supplies the input variables of that step.
  The result of each run goes back to it.
- **Person revising the skill** — the person who writes and changes the `SKILL.md` of a skill, manually.
  This is the only procedure that changes it.
- **Person compiling** — the person who sends the request for the compilation of a skill.
  This person makes the decision about which work the compilation gives to a person.
- **Step Action** — a step in the `Workflow` section of the `SKILL.md` of a skill, with a heading, for example `Step 0`, `Step 1` or `Step 2`.
- **Cognitive dimension** — this tells if the result of a step needs an LLM.
  A **Deterministic** step is only program logic.
  A **Cognitive** step is a decision about the sense of a text, which needs an LLM.
- **Execution dimension** — this tells if a step needs a person.
  An **Automated** step is a flow that can run headless.
  An **Interactive** step is a flow that needs a person or an Agent.
- **Action type** — one of the four types where the two dimensions go across each other: Deterministic Automated, Cognitive Automated, Deterministic Interactive and Cognitive Interactive.
  Each Step Action has one type only.
- **Input variable** — a value that a Step Action gets from its caller for one run.
  The step gives its name, if it is necessary, its prompt text and its data type.
- **Handoff** — the end of a Cognitive step, and not a run of it.
  Control goes back to the user or the Agent, who does that step through the skill.
- **Introspection** — a compiled script tells a caller about the script, and runs no step.
  It tells its Step Actions, the Action type of each step and the inputs that each step needs.
- **Core work** — work on the data of the skill.
  This work must be a program that the skill runs before the compilation.
- **Chore** — work that general rules or the text of the step fully tell.
  Examples are to read the configuration, to parse the request or to write a checkpoint.
  The compilation can write this work into the script.

## 2.2 Artifact Types

Each type of data that the skill compiler uses: its definition, its purpose, and the content that it must have.
A compilation uses one Skill Source, and writes a maximum of one Compiled Script.
A call runs one Step Action of one Compiled Script, or tells about all of them.
The data is of three types:

- **external inputs**, which come from a source external to the system, and stay after each run.
- **records**, which the system writes and keeps after the run that wrote them.
- **one-run data**, which stays only for one run, and which can come from all sources.

**External inputs**

- **Skill Source** — a `SKILL.md` file in a directory below the `skills` directory.
  The system accepts only this format of a skill source.

*Workspace configuration and credentials* — the inputs below, with the name **workspace configuration and credentials** for all of them.
The steps of a compiled skill read them from the environment where the script runs.
They are below the working directory from which the caller runs the script, and in its environment.

- **Workspace configuration** — the configuration file of the workspace.
  A step reads it as the step of the skill reads it.
- **Credentials** — each credential that the Skill Source reads, from the environment variable or the key store that it names.

**Records**

- **Compiled Script** — an executable file that the compiler makes from a Skill Source.
  It is a file with the name `skill.py`, in the directory of the Skill Source.
  Each caller looks for it in that location.
  From that location, it also finds the Skill Source that it must compare with the script.
  It is **headless**: during a run, it does not stop to request input.
  Its capabilities are available only through contracts for its input and its output, which it gives clearly.

  It must also hold a fingerprint of the content of the Skill Source from which the compiler compiled it, and the time of the compilation.
  A program can read these values, and does not run the script.
  It has these parts:
  - the **Action Logic Builders**: one function for each Step Action.
    Each function calls the program that the step of the skill runs, or gives a Cognitive step back.
    Or it does the work that a person made a decision is a chore.
    A function does not call the builder of a different step, and keeps no data in memory for a subsequent call.
  - the **Schema Exporter**, which prints the introspection metadata and runs no Step Action.
  - the **Source Fingerprint**: the two values that it records, the fingerprint and the compilation time.
    It also has the check that compares that fingerprint with the Skill Source adjacent to the script, at the start of each call.
    It does not write the two values again.
- **Step outputs** — the files and the state that the skill keeps, as a Deterministic step writes them when it runs.

**One-run data**

- **The request** — the data that the caller gives to a run.
  It is the step identifier of one Step Action and its input variables, or the request for introspection.
  A compilation gives the requests of the runs that it needs, as a caller does.
- **The outcome** — the data that each program gives back when it stops: its exit status, and the lines that it prints.
  For a run of a Step Action, it is one of three outcomes:
  - a success
  - a refusal, when the program cannot do the run of the request, and does no work
  - a handoff, which gives a Cognitive step to the user or to the Agent.

  Each outcome has its own exit status.
  The refusal of a stale script also has its own exit status.
  Thus a caller knows that a new compilation of the script is necessary, and that a change to its request does not help.
  If a caller cannot find the difference between the outcomes, it thinks that a refusal or a handoff is a success.
  Then the next step starts from work that did not occur.
- **Introspection metadata** — the data that introspection prints.
  It gives the Step Actions of the Compiled Script, the Action type of each step and the input variables that each step accepts.
- **The decisions** — the answers of the person compiling during one compilation.
  For each Deterministic Step Action with work that runs no program, the answer tells if that work is core work or a chore.
- **The findings** — the report of one compilation.
  It tells the cause when the system does not use a Skill Source, and which steps are core work with no program.
  It also tells each contract that the Compiled Script breaks.
  It also tells each step with a result that is different from its Skill Source.
  For each such step, it tells if the difference is in the script or in the source.

## 2.3 System Context

The persons and programs that use the system, and the external systems that the system connects to: the view `SystemContext` of `c4/workspace.dsl`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["System Context View: SkillCompiler"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>Caller</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>Whoever runs the two programs<br />from a command line, a person<br />or an agent that follows the<br />skill's steps.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Skill Source</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The SKILL.md of the skill<br />that is judged, under a<br />skills directory of the<br />workspace.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Compiled Script</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The skill.py compiled from<br />the Skill Source, which the<br />checker runs only as a caller<br />does.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>Workspace configuration</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The config.yaml with<br />skillGroups that marks the<br />root of the workspace.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff
    5("<div style='font-weight: bold'>SkillCompiler</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>Judges a skill's SKILL.md<br />before it is compiled, and<br />checks the skill.py compiled<br />from it against its<br />contracts.</div>")
    style 5 fill:#1168bd,stroke:#0b4884,color:#ffffff

    1-. "<div>Runs it with the path of a<br />SKILL.md</div><div style='font-size: 70%'>[Command line]</div>" .->5
    5-. "<div>Reads and judges it</div><div style='font-size: 70%'>[File read]</div>" .->2
    5-. "<div>Finds the root of the<br />workspace</div><div style='font-size: 70%'>[File read]</div>" .->4
    5-. "<div>Runs it in an empty temporary<br />directory</div><div style='font-size: 70%'>[Command line]</div>" .->3

  end
```

## 2.4 Dataflow

How data moves between the activities of the skill compiler.
This section gives the stages, and the data that each stage reads and writes.
It also gives the writer of each piece of data, and the stages and roles that can read it.
It also gives the sequence that the data causes.

A run is in one of two phases.
The **compile phase** makes a Compiled Script from a Skill Source, and that script must be correct.
The **call phase** uses that script, each time that a caller sends a request.
Each phase runs its own stages, in this sequence:

- **Compile** makes a Compiled Script from a Skill Source.
- **Verify** shows that a Compiled Script obeys its contracts and does the operations that its Skill Source tells.
  It runs the script only as a caller does: through its introspection and its runs, and not from a position in it.
  It also reads the text of the script.
  Because it runs the script only as a caller does, it shows the result that a caller gets.
  A check from a position in the script can pass when the procedure that the callers use does not operate.
- **Check freshness** tells if a Compiled Script agrees with the Skill Source from which the compiler compiled it.
  It uses the fingerprint that the Compiled Script holds (2.2).
  The Compiled Script does this check, at the start of each call, thus no caller can stop it.
- **Introspect** does introspection each time that a caller sends a request for it.
- **Run a step** runs one Step Action, which the caller selects by its step identifier.

| Phase | Stages | Who acts | How often | Tokens |
|---|---|---|---|---|
| compile | Compile, Verify | an AI automation agent | one time for each version of a skill | used: an LLM is necessary to classify the steps, to write the script and to examine its results |
| call | Check freshness, Introspect, Run a step | a caller; the Compiled Script does Check freshness on the script | each time that a caller sends a request | none: the system gives a Cognitive step back, and does not run it |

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
  Data that only controls the writer (for example, an input variable or the workspace configuration) is not in this column.
- **Read by** — each stage or role that reads it.
  A stage that reads a record and also writes it is in the two columns: it edits the record in turn.

| Data | Type | Written by | Made from | Read by |
|---|---|---|---|---|
| Skill Source | external input | (person revising the skill) | — | Compile, Verify, Check freshness |
| Workspace configuration | external input | — | — | Compile, Verify, Run a step |
| Credentials | external input | — | — | Run a step |
| decisions | one-run data | person compiling | — | Compile |
| findings | one-run data | Compile, Verify | — | person compiling, person revising the skill |
| request | one-run data | caller, Verify | — | Introspect, Run a step |
| Introspection metadata | one-run data | Introspect | — | caller, Verify |
| outcome | one-run data | Check freshness, Run a step | — | caller, Verify |
| Compiled Script | record | Compile | Skill Source, decisions | Compile, Verify, Check freshness, Introspect, Run a step |
| Step outputs | record | Run a step | Step outputs | Run a step, Verify, caller |


The roles external to the system: the person revising the skill, the person compiling and the caller.
The person revising the skill changes the Skill Source manually, and reads the findings that are about it.
The person compiling supplies the decisions, and reads the findings of a compilation.
The caller supplies the request, and reads the introspection metadata, the outcome and the step outputs.

The two phases read the Compiled Script, and the compiler compiles it again fully.
Compile reads the decisions that it recorded, to show each decision again.
Run a step reads the step outputs that the previous steps wrote, and adds its own.

### Data Read/Write Rules

This section gives the information about the data of the table that the table cannot show.
For each piece of data, it tells where the data applies, and if the writer writes the data fully.
It also tells if the data stays the same after the writer writes it, and which stage or role removes it:

- **External inputs** have no stage as their writer, and each stage that reads one only reads it.
- **The Skill Source** changes only when the person revising the skill changes it.
  A change gets to the Compiled Script only through Compile.
  No part of the flow moves a change from the script back to the source.
- **Workspace configuration and credentials** — the call phase reads them from the environment where the script runs.
  It does not get them from the location of the script.
  It does not get a credential from a command line, and does not request a credential.
  If a script finds its workspace from its own location, it breaks when some workspaces use the same skill.
  Also, each other process on the computer can read a credential on a command line.

  In the compile phase, the Source Scanner and the Contract Checker read the workspace configuration only to find the root of the workspace.
  From that root, they read a relative location that they get.
- **The request and the outcome** stay only during the run.
  No record keeps them.
  The outcome of each run goes back to the item that requested the run, the caller or Verify.
  The system does not write it.
  No other item keeps them, thus no item removes them.

  A caller selects its request from the introspection metadata.
  The request is a step identifier and the input variables of that step, one call at a time, and it is not a credential.
  A caller does not need Introspect when it knows its request, as a scheduler does when it runs one command that does not change.
  It can only request a step and inputs that the metadata gives, because the script rejects all other requests before it does work.

  Without the metadata, a caller must guess the identifiers and the inputs.
  Each incorrect guess causes a run that the script rejects.
  Verify gives requests in the same procedure, but it is a stage of the compile phase, and not an external caller.
  The data that it finds goes back into the compilation, and not into the work of the skill.
- **The introspection metadata** — the call phase makes it, and it goes to the caller or to Verify.
  The system does not write it, and introspection does no work.
  If introspection does work, a caller cannot use it to look at the script before a run, because to look is then to run.
- **The decisions and the findings** stay only during one compilation.
  Compile writes the decisions into the Compiled Script.
  A new compilation shows each decision again as its default.
  The system does not write the findings.
- **The Compiled Script** — only Compile writes it, and it writes it fully.
  The two phases read it.
  No person edits it to change its operation: a change goes into the Skill Source, and gets to the script only through a new compilation.
  If a person edits a script manually, the script does an operation that its Skill Source does not tell.
  Then the next compilation removes the change, and no message tells you.

  A correction that Verify gives is part of the compilation.
  Compile writes the script again, and Verify examines it again from its first check.
  Thus the script that a caller uses is always a script that passed all its checks.
  If a person corrects a part and does not examine it again, no person saw that part pass.

  The call phase does not write the script.
  The compile phase gives no other record to the call phase.
  If the call phase changes the script, that is a manual edit.
  Also, a different record that the call phase gets is a second definition of the operation of the skill, adjacent to the Compiled Script.
- **The fingerprint and the compilation time** in the Compiled Script — Compile writes them from the content of the Skill Source that it read.
  No person writes them again without a new compilation.
  If a person does, the values tell that the code is correct, but no person compared it with the changed source.
  The Compiled Script reads them, in Check freshness at the start of each call, and runs no step.
  If only a run of the script shows that it is stale, the script did work that its source does not request now.
- **The step outputs** — Run a step writes them in the call phase, accurately as the step of the skill writes them.
  They are the same files, with the same names, locations and structure.
  Subsequent calls read them, and use no memory of the call that wrote them.
  If the outputs of a script are different, the script cannot replace the skill.
  This is because each item that reads these outputs must know which of the two made them.
  No stage removes them: they are the data of the skill, as after a run through an agent.

  The compile phase reads only the step outputs of the runs that Verify requests.
  Verify requests a run of a Deterministic step only on an input that changes no data that other runs also use.
  The system does not run a step that changes a state that other runs also use.
  The findings tell that this step did not run, with the cause.
  It is a step that this verification did not show, and not a step that passed.

### Order Imposed by the Data

- **Compile before Verify** — until Compile writes the Compiled Script, there is no script to verify.
  A script that did not pass Verify is not fully compiled, thus no person uses it.
- **Check freshness before Introspect and Run a step** — each call first examines the fingerprint in the Compiled Script.
  Thus a stale script rejects the call, and does not run, for all callers.
  When Verify finds a stale script, it stops, and the compiler compiles the script again.
  Introspect needs only the Compiled Script, and runs each time that a caller sends a request for it.
- **Run a step in the Skill Source's order** — steps that depend on each other run in the sequence of the Skill Source.
  This is because a step finds the results of the previous steps only in the data that they kept.
  It also finds them in the files that they read.
  The run of one step of the skill finds them in the same procedure.
  A step that uses memory from a previous call operates only when all steps run in sequence in one process.
  A user interface or a scheduler that calls one step at a time does not do this.
- **Inside Compile, Validate before Classify, and Classify before Write** — the compiler classifies no step and writes no file for a source that it does not use.
  The structure of the script comes from the types.
  The fingerprint that Write records is the fingerprint that Validate calculated from the content that it read.
  Between Classify and Write, the compiler shows each Deterministic step with work that runs no program to a person.
  Core work with no program stops the compilation there.
  After Write, the script is there, with work that the skill did not run.
- **Inside Verify, Check contracts before Prove the steps** — Check contracts runs no work of the skill.
  A script that breaks a contract can do all operations when it runs in the workspace.
  For example, it can wait for an answer that does not come, or write to an incorrect location.
  Thus Verify runs the steps only after the script obeys its contracts.
  Prove the steps runs each step as a call of its own, as a caller does.
  Thus a step that uses memory from a different step fails here, and not when a caller uses it.
- No stage reads what a later stage writes.
  Each run that Verify requests is a call of its own, and Verify reads the result of that call only after the call stops.

### Exception Paths

- **Ending with nothing written** — a compilation writes no file when the system does not use its Skill Source, in these conditions:
  - its path is not `skills/*/SKILL.md`
  - it has no `Workflow` section, or no `Step N` heading in it
  - two Step Actions have the same identifier.

  Then Compile stops, and no other stage has data to read.
  A script that is only a part looks compiled, but it holds a guess about the sense of the source.
  The findings give each cause, as the `INVALID` verdict of the Source Scanner prints them, with exit status `2`.
  A compilation also writes no file in one more condition.
  The person compiling makes the decision that a part of the work of a Deterministic step is core work with no program.
  Then it stops, and lists these steps, each with the program that it needs.

  A call writes no data if it is not a success.
  A call of Run a step ends in one of these outcomes, and only the first outcome writes data:
  - the outputs of a Deterministic step, with exit status `0`
  - a refusal by a stale script, before work starts, with exit status `4` and no line on standard output
  - a refusal before work starts, which names the missing input, with exit status `2`
  - a handoff from a Cognitive step, with exit status `3`: the user or the Agent then does that step through the skill
  - a refusal of an identifier that names no Step Action, with exit status `2`.
- **Stopping midway** — when Verify finds a problem, the compilation stops in one of two locations.
  If the script breaks a contract, or a step makes an output that its Skill Source does not tell, the defect is in the script.
  The script goes back to Compile, the compiler writes it again, and Verify examines it again from the start.
  The difference can also be in the Skill Source: a step does not tell its output, or tells it with two possible senses.
  Then no script can be correct, because no definition is there to agree with.

  The skill is not stable at this time.
  The problem goes from the compile phase to the person revising the skill, and comes back as a new compilation.
  A person can change a script to add the information that its source does not give.
  Then the script does an operation that the source does not tell.
  That is the manual edit that this flow does not let a person do.

  In the two conditions, the last Compiled Script that Compile wrote stays at its location, and no person uses it.
  The findings tell which steps passed, which steps did not run and the cause, and which steps are different.
- **Re-entering midway** — a new compilation is the only procedure that goes back into the compile phase, and it goes through the person revising the skill.
  It starts in these conditions:
  - Check freshness finds that the script is stale.
  - Verify finds that the source does not give necessary information.
  - The results of the script are too different from the necessary results.

  Then the person changes the skill and runs it as a skill until it is stable, and the compiler compiles it again.
  Compile writes the Compiled Script fully, as at the first time.
  In the call phase, Run a step runs only one Step Action, as a call of its own.
  It finds the results of the previous steps only in their step outputs, and ends in one of the outcomes above.

## 2.5 Naming and Data Structures

How the skill compiler gives names to the data that it writes or reads, and the structure of that data.

- **Skill Source** — `SKILL.md`, directly in the directory of a skill, and the parent directory of that directory has the name `skills`.
- **Compiled Script** — `skill.py`, adjacent to its Skill Source, in the same directory.
- **Introspection metadata** — one JSON document, which the script prints with no other line on standard output.

The two files are adjacent:

```text
skills/
`-- target_skill/
    |-- SKILL.md       (Skill Source: read when compiling, and by every freshness check)
    `-- skill.py       (Compiled Script: pure CLI script, no built-in UI, supports introspection and multidimensional step execution)
```

This layout does not include the location of the programs that compile and examine a skill.

The system needs only that they can read `skills/*/SKILL.md` and write `skill.py` adjacent to it.
The system does not use a `SKILL.md` that has a path with a different shape.
The shape of the path is the item that shows the difference between a Skill Source and all other Markdown files.
Each step must have an identifier that no other step has.
The system accepts identifiers with levels, and with characters and numbers, for example `1`, `2`, `3`, `1.1`, `1.2`, `2.a`, and `2.b`.
**At runtime, the system must always route calls by identifier.**

The fields of the Compiled Script, which a program reads from its text, and does not import or run it:

| Field | Meaning |
|---|---|
| `SOURCE_SHA256` | the fingerprint of the content of the Skill Source from which the compiler compiled it: a constant of the module, with a string literal as its value |
| `COMPILED_AT` | the date and time of the compilation: a constant of the module, with a string literal as its value |
| the module docstring | starts with the `description` of the Skill Source, then lists each Step Action with its identifier and its type, and the command that runs one; for each Deterministic step with work that runs no program in the Skill Source, it tells that a person made the decision that the work is a chore |

A new compilation reads these decisions back and shows each one as its default.
Thus no part gives a person the same question two times about a step that did not change.

The introspection metadata has this shape:

```json
{
  "skill_name": "example_skill",
  "steps": [
    {
      "id": "1.1",
      "name": "Fetch raw data",
      "type": "deterministic_automated",
      "description": "Run a local Python web crawler to fetch data",
      "arguments": []
    },
    {
      "id": "1.2",
      "name": "Analyze article sentiment",
      "type": "cognitive_automated",
      "description": "Call an LLM to classify text sentiment; this system only provides a handoff prompt",
      "arguments": []
    },
    {
      "id": "1.3",
      "name": "Set export path",
      "type": "deterministic_interactive",
      "description": "Requires the user to specify a local backup directory",
      "arguments": [
        {
          "name": "output_path",
          "required": true,
          "type": "path",
          "description": "Target path for export"
        }
      ]
    },
    {
      "id": "2.0",
      "name": "Human creative review",
      "type": "cognitive_interactive",
      "description": "A human and AI jointly review revision suggestions; this system only provides a handoff prompt",
      "arguments": []
    }
  ]
}
```

The fields of the introspection metadata:

| Field | Meaning |
|---|---|
| `skill_name` | the `name` in the frontmatter of `SKILL.md`, or the name of the directory of the skill when the file has no frontmatter |
| `steps` | each Step Action of the Skill Source, in the sequence of the source, and no other: the identifiers that `--step` accepts |
| `steps[].id` | the step identifier |
| `steps[].name` | a name of the step that a person can read |
| `steps[].type` | the Action type of the step |
| `steps[].description` | a description of the step that a person can read |
| `steps[].arguments` | each input variable that the step accepts |
| `arguments[].name` | the name of the input variable |
| `arguments[].required` | if it is necessary |
| `arguments[].type` | its data type |
| `arguments[].description` | its prompt text |

A caller reads these names, not their sense: if a type has a different spelling, no caller knows it.

The fields that hold code labels, with all the code labels that each field can hold:

| Field | Values |
|---|---|
| `steps[].type` | `deterministic_automated`, `cognitive_automated`, `deterministic_interactive`, `cognitive_interactive` |
| `arguments[].type` | `string`, `integer`, `number`, `boolean`, `path` |

`SOURCE_SHA256` holds 64 lowercase hexadecimal digits, and `COMPILED_AT` holds an ISO 8601 date and time with its UTC offset.

## 2.6 Derivation Rules

How the skill compiler gets each value that it does not see directly.

### Step Identifier

- The identifier of a Step Action is the number of its `Step N` heading, without a zero at the start.
- The compiler divides a step with instructions of more than one Action type into `N.1`, `N.2`, … in the sequence of the source.
  Each part has one type only, and no caller calls the step as one unit after this.
  All other steps keep `N`.
- If two headings have the same number, the Skill Source is not correct.
  If not, one identifier names two different steps, and a call runs the step that the script kept.

### Action Type

The compiler puts each Step Action into one of the four Action types, where the Cognitive dimension and the Execution dimension go across each other:

| Cognitive \ Execution | Automated (headless automatic execution) | Interactive (interactive prompt intervention) |
| :---- | :---- | :---- |
| **Deterministic (program logic only)** | **1. Deterministic Automated** - *Characteristics*: only local logic, and no tokens; this system does it with one step, and gives no question to a person. | **3. Deterministic Interactive** - *Characteristics*: only local logic, and no tokens; before the run, a person must give local parameters in this system. |
| **Cognitive (LLM-dependent)** | **2. Cognitive Automated** - *Characteristics*: an LLM must do an automation task. **This system does not do it**; it is a handoff point. | **4. Cognitive Interactive** - *Characteristics*: an LLM and a person must work together carefully. **This system does not do it**; it is a handoff point. |

The compiler puts each Step Action into the table by these rules:

- **Cognitive dimension — the result of the step selects the dimension, not the words of its instructions.**
  To read, to parse, to calculate, to render, or to call a service that a program can call is Deterministic.
  Some calls go through an interface that only an Agent can use.
  Such a call is Deterministic when a program can make the same call without an LLM.
  It can make the call through the interface of the service, a helper that is there, or a library.
  It is Cognitive only when no such procedure is there.

  The compiler must not use the words of the step to make the decision.
  If it does, it gives back a step that only sounds as an analysis, and gets no result.
  It also compiles a step that only sounds as a program into a guess.
- **Execution dimension — the inputs of the step select the dimension.**
  A step that gets a value from a person, in the request or when it requests it, is Interactive.
  Each such value is one of its input variables, with the type of value that it accepts.
  The input variable is necessary when the Skill Source gives it no default.
  A step that can read all its data without help is an Automated step.
  If the step needs a value but has no input variable for it, the only source of the value is a guess.
- **Type and inputs agree.**
  A Deterministic Automated step needs no input variable, and a Deterministic Interactive step has a minimum of one.
  If not, a caller that thinks that the type is correct supplies no value to an Automated step, and then cannot run it.
- **The compiler calls a program that the step runs, and does not write it again.**
  When the step of the Skill Source runs a program, the compiler compiles the Deterministic Step Action into a call to that same program.
  A program that a person writes again can be different from the first program in parts that no person ran.
  The two programs become more different with each subsequent change to the first program.

### Core Work or Chore

- When a part of the work of a Deterministic Step Action runs no program, the person compiling makes a decision about it.
  The person does this step by step.
  The decision tells if that work is core work or a chore.
  Compile does not make this decision without the person.
- The compiler shows an answer that the Compiled Script of a previous compilation recorded as the default.
  This answer does not replace the decision of the person.
  If the person does not answer a question, the compilation stops.
- Core work with no program stops the compilation, and the compiler writes no file.
  The work goes back to the person revising the skill.
  That person writes it as a program that the skill runs, and runs the skill until it is stable.
  If Compile writes the work, the work is an operation that the skill did not run.

### Source Fingerprint

- The fingerprint of a Skill Source is the lowercase SHA-256 hex digest of its text.
  To calculate it, decode the text as UTF-8, remove a byte-order mark, change each line ending to LF, and encode the text as UTF-8 again.
  Thus the fingerprint tells the text, and not the byte values.
  Thus no person thinks that a CRLF checkout of a `SKILL.md` that did not change is a changed file.
- The compiler calculates it from the same content that it classifies.
  Thus the script records the source from which the compiler compiled it.
  If the compiler calculates it from a subsequent read, the fingerprint tells that a source is correct that the compiler did not compile.
- A Compiled Script is **stale** if it has no fingerprint, or if its fingerprint is different from the fingerprint of the current Skill Source.
  Then the compiler compiles it again.
  The Compiled Script examines this before it does a different operation.
  A stale script rejects each call, thus no caller can run it accidentally.

## 2.7 Presentation Contract

The skill compiler shows data, not a report: the Compiled Script, through its introspection metadata, and the outcome of each program.
The person or the agent that makes a text for its users from this data selects the shape and the words of that text.
This section gives the information that the data must make clear.
Thus a text that agrees with the data gives only correct information to the person who reads it.

**What the introspection metadata makes plain**

- **Each Step Action, in the sequence of the source, and no other.**
  If the metadata does not have a step, no part can show that step to a person.
  If the metadata has a step that the Skill Source does not have, that step is an operation that no person wrote.
- **A name and a description for each step.**
  If the metadata shows a step only by its identifier, a person cannot select it, because the person cannot know its operation.
- **The Action type of each step, one of the four.**
  If a caller does not know the type of a step, it cannot know which steps it can run without a person.
  It runs a Cognitive step and gets only a handoff.
  Or it runs an Interactive step before it collects the inputs, and gets only a refusal.
- **Each input variable, with its prompt text and its data type, and if it is necessary.**
  If a caller does not know the data type of a variable, it can show only a free text field for it.
  Then the caller finds a value of the incorrect type only when the step runs.

**What the outcome makes plain**

- **The outcome of a run, from its exit status only: a success, a refusal, a handoff or a stale refusal.**
  An outcome from a source that is not the run, for example new step outputs, cannot show the difference between a refusal and a handoff.
- **The cause of a refusal.**
  A refusal names the error: the missing input, the value of the incorrect type, or the identifier that names no step.
  Thus the caller can correct its request.
  A stale refusal prints no line on standard output.
  It tells on standard error that a new compilation of the script is necessary, because no request can correct it.
- **The person or the agent that must do a step that the script gives back.**
  The handoff message tells that this system cannot do the step, and that the user or an Agent must call the skill for it.

**The questions every presentation answers**

1. *Which data do the records and the outcome give when there is no result?
   Where does the system give the number of the items that it did not use?*
   The system does not use a Skill Source with no Step Action, the findings tell this, and the compiler writes no Compiled Script.
   A step with no work is a success, with the data that the step of the skill writes in that condition.
   The findings show each step that Verify did not run, with the cause.
   The Contract Checker prints the number of its checks that failed.
2. *Which programs can the caller start?
   For the programs that the caller cannot start, which is the cause?*
   The caller can start the three programs: the Compiled Script, the Source Scanner and the Contract Checker each run from a command line.
   Compile, and the part of Verify that shows the steps, are not programs.
   They need the decisions of an AI automation agent, and they start when a person sends a request for the compilation of a skill.
3. *Did a person see that the system reads each input correctly in the caller's own environment?*
   Not for each input.
   The Contract Checker runs the script only in an empty location external to the workspace, where it can find no workspace configuration.
   Only the runs that Verify requests from the workspace show the reads of a Deterministic step there.
   They show them only for the steps that Verify runs.
   The findings show a step that it did not run as not run.
4. *If the data is also available external to the system, can the system give that address?*
   Yes for the Compiled Script: 2.5 puts it adjacent to its Skill Source, and a compilation gives its path at the end.
   The step outputs are the files of the skill, at the locations where its steps write them.
   The system gives no address of its own for them.
5. *After the caller makes the number of items smaller, do the numbers in the record agree with the next step?*
   There is no number to make smaller.
   A call runs one Step Action, and the introspection metadata always lists all Step Actions, for all requests.
6. *Which limit does the system put on the number of items in one batch?
   How does the system reject a larger number, and can the result be a record that the system did not fully write?*
   There is no batch: a call runs one Step Action, and a compilation uses one Skill Source.
   Compile writes the Compiled Script fully, and a refusal or a handoff writes no data.
   A step can fail in the middle, and its step outputs can then be not complete.
   The step of the skill controls this, and the script keeps that step as it is.
7. *Which step must a caller do after the system rejects a request of the caller?*
   After a refusal, `2`, correct the item that it names, and run the step again.
   Supply the missing input, give a value of the correct type, or use an identifier that the introspection metadata gives.
   After a stale refusal, `4`, send a request for a new compilation of the script, and do not write a fingerprint into it.
   After a handoff, `3`, do that step through the skill.
8. *Which persons and programs can get the output with the default configuration?
   Who knows when that access becomes larger?*
   The output goes only as far as the step of the skill goes.
   A step writes the same files, at the same locations, in the workspace that the script finds from the working directory.

   The Source Scanner and the Contract Checker write no file that stays after them.
   The Contract Checker runs the script only in temporary locations external to the workspace.
   Only a change to the Skill Source makes the output go farther, and that change makes the script stale until the compiler compiles it again.

## 2.8 CLI

Each program is a Python script, and its caller runs it as `python <program> <arguments>`.
The command line is the only procedure through which a caller gets access to the system.
The caller gives arguments to a program, and then reads the exit status, the printed lines and the written records.
The caller does not import a program to call its functions.

Three programs do the work that a program can do.
The Compiled Script operates in the call phase, and the Source Scanner and the Contract Checker operate in the compile phase.
The request of 2.2 comes as the arguments of the Compiled Script.
The step identifier is `--step`, each input variable is an option with its name, and the request for introspection is `--export-schema`.
Each location that the Source Scanner and the Contract Checker read also comes as an argument.
The two programs use no location of their own.

If a program finds its inputs from its own location, the program stops when a person moves it to a different location.

The Compiled Script is the only exception, and only for its Skill Source.
It finds its Skill Source adjacent to the script, because the compiler compiles it there.

It finds the workspace from the working directory.
The Source Scanner and the Contract Checker read a relative location from the root of the workspace.
That root is the nearest directory, from the working directory up, that has a `config.yaml` with `skillGroups`.
This is because the steps that run them name each path from that root.
They read an absolute location as they get it, after they expand a `~` at its start.

Two rules apply to the three programs:

- **A program's name is part of its contract.**
  A procedure that runs a program finds it by its name.
  If a person gives the program a different name, each such procedure breaks, and no message tells you.
- **Each exit status names one result**, thus the person who runs a program can do the next step from the status only.
  An incorrect command can have the same code as a source that is not correct.
  Then a path with an incorrect character looks as a defect in the skill.
  A stale script can have the same code as a check that failed.
  Then a person corrects it manually, and does not compile it again.

A caller uses the Compiled Script in one of two procedures, Run a step and Introspect (2.4).
It runs a step, or it first gets the list of the steps.
A user interface makes its list of steps and its input fields from introspection.
A scheduler or an Agent finds from it which steps can run without a person, and which steps it must give back.
A person at a terminal can read it, or the help of the script, before the person selects a step.


Two decisions in the compile phase are accurate tests, and a program makes each of them, not a person who reads.
The first decision tells if the system uses a Skill Source.
The second decision tells if a Compiled Script obeys its contracts.

When a person reads, an error that is almost correct can go through.
For example, a step heading can have one incorrect character.
Or a script can print one line before its metadata, or wait for an answer, and look the same as a correct script.
Only a program can find the difference, and for the second decision it must run the script.
Each program runs from a command line, writes no file that stays after it, and does not change the directory of the skill.
If a check changes the item that it examines, it tells that an item is correct that is not there now.

- **Compiled Script**, the program `skill.py` — it calculates the results of Check freshness, Introspect and Run a step.
  It runs one Step Action at a time, or tells about all of them.
  - **Invocation** — `python skill.py --step <id> [--<name> <value> ...]` runs the one Step Action that has the identifier `<id>` (2.6).
    Each of its input variables is an option with its name.
    `python skill.py --export-schema` is introspection, and runs no logic of the work.
    The introspection option is a special option, which the help of the script does not show.
    This is because the help is text for persons, and changes with them.
  - **Standard output** — for introspection, the introspection metadata as one JSON document and no other data (2.5).
    If the script prints one log line before it, the JSON parser of each caller breaks.
    For a handoff, the handoff message (`This step is a cognitive task and cannot be processed by this system. Please have the user or Agent invoke the corresponding Skill separately.`)
  - **Exit status** — these codes:
    - `0`: success.
    - `2`: refusal, before work starts, which names the error.
      The error is a missing necessary input, a value of the incorrect type, or an identifier that names no step.
    - `3`: handoff from a Cognitive step, after the script prints the handoff message.
    - `4`: stale (2.6), in all calls, also introspection, with no line on standard output: Check freshness (2.4) stops the call.
  - **Refuses** — each call of a stale script, with `4`.
    A missing necessary input, a value of the incorrect type, and an identifier that names no Step Action, each with `2`.
- **Source Scanner**, the program `scan_source.py` — it calculates the first part of the results of Compile.
  It makes the decision if the system uses a Skill Source (2.4, 2.5).
  It also lists the items from which the compilation works.
  - **Invocation** — `python scan_source.py --file <path>`, where `--file` names the `SKILL.md` to examine, and is necessary.
  - **Standard output** — these items:
    - if the path has the shape that 2.5 accepts
    - the name of the skill
    - the fingerprint of its content (2.6)
    - the **step inventory**: the identifier, the title and the lines of each Step Action, and the programs that it runs.
      Each program has a mark that tells if it is in the directory of the skill.
    - the warnings, with which the source stays correct
    - the verdict, `valid` or `INVALID`, with each cause for a source that is not correct.
  - **Exit status** — these codes:
    - `0`: the verdict is `valid`.
    - `2`: INVALID, and the compiler must compile no script from this source.
    - `64`: no verdict, because the command was not correct, or the file is missing or the program cannot read it.
  - **Refuses** — a command that is not correct, and a file that is missing or that it cannot read, each with `64`.
- **Contract Checker**, the program `check_compiled.py` — it calculates the first part of the results of Verify.
  It examines a Compiled Script against the contracts that this document gives for it.
  It uses the script only as a caller does, and also reads its text.
  - **Invocation** — `python check_compiled.py --source <path> --script <path> [--timeout <seconds>]`.
    `--source` names the Skill Source, and `--script` names the Compiled Script from that source, and the two are necessary.
    `--timeout` is the maximum time of one run of the script, before the program thinks that the script waits for an answer.
    It is optional, and its default is 60.
  - **Standard output** — one line for each check, with a mark that tells if it passed or failed, and the data that it found.
    It also prints the Step Actions that the introspection of the script gives, and the number of checks that failed.
  - **Exit status** — these codes:
    - `0`: all checks passed.
    - `1`: one check or more failed.
    - `2`: the Skill Source is INVALID, and the program examined no other item.
    - `4`: the Compiled Script is stale (2.6), and the program examined no other item.
    - `64`: no verdict, because the command was not correct, or a file that it names is missing or the program cannot read it.
  - **Refuses** — a command that is not correct, and a file that it names that is missing or that it cannot read, each with `64`.

## 2.9 Invariants

Rules that apply in each stage, with no exception:

- **No program waits for a person.**
  Because the script is headless, it does not wait for an answer, also when a person calls it.
  A missing input is a refusal that names it, and the person supplies it and runs the step again.
  If a script waits for an answer, it stops a scheduler and does not continue, because no person is there to answer.
- **No LLM in a program.**
  Each program of the system makes its decisions only by rules that do not change.
  Thus the same inputs give the same results, and a call uses no tokens.
  A Cognitive step of a Compiled Script contains no call to an LLM: it ends in a handoff.
  Only Compile and Verify use tokens, one time for each version of a skill.
  If a program needs an LLM, it makes a decision that no person can make again.
- **Deterministic logic does not replace a Cognitive step.**
  A guess runs, tells a success and is incorrect, and no subsequent step can find the difference from a correct result.
  A handoff tells clearly who must do the work.
- **The script rejects an identifier that it does not know.**
  The script rejects a call with an identifier that agrees with no Step Action, and does not ignore it.
  If the script ignores a call, it tells a success for work that did not run.

The goals of 1.4, and the rules that keep them:

| Goal | Carried by |
|---|---|
| Behavioral equivalence | 2.4, where Run a step writes the step outputs accurately as the step of the skill writes them, and Verify shows each Deterministic step against its source; 2.6 Action Type, where the compiler calls a program that the step runs, and does not write it again |
| Double-boundary recognition | 2.1, the two dimensions; 2.6 Action Type, which puts each Step Action into one of the four Action types |
| Execution apart from interaction | 2.6 Action Type, where each value that a step gets from a person is one of its input variables; No program waits for a person, above |
| Self-describing steps | 2.5, the fields of the introspection metadata; 2.7, what the metadata makes plain |
| Traceable freshness | 2.6 Source Fingerprint; 2.4, where Check freshness is first in each call |
| Stable before compiling | 2.4, where a new compilation is the only procedure that goes back into the compile phase, and goes through the person revising the skill |
| No tokens | 2.8, where the Compiled Script calculates the results of each stage of the call phase; No LLM in a program, above |

# 3. Design — "How is the system structured?"

This chapter gives the containers of the system, the components that do the stages of 2.4, and how each component does its work.
It has no Directory Structure.
The person or the agent that runs the programs tells their locations.
Each location gets to a program as an argument, thus no part of this chapter depends on the locations.
The one location that is important, a Compiled Script adjacent to its Skill Source, is a contract, and 2.5 gives it.

It also has no Presentation Form.
A person uses no control of the system's own, because 2.8 gives the command line and the data that it gives back.
The person or the agent that shows the data selects the shape of the data that a person sees, as 2.7 tells.

## 3.1 Containers

The programs and the data files of the system, and the persons and programs that use them: the view `Containers` of `c4/workspace.dsl`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Container View: SkillCompiler"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>Caller</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>Whoever runs the two programs<br />from a command line, a person<br />or an agent that follows the<br />skill's steps.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff
    2("<div style='font-weight: bold'>Skill Source</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The SKILL.md of the skill<br />that is judged, under a<br />skills directory of the<br />workspace.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Compiled Script</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The skill.py compiled from<br />the Skill Source, which the<br />checker runs only as a caller<br />does.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>Workspace configuration</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The config.yaml with<br />skillGroups that marks the<br />root of the workspace.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 5 ["SkillCompiler"]
      style 5 fill:#ffffff,stroke:#0b4884,color:#0b4884

      6("<div style='font-weight: bold'>Python scripts</div><div style='font-size: 70%; margin-top: 0px'>[Container: Python]</div><div style='font-size: 80%; margin-top:10px'>The two programs that the<br />skill's steps run.</div>")
      style 6 fill:#438dd5,stroke:#2e6295,color:#ffffff
    end

    1-. "<div>Runs it with the path of a<br />SKILL.md</div><div style='font-size: 70%'>[Command line]</div>" .->6
    6-. "<div>Reads and judges it</div><div style='font-size: 70%'>[File read]</div>" .->2
    6-. "<div>Finds the root of the<br />workspace</div><div style='font-size: 70%'>[File read]</div>" .->4
    6-. "<div>Runs it in an empty temporary<br />directory</div><div style='font-size: 70%'>[Command line]</div>" .->3

  end
```

## 3.2 Components

The components of each container that has components.
A container with no components has no view here, for example a data file.

### Python scripts

The view `Components-scripts`.

```mermaid
graph LR
  linkStyle default fill:#ffffff

  subgraph diagram ["Component View: SkillCompiler - Python scripts"]
    style diagram fill:#ffffff,stroke:#ffffff

    1["<div style='font-weight: bold'>Caller</div><div style='font-size: 70%; margin-top: 0px'>[Person]</div><div style='font-size: 80%; margin-top:10px'>Whoever runs the two programs<br />from a command line, a person<br />or an agent that follows the<br />skill's steps.</div>"]
    style 1 fill:#08427b,stroke:#052e56,color:#ffffff

    2("<div style='font-weight: bold'>Skill Source</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The SKILL.md of the skill<br />that is judged, under a<br />skills directory of the<br />workspace.</div>")
    style 2 fill:#999999,stroke:#6b6b6b,color:#ffffff
    3("<div style='font-weight: bold'>Compiled Script</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The skill.py compiled from<br />the Skill Source, which the<br />checker runs only as a caller<br />does.</div>")
    style 3 fill:#999999,stroke:#6b6b6b,color:#ffffff
    4("<div style='font-weight: bold'>Workspace configuration</div><div style='font-size: 70%; margin-top: 0px'>[Software System]</div><div style='font-size: 80%; margin-top:10px'>The config.yaml with<br />skillGroups that marks the<br />root of the workspace.</div>")
    style 4 fill:#999999,stroke:#6b6b6b,color:#ffffff

    subgraph 5 ["SkillCompiler"]
      style 5 fill:#ffffff,stroke:#0b4884,color:#0b4884

      subgraph 6 ["Python scripts"]
        style 6 fill:#ffffff,stroke:#2e6295,color:#2e6295

        7("<div style='font-weight: bold'>Source Scanner</div><div style='font-size: 70%; margin-top: 0px'>[Component: Python]</div><div style='font-size: 80%; margin-top:10px'>Validates a SKILL.md and<br />prints its step inventory and<br />fingerprint.</div>")
        style 7 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
        8("<div style='font-weight: bold'>Contract Checker</div><div style='font-size: 70%; margin-top: 0px'>[Component: Python]</div><div style='font-size: 80%; margin-top:10px'>Checks a compiled skill.py<br />against its contracts by<br />running it as a caller does.</div>")
        style 8 fill:#85bbf0,stroke:#5d82a8,color:#ffffff
      end

    end

    1-. "<div>Runs it with a SKILL.md and<br />its skill.py</div><div style='font-size: 70%'>[Command line]</div>" .->8
    7-. "<div>Reads and judges it</div><div style='font-size: 70%'>[File read]</div>" .->2
    7-. "<div>Finds the root of the<br />workspace</div><div style='font-size: 70%'>[File read]</div>" .->4
    8-. "<div>Loads it to judge the Skill<br />Source</div><div style='font-size: 70%'>[Python import]</div>" .->7
    8-. "<div>Runs it in an empty temporary<br />directory</div><div style='font-size: 70%'>[Command line]</div>" .->3
    8-. "<div>Judges it by the Source<br />Scanner's procedure</div><div style='font-size: 70%'>[File read]</div>" .->2
    8-. "<div>Finds the root of the<br />workspace</div><div style='font-size: 70%'>[File read]</div>" .->4
    1-. "<div>Runs it with the path of a<br />SKILL.md</div><div style='font-size: 70%'>[Command line]</div>" .->7

  end
```

## 3.3 Core Component Responsibilities

One list item for each component, with its file, the view of 3.2 that shows it, its one task and its boundary.
These are each component that 2.8 names, and each component that no item external to the system calls.
A change that goes across the boundary is a change to two components.
One of the components does each stage of 2.4.
If no component does a stage, no person wrote the code for that activity.

- **Source Scanner**, the file `scripts/scan_source.py` — the program of 2.8 that does Validate, the first part of Compile, and that is in the view `Components-scripts`.
  Its one task: to make the decision if the system uses a Skill Source, and to list the items from which the compilation works.
  These items are the Step Actions, the programs that each step runs, and the fingerprint.
  Its boundary: it changes no data, and the Compiler classifies the steps.
- **Contract Checker**, the file `scripts/check_compiled.py` — the program of 2.8 that does Check contracts, the first part of Verify, and that is in the view `Components-scripts`.
  Its one task: each check of a Compiled Script that a program can do.
  It runs the script only as a caller does, and reads its text.
  Its boundary: it runs no work of the skill in a Deterministic step, because the Compiler shows the steps.
  It does not change the directory of the skill or the workspace.

How the components interact: the Contract Checker loads the procedure of the Source Scanner, and examines a Skill Source with it.
Thus the two programs always agree about a source and its fingerprint.
The two programs do not call each other from a command line.
The two roles that 2.4 names do the remaining part of each stage, external to the system:
- The **Compiler** is the AI automation agent of 1.1 that compiles.
  It does the remaining part of Compile, which is Classify and Write, and of Verify, which is Prove the steps.
  It follows the compile SOP.

  For all procedures that it follows, it makes the Compiled Script from the rules of this document.
  It gives the decisions that a program can make to the Source Scanner and the Contract Checker.
  It does not edit a Skill Source.
  It does not make the decision without a person if work is core work or a chore.
- The **Compiled Script** of 2.2 does Check freshness, Introspect and Run a step, at each call.
  2.8 and 2.6 Source Fingerprint give its contract.
  The Compiler runs it only as a caller does.

## 3.4 Execution Flow

For each program of 3.3, how it does its work at run time.
Give its steps in their sequence, with the names that the code gives them.
Also give each branch, each retry and the parallel work.
Also give each sequence that the program selects, and that the data does not cause.
The sequence of the calls of each command of 2.8 is a dynamic view of `c4/workspace.dsl`.
This section refers to the rules of chapter 2, and does not give them again.

| Command of 2.8 | Dynamic view |
|---|---|
| `python scan_source.py --file <path>` | `Dynamic-scanSource-file` |
| `python check_compiled.py --source <path> --script <path>` | `Dynamic-checkCompiled-check` |
The Source Scanner and the Contract Checker do not wait for an answer while they run.
Each of them selects its exit status only from the data that it found.

### Source Scanner

1. It reads the file as text one time, and calculates the fingerprint from that same text.
   Thus the fingerprint tells the text that it examined.
2. It examines the shape of the path: a file with the name `SKILL.md`, in a directory with a parent that has the name `skills`.
3. It reads the name of the skill from the frontmatter, when there is one.
   It tells about a frontmatter that it cannot parse.
4. It finds each heading that is not in a fenced block.
   The first heading with the text `Workflow`, at all levels, is the Workflow section.
   That section ends at the next heading of the same level or of a higher level.
5. In that section, each heading of the shape `Step N` is a Step Action.
   That shape is a number, followed by the end of the heading, a space, or a dash or a `:` before its title.
   Its identifier is the number without a zero at the start.
   Its lines go to the next heading of its level or of a higher level.
   A heading that only starts as a step heading, for example `Step 1.5` or `Step 2a`, is a warning, not a Step Action.
6. For each Step Action, it collects the programs that the step runs.
   A program is each file name with a program extension in the inline code or the fenced blocks of the step.
   It collects them in the sequence where they first occur.

   The extensions are `.py`, `.js`, `.mjs`, `.cjs`, `.ts`, `.sh`, `.ps1`, `.cmd` and `.bat`.
   It marks a program as in the directory of the skill when a file with that name is below that directory.
   It does not look in directories that tools make.
   It also collects a name that the step only names, and does not run.
   Classify makes the decision about which names the step runs.
7. Its verdict is INVALID in these conditions:
   - the shape of the path is incorrect
   - there is no Workflow section, or no Step Action in it
   - two Step Actions have the same identifier.

   If not, its verdict is `valid`.
   Steps in an incorrect sequence and numbers that are missing are warnings.

### Contract Checker

1. It examines the Skill Source again with the procedure of the Source Scanner.
   Thus the two programs always agree about a source and its fingerprint.
   An INVALID source stops the check there.
2. It reads the text of the Compiled Script, and does not run it.
   First it examines the recorded fingerprint.
   If the fingerprint is missing, or is different from the fingerprint of the Skill Source, the check stops because the script is stale.
   Then it examines the recorded compilation time.
   It also examines each rule about the code of the script that its text, or the interpreter that runs it, can show.
3. It runs the script only as a caller does, and each run has the time limit.
   First it runs the help and the introspection of the script.

   Then, with the introspection metadata, it runs each Cognitive step as a call of its own, and each Interactive step without its necessary inputs.
   It also runs an identifier that names no step.
   It compares the metadata with the step inventory.
   Each step of the source must be there, as one unit or divided, but not the two.
   There must be no step that the source does not have, and the steps must be in the sequence of the source.

   Each program in the directory of the skill that a Deterministic step runs must have its name in the text of the script.
   It does not examine a name with no file in the directory of the skill.
   This is because such a name is frequently only a name that the step gives.
   After the runs, the location where they ran must stay empty.
4. It copies the directory of the skill to a second temporary location, and changes the `SKILL.md` of the copy.
   Then it runs the script in the copy two times, for its introspection and for its first step.
   Each run must stop as stale, with no line on standard output.
   The two runs occur in an empty location of their own, which must stay empty after them.
   The directory of the copy must not change, but for its `SKILL.md`.
   The program does not touch the directory of the skill.
5. It compares the directory of the skill with its state before the first run: the directory must not change.

# 4. Coding — "How should the code be written?"

This chapter keeps the quality of the code high, and keeps the operation of the programs the same on each platform.
It gives these items:

- the rules that the code obeys
- the tools that the code can use
- how the code stays safe
- how a person shows that the programs obey each rule
- the problems that stay.

## 4.1 Key Development Guidelines

- **Strictly Headless** — in `skill.py`, do not call `input()`, `click.prompt()` or a different function that waits for a person (2.9).
  Each input variable comes as a command-line option.
  A credential is the only exception: the script reads it from the environment variable or the key store from which the Skill Source reads it.

## 4.2 Implementation Guidelines and Tools

- Use Python 3.10 or a subsequent version, from the `.venv` of the workspace.
- `click`, which makes the command-line interface of the Compiled Script, and `PyYAML`, with which the Source Scanner reads a frontmatter.
- A type hint on each function.
- The programs read each file as UTF-8, and remove a byte-order mark.
- For the Compiled Script, `skill.py`:
  - Give the option of each input variable the `click` parameter type that agrees with its declared `type`.
    These are `click.Path` for `path`, and `str`, `int`, `float` and `bool` for the other types.
    Thus the script rejects a value of the incorrect type before it does work.
  - Declare `--export-schema` with `hidden=True`.
    When a caller gives it, print the metadata (2.5) with the Python function `json.dumps()`, then call `sys.exit(0)`.
  - Write `SOURCE_SHA256`, `COMPILED_AT` and the module docstring as 2.5 gives them.
  - Find the workspace from the current working directory, where the workspace configuration file is.
    Do not find it from the location of the file of the script.

## 4.3 Safety and Robustness

- **Refusals come from `click`** — `click` rejects a missing necessary option, a value that its parameter type rejects, and an identifier that names no step.
  The script raises the last one as `click.BadParameter`.
  Each refusal stops the script with the status of `click` for an incorrect command, 2, the refusal status of 2.8, before work starts.

## 4.4 Verification Obligations


Each rule that this document gives, how a person shows that the rule is correct, and who shows it.
Each component of 3.3 is in one row or more.
This is necessary because no person can show that a component operates correctly if no row shows it.
To show that a rule is correct, a person must see the system do the operation that the rule tells.
It is not sufficient to read the code that must do that operation.

This table is the location where the rules of the previous chapters end.
A rule with no row here, or with a row that has *not verified*, stays correct only until a person breaks it.
That is the same as a rule that no person wrote.

| Claim | Rule | Proven by | Performed by |
|---|---|---|---|
| A source that the system does not use gets no script | 2.4, 2.8 | the verdict about the format, before the compiler classifies a step; an `INVALID` verdict stops the run | Source Scanner |
| Each Step Action has one identifier, from its `Step N` heading | 2.6 | a number that occurs two times gives an `INVALID` verdict | Source Scanner |
| The compiler compiles a stale script again, and no person uses it | 2.6, 2.8 | the recorded fingerprint against the current Skill Source, before each other check | Contract Checker |
| A stale script rejects each call | 2.6, 2.8, 3.4 | the script runs from a copy of its directory with a changed `SKILL.md`; it stops with code 4 and prints no line to standard output, for introspection and for a run | Contract Checker |
| No program waits for a person | 2.9, 4.1 | the text of the script has no call that waits for input, and each run gets no input and a time limit | Contract Checker |
| Python 3.10+, `click` and a type hint on each function | 4.2 | the interpreter, and the text of the script | Contract Checker |
| Introspection is not in the help, and prints one JSON document in the schema format | 2.5, 2.8 | `--help` lists `--step` but not the flag; the output of the flag is one document that a parser can read, with each necessary key, Action type and argument `type` | Contract Checker |
| The metadata lists each Step Action, in the sequence of the source, and no other | 2.5 | its identifiers against the identifiers of the Skill Source | Contract Checker |
| The inputs agree with the Action type | 2.6 | no Deterministic Automated step needs an input; each Deterministic Interactive step has one | Contract Checker |
| A Cognitive step gives a handoff | 2.8, 2.9 | each one, when it runs as a call of its own, prints the handoff message and stops with the handoff code | Contract Checker |
| The script rejects a missing input before it does work | 2.8, 4.3 | each Interactive step, when it runs without its necessary inputs, names the missing input and stops with the refusal status | Contract Checker |
| The script rejects an identifier that names no step | 2.8, 2.9 | a run with such an identifier stops with the refusal status | Contract Checker |
| Introspection and refusals write no data | 2.4, 2.8 | each run occurs in an empty location external to the workspace, which stays empty after each run; the directory of the skill does not change, and the stale copy changes only in its `SKILL.md` | Contract Checker |
| A Deterministic step writes the same data as the step of the skill | 1.4, 2.4 | the step runs one time from the workspace, on an input that changes no data that other runs also use; the Compiler compares its result with the output that its source step tells | Compiler: it sees the result, then makes a decision |
| A step that runs as a call of its own finds the previous work in the data that the previous steps kept | 2.4 | each step of that run is a call of its own | Compiler |
| A Deterministic step that runs a program calls it, and does not write it again | 2.6 | each program in the directory of the skill that a Deterministic step of the Skill Source runs has its name in the text of the Compiled Script; no part examines a program at a different location | Contract Checker |
| Core work with no program stops the compilation | 2.6 | the Compiler shows each Deterministic step with work that runs no program to a person before it writes, and records the decision in the Compiled Script | Compiler: a person makes the decision |
| The Source Scanner and the Contract Checker obey their command-line contracts | 2.8 | — | *not verified* |
| The Action type of each step is correct | 2.6 | the Compiler shows the classification to a person before it writes code; no check shows it | *not verified* |
| A Cognitive step contains no call to an LLM | 2.9 | — | *not verified* |
| The script does not get a credential from the command line | 2.4, 4.1 | — | *not verified* |
| The script finds the workspace from the working directory | 2.4, 4.2 | — | *not verified*: a script that finds its workspace from its own location obeys each check when the two locations are the same |
| The `click` type of each input agrees with its declared `type` | 4.2 | — | *not verified* |
| The module docstring starts with the description and lists each Step Action | 2.5 | — | *not verified* |
| No person edits the Compiled Script manually | 2.4 | — | *not verified*: the fingerprint is of the Skill Source, not of the script |


**The rows not verified** are the checks that a person or an agent must write.
A program can do all but one of them.

It can read the text of the script to find an LLM client, or an option that gets a credential.
It can also find a path from the location of the script in that text.
It can also find an option type that is different from the declared type, or a docstring that does not start with the description.
It can also run the Source Scanner and the Contract Checker on sources and scripts of all types, and record a fingerprint of the script.
The classification is the exception: it is a decision, and stays a decision.
The Compiler shows it before it writes code, thus a person can correct it.

## 4.5 Defects

Each location where the programs do an operation that chapter 2 tells them not to do.
Give each one with the location where a person saw it, and the problems that it causes:

None known.
