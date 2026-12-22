# write-knowledge

> [DFD.md](../../references/DFD.md)  `2026-12-22`  `9ecd108c28ef`
> [md-style.md](../../rules/md-style.md)  `2026-12-22`  `686e306bbbe6`
> [skill-writing.md](../../rules/skill-writing.md)  `2026-12-22`  `d74f1255724a`
> [task-rules.md](../../rules/task-rules.md)  `2026-12-22`  `06d497ed580b`
> [save_step.md](../../scripts/save_step.md)  `2026-12-22`  `0a0f9a78d561`
> [gen_task_knowledge.md](../../scripts/gen_task_knowledge.md)  `2026-12-22`  `0be4cc8477d0`
> [explain-findings/SKILL.md](../explain-findings/SKILL.md)  `2026-12-22`  `aad91d8bbe19`
> [SKILL-tmp.md](../../templates/SKILL-tmp.md)  `2026-12-22`  `b4bd3fb4b92c`
> [README-tmp.md](../../templates/README-tmp.md)  `2026-12-22`  `1165b61c83fa`

Read this README.md before you change the skill.
Make each change that "When the Skill Is Changed" names, and then do the checks that it gives.

The paths in the diagrams are short: `write-knowledge/` is `skill-groups/common/skills/write-knowledge/`, and `common/` is `skill-groups/common/`.

# Overview

The skill reads one task from its background to its log, and finds the content that stays useful after the task.
Use it when a task is complete, or when `dashboard/task-knowledge.md` shows ⚠️ or `—` in its column 知識更新.
It writes only the knowledge chapter of the task; the chore [knowledge-to-wiki](../../../../chores/knowledge-to-wiki.md) writes that knowledge into the LLM wiki.

Each step of the Workflow in [SKILL.md](SKILL.md), with the same name as its heading.

| Step | Does | Reads | Writes |
|---|---|---|---|
| Step 0 - Warmup | finds the configuration and the task number, and starts the run | config.yaml, the prompt | the run record |
| Step 1 - Choose the Task | lists the tasks to examine when the prompt gives none, and tells if the knowledge is stale | the task files, the task summary | nothing |
| Step 2 - Find the Candidates | reads the full task, compares it with the criteria, the wiki and the rule docs | the task file, the wiki, the rule docs | nothing |
| Step 3 - Let the User Select | runs explain-findings to make a review page, and reads the choices of the user | the candidates | the review page, in the run of explain-findings |
| Step 4 - Write the Knowledge Chapter | writes the selected candidates and the stamp | the selection, task-rules.md | the knowledge chapter of the task file |
| Step 5 - Check and Commit | makes the table again, checks the tasks and offers the commit | the task files, the task summary | dashboard/task-knowledge.md |

The directory of the skill has no file other than SKILL.md that a step uses.

# When the Skill Runs

## Dataflow

It is a DFD in the notation of [DFD.md](../../references/DFD.md).

The name of each step is the same as its heading, with its number.

```mermaid
flowchart TB
    USER{{"User"}}
    PROMPT>"Prompt"]
    CONFIG[/"config.yaml"/]
    SUMMARY[/"Task summary"/]
    WIKI[/"LLM wiki: write-topic"/]
    RULES[/"Rule docs"/]
    TASK[("Task file")]
    CHOSEN>"Task number"]
    CAND>"Candidates"]
    PAGE[("Review page of explain-findings: findings.yaml, findings.html, answers.json")]
    SEL>"Selected candidates"]
    TABLE[("dashboard/task-knowledge.md")]

    USER --> PROMPT
    PROMPT --> S0(["Step 0 - Warmup"])
    CONFIG --> S0
    S0 --> CHOSEN
    CHOSEN --> S1(["Step 1 - Choose the Task"])
    SUMMARY --> S1
    TASK --> S1
    S1 --> CHOSEN
    CHOSEN --> S2(["Step 2 - Find the Candidates"])
    TASK --> S2
    WIKI --> S2
    RULES --> S2
    S2 --> CAND
    CAND --> S3(["Step 3 - Let the User Select"])
    S3 --> PAGE
    PAGE --> USER
    USER --> PAGE
    PAGE --> S3
    S3 --> SEL
    SEL --> S4(["Step 4 - Write the Knowledge Chapter"])
    RULES --> S4
    S4 --> TASK
    TASK --> S5(["Step 5 - Check and Commit"])
    SUMMARY --> S5
    S5 --> TABLE
    TABLE --> USER
    SEL --> S5

    linkStyle 13,14,16,19,21,22,23,24 stroke:#2563eb,stroke-width:2.5px
```

How to read the diagram:

- A parallelogram is an external input, a flag is one-run data, and a cylinder is a record.
  The skill also writes the run record, and the diagram does not show this record.
  A rounded box is a step.
- A hexagon is a role external to the skill: the user, who supplies the prompt, selects the candidates and reads the table.
- A solid arrow moves data, in the direction in which the data moves.
- A blue arrow moves data that goes into a record, or that becomes the content of a record.
  All the other arrows are black.
- The review page is a record, because explain-findings keeps its files in its Working Dir, and a new session can continue from them.
- The arrow from the selected candidates into Step 5 is the answer to the question about the commit.
- The wiki is an external input, because this skill reads it and never writes it.
- Step 1 gives the task number again when the user selects a task from its list.

