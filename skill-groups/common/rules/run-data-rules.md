# Run Data Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-06`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: checkpoint, folder, handoff, handoff file, handoff files, model, scratchpad, temp dir, untracked file, wildcard, step saver.

These rules tell where a run of a skill writes its data, and when to remove this data.
A run writes two types of data:

- **The working data of a run** gives the outputs of each step to the subsequent steps.
  It also helps the run to complete its work, and to continue after it stops.
  After the run, no person and no skill must read it.
- **The last outputs** are the data that a person, a different skill or a subsequent analysis reads after the run.

## The Number of a Run

- **Each run has a number, the Run Number, which Step 0 gets with the step saver, `save_step.py --new-run` in `{skillGroups.common}/scripts/`.**
  The section "The Shape of the Run Data" of [save_step.md](../scripts/save_step.md) gives its format.
- **The Working Dir, the run record and the handoff file of a run use the same number.**
  Thus, you can find the data of one run in each directory, and the files do not refer to each other.

## The Working Data of a Run

### The Working Dir

- **The Working Dir of a run contains all the working data of the run.**
  It is one of these two directories, at the root of the workspace:
  - The **Temp Dir**, `temp\{skill}\{yymmdd}.{N}\`.
  - The **Checkpoint Dir**, `checkpoints\{skill}\{yymmdd}.{N}\`.
- **The two directories have the same structure.**
  Each directory is always the same.
  You cannot set it in `config.yaml`.
  The two directories are in `.gitignore`, thus no file in them goes into a commit.
- **The person who writes a skill selects one of the two directories in the CONFIGURATION section of the skill, as rule 2 of [lint_skill.md](../skills/check-skill/scripts/lint_skill.md) tells.**
  After its CONFIGURATION section, the skill uses the name Working Dir.

### Step Files

- **Each step writes its outputs in its step file in the Working Dir, with the step saver.**
  A subsequent step reads these outputs from the step file, and does not calculate them again.
  Also, a later command of the same run reads them, such as the `replace` command of asd-ste.
  The section "The Shape of the Run Data" of [save_step.md](../scripts/save_step.md) gives the name and the content of a step file.
- **The data files of a run are also in its Working Dir.**
  Each skill gives the name of each data file in its MUST FOLLOW section.

### Temporary Files

- **Put each temporary file of a run in its Working Dir.**
  A temporary file is each item that a run writes, other than a step file, a data file or an output of its skill.
  Examples are a temporary script that does a test or a check, and the output of a command that the run keeps.
  Other examples are a JSON file that the run uses before it writes its outputs, and a temporary copy of a directory for a test.
- **A skill that has no Working Dir can operate in a run of a different skill.**
  Then it puts each file that it keeps in the Working Dir of that run.
  Thus, the files stay with the run that uses them.
- **The name of a file in the Working Dir tells the function of the file**, as in `facts.yaml`.
  The name does not start with the name of the skill, because the path of the Working Dir gives the skill and the run.
  Thus, two runs cannot use the same file.
- **A script that a step runs also puts its temporary files in the Working Dir of the run.**
  The step gives the Run Number to the script, and the script makes the path of the Working Dir.
  The script does not use the temporary directory of the system.
  Rule 3 of [lint_skill.md](../skills/check-skill/scripts/lint_skill.md) gives the functions that it stops, and its exceptions.
- **A script that a step runs uses the root of the workspace that the skill runs in.**
  If the command of the step gives the root, the script uses that root.
  If not, the script finds the root from the current directory, as rule 4 of lint_skill.md tells.
  It does not find the root from the location of its own file.
- **A script that does not operate in a run of a skill puts its temporary files in `temp\`.**
  The name of its directory starts with the name of the script, for example `temp\publish-gestalt-index-{pid}\`.
  The script removes this directory before it stops.
  Rule 5 of lint_skill.md examines the removal in the scripts of a skill.

### The Removal of the Working Dir

- **The skill does not remove the Working Dir, or a file in it.**
  A run that stops before it completes its work keeps its files in the Working Dir.
  These files show how much of the work it did.
- **Each item in `temp\` and `checkpoints\` is safe to remove manually, when you want.**
  If you remove an item, give its full name.
  Do not use a wildcard, because a wildcard can also agree with the files of a different run.

## The Last Outputs

### The Run Record in `database\skill-runs\`

- **The run record of a run is `database\skill-runs\{skill}\{yymmdd}.{N}.yaml`.**
  It records the prompt of each command of the run, the AI model, when the run started and stopped, and its result.
  Do not remove it.
- **Update the run record with the step saver at the end of each step.**
  At the end of the last step, add `--last`.
  Thus, if a run stops before its last step, its run record tells the step where it stopped.
  The section "The Shape of the Run Data" of [save_step.md](../scripts/save_step.md) gives the fields of the run record.

### Handoff Files in `handoff\`

- **A handoff file is data that a run makes for a different skill.**
  The run makes it again each time, and the different skill reads it.
- **The handoff file of a run is `handoff\{skill}\{yymmdd}.{N}.md`, at the root of the workspace.**
  `{skill}` is the skill that writes the file.
  Each handoff file is a Markdown file.
  The directory is in `.gitignore`.
- **The skill that writes a handoff file gives it in its MUST FOLLOW section.**
  The skill that reads the file gives the skill that writes it.
- **The skill that reads a handoff file reads the file that the user gives.**
  If the user does not give a file, it reads the file with the largest number.
  It tells which file it read.
- **The skill does not remove a handoff file.**
  Remove it manually, when you want.

### Shared Data in `database\`

- **`database\` at the root of the workspace contains data that many skills use, and that collects over many runs**, for example `database\skill-runs\`.
  A run adds to this data, or changes it.
  It does not make it again each time.
  Data that a run makes again each time for a different skill is a handoff file.
- **The skill that writes a file in `database\` gives the name of the file in its MUST FOLLOW section.**
- **Do not remove the data in `database\`.**
  The directory is in `.gitignore`.

### MD Reports in the Report Directory

- **The MD report of a run is in the report directory, in the folder of its skill.**
  The `reportDir` of `config.yaml` gives the report directory, and its default is `report\`, at the root of the workspace.
  Git keeps the report directory.
  A person reads the MD report.
  [report-md-rules.md](report-md-rules.md) tells how to write it.
  Rule 6 of lint_skill.md stops a `SKILL.md` that writes the path `report\` and not `{reportDir}`.
- **The `Run record` field of the MD report gives the path of the run record of the run.**

## The Vault and the Obsidian Links

- **The root of each workspace is an Obsidian vault.**
  The root contains the `.obsidian` directory.
  The name of the vault is the name of the root directory.
- **Git keeps the `.obsidian` directory, but not `.obsidian\workspace.json`.**
  Each time that Obsidian opens the vault, it changes `workspace.json`.
- **Get the `obsidian://` link of a file from [obsidian_link.py](../scripts/obsidian_link.py).**
  Give the path of the file to the script, and add `--md` for a Markdown link.
  The script finds the vault of the file: the nearest directory above the file that contains a `.obsidian` directory.
  For a file in the workspace, this vault is the root of the workspace.
