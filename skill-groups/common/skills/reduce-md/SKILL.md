---
name: reduce-md
description: Marks each line of a Markdown file as deletable or not, with the place that already gives it and a confidence, and opens a review page on which the user ticks the lines to delete. A script lists the lines and their candidate sources, subagents mark the lines part by part, and a local review server keeps the ticks. Then the skill deletes the ticked lines, has the chinese skill change the twin, runs the checks, and commits only on the user's yes. It marks only text and list lines, never a heading, a fenced block, a table, a frontmatter or a header quote. Use it to make a SKILL.md, a rule file or a README shorter, for example /reduce-md imp-app/SKILL.md.
---

# TERMINOLOGY

Each skill uses these terms with the same definition.

- **`run step N`** — a selector at the end of a prompt, which identifies one step.
- **Run Number** — the number of one run, `{yymmdd}.{N}`.
  `{N}` is the sequence number of the run of this skill on that date, and it starts at 1.
- **Working Dir** — the directory for one run, which holds all the working data of the run: its step files, its data files and its temporary files.
  In this skill, it is the Checkpoint Dir, and **CONFIGURATION** gives it.
  The skill does not remove it.
- **Checkpoint Dir** — a Working Dir in `checkpoints\` at the root of the workspace.
- **Step file** — the `step_{N}.yaml` in the Working Dir.
  Each step writes its outputs there.
  Thus, a subsequent step reads these outputs, and does not calculate them again.
- **Run record** — the file that records the prompt, the AI model, the time and the result of one run.
  The analysis of the efficiency of a skill uses it.

# DEDICATED TERMINOLOGY

The terms that only this skill uses.

- **target file** — the Markdown file that the prompt names, as `<skill>/<file>` or as a path in the workspace.
- **twin** — the `-tw.md` beside the **target file**, when there is one.
- **markable line** — a line of the **target file** that is text or a list item.
  A blank line, a heading, a line of a fenced block, a table row, a line of the frontmatter and a line of the header quote are not markable lines.
- **item** — a list item with the lines below it that are indented more than its first line.
  The first line of an **item** often starts with a bold sentence.
- **part** — a range of lines between two headings, about 120 lines, that one subagent marks.
- **candidate source** — a place that can already give the rule of a line: a line of the same file, or a file that the **target file** names, such as a rule doc or a script.
- **line list** — `lines.json` in the Working Dir: each **markable line** with its number, its text, its **item** and its **part**, and the files that the **target file** names.
- **mark** — the result of one **markable line**:
  - `cut-restated`: a place that a run reads already gives the same rule.
  - `cut-enforced`: a script or a hook stops the error, so the agent cannot do it wrong.
  - `cut-idle`: the line does not change what the agent does.
  - `keep-rule`: a rule that no other place gives to the run.
  - `keep-reason`: a reason that helps the agent to decide an edge case.
  - `keep-example`: an example that the agent needs.
  - `fix-conflict`: the line and a different line tell two different things.
- **confidence** — how sure a **mark** is: `high`, `medium` or `low`.
- **marks file** — `marks-<n>.json` in the Working Dir: the **mark** of each **markable line** of **part** `<n>`, with its source and its **confidence**.
- **review page** — `review.html` in the Working Dir: each **markable line** with its **mark**, its source and its **confidence**, and a tick for each line that can go.
- **status file** — `review-status.json` in the Working Dir: the ticks that the user set on the **review page**.

# CONFIGURATION

The values that this skill uses in a run.

The inputs and tools, which the run reads or runs:

- **Workspace configuration** — the [config.yaml](config.yaml) at the root of the workspace.
- **line lister** — `{skillGroups.common}\skills\reduce-md\scripts\list_lines.py`.
- **review builder** — `{skillGroups.common}\skills\reduce-md\scripts\make_review.py`.
  `build` makes the **review page** from the **marks files**, and `selections` shows the ticks of the **status file**.
- **review server** — `{skillGroups.common}\skills\reduce-md\scripts\review_server.js`, on port 8793.
  It gives each **review page** of the workspace at `http://127.0.0.1:8793/`, and writes the **status file**.
- **cut tool** — `{skillGroups.common}\skills\reduce-md\scripts\apply_cuts.py`.
- **chinese skill** — `{skillGroups.common}\skills\chinese\SKILL.md`.
- **Skill checks** — `{skillGroups.common}\scripts\run_skill_checks.py`.
- **Commit tool** — `{skillGroups.common}\scripts\commit_own.py`.

