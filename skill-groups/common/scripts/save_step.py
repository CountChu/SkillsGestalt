#!/usr/bin/env python3
"""The step saver of every skill: the Run Number, the step files and the run record of a run.

run-data-rules.md gives the shape, and save_step.md, the rule doc of this script, gives each rule
that it examines before it writes. A run has a Run Number, {yymmdd}.{N}; its run record is
database/skill-runs/{skill}/{yymmdd}.{N}.yaml, with the fields skill, run, prompts, result, stopped_at,
stopped_reason and end. A skill whose SKILL.md gives a Working Dir - the Checkpoint Dir checkpoints/{skill}/{run}/ or
the Temp Dir temp/{skill}/{run}/ - writes the outputs of each step there, in step_{N}.yaml. A skill
with no Working Dir writes no step file: a save only updates its run record.

  --new-run  Step 0: the Run Number is the largest {N} of today in database/skill-runs/{skill}/ and in
             the Working Dir of the skill, plus 1. The run record is written at once - only if no file
             has that name, so two runs cannot get the same number - with the first item of prompts:
             --prompt, --model and begin, from the clock. The Working Dir is made. Prints, as JSON, the
             run, the Working Dir (null for a skill without one) and the run record.
  --in-run   with --new-run, <skill>/<run>: a skill with no Working Dir that operates in a run of a
             different skill; the JSON also gives the Working Dir of that run, where its files go.
  --run      the Run Number of the run whose step is saved: writes step_{N}.yaml in the Working Dir,
             replacing the one an earlier save of the same step wrote, and updates the run record:
             stopped_at again, or result: completed and end.
  --prompt   with --run: the first step of a command that continues the run, as asd-ste replace: the run
             record gets one more item in prompts, with --model and begin from the clock.
  --summary  a findings file: the step file gets its path, as findings_file, and its verdict, failed
             and exit_status - never the findings themselves, which stay in that file.
  --set      key=value, the value as text.
  --json     key=value, the value as JSON: true, 3, ["a", "b"], {"hash": "1a2b3c4"}; or key=@<file>, a
             file that holds the JSON. Windows PowerShell 5.1 drops the double quotes inside an
             argument, so a value with a text in it goes in a file of the Working Dir, such as
             step_2-confirmed.json, whose path is read from the current directory, as --summary.
  --stopped  why the run stopped in this step: the step file gets it as stopped, and the run record
             gets result: stopped, stopped_at and stopped_reason, also with --no-step-file.
  --last     the last step of the run: the run record gets result: completed and end, from the clock.
  --no-step-file  write no step file, also for a skill that has a Working Dir.
  --append   key=value, the value as JSON or @<file>, as --json: one more item at the end of the list of that key, and
             one more for each --append of the same key, in their order. The save keeps the step
             file that is there and changes only the keys it gives, so a step of a command that
             repeats grows by one entry for each time it runs.
  --next-k   with --run and no --step: a name pattern of a file of the Working Dir, with {K} one
             time and * for any text, for example update-{K}-probes.txt or doc-{K}/. Prints the
             largest {K} of the names that match one of the patterns, plus 1, or 1 when none
             match, and writes nothing: one {K} for all the files that a command makes together.

The workspace root is the directory --root names, or else the nearest directory, from the current
directory up, whose config.yaml has skillGroups. It is never found from this file: a workspace can
read a skill group in place from a different workspace. The skill is found under the roots of the
skillGroups of that config.yaml.

Usage:
  python save_step.py --skill <skill> --new-run --prompt "<invocation>" --model "<model>" [--in-run <skill>/<run>]
  python save_step.py --skill <skill> --run <yymmdd.N> --step N [--prompt "<invocation>" --model "<model>"]
                      [--summary <findings json>] [--set key=value]... [--json key=value]...
                      [--append key=value]... [--stopped "<why>"] [--last] [--no-step-file]
  python save_step.py --skill <skill> --run <yymmdd.N> --next-k "<pattern>" [--next-k "<pattern>"]...

Before it writes, a save compares itself with the run record: a save of Step 0 without --prompt goes
only into a run that Step 0 started (rule 11), and a save into a completed run without --prompt or
--last prints a [WARN] (rule 12), and still writes.

Needs PyYAML. Exit status: 0 saved, also after a [WARN]; 2 a rule of save_step.md fails, and the message
names the rule.
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
import sys
from pathlib import Path

import yaml

TIME_FORMAT = '%Y-%m-%d %H:%M:%S'
RUN_RE = re.compile(r'^(\d{6})\.(\d+)$')
SUMMARY_KEYS = ('verdict', 'failed', 'exit_status')
WORKING_DIR_RE = re.compile(r'^- \*\*Working Dir\*\* — the (Checkpoint|Temp) Dir\b', re.M)
WORKSPACE_HELP = ('the root of the workspace the skill runs in (default: the nearest directory, '
                  'from the current directory up, whose config.yaml has skillGroups)')


class Dumper(yaml.SafeDumper):
    """YAML that writes a text of several lines as a block, the way it reads: the prompt, a sentence."""


def text_block(dumper: yaml.SafeDumper, value: str) -> yaml.ScalarNode:
    return dumper.represent_scalar('tag:yaml.org,2002:str', value, style='|' if '\n' in value else None)


Dumper.add_representer(str, text_block)


class SaveError(Exception):
    """A save that a rule of save_step.md refuses: exit status 2."""

    def __init__(self, message: str, rule: int | None = None):
        super().__init__(f'rule {rule}: {message}' if rule else message)


def workspace_config(d: Path) -> dict | None:
    """The workspace configuration in d: its config.yaml when that has a skillGroups mapping, else None."""
    cfg = d / 'config.yaml'
    if not cfg.is_file():
        return None
    try:
        doc = yaml.safe_load(cfg.read_text(encoding='utf-8'))
    except (OSError, UnicodeDecodeError, yaml.YAMLError):
        return None
    return doc if isinstance(doc, dict) and isinstance(doc.get('skillGroups'), dict) else None


def workspace_root(explicit: str | Path | None = None) -> Path:
    """The root of the workspace the skill runs in: --root, or else the nearest directory, from the
    current directory up, whose config.yaml has skillGroups - never found from this file."""
    if explicit:
        root = Path(explicit).expanduser().resolve()
        if workspace_config(root) is None:
            raise SaveError(f'{explicit} is not the root of a workspace: {root} holds no config.yaml '
                            'with skillGroups - name the root of the workspace the skill runs in')
        return root
    here = Path.cwd().resolve()
    root = next((d for d in [here, *here.parents] if workspace_config(d) is not None), None)
    if root is None:
        raise SaveError(f'no config.yaml with skillGroups in {here} or in a directory above it - '
                        'run from the workspace the skill runs in, or name its root')
    return root


def skill_dir(root: Path, skill: str) -> Path:
    """The directory of the skill: <root of a skill group>/skills/<skill>/ that holds a SKILL.md."""
    groups = (workspace_config(root) or {}).get('skillGroups') or {}
    for value in groups.values():
        base = Path(str(value).replace('\\', '/')).expanduser()
        d = (base if base.is_absolute() else root / base) / 'skills' / skill
        if (d / 'SKILL.md').is_file():
            return d
    raise SaveError(f'{skill} - no skill group of skillGroups in config.yaml has this skill: '
                    'give the name of a skill', 1)


def working_dir_kind(root: Path, skill: str) -> str | None:
    """'checkpoints' or 'temp', from the Working Dir line of the SKILL.md of the skill, or None."""
    m = WORKING_DIR_RE.search((skill_dir(root, skill) / 'SKILL.md').read_text(encoding='utf-8'))
    return None if m is None else 'checkpoints' if m.group(1) == 'Checkpoint' else 'temp'


def working_dir(root: Path, skill: str, run: str, kind: str | None = None) -> Path | None:
    kind = kind or working_dir_kind(root, skill)
    return root / kind / skill / run if kind else None


def run_record(root: Path, skill: str, run: str) -> Path:
    return root / 'database' / 'skill-runs' / skill / f'{run}.yaml'


def dump(value) -> str:
    return yaml.dump(value, Dumper=Dumper, sort_keys=False, allow_unicode=True, width=1000)


def now() -> str:
    return datetime.datetime.now().strftime(TIME_FORMAT)


def next_number(root: Path, skill: str, today: str, kind: str | None) -> int:
    """Today's largest {N} in the run records and the Working Dirs of the skill, plus 1."""
    places = [root / 'database' / 'skill-runs' / skill]
    if kind:
        places.append(root / kind / skill)
    used = [int(m.group(2)) for d in places if d.is_dir() for p in d.iterdir()
            if (m := RUN_RE.match(p.name[:-5] if p.name.endswith('.yaml') else p.name)) and m.group(1) == today]
    return max(used, default=0) + 1


