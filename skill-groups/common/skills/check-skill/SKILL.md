---
name: check-skill
description: Checks named skills' SKILL.md and README.md against the SKILL and README templates, against the workspace `config.yaml` conventions in every text file of its directory, for whether the description matches what the workflow does, whether the prose uses its own defined terms, whether its commands, scripts and steps run on Windows, macOS, Linux and any agent, and whether the Dataflow in its README.md draws what its steps read and write. The prompt selects the six numbered checks (`1` for a whole check, `1.3` for one criterion), or a picker asks. It reports check by check, each problem numbered `<check>.<n>` with a fix or lettered options, in chat and on a review page that a local review server gives, where the user picks the entries. It keeps a facts file, the report data and the page in its Working Dir, a run record and the Skills Dashboard. It edits a checked skill only for the entries the user picks, mirroring each change into its 繁體中文 twins and marking it for a re-check.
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

- **`{yymmdd-hh}`** — the run stamp: the date and the hour the run started (e.g. `260806-11`).
- **checked skill** — a skill this run examines.
- **skill directory** — the checked skill's own folder: its `SKILL.md` and `README.md`, their 繁體中文 twins, its `scripts\`, its `references\` and its own `config.yaml`.
- **check** — one of the six selectable examinations, numbered in **checking-criteria.md**: `1` `Template alignment`, `2` `Config conformance`, `3` `Description accuracy`, `4` `Terminology usage`, `5` `Cross-platform compatibility`, `6` `Dataflow`.
  A run applies any combination of them, and narrows one to a single criterion by its `<check>.<n>` number.
- **checking-criteria.md** — the rubric the six checks apply: the rules every check follows, and the numbered criteria of each one.
- **facts.yaml** — the YAML the scan writes in the **Working Dir** of the run: one YAML document per checked skill, holding facts only and never verdicts.
  It is an input of every check: Step 3 gives each check the fact groups or the facts it reads.
- **lint.txt** — the text that **lint_skill.py** writes in the **Working Dir** of the run: for each checked skill, one line `[PASS]` for each rule, or one `[FAIL]` or `[WARN]` line for each problem, with the file and the line.
  It is an input of checks 1, 2, 4 and 5: **checking-criteria.md** say which criteria take their findings from it.
- **fact group** — one top-level key of a checked skill's facts-file document: `template_shape`, `config_shape`, `dir_config_shape`, `leftovers`, `readme_shape`, `terminology`, `dataflow`.
- **region** — the part of a `SKILL.md` a fact was found in: `frontmatter`, `prompt_examples` or `body`.
  A fact from anywhere else in the **skill directory** has none, and the `readme_shape` and `dataflow` facts are of the skill's `README.md`.
- **finding** — one defect pinned to a file and a line, with the offending text quoted.
- **issue** — a finding that breaks a contract: the checked skill does not do what its template, its `config.yaml`, its own description or its own glossary commits it to, or it exceeds a limit of the skill loader that has to accept it.
- **recommendation** — a finding that works as written but drifts from the reference.
- **verdict** — one check's result for one checked skill: ✅ no finding, ⚠️ recommendations only, ❌ at least one issue, ➖ not applicable (check 4 on a skill with no glossary, check 6 on one with no Dataflow in a `README.md`).
- **entry** — one numbered part of the report, `<check>.<n>`, carrying one finding and the change that settles it; it is either a **direct fix** or a **decision entry**.
  The user names entries on **review.html** or by number in the chat.
  It shares its shape with a criterion number but never its context: `1.3` on the prompt's check line is criterion 3 of check 1, while `1.3` in an answer to the report is entry 3 of check 1.
- **direct fix** — an entry with one obvious change: its Problem, then its Fix.
- **decision entry** — an entry whose settlement is the user's choice: its Original lines, then its Problem, then its lettered options.
- **option** — one lettered way to settle a decision entry, `(a)`, `(b)` and so on, named together with its entry when applied (`1.3(a)`).
- **checker defect** — a false positive or blind spot in `scan_skill.py` or in a check's own instructions, rather than in the checked skill.
- **skills.md** — the unstamped `skills.md` in the workspace's `dashboard\` folder: one section per skill group, one row per checked skill in it, one cell per check holding that check's newest verdict and counts, the date it was last checked, as `yyyy-mm-dd`, and whether it was edited since.
  It is a current view, never a history.
- **needs check** — the dashboard mark Step 6 sets on a skill it edited: that row's cells describe the skill as it was before the edit.
- **entries.json** — the report of Step 4 as data, in the **Working Dir**, from which **make_review.py** makes **review.html**.
- **line reference** — how **entries.json** names a line: `{{<file>:N}}`, line N of a file of the **skill directory**, given from that directory, such as `{{SKILL.md:44}}` or `{{scripts/scan_skill.py:120}}`.
  `N-M` is a range, and `N,M` is two or more lines.
- **review.html** — the report as a page, in the **Working Dir**: one tab per **checked skill**, one card per **entry**, and below them the files the entries cite, each beside its 繁體中文 twin.
  A click on a **line reference** opens its file at that line.
- **choice** — what the user sets on the card of an entry: `apply` for a **direct fix**, the letter of an **option** for a **decision entry**, `skip`, or `?`, a question of the user about the entry.
  A **direct fix** with no choice is applied by default, and its card marks `apply` as the default.
  A **decision entry** with no choice is pending.
- **comment** — the text the user can write on the card of an entry, which Step 6 reads before it applies the entry.
- **review-status.json** — the **choice** and the **comment** of each entry that has one, in the **Working Dir**.
- **make_review.py** — the script that checks **entries.json**: `build` makes **review.html** from it, and `selections` prints the choices of **review-status.json**.
- **review_server.js** — the local server that serves every **review.html** of the workspace and writes **review-status.json**; it needs Node.js, and it keeps running after the run ends.

# CONFIGURATION

