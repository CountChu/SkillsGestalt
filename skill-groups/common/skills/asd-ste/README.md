# asd-ste

> [DFD.md](../../references/DFD.md)  `2026-11-26`  `9ecd108c28ef`
> [us-spelling.json](../../references/us-spelling.json)  `2026-10-13`  `8871984ff0d8`
> [md-style.md](../../rules/md-style.md)  `2026-11-29`  `09d3f11aa502`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-11-29`  `3896781eec79`
> [run-data-rules.md](../../rules/run-data-rules.md)  `2026-11-29`  `d13d8c3e4c77`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-11-28`  `ac5c25d06a01`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-11-28`  `d286787c0562`
> [depends_on.py](../../scripts/depends_on.py)  `2026-11-27`  `f23b227b0429`
> [chinese/SKILL.md](../chinese/SKILL.md)  `2026-11-28`  `b9bf318ac24f`

This README.md tells about the parts of the asd-ste skill, and about the files that its [SKILL.md](SKILL.md) depends on.
Each time a skill runs, it reads all of its SKILL.md.
Thus, the parts that a run does not need are in this README.md.
SKILL.md does not have a link to this README.md, thus no run reads it.

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.
[skill-writing.md](../../rules/skill-writing.md) tells how to write the steps of a skill.

The paths in the diagrams are short: `asd-ste/` is `skill-groups/common/skills/asd-ste/`, `common/` is `skill-groups/common/`, and `external/` is at the workspace root.
`<name>.md` is the file a run rewrites, and the draft is its rewrite, at the path the draft tool gives beside it.
`checkpoints/asd-ste/{yymmdd}.{N}/`, also at the workspace root, is the Working Dir of one run, its Checkpoint Dir, named by its Run Number: it holds the step files, `step_0.yaml` to `step_7.yaml`, the files Steps 1, 3 and 6 write, and the `recheck/` of the draft tool.
The run record of the run, `database/skill-runs/asd-ste/{yymmdd}.{N}.yaml`, is not drawn: each step updates it.

# Overview

The asd-ste skill writes one English Markdown file again in ASD-STE100 Simplified Technical English (STE), as a draft adjacent to it.
Use it when a reference, a rule or a template must be in STE.
The user examines the draft on a review page, and when the user approves it, the draft replaces the file.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.
The table also gives the task of each step, and the data that it reads and writes:

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | finds the source file and starts the run | config.yaml, the source file | step_0.yaml, the run record |
| Step 1 - Inventory the Source | lists the kept spans and the STE findings of the source file | the source file | step_1-inventory.txt, step_1-findings.json |
| Step 2 - Rewrite in STE | writes the draft in STE | ste-rules.md, the source file, the inventory | the draft |
| Step 3 - STE Check | compares the draft with the source file, and records the two STE links | the source file, the draft | step_3-check.txt, step_3-findings.json, the header quote of the draft |
| Step 4 - Offer to Commit | commits the draft on the user's yes | step_3.yaml | a commit |
| Step 5 - Offer the TW Twin | has the chinese skill write the TW twin of the draft | the draft | the TW twin of the draft |
| Step 6 - Build the Review Page | builds the review page and starts the review server | the four files, step_2.yaml, step_3.yaml | step_6-notes.html, step_6-review.html |
| Step 7 - Replace the Source | puts the approved draft in the place of the source file, and records it again in each dependent | the draft and its TW twin, the dependents | the source file and its TW twin, the dependents |

The files in the directory of the skill that a step uses, other than SKILL.md:

- `scripts/check_ste.py` — the STE check
- `scripts/draft.py` — the paths of a run, the replacement of the source file and the list of the dependents
- `scripts/make_review.py` — the review page
- `scripts/review_server.js` — the review server, which keeps the review statuses
- `scripts/convert_spec.py` — the STE dictionary from the STE specification, for maintenance only
- `references/ste-rules.md` — the STE rules digest
- `references/ste-dictionary.json` — the STE dictionary
- `references/ste-custom.md` — the project-approved words and the project rules
- `references/ReviewPage-RSDC.md` — the design of the review page and the review server

"Step Purposes" gives the cause of each step, and "Files Each Step Uses" gives each file that each step uses.

# When the Skill Runs

## Dataflow

This section shows how a run changes its prompt into its outputs.
It shows each step of the Workflow in [SKILL.md](SKILL.md), and the data that each step reads and writes.
It is a DFD in the notation of [DFD.md](../../references/DFD.md).
The steps of SKILL.md tell which data each step reads and writes, and the diagram shows this data.
Thus, the diagram immediately shows a record with more than one writer, and data that has no source.
It also shows a step that reads the data that a subsequent step writes.

The name of each step is the same as its heading, with its number.
Thus, the person or the agent that reads the document knows which step a box identifies.
The diagram shows only the data that a step reads or writes when it runs.
It does not show a document that a step only refers to.

```mermaid
flowchart TB
    USER{{"User"}}
    PROMPT>"Prompt"]
    ANSWERS>"Answers"]
    CONFIG[/"config.yaml"/]
    SRC[("source file")]
    SRCTW[("TW twin of the source file")]
    RULES[/"STE rules digest"/]
    DICT[/"STE dictionary"/]
    CUSTOM[/"project-approved words and rules"/]
    SPELL[/"US spelling list"/]
    SPEC[/"STE specification"/]
    KEEP[/"keep-English list"/]
    RESULT>"Check result"]
    RES7>"Replacement result"]
    RSTAT>"Review statuses"]
    CK0[("Step file: step_0.yaml")]
    CK1[("Step file: step_1.yaml")]
    CK2[("Step file: step_2.yaml")]
    CK3[("Step file: step_3.yaml")]
    CK4[("Step file: step_4.yaml")]
    CK5[("Step file: step_5.yaml")]
    CK6[("Step file: step_6.yaml")]
    CK7[("Step file: step_7.yaml")]
    INVT[("step_1-inventory.txt")]
    F1[("step_1-findings.json")]
    CHKT[("step_3-check.txt")]
    F3[("step_3-findings.json")]
    STE[("draft")]
    GIT[("git history")]
    TWIN[("TW twin of the draft")]
    NOTES[("step_6-notes.html")]
    PAGE[("step_6-review.html")]
    STATUS[("step_6-status.json")]
    DEPS[("header quotes of the dependents")]

    USER --> PROMPT
    USER --> ANSWERS
    PROMPT --> S0(["Step 0 - Warmup"])
    ANSWERS --> S0
    CONFIG --> S0
    SRC --> S0
    S0 --> CK0
    CK0 --> S1(["Step 1 - Inventory the Source"])
    SRC --> S1
    DICT --> S1
    S1 --> INVT
    S1 <--> F1
    S1 --> CK1
    CK0 --> S2(["Step 2 - Rewrite in STE"])
    CK1 --> S2
    SRC --> S2
    RULES --> S2
    ANSWERS --> S2
    S2 --> STE
    S2 --> CK2
    CK0 --> S3(["Step 3 - STE Check"])
    SRC --> S3
    DICT --> S3
    SPEC --> S3
    S3 <--> STE
    S3 --> CHKT
    S3 <--> F3
    S3 --> CK3
    S3 --> RESULT
    CK0 --> S4(["Step 4 - Offer to Commit"])
    CK3 --> S4
    ANSWERS --> S4
    STE --> S4
    S4 <--> GIT
    S4 --> CK4
    CK0 --> S5(["Step 5 - Offer the TW Twin"])
    CK3 --> S5
    ANSWERS --> S5
    STE --> S5
    S5 --> TWIN
    S5 <--> GIT
    S5 --> CK5
    CK0 --> S6(["Step 6 - Build the Review Page"])
    CK2 --> S6
    CK3 --> S6
    SRC --> S6
    SRCTW --> S6
    STE --> S6
    TWIN --> S6
    S6 <--> NOTES
    S6 --> PAGE
    S6 --> CK6
    USER --> RSTAT
    RSTAT --> S6
    S6 <--> STATUS
    RESULT --> USER
    STE --> USER
    PAGE --> USER
    CUSTOM --> S1
    CUSTOM --> S3
    SPELL --> S1
    SPELL --> S3
    CK0 --> S7(["Step 7 - Replace the Source"])
    CK3 --> S7
    CK6 --> S7
    ANSWERS --> S7
    CONFIG --> S7
    S7 <--> STE
    S7 <--> TWIN
    S7 <--> SRC
    S7 <--> SRCTW
    GIT --> S7
    S7 <--> DEPS
    DICT --> S7
    CUSTOM --> S7
    SPELL --> S7
    KEEP --> S7
    S7 --> RES7
    RES7 --> USER
    S7 --> CK7
    INVT --> S2
    CUSTOM --> S6
    CONFIG --> S3

    linkStyle 0,2,3,6,8,9,10,11,12,15,17,18,19,22,23,24,25,26,27,31,32,33,34,37,38,39,40,41,43,44,45,46,47,48,49,50,51,52,53,54,58,59,60,61,65,67,68,69,70,72,79 stroke:#2563eb,stroke-width:2.5px
