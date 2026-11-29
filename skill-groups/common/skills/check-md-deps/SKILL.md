---
name: check-md-deps
description: Checks the dependencies a Markdown file declares in its header quote - the > lines at its head, one link to each document it depends on, then the date and the fingerprint it was last confirmed against - and whether the TW twin beside it, <name>-tw.md, has kept up with it, and reports what has gone stale and what is malformed, each with a numbered suggestion in check-wiki-doc's report format. It changes no file until the user names the suggestions to apply. Use it on a SKILL.md, an RSDC, a template or a wiki note, or on a directory of them, and when asked whether a document's dependencies are still current.
---

# TERMINOLOGY

Each skill uses these terms with the same definition.

- **Run Number** — the number of one run, `{yymmdd}.{N}`.
  `{N}` is the sequence number of the run of this skill on that date, and it starts at 1.
- **Run record** — the file that records the prompt, the AI model, the time and the result of one run.
  The analysis of the efficiency of a skill uses it.

# DEDICATED TERMINOLOGY

The terms that only this skill uses.
Define every noun the steps rely on, then **use the term** below instead of restating what it means — the glossary owns the definition, and a step that repeats it will drift from it.

- **target file** — a Markdown file this run checks, named on the prompt by its path; a directory named there stands for every `.md` file under it.
- **header quote** — the `>` lines at the head of a **target file**, under its frontmatter, its title or a twin's pairing line: the target file's own version first, when it gives one — `> Version: 261010` — then one **dependency** on each line: a link to the document depended on, then `cited` when only the sections the target file cites count, then the date it was confirmed and that document's **fingerprint** then, each in inline code of its own — `` > [[RSDC-Standard]]  `2026-10-10`  `a6b1c2712472` ``.
  The **Dependency Checker**'s docstring is the one definition of the format.
- **dependency** — one line of a **header quote** after its Version line: the target file relies on the document it links, and is read again whenever that document changes.
- **fingerprint** — the first 12 hex digits of the SHA-256 of the linked document's content, as the **Dependency Checker** computes it, narrowed to the sections the target file cites when the line says `cited`.
- **verdict** — what the **Dependency Scanner** finds of one dependency: `UNCHANGED`; `CHANGED` — the document changed since the target file was confirmed against it, so the target file may no longer hold; `NO_RECORD`; `NOTHING_CITED`; `MISSING`; or `UNRESOLVED`.
- **TW twin** — the `<name>-tw.md` beside a **target file**: its 繁體中文 translation, which the `chinese` skill writes.
  A target file whose own name ends in `-tw.md` is a twin, and is not checked for one.
- **twin verdict** — what the **Twin Differ** finds of a TW twin, from git: `UNCHANGED`; `INCREMENTAL` — the target file changed since the commit that last changed its twin, and the change set names what to translate again; `FULL` — no baseline the twin can be updated from, with the reason, such as a twin never committed or one with uncommitted changes of its own; or `UNCHECKED`, when the comparison could not run.
- **format problem** — a line the **Dependency Checker** cannot take as a dependency where one belongs: malformed, misplaced outside the header quote, or declaring a document a second time.
- **criteria** — the four things a run checks, each the heading of one part of the report:
  1. **Format** — every dependency line is read as one, sits in the header quote, is declared once and links to exactly one file, and a `cited` line has a section to cite.
  2. **Recorded** — every dependency carries a date and a fingerprint.
  3. **Current** — every recorded fingerprint is the document's fingerprint now.
  4. **Twin** — every TW twin has kept up with its target file.
- **suggestion** — one numbered item of the report, `<criterion>.<n>`: a change that can be made directly, or a decision between options that the user makes.
- **report format** — the shape of check-wiki-doc's report, which this skill's report takes: a verdict for each criterion, every finding linked as `file:line` with its original line, the suggestions numbered under the finding they answer, and those that need the user's decision set out as original lines, problem, then options.
- **Dependency Checker** — the shared `depends_on.py`: it reads a header quote, computes fingerprints, and records them anew (`record`).
- **Dependency Scanner** — this skill's `scan_md_deps.py`: everything a program can find about the target files' header quotes — each dependency's verdict, each format problem, and, for a `CHANGED` dependency whose document is in git, the commits since its date, the commit whose content it was confirmed against, and the diff since then — and, for a target file with a TW twin, its twin verdict and change set, as one JSON.
  It writes nothing.
- **Twin Differ** — the `chinese` skill's `diff_md.py`, which the **Dependency Scanner** runs as a command: from git, what changed in a file since the commit that last changed its TW twin.
  This skill never edits it.

# CONFIGURATION

The values that this skill uses in a run.

The inputs and tools, which the run reads or runs:

- **Workspace configuration** — the [config.yaml](config.yaml) at the root of the workspace.
- **Dependency Checker** — `{skillGroups.common}/scripts/depends_on.py`.
- **Dependency Scanner** — `{skillGroups.common}/skills/check-md-deps/scripts/scan_md_deps.py`.
- **Twin Differ** — `{skillGroups.common}/skills/chinese/scripts/diff_md.py`.
- **report format** — Step 4 - Report the Results of [check-wiki-doc](../check-wiki-doc/SKILL.md).
- **Run data rules** — `{skillGroups.common}\rules\run-data-rules.md`.
- **chinese skill** — `{skillGroups.common}/skills/chinese/SKILL.md`.

