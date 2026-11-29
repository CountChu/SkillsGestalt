# write-note

> [DFD.md](../../references/DFD.md)  `2026-11-26`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-11-29`  `09d3f11aa502`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-29`  `3896781eec79`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-29`  `d13d8c3e4c77`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-28`  `ac5c25d06a01`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-28`  `d286787c0562`

This README.md tells about the parts of the write-note skill, and about the files that its [SKILL.md](SKILL.md) depends on.
Each time a skill runs, it reads all of its SKILL.md.
Thus, the parts that a run does not need are in this README.md.
SKILL.md does not have a link to this README.md, thus no run reads it.

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.
[skill-writing.md](../../rules/skill-writing.md) tells how to write the steps of a skill.

The paths in the diagrams are short: `write-note/` is `skill-groups/common/skills/write-note/`, and `common/` is `skill-groups/common/`.
`wiki/` is `{llmWikiDir}/`, the Obsidian vault that `config.yaml` gives.

# Overview

The write-note skill makes the daily note in `wiki/write-note/`, or adds a section to it.
Use it to record a note of the day.
It translates text that is not English into English.
It gets the title of each Azure DevOps item that the note links to.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.
The table also gives the task of each step, and the data that it reads and writes:

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | finds the date, the source, the body and the note reference | config.yaml, the prompt, the referenced note | wiki/write-note/, when it is not there |
| Step 1 - Create or Append Note File | makes the daily note, or adds a section to it | the daily note, Azure DevOps | the daily note |

The files in the directory of the skill that a step uses, other than SKILL.md:

- `scripts/gate.py` — stops a run in Step 0 when `llmWikiDir` or the referenced note is not there, and warns about a `tags:` line

"Step Purposes" gives the cause of each step, and "Files Each Step Uses" gives each file that each step uses.

# When the Skill Runs

## Dataflow

This section shows how a run changes its prompt into its outputs.
It shows each step of the Workflow in [SKILL.md](SKILL.md), and the data that each step reads and writes.
It is a DFD in the notation of [DFD.md](../../references/DFD.md).
The steps of SKILL.md tell which data each step reads and writes, and the diagram shows this data.
Thus, the diagram immediately shows a record with more than one writer, and data that has no source.
It also shows a step that reads the data that a subsequent step writes.

The name of each step is the same as its heading, with its number.
Thus, the person or the agent that reads the document knows which step a box identifies.
The diagram shows only the data that a step reads or writes when it runs.
It does not show a document that a step only refers to.

```mermaid
flowchart TB
    USER{{"User"}}
    PROMPT>"Prompt"]
    CONFIG[/"config.yaml"/]
    VAULT[/"Wiki files: wiki/**/*.md"/]
    ADO[/"Azure DevOps: the titles of work items, builds and pull requests"/]
    DAILY[("Daily note: wiki/write-note/note-yyMMdd-day.md")]
    INPUTS>"Date, source, body, note reference, time and Forge name"]

    USER --> PROMPT
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    VAULT --> S0
    USER --> S0
    S0 --> INPUTS
    INPUTS --> S1(["Step 1 - Create or Append Note File"])
    ADO --> S1
    S1 <--> DAILY
    S1 --> USER
    S0 --> USER

    linkStyle 0,1,3,4,5,6,7,8 stroke:#2563eb,stroke-width:2.5px
```

How to read the diagram:

- A parallelogram is an external input, a flag is one-run data, and a cylinder is a record.
  The wiki files and the titles in Azure DevOps are external inputs: the skill only reads them.
  The record is the daily note, which Step 1 makes when it is not there.
  Each step also updates the run record, and the diagram does not show this record.
  A rounded box is a step.
- A hexagon is a role external to the skill: the user, who supplies the prompt and reads the new section.
  The user also supplies the body when the prompt has none, in Step 0.
  When the prompt has a `tags:` line, Step 0 tells the user that the skill does not support tags.
- A solid arrow moves data, in the direction in which the data moves.
  A two-headed arrow is data that one step reads and also writes: Step 1 reads the daily note when it is there, keeps its Created field and its sections, and adds a section.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  The path of the referenced note goes into the `Note:` line, thus the arrow from the wiki files is blue.
  The titles of Azure DevOps go into the text of the links.
  All the other arrows are black.
  Data that only controls how a step operates has a black arrow, although that step writes a record.
  An example is `config.yaml`.
- The skill writes no step file.
  The agent keeps the inputs of Step 0 during the run, thus the diagram shows them as one-run data.

## Step Purposes

Each step, with the same name as its heading in SKILL.md, and its Purpose: the cause to have this step.

- Step 0 - Warmup
  It checks the note reference before a file changes, thus a note that does not exist stops the run with no change.
- Step 1 - Create or Append Note File
  It is the only step that writes, and it writes the translated text and the links of one section together, thus a run adds one complete section or nothing.

## Files Each Step Uses

This README.md tells one time how the skill obeys the "scripted-versus-not" rule of skill-writing.md:
**Step 0 runs a script, the Gate, and Step 1 does not**, because Step 1 translates the text, writes a heading that summarizes it and finds the text of each link, while examining `llmWikiDir`, the referenced note and a `tags:` line is a fixed check.
Each step also runs the step saver, `common/scripts/save_step.py`, but only to record the run.
A program does this fixed write.

```
Step 0 - Warmup
  reads   config.yaml: llmWikiDir, skillGroups
  reads   the name of the root directory of the workspace: the Forge name
  reads   the prompt: the date, the source, the body and the note reference
  runs    write-note/scripts/gate.py: llmWikiDir, the note reference and a tags: line, as gate.md gives them
          └─ reads wiki/write-note/<name>.md, or else wiki/**/<name>.md: the note reference
  writes  wiki/write-note/, when the directory is not there

Step 1 - Create or Append Note File
  reads   the daily note, when it is there: its header and the number of its sections
  reads   Azure DevOps: the title of each work item, build or pull request that a URL names
  writes  the daily note: its header, a new section and its Note: line
```

No run reads this README.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

```
write-note/SKILL.md
 ├─⇄ write-note/README.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ write-note/scripts/gate.py, gate.md and gate-tw.md
 │     what Step 0 says the Gate does, its rules and their messages, and its exit codes
 │     └─⇄ write-note/scripts/test_gate.py: the cases that examine the script
 ├─⇄ common/skills/write-note-new-files: it reads and writes
 │     the daily note in the format that Step 1 gives (its header, its ## <N>. <Title> sections,
 │     its Note: lines): a change to the format changes it too
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/run-data-rules.md: the Run Number and the run record of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py

write-note/README.md
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ the daily notes that earlier runs wrote: a change to the format leaves them in the old format,
       for example the Tags: lines and the Tags field that the runs before Task 149 wrote
```

After a change, do the checks that apply to it:

- `run_skill_checks.py write-note`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `/check-skill write-note`: each check shows no problem, or you make a decision about each result.
- Make a vault in the temporary directory of the system, with one note to refer to, and run the skill two times for one date, with a Chinese body, a `tags:` line and a `notes:` line.
  Make sure that the second run adds section 2 and keeps the Created field, and that each run tells the user that tags are not supported and writes no `Tags:` line.

# Tracked Dependencies

A header quote gives the files that a file depends on.
`depends_on.py check` tells which of these files changed after `depends_on.py record` recorded them.
To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

```
write-note/README.md
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
```

If `depends_on.py check` shows one of these files as CHANGED, read the change.
Make SKILL.md and this README.md agree with it, and then record it again with `depends_on.py record`.
