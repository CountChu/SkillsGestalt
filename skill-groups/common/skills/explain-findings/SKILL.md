---
name: explain-findings
description: Turns a list of findings into an HTML page that a person can read - the list can be a task file, a file of a run such as a facts.yaml or a report, or a list in the prompt. For each finding it writes a plain explanation, where it is and the fix, and picks the source lines it is about; render_findings.py reads those lines from the files or from a git revision, and draws them formatted, with line numbers and the lines of the problem highlighted. The run then reads each highlighted line again, and corrects a line that is not the one the finding is about. A finding can also be a question with options, the recommended option first: then review_server.js serves the page on port 8793 and keeps the answers that the user picks, and the run reads them back. It writes findings.yaml, findings.html and highlights.yaml in its Checkpoint Dir, review_server.js writes answers.json there, and the run writes its run record.
---

# TERMINOLOGY

- **`run step N`** — a selector at the end of a prompt, which identifies one step.
- **Run Number** — the number of one run, `{yymmdd}.{N}`.
- **Working Dir** — the directory for one run, which holds all the working data of the run: its step files, its data files and its temporary files.
- **Checkpoint Dir** — a Working Dir in `checkpoints\` at the root of the workspace.
- **Step file** — the `step_{N}.yaml` in the Working Dir.
- **Run record** — the file that records the prompt, the AI model, the time and the result of one run.

# DEDICATED TERMINOLOGY

- **finding** — one item that the run explains: a problem, a gap in a rule or a small defect that a check, a task or the user found.
  A finding with **options** is a **question**.
- **question** — a finding that asks the user to make a decision, such as a decision that the rules of the workspace tell the agent to ask about before a change.
- **option** — one answer to a **question**: a label and a description of what it changes; the first option of each question is the **recommended option**.
- **answer** — the **option** that the user picks for a **question**, with a comment that can be empty.
- **source** — the list of findings that the prompt names: a file of the workspace, such as a task file or a file of a run, or a list in the prompt or in the conversation above it, such as the questions that the conversation was about to ask.
- **excerpt** — the lines that a finding is about, with the lines of the problem: a range of lines of a file as it is now, a range of lines of a file at a git revision, or a text that is in no file, such as the output of a scan that is gone.
- **highlighted line** — a line of an excerpt that the page shows as the line of the problem.
- **findings.yaml** — the findings as data, which Step 1 writes and **render_findings.py** reads: the title of the page, a line on where the findings come from, and for each finding its number, its kind, its title, its state, its plain explanation, its excerpts, where it is, and its fix.
- **findings.html** — the page that **render_findings.py** writes: a summary table, and then one card for each finding, with its excerpts formatted; with **questions**, also their options, a box for a comment, and a button that saves the choices.
- **highlights.yaml** — the list that **render_findings.py** writes of each **highlighted line**, with its finding, its excerpt, its file, its line number and its text.
- **render_findings.py** — the script that reads **findings.yaml**, reads each excerpt from its file or its git revision, and writes **findings.html** and **highlights.yaml**; with `--answers`, it prints the **answers** of **answers.json**.
- **answers.json** — the **answers** that **findings.html** sends, which **review_server.js** writes; no step writes it.
- **review_server.js** — the local server that serves every **findings.html** of the workspace and the files that its excerpts link to, and writes **answers.json**; it needs Node.js, and it keeps running after the run ends.

# CONFIGURATION

- **render_findings.py** — `{skillGroups.common}\skills\explain-findings\scripts\render_findings.py`.

- **Working Dir** — the Checkpoint Dir, `checkpoints\explain-findings\{yymmdd}.{N}\`, which holds **findings.yaml**, **findings.html**, **highlights.yaml** and **answers.json**.
- **findings.yaml** — `findings.yaml` in the **Working Dir**.
- **findings.html** — `findings.html` in the **Working Dir**.
- **highlights.yaml** — `highlights.yaml` in the **Working Dir**.
- **answers.json** — `answers.json` in the **Working Dir**.

- **save_step.py** — `{skillGroups.common}\scripts\save_step.py`.
- **Run record** — `database\skill-runs\explain-findings\{yymmdd}.{N}.yaml`.

# MUST FOLLOW

- Run the workflow one step at a time, and show the number of each step.
- **Honor a `run step N` selector**: run Step N, and then stop.
  A `run step 0` starts a new run.
  Each other `run step N` continues the last run of the skill.
- **save_step.py** gets the Run Number, writes the step files and updates the run record, as [save_step.md]({skillGroups.common}/scripts/save_step.md) tells.
- Obey [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) for the Working Dir of a run.
- **The data files of a run are findings.yaml, findings.html, highlights.yaml and answers.json, in the Working Dir.**
- **Each file in the Working Dir has one writer only.**
  The step that makes a data file writes the full file, and only that step changes it; **review_server.js**, never a step, writes **answers.json**.
  A subsequent step that makes a decision writes it into its own step file.
  This rule applies also when the decision of the subsequent step replaces the data in that file.
- If more than one step writes into a data file, the first step erases the data of the other steps when it runs again.
  For example, a repair to the parser or a `run step 1` writes the full file again.
  This erases the results of all the subsequent steps, and no message tells you.
- **The run never picks an answer for the user.**
  The page shows the **recommended option** of each question as picked, but only the answers that the user saves or gives in the chat are answers.
- **Before the skill stops, show the paths of findings.html and of the run record.**
  Show only the two paths, and do not show their contents.
  Write the two paths as Markdown links that open with a click.
  - Use link targets that start at the workspace.
    Use the forward slash as the separator in them.
    For example: `[findings.html](checkpoints/explain-findings/{yymmdd}.{N}/findings.html)` and `[{yymmdd}.{N}.yaml](database/skill-runs/explain-findings/{yymmdd}.{N}.yaml)`.
  - Do this for each run, and also for a run of only one step.
    If **findings.html** is not there, for example after a `run step 0`, show only the path of the run record.
    If the run stops before it writes the run record, show no path, and tell the user where it stopped.

# Prompt Examples


## Prompt 1

```
/explain-findings
tasks/Task 216.md
```

## Prompt 2

```
/explain-findings
tasks/Task 216.md
run step 0
```

## Prompt 3

```
把 Task 216 的 6 件事整理成 html，附上出問題的原文
```

## Prompt 4

```
給我 review page
```

## Prompt 5

```
/explain-findings
run step 4
```


# Workflow

## Step 0 - Warmup

- Find `{python}`, the Python of the `.venv` at the root of the workspace.
  It is `.venv/bin/python` on macOS and Linux, and `.venv\Scripts\python.exe` on Windows.
  Run each script of the steps that follow with `{python}`: **render_findings.py** needs `PyYAML`.
  Each command runs in a new shell, and a new shell does not use the `.venv` that a different command started.
  If the workspace has no `.venv`, stop.
  Tell the user to make it, as step 3 of forge-setup.md in the `common` skill group tells.

- Read [config.yaml](config.yaml), the configuration file at the root of the workspace, and find this value:
  - **`skillGroups`**: the map from the name of a group to the root of its skills.
  - Replace each `{skillGroups.common}` in this `SKILL.md` with the value that you found.
    Do this also in the commands and in each link target.
  - If `config.yaml` is missing, or if `skillGroups` is not in it, stop, and tell the user to supply it.

- Before you run the workflow, make sure that the scripts and files that follow are there.
  - `{skillGroups.common}\skills\explain-findings\scripts\render_findings.py`
  - `{skillGroups.common}\skills\explain-findings\scripts\render_findings.md`
  - `{skillGroups.common}\skills\explain-findings\scripts\review_server.js`

- The prompt agrees with one of the examples in **Prompt Examples**.
  Parse it, and find these items:
  - The **source**: line 2 of Prompt 1 and Prompt 2; in Prompt 3, the file or the list that the sentence names, such as the findings of Task 216.
    When the sentence names a task, the source is its file in `tasks\`.
  - In Prompt 4, the **source** is the questions that the conversation above the prompt asked or was about to ask; the run makes each of them a **question**.
  - The `run step N` selector: line 3 of Prompt 2, or line 2 of Prompt 5.

- If the prompt names no **source**, tell the user to supply it.

- Get the Run Number and write the run record with **save_step.py**: `{python} {skillGroups.common}/scripts/save_step.py --skill explain-findings --new-run --prompt "<canonical skill invocation>" --model "<model>"`.

- Save `step_0.yaml`, with the **source**, the canonical skill invocation, the Run Number and the value of `skillGroups.common`.

- Update the run record with **save_step.py**.


## Step 1 - Write the findings

- Read the **source** that `step_0.yaml` gives.
  When it is a file, read it all, and read each file that it names as the place of a finding.

- These rules apply to each instruction that follows:
  - Write in the language of the user.
  - Find each line number with a search of the file, such as `grep -n` or, in PowerShell, `Select-String -Pattern`, and never from memory or from the line number that the **source** gives: a later change can move the line.
    When the text moved, use the line number that it has now, and say in the label that it moved.
    When the text is gone, find the commit that changed it, such as with `git log -S "<text>"`, and give the revision before it, as `<commit>^`.
  - Give an excerpt as a text only when no file and no revision holds its lines, such as the output of a scan whose files were deleted, and say so in its label.
  - Make each decision only from the data that you read.
    If you cannot find the lines that a finding is about, write the finding without an excerpt, and give the cause in its state.

- For each **finding** of the **source**:
  1. Give it a number, a kind, such as a false positive, a gap in a rule or a small defect, a short title, and its state now.
  2. Write a plain explanation of two or three sentences: what the check or the rule does, what goes wrong, and what that causes.
     For a **question**, write also its `explain`, for a reader who does not know the files: in four parts, each opened by a `####` heading - what the question asks, in one sentence; the background that the reader needs; where the problem is, with an example or a table when one makes it clearer; and a table of the **options**, with what each one changes, what it costs and which one is recommended.
     A finding that is not a question can have an `explain` too, without the table of options.
  3. Choose its excerpts: the lines of the problem, with one or two lines around them when they make the problem clear, and the lines of the rule or the code that causes it.
     Give each excerpt a label that says what it shows, the file and the lines, and the language of its lines, as `lang` in [render_findings.md]({skillGroups.common}/skills/explain-findings/scripts/render_findings.md) gives.
  4. Write where the cause is, and the fix.
     For a **question**, write them only when they help the user to decide.
  5. When the finding is a **question**, write two or more **options**, the **recommended option** first, each with a short label and one or two sentences on what it changes and what it costs.
     Ask each question that the rules of the workspace tell you to ask, and no question that the user already answered.
     If you cannot recommend an option, put the option that changes the least first, and say in its description that no option is recommended.