The last outputs, which a person, a different skill or a subsequent analysis reads:

- **Run record** — `database\skill-runs\check-md-deps\{yymmdd}.{N}.yaml`.
- **Step saver** — `{skillGroups.common}\scripts\save_step.py`.
- **Target files** — the paths that the prompt gives, and the `<name>-tw.md` beside each.

# MUST FOLLOW

- Run the workflow one step at a time, and show the number of each step.
- **This skill has no `run step N` selector — every run is a whole run.**
  It keeps no step file for a step to read back, and a whole run costs one scan.
- **This skill produces neither an MD report nor a step file.**
  Its product is the report in the conversation; besides its **run record**, the only files it changes are target files, in Step 3 alone — and a TW twin, only through the `chinese` skill, which Step 3 runs for a twin suggestion the user names.
  `lint_skill.py` rule 13 warns when the README.md does not give a file that a step writes.
- **Change no file but the run record before the user names the suggestions to apply.**
  The report is what a run is for; a fix made unasked hides the finding it fixes.
- **Never suggest a record the run has not earned.**
  A `record` is suggested only for a dependency whose document has been read where it changed, and the target file found to still hold; a record made to silence a verdict vouches for a file nobody checked.
- The **step saver** gets the Run Number and writes the run record, as [save_step.md]({skillGroups.common}/scripts/save_step.md) tells.
- **Before the skill stops, show the path of the run record** — at the end of Step 2, and again at the end of Step 3 when it runs.
  Show only the path, as a Markdown link whose target starts at the workspace and uses the forward slash — not as inline code or plain text: `[{yymmdd}.{N}.yaml](database/skill-runs/check-md-deps/{yymmdd}.{N}.yaml)`.

# Prompt Examples


## Prompt 1

```
/check-md-deps
skill-groups/common/skills/compile-skill/SKILL.md
```

## Prompt 2

```
/check-md-deps
skill-groups/common/skills/gen-rsdc-skill/assets
skill-groups/common/skills/gen-rsdc-app/assets/RSDC-App-tmp.md
```

## Prompt 3

```
RSDC-App-tmp.md 的依賴還是最新的嗎？
```


# Workflow

## Step 0 - Warmup

- Find `{python}`, the Python of the `.venv` at the root of the workspace.
  It is `.venv/bin/python` on macOS and Linux, and `.venv\Scripts\python.exe` on Windows.
  Run each script of the steps that follow with `{python}`: the scripts need `PyYAML`.
  Each command runs in a new shell, and a new shell does not use the `.venv` that a different command started.
  If the workspace has no `.venv`, stop.
  Tell the user to make it, as step 3 of forge-setup.md in the `common` skill group tells.

