# check-md-deps

> [DFD.md](../../references/DFD.md)  `2026-11-26`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-11-29`  `09d3f11aa502`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-29`  `3896781eec79`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-29`  `d13d8c3e4c77`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-28`  `ac5c25d06a01`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-28`  `d286787c0562`
> [chinese/SKILL.md](../chinese/SKILL.md)  `2026-11-28`  `b9bf318ac24f`
> [check-wiki-doc/SKILL.md](../check-wiki-doc/SKILL.md)  `2026-11-28`  `887ed407e5cf`
> [depends_on.py](../../scripts/depends_on.py)  `2026-11-27`  `f23b227b0429`
> [diff_md.py](../chinese/scripts/diff_md.py)  `2026-11-26`  `2d1c7e386b6f`

This README.md tells about the parts of the check-md-deps skill, and about the files that its [SKILL.md](SKILL.md) depends on.
Each time a skill runs, it reads all of its SKILL.md.
Thus, the parts that a run does not need are in this README.md.
SKILL.md does not have a link to this README.md, thus no run reads it.

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.
[skill-writing.md](../../rules/skill-writing.md) tells how to write the steps of a skill.

The paths in the diagrams are short: `check-md-deps/` is `skill-groups/common/skills/check-md-deps/`, and `common/` is `skill-groups/common/`.

# Overview

The check-md-deps skill checks the dependencies that a Markdown file gives in its header quote, and if its TW twin agrees with it.
Use it on a SKILL.md, an RSDC, a template or a wiki note, or on a directory of them.
It changes no file until the user names the suggestions to apply.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.
The table also gives the task of each step, and the data that it reads and writes:

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | finds the target files | config.yaml, the prompt | step_0.yaml |
| Step 1 - Scan the Dependencies | finds each dependency that changed or that has an error | the target files | the JSON of the scan |
| Step 2 - Write the Suggestions | writes one numbered suggestion for each finding | the JSON of Step 1, the diff of each changed dependency | the suggestions |
| Step 3 - Apply the Named Suggestions | applies the suggestions that the user names | the target files | the target files, their header quotes |

The files in the directory of the skill that a step uses, other than SKILL.md:

- `scripts/scan_md_deps.py` — the scan of the header quotes and the TW twins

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
    PATHS>"Target paths"]
    TARGET[("Target files")]
    LINKED[/"Documents depended on"/]
    TWIN[("TW twins")]
    FACTS>"JSON of the Dependency Scanner"]
    REPORT>"Report"]
    NAMED>"Suggestions named"]

    USER --> PROMPT
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    S0 --> PATHS
    PATHS --> S1(["Step 1 - Scan the Dependencies"])
    TARGET --> S1
    LINKED --> S1
    TWIN --> S1
    S1 --> FACTS
    FACTS --> S2(["Step 2 - Write the Suggestions"])
    TARGET --> S2
    LINKED --> S2
    S2 --> REPORT
    REPORT --> USER
    USER --> NAMED
    NAMED --> S3(["Step 3 - Apply the Named Suggestions"])
    REPORT --> S3
    LINKED --> S3
    S3 <--> TARGET
    S3 <--> TWIN

    linkStyle 16,17,18,19 stroke:#2563eb,stroke-width:2.5px
```

How to read the diagram:

- A parallelogram is an external input, a flag is one-run data, and a cylinder is a record.
  The external inputs are `config.yaml` and the documents that the target files depend on.
  The one-run data is the prompt, the target paths that Step 0 parses from it, the JSON of the Dependency Scanner, the report, and the suggestions that the user names.
  The records are the target files, which only Step 3 writes, and the TW twins, which Step 3 has the chinese skill write.
  Each step also updates the run record, and the diagram does not show this record.
  A rounded box is a step.
- A hexagon is a role external to the skill: the user, who supplies the prompt, reads the report, and names the suggestions to apply.
- A solid arrow moves data, in the direction in which the data moves.
  A two-headed arrow is data that one step reads and also writes.
- A blue arrow moves data that goes into a record, or that becomes the content of a record: the suggestions that Step 3 applies, the fingerprints of the documents depended on, which Step 3 records in the target files, and a target file that the chinese skill translates into its TW twin.
  All the other arrows are black.
  The suggestions named only select which suggestions Step 3 applies, thus their arrow is black.
- The skill writes no step file.
  The agent keeps the data of each step during the run, thus the diagram shows it as one-run data.

