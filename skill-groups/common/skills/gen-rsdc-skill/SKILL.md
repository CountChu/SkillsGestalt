---
name: gen-rsdc-skill
description: >-
  Writes the RSDC design document of the system of programs a skill runs, then makes that skill
  cite it. Given a target skill, it lists the programs the skill's steps run, settles with the user
  which of them form the system and what stays in the skill, has the c4 skill draw the C4 model of
  those programs and settles its names with the user, then writes <SystemName>-RSDC.md in the skill's
  references - from the RSDC template in its assets, with the views of the C4 model, following
  RSDC-Standard.md: the RSDC never names the skill, and the skill cites only the RSDC's
  Specification and reaches the system through its CLI alone. A program checks every document it
  writes - the RSDC alone and against the C4 model, and the skill's citations against the RSDC. A
  繁體中文 twin is the chinese skill's to write. A skill whose steps run no program is refused. Only
  the Structurizr local of the c4 skill is left running; an MD report tells the run.
  Triggers "write an RSDC for this skill", "幫這個 skill 建 RSDC".
---

# TERMINOLOGY

Each skill uses these terms with the same definition.

- **`run step N`** — a selector at the end of a prompt, which identifies one step.
- **Run Number** — the number of one run, `{yymmdd}.{N}`.
  `{N}` is the sequence number of the run of this skill on that date, and it starts at 1.
- **Working Dir** — the directory for one run, which holds all the working data of the run: its step files, its data files and its temporary files.
  In this skill, it is the Checkpoint Dir, and **CONFIGURATION** gives it.
  The skill does not remove it.
- **Checkpoint Dir** — a Working Dir in `checkpoints\` at the root of the workspace.
- **Step file** — the `step_{N}.yaml` in the Working Dir.
  Each step writes its outputs there.
  Thus, a subsequent step reads these outputs, and does not calculate them again.
- **Run record** — the file that records the time and the model of each step of one run.
  The analysis of the efficiency of a skill uses it.
- **MD report** — the Markdown report that a skill writes into the wiki vault, in a folder that has the name of that skill.
  It has the standard header (Skill, Run record, Created, Updated, Prompt) above its sections of results.

# DEDICATED TERMINOLOGY

The terms that only this skill uses.
The glossary owns each definition — a step uses the term rather than restating what it means.

- **target skill** — the skill this run designs for, named on the prompt by its directory name or by the path of its `SKILL.md`.
- **Skill Source** — the target skill's `SKILL.md`: its instructions, never the code of the programs it runs.
  The name is compile-skill's, for the file it compiles, and is kept so that this skill and the Source Scanner call the file by one name.
  Step 10 edits it, and Step 11 corrects its citations and records in it the RSDC it cites.
- **system** — the programs the target skill runs to do its work — Python scripts, deterministic and without an LLM — as Step 4 settles them.
- **system name** — the PascalCase name Step 4 gives the system, such as `StopPriceChecker`.
  It names the RSDC pair.
- **delimitation** — Step 4's decision, confirmed by the user: the system, its name, its stages, its components' role names, its data of each kind, and what stays in the target skill.
  Step 4 keeps it in `step_4.yaml`, and Step 7 reads it back from there.
- **Answers** — the user's replies to what the steps ask during a run: a choice, a confirmation or a correction.
  They are one-run data: the step that asked keeps what an answer decided in its own step file, never the answer itself, and a rerun of that step asks again.
  Only a correction to the delimitation becomes content of the RSDC; every other answer only steers the step that asked.
- **RSDC** — `<system name>-RSDC.md`, in the Skill Source's `references/`: the design of the system.
- **RSDC twin** — `<system name>-RSDC-tw.md`, beside the RSDC: the same design in 繁體中文, line for line.
  It is the `chinese` skill's to write.
  The two together are the **RSDC pair**.
- **upper document** — the Skill Source, which cites the RSDC.
  The RSDC is the lower document, and never names the target skill (MUST FOLLOW).
- **RSDC standard** — `RSDC-Standard.md`: what every RSDC must contain.
- **RSDC template** — this skill's `RSDC-Skill-System-tmp.md`, with its twin `RSDC-Skill-System-tmp-tw.md`: the shape of every RSDC — its chapter and section headings in order, the sections a system may leave out, and the tables and sentences every such RSDC shares — and, in the twin, the wording of those sentences in the RSDC twin, which the `chinese` skill finds through the link the RSDC keeps to the template in its header quote, `> [[RSDC-Skill-System-tmp]]`.
  A step points at it and never restates the section list.
- **stage** — an activity of a dataflow, in the RSDC standard's sense.
  The system's stages are named in the RSDC; the target skill's own Dataflow draws its steps instead (Step 10).
- **step inventory** — the Source Scanner's list of the Skill Source's steps, each with the programs it runs.
  Step 3 keeps it in `step_3.yaml`.
- **target scripts and data** — the target skill's scripts — every program of the step inventory, and every module they load from the workspace — and their data: the inputs the programs read, and the outputs of the target skill's most recent runs.
  The facts of the RSDC are read from them (Steps 4 and 7); this skill never writes them.
- **Source Scanner** — compile-skill's `scan_source.py`, which validates a `SKILL.md` and prints its step inventory.
  This skill runs it and never edits it.
- **RSDC Checker** — the shared `check_rsdc.py`, which gen-rsdc-app and check-rsdc also run: the checks a program can make on the RSDC template against the RSDC standard, on the RSDC alone, on the RSDC pair, and on the Skill Source's citations of the RSDC, reading the shape it checks from the template the RSDC's header quote names.
  It exits `0` when no check failed, `1` when one did, and `2` on a malformed command or an unreadable file.
- **Dependency Checker** — the shared `depends_on.py`: in a document's header quote — the `>` lines at its head, one link to each document it depends on, such as `> [[StopPriceChecker-RSDC]]` — it records after each link that document's fingerprint as it stood when someone last confirmed the one against the other, and later says which have changed since.
  Step 7 records the RSDC template in the RSDC with it, and Step 11 the RSDC in the Skill Source.
- **SKILL twin** — the target skill's `SKILL-tw.md`, when it has one.
  It is the `chinese` skill's to write.
- **Skill README** — the target skill's `README.md`, beside the Skill Source: the parts of the skill that a run does not need, its Dataflow among them.
  Step 10 writes its `## Dataflow`, and writes the whole file from the README template when the target skill has none.
