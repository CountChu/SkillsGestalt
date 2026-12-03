# Spike Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-29`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-29`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: feedback, scratchpad, spike.

These rules tell how to do a spike, and how to record it.
A spike is a short trial that gives feedback immediately.
You try a procedure, you look at the result, and you correct the procedure until the result is correct or you stop.
A spike can also answer a question.
A spike does not need a task, and it can use a skill or no skill.
A spike that gives the correct result can become a part of a task.

Work that becomes complete is a task, and [task-rules.md](task-rules.md) tells how to write it.
Work that you must do again each time that a condition occurs is a chore, and [chore-rules.md](chore-rules.md) tells how to write it.

## Files

- **Each workspace keeps its spikes in the directory `spikes/` at its root, with one file for each day.**
  The name of the file is the day and `.md`, for example `spikes/261129.md`.
  The file starts with the heading `# 261129`.
- **A workspace can keep its spikes in a different directory.**
  Then set `spikesDir` in `config.yaml`.
- **The spikes have no summary table.**
  The names of the files are the index, in the sequence of the days.
- **Write each spike file in Traditional Chinese (繁體中文), as you write a task file.**
  Keep in English each term that [tw-keep-english.md](../references/tw-keep-english.md) gives.
- **After its day, do not change the file of a day.**
  The value of a spike is the record of the trial, and a subsequent change can hide what you saw.
  When a task adopts a spike after its day, you can add a link to the task below the spike.

## Numbers

- **Each spike has the number `{yymmdd}.{N}`, for example 261129.1.**
  `{N}` starts at 1 on each day.
- **Start each spike with [new_spike.py](../scripts/new_spike.py).**
  It finds the number, and adds the heading of the spike to the file of the day.
  Thus, no clone and no session uses a number again.
  [new_spike.md](../scripts/new_spike.md) gives how it finds the number.

```bash
python {skillGroups.common}/scripts/new_spike.py --spikes-dir {spikesDir} --title "<title>"
```

## The Text of a Spike

- **Below the heading, write the spike in the form that the trial needs.**
  For example, write what you tried, what you saw, and what you decided.
- **For a spike that answers a question, write the answer first.**
  When you answer a subsequent question on the same subject, add it to the end of the same spike.
  Write the question on a line in bold, and then write its answer.
  For a question on a different subject, start a new spike.
- **Record each correction of the procedure in the spike.**

## How to Do a Spike

- **Try on the scratchpad or on a copy, not on the files of the repository.**
  Then an incorrect trial changes nothing that a different session reads.
- **When a task adopts the spike, the task changes the files of the repository.**
  A Step of the task does the change, and its commit starts with `task N: `.
  The spike gives the task, and the 日誌 of the task gives the number of the spike.

## Commits

- **Commit each spike alone, with only its file of the day.**
  The subject of the commit starts with `spike {yymmdd}.{N}: `, for example `spike 261129.1: `.
- **Commit with [commit_own.py](../scripts/commit_own.py).**
  It commits only your changes, also when other sessions change the same files at the same time.
- **Rule 1 of the hooks, in the `commit-msg` hook, examines the subject of a spike commit.**
  The `pre-commit` and `commit-msg` hooks run `hooks.py`.
