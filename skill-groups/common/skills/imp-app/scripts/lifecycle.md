# imp-app Lifecycle Record Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: adopted, app dir, code hashes, entry, gate, history, lifecycle record, note, phase, rule doc, rule script, Run Number, target.

These rules tell how `lifecycle.py` of the `imp-app` skill examines one entry before it writes it into the lifecycle record, `.imp-app.json` in the app dir.
`lifecycle.py` is the rule script of these rules, and this file is its rule doc.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_lifecycle.py`: it examines the script against the examples of this file.

Each command but `test` and `start` runs the script at its end.
For an adopted app dir, Step 0 also runs it, but not for `test` and `start`:

```
python lifecycle.py --app-dir artifacts/InvCov --command update --run 261129.2 --note "Added a Swap button."
python lifecycle.py --app-dir artifacts/InvCov --command deploy --run 261129.2 --note "Copied to the lab PC." --target lab-pc
python lifecycle.py --app-dir artifacts/InvCov --command adopted --run 261129.2 --note "Found server.js and docs/." --phase reverse
```

The script adds one entry at the end of `history`.
The entry has `command`, `at`, `run` and `note`, and a deploy also has `target`.
The script sets `phase` to the command.
A deploy does not change the phase, and `adopted` sets the phase that `--phase` gives.
The script does not change a different key, for example the code hashes that `code_hashes.py` writes.
It does not examine the sequence of the commands, because the gate examined it in Step 0.

Each rule gives a number, the rule, its cause, its exceptions, its result and examples.
When an entry does not obey a rule, the script does not write the lifecycle record, and it gives one message.
A FAIL makes the exit status 2.

## 1. The Command Writes the Lifecycle Record

- **Rule**: `--command` is `adopted`, `vibe`, `reverse`, `update`, `deploy` or `doc`.
- **Cause**: `test` and `start` do not change a code file or an app document, thus they do not change the phase.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `--command update`.
- **Incorrect**: `--command test`.
- **The message**: `[FAIL] rule 1: test - test and start change no code file and no app document, so they write no entry`.

## 2. The Lifecycle Record Is There, or the Command Starts It

- **Rule**: The app dir is there, and it has a lifecycle record that holds a JSON object with a list `history`.
  Only the first `vibe` and `adopted` start a lifecycle record, and `adopted` is only for an app dir without a lifecycle record.
- **Cause**: A command that is not the first one reads its phase from the lifecycle record in Step 0.
  If the lifecycle record is not there, the gate cannot find the phase.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `--command update`, and the app dir has `.imp-app.json`.
- **Incorrect**: `--command update`, and the app dir has no `.imp-app.json`.
- **The message**: `[FAIL] rule 2: .../app/.imp-app.json - no lifecycle record: only a first vibe, or adopted in Step 0, starts it`.

## 3. The Entry Gives Its Run Number and Its Note

- **Rule**: `--run` is a Run Number `{yymmdd}.{N}`, and `--note` is not empty.
- **Cause**: The entry tells the run that did the command, and the work of the command.
  A subsequent run reads the history to find the work of a previous command.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `--run 261129.2 --note "Added a Swap button."`.
- **Incorrect**: `--run 261129 --note "Added a Swap button."`.
- **The message**: `[FAIL] rule 3: --run 261129 - a Run Number is {yymmdd}.{N}`.

## 4. A Deploy Gives Its Target, and Adopted Gives Its Phase

- **Rule**: `deploy` has `--target`, and a different command does not have it.
  `adopted` has `--phase`, `vibe` or `reverse`, and a different command does not have it.
- **Cause**: A deploy does not change the phase, and its entry tells the target that the app went to.
  An adopted app dir has the phase that rule 1 of `gate.md` gives.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `--command deploy --target lab-pc`.
- **Incorrect**: `--command deploy`.
- **The message**: `[FAIL] rule 4: a deploy names its --target, and only a deploy has one`.
