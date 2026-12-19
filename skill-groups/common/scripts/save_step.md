# Step Saver Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-28`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: Checkpoint Dir, findings file, model, save, rule doc, rule script, run record, Run Number, skill group, step file, step saver, Temp Dir, Working Dir.

These rules tell how `save_step.py`, the step saver, examines a write before it writes the Run Number, a step file or a run record.
`save_step.py` is the rule script of these rules, and this file is its rule doc.
[run-data-rules.md](../rules/run-data-rules.md) tells where a run writes its data.
The section "The Shape of the Run Data" of this file gives the shape of the data that the script writes.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_save_step.py`: it examines the script against the examples of this file.

Step 0 of each skill gets the Run Number with `--new-run`.
Each step saves its outputs and updates the run record with `--run` and `--step`:

```
python save_step.py --skill chinese --new-run --prompt "/chinese a.md" --model "claude-opus-5-5"
python save_step.py --skill c4 --run 261128.3 --step 2 --set dsl=workspace.dsl --json views=4
python save_step.py --skill c4 --run 261128.3 --step 6 --last
```

When a command operates again, its step adds one entry to its step file with `--append`.
A command that makes files with a number in their names gets the number `{K}` with `--next-k`, and the script writes no file:

```
python save_step.py --skill imp-app --run 261129.2 --step 3 --append updates=@checkpoints/imp-app/261129.2/step_3-updates.json
python save_step.py --skill imp-app --run 261129.2 --next-k "update-{K}-probes.txt" --next-k "update-{K}-server.log"
```

A value of `--json` or `--append` is JSON, or `@` and the path of a file that holds the JSON.
Write a value that has text in it to a file, and give the path of the file with `@`.
Windows PowerShell 5.1 removes the double quotation marks in an argument, before it gives the argument to Python.
Thus, an argument such as `--json confirmed='["a", "b"]'` operates in bash, but it fails in Windows PowerShell 5.1.
Put the file in the Working Dir of the run, with the name `step_<N>-<key>.json`, for example `step_2-confirmed.json`.
Give its path from the current directory, as for `--summary`.
A value without text, such as `true`, `3` or `[]`, can be in the argument.

The script finds the Working Dir in the CONFIGURATION section of the `SKILL.md` of the skill.
A skill with the Checkpoint Dir writes its step files in `checkpoints/<skill>/<run>/`, and a skill with the Temp Dir writes them in `temp/<skill>/<run>/`.
A skill without a Working Dir writes no step file, and a save only updates its run record.

## The Shape of the Run Data

- **The Run Number of a run is `{yymmdd}.{N}`.**
  `{yymmdd}` is the date when the run starts.
  `{N}` is the sequence number of the run of this skill on that date, and it starts at 1.
  `--new-run` writes the run record immediately, thus a different run cannot get the same number.
- **The step file of step N is `step_{N}.yaml`, in the Working Dir.**
  It contains only the outputs of its step.
  It does not contain the title of the step or a time.
  A save replaces the step file that a previous save of the same step wrote.
  A save with `--append` keeps the step file, and adds the item at the end of the list of its key.
  It changes only the keys that it gives.
- **A file of the Working Dir can have the number `{K}` in its name, for example `update-{K}-probes.txt`.**
  `{K}` is one more than the largest `{K}` of the files that agree with a pattern of `--next-k`, or 1 when no file agrees.
  The files that one command makes together agree with the patterns of one `--next-k`, and they get the same `{K}`.
  Thus, a subsequent command of the same run does not write a file of a previous command again.
- **The run record of a run is `database/skill-runs/{skill}/{yymmdd}.{N}.yaml`.**
  It does not refer to the step files, and it has the same number as the Working Dir.
- **The run record has these fields:**
  - `skill`: the name of the skill.
  - `run`: the number of the run, `{yymmdd}.{N}`.
  - `prompts`: a list, with one item for each command that the run did.
  - `result`: `completed` when the run completes its last step, or `stopped` before that.
  - `stopped_at`: only when `result` is `stopped`, the step that did not complete, for example `step_3`.
  - `stopped_reason`: only when the save of the step where the run stopped gives `--stopped`, the reason that it gives.
    The run record keeps the reason also for a skill with no step file.
  - `end`: only when `result` is `completed`, the time when the last step of the last command stopped.
- **Each item of `prompts` has these fields:**
  - `prompt`: the canonical skill invocation, which is `{USER_PROMPT}` in [report-md-rules.md](../rules/report-md-rules.md).
  - `model`: the AI model that operated the command.
  - `begin`: the time when the command adds its item, at the start of its first step.
- **A run that does only one command also has a list of `prompts`, with one item.**
  A later command that continues a run that started before, such as the `replace` command of asd-ste, is a different command of that run, and adds its item to the list.
  It writes `result: stopped` and `stopped_at` again, and removes `end`, until its last step writes them again.
  When a command of a skill gets a new Run Number, it writes a new run record.
- **The script writes each time in the format `yyyy-MM-dd HH:mm:ss`, from the local system clock.**
- **Each save writes `stopped_at` again.**
  If the step completes and it is not the last step, `stopped_at` is the next step.
  If the run stops in the step, `stopped_at` is this step, and `stopped_reason` is the reason of `--stopped`.
  A subsequent save removes `stopped_reason`.
  The save of the last step, with `--last`, writes `result: completed` and `end`, and removes `stopped_at`.
  Thus, if a run stops before its last step and does not write its result, its run record tells the step where it stopped.
- **The run record does not record the time of each step.**
  It has no list of the steps.
- **A run record that has the fields `prompt` and `steps` has the format of a run before 2026-11-28.**
  Keep it as it is.

## The Rules

Each rule gives a number, the rule, its cause, its exceptions, its result and examples.
When a write does not obey a rule, the script does not write a file, and it gives one message.
A FAIL makes the exit status 2.
A WARN does not stop the write: the script writes, it gives the message, and the exit status is 0.

## 1. The Skill Is in a Skill Group

- **Rule**: `--skill` gives the name of a skill of a skill group of `skillGroups` in `config.yaml`.
- **Cause**: The script reads the Working Dir from the `SKILL.md` of the skill, and it writes the run record in the directory of the skill.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `--skill chinese`.
- **Incorrect**: `--skill chineese`.
- **The message**: `[FAIL] rule 1: chineese - no skill group of skillGroups in config.yaml has this skill: give the name of a skill`.

## 2. A New Run Gives Its Prompt and Its Model

- **Rule**: `--new-run` has `--prompt` and `--model`.
- **Cause**: The first item of `prompts` in the run record has the canonical skill invocation and the AI model of the command.
  The script reads the time from the clock.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `--new-run --prompt "/chinese a.md" --model "claude-opus-5-5"`.
- **Incorrect**: `--new-run --prompt "/chinese a.md"`.
- **The message**: `[FAIL] rule 2: a new run needs --prompt, the canonical skill invocation, and --model`.

## 3. A Save Names a Run That Has a Run Record

- **Rule**: A save has `--run` and `--step`, and `--run` is a Run Number `{yymmdd}.{N}` that has a run record.
- **Cause**: A save updates the run record that Step 0 wrote.
  Without it, the save has no run.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `--run 261128.3 --step 2`, after Step 0 got the Run Number `261128.3`.
- **Incorrect**: `--run 261128.9 --step 1`, and no run has that number.
- **The message**: `[FAIL] rule 3: --run 261128.9 - demo has no run record database/skill-runs/demo/261128.9.yaml: Step 0 gets the Run Number with --new-run`.

## 4. A Prompt and a Model Go Together

- **Rule**: A save that has `--prompt` also has `--model`, and a save that has `--model` also has `--prompt`.
- **Cause**: The first save of a later command that continues a run adds one item to `prompts`, and the item has the two values.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `--run 261128.3 --step 0 --prompt "/asd-ste replace doc.md" --model "claude-opus-5-5"`.
- **Incorrect**: `--run 261128.3 --step 0 --prompt "/asd-ste replace doc.md"`.
- **The message**: `[FAIL] rule 4: --prompt and --model go together: give both, or neither`.

## 5. A Skill Without a Working Dir Gives No Outputs

- **Rule**: A save for a skill without a Working Dir has no `--set`, no `--json`, no `--summary` and no `--append`.
- **Cause**: The outputs go into a step file, and a step file is in the Working Dir.
  Such a skill only updates its run record.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `--skill chinese --run 261128.4 --step 2`.
- **Incorrect**: `--skill chinese --run 261128.4 --step 2 --set twin=a-tw.md`.
- **The message**: `[FAIL] rule 5: chinese has no Working Dir, so a step file has no place: give no --set, --json, --summary or --append`.

## 6. A Run in a Different Run Is of a Skill Without a Working Dir

- **Rule**: `--in-run <skill>/<run>` is for a skill without a Working Dir, and it names a run of a different skill.
  The Working Dir of that run is there.
- **Cause**: A skill without a Working Dir can operate in a run of a different skill, as run-data-rules.md tells.
  Its files go into the Working Dir of that run, and it keeps its own run record.
- **Exceptions**: None.
- **Result**: FAIL.
  The JSON of the new run gives that Working Dir as `in_run_dir`.
- **Correct**: `--skill chinese --new-run ... --in-run imp-app/261128.2`.
- **Incorrect**: `--skill c4 --new-run ... --in-run imp-app/261128.2`, because c4 has its own Working Dir.
- **The message**: `[FAIL] rule 6: --in-run imp-app/261128.2 - only a skill with no Working Dir operates in a run of a different skill, and that run must have a Working Dir: give <skill>/<yymmdd.N> of a run that is there`.

## 7. The Findings File Is a JSON Object

- **Rule**: `--summary` gives a findings file that holds a JSON object.
- **Cause**: The step file gets the path and the verdict of the findings file, and the script reads them from that object.
- **Exceptions**: A save without `--summary`.
- **Result**: FAIL.
- **Correct**: `--summary step_3-findings.json`, and the file holds `{"verdict": "PASS"}`.
- **Incorrect**: `--summary none.json`, and the file is not there.
- **The message**: `[FAIL] rule 7: none.json - cannot read the findings file: ...`.

## 8. Each Value Is key=value, One Time

- **Rule**: Each `--set` and `--json` is `key=value`, a `--json` value is JSON or `@` and a file that holds JSON, and no key is in `--summary` and also in `--set` or `--json`.
- **Cause**: The script writes each key one time in the step file.
  A value that it cannot read, or a second value for the same key, changes the step file without a message.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `--set source=a.md --json count=3 --json confirmed=@step_2-confirmed.json`, and the file holds `["asd/old", "top.log"]`.
- **Incorrect**: `--set oops`.
- **The message**: `[FAIL] rule 8: oops - not key=value`.
- **Incorrect**: `--json confirmed=@none.json`, and the file is not there.
- **The message**: `[FAIL] rule 8: confirmed - cannot read @none.json: ...`.

## 9. An Appended Item Goes Into a List

- **Rule**: Each `--append` is `key=value`, its value is JSON or `@` and a file that holds JSON, and the save has a step file.
  The key is not also in `--set`, `--json` or `--summary`.
  Each `--append` of the same key adds one item, in the sequence of the arguments.
  In the step file that is there, the value of the key is a list, or the key is not there.
- **Cause**: When a command operates again, its step adds one entry, and it keeps the entries of the previous times.
  If an item goes into a value that is not a list, the step file changes without a message.
  A key in `--append` and also in `--set` changes it without a message too.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `--append updates=@step_3-updates.json`, the file holds `{"n": 2}`, and `step_3.yaml` holds `updates` with one item.
- **Incorrect**: `--append appDir=@step_1-appDir.json`, the file holds `{"n": 1}`, and `step_1.yaml` holds `appDir: x`.
- **The message**: `[FAIL] rule 9: appDir - checkpoints/demo/261129.1/step_1.yaml holds a value that is not a list: --append adds an item only to a list`.

## 10. A Pattern of --next-k Gives {K} One Time

- **Rule**: `--next-k` goes with `--run` and without `--step`, for a skill that has a Working Dir.
  Each pattern has `{K}` one time, and it is the name of one file or one directory in the Working Dir.
  A `*` in a pattern is one text, or no text.
- **Cause**: The script finds the numbers of the names that agree with the pattern, and it prints the next number.
  A pattern without `{K}`, or with a directory part, has no number to find.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `--next-k "update-{K}-probes.txt"`, `--next-k "vibe-{K}-*"` or `--next-k "doc-{K}/"`.
- **Incorrect**: `--next-k "update-probes.txt"`.
- **The message**: `[FAIL] rule 10: update-probes.txt - a pattern gives {K} one time, and is the name of one file or directory in the Working Dir, for example update-{K}-probes.txt`.

## 11. A Save of Step 0 Without a Prompt Goes Into a New Run

- **Rule**: When a save has `--step 0` and no `--prompt`, the run record of its run has `result: stopped` and `stopped_at` `step_0` or `step_1`.
- **Cause**: Step 0 gets a new Run Number with `--new-run`, and then the run record has `stopped_at: step_0`.
  When the run record has a different state, the save goes into a different run, for example a run of a different session.
  Before this rule, such a save changed a completed run of a different session to `stopped`.
- **Exceptions**: A save with `--prompt` and `--model`.
  A command that continues the run, such as the `replace` command of asd-ste, adds its item to `prompts`.
  Thus, its Step 0 can open a completed run again.
- **Result**: FAIL.
- **Correct**: `--run 261128.3 --step 0 --set source=a.md`, after `--new-run` got the Run Number `261128.3`.
- **Correct**: `--run 261128.3 --step 0 --prompt "/demo replace x" --model "claude-opus-5-5"`, and the run has `result: completed`.
- **Incorrect**: `--run 261128.3 --step 0 --set source=a.md`, and the run has `result: completed`, or it stopped at `step_3`.
- **The message**: `[FAIL] rule 11: --run 261128.3 --step 0 - the run record has result completed: a save of Step 0 without --prompt goes only into a run that Step 0 started, with result stopped and stopped_at step_0 or step_1 - get a new Run Number with --new-run, or give --prompt and --model for a command that continues the run`.

## 12. A Save Into a Completed Run Keeps It Completed

- **Rule**: When the run record of a run has `result: completed`, a save into that run has `--last` or `--prompt`.
- **Cause**: A save without `--last` writes `result: stopped` and `stopped_at`.
  Some steps operate after the last step, and save again into a completed run.
  For example, a step applies the entries that the user names in the report.
  Without `--last`, the run record tells that the run stopped, but the run completed.
- **Exceptions**: A save with `--prompt` and `--model`: a command that continues the run writes `result: stopped` until its last step.
- **Result**: WARN.
  The script writes the step file and the run record.
- **Correct**: `--run 261128.3 --step 6 --last`, and the run has `result: completed`.
- **Incorrect**: `--run 261128.3 --step 6`, and the run has `result: completed`.
- **The message**: `[WARN] rule 12: --run 261128.3 --step 6 - the run record has result completed, and this save has no --prompt and no --last: it sets the result to stopped - give --last to keep it completed, or --prompt and --model for a command that continues the run`.
