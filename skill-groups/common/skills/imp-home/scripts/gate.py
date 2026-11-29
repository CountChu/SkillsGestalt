#!/usr/bin/env python3
"""The gate of the imp-home skill: Step 0 runs it before the run does any work, and the last step of
each command runs it again with --compare.

gate.md is the rule doc of this script: it gives each rule, its cause, its exceptions and its examples.
The script writes no file, and it does not need a Run Number:

  python gate.py --target artifacts/bios-home --command update
  python gate.py --target artifacts/bios-home --command gen --run-step 2
  python gate.py --compare checkpoints/imp-home/261128.3/step_0.yaml

--target and --command come from the prompt; --run-step N tells that the prompt has run step N.
--compare reads `seedFingerprint` from that step_0.yaml, and compares it with the seed now.
--workspace gives the root of the workspace; without it, the root is the nearest directory, from the
current directory up, whose config.yaml has skillGroups. --seed gives the directory of the skill,
which holds the seed: server/ and references/; without it, it is the directory above this script.

Each rule gives one line, [PASS], [WARN] or [FAIL], and the last line gives the verdict.
The [PASS] line of rule 3 gives the fingerprint of the seed, which Step 0 saves as seedFingerprint.
Exit status: 0 no FAIL; 2 a FAIL, and the run stops; 1 a bad argument.
"""
import argparse
import hashlib
import json
import re
import sys
from datetime import datetime
from pathlib import Path

COMMANDS = ('setup', 'gen', 'update', 'test', 'run')
LIFECYCLE = '.imp-home.json'
CODE = ('server.js', 'public/app.css')
DOCS = ('docs/Home-RSDC.md', 'docs/Home-RSDC-tw.md', 'docs/Wireframe.md', 'docs/Wireframe-tw.md')
SKIP = {'.git', '.venv', 'node_modules', 'checkpoints', 'temp', 'database', '__pycache__'}


def workspace_root(explicit):
    if explicit:
        return Path(explicit).resolve()
    here = Path.cwd().resolve()
    for folder in (here, *here.parents):
        try:
            text = (folder / 'config.yaml').read_text(encoding='utf-8')
        except OSError:
            continue
        if re.search(r'^skillGroups:', text, re.M):
            return folder
    return here


def seed_fingerprint(skill: Path) -> str:
    """The first 12 hex digits of the SHA-256 of the seed: each file of server/ and references/, by path."""
    h = hashlib.sha256()
    for part in ('server', 'references'):
        for f in sorted((skill / part).rglob('*')):
            if f.is_file() and '__pycache__' not in f.parts:
                h.update(f.relative_to(skill).as_posix().encode() + b'\0' + f.read_bytes() + b'\0')
    return h.hexdigest()[:12]


def read_json(path: Path):
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None


def stamp(text):
    for fmt in ('%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M', '%Y-%m-%dT%H:%M:%S'):
        try:
            return datetime.strptime(str(text)[:19], fmt)
        except ValueError:
            continue
    return None


def other_targets(root: Path, target: Path):
    """Each other directory under the root that holds a lifecycle record."""
    out = []
    stack = [root]
    while stack:
        d = stack.pop()
        try:
            entries = list(d.iterdir())
        except OSError:
            continue
        for e in entries:
            if e.is_dir() and e.name not in SKIP and not e.is_symlink():
                stack.append(e)
            elif e.name == LIFECYCLE and e.parent.resolve() != target:
                out.append(e.parent)
    return out


def step0_value(text: str, key: str):
    m = re.search(rf'^{key}:\s*[\'"]?(.*?)[\'"]?\s*$', text, re.M)
    return m.group(1) if m else None


def compare(step0: Path, skill: Path) -> int:
    try:
        text = step0.read_text(encoding='utf-8')
    except OSError as e:
        sys.exit(f'cannot read {step0}: {e}')
    before = step0_value(text, 'seedFingerprint')
    now = seed_fingerprint(skill)
    if before is None:
        print(f'[FAIL] rule 3: {step0} has no seedFingerprint - run Step 0 again')
        fails = 1
    elif before == now:
        print(f'[PASS] rule 3: the seed is as Step 0 recorded it ({now})')
        fails = 0
    else:
        print(f'[FAIL] rule 3: the seed changed during the run ({before} -> {now}) - '
              'no command after setup edits the seed: put it back, and tell the user')
        fails = 1
    print(f'verdict: {"FAIL" if fails else "PASS"} - 1 rule(s), {fails} failure(s)')
    return 2 if fails else 0


