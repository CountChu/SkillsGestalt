#!/usr/bin/env python3
"""List the skills of a skill group that check-skill must check again, and record what it checked.

The Skills Dashboard gives, for each skill that check-skill checked, the Checked date and the Needs check
mark. Neither tells that a skill, or a file that every check reads, changed after the check: the Needs
check mark comes only from Step 6 of check-skill, and a git date does not help, because each release of
publish-gestalt starts the work branch again from a snapshot, and every file then has the date of that
snapshot. Thus this script keeps a content fingerprint of each skill when check-skill checks it, and
compares it with the files as they are now.

  list    --group-dir DIR --dashboard FILE --fingerprints FILE [--group NAME] [--batch N]
      Print each skill of DIR/skills that has a SKILL.md and is stale, in this order of priority:
        1. not in the dashboard   - the dashboard has no row for it in the section "## NAME";
        2. needs check            - its row has the Needs check mark;
        3. no fingerprint         - FILE has no fingerprint for it;
        4. skill changed          - a file of its directory changed after the fingerprint;
        5. shared files changed   - a shared file changed after the fingerprint: SHARED below.
      In each class, the oldest Checked date first - a skill with no row first of all - then the name.
      The last line gives the batch: the first N skills of the list (default 3).
  record  --group-dir DIR --fingerprints FILE --skill NAME [--skill NAME ...] [--group NAME]
      Write the fingerprint of each skill named, with the date of today, into FILE under NAME.
      Run it after check-skill checked the skill with every check, not with only some criteria.

A fingerprint is two SHA-256 hashes: one of the files of the skill directory, one of the SHARED files.
Each hash reads the files that git tracks - all the files, when DIR is not in a git repository - in the
order of their paths, and reads each with CRLF changed to LF, so that a clone on Windows gives the same hash.
NAME defaults to common. FILE is JSON: {NAME: {skill: {"skill": hash, "shared": hash, "recorded": date}}}.
Exit status: 0 done; 2 a file that cannot be read, or a skill that does not exist.
Standard library only.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

SHARED = (
    'templates/SKILL-tmp.md',
    'templates/README-tmp.md',
    'rules/skill-writing.md',
    'skills/check-skill/references/checking-criteria.md',
)
REASONS = ('not in the dashboard', 'needs check', 'no fingerprint', 'skill changed', 'shared files changed')
MARK = '✓'


class Stop(Exception):
    pass


def tracked(paths: list[Path]) -> list[Path]:
    """The files under the paths that git tracks; every file when they are not in a git repository."""
    first = paths[0] if paths[0].is_dir() else paths[0].parent
    try:
        root = subprocess.run(['git', '-C', str(first), 'rev-parse', '--show-toplevel'],
                              capture_output=True, text=True, check=True).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        root = ''
    files: list[Path] = []
    for p in paths:
        if root:
            out = subprocess.run(['git', '-C', root, 'ls-files', '-z', '--', str(p.resolve())],
                                 capture_output=True, check=True).stdout.decode('utf-8')
            files += [Path(root) / f for f in out.split('\0') if f]
        elif p.is_dir():
            files += [f for f in p.rglob('*') if f.is_file()]
        elif p.is_file():
            files.append(p)
    return sorted(set(f for f in files if f.is_file()))


def digest(files: list[Path], base: Path) -> str:
    h = hashlib.sha256()
    for f in files:
        try:
            data = f.read_bytes().replace(b'\r\n', b'\n')
        except OSError as e:
            raise Stop(f'{f}: cannot be read: {e}')
        h.update(f.resolve().relative_to(base.resolve()).as_posix().encode('utf-8') + b'\0')
        h.update(hashlib.sha256(data).hexdigest().encode('ascii') + b'\n')
    return h.hexdigest()


def fingerprint(group_dir: Path, skill: str) -> dict:
    sdir = group_dir / 'skills' / skill
    if not (sdir / 'SKILL.md').is_file():
        raise Stop(f'{sdir}: no SKILL.md, thus not a skill')
    shared = [group_dir / s for s in SHARED if (group_dir / s).is_file()]
    return {'skill': digest(tracked([sdir]), group_dir),
            'shared': digest(tracked(shared), group_dir) if shared else ''}


def skills_of(group_dir: Path) -> list[str]:
    return sorted(d.name for d in (group_dir / 'skills').iterdir() if (d / 'SKILL.md').is_file())


def dashboard_rows(path: Path, group: str) -> dict:
    """{skill: (checked, needs_check)} from the section "## <group>" of the Skills Dashboard."""
    try:
        text = path.read_text(encoding='utf-8')
    except OSError as e:
        raise Stop(f'{path}: cannot be read: {e}')
    rows, inside = {}, False
    for line in text.splitlines():
        if line.startswith('## '):
            inside = line[3:].strip() == group
            continue
        if inside and line.startswith('| ['):
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            name = re.match(r'\[([^\]]+)\]', cells[0]).group(1)
            rows[name] = (cells[1], cells[-1] == MARK)
    return rows


def load(path: Path) -> dict:
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError) as e:
        raise Stop(f'{path}: cannot be read: {e}')


def do_list(a) -> None:
    rows = dashboard_rows(a.dashboard, a.group)
    prints = load(a.fingerprints).get(a.group, {})
    stale = []
    for skill in skills_of(a.group_dir):
        checked, needs = rows.get(skill, ('', False))
        old = prints.get(skill)
        if skill not in rows:
            cls = 0
        elif needs:
            cls = 1
        elif not old:
            cls = 2
        else:
            now = fingerprint(a.group_dir, skill)
            if now['skill'] != old.get('skill'):
                cls = 3
            elif now['shared'] != old.get('shared'):
                cls = 4
            else:
                continue
        stale.append((cls, checked, skill))
    stale.sort()
    total = len(skills_of(a.group_dir))
    print(f'stale: {len(stale)} of {total} skills of {a.group}')
    for i, (cls, checked, skill) in enumerate(stale, 1):
        print(f'  {i}. {skill}  checked {checked or "never"}  - {REASONS[cls]}')
    print('batch: ' + (', '.join(s for _, _, s in stale[:a.batch]) or 'none'))


def do_record(a) -> None:
    data = load(a.fingerprints)
    group = data.setdefault(a.group, {})
    today = datetime.date.today().isoformat()
    for skill in a.skill:
        group[skill] = {**fingerprint(a.group_dir, skill), 'recorded': today}
        print(f'recorded: {skill} ({a.group}), {today}')
    data[a.group] = dict(sorted(group.items()))
    a.fingerprints.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description='List the stale skills of a skill group, and record their fingerprints.')
    sub = ap.add_subparsers(dest='cmd', required=True)
    for name in ('list', 'record'):
        p = sub.add_parser(name)
        p.add_argument('--group-dir', type=Path, required=True)
        p.add_argument('--fingerprints', type=Path, required=True)
        p.add_argument('--group', default='common')
    sub.choices['list'].add_argument('--dashboard', type=Path, required=True)
    sub.choices['list'].add_argument('--batch', type=int, default=3)
    sub.choices['record'].add_argument('--skill', action='append', required=True)
    a = ap.parse_args(argv)
    try:
        do_list(a) if a.cmd == 'list' else do_record(a)
    except Stop as e:
        print(f'stale_skills.py: {e}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