- Read [config.yaml](config.yaml), the configuration file at the root of the workspace, if it is there, and find this value:
  - **`skillGroups`**: the map from the name of a group to the root of its skills.
    The directory of this skill is `{skillGroups.common}\skills\check-md-deps\`, and the **Dependency Checker** is in `{skillGroups.common}\scripts\`.
  - Replace each `{python}` and `{skillGroups.common}` in this `SKILL.md` with the value that you found.
    Do this also in the commands and in each link target.
  - Without a `config.yaml`, take `{skillGroups.common}` to be the directory two levels above this skill's own — the one that holds `skills\` — and run without `--config`: a dependency whose link names a value of `config.yaml`, such as `{llmWikiDir}`, then shows as `UNRESOLVED`, and a `[[Name]]` link to a note outside the target file's vault — the RSDC standard, for a document written in another workspace — shows as `MISSING`; the report says why.

- Check the **Dependency Scanner** and the **Dependency Checker** exist before running the workflow.
  Without the **Twin Differ**, every TW twin shows as `UNCHECKED`.

- The prompt agrees with one of the examples in **Prompt Examples**.
  Parse it, and find these items:
  - the **target files**: each path on its own line after the command, or the files a natural-language request names — a directory stands for every `.md` file under it.

- If no target file can be parsed, ask the user for it.

- Display the target paths.

- Get the Run Number and write the run record with the **step saver**: `{python} {skillGroups.common}/scripts/save_step.py --skill check-md-deps --new-run --prompt "<canonical skill invocation>" --model "<model>"`.
  Update the run record with the **step saver**.


## Step 1 - Scan the Dependencies

- Run the **Dependency Scanner** on the target paths of Step 0, with `--config` when Step 0 found a `config.yaml`.
  - Example: `{python} {skillGroups.common}/skills/check-md-deps/scripts/scan_md_deps.py "skill-groups/common/skills/compile-skill/SKILL.md" --config config.yaml`

- The script:
  1. Finds each target file's **header quote**, reads each **dependency** on it, and lists every **format problem** — malformed, misplaced or a second declaration.
  2. Resolves each link, computes the **fingerprint** now, and gives each dependency its **verdict**; a `cited` dependency also names the sections its fingerprint covers.
  3. For each `CHANGED` dependency whose document is in git: lists the commits since the dependency's date, finds the baseline — the newest commit whose content has the recorded fingerprint, or failing that the last commit on or before that date, marked approximate — and gives the diff of the fingerprinted text from the baseline to now.
  4. For each target file with a **TW twin** beside it, runs the **Twin Differ** and gives the twin its **twin verdict**, with the baseline and the change set it prints.
  5. Prints it all as one JSON, and writes nothing.

- Act on its exit status:
  - `0`: every dependency and every TW twin is `UNCHANGED`, and there is no format problem; continue.
  - `1`: something was found; continue.
  - `2`: a target path does not exist or cannot be read; report what it printed, ask for the path, and run this step again.

- Display, for each target file, its dependencies with their verdicts, its count of format problems, and its twin verdict when it has a TW twin.

- Update the run record with the **step saver**.


## Step 2 - Write the Suggestions

- Read the JSON of Step 1.
  For each `CHANGED` dependency, read its diff — or, with no diff, the sections it names, or the whole document, as they are now — and the lines of the target file that rely on it: those citing the sections it names, or, for a dependency that is not `cited`, every line that relies on the document.
  For each TW twin whose twin verdict is not `UNCHANGED`, read its change set and the reason it gives.

- These rules apply to each instruction that follows:
  - Write the report in the **report format**, in the language of the prompt.
    Leave out check-wiki-doc's write-back to its architecture document: this step writes nothing but the run record.
  - Base every finding on the JSON and on what was read above — invent no change and no line.
    When it cannot be decided from them whether the target file still holds, make it a decision for the user, and say what is unknown.
  - Quote every line in full, as check-wiki-doc does, never cut short.
  - A suggestion to record names the target file and the link — what the **Dependency Checker**'s `record` takes — and is made only as MUST FOLLOW allows.

- Report the four **criteria** in order, each with its verdict, its findings and their **suggestions**:
  1. **Format**: for each format problem, the line as it should read, in full — or, for a second declaration, which line to keep; for an `UNRESOLVED` or `MISSING` link, the link that names the file, or a decision when it is not clear which file was meant; for `NOTHING_CITED`, the `cited` to drop, or the citation the target file lacks.
  2. **Recorded**: for each `NO_RECORD` dependency, the document to read, and then the record to make — or the change to the target file, when the document no longer says what the target file relies on.
  3. **Current**: for each `CHANGED` dependency, the commits and the change, then either the record to make, when the change leaves the target file true, or the edit to the target file, line by line, when it does not — or a decision between the two, set out as the report format sets it out, when it is unclear which side should change.
  4. **Twin**: for each TW twin whose twin verdict is `INCREMENTAL`, its change set, then the suggestion to run the `chinese` skill on the target file, which translates only the change set; for `FULL`, the reason, then the suggestion to run the `chinese` skill, which translates the whole file — or, when the twin has uncommitted changes of its own, a decision between committing them first, by hand, so that the `chinese` skill keeps them and translates only what changed, and letting it translate the whole file over them; for `UNCHECKED`, what stopped the comparison.

- End the report by saying that no file has been changed, and that the user names the suggestions to apply by their numbers.

- Update the run record with the **step saver**, with `--last`: the report is what a run is for, and a run whose user names no suggestion ends here.


## Step 3 - Apply the Named Suggestions

- Run this step only once the user names suggestions of the report of Step 2 by their numbers — `做 1.1 3.2`, `1.1-1.3`, or every suggestion of one criterion.
  When a number is unclear, or names nothing in that report, ask; never guess.

- Apply each named suggestion as the report wrote it:
  - an edit: change exactly the lines it names, and no other;
  - a record: run the **Dependency Checker**'s `record` on the target file and the link it names, with `--cited` for a `cited` dependency.
    When a twin sits beside the target file, `<name>-tw.md`, record it the same way: the `chinese` skill copies the header quote into the twin unchanged, so the two must keep the same record.
    - Example: `{python} {skillGroups.common}/scripts/depends_on.py record "skill-groups/common/skills/compile-skill/README.md" --target "[[SkillCompiler-RSDC]]" --cited`
  - a twin: run the `chinese` skill on the target file — e.g. `/chinese skill-groups\common\skills\compile-skill\SKILL.md`.
    It translates only the change set when the twin has a baseline, and the whole file when it has none; it asks before it writes, and commits the pair on the user's yes.
    A twin updated and not committed shows as `FULL` in the scan that follows, its changes being uncommitted, until the pair is committed.

- Run the **Dependency Scanner** again on the target files changed, as Step 1 does.
  - Example: `{python} {skillGroups.common}/skills/check-md-deps/scripts/scan_md_deps.py "skill-groups/common/skills/compile-skill/SKILL.md"`

- Report each named suggestion as done, with the verdicts the scan now gives, and say which suggestions remain unapplied.

- Update the run record with the **step saver**, with `--last` again, because it is the last step.
