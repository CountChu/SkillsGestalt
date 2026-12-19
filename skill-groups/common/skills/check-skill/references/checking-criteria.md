# Checking Criteria

> [[README-tmp]]  `2026-11-28`  `d286787c0562`
> [[skill-writing]]  `2026-11-29`  `3896781eec79`

The rubric the `check-skill` skill applies.
**This file owns the criteria** — what each check looks for, and where the line between an issue and a recommendation falls.
`SKILL.md` owns the workflow that runs them: which check runs, what it reads, and what it writes.
A new or changed criterion is a change to this file, never to a step.

Read only the sections for the checks the run selected.
Each check carries a number, and each of its criteria is addressed as `<check>.<n>` — `1` is the whole `Template alignment` check, `1.3` is its third criterion alone.

## Rules that apply to every check

- **Classify every finding as an issue or a recommendation.**
  An **issue** breaks a contract the checked skill committed to — its template, its `config.yaml`, its own description, its own glossary, or the limits of the skill loader that has to accept it.
  A **recommendation** works as written but drifts from the reference; it never blocks, and the author may decline it.
- **Cite the file and the line, and quote the offending text.**
  A finding that cannot be pinned to a line is not reportable — never infer a violation from a skill's name, age or reputation.
- **Never invent a value.**
  Base every conclusion on the input the step names.
  When something cannot be judged from the available text, record it as `unknown` and say why instead of guessing.
- **A fact's `region` decides whether it is judged.**
  Judge the `body` region only: a literal path or a plain-prose phrase in `frontmatter` or `prompt_examples` is written without the config or the glossary in view and is intentional.
  The one exception is a check whose subject *is* the frontmatter — `Description accuracy` reads the `description` field itself.
- **A fact from outside `SKILL.md` carries no region.**
  It carries its `file`, its `kind` (`script`, `reference`, `template`, `twin`, `skill config`, `doc`, `other`) and the `backticked` / `fenced` / `commented` flags instead, and those are what say whether the path is being *used* or merely *shown*.
  The `readme_shape` and `dataflow` facts are of the skill's `README.md`: their line numbers are lines of that file, and a finding against one cites `README.md`.

## 1. Template alignment

**Why it exists** — it isolates the one question the template can answer, shape, so a structural defect is still reported in a skill whose prose reads faultlessly.

The two templates are the reference — `SKILL-tmp.md` for `SKILL.md`, `README-tmp.md` for `README.md` — **not a straitjacket**.
A skill may legitimately omit a template section it does not need — a Handoff file line in a skill whose output no other skill reads, a `.venv` line in a skill that runs no script.
Report a missing section only when the skill plainly needs it.

1. **Frontmatter** — does it parse as YAML, does `name` match the directory name, is a non-empty `description` present, and does each stay within the limits the skill loader documents ([VS Code: Agent Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)) — `name` at most 64 characters of lowercase letters, digits and hyphens, `description` at most 1024 characters?
   Read `name_chars`, `name_charset_ok` and `description_chars`.
   `lint_skill.py` rule 17 decides whether the frontmatter parses as YAML: each `[FAIL]` line of rule 17 in **lint.txt** is an issue, because the loader then does not find the skill, or reads a different description.
   **A value over a limit is an issue however well the rest of the skill reads**: the loader skips the skill with no error and no diagnostic, so it never appears among the available skills and cannot be selected at all — and a file that is otherwise well formed leaves no other criterion anything to catch.
   Beyond those limits, check presence and structure only — **never judge what the description says**.
2. **Required headings** — is every heading listed in `required_headings` present in `SKILL.md`, in the template's order, and every heading listed in `readme_shape.required_headings` present in `README.md`, in README-tmp.md's order, under a title that is the skill's name?
   Those are the templates' own headings, so judge against them and never against a remembered list.
   Read `missing_headings`, and `readme_shape.missing_headings`, `heading_order_ok` and `title_is_skill_name`.
   A missing `# TERMINOLOGY` or `# DEDICATED TERMINOLOGY` is an issue whenever the steps lean on nouns the skill never defines — which is nearly always; only a skill with no domain vocabulary of its own may omit the dedicated one.
   A missing `# CONFIGURATION` is an issue for any skill that writes an MD report or step files, since their paths have nowhere else to live.
   **A skill with no `README.md` (`readme_shape.has_readme: false`) has one issue here, not one for each section it lacks**: its Dataflow, its Step Purposes and what changes with it have nowhere else to live, and check 6 has nothing to judge.
   A missing `## Dataflow` in a `README.md` is an issue for every skill, for the reason check 6 gives.
   A missing `# Overview` in a `README.md` is an issue here; criterion 23 judges what the chapter holds.
3. **Glossary placement** — does `terms_defined_in_configuration` name a term that `# CONFIGURATION` defines rather than merely gives a path for?
   `# CONFIGURATION` carries concrete values; the glossary owns definitions.
   A `- **X** — <path>` line is correct there; a `- **X** — <what X means>` line belongs in `# TERMINOLOGY` or `# DEDICATED TERMINOLOGY`.
   A line that gives one file has the file name as its name, as `- **DFD.md** — <path>`, and a line that gives the `SKILL.md` of another skill adds the skill directory, as **chinese/SKILL.md**: two skills then give one file one name.
   A different name for one file, such as **DFD notation**, is a recommendation, and its fix renames it in `# CONFIGURATION` and in every step that uses it.
   A line that gives more than one file or a directory, such as the Working Dir line, keeps a name of its own.
   A term of `# TERMINOLOGY` or `# DEDICATED TERMINOLOGY` that stands for one script or one data file has the file name as its name too, as **gate.py** or **review.html**, and a different name for it is a recommendation too.
   A name keeps a form of its own, and is not a finding, when the file name would name a different file of the same skill too, as **skill config** for the `assets\config.yaml` of imp-app beside the workspace `config.yaml`, when it is the name of a role or a component, as **mountable handler** in imp-app, or when a rule doc or a message of a script of the same skill uses the name too, as **lifecycle record** in imp-app.
   Such a definition is a recommendation: the skill runs the same, but the glossary owns definitions, and a second one drifts from the first.
   `# CONFIGURATION` gives its lines in the template's order: the tools, then the Working Dir line, then the last outputs; a line out of that order, such as a template among the outputs, is a recommendation.
   It gives every tool that a step uses, such as a script, a reference or another skill, also when only one step uses it.
   A tool that a step names with its path and `# CONFIGURATION` does not give is a recommendation: the fix adds its line and uses the bold file name in the step; the path in the check of Step 0 that the file is there is not a finding.
   The Working Dir lines of the working-data group are criterion 15's to judge.