- **AGENTS.md** — the [AGENTS.md](AGENTS.md) at the root of the workspace.
- **checking-criteria.md** — [checking-criteria.md]({skillGroups.common}/skills/check-skill/references/checking-criteria.md), under `{skillGroups.common}\skills\check-skill\references\`.
- **scan_skill.py** — `{skillGroups.common}\skills\check-skill\scripts\scan_skill.py`.
- **lint_skill.py** — `{skillGroups.common}\skills\check-skill\scripts\lint_skill.py`.
- **update_dashboard.py** — `{skillGroups.common}\skills\check-skill\scripts\update_dashboard.py`.
- **SKILL-tmp.md** — `{skillGroups.common}\templates\SKILL-tmp.md`.
- **README-tmp.md** — `{skillGroups.common}\templates\README-tmp.md`.
- **DFD.md** — `{skillGroups.common}\references\DFD.md`.
- **data-types.md** — `{skillGroups.common}\references\data-types.md`.
- **depends_on.py** — `{skillGroups.common}\scripts\depends_on.py`, which **scan_skill.py** loads.
- **make_review.py** — `{skillGroups.common}\skills\check-skill\scripts\make_review.py`.
- **review_server.js** — `{skillGroups.common}\skills\check-skill\scripts\review_server.js`, on `http://127.0.0.1:8792/`.

