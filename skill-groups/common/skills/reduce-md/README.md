# reduce-md

> [DFD.md](../../references/DFD.md)  `2026-12-13`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-12-13`  `686e306bbbe6`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-12-13`  `d74f1255724a`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-12-13`  `52daef7b135d`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-12-13`  `5d634f8d8ce5`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-12-13`  `1165b61c83fa`
> [chinese/SKILL.md](../chinese/SKILL.md)  `2026-12-13`  `6751ee8c06bf`
> [save_step.md](../../scripts/save_step.md)  `2026-12-13`  `400fd343f867`
> [run_skill_checks.py](../../scripts/run_skill_checks.py)  `2026-12-13`  `b80ff1642015`
> [check_md_style.py](../../scripts/check_md_style.py)  `2026-12-13`  `7147f2dea04d`
> [commit_own.py](../../scripts/commit_own.py)  `2026-12-13`  `cacb9136fe19`

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.

The paths in the diagrams are short: `reduce-md/` is `skill-groups/common/skills/reduce-md/`, and `common/` is `skill-groups/common/`.
`work/` is the Working Dir of the run, `checkpoints/reduce-md/{yymmdd}.{N}/`, and `<target>` is the target file that the prompt names.

# Overview

The skill makes a Markdown file shorter.
It has two commands, on line 3 of the prompt.
The `mark` command marks each text line and list line of the file as deletable or not, with the place that already gives the line and a confidence, and opens a page, review.html, on which the user ticks the lines to delete.
Then the `cut` command deletes the ticked lines, has the chinese skill change the twin, and runs the checks.
Step 0 runs for each command, the `mark` command runs Steps 1 to 3, and the `cut` command runs Step 4 in the same run and Working Dir.
Use it on a SKILL.md, a rule file or a README that repeats what a different place, a script or a hook already gives.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | finds the target file and the command; for `mark`, finds its twin and its skill and gets the Run Number; for `cut`, finds the run of the `mark` | config.yaml, the prompt, for `cut` the step_0.yaml, step_4.yaml and review.html of each run | for `mark`, the step file: step_0.yaml |
| Step 1 - List the Lines | lists the markable lines, their items and parts, the files that the target names, and the template lines | step_0.yaml, the target file, its template | lines.json, the step file: step_1.yaml |
| Step 2 - Mark the Lines | has one subagent for each part mark each line, with its source and confidence | step_0.yaml, lines.json, the target file, the named files | marks-<n>.json, the step file: step_2.yaml |
| Step 3 - Make the Review Page | builds review.html, and has review_server.js give it to the user | step_0.yaml, lines.json, marks-<n>.json | review.html, the step file: step_3.yaml |
| Step 4 - Cut the Lines and Commit | deletes the ticked lines, changes the twin, runs the checks, and commits on the user's yes | step_0.yaml, lines.json, marks-<n>.json, review-status.json | the target file, its twin, the step file: step_4.yaml |

The files in the directory of the skill that a step uses, other than SKILL.md:

- `scripts/list_lines.py` — lists the markable lines, the items, the parts and the named files, and numbers a list again after a cut
- `scripts/make_review.py` — builds review.html, shows the ticks, and shows the runs of a target file with their state
- `scripts/review_server.js` — gives each review.html and the files of its panel on port 8793, and writes the ticks
- `scripts/apply_cuts.py` — deletes the ticked lines from the target file
- `scripts/test_reduce_md.py` — the test of the four scripts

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
    TARGET[("Target file")]
    NAMED[/"The files that the target names"/]
    TMPL[/"SKILL-tmp.md or README-tmp.md"/]
    CK0[("Step file: step_0.yaml")]
    LINES[("lines.json")]
    CK1[("Step file: step_1.yaml")]
    MARKS[("marks-n.json")]
    CK2[("Step file: step_2.yaml")]
    PAGE[("review.html")]
    CK3[("Step file: step_3.yaml")]
    STATUS[("review-status.json")]
    TWIN[("Twin")]
    CK4[("Step file: step_4.yaml")]

    USER --> PROMPT
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    CK0 --> S0
    S0 --> CK0
    CK0 --> S1(["Step 1 - List the Lines"])
    TARGET --> S1
    S1 --> LINES
    S1 --> CK1
    LINES --> S2(["Step 2 - Mark the Lines"])
    TARGET --> S2
    NAMED --> S2
    S2 --> MARKS
    S2 --> CK2
    MARKS --> S3(["Step 3 - Make the Review Page"])
    LINES --> S3
    S3 --> PAGE
    S3 --> CK3
    PAGE --> USER
    USER --> STATUS
    STATUS --> S4(["Step 4 - Cut the Lines and Commit"])
    LINES --> S4
    MARKS --> S4
    TARGET <--> S4
    TWIN <--> S4
    S4 --> CK4
    CK0 --> S2
    CK0 --> S3
    CK0 --> S4
    USER -.-> S4
    TMPL --> S1
    CK4 --> S0
    PAGE --> S0

    linkStyle 0,1,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,30 stroke:#2563eb,stroke-width:2.5px
```

