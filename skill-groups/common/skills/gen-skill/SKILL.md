---
name: gen-skill
description: Creates a new skill from the SKILL and README templates - it parses the skill name and description from the prompt, asks which outputs the skill produces, which Working Dir it uses and whether it gets 繁體中文 twins, copies the SKILL template into the skillGroups root the user confirms and replaces every placeholder with the workflow it infers from the conversation above the prompt, and creates a stub for each script or reference that workflow names. It then writes the skill's README.md from the README template - its Dataflow, each step's Purpose, the files each step uses, what changes together, and the files its header quote declares, whose fingerprints depends_on.py records. A skill of the same name is overwritten only on the user's yes. When the user asked for twins, the chinese skill writes SKILL-tw.md and README-tw.md, may add a term to the keep-English list, and commits the twins on the user's yes. Last, locate.py makes sure that an agent finds the new skill. Every run writes its run record.
---

# TERMINOLOGY

- **Run Number** — the number of one run, `{yymmdd}.{N}`.
- **Working Dir** — the directory for one run, which holds all the working data of the run: its step files, its data files and its temporary files.
- **Temp Dir** — a Working Dir in `temp\` at the root of the workspace.
- **Checkpoint Dir** — a Working Dir in `checkpoints\` at the root of the workspace.
- **Step file** — the `step_{N}.yaml` in the Working Dir.
- **Run record** — the file that records the prompt, the AI model, the time and the result of one run.
- **MD report** — the Markdown report that a skill writes into the report directory of the workspace, in a folder that has the name of that skill.

# DEDICATED TERMINOLOGY

- **SKILL-tmp.md** — the template file Step 2 copies into the new skill's `SKILL.md`.
  Its placeholders are what Step 3 replaces, so its shape is the shape every generated `SKILL.md` starts from.
- **README-tmp.md** — the template file Step 5 copies into the new skill's `README.md`: the part of a skill that a run does not need, and a change does.
  Its placeholders are what Step 5 replaces.
- **placeholder** — a `{PLACEHOLDER}` token in either template standing where a real value goes: a capital letter and one or more capital letters, digits and underscores, between braces.
  The name `{PLACEHOLDER}` itself only ever talks about placeholders and is never one, and lowercase braces such as `{skillGroups.common}` are values resolved at run time; `{N}`, as in `{yymmdd}.{N}` and `step_{N}.yaml`, is part of a value a template keeps.
- **Skill group** — the `skillGroups` key whose root the new skill is written under.
- **new skill directory** — the directory this skill creates and fills: the new skill's `SKILL.md`, its `README.md`, and any supporting file beside them.
- **TW twins** — the `SKILL-tw.md` and `README-tw.md` that Step 6 has the `chinese` skill write beside the generated `SKILL.md` and `README.md`.
- **depends_on.py** — the shared `depends_on.py`: it reads the header quote of a file, fingerprints the files it declares, and records each date and fingerprint.
- **locate.py** — the shared `locate.py`: it finds the `SKILL.md` of a skill from its name, in the skill groups of `skillGroups`, as an agent finds a skill.
- **stub** — the file Step 4 writes for a script or a reference that a step of the new skill names, so that the file is there before anyone writes it.
  A script stub opens with a comment that names the step that runs it and what that step says it does, and then stops with an error that says the script is not written yet.
  A reference stub has a heading and one line that names the step that reads it and what that step reads from it.

# CONFIGURATION

- **SKILL-tmp.md** — `{skillGroups.common}\templates\SKILL-tmp.md`.
- **README-tmp.md** — `{skillGroups.common}\templates\README-tmp.md`.
- **depends_on.py** — `{skillGroups.common}\scripts\depends_on.py`.
- **locate.py** — `{skillGroups.common}\scripts\locate.py`.
- **DFD.md** — `{skillGroups.common}\references\DFD.md`.
- **data-types.md** — `{skillGroups.common}\references\data-types.md`.
- **skill-writing.md** — `{skillGroups.common}\rules\skill-writing.md`.
- **chinese/SKILL.md** — `{skillGroups.common}\skills\chinese\SKILL.md`.

- **Run record** — `database\skill-runs\gen-skill\{yymmdd}.{N}.yaml`.
- **save_step.py** — `{skillGroups.common}\scripts\save_step.py`.
- **new skill directory** — `{skillGroups[<group>]}\skills\<skill-name>\`, where `<group>` is the **Skill group** chosen in Step 0.
- **TW twins** — `SKILL-tw.md` and `README-tw.md`, in the **new skill directory**.

# MUST FOLLOW

- Run the workflow one step at a time, and show the number of each step.
- **This skill has no `run step N` selector — every run is a whole run.**
  Every step feeds the next and none of them is expensive, so there is nothing worth resuming into.
  Never invent a step selector for it.
- **This skill produces neither an MD report nor step files.**
  Its output is the **new skill directory**: the `SKILL.md` Step 2 copies and Step 3 fills in, any **stub** Step 4 creates in `scripts\` or `references\`, the `README.md` Step 5 writes, and the **TW twins** when the user asked for them in Step 1.
  Beside it, every run writes its own **Run record**.
- **save_step.py** gets the Run Number and writes the run record, as [save_step.md]({skillGroups.common}/scripts/save_step.md) tells.
- Obey [skill-writing.md]({skillGroups.common}/rules/skill-writing.md) for how Step 3 and Step 5 write the new `SKILL.md` and `README.md`.
- **Before the skill stops, show the path of the run record.**
  Show only the path, and do not show its contents.
  Write the path as a Markdown link that opens with a click.
  Do not write it as inline code or as plain text.
  - Use a link target that starts at the workspace.
    Use the forward slash as the separator in it.
    For example: `[{yymmdd}.{N}.yaml](database/skill-runs/gen-skill/{yymmdd}.{N}.yaml)`.
  - Do this for each run, and also for a run that stops early.
- **The generated `SKILL.md` never links to its `README.md`.**
  A skill loads its whole `SKILL.md` each time it runs, and a link would lead a run into a file that holds nothing a run needs.
- **The new skill's `SKILL.md` and `README.md` carry none of a template's STE marks.**
  A template in ASD-STE100 Simplified Technical English declares `[[ASD-STE100_ISSUE9.pdf]]` and `[[ste-custom]]` in its header quote, and has a header note that says it is in STE and lists its Technical words.
  Step 2 and Step 5 drop those two header-quote lines and the whole header note from the copy: what this skill writes into the new files is never checked as STE, so the marks would claim a check that nobody made.
  Step 7 reads the four new files again, and removes a mark that is left.
- **Never write the date or the fingerprint in a header quote by hand.**
  **depends_on.py** writes them in Step 5, once the `README.md` it vouches for is written; a fingerprint typed in vouches for a reading nobody made.
- **Never write the TW twins by hand: Step 6 delegates them to the `chinese` skill, and rule 13 of `hooks.md` stops a twin that no run of chinese wrote.**

# Prompt Examples


## Prompt 1

```
/gen-skill
compare-builds
Compare two pipeline builds and report differences.
```

## Prompt 2

```
/gen-skill
Compare two pipeline builds and report differences.
example:
/compare-builds
https://dev.azure.com/contoso/Firmware/_build/results?buildId=1234567&view=results
https://dev.azure.com/contoso/Firmware/_build/results?buildId=1234500&view=results
```


# Workflow

## Step 0 - Warmup

- Find `{python}`, the Python of the `.venv` at the root of the workspace.
  It is `.venv/bin/python` on macOS and Linux, and `.venv\Scripts\python.exe` on Windows.
  Run each script of the steps that follow with `{python}`: **depends_on.py** and **locate.py** need `PyYAML`.
  Each command runs in a new shell, and a new shell does not use the `.venv` that a different command started.
  If the workspace has no `.venv`, stop.
  Tell the user to make it, as step 3 of forge-setup.md in the `common` skill group tells.

- Read [config.yaml](config.yaml), the configuration file at the root of the workspace, and find this value:
  - **`skillGroups`**: the map from the name of a group to the root of its skills, for example `common`, `dedi` or `external`.
    Every skills root used below is `{skillGroups[<group>]}\skills\`, and both templates are under `{skillGroups.common}\templates\`.
    Never hardcode `skill-groups\...`.
  - Replace each `{skillGroups.common}` in this `SKILL.md` with the value that you found.
    Do this also in the commands and in each link target.
  - If `config.yaml` is missing, or if `skillGroups` is not in it, stop, and tell the user to supply it.

- Before you run the workflow, make sure that the files that follow are there.
  If one is missing, stop, and give its name.
  - **SKILL-tmp.md** and **README-tmp.md**.
  - `{skillGroups.common}\references\DFD.md` — the notation Step 5 draws the Dataflow in.
  - `{skillGroups.common}\references\data-types.md` — the types of data that Step 5 gives the items of the Dataflow.
  - `{skillGroups.common}\rules\skill-writing.md` — the rules Steps 3 and 5 write by.
  - `{skillGroups.common}\skills\gen-skill\references\run-step-n.md` — the parts Step 3 adds when the new skill keeps a `run step N` selector.
  - **depends_on.py** and **locate.py**.

- Parse the prompt, which usually agrees with one of the examples in **Prompt Examples**:
  - **Prompt 1**:
    - **Skill name** = line 2 (e.g. `compare-builds`).
    - **Skill description** = line 3.
  - **Prompt 2**:
    - **Skill description** = line 2.
    - **Skill name** = the slash-command name on the first line after `example:` (e.g. `/compare-builds` becomes `compare-builds`).
    - Treat the remaining example lines as conversation context for inferring the workflow steps, not as gen-skill inputs.

- When a different prompt shape gives the skill name and description, show them to the user, and ask the user to confirm them.
- If the skill name or description cannot be parsed from the prompt, ask the user for it.
- Write the skill description in English: when the prompt gives it in a different language, translate it, and ask the user to confirm it.

- These are not parsed from the prompt:
  - **Skill group**: if the prompt or the conversation above it names the group, propose that group.
    Otherwise, propose one by what the skill is: a skill that is generic and project-agnostic goes to `common`; a skill that only makes sense inside one project goes to that project's group.
    When `{skillGroups.common}` is outside the workspace, as it is in a Forge, propose a group whose root is inside the workspace instead, and use `common` only when the user names it: its root is then in another repository.
    Never propose `external` — that root is reserved for imported third-party skills.
    Ask the user to confirm the group, or to name a different key.
    If the group is not a key of `skillGroups`, stop: tell the user to add it to `config.shared.yaml`, for every computer, or to `config.local.yaml`, for only this one, and to run `{skillGroups.common}/scripts/gen_config.py`, which makes `config.yaml` from them.
  - **Workflow steps**: infer them from the conversation context above the prompt.

- Check if a skill with the same name already exists under any `skillGroups` root (`{skillGroups[<group>]}\skills\<skill-name>\`).
  If it does, warn the user and ask whether to overwrite.

- Keep the canonical skill invocation, for the `prompts` of the run record.

- Get the Run Number and write the run record with **save_step.py**: `{python} {skillGroups.common}/scripts/save_step.py --skill gen-skill --new-run --prompt "<canonical skill invocation>" --model "<model>"`.
  Update the run record with **save_step.py**.


## Step 1 - Ask the choices of the new skill

- Ask the user which of these the new skill produces, and accept `both`, `md`, `steps`, or `none`:
  - an **MD report** under `{reportDir}\<skill-name>\`.
  - **step files** in its **Working Dir**.
  Every skill writes a **run record**, so it is not asked.

- If an MD report is produced, ask for its filename pattern (e.g. `run-pr-{prId}-{yymmdd}`).
  The pattern needs a value that differs between runs on different inputs, as `{prId}` does: a run that finds its report file there clears what the file held, so two runs on one day without such a value keep only the second report.
  If the pattern has no such value, say so and ask again; keep the pattern when the user confirms it.

- Ask which **Working Dir** the new skill uses, and accept `temp`, `checkpoints`, or `none`:
  - `temp` → the **Temp Dir**, `temp\<skill-name>\{yymmdd}.{N}\`.
  - `checkpoints` → the **Checkpoint Dir**, `checkpoints\<skill-name>\{yymmdd}.{N}\`.
  - `none` → the skill writes no working data: no step file, no data file and no temporary file.
  A run never uses both, so its step files, its data files and its temporary files all go into the one chosen here.
  Accept `none` only when the skill produces no step files and writes no data file and no temporary file; otherwise ask again.

- When the new skill produces step files, ask whether a run that stopped can continue from one of its steps with a `run step N` selector, and accept `yes` or `no`.
  Default to `no` — every run is then a whole run, and no Step 0 has to find the run that a command continues.
  Without step files, do not ask: a `run step N` reads the outputs of the earlier steps from the step files.

- Ask whether the new skill also gets **TW twins**, and accept `yes` or `no`.
  Default to `no` — a twin doubles what every later edit has to touch, since a section changed on one side must be changed on the other in the same run.
  It is asked here, with the outputs, because the answer shapes the `README.md` as well: a skill with twins lists them among what changes together, and declares the `chinese` skill it depends on.

- Update the run record with **save_step.py**.


## Step 2 - Copy SKILL-tmp.md

- Copy **SKILL-tmp.md** to the **new skill directory**'s `SKILL.md`, drop from the copy the STE marks that MUST FOLLOW names, and display the destination path.

- Update the run record with **save_step.py**.


## Step 3 - Build SKILL.md

- Write by [skill-writing.md]({skillGroups.common}/rules/skill-writing.md): each step self-contained, a step a program can do deterministically running a script, and nothing in `SKILL.md` that a run does not need — no Dataflow and no Purpose, which go into the `README.md` in Step 5, and no link to that `README.md`.

- Replace every **placeholder** throughout the copied file:
  - `{SKILL_NAME}` → the skill name parsed in Step 0.
  - `{SKILL_DESCRIPTION}` → the skill description parsed in Step 0.
  - `{SKILL_GROUP}` → the **Skill group** chosen in Step 0.
    When the **Skill group** is `common`, `{skillGroups.{SKILL_GROUP}}` and `{skillGroups.common}` name the same directory: write `{skillGroups.common}` for both, and name it only one time in the Step 0 item that replaces them.
  - `{NATURAL_LANGUAGE_PROMPT}` → a realistic natural-language example prompt.
  - `{REPORT_FILENAME}` → the MD report filename pattern from Step 1.

- Edit TERMINOLOGY according to the Step 1 answers:
  - Keep the Working Dir term and the term of the one kind Step 1 chose, and remove the other kind.
    With `none`, remove all three and the Step file term.
  - Remove the MD report term when Step 1 said no MD report.
  - Remove each other term that the new skill does not use, such as the Handoff file term when no other skill reads its output.

- Edit DEDICATED TERMINOLOGY: in place of the `{TERM_1}` and `{TERM_2}` lines, define each noun of the new skill's own domain that its steps use, such as an input that the prompt names, one line for each; remove the section when the skill has no term of its own.

- Edit CONFIGURATION according to the Step 1 answers:
  - In place of the `{TOOL_1_FILE}` line, write one line for each tool that two or more steps use, such as a script, a reference or another skill, as `- **<file name>** — <path>`, and use the bold file name in those steps; remove the line when no tool is used by two or more steps.
    The name is the file name of the tool, such as **DFD.md** or **save_step.py**, and the `SKILL.md` of another skill is named with its skill directory, such as **chinese/SKILL.md**.
    A line that gives more than one file or a directory, such as the Working Dir line, keeps a name of its own.
    A term of the glossary that stands for one script or one data file is named by the file name too, such as **gate.py** or **review.html**.
    A name keeps a form of its own when the file name would name a different file of the new skill too, when it is the name of a role or a component, or when a rule doc or a message of a script of the new skill uses the name too.
    Name each other file that the skill reads, and each script that only one step runs, in that step, with its path.
    The check list of Step 0 still gives the path of each script, because it checks that the file is there.
    Nothing the skill writes goes there, and neither does an input that the prompt names: the glossary defines that input, and Step 0 parses it.
  - Keep only the Working Dir line of the Step 1 answer, the Temp Dir line or the Checkpoint Dir line, and remove the other; with `none`, remove both.
  - Remove the Handoff file line if no other skill reads its output, and the MD report line when Step 1 said no MD report.

- Edit MUST FOLLOW according to the Step 1 answers:
  - Keep the item that says that the skill has no `run step N` selector, unless Step 1 said yes to `run step N`.
  - Remove the report-md-rules line when Step 1 said no MD report, and show only the run record in the display-the-paths line.
  - Name each data file of a run in the data-file line, or remove the line when the skill writes no data file.
  - No Working Dir → remove the one-writer-per-file item with the item after it, which gives its reason — without a Working Dir they govern nothing.
  - Keep the save_step.py line and the display-the-paths line in every skill, because every skill writes a run record; keep the run-data-rules line only in a skill that has a Working Dir.
    With `none`, also remove "writes the step files" from the save_step.py line: the skill writes no step file.
    Add no clause after the save_step.py line that save_step.md already gives, such as `result: stopped`, `stopped_at` or the system clock: `lint_skill.py` rule 14 fails it.

- When Step 1 said yes to `run step N`, add the parts of `{skillGroups.common}\skills\gen-skill\references\run-step-n.md` to TERMINOLOGY, MUST FOLLOW, the Prompt Examples and Step 0, as it tells.
  They give the selector, and tell Step 0 how a command continues the last run: without them, the first save of Step N has no `--prompt` and no `--model`, and the run record does not record the command.

- After CONFIGURATION, call the directory the Working Dir, never the Temp Dir or the Checkpoint Dir, and name a file in it as `step_3.yaml` in the Working Dir rather than by its full path.

- Edit the Prompt Examples:
  - In Prompt 1, give after the slash command each input that Step 0 parses, one on each line, with an example value.

- Edit Step 0 - Warmup:
  - Remove the `{python}` bullet if no step of the skill runs a script.
  - In the `config.yaml` bullet, keep only the keys the skill actually needs (drop `reportDir` when Step 1 said no MD report).
  - Remove the scripts/files check section, or list the skill's scripts in place of `{SCRIPT_PATH_1}`.
  - Replace `{INPUT_1}` / `{INPUT_2}` with the inputs the skill parses from its prompt.
    For each input, say where it is in each Prompt Example, the natural-language Prompt 2 among them.
  - For each value of the MD report filename pattern other than `{yymmdd}`, such as `{prId}`, add an item that finds it from the inputs, and name the value in the `step_0.yaml` item, which saves it.
    Only the new item says what the value is; every other place, such as the MD report line of CONFIGURATION, uses only its name.
  - Remove the `step_0.yaml` line if Step 1 said no step files; keep the Run Number and run record lines.

- Replace the `{STEP_N_TITLE}` placeholder sections — and every placeholder inside them, including the ones not named `{STEP_N_*}` (e.g. `{SCRIPT_1_ACTION_1}`, `{ROW_1}`, `{COLUMN_1}`) — with the workflow steps inferred in Step 0.
  Add or remove step sections as needed, starting each from the template's Step 1 when it runs a script and from its Step 2 when it needs a judgement.
  Keep a fixed sentence of those sections only where it holds for the new step, and change it where it does not.
  With `none`, remove `--run {yymmdd}.{N}` from each command of those sections: without a Working Dir, a script has no run directory to write in.
  Keep a step's `Save step_N.yaml` line only when the skill produces step files, and its `Save the MD report file` line only when the step adds a section to the MD report; when a script of the step writes the step file itself, say so in place of the line.
  The first step that keeps its `Save the MD report file` line creates the MD report with its header, as report-md-rules.md tells; say so in that step.
  Keep each line that updates the run record with save_step.py.

- Leave no **placeholder** behind — before finishing, scan the file for each **placeholder**, inside backticks or not.
  Replace each one that the template left.
  Keep only a token that a step of the new skill shows on purpose, in an inline-code span or a fenced block, such as the `{SKILL_NAME}` of a skill that also writes a file from a template.

- Display the generated SKILL.md content, and list each token that the scan kept, with its line number.

- Update the run record with **save_step.py**.


## Step 4 - Create the stubs

- If any step written in Step 3 runs a script, create a **stub** for it under the **new skill directory**'s `scripts\`.
- If any step written in Step 3 needs a reference file, create a **stub** for it under the **new skill directory**'s `references\`.
- Display the list of created files.

- Update the run record with **save_step.py**.


## Step 5 - Build README.md

- Copy **README-tmp.md** to the **new skill directory**'s `README.md`, drop from the copy the STE marks that MUST FOLLOW names, and fill it from the `SKILL.md` Step 3 wrote, the files Step 4 created and the Step 1 answers, by [skill-writing.md]({skillGroups.common}/rules/skill-writing.md).
  Every step it names is named exactly as its heading in `SKILL.md`, number included.

- Replace the placeholders of the head:
  - `{SKILL_NAME}` → the skill name parsed in Step 0.
  - `{SKILL_DIR}` → the **new skill directory**, workspace-relative, with forward slashes.
  - `{COMMON_DIR}` → `{skillGroups.common}`, workspace-relative, with forward slashes.
  - `{COMMON_PATH}` → the path from the **new skill directory** to `{skillGroups.common}`, relative, with forward slashes — `../..` for a skill in the `common` group.
  - When `{skillGroups.common}` is outside the workspace, write `{skillGroups.common}` itself for both, the name and not its value: a relative path from the workspace to a directory outside it holds only on this computer.
  - `{MORE_PATH_ABBREVIATIONS}` → one line for each further short name the diagrams use, such as the file a run works on or the Working Dir, or nothing when there is none.

- Keep the header quote lines that apply to the new skill, and remove the rest:
  - Always: `DFD.md`, `md-style.md`, `skill-writing.md`, `save_step.md`, `SKILL-tmp.md` and `README-tmp.md`.
  - `run-data-rules.md` when it has a Working Dir, as the MUST FOLLOW of `SKILL.md` keeps its line.
  - `report-md-rules.md` and `obsidian_link.py` when it writes an MD report.
  - `chinese/SKILL.md` when Step 1's answer asked for **TW twins**.
  - Add a line for every other shared file outside the **new skill directory** that a step follows, reads or runs, such as a shared script or another skill — a path link written as the template's lines are.
    `config.yaml`, an input that the prompt names and the Python of the `.venv` get no line: a change in them is no change that the skill must follow.

- Without **TW twins**, remove each mention of a twin from the copy: the twin lines of the fenced trees, the `--twin` note of the md-style line, the SKILL-tw branch of the fenced tree with its `check_parity.py` line, and each other name of `SKILL-tw.md` or `README-tw.md`.

- With `none`, the new skill writes no step file: in the step table of the Overview and in the Files Each Step Uses tree, write the parsed inputs in place of each step file of the template, such as `step_0.yaml`, where Step 0 gives a value to a step, and remove the step file elsewhere.

- **Overview**: replace `{WHAT_THE_SKILL_DOES_AND_WHEN_TO_USE_IT}` with a short paragraph: what the skill does, and when to use it.
  Write one row of the step table for each step, named exactly as its heading, with what the step does and the names of the data that it reads and writes, as the Files Each Step Uses tree lists them.
  List the scripts and the references in the **new skill directory** that a step uses, each with one line on what it is for, and remove the list when there is none.

- **Dataflow**: redraw the template's diagram so that it draws the new skill rather than the template's example, in the notation of [DFD.md]({skillGroups.common}/references/DFD.md), with the type of each data item that [data-types.md]({skillGroups.common}/references/data-types.md) gives: every step a rounded box named exactly as its heading, and every input a step reads and every record it writes — the prompt, `config.yaml`, each document read, each data file in the Working Dir, and each step's own step file and section of the MD report.
  Draw also each input that a step only checks for, such as a file that the prompt names, when the step stops or goes on differently without it; the skill's own scripts and references that Step 0 checks are not such an input.
  Draw an arrow from `step_0.yaml` into each step that uses a value Step 0 saved in it, such as the Run Number.
  It is blue into a step that writes such a value into a record, as the step that writes the header of the MD report does with the canonical skill invocation, and black into each other step.
  Drop what Step 1 said the skill does not produce, number the blue arrows in `linkStyle` anew, and bring the legend beneath it in line with what the diagram now draws.
  When no arrow goes into a step from the data that a subsequent step writes, remove the template's sentence that says that the diagram also shows such a step.
  With `none`, there is no `step_0.yaml`: draw one flag, `Parsed inputs`, from Step 0 into each step that uses a value that Step 0 parsed.
  In the legend, write the part about the step file of Step 0 again so that it tells of the parsed inputs; when no arrow is blue, remove `linkStyle` and each part of the legend about the blue arrows, and write one line that says that every arrow is black.

- **Step Purposes**: one item for each step, its heading on the first line and its Purpose indented beneath — one sentence saying why the step exists as a step, what the skill would lose by folding it into its neighbour, and never a summary of what the step does.

- **Files Each Step Uses**: answer the scripted-versus-not rule once, in the bold sentence, saying which steps run a script, which do not, and why.
  Then, in the fenced tree, list under each step what it reads, checks, runs — with what that script reads and writes beneath it — and writes.

- **When the Skill Is Changed**: list in the fenced tree the files that change together with `SKILL.md` (`⇄`) and the rules it follows (`─▶`): its scripts and references, with what each step says of them; the rule lines that match the header quote kept above.
  Under `outputs already written`, name what earlier runs leave behind that a change to the skill can leave in an old shape, or remove that branch when there is none.
  Replace `{SKILL_REGRESSION_CHECK}` with a run that proves the skill still works after a change, or remove that line.

- **Tracked Dependencies**: list in the fenced tree every file the header quote declares, in the same order.

- Leave no **placeholder** behind — before finishing, scan the file for each **placeholder**, inside backticks or not.
  Replace each one that the template left.
  Keep only a token that the new skill shows on purpose, in an inline-code span or a fenced block, and list each one with its line number when you display the path below.

- Record the header quote with **depends_on.py**, which writes the date and the fingerprint after each line:
  - Example: `{python} {skillGroups.common}/scripts/depends_on.py record "<new skill directory>/README.md"`, with the **new skill directory** as an absolute path: the script reads a relative path from the current directory, not from the workspace root.
  - When the header quote names `{skillGroups.common}`, add `--config "<workspace root>/config.yaml"`, also as an absolute path, from which the script reads its value.
  - It exits `2` when a line names no file: correct that link, and record again.

- Display the `README.md` path as a clickable Markdown link.

- Update the run record with **save_step.py**.


## Step 6 - Create the TW twins

- If Step 1's answer was `no`, say that no twin was written, and go on to the last item of this step.

- If it was `yes`, run the skill of **chinese/SKILL.md** against the **new skill directory**'s `SKILL.md`, then against its `README.md`, handing it each path — e.g. `/chinese {skillGroups[<group>]}/skills/<skill-name>/SKILL.md`.
  Each run writes one of the **TW twins** beside its source, keeps every heading, inline-code span, link target and placeholder token in English — the `README.md`'s header quote among them — and ends with its own parity check, then offers to commit the twin with its source, which it does only on the user's yes, and it may add a term to the keep-English list; the run on `SKILL.md` also adds the pairing line under the twin's frontmatter.

- Do not translate either file here, and do not edit the generated `SKILL.md` or `README.md` while doing it — the `chinese` skill treats its source as read-only.

- Display the paths of the **TW twins** as clickable Markdown links.

- Update the run record with **save_step.py**.


## Step 7 - Make sure an agent finds the new skill

- Run **locate.py** from the root of the workspace with the name of the new skill: an agent finds a skill of the workspace with it.
  - Example: `{python} {skillGroups.common}/scripts/locate.py check-stop-price`
  - If it does not print `skill <Skill group> <path of the new SKILL.md>`, display its output, and stop: the **new skill directory** is complete, but an agent does not find it, for example because a different skill or a chore has the same name.

- Display the line that it printed.

- Read the head of the new `SKILL.md` and `README.md`, and of the **TW twins** when Step 1's answer asked for them: the lines between the title and the first heading below it.
  None of them holds `[[ASD-STE100_ISSUE9.pdf]]`, `[[ste-custom]]`, or a header note that says the file is in STE, such as `> This file is in ASD-STE100` or `> 本檔案以 ASD-STE100`.
  - If a file holds one, remove those lines, display the file and the lines removed, and read its head again.

- Update the run record with **save_step.py**, with `--last`, because it is the last step.

- Close with the path of the run record, as a clickable Markdown link.