- **README twin** — the target skill's `README-tw.md`, when it has one.
  It is the `chinese` skill's to write.
- **c4 skill** — the shared `c4` skill: it writes the **C4 model** and the **view files** of the programs a skill runs, and leaves Structurizr local running on them.
- **C4 Dir** — `references/c4/` of the target skill, beside the RSDC, where the c4 skill writes the C4 model.
- **C4 model** — `workspace.dsl` in the C4 Dir: the people, the external systems, the containers, the components, the relationships and the views of the programs, each element with its id and the property `source`, the file it comes from.
- **view files** — `views/structurizr-<key>.mmd` in the C4 Dir: one mermaid diagram for each view of the C4 model, which the RSDC embeds unchanged.
- **context names** — the name of each person and each external system in the view `SystemContext` of the C4 model, and of each store in its view `Containers`: Step 6 settles them with the user, and the RSDC's Terminology and Artifact Types use them; the read/write table finds each store by this name.

# CONFIGURATION

The values that this skill uses in a run.

The inputs and tools, which the run reads or runs:

- **Workspace configuration** — the [config.yaml](config.yaml) at the root of the workspace.
- **RSDC standard** — `{skillGroups.common}/references/RSDC-Standard.md`.
- **RSDC template** — [RSDC-Skill-System-tmp.md](assets/RSDC-Skill-System-tmp.md) and its twin [RSDC-Skill-System-tmp-tw.md](assets/RSDC-Skill-System-tmp-tw.md), in `{skillGroups.common}/skills/gen-rsdc-skill/assets/`.
- **Source Scanner** — `{skillGroups.common}/skills/compile-skill/scripts/scan_source.py`.
- **RSDC Checker** — `{skillGroups.common}/scripts/check_rsdc.py`.
- **Dependency Checker** — `{skillGroups.common}/scripts/depends_on.py`.
- **c4 skill** — `{skillGroups.common}/skills/c4/SKILL.md`.
- **structurizr** — the `structurizr` command, which the c4 skill also runs; Step 6 runs it to export the views again.
- **README template** — `{skillGroups.common}/templates/README-tmp.md`.
- **shared report rules** — `{skillGroups.common}/rules/report-md-rules.md` and `{skillGroups.common}/rules/run-data-rules.md`.
- **target scripts and data** — the scripts of the target skill and their data, which Step 4 reads whole.

The working data of a run, which no person and no skill reads after the run:

