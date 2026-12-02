# Forge Setup

> [[ASD-STE100_ISSUE9.pdf]]  `2026-10-31`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-26`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: introduction, InvestForge, license, package, plugin, remote, setup, skill group, snapshot, theme.

This document tells how to make a Forge, an agency that uses the `common` skill group of SkillsGestalt.
[glossary.md](glossary.md) gives the terms agency, Gestalt and Forge.
InvestForge is a Forge that did these steps.
The examples use BookForge, a Forge that is only an example.

## Make a Forge

[setup_forge.py](../scripts/setup_forge.py) does the steps that need no decision, from the files in [templates/forge/](../templates/forge/).
Run it from the root of SkillsGestalt, with the root of the Forge:

```bash
python skill-groups/common/scripts/setup_forge.py ~/Library/CloudStorage/Dropbox/2-Areas-I/BookForge
```

The script does not write over a file that it finds.
It prints each file that it makes and each file that it does not write.
Then it does the check of each step, and it prints the steps that you must do.
Write `AGENTS.shared.md` (step 4), and then run the script again.
Give these values to the script to change the values that it uses:

- `--work-branch`: the work branch of this clone.
  If you do not give it, the script uses the work branch of SkillsGestalt.
- `--llm-wiki-dir`: the LLM wiki of the Forge, for `config.local.yaml`.
  If you do not give it, the script uses the root of the Forge.
- `--date`: the day of the setup, for `tasks/Task 1.md` and the summary tables.
  If you do not give it, the script uses the day that it runs.
- `--remote`: the URL of the remote repository of the Forge, if the Forge has one.
  Then the Forge uses its chores `install-forge`, `publish-forge` and `pull-forge` to put snapshots on the remote, as steps 1, 2 and 7 tell.
  If you do not give it, the Forge has no remote, and the script does not do these parts of the steps.
- `--remote-branch`: the branch of the remote that gets the snapshots.
  If you do not give it, the script uses `main`.
- `--check`: the script makes no file.
  It prints the files that are missing, and it does the checks.

The steps that follow tell the work of the script, and how to do each step without the script.
Do the steps in this sequence.
Each step gives the work to do and how to check it.

1. **Make the root of the workspace adjacent to the root of SkillsGestalt, and make it a git repository.**
   The script does this step.
   An example is `~/Library/CloudStorage/Dropbox/2-Areas-I/BookForge`.
   When the two roots are adjacent, the links that the script writes in step 5 are short.
   If they are not adjacent, the links are long, but they are correct.
   Check: `git status` in the root shows a repository.

   With `--remote`, the script also adds the remote `origin`, and it sets `branch.<work branch>.pushRemote` to `no_push`.
   Then you cannot push the work branch with `git push`: only the chore `publish-forge` pushes, and it pushes a snapshot.
   Check: `git config branch.<work branch>.pushRemote` prints `no_push`.
2. **Copy [config-forge-tmp.yaml](../templates/config-forge-tmp.yaml) to `config.shared.yaml` at the root, and write `config.local.yaml` adjacent to it.**
   The script does this step.

   In `config.shared.yaml`, replace `{WORK_BRANCH}` with the work branch of this clone, for example `m1`.
   `config.local.yaml` gives the values of this computer, one on each line, for example `workBranch: m1`.
   It gives `gestaltRoot`, the root of SkillsGestalt, `workBranch`, and `llmWikiDir`, the LLM wiki of the Forge.
   Check: the item of `workBranches` in `config.shared.yaml` is the work branch of this clone, not `{WORK_BRANCH}`.
   `config.local.yaml` gives the three values.

   Add the lines of [gitignore-tmp](../templates/forge/gitignore-tmp) to `.gitignore`.
   Git does not keep `config.yaml` and `config.local.yaml`, because the values of each computer are different.
   Git also does not keep `checkpoints/`, `temp/`, `database/` and `handoff/`: the runs of the skills write their data there, as [run-data-rules.md](../rules/run-data-rules.md) tells.
   Each clone has its own work branch, and it is not `main`.
   A clone of the Forge on a different computer writes its own `config.local.yaml`, and adds its work branch to `workBranches` in `config.shared.yaml`.
   Check: `.gitignore` has each line of `gitignore-tmp`.

   Add the lines of [gitattributes-tmp](../templates/forge/gitattributes-tmp) to `.gitattributes`.
   Then git keeps each text file with LF, also on Windows.
   The batch files of Windows and the skills of `skill-groups/external/` stay as they are.
   Check: `.gitattributes` has each line of `gitattributes-tmp`.

   With `--remote`, the script also adds the section `publish:` to `config.shared.yaml`, and it writes the file `publish-keywords.local.txt`.
   The section gives the values of the three chores, as the text at the end of `config-forge-tmp.yaml` tells.
   In `publish-keywords.local.txt`, write the names that a snapshot must not contain, one on each line.
   Git does not keep this file.
   Check: `config.shared.yaml` has the section `publish:`, and `publish-keywords.local.txt` is at the root.
3. **Make the Python environment `.venv` at the root, and install the packages that the `common` skill group needs.**
   The script does this step.
   From the root, run `python3 -m venv .venv`, or `py -m venv .venv` on Windows, then `{python} -m pip install -r {skillGroups.common}/requirements.txt`.
   Here and in the steps that follow, `{python}` is the Python of `.venv`: `.venv/bin/python`, or `.venv\Scripts\python.exe` on Windows.
   The skills of the `common` skill group run their scripts with it, and they stop when the workspace has no `.venv`.
   Check: `{python} -c "import yaml, pypdf"` gives no error.
4. **Write `AGENTS.shared.md` at the root.**
   You do this step: the script does not write `AGENTS.shared.md`.

   It contains the rules that only this Forge has, for example how to set up its Python environment.
   A line `{AGENTS-shared}` divides it into two parts.
   The script puts the part above the line after the introduction of `AGENTS.md`, and the part below the line at the end.
   If the Forge does not have a rule of its own, write a section `## Settings of This Agency` with one sentence.
   Check: the file is at the root.

   Also write `.claude/settings.json` at the root from [claude-settings.json](../templates/forge/claude-settings.json): then Claude Code puts no `Co-Authored-By` line in a commit message, as `AGENTS.md` tells.
   The script writes this file.
   Check: the file is at the root.