- Write **findings.yaml** in the Working Dir, in the shape that [render_findings.md]({skillGroups.common}/skills/explain-findings/scripts/render_findings.md) gives.

- Save `step_1.yaml`, with the path of **findings.yaml**, the number of findings, the number of **questions** and the number of excerpts.

- Update the run record with **save_step.py**.


## Step 2 - Draw the page

- Run the script `{skillGroups.common}\skills\explain-findings\scripts\render_findings.py` with the `--findings` and `--out-dir` arguments.
  - Example: `{python} {skillGroups.common}/skills/explain-findings/scripts/render_findings.py --findings "checkpoints/explain-findings/{yymmdd}.{N}/findings.yaml" --out-dir "checkpoints/explain-findings/{yymmdd}.{N}"`
  - If it exits `2`, show what it printed: **findings.yaml** is not there, is not YAML or has a wrong shape, an excerpt names a file, a revision, a line range or a highlighted line that is not there, or no directory from the current directory up is the root of the workspace.
    Then update the run record with **save_step.py**, with `--stopped "<why>"`, and stop: a `run step 1` corrects **findings.yaml**.

- The script saves **findings.html** and **highlights.yaml** in the Working Dir.

- When a finding is a **question**, **make sure review_server.js runs**: it serves **findings.html** and keeps the **answers**.
  It serves `checkpoints/explain-findings` under the root of the workspace it is started in, so start it from the workspace root.
  When `node --version` fails, say so, and give the path of **findings.html** in place of its link: the page then cannot save, and the user gives the choices in the chat.
  - Ask whether one answers: `node {skillGroups.common}/skills/explain-findings/scripts/review_server.js --probe`.
  - Exit `0`: one answers; check that the root it prints is this workspace's `checkpoints/explain-findings`, and otherwise say so and give the path in place of the link.
  - Exit `1`: nothing answers, so start one in the background, and ask again.
    On macOS and Linux, run `nohup node {skillGroups.common}/skills/explain-findings/scripts/review_server.js > /dev/null 2>&1 &`; in PowerShell, run `Start-Process node -ArgumentList '{skillGroups.common}/skills/explain-findings/scripts/review_server.js' -WindowStyle Hidden`.
  - Exit `2`: another program holds port 8793; say so, and give the path in place of the link.
  - Display the link of **findings.html**, `http://127.0.0.1:8793/{yymmdd}.{N}/`, as a clickable Markdown link, or its path when no **review_server.js** runs.
    When the agent has a browser panel, open the link there as well.

