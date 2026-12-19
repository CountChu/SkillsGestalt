# Skill Lint Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-28`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: agent, body, comment, commit, description, docstring, gate, history, LLM, mapping, package, parser, rule doc, rule script, scratchpad, test script, tree, twin, step saver.

These rules tell how `lint_skill.py` examines the files of a skill.
`lint_skill.py` is the rule script of these rules, and this file is its rule doc.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_lint_skill.py`: it examines the script against the examples of this file.

`scan_skill.py` collects the facts of a skill, and the agent of the check-skill skill reads them.
`lint_skill.py` uses the functions of `scan_skill.py`, and gives a result only for a rule that a program can examine.
It writes no file, and it does not need a Run Number:

```
python lint_skill.py imp-app check-md-deps
python lint_skill.py --all
```

`--all` examines each skill of each skill group of `skillGroups` in `config.yaml`, but not the skill group `external`.
The skills of `external` come from outside the agency, and they do not obey these rules.
When you give the name of such a skill, the script examines it.

Each rule gives a number, the rule, its cause, its exceptions, its result and examples.
For each skill, each rule gives one line `[PASS]`, or one message for each problem.
The last line gives the verdict.
A WARN does not change the exit status, and a FAIL makes it 1.

## 1. The Skill Is in a Skill Group

- **Rule**: Each name that you give is the name of a skill, or the path of the directory of a skill.
  The skill is in a skill group of `skillGroups`.
- **Cause**: The script reads the `SKILL.md` of the skill.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `python lint_skill.py imp-app`.
- **Incorrect**: `python lint_skill.py imp-hom`.
- **The message**: `[FAIL] rule 1: imp-hom - no skill group of skillGroups has this skill: give the name of a skill, or the path of its directory`.

## 2. CONFIGURATION Declares One Working Dir or None

- **Rule**: The CONFIGURATION of `SKILL.md` declares one Working Dir or none: a Temp Dir or a Checkpoint Dir.
- **Cause**: `run-data-rules.md` tells a skill to keep the data of a run in one directory.
  A skill that has no data of a run has no Working Dir.
- **Exceptions**: None.
- **Result**: FAIL for each Working Dir after the first one.
- **Correct**: `- **Working Dir** — the Checkpoint Dir, ...`.
- **Incorrect**: CONFIGURATION declares a Temp Dir and a Checkpoint Dir.
- **The message**: `[FAIL] rule 2: skill-groups/common/skills/demo/SKILL.md:40 - CONFIGURATION declares 2 Working Dirs: keep one, and name the other directory a different term`.

## 3. A Script Does Not Use the System Temporary Directory

- **Rule**: A script of the skill does not use `gettempdir`, `os.tmpdir()` or `/tmp`.
  It does not use `mkdtemp`, `mkstemp`, `TemporaryDirectory` or `NamedTemporaryFile` without `dir=`.
- **Cause**: `run-data-rules.md` tells a script to write into the Working Dir of the run, or into `temp/` of the workspace.
  The user cannot find a file in the system temporary directory, and the file can stay there.
- **Exceptions**:
  - A test script, `test_*.py` or `test_*.js`, can use the system temporary directory.
  - A function can make an isolated directory outside the workspace, if it removes the directory in its `finally` block.
    For example, a function runs a script there when the script must not find the workspace.
  - The script does not examine a line in a comment or in a docstring.
- **Result**: FAIL.
- **Correct**: `tempfile.mkdtemp(prefix='check-', dir=root / 'temp')`.
- **Incorrect**: `tempfile.mkdtemp(prefix='check-')`.
- **The message**: `[FAIL] rule 3: skill-groups/common/skills/demo/scripts/run.py:12 - a directory in the system temporary directory: write into the Working Dir of the run, or into temp/<script>-<name>/ of the workspace`.

## 4. A Script Does Not Find the Workspace Root from Its Own File

- **Rule**: A script does not go up from `__file__` or `__dirname` to find the `config.yaml` of the workspace.
- **Cause**: A workspace can read a skill group from a different workspace.
  Then the `config.yaml` above the script is the file of the different workspace.
  The script goes up from the current directory to the `config.yaml` that has `skillGroups`.
- **Exceptions**: A script can use `__file__` to find a file of its own skill or of its skill group.
  The script does not examine a test script, because it contains examples.
- **Result**: FAIL.
- **Correct**: `for d in [Path.cwd(), *Path.cwd().parents]:`.
- **Incorrect**: `for d in Path(__file__).resolve().parents:`.
- **The message**: `[FAIL] rule 4: skill-groups/common/skills/demo/scripts/run.py:20 - the script finds the workspace root from its own file: go up from the current directory to the config.yaml that has skillGroups`.

## 5. A Script Removes Its Temporary Directory

- **Rule**: A script that makes a temporary directory with `dir=` also removes it.
  The file has a `finally` block, `atexit.register`, or `with TemporaryDirectory(...)`.
- **Cause**: `run-data-rules.md` tells a script that is not in a run to remove its directory in `temp/` before it ends.
- **Exceptions**: The script does not examine a test script.
- **Result**: FAIL.
- **Correct**: `path = mkdtemp(dir=temp)`, and `shutil.rmtree(path)` in a `finally` block.
- **Incorrect**: `path = mkdtemp(dir=temp)`, and no `finally` block.
- **The message**: `[FAIL] rule 5: skill-groups/common/skills/demo/scripts/run.py:30 - the script makes a temporary directory and does not remove it: remove it in a finally block, or with atexit.register`.

## 6. SKILL.md Has No Literal Report Path

- **Rule**: The body of `SKILL.md` does not write `report/` or `report\` as a path.
  It writes `{reportDir}`, and Step 0 resolves it.
- **Cause**: `run-data-rules.md` tells a skill to put its MD report in the `reportDir` of `config.yaml`.
- **Exceptions**: The script does not examine a line in a code block.
- **Result**: FAIL.
- **Correct**: `{reportDir}/demo/{yymmdd}.{N}.md`.
- **Incorrect**: `report/demo/{yymmdd}.{N}.md`.
- **The message**: `[FAIL] rule 6: skill-groups/common/skills/demo/SKILL.md:50 - a literal report path report/demo: write {reportDir}, which "Step 0" resolves`.

## 7. SKILL.md Does Not Use a Scratchpad

- **Rule**: The body of `SKILL.md` does not write the word scratchpad.
- **Cause**: `run-data-rules.md` tells a skill to keep the data of a run in its Working Dir.
  A scratchpad is a directory of one agent.
  A different session, a different agent and a script cannot find it.
- **Exceptions**: The script does not examine a line in a code block.
- **Result**: FAIL.
- **Correct**: `Write the draft into the Working Dir.`
- **Incorrect**: `Write the draft into your scratchpad.`
- **The message**: `[FAIL] rule 7: skill-groups/common/skills/demo/SKILL.md:60 - the scratchpad of an agent: write into the Working Dir of the run`.

## 8. The Skill Has a README.md and Its Twin

- **Rule**: The skill has a `README.md`.
  When it has `SKILL-tw.md`, it also has `README-tw.md`.
  `SKILL.md` has no link to `README.md`.
- **Cause**: `skill-writing.md` tells each skill to have a README.md from `README-tmp.md`.
  A run must not read `README.md`.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `SKILL.md`, `SKILL-tw.md`, `README.md` and `README-tw.md` are in the directory of the skill.
- **Incorrect**: The skill has `SKILL-tw.md`, and no `README-tw.md`.
- **The message**: `[FAIL] rule 8: skill-groups/common/skills/demo - SKILL-tw.md has no README-tw.md beside it: write the twin of README.md through the chinese skill`.

## 9. A Step Does Not Use a Subsequent Step

- **Rule**: A step does not name a subsequent step.
- **Cause**: `skill-writing.md` tells each step to be complete.
  A step that uses an output of a subsequent step cannot operate.
- **Exceptions**: A step can name a subsequent step to tell the flow, for example "Step 3 reads this file".
  The script does not examine a step of a different skill or document: a Step N right after a bold name or a code span, as in `` `SKILL-tmp.md` Step 2 ``; a Step N between quotation marks, as in `"Step 5" of **c4/SKILL.md**`; and a Step N that no step of the skill has.
- **Result**: WARN, because the script cannot know the cause of the name.
- **Correct**: `Step 2` reads the output of `Step 1`.
- **Incorrect**: `Step 1` reads the output of `Step 2`.
- **The message**: `[WARN] rule 9: skill-groups/common/skills/demo/SKILL.md:70 - Step 1 names "Step 2", a later step: when it uses an output of that step, move the work; when it only tells the flow, keep it; a step of a different skill or document goes between quotation marks, as "Step 5"`.

## 10. A Script Does Not Use an LLM

- **Rule**: A script of the skill does not import a package of an LLM, for example `anthropic` or `openai`.
- **Cause**: `skill-writing.md` tells the agent to do the work that needs an LLM.
  A script gives the same result each time.
- **Exceptions**: The script does not examine a line in a comment or in a docstring.
- **Result**: FAIL.
- **Correct**: `import yaml`.
- **Incorrect**: `import anthropic`.
- **The message**: `[FAIL] rule 10: skill-groups/common/skills/demo/scripts/run.py:3 - the script imports anthropic: a program of a skill does not call an LLM; give that work to a step of the agent`.

## 11. SKILL.md Does Not Name a Tool of One Agent

- **Rule**: The body of `SKILL.md` does not name a tool that only one agent has, for example `AskUserQuestion` or `vscode_askQuestions`.
- **Cause**: `skill-writing.md` tells a step to write the task, because different agents do the same skill.
- **Exceptions**: The script does not examine a line in a code block.
- **Result**: FAIL.
- **Correct**: `Ask the user which file to use.`
- **Incorrect**: `Use AskUserQuestion to ask which file to use.`
- **The message**: `[FAIL] rule 11: skill-groups/common/skills/demo/SKILL.md:80 - AskUserQuestion is a tool of one agent: write the action, for example "ask the user"`.

## 12. A Step That Commits Asks the User First

- **Rule**: When a step has `` `git commit ``, the same step has a gate above the commit.
  The gate is a line `- Ask the user whether to commit ...` and a line `- On a yes`.
