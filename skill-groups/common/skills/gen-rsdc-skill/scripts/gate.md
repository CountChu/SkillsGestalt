# gen-rsdc-skill Gate Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-28`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: fingerprint, gate, hash, RSDC, RSDC Checker, RSDC standard, RSDC template, rule doc, rule script, SHA-256, Source Scanner, twin.

These rules tell how `gate.py` of the `gen-rsdc-skill` skill examines the files that a run must not change.
`gate.py` is the rule script of these rules, and this file is its rule doc.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_gate.py`: it examines the script against the examples of this file.

Step 0 of the skill runs the script with `--record`, and Step 12 runs it with `--compare`.
The script writes no file:

```
python gate.py --record
python gate.py --compare <Working Dir>/step_0.yaml
```

`--record` gives the fingerprint of each file as JSON, and Step 0 puts it in `step_0.yaml` as `fingerprints`.
`--compare` compares each fingerprint of `step_0.yaml` with the file now.
A fingerprint is the first 12 characters of the SHA-256 hash of the file.

Each rule gives a number, the rule, its cause, its exceptions, its result and examples.
Each rule gives one line for each file, `[PASS]` or `[FAIL]`.
The last line gives the verdict.
A FAIL makes the exit status 2.

## 1. The Run Does Not Change the Guarded Files

- **Rule**: Each file of this list has the same fingerprint in Step 12 as in Step 0.
  The list: the RSDC standard, the RSDC template and its twin, the Source Scanner and the RSDC Checker.
- **Cause**: These files tell which items an RSDC has, and how the checks examine it.
  When a run changes one of these files, a problem of the RSDC can go through a check.
  If you think that a check is incorrect, tell the user.
  The user changes it in a different change.
- **Exceptions**: None.
- **Result**: FAIL.
  Step 12 writes each `[FAIL]` line in the MD report, and shows it to the user.
- **Correct**: No file of the list changes between Step 0 and Step 12.
- **Incorrect**: The run changes `check_rsdc.py` in Step 9.
- **The message**: `[FAIL] rule 1: scripts/check_rsdc.py changed during the run (570042d47f4e -> 1a2b3c4d5e6f) - the run must not change the RSDC Checker: tell the user, and settle the change in a change of its own`.
