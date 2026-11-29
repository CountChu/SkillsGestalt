# imp-home Gate Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-28`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: fingerprint, gate, hash, history, hub, lifecycle, lifecycle record, phase, port, rule doc, rule script, seed, seed entry, setup tool, SHA-256, target, target code, target documents, target frame.

These rules tell how `gate.py` of the `imp-home` skill examines the target and the prompt before a run does its work.
`gate.py` is the rule script of these rules, and this file is its rule doc.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_gate.py`: it examines the script against the examples of this file.

Step 0 of the skill runs the script with the target and the command of the prompt.
The last step of each command runs it again with `--compare`.
The script writes no file:

```
python gate.py --target artifacts/bios-home --command update
python gate.py --target artifacts/bios-home --command gen --run-step 2
python gate.py --compare checkpoints/imp-home/261128.3/step_0.yaml
```

Each rule gives a number, the rule, its cause, its exceptions, its result and examples.
Each rule gives one line `[PASS]`, or one message for each problem.
The last line gives the verdict.
A FAIL makes the exit status 2, and the run stops.
A WARN does not change the exit status.

## 1. The Lifecycle Runs One Way

- **Rule**: The lifecycle record of the target lets the command run.
  `setup` needs a target without a lifecycle record.
  `gen` needs a lifecycle record without an `update` in its history.
  `update` needs a lifecycle record, the target code and the target documents.
  `test` and `run` need a lifecycle record and the target code.
- **Cause**: After the first `update`, the hub has changes of its own.
  A `gen` then writes the seed over these changes, and a second `setup` writes the target frame again.
  Then each change, also a small change, goes into the files of the target.
  A `gen` is correct only while the hub has no changes of its own.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `--command test` on a target in the phase `gen`.
- **Incorrect**: `--command gen` on a target with an `update` in its history.
- **The message**: `[FAIL] rule 1: t - gen is refused after the first update: the target is past the point of no return, run update`.

## 2. An Update Reads Documents Again After a Gen

- **Rule**: For `update`, the last `gen` of the history is not after the last change to the target documents.
- **Cause**: When a `gen` ran after the last change to the documents, the code can be different from the documents.
  An update of such a document starts from an incorrect design.
- **Exceptions**: A command other than `update`.
- **Result**: WARN.
  The run reads the target documents again before it changes a file.
- **Correct**: The target documents changed after the last `gen`.
- **Incorrect**: A `gen` ran after the last change to the target documents.
- **The message**: `[WARN] rule 2: t - a gen ran after the last change to the target documents: re-read them before you change anything`.

## 3. No Command Changes the Seed

- **Rule**: The seed, which is `server/` and `references/` of the skill, has the same fingerprint at the end of the run as in Step 0.
  The `[PASS]` line of Step 0 gives the fingerprint, and Step 0 puts it in `step_0.yaml` as `seedFingerprint`.
  The last step of the command compares it with `--compare`.
  The fingerprint is the first 12 characters of a SHA-256 hash of the path and the content of each file of the seed.
- **Cause**: Each target starts from the seed, and after `setup` each target has its own code and design.
  Only the setup tool writes the target frame, and a change to the seed during a run is an error of the run.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: No file of `server/` or `references/` changes during the run.
- **Incorrect**: The run changes `server/server.js` of the skill.
- **The message**: `[FAIL] rule 3: the seed changed during the run (23ffa0429968 -> 1a2b3c4d5e6f) - no command after setup edits the seed: put it back, and tell the user`.

## 4. Two Targets Do Not Share a Seed Entry or a Port

- **Rule**: No other target in the workspace has the same seed entry or the same port as this target.
- **Cause**: Two targets of one seed entry have the same port, and the two hubs cannot use one port at the same time.
  The user must know before the second hub starts.
- **Exceptions**: None.
- **Result**: WARN.
- **Correct**: Each target of the workspace has its own seed entry and its own port.
- **Incorrect**: Two targets have the seed entry `bios-home`.
- **The message**: `[WARN] rule 4: t (hub bios-home, port 8791) - other targets have the same seed entry or port: u (hub bios-home, port 8800): two hubs cannot both bind one port, so tell the user`.

## 5. Run Step N Continues the Same Target and Command

- **Rule**: When the prompt has `run step N`, and N is not 0, the `step_0.yaml` of the last run has the same target and command as the prompt.
- **Cause**: `run step N` continues the last run, and it reads the outputs of the previous steps from its step files.
  With a different target or command, these outputs are of a different run.
- **Exceptions**: `run step 0`, which starts a new run.
- **Result**: FAIL.
- **Correct**: `--command gen --run-step 2`, and the last run is a `gen` of the same target.
- **Incorrect**: `--command test --run-step 4`, and the last run is a `gen`.
- **The message**: `[FAIL] rule 5: run step 4 - the last run, 261128.2, has the target t and the command gen: give the same target and command, or run step 0`.