- **Cause**: A commit without the approval of the user can put the work of the user into the history.
- **Exceptions**: A line with "never" or "do not", for example "Never `git commit -a`", is not a commit.
- **Result**: FAIL.
- **Correct**: `- Ask the user whether to commit the draft, ...`, then `- On a yes:`, then `` `git commit -m "<subject>" -- <draft>` ``.
- **Incorrect**: The step has `` `git commit -m "<subject>"` `` and no gate.
- **The message**: `[FAIL] rule 12: skill-groups/common/skills/demo/SKILL.md:90 - Step 4 commits with no gate before it: add "- Ask the user whether to commit, ..." and "- On a yes:" above the commit, and "- On a no, commit nothing."`.

## 13. README.md Gives Each File That a Step Writes

- **Rule**: A line of a step can start with `- Save` or `- Write` and give a file in backticks.
  Then the Files Each Step Uses tree of `README.md` gives that file for the same step.
- **Cause**: `skill-writing.md` tells README.md to give the files that each step reads and writes.
  The script finds a file only in a line that starts with Save or Write.
- **Exceptions**: The script does not examine a skill that has no Files Each Step Uses tree.
  Before the script compares the names, it removes each `{` and `}` from them.
  Thus, `reverse-{K}-x.txt` in a step and `reverse-K-x.txt` in the tree are the same file.