5. **Make `config.yaml`, `AGENTS.md` and `CLAUDE.md`: from the root, run `{python} {skillGroups.common}/scripts/gen_config.py`.**
   The script does this step when `AGENTS.shared.md` is at the root.
   `gen_config.py` makes `config.yaml` from `config.shared.yaml` and `config.local.yaml`.
   Then it fills the template of the `common` skill group with the values of `config.yaml` and with `AGENTS.shared.md`, and writes `AGENTS.md`.
   It also writes `CLAUDE.md`, which contains only the line `@AGENTS.md`.

   Do not change `config.yaml`, `AGENTS.md` or `CLAUDE.md`.
   To change a rule, change `AGENTS.shared.md`, and then run `gen_config.py` again.
   Git does not keep the three files: they contain the paths of this computer, for example the root of SkillsGestalt.
   Each clone makes them again with `gen_config.py`.
   Check: `{python} {skillGroups.common}/scripts/gen_config.py --check` prints `PASS` for the three files.
6. **Record the setup as the first task: write `tasks/Task 1.md` and `dashboard/task-summary.md`.**
   The script does this step when the Forge has no directory `tasks/`.
   Git does not keep an empty directory, and the check of the tasks stops if `tasks/` is not there.
   Use [Task-1-tmp.md](../templates/forge/Task-1-tmp.md) and [task-summary-tmp.md](../templates/forge/task-summary-tmp.md).
   Replace `{DATE}` with the day of the setup, in the task file and in its row.
   Check: the `check_tasks.py` command that `AGENTS.md` gives prints `PASS`.