4. **MUST FOLLOW contract** — does it declare the step-by-step rule and its output contract (MD report / step files, or an explicit statement that it produces neither)?
   Without this, the first save of Step N has no `--prompt` and no `--model`, and the run record does not record the command: it is an issue.
   Does it also give an Obey line, in the form of SKILL-tmp.md, for each reference whose rules hold across the run, as `Obey [run-data-rules.md](…) for the Run Number, …`?
   A reference holds across the run when two or more steps follow it, or when a rule of it holds in every step, as c4-modeling-rules.md does for c4: its Steps 1 to 4 follow it, and its rule to read only the source of the app holds in every step.
   A reference that has no Obey line is a recommendation: the steps can still name it, but no line tells a run that the rules hold in each step, and a writer then copies them into `# MUST FOLLOW`, which criterion 4.4 reports.
   A reference that one step reads for its own work, as the criteria that Step 3 of check-skill applies, needs no Obey line.
   The no-forward-reference rule and the script-versus-judgement rule are not declared here: [skill-writing.md](skill-groups/common/rules/skill-writing.md) holds them for every skill, criterion 7 judges the first in the steps themselves, and criterion 12 the answer to the second.
   Does each step save with save_step.py, and does the last step of each path that ends a run save with `--last`?
   `lint_skill.py` rule 15 decides a `# Workflow` in which no step runs save_step.py: each `[FAIL]` line of rule 15 in **lint.txt** is an issue.
   Read `template_shape.step_saves`: for each step, each line of its section that saves (`saver_lines`): a line that names **save_step.py** or the **step saver** in bold, that gives a save_step.py command with `--new-run` or `--step`, or that is ``- Save `step_N.yaml` with save_step.py``; whether that line or a line indented under it gives `--last` or `--stopped`, and whether one of them gives `--last` (`has_last`).
   The Workflow tells where a path ends: at its last step, at a step that the command routes a run to and that ends the run, as each step of a command of imp-app, and at a step after the last step that saves a completed run again, as Step 6 of check-skill.
   A step with no save, and the last step of a path with no `--last`, are an issue: [save_step.md](../../../scripts/save_step.md) records a run as `stopped` until a save gives `--last`, so the run record says that a complete run stopped, or that a run stopped at a step that it already ran.
   A save with `--stopped` stops the run before the end of its path, and needs no `--last`.
   A step that tells the run to write the run record itself, as `result: stopped`, `stopped_at` or `end`, and not with save_step.py, is an issue: the record keeps the `stopped_at` of the step that saved before, and gives no cause, as only a save with `--stopped` writes them.
   A line that only tells what save_step.py writes into the run record is not such a step.
   A line that only gets the Run Number or a `{K}` from save_step.py, as with `--next-k`, is not a save of the step.
   A line that only describes save_step.py, or gives its path in Step 0, is not in `saver_lines`; when a step saves with a line in a different form, read its section before you report that it has no save.
5. **Step 0 - Warmup** — does it exist, is it titled `Warmup`, and does it resolve everything the later steps actually use?
6. **Step numbering** — do the `## Step N` headings run contiguously from 0, with no duplicated or skipped number?
7. **Forward references** — does any step **depend** on a step that comes after it?
   **lint.txt** lists each of these as a `[WARN]` of `lint_skill.py` rule 9; judge each one as this criterion says.
   Judge each entry in `forward_references` against what the reference does: naming a later step to route control flow (`skip ahead when Step N found nothing`) is allowed, borrowing a later step's output is an issue.
   `other_document_steps` holds each later Step N that the scan takes as a step of a different skill or document, with its `reason`: `named_before`, `quoted` or `no_such_step`.
   A bold name or a code span names a document for `named_before` only when the file also writes it before a Step N and an italic title.
   After any other name, as in "the **Run Number** Step 0 got", the Step N is a step of this skill.
   An entry of `no_such_step` whose line names no different skill or document is a wrong step number of this skill: an issue.
8. **Leftover placeholders** — is any `{PLACEHOLDER}` token still present, in `SKILL.md` or, read from `readme_shape.placeholder_tokens`, in `README.md`, or any placeholder in a retired form, read from `old_placeholder_tokens` in `leftovers` and in `readme_shape`?
   A token left behind from a template is always an issue; a token the step is *showing* rather than using is not — read `backticked` and `fenced`, which say whether it sits in an inline-code span or a fenced block.
   A placeholder in a retired form is always an issue, shown or not: the fix is `{python} {skillGroups.common}/scripts/placeholders.py convert <file>`, which converts it in the file and its twin.
   When the skill writes files from a template, read also the rule its steps give for a leftover placeholder: a rule that also matches a token the template keeps or a step writes on purpose, such as `{N}` in `{yymmdd}.{N}`, has a run remove that token, and is an issue.
9. **Prompt Examples** — is there at least one `/`-invocation example, and does the workflow actually parse what the examples show?
10. **Step Purposes** — does `README.md`'s `## Step Purposes` list every `## Step N` of `SKILL.md`, named exactly as its heading and in its order, each with its Purpose indented beneath?
    Read `readme_shape.step_purposes`: `steps_missing`, `items_not_steps`, `items_without_purpose` and `order_ok`.
    A step left out or misnamed, or one with no Purpose, is an issue: the Purpose is the one record of why the step exists, and [skill-writing.md](skill-groups/common/rules/skill-writing.md) puts it there and nowhere else.
    Judge what it says too: a Purpose that restates the step's instructions instead of saying why the step exists *as a step* is a recommendation, since skill-writing.md calls that a second copy that will drift.
11. **What a run does not need stays out of `SKILL.md`** — does `SKILL.md` still hold a `# Dataflow` or `# Steps at a Glance` section, a `- **Purpose**:` line, the paragraph that introduces the Purposes, or a bold sentence that answers the scripted-versus-not rule, and does it link to `README.md`?
    `lint_skill.py` rule 8 decides a link to `README.md`: each `[FAIL]` line of rule 8 in **lint.txt** that names a link is an issue.
    Read `readme_shape.readme_content_in_skill_md`: `found` and `links_to_readme`.
    A `found` item of the kind `scripted rule` is a bold sentence that tells whether a step runs a script, as **No script for this step**; confirm that it says which steps run a script and why, since [skill-writing.md](skill-groups/common/rules/skill-writing.md) gives that answer once, in Files Each Step Uses, and a bold sentence that tells a step what to do, as an instruction for a skill that the step writes, is not one.
    Each is an issue: every run loads the whole `SKILL.md`, a second copy beside the one in `README.md` drifts from it, and a link leads a run into a file that holds nothing a run needs.
    The fix moves the content into `README.md`, or deletes it when `README.md` already holds it.
12. **Files Each Step Uses** — does `README.md`'s `## Files Each Step Uses` answer the scripted-versus-not rule once, in a bold sentence that agrees with its tree, and name every step exactly as its heading in its tree?
    `lint_skill.py` rule 13 gives a `[WARN]` when a step saves or writes a file that the tree does not give for it; judge each one, and a file that the tree gives with another name is not a finding.
    Read `readme_shape.files_each_step_uses`: `answers_scripted_rule`, `scripted_rule`, `steps_missing`, `items_not_steps`, and the `runs` of each of its `steps` — the programs the step itself runs, not those a script it runs starts.
    A step left out or misnamed is an issue: a reader matching the tree to the Workflow either cannot find the step or finds a different one.
    A step that the sentence says runs no script while its `runs` lines name one is an issue, and so is the reverse: the reader is told something false about what the step runs.
    A program that the section's prose sets apart is no disagreement — a script a step runs only to record the run or to mark the dashboard — and neither is another skill a step hands its work to.
    A missing answer is a recommendation, since the steps still say what each one runs.
13. **Tracked dependencies** — is every file that `README.md`'s header quote declares still as it was when it was recorded?
    Read `readme_shape.header_quote`: each entry carries the status `depends_on.py check` gives it.
    A `MISSING` entry is an issue: the link names no file, so the dependency it declares is not tracked at all.
    A `CHANGED`, `NO_RECORD` or `NOTHING_CITED` entry is a recommendation: a file the skill depends on changed, or was never confirmed, since anyone checked that the skill still holds — the fix is to read what changed, bring `SKILL.md` and `README.md` in line, and record it again with `depends_on.py record`.
    A `README.md` with no header quote, or one whose header quote `depends_on.py` cannot read (`error`), is an issue: every skill depends at least on its two templates and skill-writing.md.
    Judge in the same way the header quote of each other Markdown file of the skill — a reference, a template, a twin, `SKILL.md` itself — read from `readme_shape.other_header_quotes`, and cite that file: a reference that records a file that changed is as stale as a `README.md` that does, as a `checking-criteria.md` of check-skill whose [[README-tmp]] is `CHANGED`.
    Only `README.md` must have a header quote; another file without one is not a finding.
    Never judge a fingerprint by eye; the status is the script's.
    Read `readme_shape.unlisted_links` too: each file outside the skill that `SKILL.md` links to and the header quote does not declare.
    One with a `through` is tracked through the declared file that names it, as DFD.md tracks data-types.md, and is no finding; one with none is a recommendation, since a change to it reaches no record: the fix is to declare it in the header quote and in Tracked Dependencies.
