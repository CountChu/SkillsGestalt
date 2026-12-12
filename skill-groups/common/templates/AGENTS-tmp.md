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

{AGENTS-shared-top}

## Replies

At the end of each reply in the chat, write the tasks and the spikes that the reply is for.
A subagent also does this at the end of its report.
Then write a horizontal rule, the line `> 📌 **對應 task**：`, and one line for each task and for each spike:

```
> 📌 **對應 task**：
> - Task 126 - 建立 c4 skill：讀 RSDC 畫出 C4 model，用 Structurizr 看圖（改寫規則）
> - Spike 261129.1 - diff_md 的增量模式（試了 2 次，放棄）
> - Task 129 - 修正 check-skill run 261115.7 找到的 3 個 checker 缺陷（只提到，未動）
```

- Write each task that the reply does work on or gives information about.
- Write each line as `> - Task N - <title>（<work>）` or `> - Spike {yymmdd}.{N} - <title>（<work>）`, with the lines of the tasks first.
  Do not put `[[` and `]]` around `Task N`.
- For `<title>`, use the title in the summary table of the tasks, or the heading of the spike.
  You can remove words from it, but do not add or change words.
- For `<work>`, write the work that the reply did.
  When the reply only names the task or the spike, write `只提到，未動`, and put the line after the other lines.
- If the reply is for no task and no spike, write only the line `> 📌 **對應 task**：無` after the horizontal rule.
- Do not write a different line after these lines.
- This rule does not apply to a commit message or to a file.

## Questions

- Ask the user questions before you change the content of a file of the repository.
  - These files include a skill, a task and a chore.
  - When you are not sure if a step is a change, ask the questions.
  - A reply that tells you to do the work agrees to the work, but not to how you do it: ask also after it.
- Do not ask in these cases.
  - A spike: do the trial immediately.
  - To read a file, to answer a question, and a commit that the user asks for.
  - A change that comes from a change that you asked about.
    Examples are a file that a script makes, a twin, and a correction after a hook stops the commit.
  - The steps of a chore: do them as the chore tells.
  - The user tells you not to ask.
    Words such as "do it now" do not tell you not to ask.
- Ask about the decisions of the change.
  - Ask about the scope, the structure, the words, and what to keep or remove.
  - Put the alternative that you recommend first.
- Ask a minimum of five questions.
  - When your tool asks at most four questions at a time, ask in two rounds.
  - When the user gives a different number of questions for one request, use that number for only that request.
  - When the user asks for a review page in place of the questions in the chat, ask with the explain-findings skill: give each question its options.
- Before a loop or a subagent, ask all the questions first.
  - For a loop or for more than one step, ask a minimum of five questions for all the steps before the first step.
    Also ask if you commit after each step.
  - During the steps, do not ask, and follow the answers.
    Stop and ask only for a new decision that the questions did not include and that has no clear default.
  - A subagent cannot ask the user: the session that starts it asks the questions, and gives it the answers.
    When the subagent finds a new decision that has no clear default, it stops and writes the question in its report.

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

## Markdown

When you write or change a Markdown file in the repository, write one sentence on each line.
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
Commit with `{skillGroups.common}/scripts/commit_own.py`: it commits only your changes.

Do not run `hooks.py` yourself before a commit: `commit_own.py` runs it when it commits.
Do not stage or commit with `git add`, `git commit` or a script of your own.
The steps of a chore are not a script of your own.
Thus, the publish and pull chores write to git with the commands and the script that they give.

When a hook stops the commit, the index is empty again: correct the files, and run `commit_own.py` again.
A check that you run with a command of this file reads the working tree.
Thus, it can also show the changes of a different session, but a hook examines only the files that you stage.

## 繁體中文 twins

A Markdown file with a `-tw.md` adjacent to it has a 繁體中文 twin.
In the same run, use the [chinese]({skillGroups.common}/skills/chinese/SKILL.md) skill to change the twin.
When the version of [tw-keep-english.md]({skillGroups.common}/references/tw-keep-english.md) changes, do the keep-English chore, {keepEnglishChore}: it audits all the twins against the list.

## Tasks

The tasks that continue from one session to a different session are in `{tasksDir}/`.
After you add or change a task, follow [task-rules.md]({skillGroups.common}/rules/task-rules.md), and run its check from the root:

```bash
python {skillGroups.common}/scripts/check_tasks.py --summary {taskSummary!q} --tasks-dir {tasksDir!q} --vault {vaultDir!q}
```

## Chores

The work that you must do again each time that a condition occurs is in `chores/`.
When you must find or do a chore, read its summary table `{choreSummary}` first.
To find the file of a chore, run `locate.py <name>`, as the section "Skills" tells.
After you add, change or do a chore, follow [chore-rules.md]({skillGroups.common}/rules/chore-rules.md), and run its check from the root:

```bash
python {skillGroups.common}/scripts/check_chores.py --summary {choreSummary!q} --chores-dir chores --vault {vaultDir!q}
```

## Spikes

A spike is a short trial that gives feedback immediately: you try, you look at the result, and you correct the procedure.
Do a spike when the user tells you to try first.
Also do a spike when you are not sure of a procedure that a task will use.
Follow [spike-rules.md]({skillGroups.common}/rules/spike-rules.md), and start each spike with this command from the root:

```bash
python {skillGroups.common}/scripts/new_spike.py --spikes-dir {spikesDir!q} --title "<title>"
```

{AGENTS-shared}
