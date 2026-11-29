# check-wiki-doc

> [DFD.md](../../references/DFD.md)  `2026-11-26`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-11-29`  `09d3f11aa502`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-29`  `3896781eec79`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-29`  `d13d8c3e4c77`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-28`  `ac5c25d06a01`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-28`  `d286787c0562`
> [scan_md_deps.py](../check-md-deps/scripts/scan_md_deps.py)  `2026-11-18`  `b90193939912`
> [depends_on.py](../../scripts/depends_on.py)  `2026-11-27`  `f23b227b0429`

This README.md tells about the parts of the check-wiki-doc skill, and about the files that its [SKILL.md](SKILL.md) depends on.
Each time a skill runs, it reads all of its SKILL.md.
Thus, the parts that a run does not need are in this README.md.
SKILL.md does not have a link to this README.md, thus no run reads it.

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.
[skill-writing.md](../../rules/skill-writing.md) tells how to write the steps of a skill.

The paths in the diagrams are short: `check-wiki-doc/` is `skill-groups/common/skills/check-wiki-doc/`, and `common/` is `skill-groups/common/`.
`wiki/` is `{llmWikiDir}/`, the Obsidian vault that `config.yaml` gives, and `arch` is the name of the architecture document.

# Overview

The check-wiki-doc skill checks one document of the wiki against the criteria that the user names.
An architecture document gives the documents that it manages and their dependencies.
Use it when the user gives the architecture document, the document to check and the numbers of the criteria.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.
The table also gives the task of each step, and the data that it reads and writes:

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | finds the architecture document, the document to check and the criteria | config.yaml, the prompt | the names of the three inputs |
| Step 1 - Read the Architecture Document | reads the dependencies of the managed documents | the architecture document | the dependency table |
| Step 2 - Locate the Document to Check | finds the document, and its lower and upper documents | the dependency table | the documents to read |
| Step 3 - Check Each Criterion | checks the document against each criterion | checking-criteria.md, the document, its lower and upper documents | the result of each criterion |
| Step 4 - Report the Results | writes the results, and makes the dependency graph again | dependency-graph.md, the results | the architecture document, the headers, the dependency graph |
| Step 5 - Change the Documents | makes the changes that the user approves | the results | the architecture document, the managed documents |

The files in the directory of the skill that a step uses, other than SKILL.md:

- `scripts/build_dependency_graph.py` — makes the HTML dependency graph
- `references/checking-criteria.md` — the criteria
- `references/dependency-graph.md` — how to make the dependency graph
- `assets/dependency-graph.html` — the template of the dependency graph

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
    CRIT[/"Criteria: check-wiki-doc/references/checking-criteria.md"/]
    GRAPHRULES[/"Graph rules: check-wiki-doc/references/dependency-graph.md"/]
    ASSET[/"Page template: check-wiki-doc/assets/dependency-graph.html"/]
    ARCH[("Architecture document: wiki/.../arch.md")]
    DOCS[("Managed documents and the document to check: wiki/...md")]
    HTML[("HTML graph: wiki/.../arch-文件依賴圖.html")]
    INPUTS>"Architecture document, document to check and criteria numbers"]
    ARCHDATA>"Tables of the architecture document and the verdicts of the scan"]
    LISTS>"Lower and upper documents"]
    FIND>"Findings and numbered changes of each criterion"]

    USER --> PROMPT
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    S0 --> INPUTS
    INPUTS --> S1(["Step 1 - Read the Architecture Document"])
    ARCH --> S1
    DOCS --> S1
    S1 --> ARCHDATA
    ARCHDATA --> S2(["Step 2 - Locate the Document to Check"])
    INPUTS --> S2
    S2 --> LISTS
    LISTS --> S3(["Step 3 - Check Each Criterion"])
    INPUTS --> S3
    CRIT --> S3
    DOCS --> S3
    S3 --> FIND
    FIND --> S4(["Step 4 - Report the Results"])
    ARCHDATA --> S4
    GRAPHRULES --> S4
    ASSET --> S4
    S4 <--> ARCH
    S4 <--> DOCS
    S4 --> HTML
    S4 --> USER
    USER --> S5(["Step 5 - Change the Documents"])
    FIND --> S5
    GRAPHRULES --> S5
    ASSET --> S5
    S5 <--> ARCH
    S5 <--> DOCS
    S5 --> HTML

    linkStyle 0,1,3,4,5,6,7,14,15,16,17,19,20,21,22,25,27,28,29,30 stroke:#2563eb,stroke-width:2.5px
```

How to read the diagram:

- A parallelogram is an external input, a flag is one-run data, and a cylinder is a record.
  The records are the architecture document, the managed documents with the document to check, and the HTML graph.
  The documents are there before the run, and the skill changes them.
  Each step also updates the run record, and the diagram does not show this record.
  A rounded box is a step.
- A hexagon is a role external to the skill: the user, who supplies the prompt, reads the report, and approves the changes of Step 5 by their numbers.
- A solid arrow moves data, in the direction in which the data moves.
  A two-headed arrow is data that one step reads and also writes.
  Step 4 and Step 5 change the architecture document and the managed documents in turn.
  Step 4 writes the results of the check: the status tables, the header records and the mermaid graph.
  Step 5 changes the content, only after the user approves, and then runs the scan of Step 1 again.
  Step 1 reads the headers of the managed documents through `scan_md_deps.py`, and Step 3 reads their text.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  All the other arrows are black.
  Data that only controls how a step operates has a black arrow, although that step writes a record.
  Examples are `config.yaml`, the criteria, the graph rules, the lists of Step 2, and the approval of the user.
  The page template is blue: the script copies it into the HTML graph.
  Step 4 and Step 5 both write the HTML graph without reading it, because the script makes the whole file again from the architecture document each time, thus the second write loses no data.