## Step Purposes

Each step, with the same name as its heading in SKILL.md, and its Purpose: the cause to have this step.

- Step 0 - Warmup
  It settles which files the run checks and where its programs are, thus no later step guesses a path.
- Step 1 - Scan the Dependencies
  A program finds each fact that a reader could miss — a fingerprint compared by eye, a line one blank line out of the header quote, what changed in a document after its date — thus the reader is left only what needs judgement.
- Step 2 - Write the Suggestions
  It turns the facts into decisions that the user can take one at a time, because whether a changed document still leaves the target file true is a reading, not a comparison.
- Step 3 - Apply the Named Suggestions
  It changes exactly what the user agreed to and shows that the change took, because a fix made unasked hides the finding it fixes.

## Files Each Step Uses

This README.md tells one time how the skill obeys the "scripted-versus-not" rule of skill-writing.md:
**Step 1 runs a script, and Step 3 runs one for each suggestion that records; Step 0 and Step 2 do not**, because finding what changed, and where a header quote breaks its format, is a comparison that a program makes exhaustively, while deciding whether a target file still holds after a document it relies on changed, and what to write instead, is a reading.
Each step also runs the step saver, `common/scripts/save_step.py`, but only to record the run.
A program does this fixed write.

```
Step 0 - Warmup
  reads   config.yaml: skillGroups, when it is there
  reads   the prompt: the target paths
  checks  that these exist:
          check-md-deps/scripts/scan_md_deps.py
          common/scripts/depends_on.py
          common/skills/chinese/scripts/diff_md.py (without it, each TW twin is UNCHECKED)

Step 1 - Scan the Dependencies
  runs    check-md-deps/scripts/scan_md_deps.py [--config]
          ├─ reads the header quote of each target file
          ├─ reads each document depended on, and its git history when it changed
          ├─ runs common/skills/chinese/scripts/diff_md.py for each target file with a TW twin
          └─ writes its JSON to stdout, and no file

Step 2 - Write the Suggestions
  reads   the JSON of Step 1
  reads   the diff of each CHANGED dependency, or the document as it is now
  reads   the lines of the target file that rely on it, and the change set of each TW twin

Step 3 - Apply the Named Suggestions
  writes  each target file: the edits that the user names
  runs    common/scripts/depends_on.py record [--target] [--cited], for a suggestion that records,
          on the target file and on its TW twin
  runs    /chinese on the target file, for a twin suggestion
  runs    check-md-deps/scripts/scan_md_deps.py again on the target files changed
```

No run reads SKILL-tw.md, this README.md or README-tw.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

```
check-md-deps/SKILL.md
 ├─⇄ check-md-deps/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ check-md-deps/README.md and README-tw.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ check-md-deps/scripts/scan_md_deps.py
 │     the verdicts, the format problems, the twin verdicts and the keys of its JSON, which Step 1
 │     and Step 2 use, and its exit status
 │     └─⇄ check-md-deps/scripts/test_scan_md_deps.py: the cases that examine the script
 ├─▶ common/scripts/depends_on.py: the format of a header quote, the fingerprint, and record,
 │     which Step 3 runs
 ├─▶ common/skills/chinese/scripts/diff_md.py: the twin verdict and the change set, which the
 │     Dependency Scanner runs; and the chinese skill, which Step 3 runs for a twin suggestion
 ├─▶ common/skills/check-wiki-doc/SKILL.md: Step 4 - Report the Results, the report format of Step 2
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/run-data-rules.md: the Run Number and the run record of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

check-md-deps/README.md
 ├─⇄ check-md-deps/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates
```

After a change, do the checks that apply to it:

- `run_skill_checks.py check-md-deps`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `/check-skill check-md-deps`: each check shows no problem, or you make a decision about each result.

# Tracked Dependencies

A header quote gives the files that a file depends on.
`depends_on.py check` tells which of these files changed after `depends_on.py record` recorded them.
To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

```
check-md-deps/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/skills/chinese/SKILL.md
  ─▶ common/skills/check-wiki-doc/SKILL.md
  ─▶ common/scripts/depends_on.py
  ─▶ common/skills/chinese/scripts/diff_md.py
```

If `depends_on.py check` shows one of these files as CHANGED, read the change.
Make SKILL.md and this README.md agree with it, and then record it again with `depends_on.py record`.
