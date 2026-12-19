---
name: asd-ste
description: Rewrites one English Markdown file in ASD-STE100 Simplified Technical English (STE, Issue 9) as a draft beside it, and puts the draft in the file's place once the user approves it. Headings, fenced blocks, inline code, link targets, placeholders and the source's own header quote stay unchanged, and every statement is kept; the prose follows the STE rules and dictionary, one sentence per line. A script checks the kept spans, the sentence limits and each word; the run offers to commit the draft and to have the chinese skill write its 繁體中文 twin, and builds an HTML review page that a local Node.js review server serves. On approval it replaces the source file and its twin, records the source file again in each dependent that still holds, and checks the result. It has two commands. The draft command writes the draft, checks it and builds the review page, and the replace command, after the user's review, puts the draft in the source file's place. Each step saves its outputs in a step file of the run, and a run record keeps the prompt and model of each command. It refuses a -tw.md twin, an STE file or a non-English source. Triggers "rewrite in STE", "Simplified Technical English", "ASD-STE100".
---

> [ste-rules.md](references/ste-rules.md)  `2026-11-21`  `95af3501355c`

# TERMINOLOGY

- **Run Number** — the number of one run, `{yymmdd}.{N}`.
- **Working Dir** — the directory for one run, which holds all the working data of the run: its step files, its data files and its temporary files.
- **Checkpoint Dir** — a Working Dir in `checkpoints\` at the root of the workspace.
- **Step file** — the `step_{N}.yaml` in the Working Dir.
- **Run record** — the file that records the prompt, the AI model, the time and the result of one run.

# DEDICATED TERMINOLOGY

- **command** — the word on the third line of the prompt: `draft` or `replace`.
  There is one in each prompt, and it decides which steps run.
- **`draft` command** — the command that runs Steps 0 to 6 in a new run: it writes the draft, checks it, offers to commit it and to have its TW twin written, and builds the review page.
- **`replace` command** — the command that runs Step 0 and Step 7, after the user reviews the draft, in the run of a `draft` command of the same source file: it puts the draft in the source file's place.
- **source file** — the English Markdown file this run rewrites: a reference, a rule doc, a template, a skill's `SKILL.md` — any `.md`.
- **draft** — the file this run writes beside the source file, for the user to review, at the path **draft.py** gives.
  It is the source file said again in STE: the same headings, fenced blocks, links and placeholders, and the same statements, with the prose rewritten.
  Once the user approves it, Step 7 puts it in the source file's place.
- **STE file** — a file already in STE: its header quote declares **ASD-STE100_ISSUE9.pdf**.
  A draft is one, and so is a source file that a draft has replaced.
- **ASD-STE100_ISSUE9.pdf** — ASD-STE100 Simplified Technical English, Issue 9.
  No step reads it: Step 3 only fingerprints it, for the **header quote**.
- **ste-rules.md** — this skill's own summary of the writing rules and the general recommendations of Part 1, with the number of each, followed by the replacements documents like these need most and the House Rules that say how STE is applied to a Markdown file.
  Step 2 writes by it.
- **ste-dictionary.json** — the words of Part 2 as one JSON file: each approved word with its parts of speech and the forms it may take, and each unapproved word with the approved words that replace it.
  It also records the issue, the date and the fingerprint of the PDF it was built from.
- **project-approved words** — the words this project approves beyond Issue 9, as a table: each word with its parts of speech, its forms, its meaning and why the user approved it.
  `check_ste.py` accepts each one as an approved word, and prints an `[INFO]` line that names each one a file uses.
- **project rules** — the writing rules this project adds beyond Issue 9 and the House Rules of **ste-rules.md**, as a second table beside the **project-approved words**: each rule with an example, how it is checked and why the user added it.
  `check_ste.py` gives a `[WARN]` line where the prose may break a rule that the table marks as checked, as it does for two negatives that give a positive meaning.
- **us-spelling.json** — the shared list of British spellings, each with its American spelling, behind the rule "Write English in American spelling" of [md-style.md]({skillGroups.common}/rules/md-style.md) (STE rule 1.14).
  `check_ste.py` finds each one, and its -s, -ed, -ing and -er forms, in the prose and in every kept span.
- **technical word** — a word the draft uses that ste-dictionary.json does not approve in that use: a word it does not approve at all, or an approved word in a technical meaning the dictionary does not give it (STE rule 1.3), such as *record* for data a system keeps.
  It is a technical noun of the source file's subject (STE rule 1.5), such as *repository* or *Dataflow*, or a technical verb (STE rule 1.12), such as *parse*.
  The **header note** lists every one the draft uses, and `check_ste.py` reports none of them.
  A name that md-style.md lets keep its British spelling is listed there too, so that the spelling check passes it.
- **kept span** — a stretch of the source file that reaches the draft byte for byte: every `#` heading line, every fenced block, every inline-code span, every link target and wiki link (`[[name]]`), every `{PLACEHOLDER}` token and every `{placeholder}` token, the frontmatter's keys and every value but `description`, and every line of the source file's own header quote.
- **header quote** — the run of `>` lines at the head of a Markdown file, under its frontmatter or its title: the file's own version first, when it gives one, such as `> Version: 261013`, then one dependency on each line, a link followed by the date and the fingerprint **depends_on.py** records, each in inline code.
- **header note** — the block quote under the header quote of the draft, three lines: a link to the source file, the statement that the source file is correct where the two do not agree, and `Technical words:` followed by every **technical word** the draft uses.
- **STE check** — the comparison Step 3's `check_ste.py` makes: every kept span of the source file is in the draft, and the draft keeps every STE rule a program can measure.
  A `[FAIL]` is a rule broken; a `[WARN]` is a word or a sentence that the agent has to decide about.
  With `--ste` alone, `check_ste.py` checks an STE file by the rules a program can measure, with no source file to compare.
- **depends_on.py** — the shared script: it reads a header quote, fingerprints the files it names, and records each date and fingerprint.
- **dependent** — a document whose header quote records the source file, in any workspace that uses this one's skill group.
  Step 7 records the source file again in each one that still holds after the replacement.
- **draft.py** — this skill's script: it gives the paths a run uses for a source file and says whether the source file is a TW twin or an STE file, puts the approved draft and its TW twin in the place of the source file and its TW twin, and lists the dependents.
- **findings file** — the JSON file `check_ste.py` writes with `--findings`: every finding it reports, in full, where the printed report shortens a list.
  Step 1 writes `step_1-findings.json` and Step 3 writes `step_3-findings.json`, in the Working Dir.
  The step's step file names it and gives its verdict, but does not copy it.