- The skill writes no step file.
  The agent keeps the data of each step during the run, thus the diagram shows it as one-run data.

## Step Purposes

Each step, with the same name as its heading in SKILL.md, and its Purpose: the cause to have this step.

- Step 0 - Warmup
  It settles the three inputs and the two scopes, the vault and the managed documents, before a file is read, because a check that mixes the two scopes reports false findings or misses some.
- Step 1 - Read the Architecture Document
  The architecture document changes between runs, thus it is read again in each run, and the scan of its headers finds by program which documents changed after their last check.
- Step 2 - Locate the Document to Check
  It finds the lower and the upper documents of the document to check once, thus each criterion that needs them reads the same lists.
- Step 3 - Check Each Criterion
  It applies only the criteria that the user names, from the one file that gives them, and it changes nothing.
- Step 4 - Report the Results
  It is the only step that writes without the approval of the user, and it writes only what the check found and counted, never a change to the content.
- Step 5 - Change the Documents
  It changes the content only after the user approves the numbered changes of the report, thus a check never changes a document by itself.

## Files Each Step Uses

This README.md tells one time how the skill obeys the "scripted-versus-not" rule of skill-writing.md:
**Step 1, Step 4 and Step 5 run a script, and Step 0, Step 2 and Step 3 do not**, because the fingerprints, the header records and the HTML graph are deterministic, while finding the documents, judging them against the criteria and writing the report are readings of meaning.
Each step also runs the step saver, `common/scripts/save_step.py`, but only to record the run.
A program does this fixed write.

```
Step 0 - Warmup
  reads   config.yaml: llmWikiDir, skillGroups
  reads   the prompt: the architecture document, the document to check and the criteria numbers

Step 1 - Read the Architecture Document
  reads   the architecture document: its tables and its mermaid graph
  runs    check-md-deps/scripts/scan_md_deps.py
          ├─ reads the header records of the architecture document and of each managed document
          ├─ reads each file that a record links to, and its git history when it changed
          └─ writes the verdict of each record to stdout, and no file

Step 2 - Locate the Document to Check
  reads   the dependency table of Step 1

Step 3 - Check Each Criterion
  reads   check-wiki-doc/references/checking-criteria.md: the criteria that the user names
  reads   the document to check, and its lower and upper documents

Step 4 - Report the Results
  runs    common/scripts/depends_on.py record --target --root
          └─ writes a record into the header of the architecture document and of the document to check
  reads   check-wiki-doc/references/dependency-graph.md
  writes  the architecture document: its status tables and its mermaid graph
  runs    check-wiki-doc/scripts/build_dependency_graph.py --arch --root
          ├─ reads the architecture document, the managed documents and assets/dependency-graph.html
          └─ writes wiki/.../arch-文件依賴圖.html

Step 5 - Change the Documents
  writes  the architecture document and the managed documents: the changes that the user approves
  runs    check-md-deps/scripts/scan_md_deps.py again, and build_dependency_graph.py
```

No run reads this README.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

```
check-wiki-doc/SKILL.md
 ├─⇄ check-wiki-doc/README.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ check-wiki-doc/references/checking-criteria.md: the criteria and their numbers,
 │     which Step 0 parses and Step 3 applies, and the old number 3.2 that Step 0 explains
 ├─⇄ check-wiki-doc/references/dependency-graph.md: the rules of the mermaid and the HTML graph,
 │     which Step 4 and Step 5 follow
 ├─⇄ check-wiki-doc/scripts/build_dependency_graph.py and check-wiki-doc/assets/dependency-graph.html:
 │     the tables of the architecture document that the script reads, and its --arch, --root and --out
 ├─▶ common/skills/check-md-deps/scripts/scan_md_deps.py: its verdicts, which Step 1 and Step 4 use
 ├─▶ common/scripts/depends_on.py: record with --target and --root, which Step 4 runs
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/run-data-rules.md: the Run Number and the run record of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py

check-wiki-doc/README.md
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ the status tables, the header records and the HTML graphs of the architecture documents:
      a change to their format leaves them in the old format
```

After a change, do the checks that apply to it:

- `run_skill_checks.py check-wiki-doc`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `/check-skill check-wiki-doc`: each check shows no problem, or you make a decision about each result.
- Copy an architecture document and its managed documents into the temporary directory of the system, and run the skill on the copy for one criterion.
  Make sure that the scan of Step 1 gives `UNCHANGED` for the checked document after Step 4, that the status table has the result, and that the HTML graph has each edge of the dependency status table.

# Tracked Dependencies

A header quote gives the files that a file depends on.
`depends_on.py check` tells which of these files changed after `depends_on.py record` recorded them.
To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

```
check-wiki-doc/README.md
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/skills/check-md-deps/scripts/scan_md_deps.py
  ─▶ common/scripts/depends_on.py
```

If `depends_on.py check` shows one of these files as CHANGED, read the change.
Make SKILL.md and this README.md agree with it, and then record it again with `depends_on.py record`.
