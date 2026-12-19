# build-bundle

> [DFD.md](../../references/DFD.md)  `2026-12-13`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-12-13`  `686e306bbbe6`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-12-13`  `d74f1255724a`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-12-13`  `52daef7b135d`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-12-13`  `5d634f8d8ce5`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-12-13`  `1165b61c83fa`
> [save_step.md](../../scripts/save_step.md)  `2026-12-13`  `400fd343f867`

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.

The paths in the diagrams are short: `build-bundle/` is `skill-groups/common/skills/build-bundle/`, and `common/` is `skill-groups/common/`.

# Overview

The build-bundle skill makes the git repository of the workspace into one git bundle, with each branch and each tag, and moves it to its directory.
By default the bundle is `gestaltBundle` of `config.local.yaml`; without that key and without a Destination, the run stops and tells the user to set it.
Each of these paths gets `-{mm}` before `.bundle`, where `{mm}` is the month of the run, for example `SkillsGestalt-12.bundle`: each month keeps its own bundle, and a run overwrites only the bundle of its month of the year before.
Use it to keep a copy of the history that GitHub does not have, for example the work branch and the `archive/*` tags; the chores publish-gestalt and pull-gestalt run it as their last step.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | finds the Python and the Destination | the prompt, config.yaml | the run record |
| Step 1 - Make the bundle | writes, verifies and moves the bundle | the Destination, config.yaml, config.local.yaml, the git repository | the bundle, the run record |

The files in the directory of the skill that a step uses, other than SKILL.md:

- `scripts/build_bundle.py` — finds the path of the bundle, writes it to a `.tmp` file, verifies it, and moves it over the bundle

# When the Skill Runs

## Dataflow

It is a DFD in the notation of [DFD.md](../../references/DFD.md).

The name of each step is the same as its heading, with its number.
Thus, the person or the agent that reads the document knows which step a box identifies.

```mermaid
flowchart TB
    USER{{"User"}}
    PROMPT>"Prompt"]
    CONFIG[/"config.yaml"/]
    LOCAL[/"config.local.yaml: gestaltBundle"/]
    REPO[/"the git repository of the workspace"/]
    DEST>"Destination"]
    BUNDLE[("Bundle: <name>-{mm}.bundle")]

    USER --> PROMPT
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    S0 --> DEST
    DEST --> S1(["Step 1 - Make the bundle"])
    LOCAL --> S1
    REPO --> S1
    S1 --> BUNDLE
    S1 --> USER
    CONFIG --> S1

    linkStyle 6,7 stroke:#2563eb,stroke-width:2.5px
```

How to read the diagram:

- A parallelogram is an external input, a flag is one-run data, and a cylinder is a record.
  The record is the bundle.
  The skill also writes the run record, and the diagram does not show this record.
  A rounded box is a step.
- A hexagon is a role external to the skill: the user, who supplies the prompt and reads the lines that Step 1 shows.
- A solid arrow moves data, in the direction in which the data moves.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  All the other arrows are black.
  The arrows from the git repository into Step 1 and from Step 1 into the bundle are blue, because the repository becomes the content of the bundle.
- The skill has no step files: Step 0 gives the Destination to Step 1 in the same run, and the prompt can have none.
  Without it, Step 1 reads `gestaltBundle` of `config.local.yaml`, and without that key it stops.
- Step 1 also reads config.yaml: Step 0 found `skillGroups` there, and Step 1 finds the script with it.

## Step Purposes

- Step 0 - Warmup
  It stops a run that has no Python or no script before git writes a file, and it is the one place that reads the prompt.
- Step 1 - Make the bundle
  It keeps the bundle that the run before wrote until the new one is verified, so a step that only runs the script must not do other work.

## Files Each Step Uses

**Step 1 runs a script, and Step 0 does not**, because Step 0 reads the prompt, and a prompt in natural language needs a decision about what the Destination is.

```
Step 0 - Warmup
  reads   the prompt
  reads   config.yaml
  checks  that these exist:
          build-bundle/scripts/build_bundle.py
  writes  the run record

Step 1 - Make the bundle
  reads   the Destination
  runs    build_bundle.py
          ├─ reads config.yaml: finds the root of the workspace
          ├─ reads config.local.yaml: gestaltBundle
          ├─ reads the git repository of the workspace
          └─ writes <bundle>.tmp, and moves it over the bundle
  writes  the run record
```

No run reads this README.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

```
build-bundle/SKILL.md
 ├─⇄ build-bundle/README.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ build-bundle/scripts/build_bundle.py
 │     what Step 1 says the script does, its arguments, its exit codes and its output
 │     └─⇄ build-bundle/scripts/test_build_bundle.py: a case for each path and each exit code
 ├─ step 7 of the chore publish-gestalt and step 11 of the chore pull-gestalt run this skill
 │     a change to the Destination or to gestaltBundle changes them
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/run-data-rules.md: the run record of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py

build-bundle/README.md
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ the bundle of each computer: the next run writes it again with all the refs
```

After a change, do the checks that apply to it:

- `run_skill_checks.py build-bundle`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `/check-skill build-bundle`: each check shows no problem, or you make a decision about each result.
- `test_build_bundle.py`: each case gives `[PASS]`.

# Tracked Dependencies

To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

```
build-bundle/README.md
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
