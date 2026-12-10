# The run step N Selector

Step 3 of gen-skill reads this file when the user said in Step 1 that a run of the new skill can continue from one of its steps.
Step 3 adds each part that follows to the new `SKILL.md`, in the section that its heading names, and replaces `{SKILL_NAME}` in it with the name of the new skill.
A skill without step files never gets these parts, because a `run step N` reads the outputs of the earlier steps from the step files.

## TERMINOLOGY

Add this term before the Run Number term:

```
- **`run step N`** — a selector at the end of a prompt, which identifies one step.
```

## MUST FOLLOW

Put this item in place of the item that says that the skill has no `run step N` selector:

```
- **Honor a `run step N` selector**: run Step N, and then stop.
  A `run step 0` starts a new run.
  Each other `run step N` continues the last run of the skill, and Step N reads the outputs of the earlier steps from their step files.
```

## Prompt Examples

Add a prompt after the last prompt.
It has the inputs of Prompt 1, and a last line `run step N`, where `N` is a step of the new skill other than Step 0, for example `run step 2`.

## Step 0

Add this item to the items that Step 0 parses from the prompt:

```
  - a `run step N` selector, when the prompt has one.
```

Put these items in place of the item that gets the Run Number:

```
- With no `run step N` selector, or with `run step 0`, get the Run Number and write the run record with **save_step.py**: `{python} {skillGroups.common}/scripts/save_step.py --skill {SKILL_NAME} --new-run --prompt "<canonical skill invocation>" --model "<model>"`.
- With a different `run step N`, do not get a new Run Number.
  Use the Run Number of the last run of the skill: the run record in `database\skill-runs\{SKILL_NAME}\` with the largest Run Number, where `{N}` is a number.
  Do not save `step_0.yaml`, and go to Step N.
  The first save of Step N gives `--run`, `--prompt` and `--model`, as rules 4, 11 and 12 of [save_step.md]({skillGroups.common}/scripts/save_step.md) tell.
  Thus, the run record gets one more item in `prompts`, with the command and the AI model.
```