def new_run(root: Path, skill: str, prompt: str, model: str, in_run: str | None = None) -> dict:
    """Get the Run Number of a new run, write its run record at once, and make its Working Dir."""
    if not prompt or not model:
        raise SaveError('a new run needs --prompt, the canonical skill invocation, and --model', 2)
    kind = working_dir_kind(root, skill)
    host = None
    if in_run:
        other, _, orun = in_run.partition('/')
        okind = working_dir_kind(root, other) if other else None
        host = working_dir(root, other, orun, okind) if okind and RUN_RE.match(orun) else None
        if kind or host is None or not host.is_dir():
            raise SaveError(f'--in-run {in_run} - only a skill with no Working Dir operates in a run of a different '
                            'skill, and that run must have a Working Dir: give <skill>/<yymmdd.N> of a run that is there', 6)
    today = datetime.date.today().strftime('%y%m%d')
    records = root / 'database' / 'skill-runs' / skill
    records.mkdir(parents=True, exist_ok=True)
    n = next_number(root, skill, today, kind)
    while True:
        run = f'{today}.{n}'
        try:
            with run_record(root, skill, run).open('x', encoding='utf-8') as f:
                f.write(dump({'skill': skill, 'run': run, 'prompts': [{'prompt': prompt, 'model': model, 'begin': now()}],
                              'result': 'stopped', 'stopped_at': 'step_0'}))
            break
        except FileExistsError:   # another run took the number between the look and the write
            n += 1
    wd = working_dir(root, skill, run, kind)
    if wd:
        wd.mkdir(parents=True, exist_ok=True)
    out = {'run': run,
           'working_dir': wd.relative_to(root).as_posix() if wd else None,
           'run_record': run_record(root, skill, run).relative_to(root).as_posix()}
    if host:
        out['in_run_dir'] = host.relative_to(root).as_posix()
    return out