- **Working Dir** — the Checkpoint Dir, `checkpoints\check-skill\{yymmdd}.{N}\`, which holds **facts.yaml**, **lint.txt**, **entries.json**, **review.html** and **review-status.json**.
  **review-status.json** has to last until Step 6, which can come in a later session than Step 4.
- **facts.yaml** — `facts.yaml` in the **Working Dir**.
- **lint.txt** — `lint.txt` in the **Working Dir**.
- **entries.json** — `entries.json` in the **Working Dir**.
- **review.html** — `review.html` in the **Working Dir**.
- **review-status.json** — `review-status.json` in the **Working Dir**.

- **Run record** — `database\skill-runs\check-skill\{yymmdd}.{N}.yaml`, under the workspace root.
- **save_step.py** — `{skillGroups.common}\scripts\save_step.py`.
- **skills.md** — `dashboard\skills.md`, under the workspace root.
- **Checked skill** — the **skill directory** of each **checked skill**, `{skillGroups[<group>]}\skills\<skill-name>\`.

# MUST FOLLOW

- Run the workflow one step at a time, and show the number of each step.
- **Only check until the user names entries.**
  Steps 0-5 never modify a checked skill — no edit, no rename, no reformat, no auto-fix, not even a whitespace change.
  Step 6 changes it for the **entries** the user chose — on **review.html** or by number — and for nothing else, and only once they have chosen them.
  An obvious fix is still an entry for the user to choose, never one to apply unasked.
- **This skill produces no MD report.**
  It reports in the chat and on **review.html**, and the files it keeps are **skills.md** and the **Run record** of each run.
  The **step files**, **facts.yaml**, **lint.txt**, **entries.json**, **review.html** and **review-status.json** are in the **Working Dir** of the run.
  Each has one writer: **save_step.py** each **step file**, Step 2 **facts.yaml** and **lint.txt**, Step 4 **entries.json** and **review.html**, and **review_server.js**, never a step, **review-status.json**.
  Every other file it opens — every text file in each checked **skill directory**, the SKILL and README templates, the files that the header quotes of a checked skill declare, the references outside a checked skill that it follows, the `SKILL.md` of a skill that a step hands its work to among them, the `SKILL.md` of every other skill, for the names that it defines, `DFD.md`, `data-types.md`, `config.yaml`, `AGENTS.md` — is read and never written, except the files Step 6 edits for the named entries.
- **skills.md is merged into, never rewritten from one run.**
  `update_dashboard.py` owns its shape: a skill this run did not check keeps its row as it was, and a check this run did not apply keeps its cell, marked with the date of the run that last applied it.
  A check narrowed to some criteria never replaces a result of the full check: the cell keeps that result, with the narrowed one as its note.
  Never edit the dashboard by hand — a row the script did not write is one the next run cannot read.
- **save_step.py** gets the Run Number and writes the run record, as [save_step.md]({skillGroups.common}/scripts/save_step.md) tells.
- **If a step stops the run after Step 0 writes the run record, that step first runs save_step.py, with `--stopped` and the cause.**
  For a skill without step files, save_step.py changes only the run record.
- Obey [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) for the Working Dir of a run.
- **Before the skill ends, display the paths of skills.md and of the run record** — the paths only, never their contents, as clickable Markdown links, never as inline code or plain text.
  - Link the dashboard with the Markdown link that `{python} {skillGroups.common}/scripts/obsidian_link.py dashboard/skills.md --md` prints, which opens it in Obsidian because the root of the workspace is an Obsidian vault, and show any warning the script writes; if the script exits 1, stop, and tell the user to make the root of the workspace an Obsidian vault, as step 8 of forge-setup.md in the `common` skill group tells.
  - Link the run record with a target that starts at the workspace, with forward slashes (e.g. `[{yymmdd}.{N}.yaml](database/skill-runs/check-skill/{yymmdd}.{N}.yaml)`).
  - Do this for every run, including one that stopped early because no skill resolved or no check was selected — and say then that the dashboard was not updated.
- **Every file and line the report cites must be a clickable link.**
  The report is read in the chat, and a checked skill usually lives outside this workspace, so only an absolute target can resolve to it.
  - Format: `[<file>:<n>](<absolute-path>:<n>)` — e.g. `[SKILL-tw.md:48](C:/Users/.../skill-groups/dedi-boot-times/skills/report-boot-times-html/SKILL-tw.md:48)`.
  - `<absolute-path>` is the file the finding was found in — the checked skill's own `SKILL.md` or `README.md`, or the twin of either, which Step 4 cites first, or the script, reference or config file that the finding names — resolved through `skillGroups`, written with **forward slashes** throughout.
    A backslash silently breaks the link.
    Wrap the target in `<…>` when the path holds a space.
  - Applies to every Problem and Original line, and every line cited in prose.
    A range keeps `<file>:<n>-<m>` as its text and points the target at `<n>`, since the target addresses a single line.
  - Never render a line number as plain text or as inline code, and never emit one link covering two non-contiguous lines — cite each separately.
  - **entries.json** gives each line as a **line reference** instead, which **make_review.py** turns into a link of **review.html**.

# Prompt Examples


## Prompt 1

```
/check-skill
report-boot-times-html
```

## Prompt 2

```
/check-skill
report-pipeline, triage-test-case
1, 2, 3, 4
```

## Prompt 3

```
/check-skill
report-pipeline
1.3, 4
```


# Workflow

## Step 0 - Warmup

- Find `{python}`, the Python of the `.venv` at the root of the workspace.
  It is `.venv/bin/python` on macOS and Linux, and `.venv\Scripts\python.exe` on Windows.
  Run each script of the steps that follow with `{python}`: the scan script imports `PyYAML`.
  Each command runs in a new shell, and a new shell does not use the `.venv` that a different command started.
  If the workspace has no `.venv`, stop.
  Tell the user to make it, as step 3 of forge-setup.md in the `common` skill group tells.

- Read [config.yaml](config.yaml), the configuration file at the root of the workspace, and find these values:
  - **`skillGroups`**: the map from the name of a group to the root of its skills.
    Each skill that this skill can check is at `{skillGroups[<group>]}\skills\<skill-name>\SKILL.md`, and the directory of this skill is `{skillGroups.common}\skills\check-skill\`.
  - **`reportDir`** and **`llmWikiDir`**: the root of the MD reports and the root of the LLM wiki.
    They are the values the config-conformance check compares against, so it can tell a skill that correctly resolves them from one that hardcodes a report or wiki path.
  - Replace each `{python}` and `{skillGroups.common}` in this `SKILL.md` with the value that you found.
    Do this also in the commands and in each link target.
  - If `config.yaml` is missing, or if a necessary key is not in it, stop, and tell the user to supply it.

- This skill calls no Azure DevOps API and needs no `ADO_PAT` — it reads local files only.
  Never prompt for a credential.

- Before you run the workflow, make sure that the scripts and files that follow are there.
  - `{skillGroups.common}\skills\check-skill\scripts\scan_skill.py`
  - `{skillGroups.common}\skills\check-skill\scripts\lint_skill.py`
  - `{skillGroups.common}\skills\check-skill\scripts\update_dashboard.py`
  - `{skillGroups.common}\skills\check-skill\scripts\make_review.py`
  - `{skillGroups.common}\skills\check-skill\scripts\review_server.js`
  - `{skillGroups.common}\skills\check-skill\references\checking-criteria.md`
  - `{skillGroups.common}\references\DFD.md`
  - `{skillGroups.common}\references\data-types.md`
  - `{skillGroups.common}\scripts\depends_on.py`

- Confirm SKILL-tmp.md and README-tmp.md exist at `{skillGroups.common}\templates\SKILL-tmp.md` and `{skillGroups.common}\templates\README-tmp.md`.
  They are the references the alignment check compares a skill's `SKILL.md` and `README.md` against, so stop and tell the user if one is missing rather than checking against a remembered shape.

- The prompt agrees with one of the examples in **Prompt Examples**.
  Parse it, and find these items:
  - **Skill names** (required): one or more skill names, comma- or space-separated (e.g. `report-pipeline, triage-test-case`).
    Resolve each against the `skillGroups` roots; report any name that matches no skill and drop it.
    This skill never offers a list of skills to choose from — a list carrying every skill in the workspace is slower to answer than typing the name — so when the prompt names none, ask the user to type the skill name and wait for the answer.
  - **Check numbers** (optional): the line after the skill names, comma- or space-separated (e.g. `1, 2, 3, 4`).
    `1` selects a whole check; `1.3` selects only that check's third criterion, leaving its other criteria out of the run.
    Report and drop a number outside 1-6, and a criterion number **checking-criteria.md** does not define.
    When the line is absent, leave the selection unresolved — Step 1 asks for it.

- If a necessary input is missing, tell the user to supply it.

- Read the clock **once** here and keep the `{yymmdd-hh}` stamp for the whole run.

- Get the Run Number and write the run record with **save_step.py**: `{python} {skillGroups.common}/scripts/save_step.py --skill check-skill --new-run --prompt "<canonical skill invocation>" --model "<model>"`.

- Display the resolved `reportDir` and `llmWikiDir`, the parsed skill names and check numbers, the `{yymmdd-hh}` stamp and the **Run Number**.

- Update the run record with **save_step.py**.


## Step 1 - Resolve Skills and Select Checks

- Take the skill names Step 0 parsed and confirm each resolves to `<root>\skills\<skill-name>\SKILL.md` under a `skillGroups` root, recording its group and its **absolute** `SKILL.md` path — every line link in the report, and the skill's row on **skills.md**, are built from it.
  Drop and report any name that does not resolve.
  If no name resolves, stop and ask the user to name a skill — never fall back to checking every skill.

- **Take the checks from the check numbers Step 0 parsed.**
  `1` puts the whole check in scope; `1.3` puts only that criterion in scope and leaves every other criterion of check 1 out of this run, which the steps below judge by and the report says explicitly.

- **Present the check picker only when Step 0 parsed no check numbers**: ask the user one multiple-choice question, so the user chooses which checks to apply.
  Never carry a selection over from an earlier run:
  - One question, `header: checks`, `question: Select the checks to apply`, `multiSelect: true`.
  - Six options, all marked recommended:
    - `1 Template alignment` — do the skill's `SKILL.md` and `README.md` follow `SKILL-tmp.md` and `README-tmp.md`?
    - `2 Config conformance` — does the skill follow the workspace `config.yaml`, and never have the agent change one that `gen_config.py` makes?
    - `3 Description accuracy` — does the skill's `description` match what its workflow actually does and produces?
    - `4 Terminology usage` — does every section use the skill's own defined terms, instead of restating or paraphrasing them?
    - `5 Cross-platform compatibility` — do the commands the skill runs, and its scripts, work on Windows, macOS and Linux, or say which platform they assume, and do its steps name actions rather than a tool that only one agent has, and leave out no action because one agent does it by itself?
    - `6 Dataflow` — does the Dataflow in the skill's `README.md` draw, in DFD.md, what its steps actually read and write?
  - If the user selects nothing, stop and say that no check was selected.

- Display the resolved selection:
  - **Summary line**: how many skills resolved, and which checks were selected.
  - **Skills table** with columns **Skill**, **Group**, **Path**.
  - **Notes**: every name that was dropped; every check that was **not** selected, named explicitly, since an unrun check is not a clean bill of health; and every criterion left out of a narrowed check, for the same reason.

- Update the run record with **save_step.py**.


## Step 2 - Scan the Checked Skills

- Run the script `scan_skill.py` once for the whole selection, passing every **checked skill**.
  - `--skill`: the name of a **checked skill**; repeat the flag once per skill.
  - `--run-number`: the **Run Number** Step 0 got.
    The script writes **facts.yaml** in the **Working Dir** of that run, under the workspace root that `config.yaml` gives.
  - `--template`: SKILL-tmp.md path Step 0 confirmed.
    The script reads the required headings out of it, so the reference is never a shape remembered in code.
  - `--readme-template`: README-tmp.md path Step 0 confirmed, read the same way for the headings of `README.md`.
  - `--depends-on`: `{skillGroups.common}\scripts\depends_on.py`, which the script loads to read each `README.md`'s header quote as `depends_on.py check` reads it.
  - Example: `{python} {skillGroups.common}/skills/check-skill/scripts/scan_skill.py --skill report-pipeline --skill triage-test-case --run-number {yymmdd}.{N} --template "{skillGroups.common}/templates/SKILL-tmp.md" --readme-template "{skillGroups.common}/templates/README-tmp.md" --depends-on "{skillGroups.common}/scripts/depends_on.py"`
  - The script takes a relative path from the workspace root, never from the current directory, and reads `\` and `/` as separators alike.

- The script collects **facts only, never verdicts** — it records what each file contains and leaves every judgement to the checks:
  1. Resolves each skill under the `skillGroups` roots and reads its `SKILL.md`.
  2. Records the **template-shape** facts: whether the YAML frontmatter parses and carries `name` / `description`, whether `name` equals the directory name, the lengths of `name` and `description` in characters (`name_chars`, `description_chars`) and whether `name` holds only lowercase letters, digits and hyphens (`name_charset_ok`), the top-level headings SKILL-tmp.md itself defines (`required_headings`, read from the `--template` file so a change to the template changes the reference), which of them the skill has, which are absent (`missing_headings`), whether the present ones keep the template's relative order, the `## Step N` headings found, whether they run contiguously from 0, whether Step 0 is titled `Warmup`, every step reference that points forward — a `Step N` right after a bold name or a code span that the file also writes before a `Step N` and an italic title, such as `**compile SOP** Step 2 *Draft*`, is a step of that document and goes on a list of its own (`other_document_steps`) — and the **Working Dir** facts (`working_dir`): each Working Dir, Temp Dir or Checkpoint Dir line of `# CONFIGURATION` with the kind its path gives and the lines indented under it (`configuration_lines`, `kinds`, `continuation`), and each `Temp Dir` or `Checkpoint Dir` name and each `temp\` or `checkpoints\` path that the body has after it (`names_after_configuration`, `paths_after_configuration`), each file name in backticks that `# MUST FOLLOW` or `# CONFIGURATION` gives, with the steps whose section names it (`named_data_files`), each line of each step that names save_step.py, with whether it gives `--last` or `--stopped` (`step_saves`), and each script of the skill whose text names a `Step N`, with each such line and the steps whose section names the script, or the bold term of the glossary that stands for it (`script_step_references`).
  3. Records the **config-shape** facts of that `SKILL.md`: every literal `wiki\` / `wiki/` and `report\` / `report/` path, every `{reportDir}` / `{llmWikiDir}` / `{vaultName}` / `{skillGroups...}` placeholder and whether Step 0 resolves it, every machine-specific absolute path — a drive letter, a home or volume directory such as `/Users/<name>` or `/home/<name>`, a path that starts with `~/`, or a `../` path that climbs into one — every UNC share path, every `skill-groups\...` path written literally instead of through `skillGroups`, and, on a list of its own (`literal_group_links`), each Markdown link that writes the root of a skill group literally, with, on another (`twin_literal_group_links`), each such link of a `-tw.md` twin under the skill directory, its file, and whether it is the pairing line.
  4. Records the **dir-config-shape** facts: the same hardcoded-path facts for **every other text file in the skill directory** — its scripts, its references, its 繁體中文 twin, its own `config.yaml` — each carrying the file, that file's `kind` (`script`, `reference`, `template`, `twin`, `skill config`, `doc`, `other`), the line, whether the line is a comment or a Python docstring (`commented`), and whether the skill has a `config.yaml` of its own, at its root or in its `assets\` (`has_own_config`).
     It also lists the files it skipped with the reason — a binary, one over the scan's size limit, or a directory it does not enter (`__pycache__`, `.git`, `.venv`, `node_modules`, `temp`) — so a file nobody checked is never mistaken for a clean one.
  5. Records the **leftovers**: any `{PLACEHOLDER}` token, any placeholder in a retired form on a list of its own (`old_placeholder_tokens`), any `skill-groups` or `{skillGroups.…}` link that does not resolve on disk — the second once its value from the workspace `config.yaml` replaces the name —, any `*.py` the SKILL.md names that is neither a script of the skill — under its `scripts\` or directly in its **skill directory** — nor one in the `scripts\` of a skill group or of a different skill, nor a name that starts with `__`, such as `__init__.py`, any script of the skill but a test script, `test_*.py`, that the SKILL.md never names, and any script of the skill that is still a stub, whose text says that it is not written yet.
  6. Tags every fact with the region it was found in, whether it sits inside an inline-code span (`backticked`) or a fenced block (`fenced`), and the whole line it came from (`line_text`) — a literal path is expected in `frontmatter` and `prompt_examples` and suspect only in `body`, a token that is quoted or fenced is being *shown* rather than left behind, and the line is what a finding quotes.
     A fact from outside `SKILL.md` carries its file and `commented` flag in place of a region.
     The same token on two lines of one file, and what the fields settle:

     ```
     - `{SKILL_NAME}` -> the skill name parsed in Step 0.
       backticked: true  -> the step is describing the token. Not a leftover.

     - Replace {SKILL_NAME} with the parsed name.
       backticked: false -> the token really was left behind. A finding, which
                            quotes this whole line from line_text.
     ```
  7. Records the **terminology** facts: whether the skill has a glossary section (any `#` heading whose name contains `TERMINOLOGY`), each term it defines, every line outside the glossary where that term is used — as written, in the plural, with its first letter in the other case, or in a heading's title case — every line where a case- or form-variant of it appears instead, every line where the filename that opens its definition is used raw, every term defined under a `CONFIGURATION` heading rather than in the glossary, with every line outside the glossary, `CONFIGURATION` and the frontmatter where the path or filename that opens its definition is used raw (`terms_defined_in_configuration`), each term of `# TERMINOLOGY` with the definition SKILL-tmp.md gives it, if it gives one (`shared_terms`), and each name the file uses that no `- **Name** —` line of it defines — a name of two or more capitalised words, or a term SKILL-tmp.md defines for every skill — with every line that uses it (`undefined_names`).
     Each use carries the `backticked`, `fenced` and `line_text` of item 6, a term whose label is in backticks is matched only inside inline code or a fenced block, and the words of any other term in another case inside code are a code identifier, never a variant; nor is the title case of a term in quotation marks, which is a heading of another document.
     A skill with no glossary yields `has_glossary: false`, and its `CONFIGURATION` definitions are still recorded.
     It also records each name of the glossary or of `CONFIGURATION` that a different skill under the `skillGroups` roots defines too, case aside, with that skill, its line, its definition and whether the two have the same words (`cross_skill_terms`), leaving out each name that SKILL-tmp.md defines, each line of `CONFIGURATION` that gives only a path or a link, and each name that is a file name.
  8. Records the **readme-shape** facts of the skill's `README.md`: whether it has one (`has_readme`), and whether it and `SKILL.md` have 繁體中文 twins; its title, and the `#` and `##` headings README-tmp.md defines (`required_headings`, read from the `--readme-template` file), which are absent (`missing_headings`) and whether the present ones keep the template's order; every dependency its header quote declares, with the status `depends_on.py check` gives it — `UNCHANGED`, `CHANGED`, `NO_RECORD`, `NOTHING_CITED` or `MISSING` — and the same for the header quote of each other Markdown file of the skill (`other_header_quotes`); each file outside the skill that `SKILL.md` links to and the header quote does not declare, with a declared file that names it, if one does (`unlisted_links`); against the Workflow, every step that the table of its `# Overview` leaves out or misnames, and whether the table keeps the order of the steps, with each file that the list of its Overview names and that is not on disk, and each file of `scripts/`, `references/` and `assets/` that the list leaves out (`overview`); every step its Step Purposes leaves out, misnames or gives no Purpose, and every step the tree of its Files Each Step Uses leaves out or misnames, with the programs each step of the tree itself runs (`runs`), and the bold sentence by which that section answers the scripted-versus-not rule (`scripted_rule`); every `{PLACEHOLDER}` token in it, and every placeholder in a retired form on a list of its own (`old_placeholder_tokens`); and every line of `SKILL.md` that holds what belongs in `README.md` — a `# Dataflow` or `# Steps at a Glance` heading, a `- **Purpose**:` line, the paragraph that introduces the Purposes, a bold sentence that answers the scripted-versus-not rule — or links to it.
  9. Records the **dataflow** facts of the `## Dataflow` in the skill's `README.md`, every line number a line of that file: whether it has one (`has_dataflow`) and how many mermaid diagrams it holds; every node of its first diagram with the shape it is drawn in, every arrow with whether it is dotted, two-headed or blue, and how many lines of legend follow the diagram; against the Workflow, every step the diagram leaves out or misnames; and every record a later step overwrites, every record several steps edit in turn, every piece of data nothing supplies, every solid arrow between two pieces of data, every read of something a later step writes, every record that steps before its first writer read as it was found, and every step after Step 0 whose section uses the Run Number of the run, as `{yymmdd}.{N}` or `--run` outside a save with save_step.py, while no solid arrow reaches it from data that Step 0 writes, with those lines of `SKILL.md` (`run_number_reads_not_drawn`).
  10. Records the **command** facts: each argument of a command, in `SKILL.md` or in a Markdown reference of the skill, that is in single quotes and has a double quotation mark inside, such as `--json confirmed='["a", "b"]'`, with its file, its line and whether it is fenced (`commands.quoted_arguments`).
  11. Writes facts.yaml in the **Working Dir** of the `--run-number` run — one YAML document per skill — and prints to **stdout** its absolute path plus one summary row per skill.

