---
name: write-note-new-files
description: >-
  Reads the newFiles list from the Obsidian recently-added-files plugin's data.json
  and writes a fixed "New Notes" section in today's daily note
  ({noteDir}/note-yyMMdd-<day>.md, where noteDir comes from the workspace config.yaml and
  is {llmWikiDir}/write-note by default) — merging into the "New Notes" section of this workspace when present, otherwise
  appending it — with a `Note:` Obsidian wikilink (`[[<basename>]]`, falling back to a
  `[<name>](<relative-path>)` Markdown link when the basename is ambiguous) to each
  newly added wiki Markdown file.
---

# TERMINOLOGY

- **Run Number** — the number of one run, `{yymmdd}.{N}`.
- **Run record** — the file that records the prompt, the AI model, the time and the result of one run.

# DEDICATED TERMINOLOGY

- **Daily note** — the note of one day that the write-note skill writes, and that this skill makes when it is not there.
- **data.json** — the file of the recently-added-files plugin of Obsidian that lists the files that were added to the wiki vault.
- **New Notes section** — the section `## <N>. New Notes` of the **Daily note**, with one `Note:` line for each new file.
- **Cross-vault link** — the Markdown link that `{python} {skillGroups.common}/scripts/obsidian_link.py "<path>" --md --text <name>` prints for a file: an `obsidian://` link that opens the file in its vault.
  When the **Daily note** is not in `{llmWikiDir}\`, each link from it to a wiki file is a cross-vault link, because a wikilink and a path from the root of a vault do not go from one Obsidian vault to a different vault.
  Show each warning that the script writes.

# CONFIGURATION

- **data.json** — `{llmWikiDir}\.obsidian\plugins\recently-added-files\data.json`, or the path that the prompt gives.

- **Run record** — `database\skill-runs\write-note-new-files\{yymmdd}.{N}.yaml`.
- **save_step.py** — `{skillGroups.common}\scripts\save_step.py`.
- **Daily note** — `{noteDir}\note-{yyMMdd}-{day}.md`.

# MUST FOLLOW

- Run the workflow one step at a time, and show the number of each step.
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
- **save_step.py** gets the Run Number and writes the run record, as [save_step.md]({skillGroups.common}/scripts/save_step.md) tells.
- **If a step stops the run after Step 0 writes the run record, that step first runs save_step.py, with `--stopped` and the cause.**
  For a skill without step files, save_step.py changes only the run record.
- **Before the skill stops, show the paths of the daily note and of the run record.**
  Show the path of the daily note only if the run wrote it.
  Write the path of the run record as a Markdown link that starts at the workspace, with the forward slash as the separator: `[{yymmdd}.{N}.yaml](database/skill-runs/write-note-new-files/{yymmdd}.{N}.yaml)`.
  Do this for each run, also for a run that stops before Step 2.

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
  - **`skillGroups`**: the map from the name of a group to the root of its skills.
    The directory of this skill is `{skillGroups.common}\skills\write-note-new-files\`.
  - **Forge name**: the name of the root directory of the workspace, for example `InvestForge`.
    Each section that this skill writes starts with the line `Forge: <Forge name>`, because other workspaces write into the same files.
  - Replace each `{python}`, `{llmWikiDir}`, `{noteDir}` and `{skillGroups.common}` in this `SKILL.md` with the value that you found.
    Do this also in the commands and in each link target.
  - If `config.yaml` is missing, or if a necessary key is not in it, stop, and tell the user to supply it.
  - If `llmWikiDir` is not in `config.yaml`, stop, and write nothing.
    Tell the user that this skill writes into the shared LLM wiki: set `llmWikiDir` in `config.local.yaml` to that vault, and run `gen_config.py`.

- Parse the user's prompt for:
  - **Data.json path** (optional): the Obsidian recently-added-files plugin data file.
    Defaults to `{llmWikiDir}\.obsidian\plugins\recently-added-files\data.json`.
    Use the user-supplied path if provided.
    It MUST exist — if it does not, abort and tell the user.
  - **Date** (optional): the target daily-note date in `yyyy-MM-dd`.
    Defaults to the current local date.
  - **Tags line** (not supported): a `tags: <tag1>, <tag2>` line.
    If the prompt has one, tell the user that the skill does not support tags and does not write them, and continue.

- Derive the target note slug `note-<yyMMdd>-<day>` where `<day>` is the two-letter weekday abbreviation (`Su`/`Mo`/`Tu`/`We`/`Th`/`Fr`/`Sa`) of the target date.

- Get the current local date and time, in the format `yyyy-MM-dd HH:mm`, for the header timestamps.

- Save the canonical skill invocation, thus the `prompts` of the run record can store it.

- Get the Run Number and write the run record with **save_step.py**: `{python} {skillGroups.common}/scripts/save_step.py --skill write-note-new-files --new-run --prompt "<canonical skill invocation>" --model "<model>"`.

- Update the run record with **save_step.py**.


## Step 1 - Read newFiles

- Read **data.json** and parse `recentFiles.newFiles` — an ordered array of `{ "path": ..., "basename": ... }` entries.
  The `path` is relative to the wiki vault root (`{llmWikiDir}\`), e.g. `triage-pipeline-run/build_2797162_triage.md`.

- If `newFiles` is missing or empty, tell the user there are no new files and **stop** (do not create or edit the note).

- For each entry, resolve `{llmWikiDir}\<path>` to an existing file and keep only entries that resolve to an existing wiki `.md` file.
  Warn and skip any entry that does not resolve (do not invent paths).
  Preserve the `newFiles` order.

- **Exclude the target daily note itself.**
  When the daily note is in `{llmWikiDir}\`, the plugin records it as a newly added file as soon as this skill creates it, so `newFiles` often contains its path from `{llmWikiDir}\`, by default `write-note/note-<yyMMdd>-<day>.md`.
  Drop that entry — linking a note to itself is never useful.
  Say so when skipping it.

- Display the resolved list as a short table: `#`, basename, path.