- **Working Dir** — the Checkpoint Dir, `checkpoints\gen-rsdc-skill\{yymmdd}.{N}\`, holding one step file per step, and the exports of the **C4 model** that the **RSDC Checker** saves in `c4-export\` in Step 9; a `run step N` uses the Working Dir of the run Step 0 finds for it.

The last outputs, which a person, a different skill or a subsequent analysis reads:

- **Run record** — `database\skill-runs\gen-rsdc-skill\{yymmdd}.{N}.yaml`, with the same Run Number as the Working Dir.
- **MD report** — `{wikiDir}/gen-rsdc-skill/gen-rsdc-skill-{target}-{yymmdd}.{N}.md`, written by Step 12 alone, where `{target}` is the target skill's directory name and `{yymmdd}.{N}` is the Run Number, and where `wikiDir` comes from the workspace [config.yaml](config.yaml) (resolved in Step 0) — never hardcode the wiki root.
- **Skill Source** — `{skillGroups[<group>]}/skills/<skill-name>/SKILL.md`, resolved in Step 1.
- **Skill README** — `README.md` beside the Skill Source, resolved in Step 1.
- **RSDC** — `<system name>-RSDC.md`, in the Skill Source's `references/`.
- **C4 model** and **view files** — `references/c4/workspace.dsl` and `references/c4/views/` of the target skill, which the c4 skill writes, and in which Step 6 changes names and removes components.

# MUST FOLLOW

- Run the workflow one step at a time, and show the number of each step.
- **Honor a `run step N` selector**: run Step 0, Step 1 and Step 2 — every run needs the run Step 0 sets up, the files Step 1 locates and the check Step 2 makes — then Step N if it comes later, then Step 12, which writes the MD report, and stop; never another step.
  Step N reads every earlier step's output back from its step file in the Working Dir of the run Step 0 finds; each step the run passes through rewrites its own `step_{N}.yaml` and adds itself to that run's run record, every other step file stays as it was, and Step 12 updates only the sections of the steps that ran.
- **Besides its step files, its run record and its MD report, this skill writes the RSDC, the Skill Source and the Skill README, and in the C4 model only what Step 6 changes** — nothing else, and nothing in 繁體中文.
  The c4 skill it runs writes the C4 Dir and opens Structurizr local on it, which stays running until the user stops it; it is the only thing this skill leaves running.
  The RSDC twin, the SKILL twin and the README twin are the `chinese` skill's to write, never this skill's; a run that changes the RSDC, the Skill Source or the Skill README leaves the twin beside it stale, and the MD report says so.
- **Embed each view as its view file holds it.**
  A diagram drawn or changed by hand is a second copy of the C4 model, and it drifts from the code; a name is changed in the C4 model, and the views are exported again.
- Obey [report-md-rules.md]({skillGroups.common}/rules/report-md-rules.md) for the header and the shape of the MD report.
- Obey [run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md) for the Run Number, the step files, the run record and the Working Dir of a run.
- **`step_{N}.yaml` has exactly one writer: Step N.**
  No other step adds to, edits or deletes it, not even to supersede it; a later step that concludes something writes that into its own file.
- If more than one step writes into a data file, the first step erases the data of the other steps when it runs again.
  For example, a `run step 1` writes the full file again.
  This erases the results of all the subsequent steps, and no message tells you.
- **A step that stops the skill first saves its own `step_{N}.yaml`, with `stopped` saying why, and Step 12 still runs** — once Step 0 has resolved the Working Dir — so that the MD report says where and why the run stopped.
  A run that stops without a word in its report reads as one that never ran.
- **The RSDC standard and the RSDC template decide what an RSDC is; this file decides how one is written.**
  Read the standard and the template whole on every run that writes or reviews an RSDC, never from the memory of an earlier run.
  A step names the part of the standard it follows instead of restating it — a rule copied into this file is a second copy, and the two will drift.
- **Never edit the RSDC standard, the RSDC template, the Source Scanner or the RSDC Checker during a run**, and never to make a check pass.
  A check that seems wrong is reported to the user, and settled in a change of its own.
- **Never change what the target skill or its programs do.**
  This skill writes documents.
  A program that misbehaves, or a step of the Skill Source that contradicts a program, is reported to the user, who decides whether it is fixed — and a fix is a change of its own, not a side effect of a design.
- **The dependency between the two documents runs one way.**
  The Skill Source is the upper document: it cites the RSDC, and the RSDC never names the target skill — not its name, its steps, its `SKILL.md`, its directory, its MD report, its step files, its agent.
  An agent holding only the RSDC must still be able to run the system; a design that names its caller stops being enough on its own, and renaming one of the skill's steps silently falsifies it.
- **The RSDC defines in chapter 2 every name the skill depends on**: the programs it runs and their arguments (CLI), the request it gives, the records it reads back, and the constants it keeps in step (Rule Constants).
  A name the skill needs and the RSDC does not define is one the skill invented, and nothing keeps the two spellings together.
- **The skill cites only chapters 1 and 2 of the RSDC.**
  Design and Coding are the system's inside: a refactor that keeps every contract may rewrite or renumber them, and a citation into them dangles without an error.
  When a step needs something that lives in chapter 3 or 4, that thing is a contract — it moves into chapter 2, and the step cites it there.
  This holds for a skill that runs its system; a skill whose work is to write the programs themselves reads their Design, and is not what this skill is for.
- **The command line is the only interface between the skill and the system.**
  The skill runs each program as `{python} <program> <arguments>` and reads back its exit status, the lines it prints and the records it writes; it never imports a program to call its functions.
  An import ties the skill to the system's inside, which a refactor may rearrange without changing a single argument — breaking the skill without an error.
- **Where the skill keeps the programs is the skill's to say**, under its CONFIGURATION and its Directory Structure — so the RSDC has no Directory Structure section, the one place this skill departs from the RSDC standard.
  An RSDC holding the tree would name the skill's directory, and go stale whenever the skill moved.
- **Before the skill stops, show the paths of the MD report, the run record, the RSDC, the Skill Source and the Skill README.**
  Show only the paths, and do not show their contents.
  Write the paths as Markdown links that open with a click.
  Do not write them as inline code or as plain text.
  - For the **MD report**, use a link with an `obsidian://open?vault={vaultName}&file=<vault-relative-path>` URI.
    The vault is not in this workspace, thus a link target that starts at the workspace cannot find it.
    For example: `[gen-rsdc-skill-check-stop-price-261009.1.md](obsidian://open?vault={vaultName}&file=gen-rsdc-skill/gen-rsdc-skill-check-stop-price-261009.1.md)`.
  - For the **run record**, use a link target that starts at the workspace.
    Use the forward slash as the separator in it.
    For example: `[261009.1.yaml](database/skill-runs/gen-rsdc-skill/261009.1.yaml)`.
  - Do this for each run, and also for a run of only one step.

# Prompt Examples


## Prompt 1

```
/gen-rsdc-skill
check-stop-price
```

## Prompt 2

```
/gen-rsdc-skill
check-stop-price
run step 11
```

## Prompt 3

```
幫 check-stop-price 寫一份 RSDC，並讓這個 skill 引用它
```


# Workflow

## Step 0 - Warmup

- Find `{python}`, the Python of the `.venv` at the root of the workspace.
  It is `.venv/bin/python` on macOS and Linux, and `.venv\Scripts\python.exe` on Windows.
  Run each script of the steps that follow with `{python}`: the Source Scanner imports `PyYAML`.
  Check it with `{python} -c "import yaml"`, and if it is missing, stop and name it.
  Each command runs in a new shell, and a new shell does not use the `.venv` that a different command started.
  If the workspace has no `.venv`, stop.
  Tell the user to make it, as step 3 of forge-setup.md in the `common` skill group tells.

- Read [config.yaml](config.yaml), the configuration file at the root of the workspace, and find these values:
  - **`wikiDir`**: the root of the MD reports.
    The reports of this skill go into `{wikiDir}/gen-rsdc-skill/`.
  - **`vaultName`**: the last part of the path of `wikiDir`.
    It is the name of the Obsidian vault, and the `obsidian://` links use it.
  - **`skillGroups`**: the map from the name of a group to the root of its skills.
    A skill name without a path is `{skillGroups[<group>]}/skills/<skill-name>/SKILL.md`, and the directory of this skill is `{skillGroups.common}/skills/gen-rsdc-skill/`.
    A root with a leading `~` is under the home directory.
  - Replace each `{python}`, `{wikiDir}`, `{vaultName}`, `{skillGroups.common}` and `{skillGroups[<group>]}` in this `SKILL.md` with the value that you found.
    Do this also in the commands and in each link target.
  - If `config.yaml` is missing, or if a necessary key is not in it, stop, and tell the user to supply it.

- This skill calls no API and needs no credential.
  Never prompt for one.

- Before you run the workflow, make sure that the scripts and files that follow are there.
  - `{skillGroups.common}/references/RSDC-Standard.md`
  - `{skillGroups.common}/references/data-types.md`
  - `{skillGroups.common}/templates/README-tmp.md`
  - `{skillGroups.common}/skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md`
  - `{skillGroups.common}/skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp-tw.md`
  - `{skillGroups.common}/scripts/check_rsdc.py`
  - `{skillGroups.common}/skills/compile-skill/scripts/scan_source.py`
  - `{skillGroups.common}/skills/c4/SKILL.md`

