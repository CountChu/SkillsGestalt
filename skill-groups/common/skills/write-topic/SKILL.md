---
name: write-topic
description: The skill creates or appends a topic Markdown file in wiki/write-topic, using English by default or Traditional Chinese when the prompt includes a standalone `Chinese` language selector.
---

# TERMINOLOGY

- **Run Number** — the number of one run, `{yymmdd}.{N}`.
- **Working Dir** — the directory for one run, which holds all the working data of the run: its step files, its data files and its temporary files.
- **Checkpoint Dir** — a Working Dir in `checkpoints\` at the root of the workspace.
- **Step file** — the `step_{N}.yaml` in the Working Dir.
- **Run record** — the file that records the prompt, the AI model, the time and the result of one run.

# DEDICATED TERMINOLOGY

- **Topic file** — the wiki page `<Title>.md` that this skill creates or appends.
- **Forbidden title character** — the character `#`, `^`, `[`, `]` or `|`.
  The title is the name of the topic file, and an Obsidian link cannot find a file that has one of these characters in its name.
- **gate.py** — the script that stops a run in Step 0, before it writes a file, when an input breaks a rule of its rule doc, `gate.md`.
- **Task source** — a Source that the prompt gives as `Task N` or `Task N.M`: a task of the workspace, in the file `{tasksDir}\Task N.md`.
  `{tasksDir}` is `tasksDir` of `config.yaml`, or `tasks` at the root of the workspace when it is not set.
  Its link is `[Task N @ <Forge name>](<obsidian link of the task file>)`, because many workspaces write into the same topic files, and the name of a task is not unique among them.

# CONFIGURATION

