---
name: reduce-md
description: Marks each line of a Markdown file as deletable or not, with the place that already gives it and a confidence, and deletes the lines that the user ticks, in two commands. The mark command lists the lines and their candidate sources with a script, has subagents mark the lines part by part, and opens a review page on which the user ticks the lines to delete, and a local review server keeps the ticks. The cut command then deletes the ticked lines, has the chinese skill change the twin, runs the checks, and commits only on the user's yes. Each step saves a step file, and a run record keeps each command of the run. It marks only text and list lines, never a heading, a fenced block, a table, a frontmatter or a header quote. In the SKILL.md or the README.md of a skill, it does not delete a line that the template also gives. Use it to make a SKILL.md, a rule file or a README shorter, for example /reduce-md imp-app/SKILL.md mark, and then /reduce-md imp-app/SKILL.md cut.
---

# TERMINOLOGY

- **Run Number** — the number of one run, `{yymmdd}.{N}`.
- **Working Dir** — the directory for one run, which holds all the working data of the run: its step files, its data files and its temporary files.
- **Checkpoint Dir** — a Working Dir in `checkpoints\` at the root of the workspace.
- **Step file** — the `step_{N}.yaml` in the Working Dir.
- **Run record** — the file that records the prompt, the AI model, the time and the result of one run.

# DEDICATED TERMINOLOGY

- **target file** — the Markdown file that the prompt names, as `<skill>/<file>` or as a path in the workspace.
- **twin** — the `-tw.md` beside the **target file**, when there is one.
- **markable line** — a line of the **target file** that is text or a list item.
  A blank line, a heading, a line of a fenced block, a table row, a line of the frontmatter and a line of the header quote are not markable lines.
- **list item** — an item of a list, with the lines below it that are indented more than its first line.
  The first line of a **list item** often starts with a bold sentence.
- **part** — a range of lines between two headings, about 120 lines, that one subagent marks.
- **lines.json** — the line list in the Working Dir: each **markable line** with its number, its text, its **list item** and its **part**, and the files that the **target file** names.
- **template line** — a **markable line** of the `SKILL.md` or the `README.md` of a skill that its template, `SKILL-tmp.md` or `README-tmp.md`, also gives.
  A placeholder of the template, such as `{SKILL_NAME}`, agrees with any text.
- **line mark** — the result of one **markable line**:
  - `cut-restated`: a place that a run reads already gives the same rule.
  - `cut-enforced`: a script or a hook stops the error, so the agent cannot do it wrong.
  - `cut-idle`: the line does not change what the agent does.
  - `keep-rule`: a rule that no other place gives to the run.
  - `keep-reason`: a reason that helps the agent to decide an edge case.
  - `keep-example`: an example that the agent needs.
  - `fix-conflict`: the line and a different line tell two different things.
- **confidence** — how sure a **line mark** is: `high`, `medium` or `low`.
- **marks file** — `marks-<n>.json` in the Working Dir: the **line mark** of each **markable line** of **part** `<n>`, with its source and its **confidence**.
- **review.html** — the review page in the Working Dir: each **markable line** with its **line mark**, its source and its **confidence**, and a tick for each line that can go.
- **review-status.json** — the ticks that the user set on **review.html**, in the Working Dir.
- **command** — the word on line 3 of the prompt: `mark` or `cut`.
- **`mark`** — the **command** that lists the **markable lines**, marks them and makes **review.html**.
- **`cut`** — the **command** that deletes the lines that the user ticked on the **review.html** of an earlier `mark`, has the **twin** changed, runs the checks and commits on the user's yes.

# CONFIGURATION

- **list_lines.py** — `{skillGroups.common}\skills\reduce-md\scripts\list_lines.py`.
- **make_review.py** — `{skillGroups.common}\skills\reduce-md\scripts\make_review.py`.
  `build` makes **review.html** from the **marks files**, `selections` shows the ticks of **review-status.json**, and `runs` shows the runs of a **target file** with their state.
- **review_server.js** — `{skillGroups.common}\skills\reduce-md\scripts\review_server.js`, on port 8793.
  It gives each **review.html** of the workspace at `http://127.0.0.1:8793/`, and writes **review-status.json**.