- **save_step.py** — the shared script of `common/scripts`, which each skill runs: in Step 0 it gets the Run Number and writes the run record; for each step it writes the step file — the values the step gives, and the path and verdict of a findings file — and updates the run record.
- **TW twin** — a file's 繁體中文 version, which the `chinese` skill writes beside it.
- **pairing line** — the line of a TW twin, above its first heading, that links back to its English file; the `chinese` skill adds one under a frontmatter.
- **review page** — the HTML page Step 6 builds for the user who reviews the draft: the source file and the draft side by side, each in a column that scrolls on its own; the two **TW twins** side by side the same way; and the draft and its TW twin line by line.
  Above them it lists the STE check's result, the warnings left, the technical words and the statements kept in source wording, and then the **review notes**; its labels are in 繁體中文.
  Each item of the review notes that has no item under it opens with its **review status**; an item that has items under it is only their title, with no review status.
- **review notes** — the part of the review page that Step 6 writes itself: each place a reviewer should compare, and why.
- **line reference** — how the review notes give a line: `{{en-o:N}}` is line N of the source file, `{{en-d:N}}` of the draft, `{{tw-o:N}}` of the source file's TW twin and `{{tw-d:N}}` of the draft's TW twin; `N-M` is a range, and `N,M` a list.
  **make_review.py** turns each one into a link that opens its line.
- **make_review.py** — this skill's script: it builds the review page from the four files, the step files of the run and the review notes, and writes no page while a line reference names no line.
- **review status** — the mark a reviewer sets on an item of the review notes: `[ ]` pending, `[v]` approved, `[?]` to be explained or `[x]` rejected, each click moving it on to the next.
  `[?]` says that the reviewer does not follow how the item is handled.
  `[v]` says that the draft passes at that place as it stands, not that the source wording stays: an approval of the review replaces the whole source file with the draft, so no mark keeps the source wording.
  `[x]` says that the draft must change at that place, so a reviewer who agrees with a suggestion in an item, wants another wording, or wants the source wording back marks it `[x]`, not `[v]`, and says the change in the conversation.
  An item is known by its own text, so an item that changes between two builds of the review page is pending again.
- **review_server.js** — this skill's server, which runs on Node.js: it serves every review page under `checkpoints\asd-ste\` of the workspace it is started in, lists them with the source file of each run and how far each review is, and writes the review statuses that a page it serves sends into `step_6-status.json` in that page's Working Dir.
  It runs until the user stops it; a review page opened as a file shows the review statuses of its build, and saves none.

# CONFIGURATION

- **source file** — the `.md` path the prompt gives, or the one file of the name it gives, found in Step 0.
- **ste-rules.md** — `{skillGroups.common}\skills\asd-ste\references\ste-rules.md`.
- **ste-dictionary.json** — `{skillGroups.common}\skills\asd-ste\references\ste-dictionary.json`.
- **project-approved words** — `{skillGroups.common}\skills\asd-ste\references\ste-custom.md`, its Words table.
- **project rules** — `{skillGroups.common}\skills\asd-ste\references\ste-custom.md`, its Rules table.
- **us-spelling.json** — `{skillGroups.common}\references\us-spelling.json`.
- **ASD-STE100_ISSUE9.pdf** — `ASD-STE100_ISSUE9.pdf`, found as depends_on.py finds `[[ASD-STE100_ISSUE9.pdf]]`: under the draft's vault, then under each `skillGroups` root.
  In the SkillsGestalt workspace it is `external\ASD-STE100_ISSUE9.pdf`.
- **depends_on.py** — `{skillGroups.common}\scripts\depends_on.py`.
- **draft.py** — `{skillGroups.common}\skills\asd-ste\scripts\draft.py`.
- **save_step.py** — `{skillGroups.common}\scripts\save_step.py`.
- **make_review.py** — `{skillGroups.common}\skills\asd-ste\scripts\make_review.py`.
- **review_server.js** — `{skillGroups.common}\skills\asd-ste\scripts\review_server.js`, at `http://127.0.0.1:8790/`, where the run `{yymmdd}.{N}` has its review page at `http://127.0.0.1:8790/{yymmdd}.{N}/`.
- **check_parity.py** — the `chinese` skill's `{skillGroups.common}\skills\chinese\scripts\check_parity.py`, with the keep-English list `{skillGroups.common}\references\tw-keep-english.md`.
- **check_ste.py** — `{skillGroups.common}\skills\asd-ste\scripts\check_ste.py`.
- **md-style.md** — `{skillGroups.common}\rules\md-style.md`.
- **Node.js** — the `node` program, which runs review_server.js.
- **ripgrep** — the `rg` program, which finds the source file by its name; without it, the agent's file-search tool.

