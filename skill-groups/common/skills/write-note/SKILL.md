---
name: write-note
description: The skill creates a daily note Markdown file in the notes directory (noteDir of config.yaml, by default wiki/write-note), or adds a section to the daily note that is already there, translating any non-English content (e.g., Chinese) to English. It connects to Azure DevOps to get the title of each work item, build, pull request or shared parameter that the note links.
---

# TERMINOLOGY

- **Run Number** — the number of one run, `{yymmdd}.{N}`.
- **Run record** — the file that records the prompt, the AI model, the time and the result of one run.

# DEDICATED TERMINOLOGY

- **Daily note** — the note of one day, which this skill makes and adds sections to, and which other skills read and change.
- **Referenced note** — the wiki Markdown file that the `notes:` line of the prompt names.
- **gate.py** — the script that stops a run in Step 0, before it writes a file, when an input breaks a rule of its rule doc, `gate.md`.
- **Cross-vault link** — the Markdown link that `{python} {skillGroups.common}/scripts/obsidian_link.py "<path>" --md --text <name>` prints for a file: an `obsidian://` link that opens the file in its vault.
  When the **Daily note** is not in `{llmWikiDir}\`, each link from it to a Markdown file is a cross-vault link, because a relative path and a path from the root of a vault do not go from one Obsidian vault to a different vault.
  Show each warning that the script writes.

# CONFIGURATION

- **Referenced note** — in `{llmWikiDir}\`.
- **gate.py** — `{skillGroups.common}\skills\write-note\scripts\gate.py`.

- **Run record** — `database\skill-runs\write-note\{yymmdd}.{N}.yaml`.
- **save_step.py** — `{skillGroups.common}\scripts\save_step.py`.
- **Daily note** — `{noteDir}\note-{yyMMdd}-{day}.md`.

# MUST FOLLOW

- Run the workflow one step at a time, and show the number of each step.
- **This skill produces neither an MD report nor step files.**
  It makes or changes the **Daily note**, and writes the run record of each run.
- Translate any non-English content (e.g., Traditional Chinese, Simplified Chinese, Japanese) to English.
  Preserve URLs, code, command names, identifiers, and proper nouns verbatim.
- Preserve the meaning faithfully.
  Do not paraphrase away technical detail.
- **Step 0 runs gate.py before the run writes a file: `gate.md` gives its rules for `llmWikiDir`, the referenced note and a `tags:` line.**
- **The skill does not support tags.**
  Do not read or change the `Tags:` lines and the `- **Tags**:` field that a daily note already has.
- **save_step.py** gets the Run Number and writes the run record, as [save_step.md]({skillGroups.common}/scripts/save_step.md) tells.
- **If a step stops the run after Step 0 writes the run record, that step first runs save_step.py, with `--stopped` and the cause.**
  For a skill without step files, save_step.py changes only the run record.
- **Before the skill stops, show the paths of the daily note and of the run record.**
  Show the path of the daily note only if the run wrote it.
  Write the path of the run record as a Markdown link that starts at the workspace, with the forward slash as the separator: `[{yymmdd}.{N}.yaml](database/skill-runs/write-note/{yymmdd}.{N}.yaml)`.
  Do this for each run, also for a run that stops before Step 1.

# Prompt Examples

## Prompt 1

```
/write-note
notes:  pr-fix_0709
```

## Prompt 2

```
Write a note for today from Alex:

