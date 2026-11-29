# ask-note

> [DFD.md](../../references/DFD.md)  `2026-11-26`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-11-29`  `09d3f11aa502`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-29`  `3896781eec79`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-29`  `d13d8c3e4c77`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-28`  `ac5c25d06a01`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-28`  `d286787c0562`

This README.md tells about the parts of the ask-note skill, and about the files that its [SKILL.md](SKILL.md) depends on.
Each time a skill runs, it reads all of its SKILL.md.
Thus, the parts that a run does not need are in this README.md.
SKILL.md does not have a link to this README.md, thus no run reads it.

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.
[skill-writing.md](../../rules/skill-writing.md) tells how to write the steps of a skill.

The paths in the diagrams are short: `ask-note/` is `skill-groups/common/skills/ask-note/`, and `common/` is `skill-groups/common/`.
`wiki/` is `{llmWikiDir}/`, the Obsidian vault that `config.yaml` gives.

# Overview

The ask-note skill answers a question from the notes in one directory of the Obsidian vault.
Use it when the answer is in the notes, and you must know which note gives each fact.
It finds the sections that contain the Search Terms, answers only from them, and then shows an Evidence Table.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.
The table also gives the task of each step, and the data that it reads and writes:

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | finds the Notes Dir and the Question | config.yaml, the prompt | the Notes Dir, the Question |
| Step 1 - Derive the Search Terms | finds the words of the Question and the words that the notes use | the Question | the Search Terms |
| Step 2 - Scan the notes for the Search Terms | finds each section that contains a Search Term | the notes, the Search Terms | the JSON of the Hits |
| Step 3 - Read the Hits and answer the Question | reads the Hits, and answers only from them | the JSON of Step 2 | the answer |
| Step 4 - Display the Evidence Table | shows the note, section, lines and date of each fact | the JSON of Step 2 | the Evidence Table |

The files in the directory of the skill that a step uses, other than SKILL.md:

- `scripts/search_notes.py` — finds the sections of the notes that contain the Search Terms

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
    NOTES[/"Notes Dir: wiki/notesDir/*.md"/]
    INPUTS>"Notes Dir and Question"]
    TERMS>"Search Terms"]
    HITS>"Hits: the JSON of search_notes.py"]
    ANSWER>"Answer, Coverage line and Surviving Hits"]
    TABLE>"Evidence Table"]

    USER --> PROMPT
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    NOTES --> S0
    USER --> S0
    S0 --> INPUTS
    INPUTS --> S1(["Step 1 - Derive the Search Terms"])
    S1 --> TERMS
    TERMS --> USER
    TERMS --> S2(["Step 2 - Scan the notes for the Search Terms"])
    INPUTS --> S2
    NOTES --> S2
    S2 --> HITS
    HITS --> USER
    S2 -.-> S1
    HITS --> S3(["Step 3 - Read the Hits and answer the Question"])
    INPUTS --> S3
    S3 --> ANSWER
    ANSWER --> USER
    ANSWER --> S4(["Step 4 - Display the Evidence Table"])
    HITS --> S4
    INPUTS --> S4
    S4 --> TABLE
    TABLE --> USER
```

How to read the diagram:

- A parallelogram is an external input, a flag is one-run data, and a cylinder is a record.
  The notes of the Notes Dir are an external input: the skill only reads them, and never changes a note.
  The skill writes no record but the run record, and the diagram does not show the run record.
  Each step adds its time and its AI model to it.
  A rounded box is a step.
- A hexagon is a role external to the skill: the user, who supplies the prompt, reads the Search Terms, the totals of the scan, the answer and the Evidence Table.
  The user also supplies the Question in Step 0 when the prompt has none.
- A solid arrow moves data, in the direction in which the data moves.
  A dotted arrow moves no data: it is a sequence.
  When the scan finds no Hit, Step 2 goes back to Step 1 one time for broader Search Terms.
  Step 0 reads the Notes Dir to make sure that it exists and to count its notes.
