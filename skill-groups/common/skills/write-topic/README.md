# write-topic

> [DFD.md](../../references/DFD.md)  `2026-12-13`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-12-13`  `686e306bbbe6`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-12-13`  `d74f1255724a`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-12-13`  `52daef7b135d`
> [task-rules.md](../../rules/task-rules.md)  `2026-12-13`  `5b3e1ce1d776`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-12-13`  `5d634f8d8ce5`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-12-13`  `1165b61c83fa`

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.

The paths in the diagrams are short: `write-topic/` is `skill-groups/common/skills/write-topic/`, and `common/` is `skill-groups/common/`.
`wiki/` is `{llmWikiDir}/`, the Obsidian vault that `config.yaml` gives, and `WD/` is the Working Dir of a run, `checkpoints/write-topic/{yymmdd}.{N}/`.

# Overview

The write-topic skill makes a topic file in `wiki/write-topic/`, or adds a section to it.
Use it to record a topic.
It writes in English, or in Traditional Chinese when the prompt asks for `Chinese`.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | finds the language, the title, the source, the author and the body | config.yaml, the prompt | wiki/write-topic/, when it is not there, step_0.yaml |
| Step 1 - Create or Append Topic File | makes the topic file, or adds a section to it | step_0.yaml, the topic file | the topic file, step_1.yaml |

The files in the directory of the skill that a step uses, other than SKILL.md:

- `scripts/gate.py` — stops a run in Step 0 when `llmWikiDir` is not there or the title has a forbidden title character

Step 0 and Step 1 also run `common/scripts/obsidian_link.py`, which is not in the directory of the skill.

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
    IMAGES[/"Images directory: wiki/images/"/]
    TASKF[/"Task file: tasks/Task N.md"/]
    CK0[("Step file: WD/step_0.yaml")]
    CK1[("Step file: WD/step_1.yaml")]
    TOPIC[("Topic file: wiki/write-topic/Title.md")]

    USER --> PROMPT
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    USER --> S0
    S0 --> CK0
    CK0 --> S1(["Step 1 - Create or Append Topic File"])
    IMAGES --> S1
    S1 <--> TOPIC
    S1 --> CK1
    S1 --> USER
    TASKF --> S0

    linkStyle 0,1,3,4,5,7,8 stroke:#2563eb,stroke-width:2.5px
```

How to read the diagram:

- A parallelogram is an external input, a flag is one-run data, and a cylinder is a record.
  The records are the step file of each step and the topic file.
  The topic file is a wiki page that collects sections over many runs.
  Each step also updates the run record, and the diagram does not show this record.
  A rounded box is a step.
- A hexagon is a role external to the skill: the user, who supplies the prompt and reads the new section.
  The user also answers the questions of Step 0, when the prompt gives no title or no body, or the title has a forbidden title character.
- A solid arrow moves data, in the direction in which the data moves.
  A two-headed arrow is data that one step reads and also writes: Step 1 reads the topic file when it is there, keeps its content, and adds a section.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  All the other arrows are black.
  Examples are `config.yaml`, the task file of a Task source, which Step 0 only finds to make its link, and the images directory, which only tells Step 1 whether an image gets an embed or a placeholder.
- The step file of Step 0 gives Step 1 the output language, the title, the source, the author, the body, the topics directory, the header date-time and the Forge name.

## Step Purposes

- Step 0 - Warmup
  It settles the title and the language before a file is written, thus a title with a forbidden title character gets a new title from the user, or the run stops with no file.
- Step 1 - Create or Append Topic File
  It is the only step that writes the topic file, and it writes the whole new section from the inputs of `step_0.yaml`, thus a run adds one complete section or nothing.

## Files Each Step Uses

**Step 0 runs a script, gate.py, and obsidian_link.py for a Task source, and Step 1 runs a script only for the link of the topic file**, because Step 1 translates the text and writes the headings of its sections, while examining `llmWikiDir` and the title is a fixed check, and an `obsidian://` link is a fixed computation from the path.
Each step also runs `common/scripts/save_step.py`, but only to record the run.
A program does this fixed write.

```
Step 0 - Warmup
  reads   config.yaml: llmWikiDir, skillGroups, tasksDir
  reads   the name of the root directory of the workspace: the Forge name
  reads   the prompt: the language, the title, the source, the author and the body
  runs    write-topic/scripts/gate.py: llmWikiDir and the forbidden title characters, as gate.md gives them
  reads   the task file, tasks/Task N.md, when the source is a Task source: only that it is there
  runs    common/scripts/obsidian_link.py: the link of a Task source, Task N @ <Forge name>
  writes  wiki/write-topic/, when the directory is not there
  writes  the step file: step_0.yaml

Step 1 - Create or Append Topic File
  reads   the step file: step_0.yaml
  reads   the topic file, when it is there: its header and the number of its sections
  checks  that each image of the source is in wiki/images/
  runs    common/scripts/obsidian_link.py: the link of the topic file
  writes  the topic file: its header, a new section, and the numbers of its sections
  writes  the step file: step_1.yaml
```

No run reads this README.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

```
write-topic/SKILL.md
 ├─⇄ write-topic/README.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ write-topic/scripts/gate.py, gate.md and gate-tw.md
 │     what Step 0 says gate.py does, its rules and their messages, and its exit codes
 │     └─⇄ write-topic/scripts/test_gate.py: the cases that examine the script
 ├─▶ common/rules/task-rules.md: the same forbidden characters in the title of a new topic,
 │     because the title is the name of the file that an Obsidian link finds
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/run-data-rules.md: the step files, the run record and the Working Dir of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py

write-topic/README.md
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ the topic files that earlier runs wrote: a change to the header or to the numbers of the sections
      leaves them in the old form
```

After a change, do the checks that apply to it:

- `run_skill_checks.py write-topic`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `/check-skill write-topic`: each check shows no problem, or you make a decision about each result.
- Make a vault in the temporary directory of the system, and run the skill three times: create a topic, add to it with `Chinese`, and give a title with `#`.
  Make sure that the second run adds section 2, keeps the Created field and does not translate the first section, and that the third run asks for a new title and writes no file.

# Tracked Dependencies

To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

```
write-topic/README.md
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/rules/task-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
```

When `depends_on.py check` shows a file as CHANGED, make SKILL.md and this README.md agree with the change.
Then record the file again with `depends_on.py record`.