14. **The README's twin** — when `SKILL.md` has a 繁體中文 twin (`readme_shape.skill_has_twin`), does `README.md` have one too (`readme_shape.has_twin`)?
    A missing `README-tw.md` is an issue: [skill-writing.md](skill-groups/common/rules/skill-writing.md) asks for it, and `lint_skill.py` rule 8 gives a `[FAIL]` for it in **lint.txt**.
15. **One Working Dir** — does `# CONFIGURATION` give at most one Working Dir, and does the skill call it the Working Dir after `# CONFIGURATION`?
    `lint_skill.py` rule 2 decides two Working Dir lines: each `[FAIL]` line of rule 2 in **lint.txt** is an issue.
    Read `template_shape.working_dir`: `configuration_lines`, `kinds` and `names_after_configuration`.
    Two Working Dir lines, or two kinds — a Temp Dir and a Checkpoint Dir — are an issue: [run-data-rules.md](../../../rules/run-data-rules.md) gives a run one Working Dir, and the writer of the skill selects one of the two.
    A line named `Temp Dir` or `Checkpoint Dir` in place of `Working Dir` is a recommendation; the fix is ``- **Working Dir** — the Temp Dir, `temp\<skill>\{yymmdd}.{N}\` `` or ``- **Working Dir** — the Checkpoint Dir, `checkpoints\<skill>\{yymmdd}.{N}\` ``, followed by what the line already says the directory holds.
    A generic `Temp Dir` or `Checkpoint Dir` in the body after `# CONFIGURATION` is a recommendation: the fix is `Working Dir`, and a full path to a file in it, such as `checkpoints\<skill>\{yymmdd}.{N}\step_3.yaml`, becomes `step_3.yaml` in the Working Dir.
    A name the skill only *shows* (`backticked` or `fenced`), or one that names the two kinds where they are the subject, as when a skill asks a writer to select one, is not a finding; a command example may keep a concrete path that a script needs.
    Does what the Working Dir line says that the directory holds agree with what the steps and the scripts that they run write into it?
    Read the `continuation` of each `configuration_lines` item, the lines indented under it, the whole `SKILL.md` and each script that a step runs.
    A file that the line names and that nothing writes, a content that the line gives a file and that the file does not hold, or a file that a step or a script writes there and that the line leaves out, is a recommendation, as a line of c4 that says that `check.json` holds the output of each structurizr command, where `check_dsl.py` writes that output into `validate.txt`, `inspect.txt`, `export.txt` and `previous-export.txt`, and the line names none of them: a reader who looks for the output looks in the wrong file.
    A group that the line names, as the step files, covers each file of the group.
    Read also `template_shape.named_data_files`: each file name in backticks that `# MUST FOLLOW` or `# CONFIGURATION` gives, as the list of the data files of a skill, with each step whose section names the file (`named_by_steps`), where `{K}` and `K` are one name.
    The list leaves out a name that no step names when it is a file of a skill group, as `lint_skill.py` or `gate.md`, a twin, `*-tw.md`, or the step file, `step_{N}.yaml`; a placeholder that no step writes, as `{command}` in `{command}-{K}-server.log`, stands for any name, but not for a different file of the list.
    A data file of the Working Dir that the list names and that no step writes, as a `reverse-{K}-parity-wireframe.txt` that the MUST FOLLOW of imp-app named while no step wrote it, is a recommendation, for the same cause: a reader who looks for the file finds nothing.
    A file of the list that is no data of the run, such as a rule doc, a template or a file of the app, is not a finding.
    A skill that writes no working data has no Working Dir line, and that is not a finding.
16. **Leftover links and scripts** — does every `skill-groups` or `{skillGroups.…}` link of `SKILL.md` resolve — the second once `config.yaml` gives its value —, does every script that `SKILL.md` names exist, and does `SKILL.md` name every script of the skill?
    Read `leftovers`: `broken_github_links`, `scripts_named_but_missing`, `scripts_on_disk_not_named` and `scripts_that_are_stubs`.
    A link that resolves to no file is an issue: a run that follows it finds nothing.
    A named script that is missing is an issue when a step runs it from this skill; a name that a step gives as a file of a different skill, of the skill a run works on, or of what the run writes — such as the `server.js` that imp-app writes into an app — is not a finding.
    `scripts_named_but_missing` leaves out a name that starts with `__`, such as the `__init__.py` of a Python package that imp-app writes into an app, and a script in the `scripts\` of a different skill.
    A script of the skill that `SKILL.md` never names is a recommendation, unless a script that a step runs imports it: no step runs it, so it is left over, or a step lost its command.
    A test script, `test_*.py`, that no step runs is not a finding: a person runs it after a change, as the README tells, and `scripts_on_disk_not_named` leaves it out.
    A script that a step runs and that is still a stub, listed in `scripts_that_are_stubs` — one whose text says that it is not written yet, as the stub that gen-skill writes does — is an issue: the step cannot run until someone writes the script.
17. **Shared terms** — does each term of `# TERMINOLOGY` mean what SKILL-tmp.md defines it to mean?
    Read `terminology.shared_terms`: each term with its definition, and, when the template defines it, the template's (`template_text`) and whether the two have the same words (`same_words`).
    The template's `# TERMINOLOGY` holds the terms that mean the same thing in every skill, so a definition that says something else is a recommendation: the term then means one thing in this skill and another in the rest.
    Other words for the same meaning are not a finding, and neither is the skill's own name or a value of its own in place of a placeholder of the template.
    A term the template does not define belongs in `# DEDICATED TERMINOLOGY`, a recommendation.
18. **Programs that use an LLM** — does a script that a step runs, or a command that a step runs, use an LLM?
    `lint_skill.py` rule 10 decides an import of an LLM client in a script: each `[FAIL]` line of rule 10 in **lint.txt** is an issue, and the agent judges only the other ways.
    Read each script that a step runs, and the commands of the steps.
    A program uses an LLM when it imports an LLM client, such as `anthropic` or `openai`, sends a request to the API of an LLM, or starts an agent, such as `claude -p`.
    Each one is an issue: [skill-writing.md](skill-groups/common/rules/skill-writing.md) keeps every program that a skill operates free of an LLM, and work that needs one is a step that the agent does by the instructions of `SKILL.md`.
    An LLM that a program names only in a comment, a docstring or a text it prints is not a finding.
19. **Step numbers in scripts** — does each step number that a script of the skill gives still name the step that it means?
    Read `template_shape.script_step_references`: each script whose text names a `Step N`, with each such line, and `run_by_steps`, the steps whose section names the script, by its name or by the bold term of the glossary whose definition opens with it, as **lifecycle.py** in imp-app.
    A script that says which step runs it, or what a step does with its output, names a step of `SKILL.md`: judge the number against `run_by_steps` and the step headings, and leave out Step 0, which names each script only to find it.
    A number that names no such step, or a step other than the one that it means, is a recommendation, as an `open_viewer.py` of c4 whose docstring says that it is for Step 5, where Step 6 runs it: the script runs the same, but a reader looks for it in the wrong step, and the number stayed behind when the steps were renumbered.
    A `Step N` of another document, such as a step of a skill that the script writes or checks, is not a finding.
    A script writes such a step between double quotes, as `"Step 0"`, and `script_step_references` leaves it out; a `Step N` of another document without them is listed, and is a recommendation, with the double quotes as its fix.
