---
name: build-bundle
description: Backs up the git history of the workspace. It makes the git repository of the workspace into one git bundle with all its branches and tags, verifies it, and moves it to its directory - by default gestaltBundle of config.local.yaml - so that a sync tool never sees a bundle that is half written. Each month keeps its own bundle, named <name>-{mm}.bundle. Every run writes its run record.
---

# TERMINOLOGY

- **Run Number** — the number of one run, `{yymmdd}.{N}`.
- **Run record** — the file that records the prompt, the AI model, the time and the result of one run.

# DEDICATED TERMINOLOGY

- **Bundle** — the one file that `git bundle create --all` writes from the repository of the workspace: each branch and each tag, with all their history.
- **Destination** — the path of the **Bundle**, or its directory, that the prompt gives.

# CONFIGURATION

- **save_step.py** — `{skillGroups.common}\scripts\save_step.py`.
- **Run record** — `database\skill-runs\build-bundle\{yymmdd}.{N}.yaml`.

# MUST FOLLOW

- Run the workflow one step at a time, and show the number of each step.
- **save_step.py** gets the Run Number and updates the run record, as [save_step.md]({skillGroups.common}/scripts/save_step.md) tells.
- **If a step stops the run after Step 0 writes the run record, that step first runs save_step.py, with `--stopped` and the cause.**
  For a skill without step files, save_step.py changes only the run record.
- **Make the Bundle only with the script of Step 1.**
  The script writes a `.tmp` file, verifies it, and only then moves it over the **Bundle**.
  Do not write the **Bundle** with a different command: a sync tool can copy a file that is half written.
- **Before the skill stops, show the path of the run record.**
  Show only the path, and do not show its contents.
  Write the path as a Markdown link that opens with a click.
  Do not write it as inline code or as plain text.
  Use a link target that starts at the workspace.
  Use the forward slash as the separator in it.
  For example: `[{yymmdd}.{N}.yaml](database/skill-runs/build-bundle/{yymmdd}.{N}.yaml)`.
  Do this for each run, and also for a run that stops early.
  If the run stops before it writes the run record, show no path, and tell the user where it stopped.

# Prompt Examples


## Prompt 1

```
/build-bundle
```

## Prompt 2

```
/build-bundle
~/Backups
```

## Prompt 3

```
Make a git bundle of this repository, and put it in Dropbox.
```


# Workflow

## Step 0 - Warmup

- Find `{python}`, the Python of the `.venv` at the root of the workspace.
  It is `.venv/bin/python` on macOS and Linux, and `.venv\Scripts\python.exe` on Windows.
  Run each script of the steps that follow with `{python}`.
  Each command runs in a new shell, and a new shell does not use the `.venv` that a different command started.
  If the workspace has no `.venv`, stop.
  Tell the user to make it, as step 3 of forge-setup.md in the `common` skill group tells.

- Read [config.yaml](config.yaml), the configuration file at the root of the workspace, and find this value:
  - **`skillGroups`**: the map from the name of a group to the root of its skills.
  - Replace each `{skillGroups.common}` in this `SKILL.md` with the value that you found.
    Do this also in the commands and in each link target.
  - If `config.yaml` is missing, or if `skillGroups` is not in it, stop, and tell the user to supply it.

- Before you run the workflow, make sure that this script is there:
  - `{skillGroups.common}\skills\build-bundle\scripts\build_bundle.py`

- The prompt agrees with one of the examples in **Prompt Examples**.
  Parse it, and find this item:
  - **Destination**: line 2 of Prompt 2; Prompt 1 has none.
    In a prompt in natural language, such as Prompt 3, it is a path or a directory that the prompt names, if there is one.
    A word such as "Dropbox" is not a path: use no **Destination** for it.

- Get the Run Number and write the run record with **save_step.py**: `{python} {skillGroups.common}/scripts/save_step.py --skill build-bundle --new-run --prompt "<canonical skill invocation>" --model "<model>"`.

- Update the run record with **save_step.py**.


## Step 1 - Make the bundle

- Run the script `build_bundle.py` from the root of the workspace, with `--dest` only when the prompt gives a **Destination**.
  - Example: `{python} {skillGroups.common}/skills/build-bundle/scripts/build_bundle.py --dest "~/Backups"`

- The script:
  1. Finds the path of the **Bundle**, as its docstring tells, with `-{mm}` before `.bundle`, and makes sure that its directory is there.
  2. Writes `<Bundle>.tmp` with `git bundle create --all`, and verifies it with `git bundle verify`.
  3. Moves it over the **Bundle**.
  4. Prints the **Bundle**, where its path comes from, its size, the number of refs, and the branch and the commit of `HEAD`.

- If the script stops with the exit code `2`, show its message, and stop: the path of the **Bundle** is not correct, the current directory is not in the workspace, or the root of the workspace is not the root of a git repository.
  Tell the user what its message tells: to give a **Destination**, to set `gestaltBundle` in `config.local.yaml`, or to run the skill in the workspace.
- If the script stops with the exit code `3`, show its message, and stop: git did not make the **Bundle**, and the **Bundle** of the run before stays.

- Show the lines that the script printed.

- Update the run record with **save_step.py**, with `--last`, because it is the last step.