- Read **facts.yaml** in the **Working Dir**, at the path the script printed.
  Every fact carries a line number, so quote that line when reporting a finding against it.

- Run **lint_skill.py** once for the whole selection, with the name of every **checked skill**, and save what it prints as **lint.txt**.
  - Example: `{python} {skillGroups.common}/skills/check-skill/scripts/lint_skill.py report-pipeline triage-test-case > "checkpoints/check-skill/{yymmdd}.{N}/lint.txt"`
  - It exits `1` when it finds a `[FAIL]`: that is a finding about a **checked skill**, not a failure of the run, so go on.
  - It gives a verdict only for the rules that a program can decide, and each `[FAIL]` or `[WARN]` line names the rule, the file and the line.

- Display one line per skill: its group, its line and step count, its missing headings, whether it has a `README.md` and the headings missing from it, and how many files in its **skill directory** the scan read and skipped — naming every skipped file with its reason, since an unread file is not a conformant one.

- Update the run record with **save_step.py**.


## Step 3 - Apply the Selected Checks

- Work through the checks Step 1 put in scope in ascending number order.
  For each one: read its input, judge, record, then move to the next.
  Say which checks were not selected and judge nothing for them.

- **Inputs**, per check.
  Every fact group and fact named here comes from **facts.yaml** Step 2 wrote in the **Working Dir**:

  | # | Check | Input |
  |---|-------|-------|
  | 1 | Template alignment | the templates at `{skillGroups.common}\templates\SKILL-tmp.md` and `{skillGroups.common}\templates\README-tmp.md`, plus the `template_shape`, `readme_shape`, `terminology` and `leftovers` fact groups, and, for criterion 1.8, the rule for a leftover placeholder that the steps of a skill writing from a template give, and, for criteria 1.4, 1.15, 1.18, 1.20, 1.21, 1.24 and 1.25, each **checked skill**'s **whole** `SKILL.md`, and, for criteria 1.15, 1.18, 1.20 and 1.21, every script that a step runs, and, for criteria 1.4 and 1.21, each reference that the steps or `# MUST FOLLOW` have the agent follow |
  | 2 | Config conformance | the workspace [config.yaml](config.yaml), plus the `config_shape` and `dir_config_shape` fact groups, and the checked skill's own `config.yaml` when it has one, and, for criterion 2.9, each **checked skill**'s **whole** `SKILL.md` and each reference in its **skill directory** that a step has the agent follow |
  | 3 | Description accuracy | each **checked skill**'s **whole** `SKILL.md` — its `description` field, its `# MUST FOLLOW` contract and every step section — each reference or script that a step leaves a claim of the description to, and `template_shape.frontmatter.description_chars` |
  | 4 | Terminology usage | the `terminology` fact group, each **checked skill**'s **whole** `SKILL.md` — for criteria 4.4, 4.6 and 4.7, since a restated definition, a rule that the glossary restates, another name for the thing, a table header or a section name without the term, and a bold name with a word in lowercase are in no fact — and each reference that a step has the agent follow, in its **skill directory** or outside it, each file that an Obey line of `# MUST FOLLOW` names, and the `SKILL.md` of each skill that a step hands its work to, for criterion 4.4. A skill whose facts say `has_glossary: false` is out of scope — its verdict is ➖ `no glossary — not applicable` and it finds nothing, rather than inventing terms it never claimed; whether its missing glossary is an issue is criterion 1.2's to judge |
  | 5 | Cross-platform compatibility | each **checked skill**'s **whole** `SKILL.md`, each reference in its **skill directory** that gives the agent a command to run, and every script that a step runs: each script under its `scripts\`, each one directly in its **skill directory**, and each one in the `scripts\` of a skill group, which several skills can share — the commands a step tells the agent to run, every tool a step names, each script's subprocess and platform-specific calls, and the paths it reads and writes — the workspace [AGENTS.md](AGENTS.md), for criteria 5.6 and 5.7, `template_shape.working_dir` and the section "When the Skill Is Changed" of each **checked skill**'s `README.md`, for criterion 5.7, and `commands.quoted_arguments`, for criterion 5.9 |
  | 6 | Dataflow | the `dataflow` fact group, [DFD.md]({skillGroups.common}/references/DFD.md), [data-types.md]({skillGroups.common}/references/data-types.md), and each **checked skill**'s **whole** `SKILL.md` and `README.md` — every step's section, to compare what it reads and writes with what the Dataflow in `README.md` draws — and, for criterion 6.5, every script that writes data a step uses. A skill whose facts say `has_dataflow: false` is out of scope — its verdict is ➖ `no Dataflow — not applicable`; whether its missing `README.md` or Dataflow is an issue is criterion 1.2's to judge |