20. **Steps and the scripts they run** — does what a step says of a script that it runs agree with what the script does?
    Read each step that runs a script, of the skill or of the `scripts\` of a skill group, and the script itself: each `[PASS]`, `[FAIL]` or `[WARN]` condition that the step gives, each output that the step says the script prints, its exit status and each file that the step says the script writes.
    A check that the step says the script makes, and that the script does not make or makes only in some of the cases that the step names, is an issue: a run trusts a check that does not occur, as a Step 3 of chinese that said a `> 技術用字：` line without its `。` fails, where `check_parity.py` passed the line without it.
    A check, an output, an exit status or a file that the script gives and the step does not name, or names otherwise, is a recommendation: the run works, but the agent does not know what to do with that result.
    A list of examples, after "as" or a dash, that names only some of what the script gives is not a finding when the step does the same with each result.
    When a step tells what to do on a `[WARN]` or an exit status of the script, read each line of the script that prints that `[WARN]` or gives that exit status, so that the step covers each cause.
    How the script does its work — its functions, its patterns, the order of its checks — is not a finding.
21. **Formats that a later check requires** — does the step that writes a file tell the agent each format that a script of a later step, or of the same step, requires of that file?
    Read each script that a step runs to check a file that an earlier step, or the same step, writes, and the instructions of the step that writes the file.
    A format on which the script fails or warns — a line that it must find, a separator, a closing mark, a count — and that neither the writing step nor a reference that it has the agent obey gives, is a recommendation: the agent learns the rule only when the check fails, as a Step 2 of chinese that did not say how to write the `> 技術用字：` line that `check_parity.py` of Step 3 compares, with `、` between the words and `。` at the end.
    A format that the writing step gives, in its own words, through a term of the glossary or through a reference that it obeys, is not a finding.
22. **A gate before a commit** — does each step that runs `git commit` ask the user first?
    `lint_skill.py` rule 12 decides it: each `[FAIL]` line of rule 12 in **lint.txt** is an issue, because a commit that the user did not approve can put the unfinished work of the user into the history.
23. **Overview** — does the table of `README.md`'s `# Overview` give each `## Step N` of `SKILL.md`, named exactly as its heading and in its order, and does its list give the files of the skill directory?
    Read `readme_shape.overview`: `steps_missing`, `items_not_steps`, `order_ok`, `files_not_on_disk` and `files_not_listed`.
    A step that the table leaves out or misnames, or a table that does not keep the order of the steps, is an issue: a reader who starts with the Overview finds a different Workflow from the one that runs.
    A file that the list names and that is not on disk, or a file of `scripts/`, `references/` or `assets/` that the list leaves out, is a recommendation: the list is an index, and the steps still name each file that they use.
    A list that also names a different file of the skill directory that a step uses, such as a `config.yaml` of the skill, is not a finding.
    Judge what the table says too: a Reads or Writes cell that plainly disagrees with what Files Each Step Uses gives for the step is a recommendation, and a short name, as `the step file` for `step_3.yaml`, is not a finding.
    A `README.md` with no `# Overview` is criterion 2's to report, never this criterion's.
24. **Step titles** — does the title of each `## Step N` tell the main work of its step, and does the step do what its title tells?
    Read the title of each step, and then its whole section.
    The main work of a step is an output that a later step or the user uses: a file that it writes, a commit, or a question to the user.
    A script that only checks or records that output, and each update of the run record with save_step.py, is part of that work, not a different main work.
    Work that a step does only on a condition, such as a repair when a check fails, is its main work only when the step exists for it.
    A title tells the work of the agent in the step: a step that stops for the user to do a work, such as a review, names the page or the file that it gives the user, not the work of the user.
    Work that a different skill does when the step runs it, such as a commit of the chinese skill, is the work of that skill: the title names only the run of the skill.
    A title that tells work the step does not do is a recommendation, as `## Step 3 - Commit the Twin` for a step that only shows a diff.
    A step whose main work its title does not tell is a recommendation too, as `## Step 2 - Read the Files` for a step that also writes the MD report.
    Both are recommendations: the run still does what the step says, but a reader who scans the titles finds a different Workflow.
    A title that is shorter than the step, and leaves out a small part such as a display line or the save of the step file, is not a finding.
    Step 0 is criterion 5's to judge, never this criterion's.
25. **MUST FOLLOW and the steps** — does each step do what `# MUST FOLLOW` and the text of `# Workflow` before Step 0 tell of a run, of a command or of a step?
    Read the two sections, and then each step that a rule names, and each step of a command that a rule names; a rule for each command or each step applies to every step.
    A rule tells what a run, a command or a step does, does not do, or does only: what it writes, what it changes, what it leaves running, and when.
    A step that does what a rule forbids, or that does not do what a rule promises, on a path that the Workflow lets a run take, is an issue: the agent can obey only one of the two, so the run breaks the rule or skips the work of the step.
    An example is a Step 0 of imp-app that wrote the lifecycle record of an adopted app dir for each command, where `# MUST FOLLOW` and the head of `# Workflow` told that test and start write nothing into the app dir but the History.md entry of test.
    A path that the Workflow or a gate does not let a run take is not a finding: name the line that stops the run.
    The promises that a different criterion judges are not this criterion's: the saves with save_step.py and the run record (criterion 1.4), the question before a commit (criterion 1.22), and one writer for each record (criterion 6.4).
    A rule that only gives a cause, or that tells again what a step tells in its own words, is not a finding.
    A rule in the glossary is criterion 4.4's to judge, never this criterion's.
26. **Repeated lines** — does `SKILL.md` or `README.md` give a line with text two times, one line after the other?
    **lint.txt** lists each such pair as a `[WARN]` of `lint_skill.py` rule 18; judge each one.
    A pair that an edit left is a recommendation, because an agent can do the instruction of the line two times: the fix removes one of the two lines, or corrects one.
    A pair that the skill gives for a cause, such as two rows of a table with the same cells, is not a finding.

## 2. Config conformance

**Why it exists** — it makes the workspace's single source of truth enforceable: a path that should have come from `config.yaml` reads perfectly well in prose and only shows itself when something goes looking for it.