The working data of a run, which no person and no skill reads after the run:

- **Working Dir** — the Checkpoint Dir, `checkpoints\reduce-md\{yymmdd}.{N}\`.

The last outputs, which a person, a different skill or a subsequent analysis reads:

- **Run record** — `database\skill-runs\reduce-md\{yymmdd}.{N}.yaml`.
- **Step saver** — `{skillGroups.common}\scripts\save_step.py`.
- **target file** and **twin** — the two files that Step 4 changes.

# MUST FOLLOW

- Run the workflow one step at a time, and show the number of each step.
- **Honor a `run step N` selector**: run Step N, and then stop.
  A `run step 0` starts a new run.
  Each other `run step N` continues the last run of the skill.
  It uses the Run Number, the Working Dir and the run record of that run.
  Read the output of each previous step from its step file.
  Do not run a subsequent step.
- The **step saver** gets the Run Number, writes the step files and updates the run record, as [save_step.md]({skillGroups.common}/scripts/save_step.md) tells.
- Obey [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) for the Working Dir of a run.
- **The data files of a run are the line list, the marks files and the review page, in the Working Dir.**
  They are not step files.
- **Each file in the Working Dir has one writer step only.**
  The step that makes a data file writes the full file, and only that step changes it.
  A subsequent step that makes a decision writes it into its own step file.
  It does not add, change or remove a key in a file that a different step wrote.
  This rule applies also when the decision of the subsequent step replaces the data in that file.
  No step writes the **status file**: only the **review server** writes it.
- If more than one step writes into a data file, the first step erases the data of the other steps when it runs again.
  For example, a repair to the parser or a `run step 1` writes the full file again.
  This erases the results of all the subsequent steps, and no message tells you.
- **Steps 0 to 3 do not change the target file or its twin.**
  Step 4 deletes only the lines that the user ticked, and changes a line of a `fix-conflict` only when the user agrees in the chat.
- **Each `cut-restated` and `cut-enforced` mark gives its source as a file and a line.**
  A mark without a source is `keep-rule`.
  A place that only a person reads when a rule changes, such as a rule doc that the run does not read, does not count as a source of `cut-restated`.
- **Commit only on the user's yes, with the Commit tool, and only the files of this run.**
- **Before the skill stops, show the path of the run record.**
  Show only the path, and do not show its contents.
  Write the path as a Markdown link that opens with a click.
  Do not write it as inline code or as plain text.
  - Use a link target that starts at the workspace.
    Use the forward slash as the separator in it.
    For example: `[{yymmdd}.{N}.yaml](database/skill-runs/reduce-md/{yymmdd}.{N}.yaml)`.
  - Do this for each run, and also for a run of only one step.
    If the run stops before it writes the run record, show no path, and tell the user where it stopped.

# Prompt Examples


## Prompt 1

```
/reduce-md
imp-app/SKILL.md
```

## Prompt 2

```
/reduce-md
imp-app/SKILL.md
run step 3
```

## Prompt 3

```
把 imp-app 的 SKILL.md 逐行看哪些可以刪，開 review page 給我勾
```


# Workflow

## Step 0 - Warmup

- Find `{python}`, the Python of the `.venv` at the root of the workspace.
  It is `.venv/bin/python` on macOS and Linux, and `.venv\Scripts\python.exe` on Windows.
  Run each script of the steps that follow with `{python}`.
  Each command runs in a new shell, and a new shell does not use the `.venv` that a different command started.
  If the workspace has no `.venv`, stop.
  Tell the user to make it, as step 3 of forge-setup.md in the `common` skill group tells.

- Read [config.yaml](config.yaml), the configuration file at the root of the workspace, and find this value:
  - **`skillGroups`**: the map from the name of a group to the root of its skills.
    The directory of this skill is `{skillGroups.common}\skills\reduce-md\`.
  - Replace each `{skillGroups.common}` in this `SKILL.md` with the value that you found.
    Do this also in the commands and in each link target.
  - If `config.yaml` is missing, or if a necessary key is not in it, stop, and tell the user to supply it.

- Before you run the workflow, make sure that the scripts and files that follow are there.
  These files are in the directory of the skill, adjacent to this `SKILL.md`.
  - `{skillGroups.common}\skills\reduce-md\scripts\list_lines.py`
  - `{skillGroups.common}\skills\reduce-md\scripts\make_review.py`
  - `{skillGroups.common}\skills\reduce-md\scripts\review_server.js`
  - `{skillGroups.common}\skills\reduce-md\scripts\apply_cuts.py`

- The prompt agrees with one of the examples in **Prompt Examples**.
  Parse it, and find these items:
  - **target file**: line 2 of Prompt 1 and Prompt 2, or the file that Prompt 3 names.
    For `<skill>/<file>`, use `<root>\skills\<skill>\<file>` of the first group of `skillGroups` that has it; otherwise, read it as a path from the root of the workspace.
    It must be a `.md` file that is there, and not a `-tw.md` file.
  - **`run step N`**: the last line of Prompt 2, when there is one.

- If a necessary input is missing, tell the user to supply it.

- Find the **twin** of the **target file**, and the skill that holds the **target file**, when it is in a skill.

- Save the canonical skill invocation, thus the subsequent steps can refer to it.

- Get the Run Number and write the run record with the **step saver**: `{python} {skillGroups.common}/scripts/save_step.py --skill reduce-md --new-run --prompt "<canonical skill invocation>" --model "<model>"`.

- Save `step_0.yaml`, with the **target file**, its **twin**, its skill, the canonical skill invocation and the Run Number.
  The subsequent steps read these values from `step_0.yaml`.
  Thus, a `run step N` can use them, and does not run Step 0 again.

- Update the run record with the **step saver**, which also writes `step_N.yaml` from `--set` and `--json`.


## Step 1 - List the Lines

- Run the **line lister** with the `--file` and `--run` arguments.
  - `--run`: the Run Number of this run, from which the script makes the path of the Working Dir.
  - Example: `{python} {skillGroups.common}/skills/reduce-md/scripts/list_lines.py --file skill-groups/common/skills/imp-app/SKILL.md --run {yymmdd}.{N}`

- The script:
  1. Finds each **markable line**, its **item** and the heading above it.
  2. Divides the file into **parts** at headings, each part about 120 lines, and never inside an **item**.
  3. Finds the files that the **target file** names in a link or in inline code, and that are there.
  4. Saves the results as the **line list**, `lines.json`, in the Working Dir, and shows the number of lines, items and parts.

- Save `step_1.yaml`, with the number of **markable lines**, the **parts** with their first and last line, and the files that the **target file** names.

- Update the run record with the **step saver**, which also writes `step_N.yaml` from `--set` and `--json`.


## Step 2 - Mark the Lines

- Read the **line list** that Step 1 saved in the Working Dir.

- Start one subagent for each **part**, at most 8 at a time, and give each one:
  - the **target file**, the **line list** and the number of its **part**;
  - the definition of each **mark** and of **confidence**, as **DEDICATED TERMINOLOGY** gives them;
  - the path of the **marks file** that it writes, `marks-<n>.json` in the Working Dir.

- These rules apply to each subagent:
  - Read the whole **target file**, and not only the **part**, because a rule is often restated between a step and `# MUST FOLLOW`.
  - Read the files that the **target file** names when a line points to them, and read the code of a script before it says that the script stops an error.
  - Give one **mark** to each **markable line** of the **part**, and no mark to a different line.
  - Give each `cut-restated` and `cut-enforced` mark its source, as `<file>:<line>`.
    Give a `fix-conflict` mark the line that it does not agree with.
  - Give `medium` or `low` to a line of which only one half is restated, and say why in the note.
  - Give `keep-rule` to a line that defines a bold term that a different line of the **target file** still uses: a cut takes the definition from that term.
  - Write the **marks file** as a JSON list of `{"line": N, "mark": "...", "source": "...", "confidence": "...", "note": "..."}`.
    Change no other file.
  - Write each note in Traditional Chinese, because the user reads it on the **review page**.
    Keep a path, a **mark**, code and each term of [tw-keep-english.md]({skillGroups.common}/references/tw-keep-english.md) in English.

