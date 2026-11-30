---
name: {SKILL_NAME}
description: {SKILL_DESCRIPTION}
---

> [[ASD-STE100_ISSUE9.pdf]]  `2026-10-19`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-26`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: configuration file, folder, forward slash, map, model, parser, run record, run number, save, selector, step file, temp dir, writer step.

# TERMINOLOGY

- **`run step N`** — a selector at the end of a prompt, which identifies one step.
- **Run Number** — the number of one run, `{yymmdd}.{N}`.
- **Working Dir** — the directory for one run, which holds all the working data of the run: its step files, its data files and its temporary files.
- **Temp Dir** — a Working Dir in `temp\` at the root of the workspace.
- **Checkpoint Dir** — a Working Dir in `checkpoints\` at the root of the workspace.
- **Step file** — the `step_{N}.yaml` in the Working Dir.
- **Run record** — the file that records the prompt, the AI model, the time and the result of one run.
- **Handoff file** — a file that a run makes for a different skill, in `handoff\`.
- **MD report** — the Markdown report that a skill writes into the report directory of the workspace, in a folder that has the name of that skill.

# DEDICATED TERMINOLOGY

- **{TERM_1}** — {TERM_1_DEFINITION}
- **{TERM_2}** — {TERM_2_DEFINITION}

# CONFIGURATION

- **{TOOL_1}** — `{TOOL_1_PATH}`.

- **Working Dir** — the Temp Dir, `temp\{SKILL_NAME}\{yymmdd}.{N}\`.
- **Working Dir** — the Checkpoint Dir, `checkpoints\{SKILL_NAME}\{yymmdd}.{N}\`.

- **Step saver** — `{skillGroups.common}\scripts\save_step.py`.
- **Handoff file** — `handoff\{SKILL_NAME}\{yymmdd}.{N}.md`.
- **MD report** — `{reportDir}\{SKILL_NAME}\{REPORT_FILENAME}.md`.

# MUST FOLLOW

- Run the workflow one step at a time, and show the number of each step.
- **Honor a `run step N` selector**: run Step N, and then stop.
  A `run step 0` starts a new run.
  Each other `run step N` continues the last run of the skill.
- Obey [report-md-rules.md]({skillGroups.common}/rules/report-md-rules.md) for the header and the shape of the MD report.
- The **step saver** gets the Run Number, writes the step files and updates the run record, as [save_step.md]({skillGroups.common}/scripts/save_step.md) tells.
- Obey [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) for the Working Dir of a run.
- **The data file of a run is `{STEP_1_OUTPUT}`, in the Working Dir.**
- **Each file in the Working Dir has one writer step only.**
  The step that makes a data file writes the full file, and only that step changes it.
  A subsequent step that makes a decision writes it into its own step file.
  This rule applies also when the decision of the subsequent step replaces the data in that file.
- If more than one step writes into a data file, the first step erases the data of the other steps when it runs again.
  For example, a repair to the parser or a `run step 1` writes the full file again.
  This erases the results of all the subsequent steps, and no message tells you.
- **Before the skill stops, show the paths of the MD report and of the run record.**
  Show only the two paths, and do not show their contents.
  Write the two paths as Markdown links that open with a click.
  - For the **MD report**, show the Markdown link that `{python} {skillGroups.common}/scripts/obsidian_link.py {reportDir}/{SKILL_NAME}/{REPORT_FILENAME}.md --md` prints.
    If the script exits 1, stop, and tell the user to make the root of the workspace an Obsidian vault.
    Step 8 of forge-setup.md in the `common` skill group tells how.
  - For the **run record**, use a link target that starts at the workspace.
    Use the forward slash as the separator in it.
    For example: `[{yymmdd}.{N}.yaml](database/skill-runs/{SKILL_NAME}/{yymmdd}.{N}.yaml)`.
  - Do this for each run, and also for a run of only one step.
    If the MD report file is not there, for example after a `run step 0`, show only the path of the run record.
    If the run stops before it writes the run record, show no path, and tell the user where it stopped.

# Prompt Examples


## Prompt 1

```
/{SKILL_NAME}
```

## Prompt 2

```
/{SKILL_NAME}
run step 0
```

## Prompt 3

```
{NATURAL_LANGUAGE_PROMPT}
```


# Workflow

## Step 0 - Warmup

- Find `{python}`, the Python of the `.venv` at the root of the workspace.
  It is `.venv/bin/python` on macOS and Linux, and `.venv\Scripts\python.exe` on Windows.
  Run each script of the steps that follow with `{python}`.
  Each command runs in a new shell, and a new shell does not use the `.venv` that a different command started.
  If the workspace has no `.venv`, stop.
  Tell the user to make it, as step 3 of forge-setup.md in the `common` skill group tells.

- Read [config.yaml](config.yaml), the configuration file at the root of the workspace, and find these values:
  - **`reportDir`**: the root of the MD reports, from the root of the workspace.
  - **`skillGroups`**: the map from the name of a group to the root of its skills.
  - Replace each `{reportDir}`, `{skillGroups.common}` and `{skillGroups.{SKILL_GROUP}}` in this `SKILL.md` with the value that you found.
    Do this also in the commands and in each link target.
  - If `config.yaml` is missing, or if a necessary key is not in it, stop, and tell the user to supply it.

- Before you run the workflow, make sure that the scripts and files that follow are there.
  - `{skillGroups.{SKILL_GROUP}}\skills\{SKILL_NAME}\scripts\{SCRIPT_PATH_1}`

- The prompt agrees with one of the examples in **Prompt Examples**.
  Parse it, and find these items:
  - {INPUT_1}
  - {INPUT_2}

- If a necessary input is missing, tell the user to supply it.

- Get the Run Number and write the run record with the **step saver**: `{python} {skillGroups.common}/scripts/save_step.py --skill {SKILL_NAME} --new-run --prompt "<canonical skill invocation>" --model "<model>"`.

- Save `step_0.yaml`, with the parsed inputs, the canonical skill invocation, the Run Number and the values from `config.yaml`.

- Update the run record with the **step saver**.


## Step 1 - {STEP_1_TITLE}

- Run the script `{SCRIPT_PATH_1}` with the `{STEP_1_ARG_1}` and `--run` arguments.
  - Example: `{python} {skillGroups.{SKILL_GROUP}}/skills/{SKILL_NAME}/scripts/{SCRIPT_PATH_1} {STEP_1_ARG_1} {STEP_1_ARG_1_VALUE} --run {yymmdd}.{N}`

- The script saves its results as `{STEP_1_OUTPUT}` in the Working Dir.

- Save `step_1.yaml`, with: {STEP_1_CHECKPOINT_FIELDS}.

- Save the MD report file.
  Add a **{STEP_1_SECTION}** section at the end of the file, and show it:
  - **{STEP_1_TABLE} table** with rows:
    - **{ROW_1}**
    - **{ROW_2}**: {ROW_2_RENDER_RULE}

- Update the run record with the **step saver**.


## Step 2 - {STEP_2_TITLE}

- Read the `{STEP_1_OUTPUT}` data file that Step 1 saved in the Working Dir.
  Use {STEP_2_INPUT_KEY} as the input.

- These rules apply to each instruction that follows:
  - {STEP_2_RULE_1}
  - {STEP_2_RULE_2}
  - Make each decision only from the data that you read.
    If you cannot make a decision about {STEP_2_AMBIGUOUS_CASE} from the data, record it as `unknown`.
    Then give the cause, and do not use an estimate.

- For each {STEP_2_ITEM}:
  1. {STEP_2_INSTRUCTION_1}
  2. {STEP_2_INSTRUCTION_2}
  3. {STEP_2_INSTRUCTION_3}

- Write the results into `step_2.yaml`, as `{STEP_2_OUTPUT_KEY}`.

- Save `step_2.yaml`, with: {STEP_2_CHECKPOINT_FIELDS}.

- Save the MD report file.
  Add a **{STEP_2_SECTION}** section at the end of the file, and show it:
  - **Summary line**: {STEP_2_SUMMARY}.
  - **{STEP_2_TABLE} table** with columns:
    - **{COLUMN_1}**
    - **{COLUMN_2}**: {COLUMN_2_RENDER_RULE}
  - **Notes**: {STEP_2_NOTES}

- Update the run record with the **step saver**, with `--last`, because it is the last step.