- No arrow is blue, because no data goes into a record that the diagram shows.
  The data of each step stays in the conversation as one-run data, and the skill writes no step file.

## Step Purposes

Each step, with the same name as its heading in SKILL.md, and its Purpose: the cause to have this step.

- Step 0 - Warmup
  It settles what the run reads and what it is being asked, thus no later step has to guess either.
- Step 1 - Derive the Search Terms
  Notes are written in their author's words, not the words of the question, thus the gap between the two is closed before anything is scanned: a term never tried cannot be told apart from a term that matched nothing.
- Step 2 - Scan the notes for the Search Terms
  Turning a term list into the exact set of sections that carry them is mechanical and total, and it is the part that eyes skip: a section missed here is invisible to every step after it.
- Step 3 - Read the Hits and answer the Question
  A Hit is only a section that contains a word, and the difference between that and a section that answers the question is the whole reading that this skill exists to do.
- Step 4 - Display the Evidence Table
  An answer taken from a vault can be checked only if each part names the note that it came from, and showing what was rejected stops a confident answer from hiding how thin its evidence was.

## Files Each Step Uses

This README.md tells one time how the skill obeys the "scripted-versus-not" rule of skill-writing.md:
**Step 2 and Step 4 run a script, and Step 0, Step 1 and Step 3 do not**, because choosing the words to look for, judging which Hits bear on the Question and writing the answer are readings of meaning, while scanning a directory of notes for a fixed set of strings, and making the `obsidian://` link of a note, are not.
Each step also runs the step saver, `common/scripts/save_step.py`, but only to record the run.
A program does this fixed write.

```
Step 0 - Warmup
  reads   config.yaml: llmWikiDir, skillGroups
  reads   the prompt: the Notes Dir, when it names one, and the Question
  checks  that these exist:
          ask-note/scripts/search_notes.py
  checks  that wiki/<notesDir>/ exists, and counts its .md files

Step 1 - Derive the Search Terms
  reads   the Question

Step 2 - Scan the notes for the Search Terms
  runs    search_notes.py --notes-dir --terms
          ├─ reads each .md directly in wiki/<notesDir>/: its sections, and its Date header or name
          └─ writes the JSON of the totals and the Hits to stdout, and no file

Step 3 - Read the Hits and answer the Question
  reads   the JSON of Step 2: the body of each Hit

Step 4 - Display the Evidence Table
  reads   the JSON of Step 2: the note, section, lines and date of each Surviving Hit,
          and the Search Terms that matched nothing
  runs    common/scripts/obsidian_link.py, once for each Surviving Hit: the link of its note
```

No run reads this README.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

```
ask-note/SKILL.md
 ├─⇄ ask-note/README.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ ask-note/scripts/search_notes.py
 │     what Step 2 says the script does, its --notes-dir and --terms, and the keys of its JSON
 │     (note, date, section, heading, startLine, endLine, matchedTerms, body), which Steps 3 and 4 read
 │     └─⇄ ask-note/scripts/test_search_notes.py: the cases that examine the script
 ├─▶ common/skills/write-note/SKILL.md: the ## sections and the Date header of the daily notes,
 │     the default Notes Dir, which the script splits and dates
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/run-data-rules.md: the Run Number and the run record of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py

ask-note/README.md
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates
```

After a change, do the checks that apply to it:

- `run_skill_checks.py ask-note`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `/check-skill ask-note`: each check shows no problem, or you make a decision about each result.

# Tracked Dependencies

A header quote gives the files that a file depends on.
`depends_on.py check` tells which of these files changed after `depends_on.py record` recorded them.
To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

```
ask-note/README.md
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
```

If `depends_on.py check` shows one of these files as CHANGED, read the change.
Make SKILL.md and this README.md agree with it, and then record it again with `depends_on.py record`.