```

How to read the diagram:

- A parallelogram is an external input: `config.yaml`, the STE rules digest, the STE dictionary, the project-approved words and the project rules, the US spelling list, the keep-English list and the STE specification — none of which any step writes.
  A flag is one-run data: the prompt and the Answers, the check result Step 3 prints, the review statuses the user sets on the review page, and the replacement result Step 7 prints.
  A cylinder is a record: the source file and its TW twin, which only Step 7 writes; the draft and its TW twin; each step's step file; the seven files Steps 1, 3 and 6 write in the Working Dir; the git history; and the header quotes of the dependents.
  A rounded box is a step.
- A hexagon is a role outside the skill: the user, who supplies the prompt, the Answers and the review statuses, and reads the check result, the draft, the review page and the replacement result.
- A solid arrow moves data, in the direction in which the data moves.
  A two-headed arrow is data that one step reads and also writes.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  All the other arrows are black.
  The prompt goes into the run record, and the Answers into the step files; the source file's skeleton, the dictionary's replacements, the project-approved words a file uses and the American spelling of each British one go into the findings files; so their arrows are blue.
  The source file reaches the draft through Step 2, which says it again in STE, and the STE specification reaches it through Step 3, which records its fingerprint in the header quote — as it records that of ste-custom.md.
  Step 6 builds the review page from the source file, the draft, their TW twins, the statements kept in source wording in `step_2.yaml`, the warnings left in `step_3.yaml` and the review notes it writes, so each of those arrows is blue.
  The review statuses go into `step_6-status.json` through the review server Step 6 starts, and the review builder puts them on the page it builds next, so their arrows are blue as well.
  Step 7 puts the draft and its TW twin in the place of the source file and its TW twin, records the source file again in the header quotes of the dependents, and saves the user's answer in `step_7.yaml`, so those arrows are blue too.
  Data that only steers how a step works, such as `config.yaml`, the paths in `step_0.yaml`, the inventory, the verdict in `step_3.yaml`, the review page that `step_6.yaml` names, the change that Step 7 reads from the git history, the STE rules digest, or the source file that Step 3 only compares against, stays black even when that step writes a record.
- Each step writes its own step file, so the diagram draws one record for each, each with one writer.
  Each run has its own Working Dir, so a run never mixes its step files with an earlier run's.
  Under `run step N`, Step N reads `step_0.yaml`, and the step files of the steps before it, from the newest run of the source file, which the draft tool's `runs` finds: the arrows from the step files into Steps 1 to 7.
- Some records are edited in turn.
  Step 2 writes the draft whole and Step 3 corrects it, reading what it corrects; re-running Step 2 overwrites Step 3's corrections, so Step 2 asks before it overwrites a file that exists.
  Steps 1 and 3 each write a findings file through `check_ste.py`, and read it back to save its name and its verdict in their step file.
  Step 4 and Step 5 each add a commit to the git history as earlier runs and the user left it.
  Step 6 writes the review notes, and its review builder reads them back to build the review page.
  The review server that Step 6 starts writes `step_6-status.json` at each review status the user sets, after the run has ended, and the review builder reads it back when Step 6 runs again.
  A run that has no `step_6-status.json` of its own starts from that of the newest earlier run of the same source file, read from that run's Working Dir: the diagram draws the two as one record.
  Outside any run, `draft.py recheck` writes Step 3's files and `step_3.yaml` again in the newest run of a draft's source file, as Step 3 does.
  Step 7 reads the draft and its TW twin as Steps 2, 3 and 5 left them, writes them into the place of the source file and its TW twin, and deletes them.
- The source file and its TW twin were there before the run: every step before Step 7 reads them as it found them, and Step 7, their one writer, reads what it wrote to check it.
  Step 7 also reads each dependent's header quote, as the run found it, before it records the source file there again.

## Step Purposes

Each step, with the same name as its heading in SKILL.md, and its Purpose: the cause to have this step.

- Step 0 - Warmup
  Pin down which file is rewritten and where its draft goes before anything is written — a run that guesses rewrites the wrong `DFD.md`, and nothing later in the workflow would notice.
- Step 1 - Inventory the Source
  Settle, from the whole file at once, what must reach the draft unchanged and where the prose breaks STE — decided sentence by sentence while rewriting, a heading gets reworded in one section and an identifier "simplified" in the next.
  It is also the last point at which a source that is not English, or one whose kept spans break STE, can be turned away before a rewrite that could only copy them.
- Step 2 - Rewrite in STE
  Produce the rewrite — the one part of this workflow that is a judgement about meaning rather than a comparison of text, and the reason the skill exists.
- Step 3 - STE Check
  Prove that the rewrite kept the source file's skeleton and keeps every rule a program can measure — a rewrite that lost a fenced line, a placeholder or a link still reads well, and only a comparison with the source file catches it.
- Step 4 - Offer to Commit
  Give the draft a commit of its own — the `chinese` skill updates a twin in place only against a source that git holds, and a commit made without asking would carry the user's unfinished edits along with it.
- Step 5 - Offer the TW Twin
  Let the user have the draft in 繁體中文 as well without making it the default — a twin is one more file that every later edit must touch, so it is written only on a yes.
- Step 6 - Build the Review Page
  Put the source file beside every sentence of the draft for the user who must approve it — the STE check proves the skeleton and the measured rules, but whether a rewritten statement still claims what its source claimed is for a reader to judge, and a reader who compares four files by hand misses the sentence that moved.
- Step 7 - Replace the Source
  Change the source file only once the user has approved the draft, and in one move with everything that depends on it — a replacement done by hand forgets the TW twin, leaves the draft behind, or leaves a document in another workspace recording a file that no longer says what it read.

## Files Each Step Uses

This README.md tells one time how the skill obeys the "scripted-versus-not" rule of skill-writing.md:
**Steps 1, 3, 6 and 7 run a script for their work, Step 0 runs one for its paths, and Steps 2, 4 and 5 do not**, because the inventory and the check are exact comparisons that a program makes faster and without missing one, the review page lays out four files and links every line reference the same way each time, and the replacement cuts the header note, points the TW twin's pairing line back at the source file and finds the dependents the same way each time, whereas Step 0 has to decide which file the user meant, Step 2 is the rewrite itself — a judgement about meaning that no program can make — and Steps 4 and 5 turn on the user's answers.
Step 6 writes its review notes itself, because what a reviewer should compare is a reading of the rewrite, and leaves the layout and the check of every line reference to its script.
Step 7 reads each dependent itself, because whether it still holds after the change is a reading, and leaves the replacement and the search to the draft tool.
Every step also runs the step saver, the shared `save_step.py` of `common/scripts`, to write its step file and to update the run record: copying a long list into YAML is work a program does without missing an entry.
Under `run step N`, the draft tool's `runs` reads the `step_0.yaml` of each run, to find the newest run of the source file.

```
Step 0 - Warmup
  reads   config.yaml (optional)
  reads   <name>.md: that it exists, and that its frontmatter parses
  checks  that these exist:
          asd-ste/scripts/check_ste.py
          asd-ste/scripts/draft.py
          common/scripts/save_step.py
          asd-ste/scripts/make_review.py
          asd-ste/scripts/review_server.js
          asd-ste/references/ste-rules.md
          asd-ste/references/ste-dictionary.json (missing: stop, and name convert_spec.py to rebuild it)
          asd-ste/references/ste-custom.md
          common/references/us-spelling.json
          common/scripts/depends_on.py
  runs    draft.py paths
          ├─ reads the header quote of <name>.md
          └─ prints the paths of <name>-tw.md, the draft and the draft's TW twin
  runs    save_step.py --new-run
          ├─ reads database/skill-runs/asd-ste/: the largest Run Number of today
          ├─ writes the run record
          └─ makes the Working Dir
  runs    save_step.py
          └─ writes the step file: step_0.yaml

