# write-note-new-files

> [DFD.md](../../references/DFD.md)  `2026-11-26`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-11-29`  `09d3f11aa502`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-29`  `3896781eec79`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-29`  `d13d8c3e4c77`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-30`  `87ac3bd7f52c`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-30`  `896c1f1afaa3`

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.

The paths in the diagrams are short: `write-note-new-files/` is `skill-groups/common/skills/write-note-new-files/`, and `common/` is `skill-groups/common/`.
`wiki/` is `{llmWikiDir}/`, the Obsidian vault that `config.yaml` gives.
`notes/` is `{noteDir}/`, the directory of the daily notes: the `noteDir` of `config.yaml`, or `wiki/write-note/` when `config.yaml` has no `noteDir`.

# Overview

The write-note-new-files skill writes the "New Notes" section of the daily note.
It reads the list of the new files from the data file of the Obsidian plugin for recently added files.
Use it to put a link to each new note of the wiki into the daily note of the day.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | finds the data file, the date and the Forge name | config.yaml, the prompt |  |
| Step 1 - Read newFiles | reads the list of the new files | the data file |  |
| Step 2 - Write the "New Notes" Section | writes a link to each new file into the daily note | the daily note, the wiki | the daily note |

# When the Skill Runs

## Dataflow

It is a DFD in the notation of [DFD.md](../../references/DFD.md).
It also shows a step that reads the data that a subsequent step writes.

The name of each step is the same as its heading, with its number.
Thus, the person or the agent that reads the document knows which step a box identifies.

```mermaid
flowchart TB
    USER{{"User"}}
    PROMPT>"Prompt"]
    CONFIG[/"config.yaml"/]
    DATAJSON[/"Recently-added-files data: wiki/.obsidian/plugins/recently-added-files/data.json"/]
    VAULT[/"Wiki files: wiki/**/*.md"/]
    DAILY[("Daily note: notes/note-yyMMdd-day.md")]
    INPUTS>"Data file path, date, time and Forge name"]
    NEWFILES>"New files that exist"]

    USER --> PROMPT
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    DATAJSON --> S0
    S0 --> INPUTS
    INPUTS --> S1(["Step 1 - Read newFiles"])
    DATAJSON --> S1
    VAULT --> S1
    S1 --> NEWFILES
    NEWFILES --> USER
    NEWFILES --> S2(["Step 2 - Write the &quot;New Notes&quot; Section"])
    INPUTS --> S2
    VAULT --> S2
    S2 <--> DAILY
    S2 --> USER
    S0 --> USER

    linkStyle 0,1,4,6,8,10,11,13 stroke:#2563eb,stroke-width:2.5px
```

How to read the diagram:

- A parallelogram is an external input, a flag is one-run data, and a cylinder is a record.
  The data file of the Obsidian plugin and the wiki files are external inputs: the skill only reads them.
  The record is the daily note, which Step 2 makes when it is not there.
  Each step also updates the run record, and the diagram does not show this record.
  A rounded box is a step.
- A hexagon is a role external to the skill: the user, who supplies the prompt and reads the list of Step 1 and the section of Step 2.
  When the prompt has a `tags:` line, Step 0 tells the user that the skill does not support tags.
- A solid arrow moves data, in the direction in which the data moves.
  A two-headed arrow is data that one step reads and also writes: Step 2 reads the daily note when it is there, and makes or merges its New Notes section.
  Step 0 reads the data file only to make sure that it exists.
  Step 1 reads the wiki files to keep only the entries that exist, and Step 2 reads them to count the files of each basename.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  All the other arrows are black.
  Examples are `config.yaml` and the wiki files, which only select the form of each link.
- The skill writes no step file.
  The agent keeps the inputs of Step 0 and the list of Step 1 during the run, thus the diagram shows them as one-run data.

## Step Purposes

- Step 0 - Warmup
  It finds the data file and the date before the skill reads the list, thus a missing data file stops the run with no change.
- Step 1 - Read newFiles
  It makes the list of the new files that exist, without the daily note itself, and shows it before a file changes; an empty list stops the run before the skill makes a daily note.
- Step 2 - Write the "New Notes" Section
  It is the only step that changes a file: it makes or merges the New Notes section, and selects the form of the link of each file only when it writes the link.

## Files Each Step Uses

**No step runs a script: Step 0, Step 1 and Step 2 do not**, because each step reads a short list or a Markdown note that a person also changes, and merges lines by their meaning, such as a wikilink and a Markdown link to the same file.
Step 2 runs `common/scripts/obsidian_link.py` only to get the cross-vault link of a file, when the daily note is not in `wiki/`.
Each step also runs the step saver, `common/scripts/save_step.py`, but only to record the run.
A program does this fixed write.

```
Step 0 - Warmup
  reads   config.yaml: llmWikiDir, noteDir, skillGroups
  reads   the name of the root directory of the workspace: the Forge name
  reads   the prompt: the path of the data file and the date, when it gives them
  checks  that wiki/.obsidian/plugins/recently-added-files/data.json, or the path of the prompt, exists

Step 1 - Read newFiles
  reads   the data file: recentFiles.newFiles
  checks  that wiki/<path> of each entry exists

Step 2 - Write the "New Notes" Section
  reads   the daily note, when it is there: its header and its New Notes section
  reads   wiki/**/<basename>.md: how many files have the basename of each entry
  runs    common/scripts/obsidian_link.py, when the daily note is not in wiki/: the cross-vault link of each entry
  writes  the daily note: its header and the New Notes section
```

No run reads this README.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

```
write-note-new-files/SKILL.md
 ├─⇄ write-note-new-files/README.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─▶ common/skills/write-note/SKILL.md: the header of a daily note and its ## <N>. <Title> sections,
 │     which Step 2 writes
 ├─▶ the recently-added-files plugin of Obsidian: the shape of its data.json, which Step 1 reads
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/scripts/obsidian_link.py: the cross-vault links, when noteDir is not in wiki/
 ├─▶ common/rules/run-data-rules.md: the Run Number and the run record of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py

write-note-new-files/README.md
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ the New Notes sections of the daily notes that earlier runs wrote:
      a change to the form of a Note: line leaves them in the old form,
      for example the Tags: lines and the Tags field that the runs before Task 149 wrote
```

After a change, do the checks that apply to it:

- `run_skill_checks.py write-note-new-files`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `/check-skill write-note-new-files`: each check shows no problem, or you make a decision about each result.
- Make a vault in the temporary directory of the system, with a `data.json` that lists three files, two of them with the same basename, and run the skill two times, the second time with a `tags:` line.
  Make sure that the first file gets a wikilink, the two others a Markdown link, that the second run adds no line and tells the user that tags are not supported, and that the daily note itself is not in the section.

# Tracked Dependencies

To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

```
write-note-new-files/README.md
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
```

When `depends_on.py check` shows a file as CHANGED, make SKILL.md and this README.md agree with the change.
Then record the file again with `depends_on.py record`.