你這邊 能不能幫們做個skill 就是 submit pr 前 會自動把要做的test case 加到 debug.custom.args
```

## Prompt 3

```
Append today's note from Alex:
Pipeline 觸發後 結果會 mail 給我
```


# Workflow

## Step 0 - Warmup

- Find `{python}`, the Python of the `.venv` at the root of the workspace.
  It is `.venv/bin/python` on macOS and Linux, and `.venv\Scripts\python.exe` on Windows.
  Run each script of this skill with `{python}`.
  Each command runs in a new shell, and a new shell does not use the `.venv` that a different command started.
  If the workspace has no `.venv`, stop.
  Tell the user to make it, as step 3 of forge-setup.md in the `common` skill group tells.

- Read [config.yaml](config.yaml), the configuration file at the root of the workspace, and find these values:
  - **`llmWikiDir`**: the root of the shared LLM wiki, an Obsidian vault that many workspaces write into — every wiki file this skill reads lives under `{llmWikiDir}\`.
  - **`noteDir`** (optional): the directory of the daily notes, from the root of the workspace, for example `notes/daily`.
    When `config.yaml` has no `noteDir`, it is `{llmWikiDir}\write-note`.
    The `[PASS]` line of rule 1 of **gate.py** gives it.
  - **`skillGroups`**: the map from the name of a group to the root of its skills.
    The directory of this skill is `{skillGroups.common}\skills\write-note\`.
  - **Forge name**: the name of the root directory of the workspace, for example `InvestForge`.
    Each section that this skill writes starts with the line `Forge: <Forge name>`, because other workspaces write into the same files.
  - Replace each `{python}`, `{llmWikiDir}`, `{noteDir}` and `{skillGroups.common}` in this `SKILL.md` with the value that you found.
    Do this also in the commands and in each link target.
  - If `config.yaml` is missing, or if a necessary key is not in it, stop, and tell the user to supply it.
    **gate.py** examines `llmWikiDir`.

- Parse the user's prompt for:
  - **Date**: Target note date in `yyyy-MM-dd`.
    If not provided, default to the current local date.
  - **Source / Author**: The person the note is from (e.g., `Alex`).
    If not provided, omit the source heading.
  - **Body**: The raw note text (may contain non-English characters and URLs).
  - **Tags line** (not supported): a `tags: <tag1>, <tag2>` line.
    If the prompt has one, give `--tags` to **gate.py**.
  - **Note reference** (optional): a reference to an existing note/report MD given as `notes: <name>` (e.g. `notes: pr-fix_0709`).
    Give `--notes <name>` to **gate.py**: the `[PASS]` line of its rule 2 gives the wiki-relative path of the note, or the absolute path of a note out of the wiki, for the `Note:` line.
    Omit if not provided.
  - **Notes directory**: Defaults to `{noteDir}`.
    Use the user-supplied path if provided.

- Run **gate.py**, with `--notes` and `--tags` when the prompt has these lines.
  - Example: `{python} {skillGroups.common}/skills/write-note/scripts/gate.py --notes pr-fix_0709 --tags`
  - If it exits `2`, show each `[FAIL]` line, and stop: the run writes nothing.
  - Show each `[WARN]` line to the user, and continue.

- Derive the **file slug** as `note-yyMMdd-<day>` where:
  - `yyMMdd` is two-digit year, two-digit month, two-digit day, no separators.
  - `<day>` is the two-letter abbreviation of the target date's weekday: `Su`, `Mo`, `Tu`, `We`, `Th`, `Fr`, `Sa`.
  - Example: `2026-05-12` (a Tuesday) -> `note-260512-Tu`.

- If the body is missing, ask the user.

- Ensure the notes directory exists.
  Create it if not.

- Get the current local date and time, in the format `yyyy-MM-dd HH:mm`, for header timestamps.

- Save the canonical skill invocation, thus the `prompts` of the run record can store it.

- Get the Run Number and write the run record with **save_step.py**: `{python} {skillGroups.common}/scripts/save_step.py --skill write-note --new-run --prompt "<canonical skill invocation>" --model "<model>"`.

- Update the run record with **save_step.py**.


## Step 1 - Create or Append Note File

- Target file: `<notes-dir>\note-<yyMMdd>-<day>.md` (e.g., `{noteDir}\note-260512-Tu.md`).

- If the file does not exist, create it with the following header:
  - **Title**: `# note-<yyMMdd>-<day>` (e.g., `# note-260512-Tu`).
  - **Header fields** (bullet list immediately after the title):
    - **Skill**: write-note
    - **Date**: `<yyyy-MM-dd>` (the full date, for readability).
    - **Created**: current date-time
    - **Updated**: current date-time

- If the file already exists:
  - Preserve the original `Created` value.
  - Update `Updated` to the current date-time.
  - Append the new section at the end.