Step 1 - Inventory the Source
  reads   the step file: step_0.yaml (under run step 1)
  runs    check_ste.py
          ├─ reads ste-dictionary.json
          ├─ reads ste-custom.md
          ├─ reads common/references/us-spelling.json
          ├─ reads <name>.md
          ├─ writes step_1-inventory.txt
          └─ writes step_1-findings.json
  runs    save_step.py
          ├─ reads step_1-findings.json: its verdict
          └─ writes the step file: step_1.yaml

Step 2 - Rewrite in STE
  reads   the step files: step_0.yaml, and step_1.yaml with step_1-inventory.txt (under run step 2)
  reads   ste-rules.md (whole)
  reads   <name>.md
  writes  the draft
  runs    save_step.py
          └─ writes the step file: step_2.yaml

Step 3 - STE Check
  reads   the step file: step_0.yaml (under run step 3)
  runs    check_ste.py
          ├─ reads ste-dictionary.json, ste-custom.md, us-spelling.json, <name>.md, the draft
          ├─ writes step_3-check.txt
          └─ writes step_3-findings.json
  edits   the draft
  runs    depends_on.py record
          ├─ reads external/ASD-STE100_ISSUE9.pdf (its bytes only)
          ├─ reads ste-custom.md (its bytes)
          └─ writes the header quote of the draft
  runs    save_step.py
          ├─ reads step_3-findings.json: its verdict
          └─ writes the step file: step_3.yaml