def summary_of(path: Path, folder: Path, root: Path) -> dict:
    """The path of a findings file and its verdict, as a step file holds them."""
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError) as e:
        raise SaveError(f'{path} - cannot read the findings file: {e}', 7)
    if not isinstance(data, dict):
        raise SaveError(f'{path} - the findings file does not hold a JSON object', 7)
    resolved = path.resolve()
    try:
        shown = resolved.relative_to(folder.resolve()).as_posix()
    except ValueError:
        try:
            shown = resolved.relative_to(root).as_posix()
        except ValueError:
            shown = str(path)
    return {'findings_file': shown, **{k: data[k] for k in SUMMARY_KEYS if k in data}}


def check_run(root: Path, skill: str, run: str) -> Path:
    """The run record of the run, which must be there: rule 3."""
    if not RUN_RE.match(run):
        raise SaveError(f'--run {run} - a Run Number is {{yymmdd}}.{{N}}', 3)
    record_path = run_record(root, skill, run)
    if not record_path.is_file():
        raise SaveError(f'--run {run} - {skill} has no run record {record_path.relative_to(root).as_posix()}: '
                        'Step 0 gets the Run Number with --new-run', 3)
    return record_path


def next_k(root: Path, skill: str, run: str, patterns: list[str]) -> int:
    """The largest {K} of the names in the Working Dir that match one of the patterns, plus 1."""
    check_run(root, skill, run)
    folder = working_dir(root, skill, run)
    if folder is None:
        raise SaveError(f'{skill} has no Working Dir, so it has no file to number: give no --next-k', 10)
    regexes = []
    for pattern in patterns:
        name = pattern.rstrip('/')
        if name.count('{K}') != 1 or '/' in name or '\\' in name:
            raise SaveError(f'{pattern} - a pattern gives {{K}} one time, and is the name of one file or '
                            'directory in the Working Dir, for example update-{K}-probes.txt', 10)
        parts = [re.escape(s).replace(r'\*', '.*') for s in name.split('{K}')]
        regexes.append(re.compile(f'^{parts[0]}(\\d+){parts[1]}$'))
    used = [int(m.group(1)) for p in (folder.iterdir() if folder.is_dir() else []) for r in regexes
            if (m := r.match(p.name))]
    return max(used, default=0) + 1