- **Working Dir** — the Checkpoint Dir, `checkpoints\asd-ste\{yymmdd}.{N}\`, one for each run, named by its Run Number.
  Its `step_0.yaml` names the source file of the run, so that the `replace` command and a later run find it: draft.py's `runs` lists the runs of a source file, newest first.
  It holds the step files, `step_0.yaml` to `step_7.yaml`, and the files Steps 1, 3 and 6 write: `step_1-inventory.txt`, `step_1-findings.json`, `step_3-check.txt`, `step_3-findings.json`, `step_6-notes.html`, `step_6-review.html` and `step_6-status.json`, and the values Steps 2, 3 and 4 give save_step.py: `step_2-<key>.json`, `step_3-fingerprint.json`, `step_3-custom_fingerprint.json` and `step_4-commit.json`.
  It also holds `recheck\`, the directory where draft.py's `recheck` checks a draft again, in the Working Dir of the newest run of the draft's source file, before it moves the two files of the check from there into that Working Dir.

- **Run record** — `database\skill-runs\asd-ste\{yymmdd}.{N}.yaml`.
- **draft** — the path draft.py gives, in the source file's own directory.
- **TW twin** — the source file's, beside it, and the draft's, beside the draft, at the paths draft.py gives.
- **Dependents** — the header quote of each **dependent** that still holds, in the file at the path that draft.py's `dependents` prints.

# MUST FOLLOW

- Run the workflow one step at a time, and show the number of each step.
- **Run only the steps of the command, in one go**: the `draft` command runs Steps 0 to 6, and the `replace` command runs Step 0 and Step 7.
  The `replace` command runs in the run of the `draft` command of the same source file: the newest one, or the one whose Run Number is on the fourth line of the prompt.
  Find that run with draft.py: `{python} {skillGroups.common}/skills/asd-ste/scripts/draft.py runs "<source file>"`, with a path, a file name or a name without `.md`, lists the runs whose `step_0.yaml` names a matching source file, newest first; when they name more than one source file, list them for the user to choose from.
  The `replace` command reads the paths that Step 0 of that run resolved, and the outputs of Steps 3 and 6, from the step files of that run, and it does not write `step_0.yaml` again.
  Its first save of `step_7.yaml` gives `--prompt` and `--model`, and so adds its prompt to the run record of that run.
- **This skill produces no MD report; it writes a run record.**
  The draft is its output, and the Working Dir records how each run made it and holds the review page Step 6 builds for the user.
  Its other writes are the commit Step 4 makes and the TW twin Step 5 has the `chinese` skill write, each only on the user's yes, and the replacement and the records Step 7 makes, only on the user's approval.
  `lint_skill.py` rule 13 warns when the README.md does not give a file that a step writes.
- **save_step.py** gets the Run Number, writes the step files and updates the run record, as [save_step.md]({skillGroups.common}/scripts/save_step.md) tells.
- **If a step stops the run after Step 0 writes the run record, that step first runs save_step.py, with `--stopped` and the cause.**
  For a skill without step files, save_step.py changes only the run record.
  The causes are: a refused source, a `NOT-ENGLISH` or `SOURCE-FIRST` verdict, a no to the overwrite, a check that cannot pass, a TW twin that is missing, a replacement that draft.py refuses.
- Obey [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) for the Working Dir of a run.
- **Save each step's step file, and update the run record, with save_step.py, never by hand.**
  A list copied into the YAML by hand loses entries without a word.
  Step 6, the last step of the `draft` command, and Step 7, the last step of the `replace` command, save with `--last`.
- **Each file in the Working Dir has one writer step only.**
  Step 1 writes `step_1-inventory.txt` and `step_1-findings.json`, Step 3 writes `step_3-check.txt` and `step_3-findings.json`, and Step 6 writes `step_6-notes.html` and, through make_review.py, `step_6-review.html`; review_server.js, which Step 6 starts, writes `step_6-status.json`; each step writes its own step file; no other step changes them.
  The one exception is `draft.py recheck`, which ste-custom.md says to run once a day: it checks a draft again as Step 3 does, and writes Step 3's files — `step_3-check.txt`, `step_3-findings.json` and `step_3.yaml` — in the newest run of the draft's source file, as Step 3 run again would, and updates the run record of that run.
- **The review statuses carry over from one run to the next of the same source file.**
  They are the user's review, which review_server.js writes after the run has ended; no other skill reads them, so they are not a handoff file.
  Step 6 of a run that has no `step_6-status.json` of its own builds the review page from the one in the Working Dir of the newest earlier run of the same source file that has one, and says which run; the first status the reviewer then sets saves them all into this run's own `step_6-status.json`.
- **The source file is read-only until the user approves the draft.**
  Never edit, reformat or "fix" it — not even when the rewrite exposes a real defect in it.
  Report the defect and leave it for the user.
  Only Step 7 writes it, and only by putting the approved draft in its place.
- **Refuse a source that is a TW twin, an STE file, or not English.**
  A twin's English file is the one to rewrite, an STE file is STE already, and STE is written in English.
  Step 0 turns away a TW twin and an STE file by what draft.py says; for the language, Step 1's `check_ste.py` decides, and its verdict is binding.
- **Never change a kept span.**
  A heading, an identifier, a path, a link target or a placeholder that changes stops matching what it names or what names it, and the STE check rejects it.
- **Keep every statement.**
  STE changes how a thing is said, never what is said.
  A rewrite that drops a condition reads better and is wrong, and no script finds it.
  A statement that cannot be said in STE without changing its claim keeps its technical word or its source wording, and Step 2 names it.
- **Never write the date or the fingerprint in the header quote by hand.**
  Rule 8 of `hooks.md` warns at a commit when `depends_on.py check` does not find each dependency of the header quote `UNCHANGED`.
- **Write the draft as UTF-8 without a BOM**, using the file-creation tool — or, to correct it, the file-editing tool.
  Never echo it through a shell string: a backtick or a `$` in the text would be rewritten without a word.
- **Commit only on the user's yes, and only the draft.**
  `lint_skill.py` rule 12 fails a commit step with no gate before it.
  Step 7 commits nothing: the replacement and the records span files that the user commits, in each workspace.
- **Before the skill ends, display the draft path, the review page's link on review_server.js — or its path, when no review_server.js runs — once Step 6 has built it, and the run record path** — after Step 7, the source file path in place of the draft's — the paths only, never their contents, rendered as clickable Markdown links and never as inline code or plain text.
  Show each file with the Markdown link that `{python} {skillGroups.common}/scripts/obsidian_link.py <path> --md` prints, and the review page with its `http://` link.
  Do this at the end of each command.

# Prompt Examples

## Prompt 1

```
/asd-ste
skill-groups/common/references/DFD.md
draft
```

## Prompt 2

```
/asd-ste
DFD.md
draft
```

## Prompt 3

```
/asd-ste
DFD
draft
```

## Prompt 4

```
把 skill-groups/common/references/DFD.md 用 ASD-STE100 的風格重寫成草稿，給我審核
```

## Prompt 5

```
/asd-ste
DFD
replace
```

## Prompt 6

```
/asd-ste
DFD
replace
261213.93
```

# Workflow

## Step 0 - Warmup

- Find `{python}`, the Python of the `.venv` at the workspace root: `.venv/bin/python` on macOS and Linux, `.venv\Scripts\python.exe` on Windows.
  Run every script of the steps below with it: each command runs in a new shell, which does not keep a `.venv` that another command activated.
  depends_on.py and save_step.py import `PyYAML`, which `{skillGroups.common}\requirements.txt` lists; `check_ste.py` and draft.py need only the Python standard library, but draft.py's `runs` and `recheck` read step files with `PyYAML` as well.
  If the workspace has no `.venv`, stop, and tell the user to make one as step 3 of [forge-setup.md]({skillGroups.common}/references/forge-setup.md) tells.