## Step Purposes

- Step 0 - Warmup
  It settles the paths of the workspace one time, thus the subsequent steps operate the same way in each Forge.
- Step 1 - Choose the Task
  It stops a run on a task that did not change before the full task is read, which is the most expensive part of a run.
- Step 2 - Find the Candidates
  It makes the decision with no text written, thus a weak candidate does not get into the task because its section was already written.
- Step 3 - Let the User Select
  It is the only point where the user decides, thus nothing that the user did not see goes into the task.
- Step 4 - Write the Knowledge Chapter
  It is the only step that writes the task file, thus the stamp always comes after the last change.
- Step 5 - Check and Commit
  It finds a format problem of the chapter in the same run, before the chore reads the chapter.

## Files Each Step Uses

**Step 1, Step 4 and Step 5 run a script, Step 3 runs the skill explain-findings, and Step 2 runs none**, because to find knowledge an agent must read and judge the text, while the fingerprint, the table and the check are fixed computations.
Each step also runs `common/scripts/save_step.py`, but only to record the run.

```
Step 0 - Warmup
  reads   config.yaml: skillGroups, llmWikiDir, tasksDir, taskSummary
  checks  that the scripts and the rule doc of CONFIGURATION exist

Step 1 - Choose the Task
  runs    common/scripts/knowledge_stamp.py due, when the prompt gives no task
          └─ reads the task files and the task summary
  runs    common/scripts/knowledge_stamp.py state
          └─ reads the task file

Step 2 - Find the Candidates
  reads   the full task file, and the knowledge chapters of its related tasks
  reads   the topics of {llmWikiDir}/write-topic/ and the rule docs

Step 3 - Let the User Select
  reads   the candidates of Step 2
  runs    common/skills/explain-findings: page, and answers when the user made the choices
          └─ writes checkpoints/explain-findings/{yymmdd}.{N}/
  runs    common/scripts/knowledge_stamp.py state, after the answers

Step 4 - Write the Knowledge Chapter
  reads   common/rules/task-rules.md
  writes  the knowledge chapter of the task file
  runs    common/scripts/knowledge_stamp.py stamp
          └─ writes the stamp into the task file

Step 5 - Check and Commit
  runs    common/scripts/gen_task_knowledge.py
          └─ writes dashboard/task-knowledge.md
  runs    common/scripts/check_tasks.py
  runs    common/scripts/commit_own.py, on the yes of the user
```

No run reads this README.md.

# When the Skill Is Changed

`⇄`: the two files change together.
`─▶`: one file depends on the rules or the format of the other.

```
write-knowledge/SKILL.md
 ├─⇄ write-knowledge/README.md
 │     the Dataflow, Step Purposes and Files Each Step Uses name each step exactly as its heading:
 │     a step added, removed or renamed changes all three
 ├─⇄ common/scripts/knowledge_stamp.py: its commands due, state and stamp, and the words that it prints
 │     └─⇄ common/scripts/test_knowledge_stamp.py: the cases that examine the script
 ├─▶ common/skills/explain-findings/SKILL.md: its commands page and answers, and the files of its run
 ├─⇄ chores/knowledge-to-wiki.md: the chore that puts into the wiki what this skill writes
 ├─▶ common/rules/task-rules.md: the format of the knowledge chapter and of its stamp
 ├─▶ common/scripts/gen_task_knowledge.md: the column 知識更新 of the table
 ├─▶ common/rules/skill-writing.md: how the steps are written
 └─▶ common/rules/md-style.md: one sentence on each line
       └─ checked by reformat_md.py and check_reformat.py

write-knowledge/README.md
 └─▶ common/references/DFD.md: how the Dataflow is drawn
       a step or a piece of data added or removed redraws the DFD and renumbers its blue arrows

the templates and the tools
 ├─▶ common/templates/SKILL-tmp.md and README-tmp.md: the structure gen-skill writes from
 └─ common/skills/check-skill: checks SKILL.md and this file against the two templates

outputs already written
 └─ the stamps in the task files: a change to the fingerprint of knowledge_stamp.py makes each of them stale
```

After a change, do the checks that apply to it:

- `run_skill_checks.py write-knowledge`: it gives no `[FAIL]` line, and you read each `[WARN]`.
- `/check-skill write-knowledge`: each check shows no problem, or you make a decision about each result.
- `test_knowledge_stamp.py` and `test_gen_task_knowledge.py`: each case passes.
- Run the skill on a complete task that nobody examined, select some of the candidates, and make sure that only these are in the knowledge chapter.

# Tracked Dependencies

To keep SKILL.md short, this README.md gives the files external to the skill that SKILL.md depends on.

```
write-knowledge/README.md
  ─▶ common/references/DFD.md
  ─▶ common/rules/md-style.md
  ─▶ common/rules/skill-writing.md
  ─▶ common/rules/task-rules.md
  ─▶ common/scripts/save_step.md
  ─▶ common/scripts/gen_task_knowledge.md
  ─▶ common/skills/explain-findings/SKILL.md
  ─▶ common/templates/SKILL-tmp.md
  ─▶ common/templates/README-tmp.md
```

When `depends_on.py check` shows a file as CHANGED, make SKILL.md and this README.md agree with the change.
Then record the file again with `depends_on.py record`.