- **Result**: WARN, because a file can have a different name in the tree.
- **Correct**: Step 0 has `` - Save `step_0.yaml` ``, and the tree of Step 0 has `writes  the step file: step_0.yaml`.
- **Incorrect**: Step 0 has `` - Save `step_0.yaml` ``, and the tree of Step 0 does not give it.
- **The message**: `[WARN] rule 13: skill-groups/common/skills/demo/SKILL.md:100 - Step 0 writes step_0.yaml, and the Files Each Step Uses of README.md does not give it for that step: add it to the tree, or correct the step`.

## 14. MUST FOLLOW Does Not Restate save_step.md

- **Rule**: This rule applies when `# MUST FOLLOW` names `save_step.md` or `run-data-rules.md`.
  Then no line of `# MUST FOLLOW` writes `` `result: stopped` ``, `` `stopped_at` ``, `` `result: completed` ``, `` `prompts` ``, `` `time.begin` ``, `` `time.end` ``, `` `time.taken` `` or the system clock.
  A `time.` field is of the format before 2026-11-28, and a copy of it is a rule that `save_step.md` does not give.
- **Cause**: `save_step.md` gives these rules, and the step saver writes them.
  A copy in each skill costs tokens in each run, and it does not change when `save_step.md` changes.
- **Exceptions**: A step can write these words, because a step tells what the step does.
  The script does not examine a line in a code block.
- **Result**: FAIL.
- **Correct**: `- The **step saver** gets the Run Number and writes the run record, as [save_step.md](...) tells.`, and no other line about these rules.
- **Incorrect**: After the line of the step saver, `- A run that stops before Step 2 ends writes `` `result: stopped` `` and `` `stopped_at` ``.`
- **The message**: `[FAIL] rule 14: skill-groups/common/skills/demo/SKILL.md:30 - MUST FOLLOW restates save_step.md (`stopped_at`): remove it, because the line of the step saver gives it`.


