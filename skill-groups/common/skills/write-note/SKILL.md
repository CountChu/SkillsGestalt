---
name: write-note
description: The skill creates a daily note Markdown file in wiki/write-note, or adds a section to the daily note that is already there, translating any non-English content (e.g., Chinese) to English. It connects to Azure DevOps to get the title of each work item, build, pull request or shared parameter that the note links.
---

# TERMINOLOGY

Each skill uses these terms with the same definition.

- **Run Number** — the number of one run, `{yymmdd}.{N}`.
  `{N}` is the sequence number of the run of this skill on that date, and it starts at 1.
- **Run record** — the file that records the time and the model of each step of one run.
  The analysis of the efficiency of a skill uses it.

# DEDICATED TERMINOLOGY

The terms that only this skill uses.

- **Daily note** — the note of one day, which this skill makes and adds sections to, and which other skills read and change.
- **Referenced note** — the wiki Markdown file that the `notes:` line of the prompt names.

# CONFIGURATION

The values that this skill uses in a run.

The inputs and tools, which the run reads or runs:

- **Workspace configuration** — the [config.yaml](config.yaml) at the root of the workspace.
- **Referenced note** — in `{wikiDir}\`.

The last outputs, which a person, a different skill or a subsequent analysis reads:

- **Run record** — `database\skill-runs\write-note\{yymmdd}.{N}.yaml`.
- **Daily note** — `{wikiDir}\write-note\note-{yyMMdd}-{day}.md`.

# MUST FOLLOW

- Run the workflow one step at a time, and show the number of each step.
- **This skill has no `run step N` selector — every run is a whole run.**
- **This skill produces neither an MD report nor step files.**
  It makes or changes the **Daily note**, and writes the run record of each run.
- Translate any non-English content (e.g., Traditional Chinese, Simplified Chinese, Japanese) to English.
  Preserve URLs, code, command names, identifiers, and proper nouns verbatim.
- Preserve the meaning faithfully.
  Do not paraphrase away technical detail.
- If the prompt specifies `notes:`, the referenced note MD MUST exist (resolve it under `{wikiDir}\`).
  Validate it in Step 0 before writing anything.
- **The skill does not support tags.**
  If the prompt has a `tags:` line, tell the user in Step 0 that the skill does not support tags and does not write them, and then continue the run.
  Do not read or change the `Tags:` lines and the `- **Tags**:` field that a daily note already has.
- Obey [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) for the Run Number and the run record of a run.
- **Before the skill stops, show the paths of the daily note and of the run record.**
  Show the path of the daily note only if the run wrote it.
  Write the path of the run record as a Markdown link that starts at the workspace, with the forward slash as the separator: `[{yymmdd}.{N}.yaml](database/skill-runs/write-note/{yymmdd}.{N}.yaml)`.
  Do this for each run, also for a run that stops before Step 1.
- A run that stops before Step 1 ends writes `result: stopped` and `stopped_at` in its run record.

# Prompt Examples

## Prompt 1

```
/write-note
notes:  pr-fix_0709
```

## Prompt 2

```
Write a note for today from Kane:

