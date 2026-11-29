# imp-app Gate Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-28`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: adopted, app documents, app dir, code files, code hashes, gate, history, lifecycle, lifecycle record, phase, platform, requirement, rule doc, rule script, skill config, target, targets list.

These rules tell how `gate.py` of the `imp-app` skill examines the app dir and the prompt before a run does its work.
`gate.py` is the rule script of these rules, and this file is its rule doc.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_gate.py`: it examines the script against the examples of this file.

Step 0 of the skill runs the script with the app dir and the command of the prompt.
The script writes no file:

```
python gate.py --app-dir artifacts/InvCov --command update
python gate.py --app-dir artifacts/InvCov --command doc --requirements
python gate.py --app-dir artifacts/InvCov --command deploy --target lab-pc
```

`--requirements` tells that the prompt has requirement lines.
`--target` gives the name of a target of a deploy, or `all`.

Each rule gives a number, the rule, its cause, its exceptions, its result and examples.
Each rule gives one line `[PASS]`, or one message for each problem.
The last line gives the verdict.
A FAIL makes the exit status 2, and the run stops.
A WARN does not change the exit status.

## 1. The Lifecycle Runs One Way

- **Rule**: The lifecycle record of the app dir lets the command run.
  An app dir without code files accepts only `vibe`.
  `vibe` needs the phase `vibe`, or no phase.
  `reverse` needs a history without an `update` and without a `doc`.
  `update` and `doc` need the app documents.
  `doc` also needs code hashes in the lifecycle record, or requirements in the prompt.
- **Cause**: After the first `reverse`, the app documents give the design, and after an `update` or a `doc`, they hold decisions that the source cannot show.
  A `vibe` or a second `reverse` then removes these decisions.
  These decisions are a problem that the user accepted, an alternative that the user rejected, or a defect that a `doc` recorded.
  After the first `update`, only a `doc` changes the app documents, and it changes them in the files of the app dir.
- **Exceptions**: An adopted app dir has code files and no lifecycle record.
  The script gives a WARN with its phase: `reverse` when the app documents are there, and `vibe` when they are not there.
  Step 0 then writes the lifecycle record.
- **Result**: FAIL.
- **Correct**: `--command update` on an app dir in the phase `reverse`.
- **Incorrect**: `--command reverse` on an app dir with an `update` in its history.
- **The message**: `[FAIL] rule 1: app - reverse is refused after an update or a doc: the documents carry decisions that the source cannot show, run doc`.

## 2. Each Command Tells When the Code Moved

- **Rule**: When the lifecycle record has code hashes, the code files have the same hashes.
  The script runs `code_hashes.py --compare`, and gives its result.
- **Cause**: The app documents follow the code only when a `doc` writes the changes into them.
  The user must know when the code changed after the documents.
- **Exceptions**: A lifecycle record without code hashes.
- **Result**: WARN.
- **Correct**: No code file changed after the last `doc`.
- **Incorrect**: `server.js` changed after the last `doc`.
- **The message**: `[WARN] rule 2: app - the code moved since the documents last caught up with it: changed server.js: doc writes it into the documents`.

## 3. A Deploy Names Its Targets from the Targets List

- **Rule**: A `deploy` gives one or more targets, and each one is a name of the targets list of the skill config, or `all`.
- **Cause**: A deploy writes to a different computer, thus it is not a default.
  A path in the prompt is not on the targets list, which the user examined.
- **Exceptions**: A command other than `deploy`.
- **Result**: FAIL.
- **Correct**: `--command deploy --target lab-pc`, and the targets list has `lab-pc`.
- **Incorrect**: `--command deploy` without a target, or `--target C:/apps/x`.
- **The message**: `[FAIL] rule 3: deploy names no target - give the name of a target, or all: lab-pc, home-pc`.

## 4. Reverse and Doc Run on macOS and Linux Only

- **Rule**: For `reverse` and `doc`, the platform of the computer is macOS or Linux.
- **Cause**: These commands have the c4 skill make the C4 model, and the c4 skill runs on macOS and Linux only.
- **Exceptions**: The other commands.
- **Result**: FAIL.
- **Correct**: `--command doc` on macOS.
- **Incorrect**: `--command reverse` on Windows.
- **The message**: `[FAIL] rule 4: the platform is win32 - reverse has the c4 skill draw the C4 model, which runs on macOS and Linux only: run it on a Mac or on Linux`.