- Read **lint.txt** too, for checks 1, 2, 4 and 5: where **checking-criteria.md** say that `lint_skill.py` decides a criterion, take the finding from its line, and quote the line of the file that it names.

- Judge each **checked skill** against **checking-criteria.md** — its `Rules that apply to every check` section, then the section of the check being applied, restricted to the criteria Step 1 put in scope.
  Read both before judging; never work from a remembered rubric.

- **Record every finding for the report**, per check and per skill: its severity — **issue** or **recommendation** — the criterion it breaks (`<check>.<criterion>`), its file and line, the offending line whole from `line_text`, why it breaks the contract or drifts, and how it is settled.
  - A finding with one obvious change becomes a **direct fix**; record that change, with the replacement text when it is a wording change.
  - A finding with more than one reasonable settlement — typically two places that contradict each other, where the user must say which one wins — becomes a **decision entry**; record every line it touches and each **option**, with the lines and files that option would change and what it costs.
  - A check-3 finding records what the check 3 section of **checking-criteria.md** has it quote.

- **Record what each check found clean, too**, for the report's notes — each one on the record rather than silently passed:
  - Check 1 — the criteria that passed, and every template section a skill omits that the check judged legitimate.
  - Check 2 — the criteria that passed; every literal path judged intentional, named with its region, or with its file and kind when it came from outside `SKILL.md`, so a deliberate literal is not mistaken for an unreviewed one; and every file the scan skipped, since an unread file is not a conformant one.
  - Check 3 — the criteria that passed, and every claim recorded as `unknown`, since a claim the workflow can neither confirm nor refute is not a passing one.
  - Check 4 — how many terms were looked at and how many are used, and every skill skipped for having no glossary, named explicitly, since a skipped skill is not a consistent one.
  - Check 5 — the criteria that passed, every command judged shown rather than invoked, and every platform the skill declares, which the check 5 section of **checking-criteria.md** does not count as a defect.
  - Check 6 — the criteria that passed, how many steps, pieces of data and arrows were compared, and every skill skipped for having no Dataflow, named explicitly, since a skipped skill is not a conforming one.