Step 4 - Offer to Commit
  reads   the step files: step_0.yaml and step_3.yaml (under run step 4)
  writes  git (on the user's yes)
  runs    save_step.py
          └─ writes the step file: step_4.yaml

Step 5 - Offer the TW Twin
  reads   the step files: step_0.yaml and step_3.yaml (under run step 5)
  runs    the chinese skill (on the user's yes)
          ├─ reads common/references/tw-keep-english.md
          ├─ runs scan_md.py, diff_md.py, check_parity.py
          └─ writes the draft's TW twin, and offers its own commit
  runs    save_step.py
          └─ writes the step file: step_5.yaml

Step 6 - Build the Review Page
  reads   the step files: step_0.yaml (under run step 6), step_2.yaml when it is there, and step_3.yaml
  reads   <name>.md, <name>-tw.md, the draft, the draft's TW twin
  writes  step_6-notes.html
  runs    draft.py runs (when this run has no step_6-status.json)
          └─ reads the step_0.yaml of each run: the newest earlier run of <name>.md with a step_6-status.json
  runs    make_review.py
          ├─ reads <name>.md, <name>-tw.md, the draft, the draft's TW twin
          ├─ reads the step files: step_2.yaml when it is there, and step_3.yaml
          ├─ reads step_6-notes.html
          ├─ reads step_6-status.json (this run's, or else the newest earlier run's, when there is one)
          └─ writes step_6-review.html
  runs    review_server.js --probe, and starts review_server.js in the background when none answers
          ├─ serves every step_6-review.html under checkpoints/asd-ste/, with the source file of its step_0.yaml
          └─ writes step_6-status.json, at each review status the user sets
  runs    save_step.py
          └─ writes the step file: step_6.yaml

Step 7 - Replace the Source
  reads   the step files: step_0.yaml, step_3.yaml and step_6.yaml (under run step 7)
  reads   config.yaml (optional): the skillGroups roots
  runs    draft.py replace (on the user's approval)
          ├─ reads the draft and the draft's TW twin
          ├─ writes <name>.md and <name>-tw.md
          └─ deletes the draft and the draft's TW twin
  runs    draft.py dependents
          └─ reads the header quote of each Markdown file under each root
  reads   git: the change to <name>.md
  reads   each dependent, where it cites <name>.md
  runs    depends_on.py record
          └─ writes the header quote of each dependent that still holds
  runs    check_ste.py --ste
          └─ reads ste-dictionary.json, ste-custom.md, us-spelling.json, <name>.md
  runs    the chinese skill's check_parity.py
          └─ reads <name>.md, <name>-tw.md, common/references/tw-keep-english.md
  runs    depends_on.py check
          └─ reads each dependent recorded again, and <name>.md
  runs    save_step.py --last
          ├─ writes the step file: step_7.yaml
          └─ writes result: completed in the run record
```

No run reads SKILL-tw.md, this file, README-tw.md, ste-custom-tw.md or `convert_spec.py`.
SKILL.md cites md-style.md, but only for the writer to read.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

```
asd-ste/SKILL.md
 ├─⇄ asd-ste/SKILL-tw.md
 │     every change goes into both: the chinese skill's diff_md.py, a translation, then check_parity.py
 │     └─▶ common/references/tw-keep-english.md: which terms stay English
 ├─⇄ asd-ste/README.md and README-tw.md
 │     the Dataflow and Step Purposes name each step exactly as its heading:
 │     a step added, removed or renamed changes both
 ├─⇄ asd-ste/scripts/check_ste.py
 │     what Steps 1, 3 and 7 say the script prints, its checks and its exit codes,
 │     its --ste alone, --custom, --spelling, --report and --findings options, and the keys of a findings file
 ├─⇄ asd-ste/scripts/draft.py
 │     what Steps 0 and 7 say the script takes, prints and exits with, and the keys its paths command prints;
 │     the script alone knows the name of a draft, and no document gives it;
 │     its runs command, which reads source_file in the step_0.yaml of each run;
 │     its recheck command, which ste-custom.md says to run once a day: it writes Step 3's files and step_3.yaml
 │     in the newest run of a draft's source file, as Step 3 does, and adds the step to its run record
 │     └─▶ common/skills/chinese/scripts/check_parity.py: replace finds the TW twin's pairing line
 │           as the parity check does, and points it back at the source file
 ├─▶ common/scripts/save_step.py and save_step.md: the step saver, its options and the keys each step saves with it;
 │     its rules and test_save_step.py are of common/scripts
 ├─▶ common/scripts/obsidian_link.py: the Markdown link of each file that the skill shows before it ends
 ├─⇄ asd-ste/scripts/make_review.py
 │     what Step 6 says the script takes, prints and exits with, the line references of the review notes,
 │     and the keys of step_2.yaml and step_3.yaml it lists on the review page
 │     └─⇄ asd-ste/scripts/review_server.js: the status box of an item and its key, the status
 │           and healthz paths the page asks, the shape of step_6-status.json,
 │           and the review statuses a page keeps while its run has none
 ├─⇄ asd-ste/scripts/review_server.js (Node.js)
 │     the port, the probe's exit codes and the start commands that Step 6 gives;
 │     the review root under the root of the workspace it is started in, and the source_file of step_0.yaml its index lists
 ├─⇄ asd-ste/references/ste-rules.md (declared in SKILL.md's header quote)
 │     Step 2 builds the draft by its House Rules
 ├─⇄ asd-ste/scripts/convert_spec.py
 │     Step 0's rebuild command, and what the STE dictionary is
 ├─▶ common/scripts/depends_on.py: the record commands of Steps 3 and 7, and the header quote format
 ├─▶ common/skills/chinese/scripts/check_parity.py: Step 7's parity check
 ├─▶ common/rules/skill-writing.md: how the steps are written
 ├─▶ common/rules/run-data-rules.md: the Run Number, the step files, the run record and the Working Dir of a run
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py (--twin: the twin's sentences one for one)

asd-ste/README.md
 ├─⇄ asd-ste/README-tw.md: line for line, through the chinese skill
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

asd-ste/references/ste-rules.md
 ├─▶ external/ASD-STE100_ISSUE9.pdf (header quote)
 │     a digest of Part 1, the writing rules: no run reads the PDF itself
 │     a new issue makes depends_on.py check report CHANGED: read the digest again
 ├─⇄ asd-ste/scripts/check_ste.py
 │     the script makes the House Rules marked *checked*: kept spans, one sentence per line,
 │     the head of the file with its Technical words line, tables, and the project-approved words;
 │     it also makes the sentence and paragraph limits, the GR-1 and GR-6 warnings and the spelling check of rule 1.14
 └─⇄ asd-ste/scripts/draft.py
       the two header notes of House Rule 5: the draft's, and the one a file keeps once a draft replaced it

asd-ste/references/ste-custom.md (the project-approved words and the project rules)
 ├─⇄ asd-ste/references/ste-custom-tw.md: line for line, through the chinese skill
 ├─⇄ asd-ste/scripts/check_ste.py
 │     --custom finds the Words table by its header row, and reads Word, Part of speech and Forms;
 │     a rule that the Rules table marks as checked has its check in the script, as double negatives do
 ├─▶ external/ASD-STE100_ISSUE9.pdf (header quote): the words it adds are beyond that issue
 └─ declared by each draft, and each STE file a draft replaced, whether or not it uses one of the words:
       a word or a rule added, changed or removed shows each of them CHANGED in depends_on.py check;
       after the last change of the day, draft.py recheck checks each one again and records it,
       in a commit of its own; the draft being worked on gets run step 3 at once

asd-ste/references/ReviewPage-RSDC.md (the design of the review page and the review server)
 ├─⇄ asd-ste/references/ReviewPage-RSDC-tw.md: line for line, through the chinese skill
 ├─⇄ asd-ste/scripts/make_review.py and asd-ste/scripts/review_server.js
 │     a change made on purpose to either script changes the RSDC and its twin in the same run;
 │     a script that disagrees with the RSDC otherwise is a defect, and the script is what changes
 ├─▶ common/skills/gen-rsdc-app/assets/RSDC-App-tmp.md (header quote): the shape it follows
 ├─⇄ asd-ste/references/c4/: the C4 model of the two scripts, which the c4 skill draws from asd-ste/scripts;
 │     its views are embedded in the RSDC, and a change to the two scripts draws it again
 └─ checked by common/scripts/check_rsdc.py, with --tw for the twin and --c4 for the C4 model

asd-ste/scripts/check_ste.py
 ├─▶ the structure of asd-ste/references/ste-dictionary.json (spec, approved, forms, unapproved)
 ├─▶ the Words table of asd-ste/references/ste-custom.md (Word, Part of speech, Forms, Meaning, Why)
 └─▶ the structure of common/references/us-spelling.json (words, not_british)

common/references/us-spelling.json (the US spelling list, shared)
 ├─▶ common/rules/md-style.md: the rule "Write English in American spelling", which the list serves
 └─ a word added: an STE file may now hold it; check each draft again with run step 3,
       and each STE file a draft replaced with check_ste.py --ste

asd-ste/scripts/convert_spec.py (maintenance only; needs pypdf and cryptography)
 ├─▶ external/ASD-STE100_ISSUE9.pdf: the dictionary pages of Part 2
 └─ writes ste-dictionary.json: a new structure changes check_ste.py with it
       it is committed with the skill, so no run needs the PDF to check a word

common/scripts/depends_on.py (shared)
 └─ a change reaches Step 3 here, and the chinese and check-md-deps skills

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 ├─ common/templates/AGENTS-tmp.md: its Skills section points an agent that changes a skill to this file and skill-writing.md
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates,
    the Dataflow, Step Purposes, Files Each Step Uses and header quote of this file among them

outputs already written (after a rule, the dictionary, or the project-approved words or rules change)
 ├─ each draft: run /asd-ste again, or check it with run step 3
 ├─ each draft's TW twin: when its draft changes, update it through the chinese skill
 ├─ each STE file a draft replaced, such as DFD.md: check it with check_ste.py --ste, and correct it by hand;
 │    its TW twin follows through the chinese skill
 ├─ checkpoints/asd-ste/*/step_6-review.html: a page built before make_review.py, or one of the four files
 │    it shows, changed: build it again with run step 6
 ├─ checkpoints/asd-ste/*/step_6-status.json: an item whose text changes is pending again;
 │    a change to how make_review.py makes an item's key makes every item pending
 ├─ checkpoints/asd-ste/*/step_*.yaml: a change to the keys a step saves leaves the step files of older runs
 │    in the old shape; a new run starts a new Working Dir, and run step N on an older run reads the old shape
 ├─ database/skill-runs/asd-ste/*.yaml: the run records stay; a change to their fields leaves older ones as they are
 └─ checkpoints/asd-ste/{parent}-{name}/: the Checkpoint Dirs from before run-data-rules.md, one for each source file;
    no step reads them, and the user removes them when they want
```

After a change, do the checks that apply to it:

- `run_skill_checks.py asd-ste`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `check_ste.py`, with `--custom` and `--spelling`, on DFD.md and its draft as commit `1710643` holds them — DFD.md before Step 7 replaced it, and the draft the user approved — written out with `git show` to a directory outside the repository: on DFD.md alone, for the inventory, and on the two, for the check: both pass.
- `check_ste.py`, with `--spelling`, on DFD.md and its draft as commit `ed0076e` holds them, written out the same way: the check fails on `Catalogue` in the diagram, and says to change the source file first; the inventory of that DFD.md exits `3` with the verdict `SOURCE-FIRST`, and does not ask about *Kinds*, a word of a heading.
- `draft.py`: `paths` on `skill-groups/common/references/DFD.md` says that `ste` is true; `replace`, on copies of DFD.md, DFD-tw.md and their drafts as commit `1710643` holds them, writes each draft over its copy with a header note of two lines and deletes the drafts, and a second run exits `1`; `dependents` of `skill-groups/common/references/DFD.md`, with this workspace and InvestForge as the roots, lists the documents whose header quote records it.
  `replace`, on copies of SKILL-tmp.md, SKILL-tmp-tw.md and their drafts as commit `9722c0f` holds them, points the pairing line of the TW twin back at SKILL-tmp.md, and `check_parity.py` on the two finds no failure; with that line taken out of the draft's TW twin, it exits `1` and writes nothing.
- `draft.py recheck`, on a copy of `skill-groups`, `config.yaml`, `checkpoints/asd-ste` and `database/skill-runs/asd-ste` in a directory outside the workspace, with a `.git` directory of its own and one more row in the copy's ste-custom.md: `--dry-run` lists every file that records ste-custom.md, with the check each one would get; a draft given a semicolon keeps its old record, and so does its TW twin, and `recheck` exits `1`; a word outside the dictionary added to another draft is listed as a new warning, and that draft is recorded, with `step_3-check.txt`, `step_3-findings.json` and `step_3.yaml` written again in the newest run of its source file and one more step in that run's run record; once the semicolon is gone, `recheck` exits `0`, and `--dry-run` lists none; the check of each draft writes its two files in `checkpoints/asd-ste/{yymmdd}.{N}/recheck/` of the copy, in the Working Dir of the newest run of its source file, and moves them from there into that Working Dir.
  Remove each file and directory the check made, by its full name.
- `draft.py runs`, with a path and with a bare name: it lists the runs whose `step_0.yaml` names the source file, newest first, with the `step_6-status.json` of each.
- `depends_on.py check` on SKILL.md: it gives UNCHANGED for each file in its header quote, or you read the change and record the file again.
- `/check-skill asd-ste`: each check shows no problem, or you make a decision about each result.
- A run of Steps 0, 1, 3, 4 and 6 on DFD.md as commit `1710643` holds it, written out with `git show`, with its TW twin and the two drafts, to a directory named `test` outside the workspace — a second DFD.md under the workspace makes `[[DFD]]` name two files, and `depends_on.py` refuses to record it — and run from the workspace root: its Working Dir, `checkpoints/asd-ste/{yymmdd}.{N}/`, holds `step_0.yaml`, `step_1.yaml`, `step_3.yaml`, `step_4.yaml` and `step_6.yaml`, its run record has `stopped_at: step_7` and no list of the steps, and `step_6-review.html` opens on the review notes, with every line reference a link.
- `make_review.py` with review notes that name a line past the end of the draft: it exits `1` and writes no page.
- `review_server.js` on a free port, started from a directory below the workspace root, with the page of that run: `--probe` exits `0` there and `1` on a port nothing uses; `/` lists the run, `{yymmdd}.{N}`, with its source file; a `PUT /{yymmdd}.{N}/status` with one key of the page is written to `step_6-status.json` and read back, and one with a key the page does not hold is refused with `400`; a page built with the `step_6-status.json` of an earlier run, served while its own run has none, keeps those review statuses.

`run_skill_checks.py` also runs each command of this checks block:

```checks
{python} {skill}/scripts/check_ste.py --ste {skill}/../../references/DFD.md --dict {skill}/references/ste-dictionary.json --custom {skill}/references/ste-custom.md --spelling {skill}/../../references/us-spelling.json
{python} {skill}/../../scripts/check_rsdc.py --rsdc {skill}/references/ReviewPage-RSDC.md --tw {skill}/references/ReviewPage-RSDC-tw.md --c4 {skill}/references/c4/workspace.dsl
```

# Tracked Dependencies

A header quote gives the files that a file depends on.
`depends_on.py check` tells which of these files changed after `depends_on.py record` recorded them.
SKILL.md declares only ste-rules.md, which Step 2 writes by.
To keep SKILL.md short, this README.md gives the other files external to the skill that SKILL.md depends on.

```
asd-ste/SKILL.md
  ─▶ asd-ste/references/ste-rules.md

asd-ste/README.md (and README-tw.md, which copies its header quote)
  ─▶ common/references/DFD.md
  ─▶ common/references/us-spelling.json
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/run-data-rules.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
  ─▶ common/scripts/depends_on.py
  ─▶ common/skills/chinese/SKILL.md

external/ASD-STE100_ISSUE9.pdf
  ◀─ asd-ste/references/ste-rules.md
  ◀─ asd-ste/references/ste-custom.md, and its twin ste-custom-tw.md
  ◀─ each draft, and each STE file a draft replaced, such as DFD.md
  ◀─ the TW twin of each, whose header quote the chinese skill copies

asd-ste/references/ste-custom.md
  ◀─ each draft, and each STE file a draft replaced, whether or not its prose uses one of its words
  ◀─ the TW twin of each, whose header quote the chinese skill copies
```

If `depends_on.py check` shows one of these files as CHANGED, read the change.
Make SKILL.md and this README.md agree with it, and then record it again with `depends_on.py record`.
