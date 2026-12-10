# explain-findings

> [DFD.md](../../references/DFD.md)  `2026-12-04`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-12-04`  `686e306bbbe6`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-12-04`  `ff8cab543ae1`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-12-04`  `52daef7b135d`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-12-04`  `cdadc8fef65a`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-12-04`  `b4b31ec19352`
> [save_step.md](../../scripts/save_step.md)  `2026-12-04`  `bd21680a68e2`

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.

The paths in the diagrams are short: `explain-findings/` is `skill-groups/common/skills/explain-findings/`, and `common/` is `skill-groups/common/`.

# Overview

explain-findings turns a list of findings into an HTML page that a person can read.
Use it when a check, a task or the user found problems, and a person must understand each one with the lines it is about, for example before the person decides how to fix them.
The run writes the plain explanations and chooses the lines; render_findings.py reads the lines from the files or from git, so a line that moved is found and not copied from memory.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | parses the source from the prompt, and starts the run | config.yaml | the step file: step_0.yaml |
| Step 1 - Write the findings | writes a plain explanation of each finding, and chooses its excerpts | the source, the files it names | findings.yaml, the step file: step_1.yaml |
| Step 2 - Draw the page | runs render_findings.py, which reads each excerpt and draws the page | findings.yaml, the files and the git revisions of the excerpts | findings.html, highlights.yaml, the step file: step_2.yaml |
| Step 3 - Check the highlighted lines | reads each highlighted line again, and corrects a line that is not the one that the finding is about | highlights.yaml, findings.yaml | the step file: step_3.yaml |

The files in the directory of the skill that a step uses, other than SKILL.md:

- `scripts/render_findings.py` — reads findings.yaml and each excerpt, and writes findings.html and highlights.yaml.
- `scripts/render_findings.md` — the shape of findings.yaml, the formats of the excerpts and the exit status of the script.
- `scripts/test_render_findings.py` — the cases that examine render_findings.py; no step runs it.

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
    SRC[/"Source: a file or a list in the prompt"/]
    FILES[/"The files and the git revisions of the excerpts"/]
    CK0[("Step file: step_0.yaml")]
    FY[("findings.yaml")]
    CK1[("Step file: step_1.yaml")]
    HTML[("findings.html")]
    HL[("highlights.yaml")]
    CK2[("Step file: step_2.yaml")]
    CK3[("Step file: step_3.yaml")]

    USER --> PROMPT
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    S0 --> CK0
    CK0 --> S1(["Step 1 - Write the findings"])
    SRC --> S1
    FILES --> S1
    S1 --> FY
    S1 --> CK1
    FY --> S2(["Step 2 - Draw the page"])
    FILES --> S2
    S2 --> HTML
    S2 --> HL
    S2 --> CK2
    HL --> S3(["Step 3 - Check the highlighted lines"])
    FY --> S3
    S3 --> CK3
    HTML --> USER
    CK0 --> S2
    CK0 --> S3
    S3 -.-> S1

    linkStyle 0,1,3,4,5,6,7,8,9,10,11,12,13,14,16 stroke:#2563eb,stroke-width:2.5px
```

How to read the diagram:

- A parallelogram is an external input, a flag is one-run data, and a cylinder is a record.
  The records are the step file of each step and the data files in the Working Dir.
  The skill also writes the run record, and the diagram does not show this record.
  A rounded box is a step.
- A hexagon is a role external to the skill: the user, who supplies the prompt and reads findings.html.
- A solid arrow moves data, in the direction in which the data moves.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  All the other arrows are black.
- Step 1 reads the files of the excerpts to find the line numbers that it writes into findings.yaml.
  Step 2 reads them again, through render_findings.py, and the lines become the content of findings.html.
- The arrow from findings.yaml into Step 3 is black: Step 3 reads the plain explanations only to decide if a highlighted line is correct.
- The step file of Step 0 gives the subsequent steps the source and the Run Number.
  The arrow into Step 1 is blue, because Step 1 writes where the findings come from into findings.yaml.
- The dotted arrow moves no data: when a highlighted line is wrong, Step 3 does Step 1 again, and then Step 2 and Step 3, at most two times.

## Step Purposes

- Step 0 - Warmup
  The source and the Run Number are fixed before any work, so a `run step N` continues from the same list.
- Step 1 - Write the findings
  The explanations and the choice of the lines need judgement, and they are kept apart from the drawing, so a correction to one line does not need the page to be written by hand again.
- Step 2 - Draw the page
  A script reads the lines and draws them, so the page shows what the files hold, and not what the run remembers.
- Step 3 - Check the highlighted lines
  The script can tell that a line exists, but not that it is the line that the finding is about; without this step, a line that moved is shown as the problem.

## Files Each Step Uses

**Step 2 runs a script, and Steps 1 and 3 do not**, because to explain a finding, to choose its lines and to decide if a line is the correct one need judgement, and to read the lines and draw them does not.

```
Step 0 - Warmup
  reads   config.yaml
  checks  that these exist:
          explain-findings/scripts/render_findings.py
          explain-findings/scripts/render_findings.md
  writes  the step file: step_0.yaml

Step 1 - Write the findings
  reads   the step file: step_0.yaml
  reads   the source, and the files that it names
  reads   explain-findings/scripts/render_findings.md: the shape of findings.yaml
  writes  findings.yaml
  writes  the step file: step_1.yaml

Step 2 - Draw the page
  reads   the step file: step_0.yaml
  runs    render_findings.py
          ├─ reads findings.yaml
          ├─ reads the files and the git revisions of the excerpts
          ├─ writes findings.html
          └─ writes highlights.yaml
  writes  the step file: step_2.yaml

Step 3 - Check the highlighted lines
  reads   the step file: step_0.yaml
  reads   highlights.yaml and findings.yaml
  writes  the step file: step_3.yaml
```

No run reads this README.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

```
explain-findings/SKILL.md
 ├─⇄ explain-findings/README.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ explain-findings/scripts/render_findings.py and render_findings.md
 │     what Step 1 writes into findings.yaml, and what Step 2 says that the script does,
 │     its arguments, its files and its exit status
 │     └─⇄ explain-findings/scripts/test_render_findings.py: the cases that examine the script
 ├─▶ common/scripts/save_step.md: save_step.py, which each step runs
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/run-data-rules.md: the step files, the run record and the Working Dir of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py

explain-findings/README.md
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ the Working Dirs of earlier runs: a change to the shape of findings.yaml leaves their findings.yaml
      in the old shape, and render_findings.py can then refuse it
```

After a change, do the checks that apply to it:

- `run_skill_checks.py explain-findings`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `/check-skill explain-findings`: each check shows no problem, or you make a decision about each result.
- `test_render_findings.py`, which `run_skill_checks.py` runs: each case passes.

# Tracked Dependencies

To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

```
explain-findings/README.md
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/scripts/save_step.md
```

When `depends_on.py check` shows a file as CHANGED, make SKILL.md and this README.md agree with the change.
Then record the file again with `depends_on.py record`.