- When each subagent stops, make sure that its **marks file** is there.
  For a part without a **marks file**, start its subagent again.

- Save `step_2.yaml`, with the **marks files** and the number of each **mark**.

- Update the run record with the **step saver**, which also writes `step_N.yaml` from `--set` and `--json`.


## Step 3 - Review the Marks

- Make the **review page** with the **review builder**: `{python} {skillGroups.common}/skills/reduce-md/scripts/make_review.py build --run {yymmdd}.{N}`.
  - Exit `0`: it wrote the page, and it shows the number of each **mark**.
  - Exit `1`: a **marks file** does not give one correct **mark** to each **markable line** of its **part**, and the **review builder** shows a `[FAIL]` line for each problem.
    Give the problems to the subagent of that **part**, and run the command again until it exits `0`.
  - Exit `2`: the **review builder** cannot read a file.
    Show the error, and stop.

- The **review page** ticks each `cut-*` line of `high` **confidence**, and does not tick a `cut-*` line of `medium` **confidence**.
  The user cannot tick a line of `low` **confidence** or a `keep-*` line.
  A ticked first line of an **item** also ticks the lines below it.
  The user cannot tick the first line of an **item** with a `fix-conflict` line below it, and the page names each `keep-*` line that a tick on a first line deletes with it.
  Of two `cut-*` lines that each give the other as the source, the page ticks only one: the line in `# MUST FOLLOW` stays, or else the line in a TERMINOLOGY section, or else the earlier line.
  When the user ticks both, the page shows the two lines in red and names them at the top.
  It shows each `fix-conflict` line in a list of its own, with the line that it does not agree with.
  A click on the number of a line, or on a `<file>:<line>` source, shows that file in a panel at the bottom of the page, at that line.

