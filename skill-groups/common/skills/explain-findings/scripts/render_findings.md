# render_findings.py

Step 2 of explain-findings runs this script, Step 4 runs it with `--answers`, Step 0 of the `answers` command runs it with `--runs`, and Step 1 writes findings.yaml in the shape that this file gives.
The script reads findings.yaml, reads each excerpt from its file or from its git revision, and writes findings.html and highlights.yaml.
A finding with `options` is a question: the page shows its options, and review_server.js writes the answers that the user picks into answers.json.
With `--answers`, the script writes nothing, and prints the answer of each question from answers.json.
With `--runs`, the script writes nothing, and prints the runs of explain-findings.

## Command

```
{python} render_findings.py --findings <findings.yaml> --out-dir <Working Dir> [--root <workspace root>]
{python} render_findings.py --findings <findings.yaml> --out-dir <Working Dir> [--root <workspace root>] --answers
{python} render_findings.py --runs [--root <workspace root>]
```

- `--findings`: the path of findings.yaml.
- `--out-dir`: the directory where the script writes findings.html and highlights.yaml, and where review_server.js writes answers.json.
- `--answers`: write nothing, and print the answers of answers.json in `--out-dir`.
- `--runs`: write nothing, and print the runs of explain-findings; `--findings` and `--out-dir` are not used.
- `--root`: the root of the workspace: a directory whose `config.yaml` has `skillGroups`.
  Without it, the script uses the nearest such directory, from the current directory up, as save_step.py does.
  A relative `--findings`, `--out-dir` and `file` of an excerpt are given from the root.

## findings.yaml

```yaml
title: Task 216: 6 findings of check-skill, with their source lines
intro: From check-skill runs 261203.4 to 261203.6.   # optional: one line under the title
lang: zh-Hant                                         # optional: the language of the page, en by default
labels:                                               # optional: the words of the page, in the language of the page
  kind: 種類
  finding: 事情
  state: 現況
  where: 在哪裡
  fix: 建議修法
findings:
- n: "1"
  kind: false positive
  title: A description is counted as a save
  state: still there on 2026-12-04
  plain: The scan counts each line that names save_step.py as a save, ...
  excerpts:
  - label: "check-skill/SKILL.md:250, a description of the scan"
    lang: md
    file: skill-groups/common/skills/check-skill/SKILL.md
    lines: [248, 250]
    highlight: [250]
  - label: "The same file before commit f7949b45"
    lang: md
    file: skill-groups/common/skills/check-skill/SKILL.md
    rev: f7949b45^
    lines: [75, 75]
    highlight: [75]
  - label: "What the scan wrote, from a run whose files were deleted"
    lang: yaml
    text: |
      - line: 250
        stopped: true      # ← the description
    highlight: [2]
  where: "`step_saves` of scan_skill.py"
  fix: Count only a line that runs save_step.py.
```

- Each finding needs `n`, `kind`, `title`, `state` and `plain`; `excerpts`, `where`, `fix`, `options` and `explain` are optional.
- `explain`: a longer explanation in plain words, which the page keeps folded under a button 白話解釋 (in English, Explain in plain words).
  A finding with `options` needs it.
  It can hold `####` and `###` headings, tables, fenced code blocks, bullets, numbers and indents, each line with inline Markdown.
- `n` is unique in the file.
- `options`: two or more, the recommended option first, each with a `label` and an optional `description`:

  ```yaml
    options:
    - label: Count only a line that runs save_step.py
      description: The scan stops the false positive; a description is never counted.
    - label: Do not change the scan
  ```

  The page gives each option a letter, `A` for the first.
  A finding with options needs an `n` of letters, digits and `. _ + -` only, because answers.json uses it as a key.
- Each excerpt needs a `label`, and one of the two forms that follow:
  - `file` and `lines`: the lines `[first, last]` of a file of the workspace.
    With `rev`, the script reads the file at that git revision, with `git show <rev>:<file>`.
  - `text`: lines that are in no file and no revision.
    The page shows them with no line numbers.
