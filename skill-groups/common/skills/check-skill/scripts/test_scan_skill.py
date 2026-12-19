#!/usr/bin/env python3
"""Test the facts of scan_skill.py that Tasks 140, 207, 214, 216 and 217 changed: the scripts it names and finds, the saves of
each step, the data files that MUST FOLLOW and CONFIGURATION name, the steps that run a script through a glossary term or
a file name, the names of CONFIGURATION that a different skill defines too, where the body names the raw path of
a CONFIGURATION term, the steps that use the Run Number with no arrow from what Step 0 writes, the arguments in
single quotes with a double quote inside, the terms that only the frontmatter or the prompt examples name, the
later steps of a different skill or document, the links of a twin that write the root of a skill group literally,
and the files outside the skill that SKILL.md links to and the header quote does not declare.

Each case makes a small workspace in a new temporary directory: a config.yaml, a skill demo with a SKILL.md, a
README.md and scripts, and a skill other with a script of its own. The case changes one file, runs scan_skill.py
with the templates of this skill group and its depends_on.py, reads the facts file, and examines one fact.

Run it after a change to scan_skill.py:

  python3 test_scan_skill.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the fact that the script gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / 'scan_skill.py'
COMMON = HERE.parents[2]  # the common skill group: its templates and depends_on.py belong to it, not to a workspace
PY = sys.executable
S = 'skill-groups/common/skills/demo'
RUN = '991231.1'

SKILL = '''---
name: demo
description: A skill of the scan test.
---

# demo

# DEDICATED TERMINOLOGY

- **demo writer** — `writer.py` in this skill's `scripts\\`, which writes the notes.

# CONFIGURATION

- **demo writer** — `{skillGroups.common}\\skills\\demo\\scripts\\writer.py`.
- **Working Dir** — the Checkpoint Dir, `checkpoints\\demo\\{yymmdd}.{N}\\`, which holds `notes-K.txt`.

# MUST FOLLOW

- The data files of this skill are in the Working Dir:
  - `out-{K}.txt` — the output of Step 1.
  - `never.txt` — a file that no step writes.

# Workflow

## Step 0 - Warmup

- Read the prompt.
- Get the Run Number with the **step saver**, `save_step.py --new-run`.

## Step 1 - Do It

- Run `writer.py`, and write `out-{K}.txt` into the Working Dir.
- Save it with the **step saver**.
  - Example: `save_step.py --skill demo --run {yymmdd}.{N} --step 1 --last`

## Step 2 - Write the Notes

- Have the **demo writer** write `notes-{K}.txt`.

  Update the run record with the **step saver**, with `--last`.

```
save_step.py --skill demo --run {yymmdd}.{N} --step 2
```
'''
README = '''# demo

## Files Each Step Uses

```
Step 0 - Warmup
Step 1 - Do It
Step 2 - Write the Notes
```
'''
WRITER = '''"""Write the notes of the demo skill: Step 2 runs it."""
'''


def setup():
    d = Path(tempfile.mkdtemp()).resolve()
    (d / 'config.yaml').write_text('skillGroups:\n  common: skill-groups/common\n', encoding='utf-8')
    s = d / S
    (s / 'scripts').mkdir(parents=True)
    (s / 'SKILL.md').write_text(SKILL, encoding='utf-8')
    (s / 'README.md').write_text(README, encoding='utf-8')
    (s / 'scripts/writer.py').write_text(WRITER, encoding='utf-8')
    o = d / 'skill-groups/common/skills/other'
    (o / 'scripts').mkdir(parents=True)
    (o / 'SKILL.md').write_text('---\nname: other\ndescription: x\n---\n\n# other\n', encoding='utf-8')
    (o / 'scripts/other_tool.py').write_text('print(1)\n', encoding='utf-8')
    (d / 'skill-groups/common/scripts').mkdir()
    (d / 'skill-groups/common/scripts/save_step.py').write_text('print(1)\n', encoding='utf-8')  # a script of the group
    return d, s


def facts(d):
    r = subprocess.run([PY, str(SCRIPT), '--skill', 'demo', '--run-number', RUN,
                        '--template', str(COMMON / 'templates/SKILL-tmp.md'),
                        '--readme-template', str(COMMON / 'templates/README-tmp.md'),
                        '--depends-on', str(COMMON / 'scripts/depends_on.py'),
                        '--config', str(d / 'config.yaml')],
                       cwd=d, capture_output=True, text=True, encoding='utf-8')
    path = d / 'checkpoints/check-skill' / RUN / 'facts.yaml'
    if r.returncode or not path.is_file():
        return None, r.stdout + r.stderr
    return next(yaml.safe_load_all(path.read_text(encoding='utf-8'))), ''


def edit(path, old, new):
    t = path.read_text(encoding='utf-8')
    assert old in t, old
    path.write_text(t.replace(old, new, 1), encoding='utf-8')


def append(path, text):
    path.write_text(path.read_text(encoding='utf-8') + text, encoding='utf-8')


results = []


def case(name, change, check, show):
    """check takes the facts of demo and gives True when the fact is as the case expects; show gives that fact."""
    d, s = setup()
    try:
        if change:
            change(s)
        doc, err = facts(d)
        try:
            ok, out = doc is not None and bool(check(doc)), err if doc is None else repr(show(doc))
        except (KeyError, StopIteration, TypeError) as e:  # a fact that is not there, or not in its shape
            ok, out = False, f'{type(e).__name__}: {e}'
        results.append((name, ok, out))
    finally:
        shutil.rmtree(d)


def leftovers(key):
    return lambda doc: doc['leftovers'][key]


def saves(n):
    return lambda doc: next(s for s in doc['template_shape']['step_saves'] if s['step'] == n)


def data_file(name):
    return lambda doc: next((f for f in doc['template_shape']['named_data_files'] if f['file'] == name), None)


def run_by(script):
    return lambda doc: next((r['run_by_steps'] for r in doc['template_shape']['script_step_references']
                             if r['script'] == script), None)


# a: a named script that is no script of the skill
case('a: __init__.py that a step names is not missing',
     lambda s: edit(s / 'SKILL.md', '- Read the prompt.', '- Read the prompt, and `tests/__init__.py` when it is there.'),
     lambda doc: '__init__.py' not in doc['leftovers']['scripts_named_but_missing'], leftovers('scripts_named_but_missing'))
case('a: __init__.py on disk is not a script of the skill',
     lambda s: (s / 'scripts/__init__.py').write_text('', encoding='utf-8'),
     lambda doc: '__init__.py' not in doc['leftovers']['scripts_on_disk_not_named'], leftovers('scripts_on_disk_not_named'))
case('a: a script of a different skill is not missing',
     lambda s: edit(s / 'SKILL.md', '- Read the prompt.', '- Read the prompt with `other_tool.py` of the other skill.'),
     lambda doc: 'other_tool.py' not in doc['leftovers']['scripts_named_but_missing'], leftovers('scripts_named_but_missing'))
case('a: a script that no skill has is missing',
     lambda s: edit(s / 'SKILL.md', '- Read the prompt.', '- Read the prompt with `ghost.py`.'),
     lambda doc: doc['leftovers']['scripts_named_but_missing'] == ['ghost.py'], leftovers('scripts_named_but_missing'))

# e: a test script that SKILL.md does not name
case('e: a test script that no step names is not listed',
     lambda s: (s / 'scripts/test_writer.py').write_text('print(1)\n', encoding='utf-8'),
     lambda doc: doc['leftovers']['scripts_on_disk_not_named'] == [], leftovers('scripts_on_disk_not_named'))
case('e: a script that no step names is listed',
     lambda s: (s / 'scripts/extra.py').write_text('print(1)\n', encoding='utf-8'),
     lambda doc: doc['leftovers']['scripts_on_disk_not_named'] == ['extra.py'], leftovers('scripts_on_disk_not_named'))

# b: the saves of each step
case('b: a save with no --last',
     None, lambda doc: saves(0)(doc)['has_last'] is False and [x['line'] for x in saves(0)(doc)['saver_lines']] == [28],
     saves(0))
case('b: --last on the example indented under the save line, which is not listed again',
     None, lambda doc: saves(1)(doc)['has_last'] is True and [x['line'] for x in saves(1)(doc)['saver_lines']] == [33],
     saves(1))
case('b: an indented save line, and none in a fenced block',
     None, lambda doc: saves(2)(doc)['has_last'] is True and [x['line'] for x in saves(2)(doc)['saver_lines']] == [40],
     saves(2))
case('b: a step with no save line',
     lambda s: edit(s / 'SKILL.md', '\n  Update the run record with the **step saver**, with `--last`.\n', '\n'),
     lambda doc: saves(2)(doc)['saver_lines'] == [] and saves(2)(doc)['has_last'] is False, saves(2))
case('b: a save line in Chinese, and --stopped',
     lambda s: append(s / 'SKILL.md', '\n## Step 3 - 停下\n\n以 **step saver** 更新 run record，加上 `--last`。\n'
                                      '- 失敗時以 **step saver** 加上 `--stopped "<why>"` 停下。\n'),
     lambda doc: saves(3)(doc)['has_last'] is True and [(x['last'], x['stopped']) for x in saves(3)(doc)['saver_lines']]
     == [(True, False), (False, True)], saves(3))
case('b: a line that only describes save_step.py, with --last and --stopped, is no save',
     lambda s: edit(s / 'SKILL.md', '- Run `writer.py`,', '- The scan:\n  2. Records each line that names save_step.py, with whether it gives '
                    '`--last` or `--stopped`.\n- Run `writer.py`,'),
     lambda doc: [x['line'] for x in saves(1)(doc)['saver_lines']] == [35] and saves(1)(doc)['has_last'] is True
     and not any(x['stopped'] for x in saves(1)(doc)['saver_lines']), saves(1))
case('b: the path of save_step.py and a command with only --next-k are no save',
     lambda s: edit(s / 'SKILL.md', '- Read the prompt.', '- Read the prompt.\n  - `{skillGroups.common}\\scripts\\save_step.py`\n'
                    '- Get {K}: `save_step.py --skill demo --run {yymmdd}.{N} --next-k "out-{K}.txt"`'),
     lambda doc: [x['line'] for x in saves(0)(doc)['saver_lines']] == [30], saves(0))
case('b: "- Save `step_N.yaml` with save_step.py" is a save',
     lambda s: edit(s / 'SKILL.md', '- Have the **demo writer**', '- Save `step_2.yaml` with save_step.py: the notes.\n'
                    '- Have the **demo writer**'),
     lambda doc: [x['line'] for x in saves(2)(doc)['saver_lines']] == [38, 41], saves(2))

# f: the data files that MUST FOLLOW and CONFIGURATION name
case('f: a file of MUST FOLLOW with {K}, and the step that names it',
     None, lambda doc: [s['step'] for s in data_file('out-{K}.txt')(doc)['named_by_steps']] == [1], data_file('out-{K}.txt'))
case('f: a file of MUST FOLLOW that no step names',
     None, lambda doc: data_file('never.txt')(doc)['named_by_steps'] == [] and data_file('never.txt')(doc)['section']
     == 'MUST FOLLOW', data_file('never.txt'))
case('f: K in CONFIGURATION is {K} in a step',
     None, lambda doc: [s['step'] for s in data_file('notes-K.txt')(doc)['named_by_steps']] == [2]
     and data_file('notes-K.txt')(doc)['section'] == 'CONFIGURATION', data_file('notes-K.txt'))
case('f: a longer name is not the same file',
     lambda s: edit(s / 'SKILL.md', 'write `out-{K}.txt`', 'write `all-out-{K}.txt`'),
     lambda doc: data_file('out-{K}.txt')(doc)['named_by_steps'] == [], data_file('out-{K}.txt'))
MF = '  - `never.txt` — a file that no step writes.'
case('f: a tool, a twin and the step file that no step names are no data file',
     lambda s: edit(s / 'SKILL.md', MF, MF + '\n- `other_tool.py` gives its rules, `notes-tw.md` is a twin, and `step_{N}.yaml` '
                    'is a step file.'),
     lambda doc: [data_file(n)(doc) for n in ('other_tool.py', 'notes-tw.md', 'step_{N}.yaml')] == [None, None, None]
     and data_file('never.txt')(doc) is not None, lambda doc: doc['template_shape']['named_data_files'])
case('f: a file of a skill group that a step names stays',
     lambda s: (edit(s / 'SKILL.md', MF, MF + '\n  - `README.md` — the notes of the run.'),
                edit(s / 'SKILL.md', '- Read the prompt.', '- Read the prompt, and write `README.md`.')),
     lambda doc: [x['step'] for x in data_file('README.md')(doc)['named_by_steps']] == [0], data_file('README.md'))
case('f: a placeholder that no step writes is any name, but not a different file of the list',
     lambda s: (edit(s / 'SKILL.md', MF, MF + '\n  - `{command}-{K}-log.txt` and `vibe-{K}-log.txt` — the logs.'),
                edit(s / 'SKILL.md', '- Read the prompt.', '- Read the prompt, and write `vibe-{K}-log.txt`.'),
                edit(s / 'SKILL.md', '- Have the **demo writer**', '- Write `run-{K}-log.txt`.\n- Have the **demo writer**')),
     lambda doc: [x['step'] for x in data_file('{command}-{K}-log.txt')(doc)['named_by_steps']] == [2],
     data_file('{command}-{K}-log.txt'))
def step_refs(script):
    return lambda doc: next((sorted((r['line'], r['ref']) for r in x['step_references'])
                             for x in doc['template_shape']['script_step_references'] if x['script'] == script), None)


case('q: a "Step N" in double quotes is a step of a different skill, and is not listed',
     lambda s: append(s / 'scripts/writer.py', '# It reads what the "Step 4" of the other skill wrote.\n'),
     lambda doc: step_refs('writer.py')(doc) == [(1, 'Step 2')], step_refs('writer.py'))
case('q: a Step N in a string that is not only the step is listed',
     lambda s: append(s / 'scripts/writer.py', "print('the notes changed, so run Step 1 again')\n"),
     lambda doc: step_refs('writer.py')(doc) == [(1, 'Step 2'), (2, 'Step 1')], step_refs('writer.py'))
case("q: a 'Step N' in single quotes is listed",
     lambda s: append(s / 'scripts/writer.py', "LABEL = 'Step 3'\n"),
     lambda doc: step_refs('writer.py')(doc) == [(1, 'Step 2'), (2, 'Step 3')], step_refs('writer.py'))

# h: a step that runs a script through the bold term of the glossary
case('h: the script by its name in Step 1 and by its term in Step 2',
     None, lambda doc: run_by('writer.py')(doc) == [1, 2], run_by('writer.py'))
case('h: a term that is not bold is not a run of the script',
     lambda s: edit(s / 'SKILL.md', 'Have the **demo writer** write', 'Have the demo writer write'),
     lambda doc: run_by('writer.py')(doc) == [1], run_by('writer.py'))

# i: a name of CONFIGURATION that a different skill defines too
def other_config(line):
    return lambda s: append(s.parents[0] / 'other/SKILL.md', '\n# CONFIGURATION\n\n' + line + '\n')


def cross(term):
    return lambda doc: [e['term'] for e in doc['terminology']['cross_skill_terms'] if e['term'] == term]


def both(line):
    return lambda s: (other_config(line)(s), edit(s / 'SKILL.md', '# CONFIGURATION\n', '# CONFIGURATION\n\n' + line + '\n'))


case('i: a name that is not a file name and that does not open with a path is in cross_skill_terms',
     both('- **Workspace instructions** — the [AGENTS.md](AGENTS.md) at the root of the workspace.'),
     lambda doc: cross('Workspace instructions')(doc) == ['Workspace instructions'], cross('Workspace instructions'))
case('i: a name that is a file name is not in cross_skill_terms',
     both('- **AGENTS.md** — the [AGENTS.md](AGENTS.md) at the root of the workspace.'),
     lambda doc: cross('AGENTS.md')(doc) == [], cross('AGENTS.md'))
case('i: a name that is a file name with its directory is not in cross_skill_terms',
     both('- **c4/SKILL.md** — the SKILL.md of the c4 skill.'),
     lambda doc: cross('c4/SKILL.md')(doc) == [], cross('c4/SKILL.md'))

case('i: a glossary name that is a file name is not in cross_skill_terms',
     lambda s: (other_config('')(s),
                append(s.parents[0] / 'other/SKILL.md', '\n# DEDICATED TERMINOLOGY\n\n- **gate.py** — the gate of other.\n'),
                edit(s / 'SKILL.md', '# DEDICATED TERMINOLOGY\n', '# DEDICATED TERMINOLOGY\n\n- **gate.py** — the gate of demo.\n')),
     lambda doc: cross('gate.py')(doc) == [], cross('gate.py'))


def literals(term):
    return lambda doc: next(t['literal_uses'] for t in doc['terminology']['terms'] if t['term'] == term)


case('j: a glossary term whose definition opens with a file has the uses of that file as literal uses',
     None, lambda doc: len(literals('demo writer')(doc)) > 0, literals('demo writer'))
case('j: a glossary term that is a file name has no literal uses',
     lambda s: edit(s / 'SKILL.md', '- **demo writer** — `writer.py` in this', '- **writer.py** — `writer.py` in this'),
     lambda doc: literals('writer.py')(doc) == [], literals('writer.py'))

# h: a step that names the script by its file name in bold
case('h: a bold file name in CONFIGURATION is a run of the script',
     lambda s: (edit(s / 'SKILL.md', '- **demo writer** — `{skillGroups.common}', '- **writer.py** — `{skillGroups.common}'),
                edit(s / 'SKILL.md', '- Run `writer.py`, and write', '- Run the script, and write'),
                edit(s / 'SKILL.md', 'Have the **demo writer** write', 'Have **writer.py** write')),
     lambda doc: run_by('writer.py')(doc) == [2], run_by('writer.py'))

# k: two paths or names of one kind on one line give one item
def on_line(key, needle):
    return lambda doc: [x for x in doc['template_shape']['working_dir'][key] if needle in x['line_text']]


TWO = '- Run `writer.py --in "checkpoints/demo/a" --out "checkpoints/demo/b"`, the Checkpoint Dir and the Checkpoint Dir again.\n'
case('k: two checkpoints paths on one line are one item of paths_after_configuration',
     lambda s: append(s / 'SKILL.md', TWO),
     lambda doc: len(on_line('paths_after_configuration', '--out')(doc)) == 1, on_line('paths_after_configuration', '--out'))
case('k: two Checkpoint Dir names on one line are one item of names_after_configuration',
     lambda s: append(s / 'SKILL.md', TWO),
     lambda doc: len(on_line('names_after_configuration', '--out')(doc)) == 1, on_line('names_after_configuration', '--out'))

# l: the raw path of a CONFIGURATION term, written where the term should be (Task 207, criterion 4.1)
CHECKPOINTS = '- **Checkpoints** — `checkpoints\\` at the root of the workspace.\n'


def config_term(line):
    return lambda s: edit(s / 'SKILL.md', '# CONFIGURATION\n', '# CONFIGURATION\n\n' + line)


def config_literals(term):
    return lambda doc: next(c['literal_uses'] for c in doc['terminology']['terms_defined_in_configuration']
                            if c['term'] == term)


def config_uses(text, *more):
    return lambda s: (config_term(CHECKPOINTS)(s), append(s / 'SKILL.md', text), *[m(s) for m in more])


def lines_of(term):
    return lambda doc: [(u['line_text'], u['fenced']) for u in config_literals(term)(doc)]


case('l: a raw use of the path of a CONFIGURATION term is a literal use',
     config_uses('- Do not change `checkpoints\\` in Step 1.\n'),
     lambda doc: lines_of('Checkpoints')(doc) == [('- Do not change `checkpoints\\` in Step 1.', False)],
     lines_of('Checkpoints'))
case('l: a longer name that ends with the path is not a literal use',
     config_uses('- The directory is `skills\\clean-checkpoints\\`.\n'),
     lambda doc: config_literals('Checkpoints')(doc) == [], config_literals('Checkpoints'))
case('l: a longer path under the path is not a literal use',
     config_uses('- Write into `checkpoints\\demo\\`.\n'),
     lambda doc: config_literals('Checkpoints')(doc) == [], config_literals('Checkpoints'))
case('l: a use in the frontmatter is not a literal use',
     config_uses('', lambda s: edit(s / 'SKILL.md', 'description: A skill of the scan test.',
                                    'description: A skill of the scan test that cleans checkpoints\\.')),
     lambda doc: config_literals('Checkpoints')(doc) == [], config_literals('Checkpoints'))
case('l: a use in a fenced block is a literal use that is fenced',
     config_uses('\n```\ncheckpoints\\ is too large.\n```\n'),
     lambda doc: lines_of('Checkpoints')(doc) == [('checkpoints\\ is too large.', True)], lines_of('Checkpoints'))
case('l: a definition that opens with a command has no literals',
     lambda s: (config_term('- **ripgrep** — `rg`, the search tool.\n')(s), append(s / 'SKILL.md', '- Run `rg`.\n')),
     lambda doc: config_literals('ripgrep')(doc) == [], config_literals('ripgrep'))
case('l: a CONFIGURATION term that is a file name has no literals',
     lambda s: (config_term('- **writer.py** — `writer.py` in this skill.\n')(s), append(s / 'SKILL.md', '- Run `writer.py`.\n')),
     lambda doc: config_literals('writer.py')(doc) == [], config_literals('writer.py'))

# m: a step that uses the Run Number reads what Step 0 writes (Task 207, criterion 6.3)
def dataflow_readme(arrow):
    """The README of demo with a Dataflow: Step 0 writes step_0.yaml, and arrow joins it to Step 1."""
    return lambda s: edit(s / 'README.md', '## Files Each Step Uses', '\n'.join([
        '## Dataflow', '', '```mermaid', 'flowchart TB',
        '    S0(["Step 0 - Warmup"]) --> CK0[("step_0.yaml")]',
        '    S1(["Step 1 - Do It"])', '    S2(["Step 2 - Write the Notes"])',
        *(['    ' + arrow] if arrow else []), '```', '', '## Files Each Step Uses']))


def run_reads(doc):
    return [(e['step'], [u['line_text'] for u in e['uses']], e['dotted_from_step_0'])
            for e in doc['dataflow']['run_number_reads_not_drawn']]


USE = '- Run `writer.py`, and write'
RUN_USE = '- Run `writer.py --run {yymmdd}.{N}`, and write'
case('m: a step that uses the Run Number with no arrow from what Step 0 writes is in run_number_reads_not_drawn',
     lambda s: (dataflow_readme('')(s), edit(s / 'SKILL.md', USE, RUN_USE)),
     lambda doc: run_reads(doc) == [('Step 1 - Do It', [RUN_USE + ' `out-{K}.txt` into the Working Dir.'], False)], run_reads)
case('m: a dotted arrow draws no read: the step is there, with dotted_from_step_0',
     lambda s: (dataflow_readme('CK0 -.-> S1')(s), edit(s / 'SKILL.md', USE, RUN_USE)),
     lambda doc: [(e[0], e[2]) for e in run_reads(doc)] == [('Step 1 - Do It', True)], run_reads)
case('m: a solid arrow from what Step 0 writes draws the read',
     lambda s: (dataflow_readme('CK0 --> S1')(s), edit(s / 'SKILL.md', USE, RUN_USE)),
     lambda doc: run_reads(doc) == [], run_reads)
case('m: a save of the step with save_step.py is no use of the Run Number',
     dataflow_readme(''), lambda doc: run_reads(doc) == [], run_reads)
case('m: the words Run Number alone, as the run of a different skill, are no use',
     lambda s: (dataflow_readme('')(s), edit(s / 'SKILL.md', USE, '- Read the Run Number of the c4 run; run `writer.py`, and write')),
     lambda doc: run_reads(doc) == [], run_reads)

# n: an argument in single quotes with a double quote inside (Task 207, criterion 5.9)
def quoted(doc):
    return [(q['file'], q['text'], q['fenced']) for q in doc['commands']['quoted_arguments']]


def step_line(text):
    return lambda s: edit(s / 'SKILL.md', '- Read the prompt.', f'- Read the prompt.\n- {text}')


case('n: a --json value in single quotes with double quotes inside is listed',
     step_line("Run `save_step.py --json confirmed='[\"a\", \"b\"]'`."),
     lambda doc: quoted(doc) == [('SKILL.md', "'[\"a\", \"b\"]'", False)], quoted)
case('n: a value with no double quote, as [], is not listed',
     step_line("Run `save_step.py --json confirmed='[]'`, or `--json confirmed=@step_2-confirmed.json`."),
     lambda doc: quoted(doc) == [], quoted)
case('n: a fenced command is listed, with fenced',
     step_line("Run this:\n\n  ```\n  python save_step.py --append 'updates={\"n\": 2}'\n  ```"),
     lambda doc: quoted(doc) == [('SKILL.md', "'updates={\"n\": 2}'", True)], quoted)
case('n: a reference of the skill is read, and a twin is not',
     lambda s: ((s / 'references').mkdir(exist_ok=True),
                (s / 'references/run.md').write_text("Run `tool.py --data '{\"a\": 1}'`.\n", encoding='utf-8'),
                (s / 'references/run-tw.md').write_text("執行 `tool.py --data '{\"a\": 1}'`。\n", encoding='utf-8')),
     lambda doc: quoted(doc) == [('references/run.md', "'{\"a\": 1}'", False)], quoted)
case('n: a code span that is no command is not listed',
     step_line("Say `'the \"x\" key'` to the user."),
     lambda doc: quoted(doc) == [], quoted)

# o: a term that only the frontmatter or the prompt examples name is unused (Task 207, criterion 4.5)
NOTE_PILE = '- **note pile** — the notes that Step 2 writes.\n'


def glossary_term(line):
    return lambda s: edit(s / 'SKILL.md', '# DEDICATED TERMINOLOGY\n\n', '# DEDICATED TERMINOLOGY\n\n' + line)


def describe(text):
    return lambda s: edit(s / 'SKILL.md', 'description: A skill of the scan test.', f'description: {text}')


def unused(doc):
    return doc['terminology']['unused_terms']


def uses_of(term):
    return lambda doc: next((len(t['used']), len(t['variants'])) for t in doc['terminology']['terms'] if t['term'] == term)


PROMPT_EXAMPLES = '\n# Prompt Examples\n\n```\n/demo add a note pile\n```\n'

case('o: a glossary term that only the description names is unused, with no use',
     lambda s: (glossary_term(NOTE_PILE)(s), describe('Writes a note pile.')(s)),
     lambda doc: 'note pile' in unused(doc) and uses_of('note pile')(doc) == (0, 0), uses_of('note pile'))
case('o: a variant in the description is no variant',
     lambda s: (glossary_term(NOTE_PILE)(s), describe('Writes a Note Pile.')(s)),
     lambda doc: 'note pile' in unused(doc) and uses_of('note pile')(doc) == (0, 0), uses_of('note pile'))
case('o: a glossary term that only the prompt examples name is unused',
     lambda s: (glossary_term(NOTE_PILE)(s), append(s / 'SKILL.md', PROMPT_EXAMPLES)),
     lambda doc: 'note pile' in unused(doc), unused)
case('o: a glossary term that the body names is used',
     lambda s: (glossary_term(NOTE_PILE)(s), describe('Writes a note pile.')(s),
                append(s / 'SKILL.md', '- Read the note pile.\n')),
     lambda doc: 'note pile' not in unused(doc) and uses_of('note pile')(doc) == (1, 0), uses_of('note pile'))
case('o: a CONFIGURATION term that only the description names is unused',
     lambda s: (config_term('- **Archive** — `archive\\` at the root of the workspace.\n')(s),
                describe('Fills the Archive.')(s)),
     lambda doc: 'Archive' in unused(doc), unused)
case('o: a CONFIGURATION term that the body names is used',
     lambda s: (config_term('- **Archive** — `archive\\` at the root of the workspace.\n')(s),
                describe('Fills the Archive.')(s), append(s / 'SKILL.md', '- Read the Archive.\n')),
     lambda doc: 'Archive' not in unused(doc), unused)

# p: a later Step N of a different skill or document is no forward reference (Task 207, criterion 1.7)
def forward(doc):
    return [(f['in_step'], f['ref']) for f in doc['template_shape']['forward_references']]


def other_steps(doc):
    return [(f['ref'], f['reason']) for f in doc['template_shape']['other_document_steps']]


case('p: a later step of this skill is a forward reference', step_line('Step 2 reads this file.'),
     lambda doc: forward(doc) == [(0, 'Step 2')] and other_steps(doc) == [], lambda doc: (forward(doc), other_steps(doc)))
case('p: a later step in quotation marks is a step of a different document, quoted',
     step_line('Export the views as "Step 2" of **c4/SKILL.md** tells.'),
     lambda doc: forward(doc) == [] and other_steps(doc) == [('Step 2', 'quoted')], lambda doc: (forward(doc), other_steps(doc)))
case('p: a step number that this skill does not have is no_such_step',
     step_line('Export the views as Step 5 of **c4/SKILL.md** tells.'),
     lambda doc: forward(doc) == [] and other_steps(doc) == [('Step 5', 'no_such_step')], lambda doc: (forward(doc), other_steps(doc)))
case('p: a step after a document name and an italic title is named_before',
     step_line('Do **SKILL-Compile.md** Step 2 *Write the Script* first.'),
     lambda doc: forward(doc) == [] and other_steps(doc) == [('Step 2', 'named_before')], lambda doc: (forward(doc), other_steps(doc)))
case('p: the name of that document is a document on a line with no title too (Task 223)',
     lambda s: (step_line('Then **SKILL-Compile.md** Step 2 gives the list.')(s),
                step_line('Do **SKILL-Compile.md** Step 2 *Write the Script* first.')(s)),
     lambda doc: forward(doc) == [] and other_steps(doc) == [('Step 2', 'named_before')] * 2,
     lambda doc: (forward(doc), other_steps(doc)))
case('p: a later step after a bold name of this skill is a forward reference (Task 223)',
     step_line('Read the **Run Number** Step 2 writes.'),
     lambda doc: forward(doc) == [(0, 'Step 2')] and other_steps(doc) == [], lambda doc: (forward(doc), other_steps(doc)))


# s: the verb of an instruction is no part of a name (Task 223, criterion 4.7)
def undefined(doc):
    return [u['name'] for u in doc['terminology']['undefined_names']]


case('s: a verb at the plain start of a list item is no part of a name',
     step_line('Confirm Node and `doit` are available.'),
     lambda doc: 'Confirm Node' not in undefined(doc), undefined)
case('s: a bold name at the start of a list item stays a name',
     step_line('**Citation Check** holds both verdicts.'),
     lambda doc: 'Citation Check' in undefined(doc), undefined)

# t: a use inside a longer term or a file name is no use of the shorter term (Task 223, criteria 4.1 to 4.5)
case('t: a use inside a longer glossary term is no use of the shorter one',
     lambda s: (glossary_term('- **lifecycle** — the order of the commands.\n- **lifecycle record** — the file of the order.\n')(s),
                step_line('Append to the lifecycle record.')(s)),
     lambda doc: uses_of('lifecycle')(doc) == (0, 0) and uses_of('lifecycle record')(doc) == (1, 0),
     lambda doc: (uses_of('lifecycle')(doc), uses_of('lifecycle record')(doc)))
case('t: a use inside a file name is no use of the term',
     lambda s: (glossary_term('- **draft** — the text that Step 1 writes.\n')(s),
                step_line('Run `draft.py`, and read the draft.')(s)),
     lambda doc: uses_of('draft')(doc) == (1, 0), uses_of('draft'))

# q: the links of a twin that write the root of a skill group literally (Task 140, criterion 2.4)
def twin_links(doc):
    return [(l['file'], l['target'], l['pairing']) for l in doc['config_shape']['twin_literal_group_links']]


def twin(name, text):
    return lambda s: (s / name).parent.mkdir(parents=True, exist_ok=True) or (s / name).write_text(text, encoding='utf-8')


case('q: a pairing line of SKILL-tw.md that writes skill-groups literally is listed as a pairing',
     twin('SKILL-tw.md', '本文件為 [SKILL.md](skill-groups/common/skills/demo/SKILL.md) 的繁體中文版。\n'),
     lambda doc: twin_links(doc) == [('SKILL-tw.md', 'skill-groups/common/skills/demo/SKILL.md', True)], twin_links)
case('q: another literal link of a twin in references is listed, not as a pairing',
     twin('references/notes-tw.md', '見 [md-style.md](skill-groups/common/rules/md-style.md)。\n'),
     lambda doc: twin_links(doc) == [('references/notes-tw.md', 'skill-groups/common/rules/md-style.md', False)], twin_links)
case('q: a pairing line by file name and a link through skillGroups are not listed',
     twin('SKILL-tw.md', '本文件為 [SKILL.md](SKILL.md) 的繁體中文版，見 [md-style.md]({skillGroups.common}/rules/md-style.md)。\n'),
     lambda doc: twin_links(doc) == [], twin_links)


# r: the files outside the skill that SKILL.md links to and the header quote does not declare (Task 140, criterion 1.13)
def unlisted(doc):
    return [(l['file'], l['through']) for l in doc['readme_shape']['unlisted_links']]


def rules(**files):
    def make(s):
        r = s.parents[1] / 'rules'
        r.mkdir(parents=True, exist_ok=True)
        for n, t in files.items():
            (r / f'{n}.md').write_text(t, encoding='utf-8')
    return make


def links_and_quote(quote):
    return lambda s: (append(s / 'SKILL.md', '- Follow [alpha.md]({skillGroups.common}/rules/alpha.md) and '
                             '[beta.md]({skillGroups.common}/rules/beta.md).\n'),
                      edit(s / 'README.md', '# demo\n', '# demo\n\n' + quote + '\n'))


case('r: a linked file that the header quote declares is not listed, one that it does not is',
     lambda s: (rules(alpha='# alpha\n', beta='# beta\n')(s), links_and_quote('> [alpha.md](../../rules/alpha.md)')(s)),
     lambda doc: unlisted(doc) == [('beta.md', None)], unlisted)
case('r: a file that a declared file names is listed with it as through',
     lambda s: (rules(alpha='# alpha\n\nSee beta.md.\n', beta='# beta\n')(s),
                links_and_quote('> [alpha.md](../../rules/alpha.md)')(s)),
     lambda doc: unlisted(doc) == [('beta.md', 'alpha.md')], unlisted)


# u: the checker defects of the recheck-skills runs 261213.94, 261213.99 and 261213.103 (Task 236)
def scripted_rules(doc):
    return [f['line_text'] for f in doc['readme_shape']['readme_content_in_skill_md']['found'] if f['kind'] == 'scripted rule']


def must_follow(text):
    return lambda s: edit(s / 'SKILL.md', '# MUST FOLLOW\n\n', '# MUST FOLLOW\n\n' + text + '\n')


case('u: a bold rule that tells a step to use its script is no scripted rule',
     must_follow('- **Make the Bundle only with the script of Step 1.**'),
     lambda doc: scripted_rules(doc) == [], scripted_rules)
case('u: a bold sentence that says which steps run a script is a scripted rule',
     step_line('**No script for this step.**'),
     lambda doc: scripted_rules(doc) == ['- **No script for this step.**'], scripted_rules)
case('u: a bold sentence that says a step is scripted is a scripted rule',
     step_line('**None of Steps 1 and 2 is scripted.**'),
     lambda doc: scripted_rules(doc) == ['- **None of Steps 1 and 2 is scripted.**'], scripted_rules)
case('u: a label only partly in backticks is no code term, and its uses outside code count',
     lambda s: (glossary_term('- **`#v1` copy** — the reformatted copy of the file.\n')(s),
                step_line('Write the `#v1` copy, and then read the #v1 copy.')(s)),
     lambda doc: '#v1 copy' not in unused(doc) and uses_of('#v1 copy')(doc) == (2, 0), uses_of('#v1 copy'))
case('u: a CONFIGURATION label partly in backticks is used by its uses with the backticks',
     lambda s: (config_term('- **`#v1` copies** — `checkpoints\\\\demo\\\\x#v1.md`.\n')(s),
                step_line('Read the `#v1` copies.')(s)),
     lambda doc: '#v1 copies' not in unused(doc), unused)
case('u: a label wholly in backticks stays a code term',
     lambda s: (glossary_term('- **`run all`** — the selector of every step.\n')(s),
                step_line('Say run all, or `run all`.')(s)),
     lambda doc: uses_of('run all')(doc) == (1, 0), uses_of('run all'))
case('u: the text after a # in a longer file name is no data file',
     must_follow('- The link opens `<name>` at a heading `v1.md`: `[SKILL#v1.md](x/SKILL%23v1.md)`.'),
     lambda doc: data_file('v1.md')(doc) is None, data_file('v1.md'))
case('u: a step that names SKILL#v1.md does not name v1.md',
     lambda s: (must_follow('- The run writes `v1.md`.')(s), step_line('Copy SKILL.md to `SKILL#v1.md`.')(s)),
     lambda doc: data_file('v1.md')(doc)['named_by_steps'] == [], data_file('v1.md'))


def reads_config(name):
    return lambda doc: next(f['reads_config_yaml'] for f in doc['dir_config_shape']['files_scanned'] if f['file'] == name)


case('u: a longer file name, as sync_config.yaml, is no read of config.yaml',
     lambda s: (s / 'scripts/tool.py').write_text('A = ("sync_config.yaml",)\nB = "config.yaml"\nC = "assets/config.yaml"\n',
                                                   encoding='utf-8'),
     lambda doc: reads_config('scripts/tool.py')(doc) == [2, 3], reads_config('scripts/tool.py'))


def home_paths(doc):
    return [(h['file'], h['text']) for h in doc['dir_config_shape']['hardcoded_paths'] if h['fact'] == 'absolute_path']


case('u: a path that starts at ~/ is an absolute path of the script and of SKILL.md',
     lambda s: ((s / 'scripts/tool.py').write_text("DIRS = ('~/Dropbox/2-Areas-I', 'a~/b')\n", encoding='utf-8'),
                step_line('Write it to `~/Backups/x`.')(s)),
     lambda doc: home_paths(doc) == [('scripts/tool.py', '~/Dropbox/2-Areas-I')]
     and [a['text'] for a in doc['config_shape']['absolute_paths']] == ['~/Backups/x'],
     lambda doc: (home_paths(doc), doc['config_shape']['absolute_paths']))

bad = 0
for name, ok, out in results:
    print(f'{"[PASS]" if ok else "[FAIL]"} {name}')
    if not ok:
        bad += 1
        print('     ' + out.replace('\n', '\n     '))
print(f'{len(results) - bad} of {len(results)} cases passed')
sys.exit(1 if bad else 0)