- **If the script writes a warning that the vault is not in the vault list of Obsidian, tell the user.**
  The link opens only after the user opens the vault in Obsidian one time.

## Locations That You Must Not Use

- **Do not use the scratchpad of the agent.**
  For example, each session of Claude Code has its own scratchpad.
  Rule 7 of [lint_skill.md](../skills/check-skill/scripts/lint_skill.md) stops a `SKILL.md` that uses a scratchpad.
- **Do not use the temporary directory of the system: use the Working Dir.**
  Rule 3 of [lint_skill.md](../skills/check-skill/scripts/lint_skill.md) gives the exceptions, for example a test that must not find the files of the workspace.
- **Do not put the data of a run in the root of the workspace.**
  A file that a run writes there is an untracked file, *but git does not ignore it*.
  Thus, it shows as noise in `git status`.
  Also, if you use `git clean -fd` after a commit, it removes the file, and does not get your approval first.
  At the same time, `git clean -fd` removes all the files of the other runs that are adjacent to it.
- **Do not put the data of a run adjacent to its source.**
  Use the Working Dir for all the working data of a run.

## Directories That These Rules Do Not Control

**The `temp\` directory of an app is a different directory.**
An app can have a `temp\` directory for the data that one of its stages gives to the next stage.
This directory is a part of the app.
The design document of the app tells about it.
These rules do not apply to it.

**Also, `__pycache__` is not a temporary file of a run.**
When you operate a script in its directory, Python makes `__pycache__` as a side effect.
Also, git ignores it.
The removal of `__pycache__` is optional.
