#!/usr/bin/env python3
"""Append one entry to the lifecycle record of one imp-app app dir, `.imp-app.json`.

lifecycle.md, the rule doc of this script, gives each rule that it examines before it writes.
The entry carries the command, the time, the Run Number and a note, and, for a deploy, the target.
The script sets the phase to the command, except for a deploy, which keeps the phase, and for
adopted, which sets the phase that --phase gives. It changes no other key of the record: the code
hashes stay as code_hashes.py wrote them. The gate reads the record; this script does not examine
the order of the commands, because the gate examined it in Step 0.

  --app-dir   the app dir; a relative path is resolved against the workspace root, found as the
              session resolver finds it.
  --command   adopted, vibe, reverse, update, deploy or doc. test and start write no entry.
  --run       the Run Number of the run, {yymmdd}.{N}.
  --note      what the command did, in one sentence.
  --target    with deploy: the name of the target that the app went to.
  --phase     with adopted: vibe or reverse, the phase that rule 1 of gate.md gives.

Usage:
  python lifecycle.py --app-dir <app dir> --command <command> --run <yymmdd.N> --note "<note>"
                      [--target <name>] [--phase vibe|reverse] [--workspace <root>]

Prints the entry and the phase as JSON. Exit status: 0 written; 2 a rule of lifecycle.md fails,
and the message names the rule.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from resolve_session import WORKSPACE_HELP, workspace_root  # noqa: E402  the root the session resolver prints its paths relative to

RECORD = '.imp-app.json'
COMMANDS = ('adopted', 'vibe', 'reverse', 'update', 'deploy', 'doc')
NO_ENTRY = ('test', 'start')
RUN_RE = re.compile(r'^\d{6}\.\d+$')


class RuleError(Exception):
    def __init__(self, rule: int, message: str):
        super().__init__(f'rule {rule}: {message}')


def resolve(path: str, workspace: str | None) -> Path:
    p = Path(path).expanduser()
    return p.resolve() if p.is_absolute() else (workspace_root(workspace) / p).resolve()


def check_args(command: str, run: str, note: str, target: str | None, phase: str | None) -> None:
    if command in NO_ENTRY:
        raise RuleError(1, f'{command} - test and start change no code file and no app document, so they write no entry')
    if command not in COMMANDS:
        raise RuleError(1, f'{command} - not a command of the lifecycle record: give {", ".join(COMMANDS)}')
    if not RUN_RE.match(run or ''):
        raise RuleError(3, f'--run {run} - a Run Number is {{yymmdd}}.{{N}}')
    if not (note or '').strip():
        raise RuleError(3, 'the entry needs --note, what the command did in one sentence')
    if (command == 'deploy') != bool(target):
        raise RuleError(4, 'a deploy names its --target, and only a deploy has one')
    if (command == 'adopted') != bool(phase):
        raise RuleError(4, 'adopted names its --phase, vibe or reverse, and only adopted has one')
    if phase and phase not in ('vibe', 'reverse'):
        raise RuleError(4, f'--phase {phase} - an adopted app dir is in the phase vibe or reverse')


def read_record(path: Path, command: str) -> dict:
    if not path.is_file():
        if command in ('adopted', 'vibe'):
            return {'history': []}
        raise RuleError(2, f'{path} - no lifecycle record: only a first vibe, or adopted in Step 0, starts it')
    if command == 'adopted':
        raise RuleError(2, f'{path} - the app dir has a lifecycle record, so it is not adopted')
    try:
        doc = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError) as e:
        raise RuleError(2, f'{path} - cannot read the lifecycle record: {e}')
    if not isinstance(doc, dict) or not isinstance(doc.get('history', []), list):
        raise RuleError(2, f'{path} - the lifecycle record is not a JSON object with a list history')
    return doc


def append(app_dir: Path, command: str, run: str, note: str, target: str | None = None,
           phase: str | None = None) -> dict:
    """Add the entry to the record, set the phase, and keep every other key."""
    check_args(command, run, note, target, phase)
    if not app_dir.is_dir():
        raise RuleError(2, f'{app_dir} - the app dir is not there')
    path = app_dir / RECORD
    doc = read_record(path, command)
    entry = {'command': command, 'at': datetime.now().astimezone().strftime('%Y-%m-%dT%H:%M:%S%z'),
             'run': run, 'note': note.strip()}
    if target:
        entry['target'] = target
    if command == 'adopted':
        doc['phase'] = phase
    elif command != 'deploy':
        doc['phase'] = command
    doc['history'] = [*doc.get('history', []), entry]
    ordered = {'phase': doc.pop('phase', None), 'history': doc.pop('history'), **doc}
    with open(path, 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(ordered, fh, indent=2, ensure_ascii=False)
        fh.write('\n')
    return {'entry': entry, 'phase': ordered['phase'], 'entries': len(ordered['history'])}


def main() -> None:
    ap = argparse.ArgumentParser(description='Append one entry to the lifecycle record of an imp-app app dir.')
    ap.add_argument('--app-dir', required=True)
    ap.add_argument('--command', required=True)
    ap.add_argument('--run', required=True)
    ap.add_argument('--note', required=True)
    ap.add_argument('--target')
    ap.add_argument('--phase')
    ap.add_argument('--workspace', help=WORKSPACE_HELP)
    a = ap.parse_args()
    try:
        out = append(resolve(a.app_dir, a.workspace), a.command, a.run, a.note, a.target, a.phase)
    except RuleError as e:
        print(f'[FAIL] {e}', file=sys.stderr)
        sys.exit(2)
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
