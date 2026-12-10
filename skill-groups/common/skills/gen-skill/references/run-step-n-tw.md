# The run step N Selector

使用者在 Step 1 說新 skill 的一次執行能從它的某一個 step 接續時，gen-skill 的 Step 3 讀這份檔案。
Step 3 把下面每一個部分，加進新 `SKILL.md` 中其標題所指的那一節，並把其中的 `{SKILL_NAME}` 換成新 skill 的名稱。
沒有 step 檔的 skill 絕不會得到這些部分，因為 `run step N` 從 step 檔讀取先前 step 的輸出。

## TERMINOLOGY

把這個 term 加在 Run Number 這個 term 之前：

```
- **`run step N`** — a selector at the end of a prompt, which identifies one step.
```

## MUST FOLLOW

把這一項放在說明該 skill 沒有 `run step N` 選擇子的那一項的位置：

```
- **Honor a `run step N` selector**: run Step N, and then stop.
  A `run step 0` starts a new run.
  Each other `run step N` continues the last run of the skill, and Step N reads the outputs of the earlier steps from their step files.
```

## Prompt Examples

在最後一個 prompt 之後加一個 prompt。
它有 Prompt 1 的輸入，最後一行是 `run step N`，其中 `N` 是新 skill 中 Step 0 以外的一個 step，例如 `run step 2`。

## Step 0

把這一項加進 Step 0 從 prompt 解析的各項之中：

```
  - a `run step N` selector, when the prompt has one.
```

把這幾項放在取得 Run Number 的那一項的位置：

```
- With no `run step N` selector, or with `run step 0`, get the Run Number and write the run record with **save_step.py**: `{python} {skillGroups.common}/scripts/save_step.py --skill {SKILL_NAME} --new-run --prompt "<canonical skill invocation>" --model "<model>"`.
- With a different `run step N`, do not get a new Run Number.
  Use the Run Number of the last run of the skill: the run record in `database\skill-runs\{SKILL_NAME}\` with the largest Run Number, where `{N}` is a number.
  Do not save `step_0.yaml`, and go to Step N.
  The first save of Step N gives `--run`, `--prompt` and `--model`, as rules 4, 11 and 12 of [save_step.md]({skillGroups.common}/scripts/save_step.md) tell.
  Thus, the run record gets one more item in `prompts`, with the command and the AI model.
```