- Record, apart from every finding, each **checker defect** the judging exposed, with the line that misled it.

- Update the run record with **save_step.py**.


## Step 4 - Report the Findings

- **Report in the chat**, then write the same report as **entries.json** and build **review.html** from it.

- **Render Step 3's findings and judge nothing anew.**
  A gap noticed while writing is a gap in the check that should have caught it — record it as a **checker defect**, never as a new **entry**.

- **One section per checked skill**, in the order Step 1 resolved them, opening with one line: the skill, its group, and its overall **verdict** with its totals.

- **Within it, one sub-section per check that ran**, in number order, each laid out as **verdict → notes → entries**:
  - **Verdict** — the check's **verdict** for the section's **checked skill**.
    A check narrowed to some criteria names them beside it, so a narrowed pass never reads as a whole one.
  - **Notes** — one or two unnumbered sentences on what was checked and found clean: the criteria that passed, the facts looked at, and the notes Step 3 recorded for this check.
    They take no number.
  - **Direct fixes**, then **Needs your decision** — both labels always appear.
    An empty one reads **None**: the empty place is what says the check is clean rather than skipped.

- **Number every entry `<check>.<n>`:**
  - `<n>` starts at 1 in each check and never continues across checks — check 3's first entry is `3.1`.
  - Direct fixes and decision entries share one sequence: the direct fixes first, the decision entries continuing after them, so no check carries two `3.1`s.
  - **None** takes no number.
  - A number holds only within this report; a re-run renumbers, so an old number never names an entry in a new report.
  - When the run checked more than one skill, a number is unique only within its skill's section, and the user names both (`imp-app 1.1`).

- **Head every entry** `**<check>.<n> <the problem in one line>**`, followed by its severity and the criterion it breaks.

- **A direct fix is Problem → Fix:**
  - **Problem** — its file and line as a link, the offending text quoted, and why it breaks the contract or drifts.
  - **Fix** — what changes and in which files, with the replacement text itself whenever the change is a wording change.

- **A decision entry is Original → Problem → Options** — the original comes first because the user has to see how the skill actually reads before choosing a side, and the paraphrase inside a problem statement is not enough for that:
  - **Original** — every line the decision touches, each with its file and line as a link and quoted **whole** as a block quote beneath it: from line start to line end, verbatim, dropping only the leading indent and the list marker.
    Never excerpt a line and never shorten it with `…` — a cut line loses the conditions and the scope the choice turns on.
    A table row is quoted as the whole row.
  - **Problem** — why those lines conflict, or what the choice is between.
  - **Options** — `(a)`, `(b)` and so on, each saying what it changes, which lines and files it touches, and what it costs.
    Then **Best option**: the **option** you would pick and, in one sentence, why the others are worse.

- **Expand in proportion to the decision.**
  A direct fix stays two or three lines; a decision entry earns the full treatment.
  Padding a simple entry to the shape of a complex one buries the complex one.

- **A change to a skill's `SKILL.md` or `README.md` names that file's 繁體中文 twin too**, when the skill has one — the twin moves in the same edit, so the fix touches both files.