- Read [config.yaml](config.yaml), the configuration file at the root of the workspace, if it is there, and find this value:
  - **`skillGroups`**: the map from the name of a group to the root of its skills.
    The directory of this skill is `{skillGroups.common}\skills\asd-ste\`.
  - Without a `config.yaml`, or without `skillGroups` in it, take `{skillGroups.common}` to be the directory two levels above this skill's own — the one that holds `skills\` — and look for the source file in the workspace folders only.
  - Replace each `{skillGroups.common}` in this `SKILL.md` with the value that you found.
    Do this also in the commands and in each link target.

- Before you run the workflow, make sure that the scripts and files that follow are there.
  - `{skillGroups.common}\skills\asd-ste\scripts\check_ste.py`
  - `{skillGroups.common}\skills\asd-ste\scripts\draft.py`
  - `{skillGroups.common}\scripts\save_step.py`
  - `{skillGroups.common}\skills\asd-ste\scripts\make_review.py`
  - `{skillGroups.common}\skills\asd-ste\scripts\review_server.js`
  - `{skillGroups.common}\skills\asd-ste\references\ste-rules.md`
  - `{skillGroups.common}\skills\asd-ste\references\ste-dictionary.json` — when it is missing, stop, and say that `convert_spec.py` builds it again from ASD-STE100_ISSUE9.pdf (`{python} {skillGroups.common}/skills/asd-ste/scripts/convert_spec.py --pdf <ASD-STE100_ISSUE9.pdf> --json <ste-dictionary.json>`, with `pypdf` and `cryptography` installed).
    Do not build it in this run.
  - `{skillGroups.common}\skills\asd-ste\references\ste-custom.md`
  - `{skillGroups.common}\references\us-spelling.json`
  - `{skillGroups.common}\scripts\depends_on.py`

- The prompt agrees with one of the examples in **Prompt Examples**.
  Parse it, and find these items:
  - **source file** (required): a path to a `.md` file, workspace-relative or absolute, as in Prompt 1; a file name, as in Prompt 2; or a name without `.md`, as in Prompt 3, which stands for that name with `.md` added.
  - **command** (required): `draft` or `replace`, on the third line.
    A prompt in words that asks for a draft in STE, as Prompt 4, is a `draft` command.
  - **Run Number** (optional, for the `replace` command only): `{yymmdd}.{N}`, on the fourth line, as in Prompt 6.
  - When the prompt has no command, stop before anything is written, and say that the third line must be `draft` or `replace`.

- Resolve the source file:
  - A path that exists — absolute, or relative to a workspace folder — is the source file.
  - Otherwise, look for files of exactly that name under every workspace folder and every `skillGroups` root: `rg --files --hidden -g '<name>' -g '!.git' <folder>`.
    `--hidden` is needed because a skill group can be in a hidden directory, for example `.claude`, and `rg` still skips what `.gitignore` excludes.
    `rg` is ripgrep; without it, use the agent's file-search tool, with hidden directories included.
  - One match is the source file.
    With none, ask the user to type the path and wait for the answer.
    With several, list them and ask which one — never pick the first.

- For the `replace` command, find the run of the `draft` command, as **Run only the steps of the command** in MUST FOLLOW tells, and do not run draft.py `paths` or get a new Run Number.
  - Take the newest run in the list, or the run whose Run Number the prompt gives.
  - Stop, write nothing, and say that the `draft` command must run first, when the list has no run, when the prompt gives a Run Number that is not in the list, or when the `checkpoint_dir` that draft.py gives for the run has no `step_6.yaml`.
  - Read `source_file`, `source_twin`, `draft` and `draft_twin` from the `step_0.yaml` of that run.
  - Display the source file path, the draft path and the Run Number, and go on with Step 7.
    The bullets below are for the `draft` command only.

- Run draft.py on the source file, from the workspace root: `{python} {skillGroups.common}/skills/asd-ste/scripts/draft.py paths "<source file>"`.
  It prints, as JSON, the source file's TW twin, its draft and the draft's TW twin, whether each file exists, and whether the source file is a TW twin (`twin`) or an STE file (`ste`).
  It exits `2` when the source file cannot be read.

- Get the Run Number, as run-data-rules.md tells, and write the run record of the run, with save_step.py: `{python} {skillGroups.common}/scripts/save_step.py --skill asd-ste --new-run --prompt "<canonical skill invocation>" --model "<model>"`.
  It prints, as JSON, the Run Number, the Working Dir it made and the run record.
  A source file that cannot be found has no run yet: the run starts once the user names the file.

- Stop, and say which check failed, rather than rewrite the file, when the source file:
  - does not end in `.md` — this skill rewrites Markdown only;
  - is a TW twin — `twin` is true, and its English file is the one to rewrite;
  - is an STE file — `ste` is true: a draft, or a source file that a draft has replaced;
  - opens with a frontmatter that does not parse — the draft's frontmatter could not be checked against it.

  Before the skill stops, save `step_0.yaml`, as the last bullet of this step says, with `--stopped` and the check that failed.

- Say whether the draft already exists; whether to overwrite it is Step 2's to ask.

- Display the resolved source file path, the draft path and the Run Number.

- Save `step_0.yaml` with save_step.py: `source_file`, `source_twin`, `draft`, `draft_exists` and `draft_twin`, each as draft.py printed it.
  save_step.py updates the run record as well.
  - Example: `{python} {skillGroups.common}/scripts/save_step.py --skill asd-ste --run "{yymmdd}.{N}" --step 0 --set source_file="skill-groups/common/references/DFD.md" --set source_twin="skill-groups/common/references/DFD-tw.md" --set draft="<draft>" --json draft_exists=true --set draft_twin="<draft's TW twin>"`


## Step 1 - Inventory the Source

- Run the script `check_ste.py` with the `--src`, `--dict`, `--custom`, `--spelling`, `--report` and `--findings` arguments.
  - `--src`: the source file resolved in Step 0.
  - `--dict`: **ste-dictionary.json**.
  - `--custom`: the **project-approved words**.
  - `--spelling`: **us-spelling.json**.
  - `--report`: `step_1-inventory.txt` in the Working Dir.
  - `--findings`: `step_1-findings.json` in the Working Dir, this step's **findings file**.
  - Example: `{python} {skillGroups.common}/skills/asd-ste/scripts/check_ste.py --src "skill-groups/common/references/DFD.md" --dict "{skillGroups.common}/skills/asd-ste/references/ste-dictionary.json" --custom "{skillGroups.common}/skills/asd-ste/references/ste-custom.md" --spelling "{skillGroups.common}/references/us-spelling.json" --report "checkpoints/asd-ste/{yymmdd}.{N}/step_1-inventory.txt" --findings "checkpoints/asd-ste/{yymmdd}.{N}/step_1-findings.json"`

- The script prints its inventory to **stdout**, and writes it to the two files as well:
  1. The frontmatter's keys, or that there is none.
  2. Every heading line, in order, with its line number.
  3. The fenced blocks, with their lines.
  4. Every inline-code span, link target and placeholder, each once.
     A placeholder in a retired form is not a kept span: a `[WARN]` lists it, with the command that converts it.
  5. Each table's column count.
  6. The source file's own header quote, line by line.
  7. The STE findings, each marked `[TODO]`: the sentences over the limit, the lines that hold more than one sentence, the paragraphs over six sentences, the semicolons and the contractions, every unapproved word with its replacements, every word the dictionary does not list, the sentences that look passive, every double negative, every Latin abbreviation, every *make sure* with no *that* after it, and every British spelling with its American spelling.
     A project-approved word is not a finding: an `[INFO]` line names each one the prose uses.
     Neither is a term that an RSDC defines: in a file with the sections 2.1 Terminology and 2.2 Artifact Types, each bold term that opens a list item of the two is taken as a technical word, a leading *The* dropped, and an `[INFO]` line names them.
     A British spelling in a kept span is a `[TODO]` of its own, to change the source file first: the draft copies the span unchanged.
     The words of a heading are not findings: STE does not govern a heading, and the draft copies it unchanged.
  8. The CJK share of the prose, and a **verdict**: `rewritable`, `SOURCE-FIRST` when a kept span holds a British spelling, or `NOT-ENGLISH`.

- **If the script exits `2` with the verdict `NOT-ENGLISH`, stop the skill here.**
  Report the share it printed, say that STE is written in English, and do not write a draft.
  Save `step_1.yaml` first, as the last bullet of this step says, with `--stopped` and the share.

- **If the script exits `3` with the verdict `SOURCE-FIRST`, stop the skill here.**
  The draft copies each kept span unchanged, so the source file has to change first: report each British spelling in a kept span, with its American spelling and its line, and say that the run starts again once the source file has changed.
  Save `step_1.yaml` first, as the last bullet of this step says, with `--stopped` and the spellings.

- Exit `0` means `rewritable`, and the run continues.

- Display a short summary of the inventory: the heading, fence, link and table counts, how many sentences are over the limit, how many unapproved words, words outside the dictionary and British spellings the prose uses, and each British spelling in a kept span.

- Save `step_1.yaml` with save_step.py: with `--summary`, the findings file's name and its verdict — not its findings, which stay in the findings file; and `report_file`, the name of the inventory file.
  save_step.py updates the run record as well.
  - Example: `{python} {skillGroups.common}/scripts/save_step.py --skill asd-ste --run "{yymmdd}.{N}" --step 1 --summary "checkpoints/asd-ste/{yymmdd}.{N}/step_1-findings.json" --set report_file=step_1-inventory.txt`


## Step 2 - Rewrite in STE

- If the draft exists, say so, and ask the user whether to overwrite it with a full rewrite.
  A no ends the run with no draft written, and `step_2.yaml` saved, as the last bullet of this step says, with `--stopped`.

- Read **ste-rules.md** whole, the source file whole, and the Step 1 inventory — `step_1.yaml`, with `step_1-inventory.txt` and `step_1-findings.json` beside it.

- These rules apply to each instruction that follows:
  - **Copy every kept span byte for byte**, as the inventory lists them.
  - **Keep every statement.**
    No rule, condition, number, example or reason is dropped, merged away or added.
    A long sentence becomes several sentences or a vertical list, never a shorter claim.
  - **Write by ste-rules.md and the project rules**: approved words — those of ste-dictionary.json and the project-approved words — in their approved part of speech, meaning and form; a technical word only where rule 1.5 or 1.12 allows one; at most 20 words in an instruction and 25 in a description; the active voice; one topic in each sentence and in each paragraph; at most six sentences in a paragraph; no semicolon and no contraction.
  - **Settle every `[TODO]` the inventory printed**: replace each unapproved word with its replacement, or build the sentence again; replace each word outside the dictionary, or keep it as a technical word when it is one; write each British spelling in its American spelling, or keep a name that md-style.md lets keep it, as a technical word.
  - **Put one sentence on each line**, as [md-style.md]({skillGroups.common}/rules/md-style.md) requires.
  - **Keep one name for one thing.**
    A term the source file uses for one item is the same term in every sentence of the draft.
  - If a statement cannot be said in STE without changing what it claims, keep its technical word or its source wording rather than paraphrase the claim away, and name it in the display at the end of this step.

- Build the draft:
  1. **Frontmatter** — only where the source file has one: every key and every value unchanged, but the `description`, which is rewritten in STE in the same scalar style.
  2. **Title** — the source file's title line, unchanged, when its first line under the frontmatter is one.
  3. **Header quote** — as House Rule 5 of **ste-rules.md** gives: the dates and the fingerprints are depends_on.py's to write.
  4. **Header note** — a blank line, then the header note, as House Rule 5 of **ste-rules.md** gives.
  5. **Body** — the source file's headings and fenced blocks where they stand, and between them the prose rewritten, with the House Rules of **ste-rules.md** for tables, emphasis, quoted text and the source file's references to itself.

- Write the draft to the path draft.py gave in Step 0, as UTF-8 without a BOM, using the file-creation tool.

- Display the draft path, the number of technical words, and every statement kept in its source wording, with why.

- Save `step_2.yaml` with save_step.py: `overwrite`, whether a draft that existed was overwritten; `technical_words`, the list the header note gives; and `kept_wording`, each statement kept in its source wording, with its line in the draft, its text and why — the lists given with `--json`.
  Write each value that has text in it to `step_2-<key>.json` in the Working Dir, and give its path with `@`: Windows PowerShell 5.1 removes the double quotation marks in an argument.
  save_step.py updates the run record as well.
  - Example: `{python} {skillGroups.common}/scripts/save_step.py --skill asd-ste --run "{yymmdd}.{N}" --step 2 --json overwrite=true --json technical_words=@checkpoints/asd-ste/{yymmdd}.{N}/step_2-technical_words.json --json kept_wording='[]'`


## Step 3 - STE Check

- Run the script `check_ste.py` with the `--src`, `--ste`, `--dict`, `--custom`, `--spelling`, `--report` and `--findings` arguments.
  - `--src`: the source file resolved in Step 0.
  - `--ste`: the draft.
  - `--dict`: **ste-dictionary.json**.
  - `--custom`: the **project-approved words**.
  - `--spelling`: **us-spelling.json**.
  - `--report`: `step_3-check.txt` in the Working Dir.
  - `--findings`: `step_3-findings.json` in the Working Dir, this step's **findings file**.
  - Example: `{python} {skillGroups.common}/skills/asd-ste/scripts/check_ste.py --src "skill-groups/common/references/DFD.md" --ste "<draft>" --dict "{skillGroups.common}/skills/asd-ste/references/ste-dictionary.json" --custom "{skillGroups.common}/skills/asd-ste/references/ste-custom.md" --spelling "{skillGroups.common}/references/us-spelling.json" --report "checkpoints/asd-ste/{yymmdd}.{N}/step_3-check.txt" --findings "checkpoints/asd-ste/{yymmdd}.{N}/step_3-findings.json"`

- The script prints one line per check to **stdout**, writes it to the two files as well, and exits `1` if any of them fails:
  1. The draft is UTF-8 without a BOM.
  2. The frontmatter has the same keys, and every value but the `description` is unchanged — or neither file has one.
  3. The heading lines are identical, in order.
  4. The fenced blocks are identical byte for byte, in order.
  5. Every inline-code span, placeholder and link target of the source file is still there.
     A link target the source file does not have, other than the header note's and the header quote's, is a `[WARN]`.
     Neither file holds a placeholder in a retired form.
  6. The tables have the same column counts.
  7. The header quote keeps the source file's own lines and declares `[[ASD-STE100_ISSUE9.pdf]]`.
     A recorded fingerprint other than the one ste-dictionary.json was built from is a `[WARN]`.
     It declares `[[ste-custom]]` as well, also when the prose uses no project-approved word, because the draft follows the **project rules**.
  8. The header note links to the source file.
     A header note without a `Technical words:` line is a `[WARN]`.
  9. Every sentence is within its limit, each line holds one sentence, each paragraph holds at most six, and the prose has no semicolon and no contraction.
  10. No kept span holds a British spelling of us-spelling.json that the header note does not list as a technical word.
      The draft copies a kept span from the source file, so the source file has to change first.

- It also prints a `[WARN]` line for each unapproved word, with its replacements; for each word ste-dictionary.json does not list; for each British spelling in the prose, with its American spelling; for each sentence that looks passive; for each double negative, which a **project rule** forbids; for each Latin abbreviation (GR-6), with the English words to write; for each *make sure* with no *that* after it (GR-1); and for each technical word listed but never used.
  It prints a `[WARN]` line for the technical words that the dictionary does not approve as a noun or an adjective, with their replacements.
  An `[INFO]` line names the technical words that the dictionary does not approve only as a verb: the draft uses them only as nouns (STE rule 1.7).
  A word the header note lists as a technical word is not reported, and neither are its plural and its verb forms; a technical word used only in a heading counts as used.
  A project-approved word is not reported either: an `[INFO]` line names each one the prose uses.
  Nor is a term that an RSDC defines in 2.1 Terminology or 2.2 Artifact Types, as Step 1 tells: an `[INFO]` line names them, and none of them is a technical word listed but never used.

- If the script exits `1`, correct the draft for each `[FAIL]`, and run this step's command again until it exits `0`.
  **Fix the draft, never the source file.**

- Read each `[WARN]`, correct the draft where it is right, and run the command again:
  - an unapproved word is replaced with its replacement, or the sentence is built again;
  - a word outside the dictionary stays only when it is a technical word, and is then added to the `Technical words:` line;
  - a technical word that the dictionary does not approve stays only when it fits a category of technical nouns (STE rule 1.5); otherwise it becomes its replacement, or, when the project uses it often, the user adds it to ste-custom.md;
  - a British spelling becomes its American spelling, or, when it is a name that md-style.md lets keep it, goes on the `Technical words:` line;
  - a Latin abbreviation becomes the English words the warning gives, and *make sure* takes *that*;
  - a double negative is written as the positive statement, unless the two negatives do not give a positive meaning;
  - a passive sentence is made active, unless nobody knows who or what does the action.

- If a `[FAIL]` is the source file's own defect — an unclosed fence, a table row with the wrong column count, a placeholder in a retired form, a British spelling in a kept span — say so plainly, leave the source file alone, and report it as something for the user to fix.
  The check cannot pass, so save `step_3.yaml`, as the last bullet of this step says, with `--stopped` and the defect.

- Once the script exits `0`, record ASD-STE100_ISSUE9.pdf in the header quote:
  - Run `{python} {skillGroups.common}/scripts/depends_on.py record "<draft>" --target "[[ASD-STE100_ISSUE9.pdf]]"`, with `--config config.yaml` when the workspace has one.
  - Run the same command again with `--target "[[ste-custom]]"`.
  - `--target` leaves the source file's own dependency lines as the source file recorded them: the draft vouches only for the specification, and the project-approved words and rules, it was just checked against.
  - If it exits `2` because no file named `ASD-STE100_ISSUE9.pdf` is found under the draft's vault or a `skillGroups` root, say so, and leave the line without a record.

- Display the check result: each check's pass or fail, and every warning left, with why it stays.

- Save `step_3.yaml` with save_step.py: with `--summary`, the name and the verdict of the findings file of the last check; `report_file`, the name of the check report; `check_runs`, how many times the check ran; `warnings_left`, each warning left with why it stays; and `fingerprint`, the date and the fingerprint depends_on.py recorded, or `fingerprint_not_recorded` with why; and `custom_fingerprint`, the same for ste-custom.md.
  Write each value that has text in it to `step_3-<key>.json` in the Working Dir, such as `{"date": "2026-10-11", "fingerprint": "d1f4ea9e7cd6"}` for `fingerprint`, and give its path with `@`.
  save_step.py updates the run record as well.
  `draft.py recheck` saves this step the same way, in the newest run of the draft's source file.
  - Example: `{python} {skillGroups.common}/scripts/save_step.py --skill asd-ste --run "{yymmdd}.{N}" --step 3 --summary "checkpoints/asd-ste/{yymmdd}.{N}/step_3-findings.json" --set report_file=step_3-check.txt --json check_runs=2 --json warnings_left='[]' --json fingerprint=@checkpoints/asd-ste/{yymmdd}.{N}/step_3-fingerprint.json --json custom_fingerprint=@checkpoints/asd-ste/{yymmdd}.{N}/step_3-custom_fingerprint.json`


## Step 4 - Offer to Commit

- Offer a commit only when there is something to commit and the draft is sound.
  Skip the step, saying why, when:
  - the draft is not in a git repository;
  - git shows no change to it;
  - it fails the STE check — the `verdict` in `step_3.yaml`.

- Ask the user whether to commit the draft, showing its branch, the commit subject, and anything else already staged, which the commit leaves out.
  - The subject follows the repository's recent subjects, read with `git log -5 --format=%s`: where they name the document changed, it names the draft's file name.

- On a yes:
  - `git add` the draft when it is new to git, then commit it alone with `git commit -m "<subject>" -- <draft>`, so that whatever else is staged stays staged and out of the commit.
  - Never `git commit -a`, never push, amend, create or switch a branch, and never skip the repository's hooks.
    A hook that rejects the commit is reported with its output, and the step stops there.

- On a no, commit nothing.

- Display the commit's hash and subject, or that nothing was committed.

- Save `step_4.yaml` with save_step.py: `skipped` with why, when the step was skipped; otherwise `answer`, yes or no, and `commit`, the commit's hash and subject, when there is one.
  Write `commit` to `step_4-commit.json` in the Working Dir, such as `{"hash": "5c98468", "subject": "<subject>"}`, and give its path with `@`.
  save_step.py updates the run record as well.
  - Example: `{python} {skillGroups.common}/scripts/save_step.py --skill asd-ste --run "{yymmdd}.{N}" --step 4 --set answer=yes --json commit=@checkpoints/asd-ste/{yymmdd}.{N}/step_4-commit.json`


## Step 5 - Offer the TW Twin

- Skip the step, saying why, when the draft fails the STE check — the `verdict` in `step_3.yaml`.

- Ask the user whether the `chinese` skill should write the draft's TW twin, at the path draft.py gave in Step 0.

- On a yes, run the `chinese` skill against the draft, handing it the draft's path — e.g. `/chinese <draft>`.
  It translates the draft, keeps its header quote and every kept-English span, ends with its own check_parity.py, and offers its own commit of the twin.
  - Do not translate the file here, and do not edit the draft while the `chinese` skill runs — it treats its source as read-only.

- On a no, say that no twin was written.

- Save `step_5.yaml` with save_step.py: `skipped` with why, when the step was skipped; otherwise `answer`, yes or no, and `twin_file`, the TW twin's path, when one was written.
  save_step.py updates the run record as well.
  - Example: `{python} {skillGroups.common}/scripts/save_step.py --skill asd-ste --run "{yymmdd}.{N}" --step 5 --set answer=no`


## Step 6 - Build the Review Page

- Skip the step, saying why, when the draft fails the STE check — the `verdict` in `step_3.yaml`.

- Compare the `custom_fingerprint` in `step_3.yaml` with the fingerprint that ste-custom.md has now: `{python} {skillGroups.common}/scripts/depends_on.py hash "{skillGroups.common}/skills/asd-ste/references/ste-custom.md"`.
  When they differ, or `step_3.yaml` has none, the **project-approved words** or the **project rules** changed after the last STE check: run Step 3 again first, then go on with this step.

- Find the two **TW twins** that CONFIGURATION names.
  When one is missing, stop, and say which one and what writes it: Step 5 writes the draft's, and the `chinese` skill writes the source file's.
  Save `step_6.yaml` first, as the last bullet of this step says, with `--stopped` and the TW twin that is missing.

- Read the source file, the draft and the two TW twins whole, and `step_2.yaml` and `step_3.yaml`.
  `step_2.yaml` is missing when Step 2 did not run in this run; the review page then lists no statement kept in source wording, and says why.

- Find the review statuses the review page starts with.
  This run's `step_6-status.json` is the one, when it exists.
  Otherwise, take the `status_file` of the newest earlier run that has one, as `{python} {skillGroups.common}/skills/asd-ste/scripts/draft.py runs "<source file>"` lists it, and say which run it comes from.
  When no run has one, give this run's path: it is missing until the reviewer sets the first status.

- Write the **review notes** to `step_6-notes.html` in the Working Dir, in 繁體中文, using the file-creation tool:
  - An HTML fragment of two parts, each an `<h3>` heading followed by an `<ol>` list: what to look at in the draft, then what to look at in its TW twin.
  - Each item names one place to compare and why a reviewer should look at it.
    Such a place is a sentence whose claim may have moved in the rewrite, set beside the source sentence; one thing with two names, or two things with one name; a term that the draft's TW twin renders other than the source file's TW twin does; a list or a paragraph whose shape changed; or the header quote and the header note.
  - Write each item as a short title only, with a list under it of one sentence in each sub-item: make_review.py gives each sub-item a status box, and the title none.
    Where one sentence sets more than one pair of source and draft lines side by side, give each pair a sub-item of its own; a sentence that says why a reviewer should look is a sub-item too, and an item of one sentence still has its title and one sub-item.
    Follow each English quotation of the source file or the draft, also a quotation of one word, with its 繁體中文 in parentheses: the wording that the source file's TW twin, or the draft's TW twin, gives it.
  - Give every line as a **line reference**, never as a bare number, so that make_review.py can link it; `{{` and `}}` mean nothing else in the review notes.
  - Do not list again what make_review.py lists by itself — the STE check's result, the warnings left, the technical words and the statements kept in source wording — but name one of them where it raises a question for the reviewer.

- Run make_review.py with the `--src`, `--ste`, `--src-tw`, `--ste-tw`, `--checkpoint`, `--notes`, `--out` and `--status` arguments.
  - `--src` and `--ste`: the source file and the draft.
  - `--src-tw` and `--ste-tw`: their TW twins.
  - `--checkpoint`: the Working Dir of this run, whose `step_2.yaml` and `step_3.yaml` make_review.py reads.
  - `--notes`: `step_6-notes.html` in the Working Dir, the review notes.
  - `--out`: `step_6-review.html` in the Working Dir, the **review page**.
  - `--status`: the review statuses the review page starts with, found above.
  - Example: `{python} {skillGroups.common}/skills/asd-ste/scripts/make_review.py --src "skill-groups/common/references/DFD.md" --ste "<draft>" --src-tw "skill-groups/common/references/DFD-tw.md" --ste-tw "<draft's TW twin>" --checkpoint "checkpoints/asd-ste/{yymmdd}.{N}" --notes "checkpoints/asd-ste/{yymmdd}.{N}/step_6-notes.html" --out "checkpoints/asd-ste/{yymmdd}.{N}/step_6-review.html" --status "checkpoints/asd-ste/{yymmdd}.{N}/step_6-status.json"`

- make_review.py prints to **stdout** the review page path, the section and line counts, how many line references the review notes hold, and how many items each review status has, and exits `0` once it has written the page.
  It exits `1`, and writes no page, when a line reference names no line of its file, with a `[FAIL]` line for each one: correct the review notes, never the four files, and run the command again until it exits `0`.
  It exits `2` when a file cannot be read, or when the Working Dir has no `step_3.yaml`.
  When it prints a `[WARN]`: when the review notes are empty, or hold an `<li>` the parser does not see, so that no item has a status box, correct the review notes, and run the command again; when the file of the review statuses cannot be read, so that every item starts pending, say which file, and leave the review notes as they are.

- Make sure that **review_server.js** runs.
  It serves `checkpoints/asd-ste` under the root of the workspace it is started in: the nearest directory, from the current directory up, whose `config.yaml` has `skillGroups`.
  It never finds the root from its own location, because a workspace can read this skill in place from a different workspace.
  **review_server.js** serves one workspace: when a different workspace started it, it can hold port 8790, and the probe prints the review root it serves.
  It needs Node.js: when `node --version` fails, say so, and give the review page's path in place of its link.
  - Ask whether one answers: `node {skillGroups.common}/skills/asd-ste/scripts/review_server.js --probe`.
  - Exit `0`: review_server.js answers; check that the root it prints is the `checkpoints/asd-ste` of this workspace, and otherwise say so, and give the review page's path in place of its link.
  - Exit `1`: nothing answers, so start one in the background, where it keeps serving after the run ends, then ask again.
    On macOS and Linux, run `nohup node {skillGroups.common}/skills/asd-ste/scripts/review_server.js > /dev/null 2>&1 &`; in PowerShell, run `Start-Process node -ArgumentList '{skillGroups.common}/skills/asd-ste/scripts/review_server.js' -WindowStyle Hidden`.
  - Exit `2`: another program holds port 8790; say so, and give the review page's path in place of its link.

- Display the review page's link, `http://127.0.0.1:8790/{yymmdd}.{N}/`, as a clickable Markdown link — or its path, when no review_server.js runs — and the number of items in the review notes.
  When the agent has a browser panel, open the link there as well.