- **apply_cuts.py** — `{skillGroups.common}\skills\reduce-md\scripts\apply_cuts.py`.
- **chinese/SKILL.md** — `{skillGroups.common}\skills\chinese\SKILL.md`.
- **run_skill_checks.py** — `{skillGroups.common}\scripts\run_skill_checks.py`.
- **commit_own.py** — `{skillGroups.common}\scripts\commit_own.py`.
- **check_md_style.py** — `{skillGroups.common}\scripts\check_md_style.py`.
- **tw-keep-english.md** — `{skillGroups.common}\references\tw-keep-english.md`.

- **Working Dir** — the Checkpoint Dir, `checkpoints\reduce-md\{yymmdd}.{N}\`.

- **Run record** — `database\skill-runs\reduce-md\{yymmdd}.{N}.yaml`.
- **save_step.py** — `{skillGroups.common}\scripts\save_step.py`.

# MUST FOLLOW

- Run the workflow one step at a time, and show the number of each step.
- **save_step.py** gets the Run Number, writes the step files and updates the run record, as [save_step.md]({skillGroups.common}/scripts/save_step.md) tells.
- **If a step stops the run after Step 0 writes the run record, that step first runs save_step.py, with `--stopped` and the cause.**
  For a skill without step files, save_step.py changes only the run record.
- Obey [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) for the Working Dir of a run.
- **The data files of a run are lines.json, the marks files and review.html, in the Working Dir.**
  They are not step files.
- **Each file in the Working Dir has one writer step only.**
  The step that makes a data file writes the full file, and only that step changes it.
  A subsequent step that makes a decision writes it into its own step file.
  This rule applies also when the decision of the subsequent step replaces the data in that file.
  No step writes **review-status.json**: only **review_server.js** writes it.
- If more than one step writes into a data file, the first step erases the data of the other steps when it runs again.
  For example, a repair to the parser writes the full file again.
  This erases the results of all the subsequent steps, and no message tells you.
- **Steps 0 to 3 do not change the target file or its twin.**
  Step 4 deletes only the lines that the user ticked, changes a line of a `fix-conflict` only when the user agrees in the chat, and corrects a different line only for a `[FAIL]` of the checks.
- **Each `cut-restated` and `cut-enforced` line mark gives its source as a file and a line.**
  A **line mark** without a source is `keep-rule`.
  A place that only a person reads when a rule changes, such as a rule doc that the run does not read, does not count as a source of `cut-restated`.
- **Commit only on the user's yes, with commit_own.py, and only the files of this run.**
- **Before the skill stops, show the path of the run record.**
  Show only the path, and do not show its contents.
  Write the path as a Markdown link that opens with a click.
  Do not write it as inline code or as plain text.
  - Use a link target that starts at the workspace.
    Use the forward slash as the separator in it.
    For example: `[{yymmdd}.{N}.yaml](database/skill-runs/reduce-md/{yymmdd}.{N}.yaml)`.
  - Do this for each **command**.
    If the run stops before it writes the run record, show no path, and tell the user where it stopped.

# Prompt Examples


## Prompt 1

```
/reduce-md
imp-app/SKILL.md
mark
```

## Prompt 2

```
/reduce-md
imp-app/SKILL.md
cut
```

## Prompt 3

```
把 imp-app 的 SKILL.md 逐行看哪些可以刪，開 review page 給我勾
```

## Prompt 4

```
/reduce-md
imp-app/SKILL.md
cut
261213.2
```


# Workflow

**The command routes the run.**
Step 0 runs always.
The `mark` command runs Steps 1 to 3, and the `cut` command runs Step 4.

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
  - `{skillGroups.common}\skills\reduce-md\scripts\list_lines.py`
  - `{skillGroups.common}\skills\reduce-md\scripts\make_review.py`
  - `{skillGroups.common}\skills\reduce-md\scripts\review_server.js`
  - `{skillGroups.common}\skills\reduce-md\scripts\apply_cuts.py`

- The prompt agrees with one of the examples in **Prompt Examples**.
  Parse it, and find these items:
  - **target file**: line 2 of Prompt 1, Prompt 2 and Prompt 4, or the file that Prompt 3 names.
    For `<skill>/<file>`, use `<root>\skills\<skill>\<file>` of the first group of `skillGroups` that has it; otherwise, read it as a path from the root of the workspace.
    It must be a `.md` file that is there, and not a `-tw.md` file.
    Write its path with `/` in each command that follows and in `step_0.yaml`: a `\` in a path breaks in bash and zsh.
  - **command**: line 3 of Prompt 1, Prompt 2 and Prompt 4.
    A prompt such as Prompt 3 is a `mark` when it asks for the review page, and a `cut` when it asks to delete the ticked lines.
  - **Run Number**: line 4 of Prompt 4, for a `cut`, when there is one.

- If a necessary input is missing, tell the user to supply it.

- For a `mark`:
  - Find the **twin** of the **target file**, and the skill that holds the **target file**, when it is in a skill.
  - Get the Run Number and write the run record with **save_step.py**: `{python} {skillGroups.common}/scripts/save_step.py --skill reduce-md --new-run --prompt "<canonical skill invocation>" --model "<model>"`.
  - Save `step_0.yaml`, with the **target file** as `target`, its **twin** as `twin`, its skill, the canonical skill invocation and the Run Number.
  - Update the run record with **save_step.py**.

- For a `cut`:
  - Find the runs of the **target file** with **make_review.py**: `{python} {skillGroups.common}/skills/reduce-md/scripts/make_review.py runs --file <target file>`.
    It shows the runs as JSON, the newest first, each with its `state`: `started`, `listed`, `marked`, `page made` or `cut`.
    A `cut` that stopped does not change the state of its run.
  - Use the run that line 4 of the prompt gives, or else the first run with the state `page made`.
    That run must have the state `page made`: it has **review.html**, and no `cut` completed in it.
  - When no run agrees, stop, and tell the user to run the `mark` command first, for example:
    `/reduce-md` and `<target file>` and `mark`, on three lines.
  - Do not get a new Run Number, and do not save `step_0.yaml`.
    The `cut` continues the run of its `mark`, with the same Run Number and Working Dir.
    Read the **twin** and the skill from the `step_0.yaml` of that run.
  - Show the Run Number, and go to Step 4.


## Step 1 - List the Lines

- Run **list_lines.py** with the `--file` and `--run` arguments.
  - Example: `{python} {skillGroups.common}/skills/reduce-md/scripts/list_lines.py --file skill-groups/common/skills/imp-app/SKILL.md --run {yymmdd}.{N}`

- The script:
  1. Finds each **markable line**, its **list item** and the heading above it.
  2. Divides the file into **parts** at headings, each part about 120 lines, and never inside a **list item**.
  3. Finds the files that the **target file** names in a link or in inline code, and that are there.
  4. Gives each **template line** the line of the template that it agrees with, as `<template>:<line>`.
  5. Saves the results as **lines.json** in the Working Dir, and shows the number of lines, **list items**, **parts** and **template lines**.

- Save `step_1.yaml`, with the number of **markable lines** and of **template lines**, the **parts** with their first and last line, and the files that the **target file** names.

- Update the run record with **save_step.py**.


## Step 2 - Mark the Lines

- Read **lines.json**, which Step 1 saved in the Working Dir.

- Start one subagent for each **part**, at most 8 at a time, and give each one:
  - the **target file**, **lines.json** and the number of its **part**;
  - the definition of each **line mark** and of **confidence**, as **DEDICATED TERMINOLOGY** gives them;
  - the path of the **marks file** that it writes, `marks-<n>.json` in the Working Dir.

- These rules apply to each subagent:
  - Read the whole **target file**, and not only the **part**, because a rule is often restated between a step and `# MUST FOLLOW`.
  - Read the files that the **target file** names when a line points to them, and read the code of a script before it says that the script stops an error.
  - Give one **line mark** to each **markable line** of the **part**, and no **line mark** to a different line.
  - Give each `cut-restated` and `cut-enforced` **line mark** its source, as `<file>:<line>`.
    Give a `fix-conflict` **line mark** the line that it does not agree with.
  - Give `medium` or `low` to a line of which only one half is restated, and say why in the note.
  - Give `keep-rule` to a line that defines a bold term that a different line of the **target file** still uses: a cut takes the definition from that term.
  - Mark a **template line** as each other line, and give its line of the template in the note: the **line mark** tells whether the template can lose the line.
  - Write the **marks file** as a JSON list of `{"line": N, "mark": "...", "source": "...", "confidence": "...", "note": "..."}`.
    Change no other file.
  - Write each note in Traditional Chinese, because the user reads it on **review.html**.
    Keep a path, a **line mark**, code and each term of [tw-keep-english.md]({skillGroups.common}/references/tw-keep-english.md) in English.