def save(root: Path, skill: str, run: str, step: int, outputs: dict, stopped: str | None = None, last: bool = False,
         prompt: str | None = None, model: str | None = None, step_file: bool = True,
         append: dict | None = None) -> dict:
    """Write step_{step}.yaml with the outputs, when the skill has a Working Dir, and update the run
    record: stopped_at again, or result: completed and end; with a prompt, one more item in prompts first.
    With append, a mapping of each key to its items, keep the step file that is there, and add the
    items at the end of the list of their key."""
    if (prompt is None) != (model is None):
        raise SaveError('--prompt and --model go together: give both, or neither', 4)
    record_path = check_run(root, skill, run)
    try:
        record = yaml.safe_load(record_path.read_text(encoding='utf-8')) or {}
    except (OSError, yaml.YAMLError) as e:
        raise SaveError(f'cannot read {record_path}: {e}', 3)
    if not isinstance(record, dict):
        raise SaveError(f'{record_path} does not hold a mapping', 3)
    warnings = check_state(record, run, step, prompt is not None, last)
    folder = working_dir(root, skill, run)
    data = dict(outputs)
    if stopped:
        data['stopped'] = stopped
    written = None
    if folder is None:
        if outputs or append:
            raise SaveError(f'{skill} has no Working Dir, so a step file has no place: give no --set, --json, --summary or --append', 5)
    elif append and not step_file:
        raise SaveError('--append adds to the step file, so it goes without --no-step-file', 9)
    elif step_file:
        folder.mkdir(parents=True, exist_ok=True)
        written = folder / f'step_{step}.yaml'
        if append:
            data = {**kept_step_file(written, root), **data}
            for key, items in append.items():
                if key in outputs:
                    raise SaveError(f'{key} - given twice: in --append, and in --set, --json or --summary', 9)
                if not isinstance(data.get(key, []), list):
                    raise SaveError(f'{key} - {written.relative_to(root).as_posix()} holds a value that is not a list: '
                                    '--append adds an item only to a list', 9)
                data[key] = [*data.get(key, []), *items]
        written.write_text(dump(data) if data else '{}\n', encoding='utf-8', newline='\n')
    if prompt is not None:   # a command that continues the run, as asd-ste replace
        record['prompts'] = [*(record.get('prompts') or []), {'prompt': prompt, 'model': model, 'begin': now()}]
    for key in ('result', 'stopped_at', 'stopped_reason', 'end'):
        record.pop(key, None)
    if stopped:   # the run stops in this step: this step did not complete, and the record keeps why
        record.update({'result': 'stopped', 'stopped_at': f'step_{step}', 'stopped_reason': stopped})
    elif last:
        record.update({'result': 'completed', 'end': now()})
    else:   # until the last step, the record says where an interrupted run stops: at the next step
        record.update({'result': 'stopped', 'stopped_at': f'step_{step + 1}'})
    record_path.write_text(dump(record), encoding='utf-8', newline='\n')
    return {'step_file': written, 'run_record': record_path, 'result': record['result'], 'warnings': warnings}


def check_state(record: dict, run: str, step: int, reopens: bool, last: bool) -> list[str]:
    """Compare the save with the state of the run record before it writes: rule 11 refuses a save of
    Step 0 into a run that is past its start, and rule 12 warns of a save that sets a completed run to
    stopped. Returns the warnings."""
    result, at = record.get('result'), record.get('stopped_at')
    state = f'result {result}' + (f' and stopped_at {at}' if at else '')
    if step == 0 and not reopens and not (result == 'stopped' and at in ('step_0', 'step_1')):
        raise SaveError(f'--run {run} --step 0 - the run record has {state}: a save of Step 0 without --prompt '
                        'goes only into a run that Step 0 started, with result stopped and stopped_at step_0 or '
                        'step_1 - get a new Run Number with --new-run, or give --prompt and --model for a command '
                        'that continues the run', 11)
    if result == 'completed' and not reopens and not last:
        return [f'rule 12: --run {run} --step {step} - the run record has result completed, and this save has no '
                '--prompt and no --last: it sets the result to stopped - give --last to keep it completed, or '
                '--prompt and --model for a command that continues the run']
    return []


def kept_step_file(path: Path, root: Path) -> dict:
    """The mapping of the step file that is there, or {} when there is none."""
    if not path.is_file():
        return {}
    try:
        data = yaml.safe_load(path.read_text(encoding='utf-8'))
    except (OSError, yaml.YAMLError) as e:
        raise SaveError(f'cannot read {path.relative_to(root).as_posix()}: {e}', 9)
    if data is None:
        return {}
    if not isinstance(data, dict):
        raise SaveError(f'{path.relative_to(root).as_posix()} does not hold a mapping: --append keeps its keys', 9)
    return data


