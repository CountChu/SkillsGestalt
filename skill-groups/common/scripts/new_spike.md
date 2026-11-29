# New Spike Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-27`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-27`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: fetch, lock file, rule doc, rule script, spike.

These rules tell how `new_spike.py` adds the section of a new spike to the file of its day.
`new_spike.py` is the rule script of these rules, and this file is its rule doc.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_new_spike.py`: it examines the script against the examples of this file.
`spike-rules.md` tells you to start each spike with `new_spike.py`.

Each clone of an agency does spikes, and other sessions do spikes in the same working tree on the same day.
Thus, the number of a new spike must be a number that no clone and no session used on that day.
The script adds the heading `## {yymmdd}.{N} - <title>` to `spikes/{yymmdd}.md`.
You write the spike below the heading after you try.
The script does not write the text of the spike.

Each rule gives a number, the rule, its cause, its exceptions, its result and examples.
When the script stops, it gives the number of the rule and how to continue.
Each result is FAIL: the script adds no section.

## 1. The Title Is on One Line

- **Rule**: The title that `--title` gives is not empty, and it has no line break.
- **Cause**: The title goes into the heading of the section, and a heading is one line.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `--title "diff_md 的增量模式"`.
- **Incorrect**: `--title "  "`.
- **The message**: `[FAIL] rule 1: the title "  " is empty or has a line break: write a title on one line`.

## 2. The Script Fetches origin First

- **Rule**: Before the script finds the number, it fetches `origin`.
- **Cause**: A different clone can publish a spike of the same day in a snapshot on `origin/main`.
  Without the fetch, the local `origin/main` does not have that number, and the new spike can get it again.
- **Exceptions**: `--no-fetch` stops the fetch.
  Use it only when the fetch cannot operate.
  Also, you must know that no other clone added a spike on that day.
- **Result**: FAIL when the fetch does not complete.
- **Correct**: The fetch completes, and the script continues.
- **Incorrect**: The computer has no network, and you do not give `--no-fetch`.
- **The message**: `[FAIL] rule 2: git fetch origin did not complete - <the message of git>: try again, or give --no-fetch if you know that no other clone added a spike today`.

## 3. The Number Comes after the Largest Number of the Day

- **Rule**: The number of a new spike is `{yymmdd}.{N}`, and `{N}` is the largest `{N}` of that day plus 1.
  The script finds the numbers in the headings of `spikes/{yymmdd}.md`, and of that file on `origin/main`.
  When the day has no spike, `{N}` is 1, and the script makes the file with the heading `# {yymmdd}`.
- **Cause**: `spike-rules.md` tells you not to use a number again.
  A number on `origin/main` has no section in the local file, but a spike has it.
- **Exceptions**: `--dry-run` writes nothing, and gives only the number and the path.
- **Result**: The script stops only on rules 1, 2 and 4.
- **Correct**: The local file has 261129.1 and 261129.2, the file on `origin/main` also has 261129.3, and the new spike is 261129.4.
- **Incorrect**: The script does not read `origin/main`, and the new spike gets 261129.3 again.
- **The message**: `spike 261129.4: spikes/261129.md`.

## 4. One Session at a Time Adds a Section

- **Rule**: Before the script reads the file of the day, it makes the lock file `spikes/.{yymmdd}.lock`.
  It finds the number, adds the section, and removes the lock file.
  It reads the file again, and the file must have the heading of the new section one time.
- **Cause**: Two sessions can start a spike at the same time.
  Without the lock file, the two sessions can find the same number, or one session can write over the section of the other session.
- **Exceptions**: When a different session has the lock file, the script tries again for 10 seconds.
  The environment variable `NEW_SPIKE_LOCK_WAIT` gives a different time, for a test.
- **Result**: FAIL when the lock file stays for that time, or when the file does not have the heading one time.
- **Correct**: Five sessions start a spike at the same time, and they get the numbers 1 to 5.
- **Incorrect**: A session stopped and did not remove its lock file.
  Remove the lock file when no session runs.
- **The message**: `[FAIL] rule 4: spikes/.261129.lock is there for more than 10 s: a different session adds a spike - run the script again, or remove the lock file when no session runs`.