- When each subagent stops, make sure that its **marks file** is there.
  For a part without a **marks file**, start its subagent again.

- Save `step_2.yaml`, with the **marks files** and the number of each **line mark**.

- Update the run record with **save_step.py**.


## Step 3 - Make the Review Page

- Make **review.html** with **make_review.py**: `{python} {skillGroups.common}/skills/reduce-md/scripts/make_review.py build --run {yymmdd}.{N}`.
  - Exit `0`: it wrote the page, and it shows the number of each **line mark**.
  - Exit `1`: a **marks file** does not give one correct **line mark** to each **markable line** of its **part**, and **make_review.py** shows a `[FAIL]` line for each problem.
    Give the problems to the subagent of that **part**, and run the command again until it exits `0`.
  - Exit `2`: **make_review.py** cannot read a file.
    Show the error, and stop.

- **review.html** ticks each `cut-*` line of `high` **confidence**, and does not tick a `cut-*` line of `medium` **confidence**.
  The user cannot tick a line of `low` **confidence** or a `keep-*` line.
  A ticked first line of a **list item** also ticks the lines below it.
  The user cannot tick a **template line**, or the first line of a **list item** with a **template line** below it, because the line goes from the template first, and then from each skill.
  The page names each `cut-*` **template line** at the top, with its line of the template.
  The user cannot tick the first line of a **list item** with a `fix-conflict` line or a `keep-*` line below it, because a tick on it deletes that line.
  A `cut-restated` or `cut-enforced` line loses its rule when the cut also takes each source of it in the **target file**, and each source of those sources; a source in a different file stays.
  The page ticks no such line first: of its lines, the one whose stay leaves the fewest such lines stays, and then the line in `# MUST FOLLOW`, or else the line in a TERMINOLOGY section, or else the earlier line.
  When the user ticks such a line, the page shows its lines in red and names them at the top.
  It shows each `fix-conflict` line in a list of its own, with the line that it does not agree with.
  A click on the number of a line, or on a `<file>:<line>` source, shows that file in a panel at the bottom of the page, at that line.