def json_value(value: str):
    """A --json or --append value: JSON, or @<file>, a file that holds the JSON."""
    if not value.startswith('@'):
        try:
            return json.loads(value)
        except ValueError as e:
            raise ValueError(f'the value is not JSON: {e}')
    path = Path(value[1:])
    try:
        text = path.read_text(encoding='utf-8-sig')   # PowerShell 5.1 writes a BOM
    except OSError as e:
        raise ValueError(f'cannot read {value}: {e}')
    try:
        return json.loads(text)
    except ValueError as e:
        raise ValueError(f'{value} does not hold JSON: {e}')


def pairs(items: list[str], parse) -> dict:
    """key=value arguments as a mapping, each value read by `parse`."""
    out = {}
    for item in items:
        key, sep, value = item.partition('=')
        if not sep or not key.strip():
            raise SaveError(f'{item} - not key=value', 8)
        try:
            out[key.strip()] = parse(value)
        except ValueError as e:
            raise SaveError(f'{key.strip()} - {e}', 8)
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description='The Run Number, the step files and the run record of a run.')
    ap.add_argument('--skill', required=True, help='the name of the skill')
    ap.add_argument('--new-run', action='store_true', help='get the Run Number, and write the run record')
    ap.add_argument('--in-run', help='with --new-run: <skill>/<run> of the run that this skill operates in')
    ap.add_argument('--prompt', help='the canonical skill invocation: with --new-run, or with --run for a command that continues the run')
    ap.add_argument('--model', help='with --prompt: the AI model that operates the command')
    ap.add_argument('--run', help='the Run Number, {yymmdd}.{N}')
    ap.add_argument('--step', type=int)
    ap.add_argument('--summary', type=Path, help='a findings file: its path and verdict go into the step file')
    ap.add_argument('--set', action='append', default=[], metavar='KEY=VALUE', help='a value as text')
    ap.add_argument('--json', action='append', default=[], metavar='KEY=VALUE', help='a value as JSON, or @<file> that holds it')
    ap.add_argument('--stopped', help='why the run stopped in this step')
    ap.add_argument('--last', action='store_true', help='the last step: result completed')
    ap.add_argument('--no-step-file', action='store_true', help='write no step file')
    ap.add_argument('--append', action='append', default=[], metavar='KEY=VALUE',
                    help='a value as JSON or @<file>, added at the end of the list of the key; the step file keeps its other keys')
    ap.add_argument('--next-k', action='append', default=[], metavar='PATTERN',
                    help='with --run and no --step: print the next {K} of the files of the Working Dir that match')
    ap.add_argument('--root', type=Path, help=WORKSPACE_HELP)
    a = ap.parse_args()
    try:
        root = workspace_root(a.root)
        skill_dir(root, a.skill)
        if a.new_run:
            print(json.dumps(new_run(root, a.skill, a.prompt, a.model, a.in_run), ensure_ascii=False, indent=1))
            return
        if a.next_k:
            if a.run is None or a.step is not None:
                raise SaveError('--next-k goes with --run and without --step: it saves nothing', 10)
            print(next_k(root, a.skill, a.run, a.next_k))
            return
        if a.run is None or a.step is None:
            raise SaveError('a save needs --run and --step; Step 0 uses --new-run', 3)
        folder = working_dir(root, a.skill, a.run) or root
        outputs = summary_of(a.summary, folder, root) if a.summary else {}
        given = {**pairs(a.set, str), **pairs(a.json, json_value)}
        clash = sorted(set(given) & set(outputs))
        if clash:   # a value given by hand would silently replace one the summary holds
            raise SaveError(f'{", ".join(clash)} - given twice: in --summary, and in --set or --json', 8)
        outputs.update(given)
        appended = {}
        for key, item in [(k, v) for x in a.append for k, v in pairs([x], json_value).items()]:
            appended.setdefault(key, []).append(item)   # each --append of a key adds one item, in order
        done = save(root, a.skill, a.run, a.step, outputs, a.stopped, a.last, a.prompt, a.model, not a.no_step_file,
                    appended)
    except SaveError as e:
        print(f'[FAIL] {e}', file=sys.stderr)
        sys.exit(2)
    for w in done['warnings']:
        print(f'[WARN] {w}')
    where = done['step_file'].relative_to(root).as_posix() if done['step_file'] else 'no step file'
    print(f"saved step_{a.step} of run {a.run}: {where}, "
          f"updated {done['run_record'].relative_to(root).as_posix()}: result {done['result']}")


if __name__ == '__main__':
    main()
