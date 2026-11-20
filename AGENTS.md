# SkillsGestalt

Instructions for an agent that works in this agency.
A script makes this file from the template `skill-groups/common/templates/AGENTS-tmp.md`, and from the `AGENTS.shared.md` and the `config.yaml` at the root.
The script also makes `CLAUDE.md`, which contains only the line `@AGENTS.md`: Claude Code reads `CLAUDE.md`, and this line gives it all of this file.

Do not change this file or `CLAUDE.md`.
To change a rule for each agency, change the template.
To change a rule for only this agency, change `AGENTS.shared.md`.
Then, and after each change to the `config.shared.yaml` or the `config.local.yaml` at the root, run this command from the root:

```bash
python skill-groups/common/scripts/gen_config.py
```

Also run it after you add or remove a skill, because it makes the table of skills in the section "Skills".
The command first makes the `config.yaml` from the `config.shared.yaml` and the `config.local.yaml`.
Do not change the `config.yaml`: change `config.shared.yaml` for all the computers, or `config.local.yaml` for only this computer.

## Skills

When a request starts with `/<name>`, `<name>` is the name of the skill to do, and the subsequent text is the argument of the skill.
For example, in `/check-skill asd-ste 5.6`, the skill is `check-skill`, and `asd-ste 5.6` is its argument.
When a request gives the name of a skill without `/`, do the same.

Each skill is in a skill group.
This table gives each skill group of the `skillGroups` of the `config.yaml` at the root, its root directory, and the names of its skills:

| Skill group | Root | Skills |
| --- | --- | --- |
| `common` | `skill-groups/common` | `asd-ste`, `ask-note`, `c4`, `check-md-deps`, `check-rsdc`, `check-skill`, `check-wiki-doc`, `chinese`, `clean-checkpoints`, `compile-skill`, `gen-imp-app`, `gen-rsdc-app`, `gen-rsdc-skill`, `gen-skill`, `imp-app`, `imp-home`, `reformat-md`, `write-note`, `write-note-new-files`, `write-topic` |
| `external` | `skill-groups/external` | `playwright-cli` |

A skill is in `<root of its skill group>/skills/<name of the skill>/SKILL.md`, for example `skill-groups/common/skills/chinese/SKILL.md`.
These skills are not in the skill list of the agent.
Find the name in the table, and read the `SKILL.md` of the first skill group that has the name.
Then do its steps.

Do not use a file search, a glob pattern or a text search to find a skill.
If the table does not have the name, it is not a skill.
If the root has `chores/<name>.md`, it is a chore: see the section "Chores".
If not, tell the user, and stop.

Before you change a skill, read its `README.md`, if it has one, and [skill-writing.md](skill-groups/common/rules/skill-writing.md).
Make each change that the section "When the Skill Is Changed" of the `README.md` gives, in the same run.
Then run the checks that the `README.md` gives.
The `SKILL.md` of a skill does not refer to its `README.md`, because a run of the skill must not read the `README.md`.

## Markdown

When you write or change a Markdown file in the repository, follow [md-style.md](skill-groups/common/rules/md-style.md).

## File Names

The name of a file tells which computers and agencies use it, and if it is in git:

- `-tmp`, for example `AGENTS-tmp.md`: a template in `skill-groups/common/templates/`, for many agencies.
  It is in git.
- `.shared.`, for example `AGENTS.shared.md`: a file of only this agency, for all the computers.
  It is in git.
- `.local.`, for example `config.local.yaml`: a file of only this computer.
  It is not in git.

When you add such a file, give it a name that follows this list.

## Work Branch and Commits

Do your work on the branch that `workBranch` in the `config.yaml` at the root gives.
Each clone of this agency has its own work branch.
The `workBranches` of the `config.yaml` gives the list of them.
The `config.local.yaml` of each computer sets `workBranch`.

Do not put a `Co-Authored-By` line in a commit message.
The `.claude/settings.json` at the root stops this line in the commits of Claude Code.

## 繁體中文 twins

A Markdown file with a `-tw.md` adjacent to it has a 繁體中文 twin.
Put each change to the English file into the twin in the same run.
Use the [chinese](skill-groups/common/skills/chinese/SKILL.md) skill to change the twin.
It translates only the text that changed after the last commit of the twin, and then it compares the two files.

A twin keeps the terms of [tw-keep-english.md](skill-groups/common/references/tw-keep-english.md) in English.
When the version of the list changes, do the keep-English chore, [keep-english](chores/keep-english.md): it audits all the twins against the list.

## Tasks

The tasks that continue from one session to a different session are in `tasks/`.
Their summary table is `dashboard/task-summary.md`.
To add or change a task, follow [task-rules.md](skill-groups/common/rules/task-rules.md).
After a change, run this command from the root:

```bash
python skill-groups/common/scripts/check_tasks.py --summary dashboard/task-summary.md --tasks-dir tasks --vault .
```

## Chores

The work that you must do again each time that a condition occurs is in `chores/`.
Its summary table is `dashboard/chore-summary.md`.
When you must find or do a chore, read this table first.
A request that gives the name of a skill is not a chore.
To add, change or do a chore, follow [chore-rules.md](skill-groups/common/rules/chore-rules.md).
After a change, run this command from the root:

```bash
python skill-groups/common/scripts/check_chores.py --summary dashboard/chore-summary.md --chores-dir chores --vault .
```

## Replies

At the end of each reply in the chat, write the tasks that the reply is for.
A subagent also does this at the end of its report.
Put a horizontal rule on a line of its own.
Then write the line `> 📌 **對應 task**：`, and after it, one line for each task:

```
> 📌 **對應 task**：
> - Task 126 - 建立 c4 skill：讀 RSDC 畫出 C4 model，用 Structurizr 看圖（改寫規則）
> - Task 129 - 修正 check-skill run 261115.7 找到的 3 個 checker 缺陷（只提到，未動）
```

- Write each task that the reply does work on or gives information about.
- Write the line of each task as `> - Task N - <title>（<work>）`.
  Do not put `[[` and `]]` around `Task N`.
- For `<title>`, use the title of the task in the summary table of the tasks.
  If the title is long, you can remove words from it, but do not add or change words.
- For `<work>`, write the work that the reply did on the task.
  For a task that the reply only names, write `只提到，未動`.
- Put the lines that have `只提到，未動` after the other lines.
- If the reply is for no task, write only the line `> 📌 **對應 task**：無` after the horizontal rule.
- Do not write a different line after these lines.
- This rule does not apply to a commit message or to a file.

## Settings of This Agency

A change in the `common` skill group can make work for a Forge, or a `FAIL` in a check of a Forge.
For such a change, add an entry to [CHANGES.md](skill-groups/common/CHANGES.md).
Each Forge does the chore [follow-gestalt](chores/follow-gestalt.md) for these entries.

## Branches

The local `main` contains only the snapshots that go to GitHub.
Do not commit on it.

The commits before 2026-10-30 are in the tag `archive/master`.
The commits before each subsequent release are in `archive/<branch>-<yymmdd>`, for example `archive/m1-261030`.
A day can have more than one release or pull.
Then more tags keep the commits of that day, for example `archive/devbox-261113-1` and `archive/devbox-261113-pull`.
To find a hash that a document refers to, look in all these tags.

To publish, follow the steps of [publish-gestalt](chores/publish-gestalt.md).
A snapshot of [publish-gestalt](chores/publish-gestalt.md) also has no `Co-Authored-By` line.