- Append the note section:
  - Heading: auto-generate a concise topic heading from the body content (3-7 words, Title Case, no trailing punctuation).
    It should summarize the main subject of the note (e.g., `Created run-pr Skill`, `Update X750 Pipeline White List`, `Pipeline Trigger Email Notification`).
    - **Prefix with a sequence number**: every `##` section in the file must start with `<N>. ` where `<N>` is the 1-based index of that section within the file.
      When appending, count the existing `^## ` headings in the file and use `<count+1>` as the prefix.
      Final form: `## <N>. <Topic>` (e.g., `## 1. Created run-pr Skill`, `## 2. Update X750 Pipeline White List`).
    - If a source was provided, append ` (from <Source>)` to the heading (e.g., `## 1. Created run-pr Skill (from Alex)`).
    - If the body is too short or ambiguous to summarize, fall back to `## <N>. Note` (or `## <N>. From <Source>` when a source is provided).
  - Body: the line `Forge: <Forge name>`, an empty line, and then the translated English text.
  - URLs: render as `[<link-text>](<url>) (<title>)` where only the link text is clickable and the title is plain text after the link.
    Rules for `<link-text>`:
    - If the URL contains an id (e.g., `sharedParameterId=<id>`, `_workitems/edit/<id>`, `buildId=<id>`, `pullRequestId=<id>`), use the bare id as the link text.
      Examples:
      - ADO work item: `[3574782](https://.../_workitems/edit/3574782) (SMBIOS0018 ...)`.
      - ADO shared parameter: `[3367502](https://.../sharedParameters?sharedParameterId=3367502&_a=values) (C419E_SMBIOS_Type_45)`.
      - ADO build results: `[1234567](https://.../_build/results?buildId=1234567) (FW_DEV #1234567)`.
      - ADO PR: `[12345](https://.../pullrequest/12345) (Fix X750 whitelist)`.
    - If the URL has no id, fall back to a short friendly name derived from the URL context (e.g., file path, page title, last meaningful segment).
      Examples:
      - ADO Git file preview: `[run-pr/SKILL.md @ my_branch](https://dev.azure.com/contoso/Firmware/_git/tools?version=GBuser/me/my_branch&path=/{skillGroups.common}/skills/run-pr/SKILL.md&_a=preview) (run-pr SKILL)`.
    - The `(<title>)` suffix is the human-readable title fetched from ADO (e.g., `System.Title` for work items / shared parameters) or derived from the page context.
      Omit the suffix only when no meaningful title can be obtained.
    - If the user already supplied a Markdown link, preserve it as-is.
    - Only fall back to a bare angle-bracket link `<https://...>` when no meaningful link text can be derived.
  - Code, identifiers, file paths, and command names: wrap in backticks.

- Auto-add references:
  - If the note's content was moved or copied from another wiki MD file, or the user explicitly cites a source MD, add a `>Note: [<title>](<relative-path>)` blockquote line immediately after the section heading.
  - The path must be relative to the note's location (e.g., from `{llmWikiDir}\write-note\` use `../topics/<file>.md`).
    When the daily note is not in `{llmWikiDir}\`, write a **Cross-vault link** to the source MD in place of the relative path.
  - URL-encode spaces in the link target (` ` -> `%20`); keep the display text human-readable.
  - If multiple sources apply, list each on its own `>Note:` line.
  - Skip this step if no source MD is known.

- Add the `notes:` line (only if a **Note reference** was parsed in Step 0):
  - Append a plain (non-blockquote) `Note: [<name>](<relative-path>)` line at the end of the section body (before the next `## ` heading or EOF), using the resolved MD path as a **vault-root-relative** link (from the `{llmWikiDir}\` vault root use `/<dir>/<name>.md`, e.g. `/triage-test-case/<name>.md`; URL-encode spaces `%20`).
    When the daily note is not in `{llmWikiDir}\`, the link is a **Cross-vault link** to the path that **gate.py** gave: `{llmWikiDir}\<path>` for a wiki-relative path, or else the absolute path.
  - Idempotency: if a plain `Note:` line — or a legacy `Notes:` line — for the same `<name>` already exists in the section, do not duplicate it.
    The `>Note:` blockquote added by **Auto-add references** is a separate form and does not count.

- Save the file.

- Display the saved file path and a short preview (the appended section).

- Update the run record with **save_step.py**, with `--last`, because it is the last step.


# Translation Rules

- Translate Chinese / Japanese / Korean prose into clear, concise English.
- Keep terms in English when they are already English in the source (e.g., `pipeline`, `PR`, `pipeline branch`).
- Do not invent details.
  If something is ambiguous, render it literally.
- Preserve list structure, line breaks between paragraphs, and inline emphasis.