- **Make sure that review_server.js runs.**
  It gives each **review.html** of `checkpoints/reduce-md` below the root of the workspace in which you start it.
  When `node --version` does not operate, tell the user, and give the path of review.html, and not its link.
  - Find if review_server.js runs: `node {skillGroups.common}/skills/reduce-md/scripts/review_server.js --probe`.
  - Exit `0`: review_server.js runs.
    Make sure that the root that it shows is the `checkpoints/reduce-md` of this workspace.
    If it is not, tell the user, and give the path of review.html, and not its link.
  - Exit `1`: no program is on port 8793.
    Start review_server.js in the background, then do the probe again.
    On macOS and Linux, run `nohup node {skillGroups.common}/skills/reduce-md/scripts/review_server.js > /dev/null 2>&1 &`.
    In PowerShell, run `Start-Process node -ArgumentList '{skillGroups.common}/skills/reduce-md/scripts/review_server.js' -WindowStyle Hidden`.
  - Exit `2`: a different program uses port 8793.
    Tell the user, and give the path of review.html, and not its link.

- Show the link of review.html, `http://127.0.0.1:8793/{yymmdd}.{N}/`, as a Markdown link, or its path when no review_server.js runs.
  When the agent has a browser panel, also open the link there.

- Tell the user to tick the lines to delete, and then to run the `cut` command.
  Show the command as a block of three lines: `/reduce-md`, the **target file** as the prompt gave it, and `cut`.

