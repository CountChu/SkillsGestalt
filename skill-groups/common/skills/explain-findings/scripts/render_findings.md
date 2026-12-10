# render_findings.py

Step 2 of explain-findings runs this script, and Step 1 writes findings.yaml in the shape that this file gives.
The script reads findings.yaml, reads each excerpt from its file or from its git revision, and writes findings.html and highlights.yaml.

## Command

```
{python} render_findings.py --findings <findings.yaml> --out-dir <Working Dir> [--root <workspace root>]
```

- `--findings`: the path of findings.yaml.
- `--out-dir`: the directory where the script writes findings.html and highlights.yaml.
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

- Each finding needs `n`, `kind`, `title`, `state`, `plain`, `where` and `fix`; `excerpts` can be empty.
- Each excerpt needs a `label`, and one of the two forms that follow:
  - `file` and `lines`: the lines `[first, last]` of a file of the workspace.
    With `rev`, the script reads the file at that git revision, with `git show <rev>:<file>`.
  - `text`: lines that are in no file and no revision.
    The page shows them with no line numbers.
- `lang` is `md`, `py`, `yaml`, `mermaid` or `text`, and `text` by default.
  The page shows `md` lines formatted: bold, inline code, links, bullets, numbers and indents.
  It shows the other languages as code, with colors for `py`, `yaml` and `mermaid`.
- `highlight` gives the lines of the problem: line numbers of the file, or, for a `text`, the number of a line of the text from 1.
- The texts `title`, `intro`, `plain`, `state`, `where`, `fix` and `label` can hold inline Markdown: `**bold**`, `` `code` ``, `[text](link)` and `[[note]]` or `[[note|text]]`.
  The page shows a link as its text, and does not open it.
- Each `kind` gets a color, in the order in which it first comes in `findings`: the first is red, the second yellow and the third gray.

## Output

- **findings.html**: a summary table of the findings, and then a card for each finding: its title, kind, state, plain explanation, excerpts, where, and fix.
  Above each excerpt are its label, on the left, and the name of its `lang`, on the right.
  Each excerpt has a dark background, in the colors of GitHub Dark.
  Each line of an excerpt has its line number, and a highlighted line has a dark yellow background, with a yellow line on its left.
- **highlights.yaml**: a list with one item for each highlighted line: `finding`, `excerpt` (its number in the finding, from 1), `label`, `file`, `rev`, `line` and `text`.
- The script prints the two paths, and each highlighted line with its place and its text.

## Exit Status

- `0`: the script wrote the two files.
- `2`: no root of the workspace is found, findings.yaml is not there, is not YAML, or has a wrong shape, or an excerpt names a file, a revision, a range or a highlighted line that is not there.
  The script prints each error, and writes nothing.