你這邊 能不能幫們做個skill 就是 submit pr 前 會自動把要做的test case 加到 debug.custom.args
```

## Prompt 3

```
Append today's note from Kane:
Pipeline 觸發後 結果會 mail 給我
```


# Workflow

## Step 0 - Warmup

- Read [config.yaml](config.yaml), the configuration file at the root of the workspace, and find these values:
  - **`wikiDir`**: the Obsidian vault root — every wiki file this skill reads or writes lives under `{wikiDir}\`.
  - **`skillGroups`**: the map from the name of a group to the root of its skills.
    The directory of this skill is `{skillGroups.common}\skills\write-note\`.
  - Replace each `{wikiDir}` and `{skillGroups.common}` in this `SKILL.md` with the value that you found.
    Do this also in the commands and in each link target.
  - If `config.yaml` is missing, or if a necessary key is not in it, stop, and tell the user to supply it.

- Parse the user's prompt for:
  - **Date**: Target note date in `yyyy-MM-dd`.
    If not provided, default to the current local date.
  - **Source / Author**: The person the note is from (e.g., `Kane`).
    If not provided, omit the source heading.
  - **Body**: The raw note text (may contain non-English characters and URLs).
  - **Tags line** (not supported): a `tags: <tag1>, <tag2>` line.
    If the prompt has one, tell the user that the skill does not support tags and does not write them, and continue.
  - **Note reference** (optional): a reference to an existing note/report MD given as `notes: <name>` (e.g. `notes: pr-fix_0709`).
    Resolve `<name>` to a wiki MD file — try `{wikiDir}\write-note\<name>.md`, else glob `{wikiDir}\**\<name>.md` — and it MUST exist.
    If it does not resolve to exactly one existing file, abort and tell the user (do not invent a path).
    Capture its wiki-relative path for the `Note:` line.
    Omit if not provided.
  - **Notes directory**: Defaults to `{wikiDir}\write-note`.
    Use the user-supplied path if provided.

- Derive the **file slug** as `note-yyMMdd-<day>` where:
  - `yyMMdd` is two-digit year, two-digit month, two-digit day, no separators.
  - `<day>` is the two-letter abbreviation of the target date's weekday: `Su`, `Mo`, `Tu`, `We`, `Th`, `Fr`, `Sa`.
  - Example: `2026-05-12` (a Tuesday) -> `note-260512-Tu`.

- If the body is missing, ask the user.

- Ensure the notes directory exists.
  Create it if not.

- Get the current local date and time, in the format `yyyy-MM-dd HH:mm`, for header timestamps.

- Save the canonical skill invocation, thus the run record can store it as its prompt.

- Get the Run Number, as run-data-rules.md tells, and write the run record of the run.

- Add this step to the run record.


## Step 1 - Create or Append Note File

- Target file: `<notes-dir>\note-<yyMMdd>-<day>.md` (e.g., `{wikiDir}\write-note\note-260512-Tu.md`).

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
    - If a source was provided, append ` (from <Source>)` to the heading (e.g., `## 1. Created run-pr Skill (from Kane)`).
    - If the body is too short or ambiguous to summarize, fall back to `## <N>. Note` (or `## <N>. From <Source>` when a source is provided).
  - Body: the translated English text.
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
  - If the note's content was moved or copied from another wiki MD file, or the user explicitly cites a source MD, add a `> Note: [<title>](<relative-path>)` blockquote line immediately after the section heading.
  - The path must be relative to the note's location (e.g., from `{wikiDir}\write-note\` use `../topics/<file>.md`).
  - URL-encode spaces in the link target (` ` -> `%20`); keep the display text human-readable.
  - If multiple sources apply, list each on its own `> Note:` line.
  - Skip this step if no source MD is known.

- Add the `notes:` line (only if a **Note reference** was parsed in Step 0):
  - Append a plain (non-blockquote) `Note: [<name>](<relative-path>)` line at the end of the section body (before the next `## ` heading or EOF), using the resolved MD path as a **vault-root-relative** link (from the `{wikiDir}\` vault root use `/<dir>/<name>.md`, e.g. `/triage-test-case/<name>.md`; URL-encode spaces `%20`).
  - Idempotency: if a plain `Note:` line — or a legacy `Notes:` line — for the same `<name>` already exists in the section, do not duplicate it.
    The `> Note:` blockquote added by **Auto-add references** is a separate form and does not count.

- Save the file.

- Display the saved file path and a short preview (the appended section).

- Add this step to the run record, and write `result: completed`, because it is the last step.


# Translation Rules

- Translate Chinese / Japanese / Korean prose into clear, concise English.
- Keep terms in English when they are already English in the source (e.g., `pipeline`, `PR`, `pipeline branch`).
- Do not invent details.
  If something is ambiguous, render it literally.
- Preserve list structure, line breaks between paragraphs, and inline emphasis.