- **gate.py** — `{skillGroups.common}\skills\write-topic\scripts\gate.py`.
- **obsidian_link.py** — `{skillGroups.common}\scripts\obsidian_link.py`.
- **Images directory** — `{llmWikiDir}\images\`.

- **Working Dir** — the Checkpoint Dir, `checkpoints\write-topic\{yymmdd}.{N}\`.

- **Run record** — `database\skill-runs\write-topic\{yymmdd}.{N}.yaml`.
- **save_step.py** — `{skillGroups.common}\scripts\save_step.py`.
- **Topic file** — `{llmWikiDir}\write-topic\<Title>.md`.
  `llmWikiDir` comes from the [config.yaml](config.yaml) of the workspace, and Step 0 finds its value.

# MUST FOLLOW

- Run the workflow one step at a time, and show the number of each step.
- The topic filename is `<Title>.md` (verbatim title with spaces, e.g., `TSG.md`, `Agent Feature in Teams.md`).
  The full path is `{llmWikiDir}\write-topic\<Title>.md`.
- **Step 0 runs gate.py before the run writes a file: `gate.md` gives its rules for `llmWikiDir` and the forbidden title characters.**
  Do not change the title yourself: Step 0 asks the user for a different title.
- The topic file is a wiki page, not an MD report of one run.
  It collects sections over many runs, so its header has no `Run record` and no `Prompt` field, and a run never removes its existing content.
- **save_step.py** gets the Run Number, writes the step files and updates the run record, as [save_step.md]({skillGroups.common}/scripts/save_step.md) tells.
- **If a step stops the run after Step 0 writes the run record, that step first runs save_step.py, with `--stopped` and the cause.**
  For a skill without step files, save_step.py changes only the run record.
- Obey [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) for the Working Dir of a run.
- **Before the skill stops, show the paths of the topic file and of the run record.**
  Show only the two paths as clickable Markdown links, not as inline code or plain text.
  - For the **topic file**, show the Markdown link that `{python} {skillGroups.common}/scripts/obsidian_link.py "{llmWikiDir}/write-topic/<Title>.md" --md` prints, and show any warning the script writes.
    If the script exits 1, show the path of the file as plain text instead, and after the output tell the user one time that `{llmWikiDir}` is not in an Obsidian vault: copy `templates/forge/obsidian/` of the `common` skill group into it as `.obsidian/`, and open it in Obsidian one time.
  - For the **run record**, use `[{yymmdd}.{N}.yaml](database/skill-runs/write-topic/{yymmdd}.{N}.yaml)`.
  - Do this for each run, also for a run that stops early.
- The output language defaults to English.
  A standalone `Chinese` line immediately after `/write-topic` selects Traditional Chinese for the new content instead.
- Translate prose into the selected output language.
  Preserve URLs, code, command names, identifiers, and proper nouns verbatim.
- Preserve the meaning faithfully.
  Do not paraphrase away technical detail.

# Prompt Examples

## Prompt 1

```
/write-topic
title: TSG
content: TSG stands for Troubleshooting Guide.
```

## Prompt 2

```
/write-topic
Chinese
title: 疑難排解指南
content: 這是一份供維運團隊使用的結構化操作手冊。
```

## Prompt 3

```
/write-topic
Chinese
title: RM - Flash Gen12 BIOS, CPLD and BMC
source: Task 49.11
content: 用 RM 刷 Gen12 的 BIOS、DC-SCM CPLD 與 BMC 的指令。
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
  - **`llmWikiDir`**: the root of the shared LLM wiki, an Obsidian vault that many workspaces write into — every wiki file this skill reads or writes lives under `{llmWikiDir}\`.
  - **`skillGroups`**: the map from the name of a group to the root of its skills.
    The directory of this skill is `{skillGroups.common}\skills\write-topic\`.
  - **`tasksDir`**: the folder of the tasks, for a **Task source**; `tasks` when it is not set.
  - **Forge name**: the name of the root directory of the workspace, for example `InvestForge`.
    The `Source:` line of each section that this skill writes names the Forge, because other workspaces write into the same files.
  - Replace each `{python}`, `{llmWikiDir}` and `{skillGroups.common}` in this `SKILL.md` with the value that you found.
    Do this also in the commands and in each link target.
  - If `config.yaml` is missing, or if a necessary key is not in it, stop, and tell the user to supply it.
    **gate.py** examines `llmWikiDir`.

- Parse the user's prompt for required inputs:
  - **Output language**: Inspect the first non-empty line after `/write-topic`.
    If it is the standalone word `Chinese` (case-insensitive), use Traditional Chinese.
    If it is `English` or no language selector is present, use English.
    Treat the selector as control metadata and do not include it in the topic content.
  - **Title**: Topic title (free-form, e.g., `TSG`, `Agent Feature in Teams`).
    Used as both the H1 and the file name.
  - **Source**: Original source URL or document reference (e.g., ADO wiki link), or a **Task source**.
    Optional.
  - **Author**: Original author of the source content.
    Optional.
  - **Body**: The raw topic content (may contain non-English characters, URLs, lists, code blocks).
    Accept either `content:` or `body:` as the field label.
  - **Topics directory**: Defaults to `{llmWikiDir}\write-topic`.
    Use the user-supplied path if provided.

- If the title or body is missing, ask the user.

- If the Source is a **Task source**, make its link.
  - If the task file is not there, show its path, and ask the user for the correct task.
  - Run **obsidian_link.py** with the path of the task file, `--md` and `--text "Task N @ <Forge name>"`, and use the link that it prints as the Source.
    Example: `{python} {skillGroups.common}/scripts/obsidian_link.py "tasks/Task 49.11.md" --md --text "Task 49.11 @ InvestForge"`
  - If the script exits 1, stop, and tell the user that the workspace is not an Obsidian vault.

- Run **gate.py**, with the title, and with `--topics-dir` when the prompt gives a topics directory.
  - Example: `{python} {skillGroups.common}/skills/write-topic/scripts/gate.py --title "Agent Feature in Teams"`
  - If its rule 1 fails, show the `[FAIL]` line, and stop: the run writes nothing.
  - If its rule 2 fails, show the `[FAIL]` line, and ask the user for a different title: offer the title that the line gives.
    Run **gate.py** again with the title of the answer, and use it as the Title in the rest of the run.
    If the user gives no title that passes, stop the run: it writes no file, thus it has no path to show.

- Ensure the topics directory exists.
  Create it if not.

- Get the current local date-time for header timestamps.
  In PowerShell, use `Get-Date -Format "yyyy-MM-dd HH:mm"`.
  On macOS/Linux, use `date '+%Y-%m-%d %H:%M'`.

- Save the canonical skill invocation (the `/write-topic` line and the fields that this step parses, without any wrapper text around them).

- Get the Run Number and write the run record with **save_step.py**: `{python} {skillGroups.common}/scripts/save_step.py --skill write-topic --new-run --prompt "<canonical skill invocation>" --model "<model>"`.
  Put the canonical skill invocation into the item of its `prompts`.

- Save `step_0.yaml`, with: the output language, title, source, author, body, topics directory, the header date-time and the Forge name.
  Update the run record with **save_step.py**, which also writes `step_N.yaml` from `--set` and `--json`.


## Step 1 - Create or Append Topic File

- Read the inputs from `step_0.yaml`.

- Target file: `<topics-dir>\<Title>.md` (e.g., `{llmWikiDir}\write-topic\TSG.md`).

- If the file does not exist, create it with the following header:
  - **Title**: `# <Title>` (e.g., `# TSG`).
  - **Header fields** (bullet list immediately after the title):
    - **Skill**: write-topic
    - **Created**: current date-time
    - **Updated**: current date-time
  - A horizontal rule (`---`) separating the header from the body.

