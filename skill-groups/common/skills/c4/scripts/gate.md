# c4 Gate Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-28`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: gate, platform, rule doc, rule script, session, Windows.

These rules tell how `gate.py` of the c4 skill examines the computer before a run does its work.
`gate.py` is the rule script of these rules, and this file is its rule doc.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_gate.py`: it examines the script against the examples of this file.

Step 0 of the c4 skill runs the script, and the script writes no file:

```
python gate.py
```

Each rule gives a number, the rule, its cause, its exceptions, its result and examples.
Each rule gives one line `[PASS]`, or one message for each problem.
The last line gives the verdict.
A FAIL makes the exit status 2, and the run stops.

## 1. The Skill Runs on macOS and Linux Only

- **Rule**: The platform of the computer is macOS or Linux.
- **Cause**: The **Viewer Opener** finds a running server with the process tools, and starts the server in a session of its own.
  Windows does not have this session.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `python gate.py --platform darwin`, or `--platform linux`.
- **Incorrect**: `python gate.py --platform win32`.
- **The message**: `[FAIL] rule 1: the platform is win32 - the c4 skill runs on macOS and Linux only: run it on a Mac or on Linux`.