- Save `step_3.yaml`, with the path of **review.html** and its link.

- Update the run record with **save_step.py**, with `--last`, because it is the last step of the `mark` command.
  The `mark` command ends here, and it does not stop the run.

- Show the path of the run record, as a Markdown link.


## Step 4 - Cut the Lines and Commit

- Do this step only for the `cut` command.

- Show the ticks of **review-status.json** with **make_review.py**: `{python} {skillGroups.common}/skills/reduce-md/scripts/make_review.py selections --run {yymmdd}.{N}`.
  It shows each ticked line, each `fix-conflict` line, and the number of the lines to delete.
  It also shows each tick that it leaves out with its cause, each line whose rule the cut takes, and each numbered item that **apply_cuts.py** numbers again.

- Delete the ticked lines with **apply_cuts.py**: `{python} {skillGroups.common}/skills/reduce-md/scripts/apply_cuts.py --run {yymmdd}.{N}`.
  - It deletes from the **target file** each ticked line, and each line below a ticked first line of a **list item**.
  - It refuses a line that is not a **markable line**, and a line that changed after Step 1, and changes nothing then.
    Then stop, with `--stopped`, and tell the user to run the `mark` command again on the **target file**.
  - It refuses a cut that takes the rule of a line, as Step 3 tells, and changes nothing then.
    Tell the user to untick one line of each on **review.html**, and run it again.
  - It numbers again the numbered items that stay in a list from which it deletes an item.
  - It does not delete a line that the user cannot tick, such as a **template line**.
  - It shows the lines that it deleted.

- For each `fix-conflict` line, show the two lines, and ask the user which one to change and how.
  Change the **target file** only as the user tells.

- When the **target file** has a **twin**, do the steps of **chinese/SKILL.md** on the **target file**, so that the twin loses the same lines.

- Run the checks of the **target file**:
  - When it is in a skill: `{python} {skillGroups.common}/scripts/run_skill_checks.py <skill>`.
  - When it is not: `{python} {skillGroups.common}/scripts/check_md_style.py <target file>`.
  - Show each `[FAIL]` line, and correct the **target file** or the **twin** until no `[FAIL]` stays.

- Ask the user whether to commit the **target file** and the **twin**.
  On a yes, commit them with **commit_own.py**, with the subject that the user gives.

- Save `step_4.yaml`, with the deleted lines, the changed `fix-conflict` lines, the result of the checks and the commit.

- Update the run record with **save_step.py**, with `--prompt`, `--model` and `--last`, because it is the first save and the last step of the `cut` command.
  The run record gets one more item in `prompts`, as rules 4, 11 and 12 of [save_step.md]({skillGroups.common}/scripts/save_step.md) tell.
  When Step 4 stops, its save with `--stopped` is its first save, and it also gives `--prompt` and `--model`.

- Show the path of the run record, as a Markdown link.