- Update the run record with **save_step.py**.


## Step 2 - Write the "New Notes" Section

- Target file: `{noteDir}\note-<yyMMdd>-<day>.md`.
  - If it does **not** exist, create it with the write-note header (`# note-<yyMMdd>-<day>`, then `- **Skill**: write-note`, `- **Date**: <yyyy-MM-dd>`, `- **Created**: <now>`, `- **Updated**: <now>`).
  - If it **exists**, preserve the original `Created` value and set `Updated` to the current date-time.

- The section title is **fixed** to `New Notes`.
  Check whether a `New Notes` section of this workspace (heading matching `^## \d+\. New Notes\b`, and first body line `Forge: <Forge name>`) already exists in the file; a `New Notes` section of a different workspace is not this section:
  - **If it exists — merge**: append the new `Note:` lines into that existing `New Notes` section (after its current `Note:` / legacy `Notes:` lines, before the next `## ` heading or EOF).
    Keep the section's existing number, heading, and body — do not duplicate them.
  - **If it does not exist — append**: count the existing `^## ` headings and add a new section `## <N>. New Notes` (where `<N>` is `count + 1`) at the end of the file; its first body line is `Forge: <Forge name>`, then an optional one-line body description.

- `Note:` lines: add one `Note:` line per resolved new file.
  **Prefer an Obsidian wikilink** `Note: [[<basename>]]` (the `<basename>` **without** the `.md` extension).
  - **Check the wikilink is workable first**: `<basename>` must resolve **unambiguously** to exactly one Markdown file in the wiki vault — glob `{llmWikiDir}\**\<basename>.md` (case-insensitive) and count the matches.
    - **Exactly one match** → the wikilink is workable → write `Note: [[<basename>]]`.
    - **Zero or two-or-more matches** (Obsidian cannot disambiguate a duplicated basename) → **not workable** → fall back to the **vault-root-relative Markdown link** `Note: [<basename>](<relative-path>)`, where `<relative-path>` is the entry's vault-relative `path` prefixed with `/` (e.g. `/triage-pipeline-run/build_2797162_triage.md`).
      Use forward slashes `/` and URL-encode spaces (` ` → `%20`).
  - **When the daily note is not in `{llmWikiDir}\`**, neither form is workable: write `Note: ` and the **Cross-vault link** of `{llmWikiDir}\<path>`, with `<basename>` as its text.
  - **Do not duplicate** a `Note:` line already present in the `New Notes` section — treat the wikilink `[[<basename>]]`, the Markdown link `[<basename>](<relative-path>)` and the **Cross-vault link** for the same file as the **same** entry (do not add one form when the other is already present), and treat a legacy `Notes:` line as the same entry as a `Note:` line.

- Save the file.

- Display the saved file path and a short preview of the `New Notes` section (indicate whether it was created or merged).

- Update the run record with **save_step.py**, with `--last`, because it is the last step.