- `lang` is `md`, `py`, `yaml`, `mermaid` or `text`, and `text` by default.
  The page shows `md` lines formatted: bold, inline code, links, bullets, numbers and indents.
  It shows the other languages as code, with colors for `py`, `yaml` and `mermaid`.
- `highlight` gives the lines of the problem: line numbers of the file, or, for a `text`, the number of a line of the text from 1.
- The texts `title`, `intro`, `plain`, `state`, `where`, `fix`, `label` and the `label` and `description` of an option can hold inline Markdown: `**bold**`, `` `code` ``, `[text](link)` and `[[note]]` or `[[note|text]]`.
  The page shows a link as its text, and does not open it.
- Each `kind` gets a color, in the order in which it first comes in `findings`: the first is red, the second yellow and the third gray.

## Output

- **findings.html**: a summary table of the findings, and then a card for each finding: its title, kind, state, plain explanation, the button of its `explain`, excerpts, where, and fix.
  Above each excerpt are its label, on the left, and the name of its `lang`, on the right; under them, an excerpt of a file as it is now has a file:line link.
  Served by review_server.js, the link opens the file on the server at that line; opened as a file, it opens the file itself.
  Each excerpt has a dark background, in the colors of GitHub Dark.
  Each line of an excerpt has its line number, and a highlighted line has a dark yellow background, with a yellow line on its left.
- When a finding has options, findings.html also has:
  - A line under the title that says if the page can save.
  - Two more columns in the summary table, the recommended option and the option that is picked now, and under it a button that picks each recommended option and a button that saves the current choices.
  - In the card of the finding, its options, the recommended option picked, and a box for a comment.
    The card holds `data-id` and `data-choices`, which review_server.js reads to refuse an answer that the page does not hold.
  - At the end, the save button again.
  - Served by review_server.js, the page loads answers.json, picks the saved answers, and saves each change and each press of the save button.
    Until the first save, the line under the title says that nothing is saved yet: the options picked when the page opens are only the recommended ones.
    Opened as a file, the page hides the save buttons, cannot save, and tells the user to give the choices in the chat.
  - `labels` can change the words of these parts as well: `explain`, `save_now`, `not_saved`, `recommended`, `picked`, `rec_mark`, `all_rec` and `comment`.
    Without them, a `lang` that starts with `zh` gives Chinese words, and each other `lang` English words.
- **highlights.yaml**: a list with one item for each highlighted line: `finding`, `excerpt` (its number in the finding, from 1), `label`, `file`, `rev`, `line` and `text`.
- The script prints the two paths, and each highlighted line with its place and its text.
- With `--runs`, the script prints a JSON list, with one item for each directory `{yymmdd}.{N}` in `checkpoints/explain-findings` under the root, the newest first.
  Each item has `run`, `checkpoint_dir` (from the root, with `/`), `findings` (findings.yaml is there), `questions` (the number of findings with options, or `null` when findings.yaml is not there or cannot be read), `answers_json` and `step_4` (the file is there).

## answers.json

```json
{"version": 1, "updated": "2026-12-10 15:04:05", "answers": {"1": {"c": "A", "comment": ""}}}
```

- The key is the `n` of a finding with options, and `c` is the letter of the option that the user picked.
- Only review_server.js writes it, in the Working Dir of the page.

## Exit Status

- With `--runs`:
  - `0`: the script printed the list, which can be empty.
  - `2`: no root of the workspace is found.
- Without `--answers` and `--runs`:
  - `0`: the script wrote the two files.
  - `2`: no root of the workspace is found, findings.yaml is not there, is not YAML, or has a wrong shape, or an excerpt names a file, a revision, a range or a highlighted line that is not there.
    The script prints each error, and writes nothing.
- With `--answers`:
  - `0`: each finding with options has an answer; the script prints one line for each, as the text of the page gives it.
  - `1`: some have no answer; the script prints the answers and a `[MISSING]` line for each other finding with options.
  - `2`: no finding has options, answers.json is not there or cannot be read, or findings.yaml cannot be read.