- **Write the report in 繁體中文, and lead with the twin wherever a cited file has one** — the user reads the twin, and a report built around the English file sends them to the other column for every line:
  - Cite the twin's line, such as `SKILL-tw.md:207`; **make_review.py** shows the English file's line beside it.
  - Quote the twin's sentence in a Problem, and list the twin's lines in an Original.
  - Give a wording change as the twin's new sentence first, then the English file's, after the label 英文檔.
  - Cite and quote a file with no twin, such as a script, as it is, and explain it in 繁體中文.

- **Write the Problem, the Fix and each option's change as a list**: one point to a line that starts with `- `, and two more spaces before the `-` for a point under the one above — a paragraph that carries three causes and four line changes hides the one the user is looking for.
  The chat report uses the same lists.

- The shape, for one skill and one check:

  ```
  ❌ imp-app (common) — 4 個 issue、8 個 recommendation，check 1–4

  ### 1 Template alignment — ❌

  1.1、1.2、1.5–1.8 與 1.10 通過：<看了什麼>。

  **Direct fixes**

  **1.1 沒有以 `/` 叫用的 Prompt Example** — issue，criterion 1.9
  - **Problem**：
    - [SKILL-tw.md:142](<absolute-path>:142)「<twin 的句子>」：<原因>。
  - **Fix**：
    - SKILL-tw.md:142 改成「<twin 的新句子>」。
    - 英文檔：SKILL.md:138 改成「<the new English sentence>」。

  **Needs your decision**

  **1.2 `# CONFIGURATION` 定義了 `app dir`，而不是給出它的值** — issue，criterion 1.3
  - **Original**：
    - [SKILL-tw.md:43](<absolute-path>:43)
      > <整行>
    - [SKILL-tw.md:97](<absolute-path>:97)
      > <整行>
  - **Problem**：
    - <這兩行為什麼衝突>。
  - **Options**：
    - (a) <變更>，改 SKILL-tw.md:97 與 SKILL.md:93；<代價>。
    - (b) <變更>，改 SKILL-tw.md:43 與 SKILL.md:39；<代價>。
  - **Best option**：(a)，<為什麼 (b) 較差>。
  ```

- **Close the report with these, in this order, and nothing else:**
  1. **Root cause** — only when findings in several checks come from one cause: name the cause and the entry numbers it drives.
     The entries stay under their checks; never move them here.
  2. **Checker defects** — each **checker defect** Step 3 recorded, citing the line that misled the scan or the check.
  3. **Not selected** — the checks this run did not apply, named in one line, since an unrun check is not a clean one.
  4. **How to apply** — the link to **review.html**, where the user sets a **choice** on each card and then writes `apply` in the chat; naming numbers still works (e.g. `fix 1.1 3.2`, `fix 1.2(a)`, `fix all of check 1`), and nothing changes until they do one or the other.

- **Write entries.json**, after the report, with the file-creation tool: one JSON object, carrying the report's own text.
  - `run`: the **Run Number**; `skills`: one object per **checked skill**, in the order Step 1 resolved them.
  - Each skill has `n` (its number, from 1), `skill`, `group`, `dir` (the absolute path of its **skill directory**), `verdict`, `totals`, and `checks`: only the checks that ran, in number order.
  - Each check has `check`, `name`, `verdict`, `notes` and `entries`; each entry has `id` (`<check>.<n>`), `severity` (`issue` or `recommendation`), `criterion` (such as `1.3`), `title` and `problem`.
  - A **direct fix** adds `fix`, and has no `options`: an entry with `options` is a **decision entry**.
    A **decision entry** adds `original`, one `{"f": "<file>", "l": N}` per line, with `<file>` given from the **skill directory**; `options`, one `{"letter", "change", "cost"}` per **option**; `best`, the letter of the best **option**; and `why`, one sentence.
    **make_review.py** quotes each `original` line from the file itself, so never copy it.
  - `root_cause`, `checker_defects` (a list) and `not_selected`: the close of the report, or empty.
  - In every text, cite a line as a **line reference**; `**bold**` and `` `code` `` are kept.
    In `problem`, `fix` and an option's `change`, a line that starts with `- ` is a point of a list, as in the report.
  - Give each entry its `plain` as well: an explanation of the entry in plain words, in 繁體中文, for a reader who does not know the **checked skill**, which **review.html** keeps folded under a 白話解釋 button.
    It has four parts, each opened by a `####` heading: what the entry says, in one sentence; the background the reader needs; where the problem is, with an example or a table when one makes it clearer; and the fix, which for a **decision entry** is a table of its **options**, with what each one changes, what it costs and which one is best.
    A fifth part, what to watch when it is applied, follows when another entry changes the same lines.
    Use tables, lists, bold, inline code, fenced code blocks and **line references** in it; it renders Step 3's finding again in other words and judges nothing new.

- Build **review.html** with **make_review.py**: `{python} {skillGroups.common}/skills/check-skill/scripts/make_review.py build --dir "checkpoints/check-skill/{yymmdd}.{N}"`.
  - Exit `0`: the page is written, and the script prints how many entries and line references it holds.
  - Exit `1`: **entries.json** breaks a rule — a file outside the **skill directory**, a line that does not exist, an entry number out of order, text in `{{` and `}}` that is not a **line reference**, a decision entry without its `why` — with a `[FAIL]` line for each; correct **entries.json**, never the checked skill, and run it again until it exits `0`.
  - Exit `2`: a file cannot be read; say so, and leave the report in the chat alone.

- **Make sure review_server.js runs.**
  It serves `checkpoints/check-skill` under the root of the workspace it is started in, so start it from the workspace root.
  When `node --version` fails, say so, and give the path of **review.html** in place of its link.
  - Ask whether one answers: `node {skillGroups.common}/skills/check-skill/scripts/review_server.js --probe`.
  - Exit `0`: one answers; check that the root it prints is this workspace's `checkpoints/check-skill`, and otherwise say so and give the path in place of the link.
  - Exit `1`: nothing answers, so start one in the background, and ask again.
    On macOS and Linux, run `nohup node {skillGroups.common}/skills/check-skill/scripts/review_server.js > /dev/null 2>&1 &`; in PowerShell, run `Start-Process node -ArgumentList '{skillGroups.common}/skills/check-skill/scripts/review_server.js' -WindowStyle Hidden`.
  - Exit `2`: another program holds port 8792; say so, and give the path in place of the link.