- If the file already exists:
  - Preserve the original `Created` value.
  - Update `Updated` to the current date-time.
  - Append the new section at the end (under a new numbered `##` heading derived from the user prompt — see **Section numbering** below — or merge into an existing matching section if the user explicitly says so).

- Body conventions:
  - The first line of each new section, under its `##` heading, is the `Source:` line; a section merged into an existing one gets the line too, above the merged text.
    - For a **Task source**: `Source: <link of the Task source>`, whose text already names the Forge.
    - For a different Source: `Source: <Markdown link to the source URL> @ <Forge name>`.
    - With no Source: `Source: <Forge name>`.
  - When the prompt gives an Author, the next line is `Author: <name>`.
  - A section has no `Forge:` line.
    A section that an earlier run wrote can have one: do not change or remove it.
    The source and the author go with the section, because the sections of one topic can come from different sources.
  - The header has no `Source` and no `Author`.
    A file that an earlier run wrote can have them in its header: do not change or remove them.
  - Translate prose into the selected output language: clear, concise English by default, or Traditional Chinese when `Chinese` was selected.
  - Apply the selected language only to the newly created or appended content.
    Do not translate or otherwise rewrite existing topic content.
  - URLs: keep as bare links wrapped in angle brackets `<https://...>` on their own line, unless the user already supplied a Markdown link.
  - Code, identifiers, file paths, command names: wrap in backticks.
  - Preserve list structure, numbered steps, code blocks, and inline emphasis from the source.
  - For images referenced in the source, use Obsidian-style embeds (`![[image-name.png]]`) only if the image is already in `{llmWikiDir}\images\`; otherwise note the image with a placeholder and ask the user to attach it as `<Forge name>-<image-name>`, because the images of all workspaces share `images\`, and an image with the same name must not be overwritten.

- Section numbering:
  - Number every top-level `##` body section sequentially with an `N. ` prefix, in document order: `## 1. <Heading>`, `## 2. <Heading>`, ….
  - Do **not** number `###` (or deeper) subsections, the `# <Title>` H1, or the header / `Reference` block.
  - When appending, give the new `##` section the next number in sequence.
    If sections are inserted, removed, or reordered, renumber all top-level `##` sections so they stay contiguous starting at `1`.

- Auto-add references:
  - If the topic content was moved or copied from another wiki MD file, add a `> Reference: [<title>](<relative-path>)` blockquote line immediately after the section heading.
  - The path must be relative to the topic file's location.
  - URL-encode spaces in the link target (` ` -> `%20`); keep the display text human-readable.
  - If multiple sources apply, list each on its own `> Reference:` line.

- Save the topic file.

- Save `step_1.yaml`, with: the topic file path, whether the file was created or appended, and the heading of the new section.

- Update the run record with **save_step.py**, with `--last`, because it is the last step.

- Display a short preview (the new or appended section), and then the paths of the topic file and of the run record, as MUST FOLLOW tells.


# Output Language Rules

- **English (default)**: Translate non-English prose, including Chinese, Japanese, and Korean, into clear, concise English.
- **Chinese**: Write prose in Traditional Chinese.
  Preserve Traditional Chinese prose and translate other explanatory prose into Traditional Chinese.
- Keep terms in English when they are already English in the source (e.g., `pipeline`, `PR`, `BIOS`, `TSG`).
- Keep structural metadata labels such as `Skill`, `Source`, `Author`, `Created`, `Updated`, and `Reference` in English in both output languages.
- Do not invent details.
  If something is ambiguous, render it literally.
- Preserve list structure, line breaks between paragraphs, and inline emphasis.