7. **Write `dashboard/chore-summary.md` from [chore-summary-tmp.md](../templates/forge/chore-summary-tmp.md).**
   The script does this step.

   Its row is for the chore `keep-english` of SkillsGestalt, which `keepEnglishChore` in `config.yaml` names.
   The Title and 何時要做 cells are the same as in the chore file of SkillsGestalt.
   The Started cell is the day of the setup: replace `{DATE}`.
   If the Forge does not do the chore, remove the row and the `keepEnglishChore` line.
   The Forge has no directory `chores/` before it has a chore of its own.

   With `--remote`, the script also copies the three templates in [templates/forge/chores/](../templates/forge/chores/) to `chores/install-forge.md`, `chores/publish-forge.md` and `chores/pull-forge.md`.
   It replaces `{FORGE}` with the name of the Forge, and `{DATE}` with the day of the setup.
   It also adds a row to the table for each of the three chores.
   They are the chores of the Forge: change them when the Forge has a step of its own.
   Check: the `check_chores.py` command that `AGENTS.md` gives prints `PASS`.
8. **Make the root an Obsidian vault, and write the files of VS Code.**
   The script does this step.

   Copy [templates/forge/obsidian/](../templates/forge/obsidian/) to `.obsidian/` at the root.
   It has the JSON files of the vault, the theme GitHub Theme and the plugin Unhide.
   [README.md](../templates/forge/README.md) of the template gives their versions, their licenses and their sources.
   Git keeps `.obsidian/`, but not `.obsidian/workspace.json`, which Obsidian changes each time that it opens the vault.
   Then open the root as a vault in Obsidian one time.
   Before this, Obsidian does not open an `obsidian://` link to a file of the Forge.

   Also copy [vscode-settings.json](../templates/forge/vscode-settings.json) to `.vscode/settings.json`, and [code-workspace-tmp.json](../templates/forge/code-workspace-tmp.json) to `<Forge>.code-workspace`, for example `BookForge.code-workspace`.
   In `<Forge>.code-workspace`, replace `{GESTALT_PATH}` with the path from the root of the Forge to the root of SkillsGestalt.
   Git does not keep these two files.
   Check: `.obsidian/` has each file of the template.
9. **Commit `.gitignore`, `.gitattributes`, `config.shared.yaml`, `AGENTS.shared.md`, `.claude/settings.json`, `.obsidian/`, `tasks/` and `dashboard/`.**
   You do this step.
   With `--remote`, also commit `chores/`.
   Commit with `{python} {skillGroups.common}/scripts/commit_own.py`, as `AGENTS.md` tells.
   The repository has no commit before this step, thus give each file with `--file`.
   `--file` takes a file, not a directory: `git ls-files --others --exclude-standard` shows the files.
   Then, in `tasks/Task 1.md`, write that the setup is complete, change its status, and commit again.
   Check: `git status` shows no change.

## Change an Older Workspace

Some workspaces use the `common` skill group, but they have a `CLAUDE.md` that a person wrote.
To change such a workspace into a Forge, do these steps.
Then run the script, or do step 3 and steps 5 to 9 of the section "Make a Forge".
The workspace can have its own `config.yaml` and no `config.shared.yaml`.
Then the script does not write `config.shared.yaml` and `config.local.yaml`, and it tells you to move `config.yaml` first.

- **Move the rules that only this workspace has from `CLAUDE.md` into `AGENTS.shared.md`.**
  Do not move a rule that the template of the `common` skill group has.
  The template has the rules for the twins, the Markdown files, the tasks and the chores.
- **Move `config.yaml` to `config.shared.yaml` with `git mv`, and do step 2 for it.**
  Add the values that [config-forge-tmp.yaml](../templates/config-forge-tmp.yaml) has and that the file does not have, as `agencies`, `workBranches` and `keepEnglishChore`.
  Write each path of this computer as a placeholder, for example `{llmWikiDir}`.
  Give its value in `config.local.yaml`.
- **If a chore of the workspace does the same work as a chore of SkillsGestalt, remove its file.**
  Write its row with the name of the chore of SkillsGestalt as text.
  Move its run records to the section `## 執行紀錄` of the summary table, and its reports to `checkpoints/chores/<name>`.
- **Give a name to each chore of its own, as [chore-rules.md](../rules/chore-rules.md) tells.**

## After a Change in SkillsGestalt

A Forge reads SkillsGestalt where it is.
Thus, a change in SkillsGestalt changes the Forge immediately.
After such a change, run the `gen_config.py`, `check_tasks.py` and `check_chores.py` commands of `AGENTS.md` again.