- Save `step_6.yaml` with save_step.py: `notes_file` and `review_file`, the names of the two files; `notes`, the number of items in the review notes; `line_references`, the number make_review.py printed; `status_from`, the path of the review statuses the page started with, when it is another run's; and `review_url`, the review page's link, or `review_server` with why no review_server.js runs.
  Give `--last`, because this is the last step of the `draft` command: save_step.py updates the run record, and writes `result: completed`.
  - Example: `{python} {skillGroups.common}/scripts/save_step.py --skill asd-ste --run "{yymmdd}.{N}" --step 6 --last --set notes_file=step_6-notes.html --set review_file=step_6-review.html --json notes=12 --json line_references=42 --set review_url=http://127.0.0.1:8790/{yymmdd}.{N}/`

- Close with the draft path, the TW twin paths that exist, the review page's link — or its path — when the step built one, and the run record path, as clickable Markdown links.
  When the step built the review page, also show, in a fenced block, the prompt of the `replace` command that the user gives after the review: `/asd-ste`, the source file path, `replace`, and the Run Number.


## Step 7 - Replace the Source

- Skip the step, saying why, when the draft fails the STE check — the `verdict` in `step_3.yaml` — or when no review page was built — no `review_file` in `step_6.yaml`.

- Compare the two fingerprints as Step 6 does: when they differ, run Steps 3 and 6 again first, and then ask.