`config.yaml` is the single source of truth for `reportDir`, `llmWikiDir` and `skillGroups`.
A skill that needs either must resolve it in Step 0 rather than hardcode it.
**Not every literal path is a defect** — `checkpoints\`, `temp\`, `database\` and `packages\` live inside the workspace and are correctly written literally, and a Markdown link target such as `](skill-groups/common/rules/report-md-rules.md)`, or `]({skillGroups.common}/rules/report-md-rules.md)` as SKILL-tmp.md writes it, is a link that criterion 1.16 resolves on disk, so it is never a finding of a path criterion; criterion 4 judges only whether the link writes the root of its group literally.

Its subject is the **whole skill directory**, not just `SKILL.md`.
Criteria 1-6 judge the `config_shape` facts of `SKILL.md`; criteria 7-8 judge the `dir_config_shape` facts of every other text file in that directory — the scripts, the references, the 繁體中文 twin and the skill's own `config.yaml`.
Criterion 9 reads the whole `SKILL.md` and each reference that a step has the agent follow, since no fact holds an instruction to change a file.
A path baked into a script breaks exactly as one baked into a step does, and nothing else in a run opens those files.

1. **`reportDir` and `llmWikiDir` resolution** — if the skill writes an MD report, does Step 0 resolve `reportDir` from `config.yaml`, and if it reads or writes anything in the LLM wiki, does Step 0 resolve `llmWikiDir`?
2. **Hardcoded wiki paths** — does any body step use a literal `wiki\<skill>\` or `report\<skill>\` path instead of `{llmWikiDir}\<skill>\` or `{reportDir}\<skill>\`?
   `lint_skill.py` rule 6 decides a literal `report\` path: each `[FAIL]` line of rule 6 in **lint.txt** is an issue.
   This is an issue: the two roots are configurable, and the LLM wiki lives outside the workspace, so a literal path writes to the wrong place.
3. **Unresolved placeholders** — does the skill use `{reportDir}`, `{llmWikiDir}`, `{vaultName}` or `{skillGroups.<group>}` anywhere without Step 0 resolving it?
   A placeholder that is never resolved is an issue.
4. **`skillGroups` resolution** — does the skill reach its own directory, or another skill's, through `{skillGroups.<group>}` rather than a literal `skill-groups\...`?
   A hardcoded `skill-groups\` path breaks as soon as the skill moves between groups.
   Read `literal_group_links`: each Markdown link of `SKILL.md` that writes the root of a skill group literally, as `](skill-groups/common/rules/run-data-rules.md)`.
   Such a link resolves in a workspace that holds the group at that path, and breaks in one that does not, as in a Forge, whose `common` is in SkillsGestalt: a recommendation, whose fix is `{skillGroups.<group>}/...`.
   Read also `twin_literal_group_links`: each such link of a `-tw.md` twin under the skill directory is a recommendation too, since a person reads the twin in a workspace where the group can be elsewhere.
   A pairing line (`pairing: true`) links back to its source by the file name, as `[SKILL.md](SKILL.md)`, as chinese/SKILL.md tells; another link of `SKILL-tw.md` is written as its source writes it, through `{skillGroups.<group>}`, and one of another twin as a path relative to the twin.
5. **Absolute paths** — is a machine-specific absolute path (e.g. `C:\Users\...`, `/Users/<name>/...`, `~/...`) baked into the SKILL.md where a config key or a workspace-relative path belongs?
6. **Group placement** — does the skill sit under the `skillGroups` root its content implies: project-agnostic in `common`, project-specific in `dedi`, imported third-party in `external`?
   When `{skillGroups.common}` is outside the workspace, as in a Forge, a project-agnostic skill in a group of the workspace itself is not a finding: `common` is then a different repository, and gen-skill proposes a group of the workspace.
7. **Hardcoded paths outside `SKILL.md`** — does any script, reference, twin or other file under the skill directory bake in a literal wiki path, a machine-specific absolute path (`C:\Users\...`, `D:\...`, `/Users/<name>/...`, `/home/<name>/...`, `~/...`, or a `../` path that climbs into one), a UNC share (`\\host\share\...`) or a literal `skill-groups\` path?
   Read `dir_config_shape.hardcoded_paths`; each fact carries its `file`, `kind` and `line`.
   A path the file **uses** — a default, a constant, a fallback — is an issue: it is invisible from `SKILL.md`, so no other criterion can reach it.
   A path the file merely **shows** is not a finding, which `commented`, `fenced` and `backticked` settle — a usage example in a module docstring, a `--help` string or a fenced block is documentation, and a placeholder host (`\\host\share`) is documentation even where those flags are false.
8. **Site-specific values belong in the skill's own `config.yaml`** — its `config.yaml` is at its root or in its `assets\`; when `dir_config_shape.has_own_config` is true, a share root, a host, a vault path or a lab-specific directory is correct *there* and a defect anywhere else.
   A script that names such a path itself instead of reading it from that config or taking it as a CLI argument is an issue even while the value is right: the next machine needs a code edit rather than a config edit.
   When the skill has no `config.yaml` of its own, the value belongs in the workspace `config.yaml` or in an argument; read each file's `reads_config_yaml` lines to tell one that resolves its paths from another that bakes them in.
9. **Generated configuration** — does a step, or a reference that a step has the agent follow, tell the agent to change the workspace `config.yaml` itself, when the workspace makes that file with `gen_config.py`?
   The workspace makes it so when `config.shared.yaml` sits beside `config.yaml`, and the first line of `config.yaml` then says that `gen_config.py` made it.
   Such an instruction is an issue: the next run of `gen_config.py` writes over the change; a value for every computer belongs in `config.shared.yaml`, one for this computer only in `config.local.yaml`, and `gen_config.py` then makes `config.yaml` again.
   A step that only reads `config.yaml`, or one that runs `gen_config.py`, is not a finding.

## 3. Description accuracy

**Why it exists** — it checks the only text read before the skill is chosen, which no structural check can reach; a perfectly shaped skill with a wrong description is one that never gets selected at all.

**The description is the claim; the workflow is the ground truth.**

- **The workflow is authoritative.**
  When the description and the steps disagree, it is the description that is wrong — never report the workflow as needing to change to match the description.
  A claim that a step leaves to a reference or a script it names is judged against that file: the file's work is the step's.
- Judge **accuracy and coverage, never style**.
  Wording, tone and sentence structure are the author's call, and so is length below the 1024-character limit criterion 1.1 enforces.
  Report a finding only where the description claims something the workflow does not do, or omits something the workflow always does.
- The `description` is the only part of a `SKILL.md` read during skill *selection* — the body is read only after the skill is chosen.
  An omission here costs the user a skill that never gets picked, so weigh findings by that cost.
- Quote **both** the description's claim and the step that contradicts or omits it.
- **A fix must never push the description over that limit.**
  Naming an unstated output or action lengthens it, and a description over the limit costs what criterion 1.1 says — a worse defect than the omission it fixes.
  When there is no room, the fix names what to cut to make room.
  Its length now is `template_shape.frontmatter.description_chars`; count no characters by hand.
- **A fix must keep the frontmatter parseable YAML.**
  A fix that puts `: ` in an unquoted `description` breaks the frontmatter, and the loader then skips the skill, as criterion 1.1 says: the fix quotes the value or writes the words in a different way.

1. **Overstated** — does the description claim an input, action or output that no step performs?
   This is an issue: it gets the skill selected for work it cannot do.
2. **Unstated output** — does the skill always write something the description never names?
   Compare against what each step writes, not only against the outputs the MUST FOLLOW contract declares — MD report, step files, run record, data store, HTML page: where the contract and the description agree, only the steps show what both leave out.
3. **Unstated action** — does a step do something material the description omits, such as writing to ADO, connecting to a host, triggering a pipeline, sending mail, or mutating a shared file?
4. **Stale** — does the description still describe behaviour a step has since changed, such as a renamed output directory or a dropped argument?
5. **Trigger coverage** — would a user asking in plain language for what this skill does actually match this description?
   Name the phrasing that would fail to match.

## 4. Terminology usage

**Why it exists** — it holds the glossary to account: a term is only worth defining if the prose uses it, in the form the glossary gives and for the thing the glossary defines, a name the steps lean on is only safe once the glossary defines it, and nothing else in a run compares the glossary with the prose.

- Judge prose only.
  A term's lowercase form inside a **data key** (`store_file`, `stored`), a **CLI flag** (`--share-root`), a **user-facing string**, or a **code identifier** is correct as written — never report it.
- A variant is only a defect when it means the **same thing** as the term.
  Confirm the referent first — the same words can name a different object, and capitalising them would then invert the meaning.
- A use counts only when it means the thing the glossary defines.
  `used` lists every line with the term's words, except inside a longer term of the glossary or a file name, and the same words can name another thing, as "the `common` skill group" names one group where gen-skill's **Skill group** is the key the new skill is written under.

1. **Literal instead of term** — does a section name the raw artefact where a term is defined for it (e.g. `step_{N}.yaml` where **Step file** is defined)?
   A step that names one file of that kind is not a finding: SKILL-tmp.md has each step save its own `step_1.yaml` or `step_2.yaml` by name.
   The glossary entry that introduces the literal keeps it; every other prose use should be the term.
   A name of `# CONFIGURATION` that is the file name, as **DFD.md**, is the term itself: a link to the file, or its path in a command, is not a literal instead of it, and prose writes the file name in bold.
   A name of `# CONFIGURATION` whose definition opens with a path, as **Checkpoints** with `checkpoints\`, has its raw uses in the `literal_uses` of `terms_defined_in_configuration`: judge each as a use of a literal of the glossary.
2. **Wrong term** — does a section use one term where another is meant (e.g. naming the directory when the thing referred to lives *inside* the file)?
   This is an issue, not style: it misstates the referent.
3. **Variant spelling** — is a defined term written in a different case or form (`md report` for **MD report**, `checkpoint dir` for **Checkpoint Dir**)?
   The first letter and a plural are not a variant: a glossary label opens its bullet with a capital, as SKILL-tmp.md writes **Run record**, and running text writes it in lowercase, as SKILL-tmp.md writes the run record.
   Neither is the title case of a heading, as in `## Step 2 - Scan the Checked Skills` for **checked skill**: a heading gives each word a capital.
   Neither is the title case of a heading of another document in quotation marks, as in `"Updating a Workspace File" of **c4-modeling-rules.md**` in a skill that defines a term **workspace file**: `variants` leaves it out.
   Neither is a section name that a step gives the MD report in bold, as **Long Sections** for **long section**: a section name takes the capitals of a heading.