- **Make sure that the review server runs.**
  It gives each **review page** of `checkpoints/reduce-md` below the root of the workspace in which you start it.
  When `node --version` does not operate, tell the user, and give the path of the review page, and not its link.
  - Find if a review server runs: `node {skillGroups.common}/skills/reduce-md/scripts/review_server.js --probe`.
  - Exit `0`: a review server runs.
    Make sure that the root that it shows is the `checkpoints/reduce-md` of this workspace.
    If it is not, tell the user, and give the path of the review page, and not its link.
  - Exit `1`: no program is on port 8793.
    Start a review server in the background, then do the probe again.
    On macOS and Linux, run `nohup node {skillGroups.common}/skills/reduce-md/scripts/review_server.js > /dev/null 2>&1 &`.
    In PowerShell, run `Start-Process node -ArgumentList '{skillGroups.common}/skills/reduce-md/scripts/review_server.js' -WindowStyle Hidden`.
  - Exit `2`: a different program uses port 8793.
    Tell the user, and give the path of the review page, and not its link.

- Show the link of the review page, `http://127.0.0.1:8793/{yymmdd}.{N}/`, as a Markdown link, or its path when no review server runs.
  When the agent has a browser panel, also open the link there.

- Tell the user to tick the lines to delete, and to write `done` in the chat.

- Save `step_3.yaml`, with the path of the **review page** and its link.

- Update the run record with the **step saver**, which also writes `step_N.yaml` from `--set` and `--json`.


## Step 4 - Cut the Lines

- Do this step only when the user writes `done`, or a `run step 4`.

- Show the ticks of the **status file** with the **review builder**: `{python} {skillGroups.common}/skills/reduce-md/scripts/make_review.py selections --run {yymmdd}.{N}`.
  It shows each ticked line, each `fix-conflict` line, and the number of the lines to delete.

- Delete the ticked lines with the **cut tool**: `{python} {skillGroups.common}/skills/reduce-md/scripts/apply_cuts.py --run {yymmdd}.{N}`.
  - It deletes from the **target file** each ticked line, and each line below a ticked first line of an **item**.
  - It refuses a line that is not a **markable line**, and a line that changed after Step 1, and changes nothing then.
  - It shows the lines that it deleted.

- For each `fix-conflict` line, show the two lines, and ask the user which one to change and how.
  Change the **target file** only as the user tells.

- When the **target file** has a **twin**, run the **chinese skill** on the **target file**.
  It changes only the sections that changed, and compares the two files.

- Run the checks of the **target file**:
  - When it is in a skill: `{python} {skillGroups.common}/scripts/run_skill_checks.py <skill>`.
  - When it is not: `{python} {skillGroups.common}/scripts/check_md_style.py <target file>`.
  - Show each `[FAIL]` line, and correct the **target file** or the **twin** until no `[FAIL]` stays.

- Ask the user whether to commit the **target file** and the **twin**.
  On a yes, commit them with the **Commit tool**, with the subject that the user gives.

- Save `step_4.yaml`, with the deleted lines, the changed `fix-conflict` lines, the result of the checks and the commit.

- Update the run record with the **step saver**, with `--last`, because it is the last step.

- Show the path of the run record, as a Markdown link.