- Save `step_2.yaml`, with the paths of **findings.html** and **highlights.yaml**, the number of **highlighted lines**, and the link of **findings.html** or the cause when no **review_server.js** runs.

- Update the run record with **save_step.py**.


## Step 3 - Check the highlighted lines

- Read **highlights.yaml**, and read **findings.yaml** for the plain explanation and the label of each excerpt.

- For each **highlighted line**, decide if its text is the line that the finding and the label of its excerpt are about.
  A line is wrong when its text says something different, for example because the line moved, or because the range starts one line early or late.

- When a line is wrong, do Step 1 again with only that correction, and then Step 2 and this step again.
  Do this at most two times.
  If a line is still wrong after the second time, show each wrong line with its finding, update the run record with **save_step.py**, with `--stopped "<why>"`, and stop.

- Save `step_3.yaml`, with the number of highlighted lines that you read, each wrong line that you corrected, and the number of times that you did Step 1 again.

- When no finding is a **question**, update the run record with **save_step.py**, with `--last`, because the run has no answer to read, and stop.

- Otherwise, update the run record with **save_step.py**.
  Then tell the user to pick an option for each question on the page, and then to say that the choices are made, or to give the choices in the chat.
  The page saves nothing until the user changes a question or presses its save button, so tell the user to press it when the recommended options are the answers.
  Wait for the user: when the user comes back later, `run step 4` continues the run.


## Step 4 - Read the answers

- When the user gave the choices in the chat, such as "all recommended" or "3: B", read the **answers** from them.
  Otherwise, read **answers.json** with **render_findings.py**: `{python} {skillGroups.common}/skills/explain-findings/scripts/render_findings.py --findings "checkpoints/explain-findings/{yymmdd}.{N}/findings.yaml" --out-dir "checkpoints/explain-findings/{yymmdd}.{N}" --answers`.
  - Exit `0`: each **question** has an answer, and the script prints one line for each: the `n`, the letter and the label of the option, and the comment.
  - Exit `1`: some questions have no answer, and the script prints them; ask the user about only those questions, in the chat.
  - Exit `2`: **answers.json** is not there or cannot be read; tell the user to save the page or to give the choices in the chat, and wait.

- When the user changed a question in a comment, such as an option that the page did not give, use the comment, and say so.

- Show the **answers** in the chat, one line for each question, in the order of **findings.yaml**.
  Then go back to the work that asked the questions: it uses the answers.

- Save `step_4.yaml`, with each answer: the `n` of the question, the letter of the option, its label and the comment.

- Update the run record with **save_step.py**, with `--last`, because it is the last step.