4. **Restated definition** — does a section re-explain what a term means, or call the thing by another name, instead of using the term?
   The glossary owns the definition; a step that repeats it will drift from it, and a reader takes another name for another thing.
   Read the whole `SKILL.md`: a restated definition or another name, such as "selected skill" for **checked skill**, does not hold the term, so no `terminology` fact shows it.
   A shortened term, such as "the template" for **SKILL-tmp.md**, is the term where it can mean only that thing in its section, and another name where it could mean two, as "the script" in a step that runs both **check_compiled.py** and the **Compiled Script**.
   A phrase that is no term can also name two things, such as "this skill" for the skill itself in one step and for the skill it writes in another: where a reader could take one for the other, it is another name, and the step should name the one it means.
   The other way round, a glossary entry that restates a rule of `# MUST FOLLOW`, of a step or of a reference that a step follows is a second copy of that rule, as an entry for **compile SOP** that repeats what `# MUST FOLLOW` says a step adds around it.
   The entry says what the thing is, and the rule stays only where it is given: two copies drift, as when one copy counts an item that the other does not.
   A step that gives a rule of a reference it follows — its condition and its result — is a second copy too, as a Step 1 of c4 that says a container of one module has that module as its component, where the c4-modeling-rules.md it follows already gives that rule.
   A reference that a step follows is one that the step names, one that an Obey line of `# MUST FOLLOW` names, or another skill that the step hands its work to.
   So a step that restates what that skill does is a second copy too, as a Step 6 of gen-skill that lists the parity check, the commit and the pairing line of the chinese skill; its fix names the skill and gives only the result that this skill needs from it.
   So is an item of `# MUST FOLLOW` that gives such a rule, as a `# MUST FOLLOW` of c4 that says to read only the source of the app and never an RSDC, where c4-modeling-rules.md already gives that rule.
   `lint_skill.py` rule 14 decides a line of `# MUST FOLLOW` that restates save_step.md, such as `stopped_at` or `result: completed`: each `[FAIL]` line of rule 14 in **lint.txt** is an issue.
   It is an issue whether it says the same as the reference or not: two copies drift, and a run follows one of them.
   A step that only names the reference, as "as **c4-modeling-rules.md** tells", or gives work of its own that the reference does not give, is not a finding.
   The fix replaces the copy with a sentence that has the agent follow the reference, never only removes it.
   In `# MUST FOLLOW`, that sentence is the Obey line of SKILL-tmp.md, which criterion 1.4 asks for.
5. **Unused term** — is a term defined but never used outside the glossary?
   Read `unused_terms`, and for every other term confirm that at least one of its uses means the defined thing; a term whose every use names something else is unused too.
   `unused_terms` also names a term that `# CONFIGURATION` defines and that no other line outside the glossary uses.
   A use in the frontmatter or in `# Prompt Examples` is no use, because the description triggers the skill and a prompt example is what the user types.
   Either the prose should use it, or the term should go.
6. **Heading consistency** — do table column headers and section names use the terms they refer to?
   Read every table header and every heading of the whole `SKILL.md`: a header that names the thing without the term is in no fact.
7. **Undefined name** — does `SKILL.md` use a name that no line of it defines, in the glossary, under `# CONFIGURATION` or anywhere else?
   Read `undefined_names`: each name of two or more capitalised words, and each term that SKILL-tmp.md's `# TERMINOLOGY` gives every skill (`template_term`), that the file uses without defining it, with every line that uses it.
   The first word of a plain line or list item is the verb of an instruction, not a part of a name: "Confirm Node is there." gives no name.
   Then read the whole `SKILL.md` for each bold name with a word in lowercase, such as **Classification table**, and judge it the same way: `undefined_names` holds only names whose every word is capitalised, so no fact shows it.
   A bold phrase that opens a rule, such as **Run this step on every run**, is not a name.
   The line that introduces a bold name with what it holds defines it, as SKILL-tmp.md introduces `**{STEP_2_TABLE} table** with columns` and a step introduces each input it parses.
   A name for something the run handles — data a step reads, writes or passes on, a directory, a record — is an issue when a step uses it, and a recommendation when only a definition or `# MUST FOLLOW` does: [skill-writing.md](skill-groups/common/rules/skill-writing.md) gives each noun the steps need one definition in the glossary, and a run that meets an undefined one guesses what it is.
   A name for nothing the run handles is not a finding: a proper name, such as Simplified Technical English, or a heading of another document.
8. **Same name in two skills** — does a name that this skill defines contradict a different skill that defines it too, or name a different kind of thing there?
   Read `cross_skill_terms`: each name of the glossary or of `# CONFIGURATION` that a different skill of a `skillGroups` root defines too, case aside, with its definition there and `same_words`.
   The scan leaves out a name that SKILL-tmp.md defines, which criterion 1.17 judges, a line of `# CONFIGURATION` that gives only a path or a link, and a name of any section that is a file name, as **DFD.md** or **gate.py**: two skills that give one file give it the same name, and a file name of each skill's own script names only that script.
   A pair with the same words is not a finding.
   Neither is a name for each skill's own thing of one kind, as **gate.py** for the gate of each skill, or **line reference** for the way the entries file of each skill gives a line: the two definitions differ only in whose thing it is, and a reader of one skill does not take it for the other.
   Neither are two definitions of one thing in other words that agree, as **structurizr** in c4 and in gen-rsdc-app.
   Compare the kind of thing that each definition names before its words: a part against a whole, a file against a directory, or one thing against a set is a different kind and never other words for one thing, as **RSDC** when one skill defines the four parts of a design document and check-rsdc defines one design document.
   When `others` holds more than one definition, judge each pair alone: a pair that agrees clears only itself, as **RSDC**, which four skills define.
   Two definitions of one thing that contradict each other, as **app name** in gen-rsdc-app, which takes it from the prompt, and in imp-app, which takes it from the app dir, where both name the design pair with it, and one name for things of different kinds, as **item** in clean-checkpoints and in reduce-md, are a recommendation: each skill runs the same, but the two skills do not agree on the thing, or a reader of both takes one thing for two.
   The fix renames the name in one of the skills, or, when the two mean one thing, makes the two definitions agree.
   The entry cites the line of the checked skill, and names the line of the other skill in its text, as `c4/SKILL.md:49`: a line reference names only a file of the skill directory.

## 5. Cross-platform compatibility

**Why it exists** — a command that works on the author's machine reads identically to one that works everywhere, and nothing else in a run ever executes the commands, so this is the only pass that asks whether they would survive a different shell.

