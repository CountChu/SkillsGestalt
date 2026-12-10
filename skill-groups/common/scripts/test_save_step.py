#!/usr/bin/env python3
"""Test save_step.py against the correct and incorrect examples of save_step.md.

Each case makes a small workspace in a new temporary directory: a config.yaml and three skills -
`demo` with a Checkpoint Dir, `tempo` with a Temp Dir and `plain` with no Working Dir. It runs the
commands of the case with save_step.py, and compares the exit status, a line of the output and the
files with the case. It removes the directory after the case.

  python3 test_save_step.py

Every case prints one line, [PASS] or [FAIL], each failure followed by what the script gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

import yaml

SCRIPT = Path(__file__).resolve().parent / 'save_step.py'
SKILLS = {
    'demo': '- **Working Dir** — the Checkpoint Dir, `checkpoints\\demo\\{yymmdd}.{N}\\`.\n',
    'tempo': '- **Working Dir** — the Temp Dir, `temp\\tempo\\{yymmdd}.{N}\\`.\n',
    'plain': '- **Run record** — `database\\skill-runs\\plain\\{yymmdd}.{N}.yaml`.\n',
}


def workspace():
    d = Path(tempfile.mkdtemp()).resolve()
    (d / 'config.yaml').write_text('skillGroups:\n  common: skill-groups/common\n', encoding='utf-8')
    for name, line in SKILLS.items():
        s = d / 'skill-groups/common/skills' / name
        s.mkdir(parents=True)
        (s / 'SKILL.md').write_text(f'---\nname: {name}\n---\n\n# CONFIGURATION\n\n{line}', encoding='utf-8')
    return d


def call(d, *args):
    r = subprocess.run([sys.executable, str(SCRIPT), '--root', str(d), *args], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def new(d, skill='demo', *extra):
    code, out = call(d, '--skill', skill, '--new-run', '--prompt', f'/{skill} x', '--model', 'm', *extra)
    return json.loads(out) if code == 0 else None


def record(d, skill, run):
    return yaml.safe_load((d / 'database/skill-runs' / skill / f'{run}.yaml').read_text(encoding='utf-8'))


def case_new_run(d):
    a, b = new(d), new(d)
    rec = record(d, 'demo', a['run'])
    ok = (a['run'].endswith('.1') and b['run'].endswith('.2') and a['working_dir'] == f'checkpoints/demo/{a["run"]}'
          and (d / a['working_dir']).is_dir() and rec['prompts'][0]['model'] == 'm' and rec['stopped_at'] == 'step_0')
    return ok, json.dumps([a, b])


def case_temp_dir(d):
    a = new(d, 'tempo')
    return a['working_dir'] == f'temp/tempo/{a["run"]}' and (d / a['working_dir']).is_dir(), json.dumps(a)


def case_save_last(d):
    a = new(d)
    c1, o1 = call(d, '--skill', 'demo', '--run', a['run'], '--step', '0', '--set', 'source=a.md', '--json', 'n=3')
    c2, o2 = call(d, '--skill', 'demo', '--run', a['run'], '--step', '3', '--prompt', '/demo x run step 3', '--model', 'm2')
    c3, o3 = call(d, '--skill', 'demo', '--run', a['run'], '--step', '4', '--last')
    rec = record(d, 'demo', a['run'])
    step0 = yaml.safe_load((d / a['working_dir'] / 'step_0.yaml').read_text(encoding='utf-8'))
    ok = (c1 == c2 == c3 == 0 and step0 == {'source': 'a.md', 'n': 3} and len(rec['prompts']) == 2
          and rec['result'] == 'completed' and 'end' in rec and 'stopped_at' not in rec)
    return ok, o1 + o2 + o3 + json.dumps(rec)


def case_plain(d):
    a = new(d, 'plain')
    c, o = call(d, '--skill', 'plain', '--run', a['run'], '--step', '0')
    rec = record(d, 'plain', a['run'])
    ok = a['working_dir'] is None and c == 0 and 'no step file' in o and rec['stopped_at'] == 'step_1' \
        and not (d / 'checkpoints').exists()
    return ok, json.dumps(a) + o


def case_stopped(d):
    a = new(d, 'plain')
    c1, o1 = call(d, '--skill', 'plain', '--run', a['run'], '--step', '1', '--no-step-file', '--stopped', 'a placeholder in the source')
    rec1 = record(d, 'plain', a['run'])
    c2, o2 = call(d, '--skill', 'plain', '--run', a['run'], '--step', '1', '--prompt', '/plain x run step 1', '--model', 'm')
    rec2 = record(d, 'plain', a['run'])
    ok = (c1 == c2 == 0 and rec1['result'] == 'stopped' and rec1['stopped_at'] == 'step_1'
          and rec1['stopped_reason'] == 'a placeholder in the source' and 'stopped_reason' not in rec2)
    return ok, o1 + o2 + json.dumps([rec1, rec2])


def case_in_run(d):
    host = new(d)
    a = new(d, 'plain', '--in-run', f'demo/{host["run"]}')
    return a is not None and a['in_run_dir'] == host['working_dir'], json.dumps([host, a])


def case_append(d):
    a = new(d)
    s = ('--skill', 'demo', '--run', a['run'], '--step', '3')
    c1, o1 = call(d, *s, '--set', 'appDir=x', '--append', 'updates={"n": 1}')
    c2, o2 = call(d, *s, '--append', 'updates={"n": 2}', '--json', 'port=8174', '--append', 'updates={"n": 3}')
    step3 = yaml.safe_load((d / a['working_dir'] / 'step_3.yaml').read_text(encoding='utf-8'))
    ok = c1 == c2 == 0 and step3 == {'appDir': 'x', 'updates': [{'n': 1}, {'n': 2}, {'n': 3}], 'port': 8174}
    return ok, o1 + o2 + json.dumps(step3)


def case_next_k(d):
    a = new(d)
    wd = d / a['working_dir']
    first = call(d, '--skill', 'demo', '--run', a['run'], '--next-k', 'update-{K}-probes.txt')
    for name in ('update-1-probes.txt', 'update-2-server.log', 'vibe-7-open.yaml'):
        (wd / name).write_text('x', encoding='utf-8')
    (wd / 'doc-3').mkdir()
    both = call(d, '--skill', 'demo', '--run', a['run'], '--next-k', 'update-{K}-probes.txt', '--next-k', 'update-{K}-server.log')
    star = call(d, '--skill', 'demo', '--run', a['run'], '--next-k', 'vibe-{K}-*')
    doc = call(d, '--skill', 'demo', '--run', a['run'], '--next-k', 'doc-{K}/')
    got = [r[1].strip() for r in (first, both, star, doc)]
    return all(r[0] == 0 for r in (first, both, star, doc)) and got == ['1', '3', '8', '4'], json.dumps(got)


def case_step_0_new_run(d):
    a = new(d)
    c, o = call(d, '--skill', 'demo', '--run', a['run'], '--step', '0', '--set', 'source=a.md')
    rec = record(d, 'demo', a['run'])
    return c == 0 and '[WARN]' not in o and rec['stopped_at'] == 'step_1', o + json.dumps(rec)


def case_step_0_reopen(d):
    a = new(d)
    call(d, '--skill', 'demo', '--run', a['run'], '--step', '4', '--last')
    c, o = call(d, '--skill', 'demo', '--run', a['run'], '--step', '0', '--prompt', '/demo x', '--model', 'm')
    rec = record(d, 'demo', a['run'])
    ok = c == 0 and '[WARN]' not in o and len(rec['prompts']) == 2 and rec['stopped_at'] == 'step_1'
    return ok, o + json.dumps(rec)


def completed(d):
    run = new(d)['run']
    call(d, '--skill', 'demo', '--run', run, '--step', '4', '--last')
    return run


def stopped_at_3(d):
    run = new(d)['run']
    call(d, '--skill', 'demo', '--run', run, '--step', '2')
    return run


def case_step_0_refused(d):
    run = stopped_at_3(d)
    path = d / 'database/skill-runs/demo' / f'{run}.yaml'
    before = path.read_text(encoding='utf-8')
    c, o = call(d, '--skill', 'demo', '--run', run, '--step', '0', '--set', 'source=a.md')
    ok = (c == 2 and '[FAIL] rule 11: ' in o and path.read_text(encoding='utf-8') == before
          and not (d / 'checkpoints/demo' / run / 'step_0.yaml').exists())
    return ok, o


def case_warn_completed(d):
    run = completed(d)
    c1, o1 = call(d, '--skill', 'demo', '--run', run, '--step', '6', '--set', 'applied=1')
    rec = record(d, 'demo', run)
    step6 = yaml.safe_load((d / 'checkpoints/demo' / run / 'step_6.yaml').read_text(encoding='utf-8'))
    c2, o2 = call(d, '--skill', 'demo', '--run', run, '--step', '6', '--last')
    ok = (c1 == 0 and '[WARN] rule 12: ' in o1 and 'has result completed, and this save has no --prompt and no --last' in o1
          and rec['result'] == 'stopped' and step6 == {'applied': '1'}
          and c2 == 0 and '[WARN]' not in o2 and record(d, 'demo', run)['result'] == 'completed')
    return ok, o1 + o2 + json.dumps(rec)


def case_last_keeps_completed(d):
    run = completed(d)
    c, o = call(d, '--skill', 'demo', '--run', run, '--step', '6', '--last')
    return c == 0 and '[WARN]' not in o and record(d, 'demo', run)['result'] == 'completed', o


def case_json_file(d):
    a = new(d)
    w = d / a['working_dir']
    (w / 'step_2-confirmed.json').write_text('["asd/old", "top.log"]', encoding='utf-8')
    (w / 'step_2-updates.json').write_text('{"n": 1}', encoding='utf-8-sig')   # with a BOM, as PowerShell 5.1 writes
    c, o = call(d, '--skill', 'demo', '--run', a['run'], '--step', '2', '--json', 'n=3',
                '--json', f'confirmed=@{w / "step_2-confirmed.json"}', '--append', f'updates=@{w / "step_2-updates.json"}')
    step2 = yaml.safe_load((w / 'step_2.yaml').read_text(encoding='utf-8')) if c == 0 else None
    return step2 == {'n': 3, 'confirmed': ['asd/old', 'top.log'], 'updates': [{'n': 1}]}, o + json.dumps(step2)


def expect_fail(rule, line, setup):
    def run_case(d):
        code, out = setup(d)
        return code == 2 and f'[FAIL] rule {rule}: ' in out and line in out, out
    return run_case


CASES = [
    ('rule 1 correct: a new run gets the next number and a Working Dir', case_new_run),
    ('rule 1 incorrect: a skill that no skill group has', expect_fail(1, 'nosuch - no skill group of skillGroups in config.yaml has this skill',
        lambda d: call(d, '--skill', 'nosuch', '--new-run', '--prompt', 'p', '--model', 'm'))),
    ('rule 2 correct: a skill with a Temp Dir', case_temp_dir),
    ('rule 2 incorrect: a new run without --model', expect_fail(2, 'a new run needs --prompt, the canonical skill invocation, and --model',
        lambda d: call(d, '--skill', 'demo', '--new-run', '--prompt', 'p'))),
    ('rule 3 correct: a save, a run step N and the last step', case_save_last),
    ('rule 3 incorrect: a run with no run record', expect_fail(3, '--run 261128.9 - demo has no run record',
        lambda d: call(d, '--skill', 'demo', '--run', '261128.9', '--step', '1'))),
    ('rule 4 incorrect: --prompt without --model', expect_fail(4, '--prompt and --model go together',
        lambda d: call(d, '--skill', 'demo', '--run', new(d)['run'], '--step', '1', '--prompt', 'p'))),
    ('rule 5 correct: a skill with no Working Dir updates only its run record', case_plain),
    ('rule 5 correct: --stopped with no step file keeps why in the run record, until a later save', case_stopped),
    ('rule 5 incorrect: outputs for a skill with no Working Dir', expect_fail(5, 'plain has no Working Dir, so a step file has no place',
        lambda d: call(d, '--skill', 'plain', '--run', new(d, 'plain')['run'], '--step', '0', '--set', 'a=b'))),
    ('rule 6 correct: --in-run gives the Working Dir of the other run', case_in_run),
    ('rule 6 incorrect: --in-run for a skill that has a Working Dir', expect_fail(6, 'only a skill with no Working Dir operates in a run of a different skill',
        lambda d: call(d, '--skill', 'demo', '--new-run', '--prompt', 'p', '--model', 'm', '--in-run', f'demo/{new(d)["run"]}'))),
    ('rule 7 incorrect: a findings file that is not there', expect_fail(7, 'cannot read the findings file',
        lambda d: call(d, '--skill', 'demo', '--run', new(d)['run'], '--step', '3', '--summary', str(d / 'none.json')))),
    ('rule 8 incorrect: a value that is not key=value', expect_fail(8, 'oops - not key=value',
        lambda d: call(d, '--skill', 'demo', '--run', new(d)['run'], '--step', '1', '--set', 'oops'))),
    ('rule 8 correct: --json and --append read the JSON from a file with @', case_json_file),
    ('rule 8 incorrect: an @ file that is not there', expect_fail(8, 'confirmed - cannot read @',
        lambda d: call(d, '--skill', 'demo', '--run', new(d)['run'], '--step', '2', '--json', f'confirmed=@{d / "none.json"}'))),
    ('rule 8 incorrect: an @ file that does not hold JSON', expect_fail(8, 'does not hold JSON',
        lambda d: ((d / 'bad.json').write_text('[asd/old, top.log]', encoding='utf-8'),
                   call(d, '--skill', 'demo', '--run', new(d)['run'], '--step', '2', '--json', f'confirmed=@{d / "bad.json"}'))[1])),
    ('rule 9 correct: --append adds one entry, and keeps the other keys', case_append),
    ('rule 9 incorrect: --append to a key that is not a list', expect_fail(9, 'appDir - checkpoints/demo/',
        lambda d: (lambda r: (call(d, '--skill', 'demo', '--run', r, '--step', '1', '--set', 'appDir=x'),
                              call(d, '--skill', 'demo', '--run', r, '--step', '1', '--append', 'appDir={"n": 1}'))[1])(new(d)['run']))),
    ('rule 10 correct: --next-k gives one {K} for the files of one command', case_next_k),
    ('rule 10 incorrect: a pattern without {K}', expect_fail(10, 'update-probes.txt - a pattern gives {K} one time',
        lambda d: call(d, '--skill', 'demo', '--run', new(d)['run'], '--next-k', 'update-probes.txt'))),
    ('rule 11 correct: Step 0 saved into the run that --new-run started', case_step_0_new_run),
    ('rule 11 correct: Step 0 with --prompt reopens a completed run', case_step_0_reopen),
    ('rule 11 incorrect: Step 0 without --prompt into a completed run', expect_fail(11, '--step 0 - the run record has result completed:',
        lambda d: call(d, '--skill', 'demo', '--run', completed(d), '--step', '0', '--set', 'source=a.md'))),
    ('rule 11 incorrect: Step 0 without --prompt into a run stopped at step_3', expect_fail(11, 'has result stopped and stopped_at step_3:',
        lambda d: call(d, '--skill', 'plain', '--run', (lambda r: (call(d, '--skill', 'plain', '--run', r, '--step', '2'), r)[1])(new(d, 'plain')['run']),
                       '--step', '0'))),
    ('rule 11 incorrect: the refused save writes no step file and keeps the run record', case_step_0_refused),
    ('rule 12 correct: a save into a completed run with --last keeps it completed', case_last_keeps_completed),
    ('rule 12 warning: a save into a completed run without --prompt or --last still writes', case_warn_completed),
]

failed = 0
for name, fn in CASES:
    d = workspace()
    try:
        ok, detail = fn(d)
    except Exception as e:   # a case that breaks is a failed case
        ok, detail = False, repr(e)
    finally:
        shutil.rmtree(d)
    print(f'[{"PASS" if ok else "FAIL"}] {name}')
    if not ok:
        failed += 1
        for ln in str(detail).splitlines():
            print(f'    {ln}')
print(f'{len(CASES) - failed} of {len(CASES)} cases passed')
sys.exit(1 if failed else 0)
