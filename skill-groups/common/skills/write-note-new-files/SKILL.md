---
name: write-note-new-files
description: >-
  Reads the newFiles list from the Obsidian recently-added-files plugin's data.json
  and writes a fixed "New Notes" section in today's daily note
  ({wikiDir}/write-note/note-yyMMdd-<day>.md, where wikiDir comes from the workspace
  config.yaml) — merging into the existing "New Notes" section when present, otherwise
  appending it — with a `Note:` Obsidian wikilink (`[[<basename>]]`, falling back to a
  `[<name>](<relative-path>)` Markdown link when the basename is ambiguous) to each
  newly added wiki Markdown file.
---

# TERMINOLOGY

Each skill uses these terms with the same definition.

- **Run Number** — the number of one run, `{yymmdd}.{N}`.
  `{N}` is the sequence number of the run of this skill on that date, and it starts at 1.
- **Run record** — the file that records the time and the model of each step of one run.
  The analysis of the efficiency of a skill uses it.

# DEDICATED TERMINOLOGY

The terms that only this skill uses.

- **Daily note** — the note of one day that the write-note skill writes, and that this skill makes when it is not there.
- **Recently-added-files data** — the `data.json` of the recently-added-files plugin of Obsidian, which lists the files that were added to the wiki vault.
- **New Notes section** — the section `## <N>. New Notes` of the **Daily note**, with one `Note:` line for each new file.

# CONFIGURATION

The values that this skill uses in a run.

The inputs and tools, which the run reads or runs:

- **Workspace configuration** — the [config.yaml](config.yaml) at the root of the workspace.
- **Recently-added-files data** — `{wikiDir}\.obsidian\plugins\recently-added-files\data.json`, or the path that the prompt gives.

The last outputs, which a person, a different skill or a subsequent analysis reads:

- **Run record** — `database\skill-runs\write-note-new-files\{yymmdd}.{N}.yaml`.
- **Daily note** — `{wikiDir}\write-note\note-{yyMMdd}-{day}.md`.

# MUST FOLLOW

- Run the workflow one step at a time, and show the number of each step.
- **This skill has no `run step N` selector — every run is a whole run.**
- **This skill produces neither an MD report nor step files.**
  It changes the **Daily note**, and writes the run record of each run.
- This skill only **reads** the Obsidian recently-added-files `data.json` and **edits the target daily note**.
  It must not modify `data.json` and must not call any ADO write API.
- Follow the [write-note]({skillGroups.common}/skills/write-note/SKILL.md) conventions for the daily-note header and section numbering (`## <N>. <Title>`).
  For the `Note:` line, **prefer an Obsidian wikilink** `Note: [[<basename>]]`, and **fall back** to the `Note: [<name>](<relative-path>)` Markdown link only when that wikilink is not workable (see Step 2).
- `Note:` is the current label; `Notes:` is its legacy form.
  Write only `Note:`, but recognize an existing `Notes:` line as the same kind of entry when merging and de-duplicating.
- **The skill does not support tags.**
  If the prompt has a `tags:` line, tell the user in Step 0 that the skill does not support tags and does not write them, and then continue the run.
  Do not read or change the `Tags:` lines and the `- **Tags**:` field that a daily note already has.
- Obey [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) for the Run Number and the run record of a run.
- **Before the skill stops, show the paths of the daily note and of the run record.**
  Show the path of the daily note only if the run wrote it.
  Write the path of the run record as a Markdown link that starts at the workspace, with the forward slash as the separator: `[{yymmdd}.{N}.yaml](database/skill-runs/write-note-new-files/{yymmdd}.{N}.yaml)`.
  Do this for each run, also for a run that stops before Step 2.
- A run that stops before Step 2 ends writes `result: stopped` and `stopped_at` in its run record.

# Prompt Examples

## Prompt 1

```
/write-note-new-files
```

## Prompt 2

```
Add today's Obsidian recently-added files as a new Notes section in today's daily note.
```


# Workflow

## Step 0 - Warmup

