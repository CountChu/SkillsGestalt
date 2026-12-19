# Change Tree Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-27`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: change tree, hook, rule doc, rule script, tree.

These rules tell how `check_change_tree.py` examines a commit against the change trees of the skills.
The change tree of a skill is the fenced block in the section "When the Skill Is Changed" of its `README.md`.
`check_change_tree.py` is the rule script of these rules, and this file is its rule doc.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_check_change_tree.py`: it examines the script against the examples of this file.

The script operates in the `commit-msg` hook, because rule 5 reads the commit message.
In the `pre-commit` hook, there is no commit message at that time.

Each rule gives a number, the rule, its cause, its exceptions, its result and examples.
When the script finds a problem, it gives the number of the rule, the line, and how to correct the line.
A result is WARN or FAIL.
A WARN does not stop the commit, and a FAIL stops it.

## 1. A Root and Each File of Its ⇄ Lines Change Together

- **Rule**: When a commit changes the file of a root, it also changes each file that a `⇄` line below that root gives.
- **Cause**: A `⇄` line tells that the two files change together.
  If you change only one of them, the other file becomes incorrect.
- **Exceptions**:
  - A `─▶` line, or a `└─` line with no arrow, gives no file to change.
  - A root that is text and not a path, for example "outputs already written", gives no file to examine.
  - A `⇄` line that is below a `⇄` line has that line as its root.
  - A `No change:` line of the commit message, as rule 5 tells, removes the WARN for its file.
- **Result**: WARN, because some changes do not touch the other file, for example the correction of one word.
- **Correct**: The commit changes `c4/SKILL.md` and `c4/SKILL-tw.md`.
- **Incorrect**: The commit changes `c4/SKILL.md`, and not `c4/SKILL-tw.md`.
- **The message**: `[WARN] rule 1: c4/README.md L230 - c4/SKILL.md changed, c4/SKILL-tw.md did not: change it, or add "No change: c4/SKILL-tw.md - <cause>" to the commit message`.

## 2. Each ⇄ Line Can Be Read

- **Rule**: The part of a `⇄` line before the first `: ` gives one file, or more files.
  - The text `, ` or the text ` and ` divides the files.
  - A name with no `/` is in the same directory as the first file of the line.
  - The text after `: ` and the lines below the line are notes.
  - Text between `(` and `)` after a path is a note, for example `asd-ste/scripts/review_server.js (Node.js)`.
- **Cause**: The script must find each file to compare it with the files of the commit.
- **Exceptions**: Rule 6 tells the trees that the script examines.
- **Result**: FAIL, because the script cannot do rule 1 for that line.
- **Correct**: `├─⇄ c4/README.md and README-tw.md`, which gives `c4/README.md` and `c4/README-tw.md`.
- **Incorrect**: `├─⇄ the model file`, which gives no path.
- **The message**: `[FAIL] rule 2: c4/README.md L244 - "the model file" is not a path: write the path, or make the line a note with no arrow`.

## 3. Each File of a ⇄ Line Is in the Repository

- **Rule**: Each file that a `⇄` line gives is in the repository.
  The first part of the path tells where it starts:
  - `common/`: the root of the `common` skill group.
  - The name of a skill: the directory of that skill.
  - A path with the words "at the root of SkillsGestalt": the root of the workspace of SkillsGestalt.
  - A path to a directory: each file in that directory.
- **Cause**: If a file moves or gets a new name, the tree must change with it.
  If the tree does not change, rule 1 cannot find the file.
- **Exceptions**: The script reads only the skill groups that `skillGroups` of `config.yaml` gives.
  Thus, it does not read the skills of `skill-groups/archived/`.
  Rule 6 tells the trees that the script examines.
- **Result**: FAIL, because the tree is incorrect.
- **Correct**: `├─⇄ common/scripts/check_rsdc.py`, and the file is in `skill-groups/common/scripts/`.
- **Incorrect**: `├─⇄ common/skills/del-tags/SKILL.md`, after the skill moved to `skill-groups/archived/skills/`.
- **The message**: `[FAIL] rule 3: add-tags/README.md L131 - common/skills/del-tags/SKILL.md is not in the repository: write its new path, or remove the line`.

## 4. The Script Reads the Change Tree of Each Skill

- **Rule**: The script reads the `README.md` of each skill in each skill group of `skillGroups`.
  It reads the first fenced block after the heading `# When the Skill Is Changed`.
  A line that does not start with a space, `│`, `├` or `└` is a root.
  Text between `(` and `)` after the path of a root is a note, as on a `⇄` line.
- **Cause**: Each skill tells in its `README.md` which files change together.
- **Exceptions**: A `README.md` with no such heading has no change tree.
  The script does not examine that skill, and it does not give a WARN or a FAIL for it.
  The script skips a skill group of `skillGroups` that has no path, such as an empty `external:`.
- **Result**: None.
  The script gives the number of change trees that it read.
- **Correct**: A `README.md` with the heading `# When the Skill Is Changed` and a fenced block below it.
  The root `asd-ste/references/ReviewPage-RSDC.md (the design of the review page)` gives `asd-ste/references/ReviewPage-RSDC.md`.
- **Incorrect**: A change tree that is not in a fenced block.
  The script does not find it.

## 5. A No Change Line Tells That a File Does Not Change

- **Rule**: When a file of rule 1 does not change, write one line in the commit message for that file: `No change: <path> - <cause>`.
  - Write the path as the change tree writes it.
  - The cause is necessary.
- **Cause**: If the same WARN occurs at each commit, the user does not read it after some time.
  git keeps the commit message, thus a person can read the cause after the commit.
- **Exceptions**: None.
- **Result**: FAIL when the line has no cause, or when its path is not a file of rule 1 in this commit.
- **Correct**: `No change: c4/SKILL-tw.md - the change in SKILL.md is the correction of one letter in an English word`.
- **Incorrect**: `No change: c4/SKILL-tw.md`, with no cause.
- **The message**: `[FAIL] rule 5: commit message L3 - "No change: c4/SKILL-tw.md" has no cause: add " - <cause>"`.

## 6. The Script Examines Only the Trees of the Commit

- **Rule**: Rules 2 and 3 give a FAIL only for the change tree of a skill that the commit changes.
  - The commit changes a skill when it changes its `README.md` or a different file in the directory of that skill.
  - Rule 3 also gives a FAIL for each tree that gives a file that the commit removes.
  - Without `--files`, the script reads each file of the repository from the index, or from the commit of `--commit`.
    It does not read the working tree.
  - With `--files`, the script reads the working tree.
- **Cause**: Two or more sessions can change the same working tree at the same time.
  A file that a different session did not stage is not in this commit, and the hook must not stop the commit for it.
- **Exceptions**: The script reads a file outside the repository from the disk, for example the `common` skill group of a Forge.
- **Result**: FAIL, as rule 2 or rule 3 gives.
- **Correct**: The commit changes `c4/SKILL.md` and `c4/SKILL-tw.md`.
  In the working tree, a different session wrote `wip/README.md` and did not stage it, and its tree gives `wip/README-tw.md`, which is not in the repository.
  The script gives no FAIL.
- **Incorrect**: The commit adds `wip/README.md`, and its tree gives `wip/README-tw.md`, which is only in the working tree.
- **The message**: `[FAIL] rule 3: wip/README.md L7 - wip/README-tw.md is not in the repository: write its new path, or remove the line`.