A skill and the tools or commands that its steps, its references and its Python scripts invoke must run on Windows, macOS and Linux — or say which platform they assume.
Its steps must also run on every agent: a step names the action, never a tool that only one agent has ([skill-writing.md](../../../rules/skill-writing.md)), and never leaves out an action because one agent does it by itself.

- Judge commands the skill **invokes**, not commands it merely **shows**.
  A command in a fenced block or an inline-code span that a step, or a reference that a step has the agent follow, tells the agent to run is in scope; a command quoted as an example of what not to do is not — read `backticked` and `fenced` together with the surrounding prose.
- **A declared platform is not a defect.**
  A skill that states it runs on one platform only — one built on Outlook COM automation or a Windows Scheduled Task says so plainly — keeps its `powershell` and `cmd` commands without a finding.
  Judge the undeclared assumption, never the declared one.
- Severity: an **issue** when the skill would fail outright on one of the three platforms without saying so; a **recommendation** when a portable alternative exists and the current form merely narrows where the skill can run.

1. **Shell commands in steps** — does a command a step runs use a platform-specific builtin (`copy`, `dir`, `type`, `del`, `move` on Windows; `open`, `pbcopy`, `osascript` on macOS) without naming the equivalent on the other platforms, or stating the platform it assumes?
2. **Path separators in executable commands** — does a command the agent must execute carry `\` separators?
   A backslash path is correct in Windows shells, batch files and config values, but breaks in bash/zsh.
   Paths in prose are `Config conformance`'s subject — this criterion judges paths inside executable commands only.
   It also judges a placeholder in such a command that a step fills with a path from the prompt, such as `<original-path>`: when the prompt can give a `\` path and no step tells to write it with `/`, that is a finding.
3. **Script subprocess use** — does a Python script the skill names shell out through `os.system`, `subprocess.run(..., shell=True)` or a platform-specific binary, where `pathlib` plus a `subprocess` argument list would do?
   `shell=True` is an issue: it ties the script to one shell's quoting rules and builtin set.
4. **Platform-specific Python APIs** — does a script call `os.startfile`, `win32com`, `ctypes.windll`, AppleScript or similar without a per-platform branch or a stated platform requirement?
5. **External tools assumed present** — does the skill or one of its scripts require a tool that is not standard on all three platforms (`powershell`, `pbcopy`, `xdg-open`, a GNU-only `sed`/`date` flag) without naming the requirement and, where one exists, the portable alternative?
6. **Agent-specific tools and assumptions** — does a step name a tool that only one agent has, such as `vscode_askQuestions` in Copilot or `AskUserQuestion` in Claude Code, where it should name the action, such as asking the user one multiple-choice question?
   `lint_skill.py` rule 11 decides the names on its list: each `[FAIL]` line of rule 11 in **lint.txt** is an issue, and the agent judges only a name that is not on the list.
   It is an issue: every other agent finds no such tool, so the step fails or is skipped.
   A tool name quoted as an example of what not to do is not a finding, and neither is a function or a URL scheme that only shares the prefix, such as a script's `vscode_url`.
   A step that leaves out an action because one agent or editor does it by itself is an issue too: on every other agent, nothing does the action.
   An example is a step that needs no registration because VS Code finds each skill through `chat.agentSkillsLocations`, for a skill in a directory that `chat.agentSkillsLocations` gives and the `skillGroups` of `config.yaml` does not, while the workspace's `AGENTS.md` tells an agent to find a skill only with `locate.py`, which reads only `skillGroups`.
   Read the whole `SKILL.md` and the workspace's `AGENTS.md`: an assumption about one agent names no tool, so no fact shows it.
7. **Working data outside the Working Dir** — does a step, or a script the skill names, write a temporary file, a step file or a data file outside the one Working Dir of the run that `# CONFIGURATION` gives, where [run-data-rules.md](../../../rules/run-data-rules.md) puts all the working data of a run?
   `lint_skill.py` rules 3, 5 and 7 decide the system temporary directory, a temporary directory that is not removed and a scratchpad: each `[FAIL]` line of these rules in **lint.txt** is an issue.
   A file in the other kind of Working Dir — a temporary file in `temp\` for a skill whose Working Dir is the Checkpoint Dir, or a step file in `checkpoints\` for one whose Working Dir is the Temp Dir — is an issue: a run uses one Working Dir only.
   Read `template_shape.working_dir`: `kinds` and `paths_after_configuration`, then the paths the scripts write.
   A file written through `tempfile`, `os.tmpdir()`, `mkdtemp` or `/tmp` is an issue: a different run, a different agent and the user cannot find these files, and on a failure nobody can see how much of the work the run did.
   A recommendation is a temporary file in `temp\` or `checkpoints\` but not in the Working Dir of a run, such as `temp\{skill}-{what}.py`; a step that runs a script which writes temporary files, but does not give it the Run Number; and a step or a script that removes the Working Dir or a file in it, which the user removes manually.
   The one exception is a test that must not find the files of the workspace, such as its `config.yaml`, and that removes its directory when it stops, also after an error: it is not a finding.
   Read also the section "When the Skill Is Changed" of the skill's `README.md`, which tells how a person tests the skill after a change.
   A test run of the skill writes its data as run-data-rules.md tells, and makes a test app where the section "Test Apps" of the workspace `AGENTS.md` tells, when `AGENTS.md` has that section.
   A test run in the system temporary directory, or a test app in a different place, is a recommendation: the skill runs the same, but a different agent and the user cannot find what the test run made.
8. **Paths that follow the current directory or the script's location** — does a script that a step runs take a path relative to the current directory where the skill gives it relative to the workspace root — the workspace root itself, the Working Dir, or any path that an option names, input or output, such as `--out`, `--report`, `--checkpoint` or `--app-dir` — or find the workspace root from its own location?
   `lint_skill.py` rule 4 decides a walk up from `__file__` or `__dirname` to a `config.yaml`: each `[FAIL]` line of rule 4 in **lint.txt** is an issue.
   It should use the root of the workspace the skill runs in: the directory an option of its command names, or else the nearest directory, from the current directory up, whose `config.yaml` has `skillGroups`.
   It is an issue when a run from a different directory writes its data in the wrong place, for example a new `checkpoints\` beside the current directory, or reads a different file from the one the skill means without saying so.
   It is a recommendation when the script stops with an error before it reads or writes anything, as with `no SKILL.md at ...`: nothing goes to the wrong place, but the step fails from every other directory.
   It is an issue too when a script finds the root by walking up from its own file — `__file__` in Python, `__dirname` in Node — to a `config.yaml`: a workspace that reads the skill group in place from a different workspace then reads that workspace's `skillGroups` and `reportDir`, and writes its run records and its Working Dir there.
   A file of the skill or of its skill group that a script finds from its own location, such as the skill's own config, is not a finding: it belongs to the skill group, not to a workspace.
9. **Argument quoting** — does a command that a step tells the agent to run give an argument in single quotes with a double quotation mark inside, such as `--json confirmed='["a", "b"]'`?
   Read `commands.quoted_arguments`: each entry is such an argument of a command in `SKILL.md` or in a Markdown reference of the skill, with its file, its line and `fenced`.
   It is an issue: Windows PowerShell 5.1 removes the double quotation marks before it gives the argument to the program, so the program gets `[a, b]` and fails, while bash, zsh and PowerShell 7.3 or later give the argument as it is.
   The fix gives the value in a file, as `key=@<file>` of save_step.py does, or through an option of the script that reads a file.
   An escape such as `\"` is no fix: in single quotes, bash and zsh keep the backslash.
   A value without a double quotation mark, such as `'[]'`, is not a finding, and neither is a command quoted as an example of what not to do, nor one of a skill that states that it runs only in bash or zsh.
