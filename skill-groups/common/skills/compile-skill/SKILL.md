---
name: compile-skill
description: >-
  Compiles one skill's SKILL.md workflow into skill.py, a headless Python CLI beside it, so steps a
  program can do run without an LLM and stop costing tokens. The
  compile SOP in its references decides what a compiled script must be: how each step is
  classified (deterministic or cognitive, automated or interactive), the click CLI that runs one
  step by identifier via --step, the hidden --export-schema JSON a caller reads, and the
  exit code a cognitive step hands off with instead of calling an LLM. A source that is not
  skills/<name>/SKILL.md with Step N headings under its Workflow is refused with no skill.py written.
  The source is never edited; skill.py and the run's run record are its only outputs - no MD
  report or step files of its own. It then runs skill.py: a check of its source fingerprint, schema,
  handoffs and headless rule, then each deterministic step on a side-effect-free input, which writes what that step writes. Triggers
  "compile this skill", "make skill.py", "run a skill without the agent".
---

# TERMINOLOGY

Each skill uses these terms with the same definition.

- **`run step N`** — a selector at the end of a prompt, which identifies one step.
- **MD report** — the Markdown report that a skill writes into the wiki vault, in a folder that has the name of that skill.
  It has the standard header (Skill, Run record, Created, Updated, Prompt) above its sections of results.
- **Run Number** — the number of one run, `{yymmdd}.{N}`.
  `{N}` is the sequence number of the run of this skill on that date, and it starts at 1.
- **Step file** — the `step_{N}.yaml` in the Working Dir of a run, where a step writes its outputs so a later step reads them back instead of recomputing them.
- **Run record** — the file that records the prompt, the AI model, the time and the result of one run.
  The analysis of the efficiency of a skill uses it.

# DEDICATED TERMINOLOGY

The terms that only this skill uses.
The glossary owns each definition — a step uses the term rather than restating what it means.

- **compile SOP** — `SKILL-Compile.md`, in this skill's `references\`: the agent's judgments in a compile, Step 1 to Step 4 after its *Terms and Rules* — classifying the **Step Actions**, writing the **Compiled Script**, correcting it, and judging what its runs produced.
  It decides what a **Compiled Script** must be, and each of its steps opens with the input it works from.
  A step of it is cited here by number and heading, e.g. **compile SOP** Step 1 *Classify the Step Actions*, so that it is never mistaken for a step of this skill.
- **target skill** — the skill this run compiles, named on the prompt by its directory name or by the path of its `SKILL.md`.
- **Skill Source** — the **target skill**'s `SKILL.md`, in the sense of the **compile SOP**'s *Terms and Rules*.
- **Compiled Script** — the `skill.py` this run writes beside the **Skill Source**, in the same sense.
- **source fingerprint** — the fingerprint of the **Skill Source** that a **Compiled Script** records, in the sense of **compile SOP** Step 2 *Write the Compiled Script*, which also says what a stale **Compiled Script** does.
  The **Source Scanner** computes it.
- **Step Action** — one step of the **Skill Source**'s `# Workflow`, in the sense of the **compile SOP**'s *Terms and Rules*, run by its **step identifier**.
- **step identifier** — what a **Step Action** is addressed by, derived from its `## Step N` heading as **compile SOP** Step 1 *Classify the Step Actions* specifies.
- **Step Action type** — one of the four Action types of **compile SOP** Step 1 *Classify the Step Actions*.
  Its table owns what each one means.
- **handoff step** — a **Step Action** of either cognitive type, which the **Compiled Script** ends with the handoff of **compile SOP** Step 2 *Write the Compiled Script*.
- **step inventory** — what the **Source Scanner** lists for a **Skill Source**, in the sense of the input of **compile SOP** Step 1 *Classify the Step Actions*.
- **Agentic Panel** — a user interface that would drive a **Compiled Script** as a caller, in the sense of the **compile SOP**'s *Terms and Rules*.
  The **compile SOP** does not name it.
- **Source Scanner** — the program that judges whether a **Skill Source** can be compiled at all, and prints its **step inventory** and **source fingerprint**; Step 1 runs it.
- **Contract Checker** — the program that checks a **Compiled Script** against its contracts, running it only as a caller does and reading its text; Step 3 runs it.
- **side-effect-free input** — the kind of input that **compile SOP** Step 4 *Prove the Steps* chooses for a Deterministic step.
- **core work** — in the sense of the **compile SOP**'s *Terms and Rules*.
- **chore** — in the same sense.

# CONFIGURATION