- Read [config.yaml](config.yaml), the configuration file at the root of the workspace, and find these values:
  - **`wikiDir`**: the Obsidian vault root — every wiki file this skill reads or writes lives under `{wikiDir}\`.
  - **`skillGroups`**: the map from the name of a group to the root of its skills.
    The directory of this skill is `{skillGroups.common}\skills\write-note-new-files\`.
  - Replace each `{wikiDir}` and `{skillGroups.common}` in this `SKILL.md` with the value that you found.
    Do this also in the commands and in each link target.
  - If `config.yaml` is missing, or if a necessary key is not in it, stop, and tell the user to supply it.

- Parse the user's prompt for:
  - **Data.json path** (optional): the Obsidian recently-added-files plugin data file.
    Defaults to `{wikiDir}\.obsidian\plugins\recently-added-files\data.json`.
    Use the user-supplied path if provided.
    It MUST exist — if it does not, abort and tell the user.
  - **Date** (optional): the target daily-note date in `yyyy-MM-dd`.
    Defaults to the current local date.
  - **Tags line** (not supported): a `tags: <tag1>, <tag2>` line.
    If the prompt has one, tell the user that the skill does not support tags and does not write them, and continue.

- Derive the target note slug `note-<yyMMdd>-<day>` where `<day>` is the two-letter weekday abbreviation (`Su`/`Mo`/`Tu`/`We`/`Th`/`Fr`/`Sa`) of the target date.

- Get the current local date and time, in the format `yyyy-MM-dd HH:mm`, for the header timestamps.

- Save the canonical skill invocation, thus the run record can store it as its prompt.

- Get the Run Number, as run-data-rules.md tells, and write the run record of the run.

- Add this step to the run record.


## Step 1 - Read newFiles

- Read the `data.json` and parse `recentFiles.newFiles` — an ordered array of `{ "path": ..., "basename": ... }` entries.
  The `path` is relative to the wiki vault root (`{wikiDir}\`), e.g. `triage-pipeline-run/build_2797162_triage.md`.

- If `newFiles` is missing or empty, tell the user there are no new files and **stop** (do not create or edit the note).

- For each entry, resolve `{wikiDir}\<path>` to an existing file and keep only entries that resolve to an existing wiki `.md` file.
  Warn and skip any entry that does not resolve (do not invent paths).
  Preserve the `newFiles` order.

- **Exclude the target daily note itself.**
  The plugin records the daily note as a newly added file as soon as this skill creates it, so `newFiles` often contains `write-note/note-<yyMMdd>-<day>.md`.
  Drop that entry — linking a note to itself is never useful.
  Say so when skipping it.

- Display the resolved list as a short table: `#`, basename, path.

- Add this step to the run record.


## Step 2 - Write the "New Notes" Section

- Target file: `{wikiDir}\write-note\note-<yyMMdd>-<day>.md`.
  - If it does **not** exist, create it with the write-note header (`# note-<yyMMdd>-<day>`, then `- **Skill**: write-note`, `- **Date**: <yyyy-MM-dd>`, `- **Created**: <now>`, `- **Updated**: <now>`).
  - If it **exists**, preserve the original `Created` value and set `Updated` to the current date-time.

- The section title is **fixed** to `New Notes`.
  Check whether a `New Notes` section (heading matching `^## \d+\. New Notes\b`) already exists in the file:
  - **If it exists — merge**: append the new `Note:` lines into that existing `New Notes` section (after its current `Note:` / legacy `Notes:` lines, before the next `## ` heading or EOF).
    Keep the section's existing number, heading, and body — do not duplicate them.
  - **If it does not exist — append**: count the existing `^## ` headings and add a new section `## <N>. New Notes` (where `<N>` is `count + 1`) at the end of the file, with an optional one-line body description.

- `Note:` lines: add one `Note:` line per resolved new file.
  **Prefer an Obsidian wikilink** `Note: [[<basename>]]` (the `<basename>` **without** the `.md` extension).
  - **Check the wikilink is workable first**: `<basename>` must resolve **unambiguously** to exactly one Markdown file in the wiki vault — glob `{wikiDir}\**\<basename>.md` (case-insensitive) and count the matches.
    - **Exactly one match** → the wikilink is workable → write `Note: [[<basename>]]`.
    - **Zero or two-or-more matches** (Obsidian cannot disambiguate a duplicated basename) → **not workable** → fall back to the **vault-root-relative Markdown link** `Note: [<basename>](<relative-path>)`, where `<relative-path>` is the entry's vault-relative `path` prefixed with `/` (e.g. `/triage-pipeline-run/build_2797162_triage.md`).
      Use forward slashes `/` and URL-encode spaces (` ` → `%20`).
  - **Do not duplicate** a `Note:` line already present in the `New Notes` section — treat the wikilink `[[<basename>]]` and the Markdown link `[<basename>](<relative-path>)` for the same file as the **same** entry (do not add one form when the other is already present), and treat a legacy `Notes:` line as the same entry as a `Note:` line.

- Save the file.

- Display the saved file path and a short preview of the `New Notes` section (indicate whether it was created or merged).

- Add this step to the run record, and write `result: completed`, because it is the last step.