10. **Line ends of the text files that a script writes** — does a Python script of the skill give `newline='\n'` when it writes a text file?
    `lint_skill.py` rule 16 decides it: each `[WARN]` line of rule 16 in **lint.txt** is a recommendation, because the script runs on each platform, but it writes CRLF on Windows and LF on a Mac, where [skill-writing.md](../../../rules/skill-writing.md) tells each script to write LF.

## 6. Dataflow

**Why it exists** — a skill's Dataflow is the one place that shows at a glance what every step reads and writes, so it is read instead of the steps; nothing else in a run compares the drawing with the steps, and a Dataflow that has drifted from them misleads exactly where it is relied on.

The Dataflow is the `## Dataflow` of the skill's `README.md`, and every line a finding cites is a line of that file (`dataflow.file`).
It is judged against [data-types.md](skill-groups/common/references/data-types.md) — the kinds of data and the two defects to look for — and [DFD.md](skill-groups/common/references/DFD.md) — the shapes and the lines that draw them — and against the steps of `SKILL.md`; README-tmp.md's `## Dataflow` shows how it is laid out.
A Dataflow left in `SKILL.md` is criterion 1.11's to report, never this check's.

- **The steps are what runs.**
  Where the diagram and a step disagree about what the step reads or writes, the diagram is what changes — unless the step itself breaks a rule the diagram is read for, such as a record with a second writer, and then the finding is against the step.
  A step that hands its work to another skill by name reads and writes what that skill does: a read or a write of that skill that the diagram draws is what runs, so it stays, and the step's section need not restate it.
- **Only what a step reads or writes at run time is an edge.**
  A document a step only cites — a rules file it follows, a section it names — is not data the step reads, and leaving it off the diagram is not a finding.
- Severity: an **issue** when the diagram states something false or leaves out something that runs — a step, a read, a write, a writer; a **recommendation** when only the notation is off and nothing it states is false — a colour, a line of the legend.

1. **Every step, named exactly** — is every `## Step N` of the Workflow a step in the diagram, named exactly as its heading, number included, and is nothing drawn as a step that is not one?
   Read `steps_not_drawn` and `processes_not_steps`.
   A step left out or misnamed is an issue: a reader matching the drawing to the Workflow either cannot find the step or finds a different one.
2. **Shapes and lines** — is the Dataflow drawn as a mermaid flowchart, with a legend beneath it that says what each shape and each kind of line means?
   Is every node drawn in the shape of its kind, as DFD.md gives them — an external input a parallelogram, one-run data a flag, a record a cylinder, a step a rounded box, a step that runs a program of an RSDC system a double-edged box, and a role outside the skill a hexagon?
   Is an arrow blue exactly when its data is written into a record or turned into a record's content, and does no solid arrow join two pieces of data directly?
   Follow the data of each arrow to where it ends: the arrow is blue when the data goes on into a record, also through a flag on the way, as DFD.md's Query does into Search counts, and black when the data stops at the step it reaches or only steers it, as the same Query does at Search.
   A parameter, a setting or a rule file stays black even when the step writes a value or a sentence of it into the record, as DFD.md says of a parameter and a setting: it controls how the step works, as the group that `config.yaml` gives a skill names the skill's section of skills.md.
   A rule file is one whose content tells the step how to work, such as the criteria, DFD.md or the compile SOP; when the record holds facts about a file itself — its headings, its terms or its fingerprint — the arrow from that file is blue, as from the templates into facts.yaml.
   Read `mermaid_blocks`, `nodes`, `edges`, `edges_between_data` and `legend_lines`.
   A Dataflow with no diagram is an issue, since there is nothing to read; so is a shape that misstates its node's kind, since the shape is what tells a reader whether the data outlives the run; and so is a solid arrow between two pieces of data, since it draws data moving with no step to move it.
   A colour or a legend that is off is a recommendation.
3. **Agreement with the steps** — does what the diagram says each step reads and writes match what the step's own section reads and writes at run time?
   Compare each step's section with its arrows.
   Read `run_number_reads_not_drawn` too: each is a step that uses the Run Number of the run with no solid arrow from data that Step 0 writes, so confirm that an arrow from where Step 0 read the value draws the read, or it is an issue.
   That list gives only the Run Number: read each step for each other value that Step 0 gives, such as `{skillGroups.common}`, and for each data file that it reads or writes.
   A value that Step 0 gives and a later step uses is a read of that step, also when the step only finds or places a file with it, such as the Run Number or a resolved path: an arrow from the flag that holds the value, or from where Step 0 read it, such as the Workspace configuration, draws that read, and either one is enough.
   A check that a file is there is a read of that file when the step goes on differently without it, as when it stops, asks or skips work, such as a Step 0 that stops the run when the source file is missing: an arrow from the file to the step draws that read, and it is black when the step takes nothing from the file but whether it is there.
   A check in Step 0 that the files the skill needs in order to run are there — its scripts, and the references, rules and templates it reads — is not a read: they are the same in every run, the check only finds a skill that is not complete, and README-tmp.md draws no arrow for it.
   A gap either way is an issue: a read the diagram leaves out is data whose source nobody drew, and a write it leaves out is a record whose writer nobody sees.
   A step that reads back what it wrote itself, and what a step only shows in the chat, are not gaps: neither hides where data comes from or who writes a record.
4. **One writer per record** — does every record have exactly one writer: each data file in the Working Dir, each step file, each section of the MD report?
   Read `multi_writer_records`, and `records_edited_in_turn`.
   A record that a later step writes without reading it is an issue, whether the diagram draws it or the steps do it: re-running one of them silently erases the other's result.
   A record every later writer also reads — the two-headed arrow — is edited in turn, and is no defect (data-types.md); judge only what re-running its first writer does to the edits after it, and make it a recommendation when the steps do not say, such as a first writer that overwrites without asking while the later steps are not run again.
5. **No data without a source** — is every piece of data a step reads an external input, supplied by a role outside the skill, or written by some step?
   Read `unsourced_data`.
   Data nothing supplies is an issue: nobody is responsible for producing it, and it is found only the first time it is missing.
   `unsourced_data` reads only the diagram: it lists a node that no arrow reaches, never an item that a step needs from a node that has a source.
   So read the section of each step too: for each item of data that it uses, find what the step or the script that writes that data says it writes, and when a script writes it, read the script.
   An item that a step uses and that no step or script writes is an issue too, as a Step 4 of c4 that finds the elements that no view shows, where the `check.json` that it reads holds only the number of elements in each view.
   Data that an earlier run of the skill wrote, and that this run only reads, is an external input of this run, as the exception in data-types.md tells, such as the `step_0.yaml` and `model.yaml` of the previous run of c4: a parallelogram with no arrow into it is no issue.
   The legend must tell which step of the earlier run wrote it, and how this run finds that run, such as a line of the prompt; a legend that does not tell this is a recommendation.
6. **No read of a later write** — does any step read what a later step writes?
   Read `reads_of_later_writes`.
   Every entry is an issue: it is a forward reference made in data, the same defect criterion 1.7 judges in the prose of the steps.
   Read `records_read_as_found` too: each is a record whose first writer reads it, so the steps before that writer read it as it was found, and the scanner leaves them out of `reads_of_later_writes`.
   Confirm that the record exists before the run begins, as a file the run edits does, such as the skill it works on; where the run creates it, those steps read a record nothing has written yet, and each is an issue after all.
   When the Workflow routes each run to one step, as the command of imp-app does, two steps that never run in the same run are not an entry: the step with the lower number reads what the other wrote in an earlier run, as a later command reads the record that an earlier command left in the app dir, and no run reads a write that it makes after the read.
   Confirm the routing in the Workflow: a step that runs in the same run as the one that reads, after it, is still an entry.