- Ask the user whether the draft has passed their review, naming the draft, its TW twin and the review page.
  - Only a clear pass replaces the source file.
  - A change the user asks for is made to the draft, or to its TW twin through the `chinese` skill; Steps 3 and 6 then run again, and this step asks again.
  - Any other answer leaves every file as it is.
  - Explain in the conversation each item whose **review status** is `[?]`, as `step_6-status.json` in the Working Dir gives them, and leave the **review notes** as they are.

- On a pass, run draft.py from the workspace root: `{python} {skillGroups.common}/skills/asd-ste/scripts/draft.py replace "<source file>"`.
  It writes the draft over the source file, and the draft's TW twin over the source file's TW twin, with the header note written again as House Rule 5 of **ste-rules.md** gives, and the TW twin's pairing line pointed back at the source file; the header quote stays as it is.
  It then deletes the draft and its TW twin, and prints what it did.
  It exits `1`, and writes nothing, when the draft's TW twin is missing while the source file has one, when a header note is not in the form House Rule 5 gives, or when the draft's TW twin has a frontmatter but no pairing line that links to the draft: say which, save `step_7.yaml`, as the last bullet of this step says, with `--stopped` and the refusal, and stop.

- Find the dependents: run `{python} {skillGroups.common}/skills/asd-ste/scripts/draft.py dependents "<source file>" --root .`, with one more `--root` for each `skillGroups` root of this workspace.
  Do not add the folder of a different workspace: a workspace that uses this one's skill group records its own dependents.
  - When the source file is in `{skillGroups.common}`, tell the user to add an entry to the `CHANGES.md` of `{skillGroups.common}` in the commit: the entry tells each Forge to read the change and record the source file again in its own dependents, as its follow-gestalt chore does.

