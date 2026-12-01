# {agencyName}

> [[ASD-STE100_ISSUE9.pdf]]  `2026-10-30`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-26`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: audit, English, glob, hook, horizontal rule, index, reply, staged, subagent, working tree.

Do not change this file or `CLAUDE.md`.
To change a rule for each agency, change the template `{skillGroups.common}/templates/AGENTS-tmp.md`.
To change a rule for only this agency, change `AGENTS.shared.md`.
Then, and after each change to the `config.shared.yaml` or the `config.local.yaml` at the root, run this command from the root:

```bash
python {skillGroups.common}/scripts/gen_config.py
```

Rule 6 of the hooks stops a commit when `AGENTS.md` is not current.

{AGENTS-shared-top}

## Replies

At the end of each reply in the chat, write the tasks and the spikes that the reply is for.
A subagent also does this at the end of its report.
Put a horizontal rule on a line of its own.
Then write the line `> 📌 **對應 task**：`, and after it, one line for each task and for each spike:

```
> 📌 **對應 task**：
> - Task 126 - 建立 c4 skill：讀 RSDC 畫出 C4 model，用 Structurizr 看圖（改寫規則）
> - Spike 261129.1 - diff_md 的增量模式（試了 2 次，放棄）
> - Task 129 - 修正 check-skill run 261115.7 找到的 3 個 checker 缺陷（只提到，未動）
```

- Write each task that the reply does work on or gives information about.
- Write the line of each task as `> - Task N - <title>（<work>）`.
  Do not put `[[` and `]]` around `Task N`.
- For `<title>`, use the title of the task in the summary table of the tasks.
  If the title is long, you can remove words from it, but do not add or change words.
- For `<work>`, write the work that the reply did on the task.
  For a task that the reply only names, write `只提到，未動`.
- Write the line of each spike as `> - Spike {yymmdd}.{N} - <title>（<work>）`, after the lines of the tasks.
  For `<title>`, use the heading of the spike.
  You can remove words from it, but do not add or change words.
- Put the lines that have `只提到，未動` after the other lines.
- If the reply is for no task and no spike, write only the line `> 📌 **對應 task**：無` after the horizontal rule.
- Do not write a different line after these lines.
- This rule does not apply to a commit message or to a file.

## Skills

When a request starts with `/<name>`, `<name>` is the name of the skill to do, and the subsequent text is the argument of the skill.
For example, in `/check-skill asd-ste 5.6`, the skill is `check-skill`, and `asd-ste 5.6` is its argument.
When a request gives the name of a skill without `/`, do the same.

Each skill is in a skill group of the `skillGroups` of the `config.yaml` at the root.
These skills are not in the skill list of the agent.
To find a skill, run this command from the root:

```bash
python {skillGroups.common}/scripts/locate.py <name>
```

When it prints `skill <group> <path>`, read the `SKILL.md` at that path, and then do its steps.
When it prints `chore <agency> <path>`, the name is a chore: see the section "Chores".
When it stops with rule 7, the name is not a skill or a chore: tell the user, and stop.
Do not use a file search, a glob pattern or a text search to find a skill.

Before you write or change a skill, read its `README.md`, if it has one, and [skill-writing.md]({skillGroups.common}/rules/skill-writing.md).
Make each change that the section "When the Skill Is Changed" of the `README.md` gives, in the same run.
`check_change_tree.py` examines these changes, and rule 4 of the hooks runs it at each commit.
Then run `run_skill_checks.py <skill>`: it does the checks of the `README.md` that a program can do.
Rule 12 of the hooks also runs it at a commit that changes the skill.
Do the other checks of the `README.md`, for example `/check-skill`, yourself.

## Markdown

When you write or change a Markdown file in the repository, write one sentence on each line.
Rule 14 of the hooks runs `check_md_style.py` on each staged Markdown file at a commit.
Its message tells the rule and how to correct the file.
Read [md-style.md]({skillGroups.common}/rules/md-style.md) only when you change a rule of the style.

## File Names

The name of a file tells which computers and agencies use it, and if it is in git:

- `-tmp`, for example `AGENTS-tmp.md`: a template in `{skillGroups.common}/templates/`, for many agencies.
  It is in git.
- `.shared.`, for example `AGENTS.shared.md`: a file of only this agency, for all the computers.
  It is in git.
- `.local.`, for example `config.local.yaml`: a file of only this computer.
  It is not in git.

When you add such a file, give it a name that follows this list.

## Work Branch and Commits

Do your work on the branch that `workBranch` in the `config.yaml` at the root gives.
The `config.local.yaml` of each computer sets `workBranch`, and `workBranches` gives the work branches of all the clones.
Rule 5 of the hooks stops a commit on a different branch.

Commit with `{skillGroups.common}/scripts/commit_own.py`: it commits only your changes.
The `pre-commit` and `commit-msg` git hooks run `{skillGroups.common}/hooks/hooks.py`.
They stop a commit that does not obey their rules, for example a commit with a `Co-Authored-By` line.
The message of a hook tells how to correct the commit.

Do not run `hooks.py` yourself before a commit: `commit_own.py` runs it when it commits.
Do not stage or commit with `git add`, `git commit` or a script of your own.
The steps of a chore are not a script of your own.
Thus, the publish and pull chores write to git with the commands and the script that they give.
When a hook stops the commit, the index is empty again: correct the files, and run `commit_own.py` again.
A check that you run with a command of this file reads the working tree.
Thus, it can also show the changes of a different session, but a hook examines only the files that you stage.

## 繁體中文 twins

A Markdown file with a `-tw.md` adjacent to it has a 繁體中文 twin.
Put each change to the English file into the twin in the same run.
Use the [chinese]({skillGroups.common}/skills/chinese/SKILL.md) skill to change the twin.
Rules 12, 13 and 15 of the hooks examine each twin at a commit.

A twin keeps the terms of [tw-keep-english.md]({skillGroups.common}/references/tw-keep-english.md) in English.
When the version of the list changes, do the keep-English chore, {keepEnglishChore}: it audits all the twins against the list.

## Tasks

The tasks that continue from one session to a different session are in `{tasksDir}/`.
Their summary table is `{taskSummary}`.

Make a new task file with `{skillGroups.common}/scripts/new_task.py`.
After you add or change a task, run the check that follows.
Rule 10 of the hooks also runs it at a commit.
Follow [task-rules.md]({skillGroups.common}/rules/task-rules.md) for the rules that the check does not examine.
Run this command from the root:

```bash
python {skillGroups.common}/scripts/check_tasks.py --summary {taskSummary!q} --tasks-dir {tasksDir!q} --vault {vaultDir!q}
```

## Chores

The work that you must do again each time that a condition occurs is in `chores/`.
Its summary table is `{choreSummary}`.
When you must find or do a chore, read this table first.
To find the file of a chore, run `locate.py <name>`, as the section "Skills" tells.
It also finds a chore of an agency of `agencies`.
A request that gives the name of a skill is not a chore.

After you add, change or do a chore, run the check that follows.
Rule 11 of the hooks also runs it at a commit.
Follow [chore-rules.md]({skillGroups.common}/rules/chore-rules.md) for the rules that the check does not examine.
Run this command from the root:

```bash
python {skillGroups.common}/scripts/check_chores.py --summary {choreSummary!q} --chores-dir chores --vault {vaultDir!q}
```

## Spikes

A spike is a short trial that gives feedback immediately: you try, you look at the result, and you correct the procedure.
A spike can also answer a question.
The spikes are in `{spikesDir}/`, with one file for each day.
Do a spike when the user tells you to try first.
Also do a spike when you are not sure of a procedure that a task will use.

Start each spike with the command that follows, from the root.
It gives the number and writes the heading.
Write the spike below the heading, in the form that the trial or the question needs.
Follow [spike-rules.md]({skillGroups.common}/rules/spike-rules.md) for the files, the numbers and the commits of the spikes.

```bash
python {skillGroups.common}/scripts/new_spike.py --spikes-dir {spikesDir!q} --title "<title>"
```

{AGENTS-shared}
