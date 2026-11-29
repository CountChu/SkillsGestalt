#!/usr/bin/env python3
"""The gate of the imp-app skill: Step 0 runs it before the run does any work.

gate.md is the rule doc of this script: it gives each rule, its cause, its exceptions and its examples.
The script writes no file, and it does not need a Run Number:

  python gate.py --app-dir artifacts/InvCov --command update
  python gate.py --app-dir artifacts/InvCov --command doc --requirements
  python gate.py --app-dir artifacts/InvCov --command deploy --target lab-pc

--app-dir and --command come from the prompt; --requirements tells that the prompt has requirement
lines; --target, once for each name, or `all`, is the target of a deploy. --platform replaces
sys.platform, for test_gate.py. --workspace gives the root of the workspace; without it, the root is
the nearest directory, from the current directory up, whose config.yaml has skillGroups.
--skill-config gives the skill config; without it, it is assets/config.yaml of this skill.

Rule 2 runs code_hashes.py --compare beside this script, and gives its result.
Each rule gives one line, [PASS], [WARN] or [FAIL], and the last line gives the verdict.
Exit status: 0 no FAIL; 2 a FAIL, and the run stops.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
COMMANDS = ('vibe', 'reverse', 'update', 'doc', 'test', 'start', 'deploy')
ROOT_FILES = ('server.js', 'app.js', 'app.config.json', 'start.cmd', 'README.txt')
CODE_DIRS = ('public', 'scripts', 'tests')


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


def has_code(app: Path) -> bool:
    return any((app / f).is_file() for f in ROOT_FILES) or any(
        f.is_file() for d in CODE_DIRS for f in (app / d).rglob('*') if '__pycache__' not in f.parts)


def has_docs(app: Path) -> bool:
    return any((app / 'docs').glob('*-RSDC.md'))


def target_names(config: Path):
    """The names of the targets list of the skill config: each `- name: <name>` under `targets:`."""
    try:
        text = config.read_text(encoding='utf-8')
    except OSError:
        return []
    m = re.search(r'^targets:\s*\n((?:(?:[ \t].*|#.*|)\n?)*)', text, re.M)
    return re.findall(r'^\s*-\s*name:\s*[\'"]?([^\'"#\s]+)', m.group(1), re.M) if m else []


def main() -> int:
    ap = argparse.ArgumentParser(description='The gate of the imp-app skill.')
    ap.add_argument('--app-dir', required=True, help='the app dir of the prompt')
    ap.add_argument('--command', required=True, choices=COMMANDS)
    ap.add_argument('--requirements', action='store_true', help='the prompt has requirement lines')
    ap.add_argument('--target', action='append', default=[], help='a target name of a deploy, or all')
    ap.add_argument('--platform', default=sys.platform)
    ap.add_argument('--workspace')
    ap.add_argument('--skill-config', type=Path)
    a = ap.parse_args()
    root = workspace_root(a.workspace)
    app = Path(a.app_dir)
    app = (app if app.is_absolute() else root / app).resolve()
    c = a.command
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
    rec_path = app / '.imp-app.json'
    try:
        record = json.loads(rec_path.read_text(encoding='utf-8')) if rec_path.is_file() else None
    except ValueError:
        record = None
    code, docs = app.is_dir() and has_code(app), app.is_dir() and has_docs(app)
    history = [h.get('command') for h in (record or {}).get('history') or [] if isinstance(h, dict)]
    if record is not None:
        phase = record.get('phase')
    elif code:
        phase = 'reverse' if docs else 'vibe'
        print(f'[WARN] rule 1: {a.app_dir} - the app dir holds code but no lifecycle record: it is adopted, '
              f'in the phase {phase}; Step 0 writes the record')
        warns += 1
    else:
        phase = None
    if not code and c != 'vibe':
        fail(1, f'{a.app_dir} - there is no app yet: only vibe can run on an app dir with no code')
    elif c == 'vibe' and phase not in (None, 'vibe'):
        fail(1, f'{a.app_dir} - vibe is refused in the phase {phase}: the app is documented now, run update')
    elif c == 'reverse' and ('update' in history or 'doc' in history):
        fail(1, f'{a.app_dir} - reverse is refused after an update or a doc: the documents carry decisions '
                'that the source cannot show, run doc')
    elif c in ('update', 'doc') and not docs:
        fail(1, f'{a.app_dir} - {c} needs the app documents: run reverse first')
    elif c == 'doc' and not (record or {}).get('codeHashes') and not a.requirements:
        fail(1, f'{a.app_dir} - doc has no code hashes and no requirements: the first update records the hashes')
    else:
        print(f'[PASS] rule 1: {a.app_dir} - {c} is allowed in the phase {phase or "none"}')

    # Rule 2: every command says when the documents lag the code.
    if (record or {}).get('codeHashes'):
        r = subprocess.run([sys.executable, str(HERE / 'code_hashes.py'), '--app-dir', str(app), '--compare',
                            '--workspace', str(root)], capture_output=True, text=True)
        try:
            res = json.loads(r.stdout)
        except ValueError:
            res = None
        if res is None:
            fail(2, f'{a.app_dir} - code_hashes.py --compare failed: {(r.stderr or r.stdout).strip()[:200]}')
        elif res.get('documentsLag'):
            moved = ', '.join(f'{k} {", ".join(res.get(k) or [])}' for k in ('changed', 'added', 'removed') if res.get(k))
            warn(2, f'{a.app_dir} - the code moved since the documents last caught up with it: {moved}: doc writes it into the documents')
        else:
            print(f'[PASS] rule 2: {a.app_dir} - the documents are up to date with the code')
    else:
        print(f'[PASS] rule 2: {a.app_dir} - the lifecycle record has no code hashes')

    # Rule 3: a deploy names its targets, and only names of the targets list.
    if c == 'deploy':
        names = target_names(a.skill_config or HERE.parent / 'assets' / 'config.yaml')
        if not a.target:
            fail(3, f'deploy names no target - give the name of a target, or all: {", ".join(names) or "the targets list is empty"}')
        else:
            bad = [t for t in a.target if t != 'all' and t not in names]
            if bad:
                fail(3, f'{", ".join(bad)} - the targets list has no such name: give one of {", ".join(names) or "none"}')
            else:
                print(f'[PASS] rule 3: deploy to {", ".join(a.target)}')
    else:
        print(f'[PASS] rule 3: {c} has no target')

    # Rule 4: reverse and doc run on macOS and Linux only.
    if c in ('reverse', 'doc') and not a.platform.startswith(('darwin', 'linux')):
        fail(4, f'the platform is {a.platform} - {c} has the c4 skill draw the C4 model, '
                'which runs on macOS and Linux only: run it on a Mac or on Linux')
    else:
        print(f'[PASS] rule 4: {c} can run on {a.platform}')

    verdict = 'FAIL' if fails else 'WARN' if warns else 'PASS'
    print(f'verdict: {verdict} - 4 rule(s), {fails} failure(s), {warns} warning(s)')
    return 2 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