- For each dependent, read what changed in the source file — `git diff` of it — and every place where the dependent cites it.
  - When the dependent still holds, record the source file again: `{python} {skillGroups.common}/scripts/depends_on.py record "<dependent>" --target "<link>"`, with `--config config.yaml` when the dependent's workspace has one.
  - When it no longer holds, do not record it: name it, and what in it the change breaks, for the user to correct.

- Check the result, and run each check again after a correction until it passes:
  - `check_ste.py` with `--ste` set to the source file, and `--dict`, `--custom` and `--spelling` as in Step 3: no `[FAIL]`.
  - **check_parity.py** on the source file and its TW twin: no failure.
  - `depends_on.py check` on each dependent recorded again: the source file is `UNCHANGED`.

- Display the source file and its TW twin as replaced, the files deleted, each dependent with whether it was recorded again or why not, and each check's result.
  Say that nothing was committed: the user commits the changes in each workspace.

- Save `step_7.yaml` with save_step.py, and `--last`, because this is the last step of the `replace` command: `skipped` with why, when the step was skipped; otherwise `answer`, what the user answered; and, after a replacement, `replaced`, the lines draft.py printed; `dependents`, each one with its link and whether it was recorded again; and `checks`, each check with its result.
  save_step.py updates the run record, and writes `result: completed`.
  The first save of the step gives `--prompt` and `--model`: the canonical skill invocation of the `replace` command and the model.
  - Example: `{python} {skillGroups.common}/scripts/save_step.py --skill asd-ste --run "{yymmdd}.{N}" --step 7 --last --prompt "<canonical skill invocation>" --model "<model>" --set answer=pass --json replaced='[]' --json dependents='[]' --json checks='[]'`

- Close with the source file path, its TW twin's path, and the run record path, as clickable Markdown links.