def main() -> int:
    ap = argparse.ArgumentParser(description='The gate of the imp-home skill.')
    ap.add_argument('--target', help='the target of the prompt')
    ap.add_argument('--command', choices=COMMANDS, help='the command of the prompt')
    ap.add_argument('--run-step', type=int, help='N, when the prompt has run step N')
    ap.add_argument('--compare', type=Path, help='the step_0.yaml whose seedFingerprint is compared')
    ap.add_argument('--workspace', help='the root of the workspace')
    ap.add_argument('--seed', type=Path, help='the directory of the skill, which holds the seed')
    a = ap.parse_args()
    skill = (a.seed or Path(__file__).resolve().parent.parent).resolve()
    if a.compare:
        return compare(a.compare, skill)
    if not a.target or not a.command:
        ap.error('give --target and --command, or --compare')
    root = workspace_root(a.workspace)
    target = Path(a.target)
    target = (target if target.is_absolute() else root / target).resolve()
    record = read_json(target / LIFECYCLE) if (target / LIFECYCLE).is_file() else None
    history = [h.get('command') for h in (record or {}).get('history') or [] if isinstance(h, dict)]
    phase = (record or {}).get('phase')
    fails = warns = 0

    def fail(rule, msg):
        nonlocal fails
        print(f'[FAIL] rule {rule}: {msg}')
        fails += 1

    def warn(rule, msg):
        nonlocal warns
        print(f'[WARN] rule {rule}: {msg}')
        warns += 1

    # Rule 1: the lifecycle runs one way.
    has_code = all((target / c).is_file() for c in CODE)
    has_docs = all((target / d).is_file() for d in DOCS)
    c = a.command
    if c == 'setup' and record is not None:
        nxt = 'update' if 'update' in history else 'gen or update' if 'gen' in history else 'gen'
        fail(1, f'{a.target} - setup runs once per target, and this target is in the phase {phase}: run {nxt}')
    elif c != 'setup' and record is None:
        fail(1, f'{a.target} - the target has no lifecycle record: run setup first')
    elif c == 'gen' and 'update' in history:
        fail(1, f'{a.target} - gen is refused after the first update: the target is past the point of no return, run update')
    elif c == 'update' and not (has_code and has_docs):
        fail(1, f'{a.target} - update needs the target code and the target documents: run gen first')
    elif c in ('test', 'run') and not has_code:
        fail(1, f'{a.target} - {c} needs the target code: run gen first')
    else:
        print(f'[PASS] rule 1: {a.target} - {c} is allowed in the phase {phase or "none"}')

    # Rule 2: update re-reads documents older than the last gen.
    if c == 'update' and record is not None and has_docs:
        gens = [stamp(h.get('at')) for h in record.get('history') or [] if isinstance(h, dict) and h.get('command') == 'gen']
        gens = [g for g in gens if g]
        newest_doc = max(datetime.fromtimestamp((target / d).stat().st_mtime) for d in DOCS)
        if gens and max(gens) > newest_doc:
            warn(2, f'{a.target} - a gen ran after the last change to the target documents: '
                    're-read them before you change anything')
        else:
            print(f'[PASS] rule 2: {a.target} - the target documents are not older than the last gen')
    else:
        print('[PASS] rule 2: the command is not an update of generated documents')

    # Rule 3: the seed does not change; this line gives its fingerprint for step_0.yaml.
    print(f'[PASS] rule 3: the seed is {seed_fingerprint(skill)}')

    # Rule 4: two targets of one seed entry share its port.
    hub = (record or {}).get('hub')
    port = (read_json(target / 'app.config.json') or {}).get('port')
    clash = []
    for other in other_targets(root, target):
        orec = read_json(other / LIFECYCLE) or {}
        oport = (read_json(other / 'app.config.json') or {}).get('port')
        if (hub and orec.get('hub') == hub) or (port and oport == port):
            clash.append(f'{other.relative_to(root).as_posix()} (hub {orec.get("hub")}, port {oport})')
    if clash:
        warn(4, f'{a.target} (hub {hub}, port {port}) - other targets have the same seed entry or port: '
                f'{"; ".join(clash)}: two hubs cannot both bind one port, so tell the user')
    else:
        print(f'[PASS] rule 4: {a.target} - no other target has its seed entry or its port')

    # Rule 5: run step N continues the last run, with the same target and command.
    if a.run_step is not None and a.run_step != 0:
        runs = sorted((root / 'checkpoints' / 'imp-home').glob('*/step_0.yaml'),
                      key=lambda p: [int(x) for x in p.parent.name.split('.') if x.isdigit()])
        if not runs:
            fail(5, f'run step {a.run_step} - imp-home has no earlier run to continue: run the whole command')
        else:
            text = runs[-1].read_text(encoding='utf-8')
            lt, lc = step0_value(text, 'target'), step0_value(text, 'command')
            same_target = lt is not None and Path(lt).as_posix().rstrip('/') in (a.target.rstrip('/'), target.as_posix())
            if not same_target or lc != c:
                fail(5, f'run step {a.run_step} - the last run, {runs[-1].parent.name}, has the target {lt} '
                        f'and the command {lc}: give the same target and command, or run step 0')
            else:
                print(f'[PASS] rule 5: run step {a.run_step} continues run {runs[-1].parent.name}')
    else:
        print('[PASS] rule 5: the prompt has no run step N')

    verdict = 'FAIL' if fails else 'WARN' if warns else 'PASS'
    print(f'verdict: {verdict} - 5 rule(s), {fails} failure(s), {warns} warning(s)')
    return 2 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