- The prompt agrees with one of the examples in **Prompt Examples**.
  Parse it, and find these items:
  - **target skill** (required): the first word after `/gen-rsdc-skill`, on its line or the next, or the skill a plain-language prompt names — a bare skill name, or a path ending in `SKILL.md`.
  - **`run step N`** (optional): a trailing step selector.

- If the target skill is missing, ask the user to type its name or path, and wait for the answer.

- Save the canonical skill invocation, so that the run record can carry it as its `prompt`.

- Find the run, its Working Dir and its MD report:
  - **A whole run** gets the Run Number, as run-data-rules.md tells, and writes the run record of the run.
    Its Working Dir is `checkpoints\gen-rsdc-skill\{yymmdd}.{N}\`, and the path of its MD report carries the target skill and the same Run Number; Step 12 writes the file.
  - **A `run step N`** gets no Run Number of its own: it takes the run with the largest Run Number in `checkpoints\gen-rsdc-skill\` whose `step_0.yaml` names the same target skill, and uses the Working Dir and the MD report of that run.
    It adds the steps it runs to the run record of that run, as run-data-rules.md tells, and keeps the `prompt` of the record: the invocation that started the run.
  - If a `run step N` finds no such run, say so and stop: Step N reads back what an earlier run saved, and no run has.
    Before it stops, it gets a Run Number and writes the run record as a whole run does, so that Step 12 can say why the run stopped.

- Save `step_0.yaml` with:
  - `runNumber`
  - `targetSkill`
  - `runStep`: N, or `null` on a whole run.
  - `checkpointDir`
  - `mdReport`

- Add this step to the run record.

- `step_0.yaml` holds the latest invocation of its run: a `run step N` writes it again.

- Display the target skill, whether this is a whole run or `run step N`, the Run Number and the Working Dir.


## Step 1 - Locate the Skill Source and Its RSDC

- Every run passes through this step, a `run step N` included (MUST FOLLOW).

- Read the target skill back from `step_0.yaml`, and resolve the Skill Source from it: a path ending in `SKILL.md` is taken as it is, and a bare skill name is looked up as `<root>/skills/<name>/SKILL.md` under every `skillGroups` root.
  A name found under more than one root is ambiguous: list the matches and ask which one, never pick the first.

- Confirm the Skill Source exists and its YAML frontmatter parses with a `name` key.
  A file that does not is not a `SKILL.md`: stop, and say which check failed.

- Look in the Skill Source's `references/` for an RSDC — a `*-RSDC.md` without `-tw`:
  - **One**: say so, and display it.
    Whether to rewrite it is asked in Step 7, with the delimitation in view — not before the system has even been settled.
  - **More than one**: list them, and ask which system this run is about.
  - **None**: on a `run step N` with N of 7 or more there is nothing to work from — say so and stop.

- Say whether a SKILL twin, a Skill README and a README twin sit beside the Skill Source, and an RSDC twin beside the RSDC.

- Save `step_1.yaml` with:
  - `skillSource`
  - `rsdc`: its path, or `null` when there is none yet.
  - `skillTwin`: whether it exists.
  - `skillReadme`: its path, or `null` when there is none.
  - `readmeTwin`: whether it exists.
  - `rsdcTwin`: whether it exists.

- Add this step to the run record.

- `step_1.yaml` holds the latest invocation of its run, like `step_0.yaml`: a `run step N` writes it again.

- Display the resolved Skill Source path, the RSDC path or that there is none yet, and whether the SKILL twin, the Skill README, the README twin and the RSDC twin exist.


## Step 2 - Check the RSDC Template Against the Standard

- Every run passes through this step, a `run step N` included (MUST FOLLOW).

- Run the **RSDC Checker** on the RSDC standard.
  It reads the standard's version on the Version line its header quote opens with, and the version the RSDC template and its twin record where they name the standard; it checks that each of the two gives its own version the same way; and it compares the fingerprint they record after each of their links to the standard — `> [[RSDC-Standard]]` and `> [[data-types]]`, in their header quote — with that file's content now.
  - Example: `{python} {skillGroups.common}/scripts/check_rsdc.py --standard "{skillGroups.common}/references/RSDC-Standard.md"`

- Act on its exit status:
  - `0`: the RSDC template and its twin record the standard's version, and its content as it is now; continue.
  - `1`: a version or a fingerprint differs.
    **Stop the skill here**, before any later step reads or writes anything.
    Name what it printed, and say that the RSDC template and its twin — with the RSDC Checker and this file, where the change touches what they check or say — are brought up to the standard first, from the standard's "Changes in This Version", or from its git history where the content changed under the same version, and that their version is then updated and their links to the standard recorded anew with the **Dependency Checker**, in a change of their own (MUST FOLLOW).
  - `2`: a file is missing, records no version, does not link the standard, or records no fingerprint after a link to it.
    Report what it printed, and stop.

- Save `step_2.yaml` with:
  - `standardVersion`
  - `templateVersion`
  - `twinVersion`
  - `pins`: for each file of the standard the template links, the fingerprint the template and its twin record, and the file's fingerprint now
  - `exitStatus`

- Add this step to the run record.

- Display the three versions and each file's fingerprint, recorded and now, and whether they agree.


## Step 3 - Scan the Skill Source

- Run the **Source Scanner** on the Skill Source.
  - Example: `{python} {skillGroups.common}/skills/compile-skill/scripts/scan_source.py --file "{skillGroups.dedi}/skills/check-stop-price/SKILL.md"`

- Act on its exit status:
  - `0`: continue.
  - `2`: the Skill Source has no steps for its Dataflow to draw, and a skill that cites an RSDC draws its steps there.
    **Stop the skill here**: report the reasons it printed, and write no document — the skill is fixed first, in a change of its own.
  - `64`: correct the command or the path, and run it again.

- If no step of the step inventory runs a program, **stop the skill here**: the system is the programs a skill runs, so the target skill has none, and no RSDC is written for it.
  Say so, and write no document.

- Save `step_3.yaml` with:
  - `exitStatus`
  - `stepInventory`: each step's number and title, and the programs it runs, each marked as inside the target skill's directory or not.

- Add this step to the run record.

- Display the step inventory as a table with columns **Step**, **Title** and **Programs**, each program marked as inside the target skill's directory or not.


## Step 4 - Delimit the System

- Read the step inventory back from `step_3.yaml`.

- Read, whole:
  - the Skill Source;
  - the target scripts and data.
    The RSDC describes what the programs do, and only the target scripts and data show that: a rule the Skill Source states and the code does not keep is a disagreement, not a fact.

- Rules that decide the delimitation:
  - **The system is the programs the skill runs to do its work** — deterministic, with no LLM, spending no tokens.
    Whatever needs reading or judgement stays in the skill: reading prose, deciding what a rule written in prose means, writing the MD report.
    A system that read prose would make judgements nobody could repeat, and every run of it would cost tokens.
  - **A program that serves only the skill's own bookkeeping stays with the skill**, even though it is a program.
    One that fingerprints the documents the skill reads, so that the skill knows when it must spend tokens reading them, is the skill's, not the system's.
  - **Rules kept in prose reach the system as copies.**
    When the system needs values written in prose — a plan's floors, a list of styles — the programs carry them as named constants, which the RSDC gives one defined name (StopPriceChecker-RSDC calls them the Rule Copies).
    The system reads only the copies; the prose documents appear in the RSDC only as the cited source of each copy.
    Keeping the copies in step is the skill's: it reads the prose when the prose changes, and at no other time.
  - **Names.**
    The system name is a noun phrase in PascalCase that says what the system does, such as `StopPriceChecker`; the skill calls the RSDC pair `<system name>-RSDC`, since a generic name such as "design document" stops saying which design is meant once a skill cites two.
    A stage is named for its activity — Judge, Back-solve — and a component for its role — Holding Judge — never a stage for its program.
    Inputs the read/write table shows as one row get a group name, such as holding data.
    A source document's own terms keep its spelling, such as `SP 下限`, and an English name given to one carries it once, in brackets.
  - **The skill and its programs may disagree.**
    Where the Skill Source says the programs do what they do not, the RSDC describes the programs, and the disagreement goes to the user; neither side is changed to hide it.

- Decide the **delimitation**:
  1. The programs and modules that form the system, and those that stay with the target skill, each with its reason; and, for each module of the system, whether anything outside the system loads it, which decides whether 2.9 names it or 3.1 alone does.
  2. The system name, and with it the RSDC pair's file names.
  3. The stages, in order, each named for its activity, with the component that performs it and that component's role name.
  4. The inputs, grouped as the Dataflow will draw them; the records; the request and the outcome; the roles outside the system.
  5. The prose documents whose rules the programs carry as copies, if any, and the constants that hold them.
  6. What stays in the target skill: its reading and judgement, its MD report and that report's contract, its step files, and where it keeps its files.
  7. Every disagreement between the Skill Source and the programs, with the file and line of each side.

- Display the delimitation as a **Delimitation table** with columns **Item**, **Decision** and **Why**, followed by the disagreements.
  Then ask the user to confirm or correct it, and take the delimitation from the **Answers**.
  Write nothing until it is confirmed; apply a correction, and display the table again.

- Save `step_4.yaml` with:
  - `delimitation`: the seven decisions as confirmed.
  - `corrections`: the changes the user made before confirming.
  - `disagreements`

- Add this step to the run record.


## Step 5 - Have c4 Draw the C4 Model

- Read the Skill Source back from `step_1.yaml`: the c4 skill reads the directory that holds it.

- Run the **c4 skill** on the directory of the Skill Source, handing it the path:

  ```
  /c4
  {skillGroups.dedi}/skills/check-stop-price
  ```

  - It writes the C4 model and the view files in the C4 Dir, and shows the URL of Structurizr local and the PID of its server, which stays running until the user stops it.
  - Pass each question it asks to the user.
- Do not change the C4 model or the view files while the c4 skill runs.
  If it stops before its last step, **stop the skill here**, and say what it reported.

- Save `step_5.yaml` with:
  - `c4Run`: the Run Number of the run of the c4 skill, and the path of its run record.
  - `c4Model`: its path.
  - `viewFiles`: their directory.
  - `views`: the key and the file of each view it exported.
  - `deployment`: where the deployment comes from.
  - `structurizr`: the URL of Structurizr local and the PID of its server, or that it did not open.

- Add this step to the run record.

- Display the C4 model path, the number of views, and the URL and the PID of Structurizr local.


## Step 6 - Match the Context Names

- Read the delimitation back from `step_4.yaml`, and the C4 model from `step_5.yaml`.

- Read the C4 model: each person and each external system that the view `SystemContext` shows, and each store that the view `Containers` shows, with its id, its name and its `source`; and each component, with its `source`.

- If the RSDC exists, as `step_1.yaml` gives it, read the name its Terminology and Artifact Types give each person and each external system.
  Read only these names: Step 7 writes the rest of the RSDC again.

- Display a **Names table**, one row for each person, each external system and each store: its id, its name in the C4 model, its name in the delimitation — a role outside the system or an input — or `—`, its name in the RSDC or `—`, and its `source`.
  Then ask the user to keep each name of the C4 model, or to give a different one; where the names differ, offer each of them.

- The c4 skill draws every program the target skill runs, and the delimitation can keep some of them with the skill.
  Display each component whose `source` is a program or a module that the delimitation keeps with the target skill, and ask the user to confirm that it is removed from the C4 model.
  Say that the next run of the c4 skill draws it again, and that this step removes it again.

- Change the C4 model:
  - Give the software system the system name of the delimitation, and a description that does not name the target skill.
    The c4 skill names the software system after the directory of the skill, and every view embeds that name, so an RSDC that embeds them would name the target skill (MUST FOLLOW).
    Do not ask the user: the system name was confirmed in Step 4.
  - For each name the user changes, change only the name of that element: keep its id, its description and its `source`.
    The c4 skill keeps the name of each element when it updates the model, so the next run keeps this name.
  - For each component the user confirms, remove it and each relationship that names it.
  - Then, in the C4 Dir, validate the C4 model, remove each `.mmd` file in the view files, and export the views again, as the c4 skill exports them:
    - Example: `structurizr validate -workspace workspace.dsl`
    - Example: `structurizr export -workspace workspace.dsl -format mermaid -output views`
  - If the validation fails, put back the C4 model as Step 5 left it, show the errors, and **stop the skill here**.
  - When the software system already has the system name, and the user changes no name and removes no component, write nothing into the C4 Dir.

- Save `step_6.yaml` with:
  - `contextNames`: each person and external system, with its id, its name in the C4 model as Step 5 left it, its name in the delimitation and in the RSDC, or `null`, the name the user settled, and whether it changed.
  - `systemName`: the name the software system had, and the system name it was given, or that it had it already.
  - `removed`: each component removed, with its id and its `source`.
  - `exported`: true when the views were exported again.

- Add this step to the run record.

- Display the names as settled, the components removed, and whether the views were exported again.


## Step 7 - Write the RSDC

- Read the delimitation back from `step_4.yaml`, the C4 model and the view files from `step_5.yaml`, and the context names from `step_6.yaml`.

- Read the RSDC standard and the RSDC template, whole.

- If the RSDC exists, display its path and line count, and ask whether to rewrite it — with the Delimitation table in view, so the answer is given knowing what would replace it.
  A refusal ends the run, with no RSDC written.
  A rewrite replaces the whole file.

- Write the RSDC in the Skill Source's `references/`, starting from the RSDC template:
  - The shape is the template's: copy it, fill every `{PLACEHOLDER}`, delete its template block and every other line that opens with `>` but the links to the standard — and under them add the link to the RSDC template itself, `> [[RSDC-Skill-System-tmp]]` — repeat a block for each stage, record or program the system has, and leave out only a section marked **Optional**, numbering on the sections after it.
    Every section it carries is written, in its order, and none it does not: a section invented in one RSDC is one the next will not have, and a section skipped is one a reader will look for.
  - What each section holds is the RSDC standard's, with the template's instructions under each section.
  - Every name is taken verbatim from the delimitation, and each person and each external system is named as Step 6 settled it, in Terminology and Artifact Types: the view `SystemContext` shows these names.
  - Embed each view from its file in the view files, unchanged, in the mermaid block the template gives it: the view `SystemContext` in System Context, the view `Containers` in Containers, and in Components one subsection for each container with components, with each of its Component views.
    Copy the content of `views/structurizr-<key>.mmd`; do not draw a diagram, and do not change one.
  - In Core Component Responsibilities, give each component the files of its `source` in the C4 model and the Component view that draws it; in Execution Flow, give each command of the CLI the key of its dynamic view in the C4 model.
  - Every fact comes from the target scripts and data: each behaviour stated is one read in the code, and each Verification Obligation marked observed names the runs and the counts it was observed on, counted now on the outputs Step 4 read.

- Rules that apply to everything written in this step:
  - Never name the target skill, its steps or its paths (MUST FOLLOW).
  - Chapter 1 is written in plain words — no file, program, artifact or term of chapter 2: it says "a copy of the plan's rules" where 2.1 names the Rule Copies.
    A term borrowed early is a forward reference, and chapter 1 stops reading on its own.
  - When the target scripts and data do not settle a fact, say so in the RSDC — as a known gap, or a claim *not verified* — rather than guessing it.

- Write the file as UTF-8 without a byte-order mark, with the file-creation tool.

- Record the RSDC template on its line of the RSDC's header quote with the **Dependency Checker**, passing the workspace `config.yaml`, through which an RSDC kept in another workspace finds the template.
  Through that line the `chinese` skill copies every sentence the RSDC shares with the template from the template's twin, and a later check can tell when the template changed.
  - Example: `{python} {skillGroups.common}/scripts/depends_on.py record "{skillGroups.dedi}/skills/check-stop-price/references/StopPriceChecker-RSDC.md" --target "[[RSDC-Skill-System-tmp]]" --config config.yaml`

- Save `step_7.yaml` with:
  - `rsdc`: its path.
  - `lines`
  - `outcome`: `new` when this run wrote the first RSDC, `rewritten` when it replaced one, or `refused` when the user kept the existing one.
  - `templateRecorded`: the fingerprint and date recorded after the link to the RSDC template — absent when the user kept the existing RSDC.
  - `views`: the key of each view embedded, with its section — absent when the user kept the existing RSDC.

- Add this step to the run record.

- Display the RSDC path and its line count, whether it is new, rewritten or kept, and the template fingerprint recorded.


## Step 8 - Review the RSDC

- Read the RSDC section by section, collecting:
  - every repetition, sorted into three classes: **A**, one rule in three or more places, kept in the one section that owns it — Invariants, when every stage must obey it — while the others cite it or drop it; **B**, two near-verbatim copies, of which one is kept; **C**, small repeats — a definition or a reason given twice, an example tied to today's values.
    What the RSDC standard asks to point back — the goals table, the capability table, the verification table, the vision against the goals — is not repetition;
  - every rule that does not say what breaks when it is broken;
  - every goal of 1.4 whose row in the goals table names nothing that actually carries it;
  - every rule of chapter 2 that says what something looks like rather than what it must do — the RSDC standard's test;
  - every contradiction.

- Display the findings as one numbered list per class — A, B, C and contradictions — each item naming its sections and the change proposed.
  Then ask which to apply, by class or by number, recommending A and B, and apply the ones that the **Answers** name.
  A contradiction is a defect and is fixed in any case.

- Apply the chosen changes to the RSDC.
  Where a change moves a rule, update every citation of it, its row of the goals table and its row of the Verification Obligations along with it.

- Save `step_8.yaml` with:
  - `findings`: each class's numbered items, each with the sections it names and the change proposed.
  - `applied`: the items the user chose, and every contradiction.
  - `lines`

- Add this step to the run record.

- Display how many changes were made, and the new line count.


## Step 9 - Check the RSDC

- Run the **RSDC Checker** on the RSDC, with the target skill's name and the C4 model.
  With `--c4`, it also compares the files and the views of the components, and the dynamic views of Execution Flow, with the C4 model.
  With `--work-dir`, the exports of the C4 model that it compares stay in `c4-export/` of the Working Dir.
  It reads the shape from the template the RSDC's header quote names — the link Step 7 recorded.
  - Example: `{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "{skillGroups.dedi}/skills/check-stop-price/references/StopPriceChecker-RSDC.md" --skill-name check-stop-price --c4 "{skillGroups.dedi}/skills/check-stop-price/references/c4/workspace.dsl" --work-dir "checkpoints/gen-rsdc-skill/{yymmdd}.{N}"`

- It prints one line per check — `[PASS]`, `[FAIL]` or `[WARN]` — and a verdict.

- Act on its exit status:
  - `0`: continue.
  - `1`: correct the RSDC for each `[FAIL]`, and run this step again until it passes.
  - `2`: correct the command or the path, and run it again.

- Read every `[WARN]`: correct a real defect; leave a false alarm, and say why it stays.

- Save `step_9.yaml` with:
  - `verdict`
  - `runs`: how many times the checker ran before it passed.
  - `warningsLeft`: each with the reason it stays.

- Add this step to the run record.

- Display the verdict line, and each warning left with the reason it stays.


## Step 10 - Make the Skill Cite the RSDC

- Read the Skill Source whole, the Skill README when it exists, chapters 1 and 2 of the RSDC, and the README template, `{skillGroups.common}/templates/README-tmp.md`.

- Edit the Skill Source part by part.
  Everything the system now owns leaves it, replaced by a citation; what the skill keeps, it states once:
  - **description**: names the system and `<system name>-RSDC` in one sentence, with no rule value — nothing updates the description when a value changes, so a value written there goes stale.
  - **Header quote**: one line directly under the frontmatter, `> [[<system name>-RSDC]]`, declaring the RSDC as what the skill depends on — Step 11 records the RSDC's fingerprint after it.
  - **DEDICATED TERMINOLOGY**: `<system name>-RSDC`, the RSDC pair in the skill's `references/`, and what it specifies; `<system name>`, the system, whose programs spend no tokens; RSDC, its four chapters, cited by number and heading — `§2.8 *Presentation Contract*`, or a subsection by its own heading, `§2.7 *The Verdict*`; stage — an activity of the system, as `§2.4 *Dataflow*` names it; the skill's own Dataflow draws steps, not stages; and each domain term the RSDC defines, in one sentence with the section it comes from and never more — a restatement drifts.
  - **CONFIGURATION**: the RSDC as a link, and its twin beside it when it exists — a link to a twin not yet written is one the Step 11 script fails; the C4 model, `references/c4/workspace.dsl`, as a link; each program's path; every location the programs are given.
  - **Directory Structure**, a `# Directory Structure` section after CONFIGURATION: a tree of the skill's files, the programs, the RSDC with its twin when there is one, the C4 Dir with its `workspace.dsl` and `views/`, and the data of a run, each path as CONFIGURATION gives it, with a note on any placement that carries weight.
  - **MUST FOLLOW** gains four rules: tokens are spent in the skill, never in the system — never do by reading what a program does; `<system name>-RSDC` is the source of record for the system — a step names the section it builds against, and where the two disagree the RSDC wins and the disagreement is reported rather than resolved in the run; `<system name>-RSDC` is never edited during a run — a change to the system is made deliberately, to both halves of the pair under the same number; and `<system name>-RSDC` never names the skill — the names the skill depends on are defined in its chapter 2, the skill cites none of its chapters 3 and 4, and where the programs are kept is stated under CONFIGURATION and Directory Structure.
  - **Dataflow**: never a section of the Skill Source, because each run reads all of it, and a run does not need the Dataflow.
    It is the `## Dataflow` of the Skill README, and a `# Dataflow` that the Skill Source still has moves there.
    It is drawn as the README template's `## Dataflow` is: one diagram of the Workflow's steps and the data each reads and writes, with its legend, and no table or prose beside it — the steps already say what each one reads and writes.
    A step that runs a program of the system is the double-edged box, `[["…"]]`, that [DFD.md]({skillGroups.common}/references/DFD.md) gives, never drawn open: its inside is the system's, and the legend cites `§2.4 *Dataflow*` for it — redrawn here, it would be a second copy of the RSDC's Dataflow, and the two would drift.
    Its arrows are what the step hands the program, the records the program writes, and the step's own step file: the program writes only its records, and the step only its step file.
  - **Report Contract**, a `# Report Contract` section with `## Presentation Contract` and `## Presentation Form`, when the skill writes an MD report.
    The report is the skill's, so its contract lives here and not in the RSDC; it keeps plain everything the RSDC's Presentation Contract says, and the step that writes the report reads this contract, not the RSDC.
  - **Workflow**: a step that runs a program gives its full command — `{python} <program>` with every argument the CLI sets — and what to do on each exit status.

- When the target skill has no Skill README, write it from the README template: its Dataflow, its Step Purposes, its Files Each Step Uses, When the Skill Is Changed and Tracked Dependencies.
  Move into it each part of the Skill Source that a run does not need — a `# Dataflow` or `# Steps at a Glance` section, the Purpose of a step, the paragraph that introduces the Purposes, and a bold sentence that answers the scripted-versus-not rule — and delete that part from the Skill Source.
  Then record its header quote with the **Dependency Checker**.
  - Example: `{python} {skillGroups.common}/scripts/depends_on.py record "{skillGroups.dedi}/skills/check-stop-price/README.md"`

- When the Skill README exists, change only its `## Dataflow`.

- These rules apply to each edit:
  - Cite only chapters 1 and 2 of the RSDC, by number and heading — `§2.7 *Derivation Rules*`, or a subsection by its own heading, `§2.7 *The Verdict*`.
  - Keep what the target skill does: the same steps, commands, outputs and order.
    A contradiction between the Skill Source and the programs found here is shown to the user before anything changes because of it.
  - Keep the Skill Source's own conventions: its glossary's form, its path style, the wording of its shared sections.

- Then review the Skill Source section by section for repetition, sorting the findings into A, B and C as Step 8 does — where a contract a step must read on its own, such as the Report Contract, is not repetition: display the findings, ask which to apply, and apply the ones that the **Answers** name.

- Save `step_10.yaml` with:
  - `changes`: what changed in each part of the Skill Source and of the Skill README.
  - `readmeWritten`: true when this step wrote the Skill README whole.
  - `findings`: the repetition findings.
  - `applied`: the findings applied.

- Add this step to the run record.

- Display the paths of the Skill Source and the Skill README, and what changed, part by part.


## Step 11 - Check the Skill's Citations

- Run the **Source Scanner** on the Skill Source, as Step 3 does.
  It must exit `0`.
  Its step inventory must also list the steps of the step inventory in `step_3.yaml`; a step that changed without the user's agreement is put back.

- Run the **RSDC Checker** on the RSDC and the Skill Source.
  It reads the Dataflow of the skill from the Skill README beside the Skill Source, and fails a `# Dataflow` that the Skill Source still has.
  - Example: `{python} {skillGroups.common}/scripts/check_rsdc.py --rsdc "{skillGroups.dedi}/skills/check-stop-price/references/StopPriceChecker-RSDC.md" --skill "{skillGroups.dedi}/skills/check-stop-price/SKILL.md"`

- Act on its exit status:
  - `0`: record the RSDC on its line of the Skill Source's header quote with the **Dependency Checker** — the sections of it the skill cites, as they are now — so that a later check can tell when one of them changes; then continue.
    - Example: `{python} {skillGroups.common}/scripts/depends_on.py record "{skillGroups.dedi}/skills/check-stop-price/SKILL.md" --target "[[StopPriceChecker-RSDC]]" --cited`
  - `1`: correct the Skill Source or the Skill README for each `[FAIL]`, and run this step again until it passes.
    When the skill needs a name the RSDC does not define, the RSDC lacks a contract: add it to chapter 2 of the RSDC, and run the Step 9 script again as well.
  - `2`: correct the command or the paths, and run it again.

- Save `step_11.yaml` with:
  - `scannerVerdict`
  - `inventoryMatches`
  - `checkerVerdict`
  - `runs`
  - `contractsAdded`: the names added to chapter 2 of the RSDC, if any.
  - `dependencyRecorded`: the fingerprint recorded in the Skill Source, and its date.

- Add this step to the run record.

- Display both verdicts, the fingerprint recorded, and the contracts added, if any.


## Step 12 - Write the MD Report

- Every run ends with this step, a `run step N` and a run a step has stopped included (MUST FOLLOW), once Step 0 has found the run.

- **A whole run** reads every `step_{N}.yaml` in the Working Dir, and writes the MD report whole.

- **A `run step N`** reads the step files of the steps this invocation ran — Steps 0, 1, 2 and N — and the MD report of the run.
  It updates only the sections of those steps and the **Twins** section, and keeps every other section, and the Created and the Prompt of the header, as they are.
  The run record tells which invocation ran each step.
  If the MD report is not there, it writes the report whole, as a whole run does.

- The MD report is written as [report-md-rules.md]({skillGroups.common}/rules/report-md-rules.md) gives it, titled `RSDC for <target skill>`: the header, with the path of the run record as its Checkpoint and the `prompt` of the run record as its Prompt, then one section per step file, in step order, each written from that file alone, and a last section on the twins:
  - **Run** (`step_0.yaml`): the target skill, whether this was a whole run or `run step N`, the Run Number and the Working Dir.
  - **Target Skill** (`step_1.yaml`): the Skill Source path, the RSDC path or that there is none yet, and whether the SKILL twin, the Skill README, the README twin and the RSDC twin exist.
  - **Template and Standard** (`step_2.yaml`): the three versions and each file's fingerprint, recorded and now, and whether they agree.
  - **Step Inventory** (`step_3.yaml`): a table with columns **Step**, **Title** and **Programs**, each program marked as inside the target skill's directory or not.
  - **Delimitation** (`step_4.yaml`): the Delimitation table as confirmed, followed by the disagreements.
  - **C4 Model** (`step_5.yaml`): the C4 model path, the Run Number of the run of the c4 skill, where the deployment comes from, the views, and the URL and the PID of Structurizr local, with `kill <pid>`, which stops it, or `Stop-Process -Id <pid>` on Windows.
  - **Context Names** (`step_6.yaml`): the Names table as settled, the name the software system was given, the components removed, and whether the views were exported again.
  - **RSDC** (`step_7.yaml`): its path and line count, whether it is new, rewritten or kept, and the views embedded.
  - **Review** (`step_8.yaml`): the findings, one numbered list per class, each item marked applied or not, and the new line count.
  - **RSDC Check** (`step_9.yaml`): the verdict line, and each warning left with the reason it stays.
  - **Skill Source** (`step_10.yaml`): its path and the path of the Skill README, whether the Skill README was written whole, what changed part by part, and the repetition findings, each marked applied or not.
  - **Citation Check** (`step_11.yaml`): both verdicts, the fingerprint recorded, and the contracts added, if any.
  - **Twins**: each twin `step_1.yaml` found, and whether this run changed what it translates — the RSDC for the RSDC twin, the Skill Source for the SKILL twin, the Skill README for the README twin — which leaves it stale for the `chinese` skill to refresh.

- A step whose file holds `stopped` gets its section all the same, saying why; a step with no file in the Working Dir gets no section.

- Save `step_12.yaml` with:
  - `mdReport`: its path.
  - `sections`: the sections written or updated.

- Add this step to the run record, and write its `result`, as run-data-rules.md tells: `completed`, or `stopped`, with `stopped_at` naming the step that stopped the skill.

- Close with the paths of the MD report, the run record, the RSDC, the Skill Source and the Skill README as clickable Markdown links (MUST FOLLOW), name each twin this run left stale, and give the URL and the PID of the Structurizr local left running.