## 15. Each Skill Runs the Step Saver

- **Rule**: A line of the `# Workflow` of `SKILL.md` names the step saver, as `save_step.py` or as **step saver**.
- **Cause**: Each skill writes a run record.
  The step saver gets the Run Number, writes the step files and updates the run record, as `save_step.md` tells.
  An agent that writes the run record without the script can give an incorrect number, field or time.
  A line of `# CONFIGURATION` or of `# MUST FOLLOW` does not run the step saver.
  Thus, the rule does not count that line.
- **Exceptions**: A `SKILL.md` with no `# Workflow` section.
  check-skill judges a section that is missing.
- **Result**: FAIL.
- **Correct**: Step 0 has `` - Get the Run Number and write the run record with the **step saver**: `{python} {skillGroups.common}/scripts/save_step.py --skill demo --new-run ...` ``.
- **Incorrect**: Step 0 has `- Get the Run Number, and write the run record of the run.`, and no line names `save_step.py`.
- **The message**: `[FAIL] rule 15: skill-groups/common/skills/demo/SKILL.md - no step of the Workflow runs the step saver, save_step.py: get the Run Number with it in "Step 0", and update the run record with it in each step`.

## 16. A Script Writes a Text File with LF

- **Rule**: A Python script of the skill gives `newline='\n'` when it writes a text file.
  This rule examines `write_text()`, and `open()` with the mode `w`, `a` or `x` and without `b`.
- **Cause**: Without `newline=`, Python writes the line end of the computer.
  Thus, on Windows the script writes CRLF, and on a Mac it writes LF.
  `skill-writing.md` tells each script to write LF.
- **Exceptions**:
  - A test script, `test_*.py`, can write without `newline=`.
  - A call on `self`, for example `self.write_text()`, is a method of the script, and the rule does not examine it.
  - The script reads the code with the Python module `ast`.
    Thus, the result is correct for a comment, a docstring and a call on two lines.
- **Result**: WARN.
- **Correct**: `path.write_text(text, encoding='utf-8', newline='\n')`.
- **Incorrect**: `path.write_text(text, encoding='utf-8')`.
- **The message**: `[WARN] rule 16: skill-groups/common/skills/demo/scripts/run.py:20 - the script writes a text file with no newline=: give newline='\n', or Windows writes CRLF`.

## 17. The Frontmatter of SKILL.md Is YAML

- **Rule**: The frontmatter of `SKILL.md` is a YAML mapping, for example `name:` and `description:`.
  A value that has `: ` or ` #` is between quotation marks.
  Each value that starts with a quotation mark also ends with one.
- **Cause**: An agent reads the frontmatter with a YAML parser to find the skill.
  When the parser cannot read the frontmatter, the agent does not find the skill, or it gets a different description.
  For example, the description of build-bundle had `workspace: It makes`, and no check found it.
- **Exceptions**: A `SKILL.md` with no frontmatter.
  check-skill judges a frontmatter that is missing.
- **Result**: FAIL, with the line and the message of the parser.
  When the frontmatter has no `---` at its end, the line is 1.
- **Correct**: `description: "It reads the workspace: It makes a bundle."`.
- **Incorrect**: `description: It reads the workspace: It makes a bundle.`.
- **The message**: `[FAIL] rule 17: skill-groups/common/skills/demo/SKILL.md:3 - the frontmatter is not YAML (mapping values are not allowed here): put a value that has ": " or " #" between quotation marks, and close each quotation mark`.

## 18. Two Adjacent Lines Are Not the Same

- **Rule**: In `SKILL.md` and in `README.md`, a line that has text is not the same as the line above it.
- **Cause**: Two adjacent lines that are the same are usually an error of an edit.
  An agent can do the instruction of the line two times.
- **Exceptions**: The script does not examine the spaces at the end of a line.
  It does not examine these lines:
  - A line in a code block.
  - The separator row of a table, for example `| --- | --- |`.
  - A rule: `---`, `***` or `___`.
  - A quotation line with no text, for example `>`.
  - A line with no text.
- **Result**: WARN, because two lines can be the same for a cause.
- **Correct**: `- Read the prompt.`, and then `- Read the output of Step 0.`.
- **Incorrect**: `- Read the prompt.`, and then `- Read the prompt.`.
- **The message**: `[WARN] rule 18: skill-groups/common/skills/demo/SKILL.md:16 and 17 - the two adjacent lines are the same: remove one of them, or correct one`.