How to read the diagram:

- A parallelogram is an external input, a flag is one-run data, and a cylinder is a record.
  The records are the step file of each step, the data files in the Working Dir, the target file and its twin.
  The skill also writes the run record, and the diagram does not show this record.
  A rounded box is a step.
- A hexagon is a role external to the skill: the user, who supplies the prompt, ticks the lines on review.html, and answers the questions of Step 4.
- A solid arrow moves data, in the direction in which the data moves.
  A two-headed arrow is data that one step reads and also writes: Step 4 reads the target file, and deletes lines from it.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  All the other arrows are black.
- The user ticks the lines on review.html, and review_server.js writes the ticks into `review-status.json`; the diagram draws this as one arrow from the user.
  The server is a program that runs, not data, and no step writes that file.
- The step file of Step 0 gives the subsequent steps the target file, its twin, its skill and the Run Number.
  The arrow into Step 1 is blue, because Step 1 writes the path of the target file into `lines.json`.
- The `cut` command runs Step 0 again, which reads the step file of Step 0 of each run to find the run of the `mark`; the arrow from that step file back into Step 0 shows this.
  It also reads the step file of Step 4 and review.html of each run, to tell whether the `mark` made its page and whether a `cut` completed in it; an earlier command left them, so the arrows go back from records of later steps into Step 0.
  The diagram shows the two commands as one flow, because the `cut` continues the run of its `mark`.

## Step Purposes

- Step 0 - Warmup
  It finds the target file once, so that each subsequent step, and the `cut` command that continues the run, read the same file from the step file.
- Step 1 - List the Lines
  A program finds the lines, the items and the parts the same way each time, so the subagents of Step 2 mark the same lines and no line is left out between two parts.
- Step 2 - Mark the Lines
  A line mark is a judgement that needs the whole file and the files it names, and the parts let several subagents do it at the same time.
  The notes are in Traditional Chinese, because the user reads them on review.html.
- Step 3 - Make the Review Page
  The user decides what goes, and a page with ticks shows the marks of hundreds of lines in a way that the chat cannot.
  The `mark` command ends here, so that the user ticks at their own pace and then starts the `cut` command.
  The subagents mark the parts apart, so a program finds what no single part shows: a line whose sources in the file the cut also takes, and a fix-conflict or keep line that a tick on its item would delete.
- Step 4 - Cut the Lines and Commit
  It changes the file only after the user has ticked, and it deletes by lines.json, so a file that changed after Step 1 is not cut at the wrong lines.
  It refuses a cut that takes a rule from the file, because the page only shows it, and the user can tick it anyway.

## Files Each Step Uses

**Steps 1, 3 and 4, and Step 0 of `cut`, run a script, and Step 2 does not**, because to find the runs of a file, to find the markable lines, to build the page, to keep the ticks and to delete lines are the same each time, while to decide whether a different place already gives a rule is a judgement.