- Display the link of **review.html**, `http://127.0.0.1:8792/{yymmdd}.{N}/`, as a clickable Markdown link, or its path when no **review_server.js** runs.
  When the agent has a browser panel, open the link there as well.

- Update the run record with **save_step.py**.


## Step 5 - Update skills.md

- **Run this step on every run**, including one where every checked skill came back clean.
  A clean row is the evidence that an earlier run's findings are gone, so skipping it is what leaves a fixed skill looking broken.

- Run the script `update_dashboard.py` once per checked skill.
  - `--dashboard`: **skills.md** path given under **CONFIGURATION**.
  - `--run`: this run's `{yymmdd-hh}` stamp.
    The script records only its date, as `yyyy-mm-dd`.
  - `--skill`, `--group`, `--path`: the skill, its group and its absolute `SKILL.md` path, as Step 1 resolved them.
    The group names the section the row is filed under.
  - `--result`: once per check that ran, as `<check>:<issues>:<recommendations>` from Step 3's counts; as `<check>:<issues>:<recommendations>:<criteria>` for a check narrowed to some criteria, joined by `+` (e.g. `1:0:1:1.3+1.5`); and as `4:na` for a skill with no glossary, or `6:na` for one with no Dataflow.
  - Example: `{python} {skillGroups.common}/skills/check-skill/scripts/update_dashboard.py --dashboard dashboard/skills.md --run {yymmdd-hh} --skill report-pipeline --group dedi-triage-pipeline --path "<absolute SKILL.md path>" --result 1:1:5 --result 2:0:0 --result 3:0:2 --result 4:na`

- The script:
  1. Creates the dashboard with its header when it does not exist yet, and otherwise reads its table back.
  2. Replaces the skill's cells for the checks this run applied, and **records nothing for a check the run did not select** — that cell keeps its earlier result, marked with the date of the run that produced it, since an unrun check is not evidence that its findings are gone.
     A check narrowed to some criteria does not replace a cell that holds a result of the full check either: the cell keeps it, and the narrowed result follows as a note, as `❌ 5 · 1 (4.8: ✅ 0 · 0 2026-12-04)`, until a full check replaces both.
  3. Sets the row's **Checked** to the date of its newest full check, so a run of only narrowed checks leaves it, and adds no row for a skill that has none; links the skill to its `SKILL.md`, and recomputes the row's overall verdict from its cells.
  4. Clears the row's **needs check** mark only when this run re-applied every check the row holds, in full.
  5. Leaves every other skill's row untouched, files each row under its group's section — sections sorted by group, rows by skill — and refreshes the header's **Updated** field.
  6. Prints each cell it changed as `old -> new`.

- Display, per skill, the cells its call changed as `old -> new`, so the user sees that the dashboard moved and how.
  Say a finding is gone only where its cell fell from what an earlier run left there — that fall is the evidence, and this run alone is not.

- Update the run record with **save_step.py**, with `--last` in it.


## Step 6 - Apply the Named Entries

- **Runs only when the user answers the report** — by writing `apply` after setting choices on **review.html**, or by naming entries.
  A run whose report the user does not answer is complete at Step 5.

- **When this session did not run Steps 0-5 of that run**, take its **Run Number** from the answer of the user — the link of **review.html** carries it — or else ask the user for it, and find `{python}` and `{skillGroups.common}` as Step 0 does: `{python}` in the `.venv`, and `{skillGroups.common}` in [config.yaml](config.yaml).

- **On `apply`, read the choices of review-status.json**: `{python} {skillGroups.common}/skills/check-skill/scripts/make_review.py selections --dir "checkpoints/check-skill/{yymmdd}.{N}"`.
  - It prints each entry that has a **choice** or a **comment**, and each **direct fix** with no choice as `apply (default)`.
    Then it prints the selection line in the form below (e.g. `fix 1.1, 4.3(a)`), which names those direct fixes too, the entries marked `?`, and how many are pending.
  - Numbers the user names in the chat win over **review-status.json**: say where the two differ.
  - Say which entries will be applied, then apply them without asking again.
  - Answer each entry marked `?` in the chat, and leave it unapplied.
  - Read each chosen entry's **comment**; a comment that asks for a change the entry does not give is a question to the user before that entry is applied.

- **Read the selection by the report's numbers** — `fix 1.1 3.2`, a range such as `1.1-1.3`, `all of check 3`, or `all`:
  - A **decision entry** needs its **option** (`1.2(a)`); named without one, ask which, and never pick one for the user.
  - When the run checked more than one skill, a number needs its skill (`imp-app 1.1`).
  - A number the report does not carry, or one that could mean two entries, is a question to the user, never a guess.

- **Apply the entries one by one, in the order named**, and report each as it lands: what changed, in which files, and at which lines, as links.

- These rules apply to each entry:
  - **Change what the entry names and nothing more.**
    A problem noticed while editing is reported, not fixed — it has not been judged, and the next run is what judges it.
  - **Mirror every change into the 繁體中文 twin of the file it changes in the same step** — `SKILL-tw.md` for `SKILL.md`, `README-tw.md` for `README.md` — under the same heading, keeping every heading, glossary term, inline-code span, fenced block and link target in English.
    A changed reference file with a `-tw` twin moves with its twin the same way.
  - **Propagate a rename** — of a term, a file, a heading or a script flag — to everywhere the **skill directory** names it: the glossary, every step, the twins, each script's help text, and the Dataflow, Step Purposes and Files Each Step Uses of `README.md`, which name each step exactly as its heading.
  - **When a change alters a value or a definition, find every other sentence in the skill that restates it** — prose often repeats a table's numbers or a glossary entry — and change those too, so the fix does not open a new drift of its own.
  - **When a change introduces or rewrites a term, update its glossary entry** in the same edit, and use the term — bolded, as the glossary spells it — wherever the prose names it.
  - **Never edit outside the skill directory.**
    A **checker defect** is fixed in check-skill itself only when the user asks for it separately.

- **After the last entry, set the skill's needs check mark on the dashboard**, so its row is not mistaken for a check of the edited skill:
  - Example: `{python} {skillGroups.common}/skills/check-skill/scripts/update_dashboard.py --dashboard dashboard/skills.md --skill imp-app --mark-modified`

- Update the run record of the run whose report the user answered, with **save_step.py**, with `--last` in it.
  Its `result` stays `completed`, as rule 12 of [save_step.md]({skillGroups.common}/scripts/save_step.md) tells.

- Close by listing the entries applied, any skipped and why, and that re-running `/check-skill` on the skill is what confirms them.