The values that this skill uses in a run.

The inputs and tools, which the run reads or runs:

- **Workspace configuration** — the [config.yaml](config.yaml) at the root of the workspace.
- **compile SOP** — [SKILL-Compile.md](skill-groups/common/skills/compile-skill/references/SKILL-Compile.md), in `{skillGroups.common}\skills\compile-skill\references\`.
- **Skill Source** — `{skillGroups[<group>]}\skills\<skill-name>\SKILL.md`, resolved in Step 0 from the name or path the prompt gives.
- **Source Scanner** — `{skillGroups.common}\skills\compile-skill\scripts\scan_source.py`.
- **Contract Checker** — `{skillGroups.common}\skills\compile-skill\scripts\check_compiled.py`.
- **Run data rules** — `{skillGroups.common}\rules\run-data-rules.md`.

The last outputs, which a person, a different skill or a subsequent analysis reads:

- **Run record** — `database\skill-runs\compile-skill\{yymmdd}.{N}.yaml`.
- **Step saver** — `{skillGroups.common}\scripts\save_step.py`.
- **Compiled Script** — `skill.py`, in the **Skill Source**'s own directory (the **compile SOP**'s *Terms and Rules*).

# MUST FOLLOW

- Run the workflow one step at a time, and show the number of each step.
- **Honor a `run step N` selector**: run Step N, and then stop.
  Do not run a subsequent step.
  Each run, a `run step N` among them, does Step 0 first and gets a Run Number of its own, so it starts a new run.
  This skill writes no step files, so each step re-derives its inputs from the prompt and from the files on disk — which it can, because the **Skill Source** and the **Compiled Script** are the only state any step needs.
- **This skill produces neither an MD report nor step files.**
  The **Compiled Script** is its only output, beside the run record of the run.
- The **step saver** gets the Run Number and writes the run record, as [save_step.md]({skillGroups.common}/scripts/save_step.md) tells.
- This skill writes no working data, so a run of it has no Working Dir.
- **This file runs every program; the compile SOP runs none, and names neither a program nor this skill.**
  A step below runs the **Source Scanner**, the **Contract Checker** or the **Compiled Script**, and hands what they print and write to the **compile SOP** step it names, as that step's input.
  It is the lower document and this file the upper one: the **compile SOP** holds only the judgments a compile needs, and a **compile SOP** that named a program or this skill would know the system it is kept apart from.
- **Each step does the compile SOP steps it names, as the compile SOP writes them.**
  A step below adds only what a run needs around them — the programs, the **target skill**, the questions put to the user, and what is displayed — and never restates what they say: a rule copied into this file is a second copy, and the two will drift.
  Where this file and the **compile SOP** disagree, the **compile SOP** wins; report the disagreement rather than resolving it in the run.
- **The compile SOP's steps map onto this skill's**: its Step 1 and Step 2 are done in Step 2, its Step 3 in Step 3 when a check fails and in Step 4 when a difference lies in the **Compiled Script**, and its Step 4 in Step 4.
  Where it says stop, the run ends there, with what it reports, and nothing more is written but the run record.
- **Never edit the compile SOP while compiling.**
  A change to what a **Compiled Script** must be is a change of its own, made deliberately and outside any run — never a side effect of compiling one skill.
- **Write only the Compiled Script and the run record.**
  Never the **Agentic Panel**, and never another file of the **target skill**.
- **Before the skill stops, show the paths of the Compiled Script and of the run record.**
  Show only the two paths, and do not show their contents.
  Write the two paths as Markdown links that open with a click.
  Do not write them as inline code or as plain text.
  - For the **run record**, use a link target that starts at the workspace.
    Use the forward slash as the separator in it.
    For example: `[{yymmdd}.{N}.yaml](database/skill-runs/compile-skill/{yymmdd}.{N}.yaml)`.
  - Do this for each run, and also for a run of only one step.

# Prompt Examples


## Prompt 1

```
/compile-skill
chinese
```

## Prompt 2

```
/compile-skill reformat-md --force
```

## Prompt 3

```
/compile-skill
chinese
run step 3
```

## Prompt 4

```
Compile the report-suts-usage skill into skill.py so I can run it directly.
```


# Workflow

## Step 0 - Warmup

- Find `{python}`, the Python of the `.venv` at the root of the workspace.
  It is `.venv/bin/python` on macOS and Linux, and `.venv\Scripts\python.exe` on Windows.
  Run each script of the steps that follow with `{python}`: the **Source Scanner** and the **Contract Checker** import `PyYAML`, and the **Compiled Script** needs the interpreter version and packages **compile SOP** Step 2 *Write the Compiled Script* names.
  Check every one of them, e.g. with `{python} --version` and `{python} -c "import click, yaml"`; if any is missing, stop and name it — never compile for a toolchain the **Compiled Script** cannot run on.
  Each command runs in a new shell, and a new shell does not use the `.venv` that a different command started.
  If the workspace has no `.venv`, stop.
  Tell the user to make it, as step 3 of forge-setup.md in the `common` skill group tells.

- Read [config.yaml](config.yaml), the configuration file at the root of the workspace, and find this value:
  - **`skillGroups`**: the map from the name of a group to the root of its skills.
    A skill name without a path is `{skillGroups[<group>]}\skills\<skill-name>\SKILL.md`, and the directory of this skill is `{skillGroups.common}\skills\compile-skill\`.
  - Replace each `{python}`, `{skillGroups.common}` and `{skillGroups[<group>]}` in this `SKILL.md` with the value that you found.
    Do this also in the commands and in each link target.
  - If `config.yaml` is missing, or if `skillGroups` is not in it, stop, and tell the user to supply it.

- This skill calls no API of its own and needs no credential.
  Never prompt for one.

- Before you run the workflow, make sure that the scripts and files that follow are there.
  - `{skillGroups.common}\skills\compile-skill\scripts\scan_source.py`
  - `{skillGroups.common}\skills\compile-skill\scripts\check_compiled.py`
  - `{skillGroups.common}\skills\compile-skill\references\SKILL-Compile.md`

- The prompt agrees with one of the examples in **Prompt Examples**.
  Parse it, and find these items:
  - **target skill** (required): the first word after `/compile-skill`, on its line or the next, or the skill a plain-language prompt names.
    Either a bare skill name, resolved by looking for `<root>\skills\<name>\SKILL.md` under every `skillGroups` root, or a path ending in `SKILL.md`.
    A name that matches under more than one root is ambiguous: list the matches and ask which one, never pick the first.
  - **`--force`** (optional): overwrite an existing **Compiled Script** without asking.
  - **`run step N`** (optional): a trailing step selector.

- If the **target skill** is missing, ask the user for it.

- Keep the canonical skill invocation, for the `prompts` of the run record.

- Get the Run Number and write the run record with the **step saver**: `{python} {skillGroups.common}/scripts/save_step.py --skill compile-skill --new-run --prompt "<canonical skill invocation>" --model "<model>"`.

- Confirm the **Skill Source** exists.
  Whether it is one this skill accepts is Step 1's verdict, not this step's.

- Confirm the **target skill** has stabilized, as the **compile SOP**'s *Terms and Rules* requires.
  Judge it from what is known — the user's word, or how recently the **Skill Source** was revised — and if it is still being revised, say so and stop.

- Derive the **Compiled Script** path: `skill.py` in the **Skill Source**'s directory.
  - If it exists, say so — but ask nothing yet: whether to overwrite it is a question for the moment it is about to be written, not for before the source has even been judged.
  - If it does not exist, a `run step 3` or `run step 4` has nothing to check — say so and stop.

- If a `main.py` sits beside the **Skill Source**, say so and leave it — this skill writes only the **Compiled Script**, and removing another runner is the user's call.

- Display the resolved **Skill Source** path and **Compiled Script** path.

- Update the run record with the **step saver**.


## Step 1 - Validate the Skill Source

- Run the **Source Scanner**, `scan_source.py`, on the **Skill Source** resolved in Step 0.
  - Example: `{python} {skillGroups.common}/skills/compile-skill/scripts/scan_source.py --file "{skillGroups.common}/skills/chinese/SKILL.md"`

- Act on the exit code:
  - `0`, valid: continue, keeping the **step inventory** and the **source fingerprint** it printed.
  - `2`, `INVALID`: **stop the skill here** — report the reasons it printed, and write no **Compiled Script**.
  - `64`, no verdict — the command was malformed, or the file is missing or cannot be read: correct the command or the path, and run it again.

- Display the **step inventory** — number and title per step — and any warnings.

- Update the run record with the **step saver**.


## Step 2 - Classify and Compile the Step Actions

- Work from the **step inventory** and the **source fingerprint** Step 1 printed.
  On a `run step 2`, re-derive them by running the **Source Scanner** again, and stop on an `INVALID` verdict exactly as Step 1 would.

- Read the whole **Skill Source**, then the whole **compile SOP**.
  Read it on every run — the **compile SOP**, not the memory of an earlier compile, decides the types and the shape of the **Compiled Script**.

- Do **compile SOP** Step 1 *Classify the Step Actions*, giving it the **Skill Source**, the **step inventory** and, on a recompile, the existing **Compiled Script**'s docstring, with these for the user:
  - Show its classification as a **Classification table**, with columns **Step identifier**, **Title**, **Step Action type**, **Arguments**, **Program** — the program it calls, or the user's decision when it calls none — and **Why** — one line saying what decided the type.
    Its cognitive rows are the **handoff steps**.
  - Put each of its core work or chore questions to the user with a menu: one question per step, quoting what the step does, with these three options, one recommended and the reason given — on a recompile, the default that **compile SOP** Step 1 gives:
    1. **Chore** — this skill writes it into the **Compiled Script**.
    2. **Core work** — the run stops.
    3. **Cognitive** — the classification was wrong, and the step becomes a **handoff step**.

- If the **Compiled Script** already exists and `--force` was not given, say so and ask whether to overwrite it before writing anything — with the **Classification table** in view, so the answer is given knowing what would replace it.
  A refusal ends the run with no **Compiled Script** written.

- Do **compile SOP** Step 2 *Write the Compiled Script*, giving it the classification, the user's decisions and the **source fingerprint** Step 1 printed, and writing to the path Step 0 derived.

- Display the **Compiled Script** path and its size.

- Update the run record with the **step saver**.


## Step 3 - Check the Compiled Script Contracts

- Run the **Contract Checker**, `check_compiled.py`, on the **Skill Source** and the **Compiled Script**.
  - Example: `{python} {skillGroups.common}/skills/compile-skill/scripts/check_compiled.py --source "{skillGroups.common}/skills/chinese/SKILL.md" --script "{skillGroups.common}/skills/chinese/skill.py"`
  - It runs the **Compiled Script** only in the temporary directory of the system, outside the workspace, because the proving run must not find the workspace's `config.yaml`, as run-data-rules.md allows for an isolated test; it removes the directory when done, and runs no deterministic **Step Action**'s real work: Step 4 proves that.

- Act on the exit code:
  - `0`, every check passed: continue.
  - `1`, at least one check failed: report each failing check with what it said, do **compile SOP** Step 3 *Correct the Script* with those checks as its input, and run this step again until it passes.
    Correct the **Compiled Script**.
  - `2`, the **Skill Source** is `INVALID`: stop, exactly as Step 1 would.
  - `4`, the **Compiled Script** is stale: stop, say that the **Skill Source** has changed, and go on as the **compile SOP**'s *Terms and Rules* says.
  - `64`, no verdict — the command was malformed, or a file it names is missing or cannot be read: correct the command or the paths, and run it again.

- Report as not checked, never as passed, the rules **compile SOP** Step 2 *Write the Compiled Script* reviews the **Compiled Script** against, and that it was never edited by hand: no check here or anywhere else proves them.

- If a failure turns out to be a contradiction inside the **compile SOP** itself, say so plainly and leave it for the user to settle in a separate run.

- Display the result: how many checks passed, and the **Step Action** list the **Contract Checker** printed.

- Update the run record with the **step saver**.


## Step 4 - Prove the Deterministic Step Actions

- Run the **Compiled Script** on disk with `--export-schema`, and give the **Step Action** list it prints, with the **Skill Source**, to **compile SOP** Step 4 *Prove the Steps*: it chooses a **side-effect-free input** for each deterministic **Step Action**, or says why the step is not run.
  - Example: `{python} {skillGroups.common}/skills/chinese/skill.py --export-schema`

- Run each step it chose, as it says, with the input it chose: `{python} <Compiled Script> --step <id>`, plus those arguments.
  Give each run's exit code, what it printed and what it wrote back to **compile SOP** Step 4 *Prove the Steps*, which judges it.

- Where it judges a difference to lie in the **Compiled Script**, do **compile SOP** Step 3 *Correct the Script* with that difference as its input, do Step 3 again, then repeat this step.

- Display:
  - The command that runs one **Step Action**: `{python} <Compiled Script> --step <id>`, plus the arguments that step declares.
  - A **Result table** with columns **Step identifier**, **Step Action type** and **Result** — `passed` with what it produced, `not run` with why, or `handoff` for a **handoff step**, naming the source step the user or an agent must perform there.

- Update the run record with the **step saver**, with `--last`, because it is the last step.

- Close with the paths of the **Compiled Script** and of the run record, as clickable Markdown links.