```
Step 0 - Warmup
  reads   config.yaml
  checks  that these exist:
          reduce-md/scripts/list_lines.py
          reduce-md/scripts/make_review.py
          reduce-md/scripts/review_server.js
          reduce-md/scripts/apply_cuts.py
  checks  that <target> is there, is a .md file, and is not a -tw.md file
  writes  the step file: step_0.yaml, for `mark`
  runs    reduce-md/scripts/make_review.py runs, for `cut`
          └─ reads the step_0.yaml of each run in checkpoints/reduce-md/, its step_4.yaml, and whether its review.html is there

Step 1 - List the Lines
  reads   the step file: step_0.yaml
  runs    reduce-md/scripts/list_lines.py
          ├─ reads <target>, and common/templates/SKILL-tmp.md or README-tmp.md for a SKILL.md or a README.md of a skill
          └─ writes work/lines.json
  writes  the step file: step_1.yaml

Step 2 - Mark the Lines
  reads   the step file: step_0.yaml
  reads   work/lines.json
  starts  one subagent for each part, at most 8 at a time
          ├─ reads <target> and the files that work/lines.json names
          └─ writes work/marks-<n>.json
  writes  the step file: step_2.yaml

Step 3 - Make the Review Page
  reads   the step file: step_0.yaml
  runs    reduce-md/scripts/make_review.py build
          ├─ reads work/lines.json and work/marks-<n>.json
          └─ writes work/review.html
  runs    reduce-md/scripts/review_server.js, in the background, when no review_server.js runs
          └─ writes work/review-status.json when the user ticks a line
  writes  the step file: step_3.yaml

Step 4 - Cut the Lines and Commit
  reads   the step file: step_0.yaml, of the run that Step 0 found
  runs    reduce-md/scripts/make_review.py selections
          └─ reads work/lines.json, work/marks-<n>.json and work/review-status.json
  runs    reduce-md/scripts/apply_cuts.py
          ├─ reads work/lines.json, work/marks-<n>.json and work/review-status.json
          └─ writes <target>
  runs    the chinese skill on <target>, when it has a twin
          └─ writes the twin
  runs    common/scripts/run_skill_checks.py, or common/scripts/check_md_style.py
  runs    common/scripts/commit_own.py, on the user's yes
  writes  the step file: step_4.yaml
```

No run reads SKILL-tw.md, this README.md or README-tw.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

```
reduce-md/SKILL.md
 ├─⇄ reduce-md/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ reduce-md/README.md and README-tw.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ reduce-md/scripts/list_lines.py, make_review.py, review_server.js and apply_cuts.py
 │     what each step says that each script does, its arguments, its files and its exit status
 │     and the meaning of each line mark and confidence, which make_review.py writes on review.html
 │     └─⇄ reduce-md/scripts/test_reduce_md.py: the cases that examine the scripts
 ├─▶ common/skills/chinese/SKILL.md: how Step 4 has the twin changed
 ├─▶ common/scripts/save_step.md: save_step.py, which each step runs
 ├─▶ common/scripts/run_skill_checks.py and check_md_style.py: the checks of Step 4
 ├─▶ common/scripts/commit_own.py: the commit of Step 4
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/run-data-rules.md: the Working Dir of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

reduce-md/scripts/list_lines.py
 └─⇄ reduce-md/scripts/make_review.py, review_server.js and apply_cuts.py
       the shape of lines.json, which the three read

reduce-md/scripts/make_review.py
 └─⇄ reduce-md/scripts/apply_cuts.py
       the shape of marks-<n>.json and review-status.json, and which lines can be ticked

reduce-md/README.md
 ├─⇄ reduce-md/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 │     and the lines that Step 1 finds in the SKILL.md and the README.md of a skill
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ the Working Dirs of earlier runs: a change to the shape of lines.json, of a marks file or of
      review-status.json leaves them in the old shape, and review_server.js, when it runs, keeps the old code
      until it is stopped
```

After a change, do the checks that apply to it:

- `run_skill_checks.py reduce-md`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `/check-skill reduce-md`: each check shows no problem, or you make a decision about each result.
- `test_reduce_md.py`, which `run_skill_checks.py` runs: each case passes.

# Tracked Dependencies

To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

```
reduce-md/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/skills/chinese/SKILL.md
  ─▶ common/scripts/save_step.md
  ─▶ common/scripts/run_skill_checks.py
  ─▶ common/scripts/check_md_style.py
  ─▶ common/scripts/commit_own.py
```

When `depends_on.py check` shows a file as CHANGED, make SKILL.md and this README.md agree with the change.
Then record the file again with `depends_on.py record`.
