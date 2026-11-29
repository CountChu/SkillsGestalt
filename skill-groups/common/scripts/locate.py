#!/usr/bin/env python3
"""Find the SKILL.md of a skill, or the file of a chore, by its name (locate.md).

    python locate.py <name> [--root DIR] [--json]

The script reads the config.yaml of the workspace, the nearest directory, from the current directory
up, whose config.yaml has skillGroups, or the one that --root gives. It looks for the name in this
sequence, and the rules of locate.md tell why:

  rule 3  a skill: the first skill group of skillGroups that has skills/<name>/SKILL.md
  rule 4  a chore of this workspace: chores/<name>.md
  rule 5  a chore of an agency of agencies: chores/<name>.md of exactly one agency, with no
          **Private** line, and a row of text for it in the chore summary of this workspace
  rule 6  a name that is a skill and a chore is the skill; the chore goes on an "also" line

It prints one line, "skill <group> <path>" or "chore <agency> <path>", where <agency> is "this" for a
chore of this workspace, and then one "also ..." line for each other match. A path inside the
workspace is relative to its root. With --json it prints one JSON object instead.

Exit codes: 0 found; 1 not found; 2 a usage or configuration problem. The script writes no file.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r'^[a-z0-9][a-z0-9-]*$')
PRIVATE_RE = re.compile(r'^\*\*Private\*\*：', re.M)


class Stop(Exception):
    def __init__(self, rule, text, code=2):
        super().__init__(f'[FAIL] rule {rule}: {text}')
        self.code = code


def read_config(root: Path) -> dict:
    try:
        import yaml
    except ImportError:
        raise Stop(2, f'{sys.executable} has no PyYAML: run the script with the python of the .venv at the root')
    try:
        return yaml.safe_load((root / 'config.yaml').read_text(encoding='utf-8')) or {}
    except (OSError, yaml.YAMLError) as e:
        raise Stop(2, f'{root / "config.yaml"} cannot be read: {e}')


def find_root(start: Path) -> Path:
    for d in [start, *start.parents]:
        cfg = d / 'config.yaml'
        if cfg.is_file() and re.search(r'^skillGroups:', cfg.read_text(encoding='utf-8', errors='replace'), re.M):
            return d
    raise Stop(2, f'no config.yaml with skillGroups in {start} or in a directory above it: run the script in a workspace, '
                  'or give --root')


def at(root: Path, value) -> Path:
    p = Path(os.path.expanduser(str(value).replace('\\', '/')))
    return p if p.is_absolute() else root / p


def shown(root: Path, p: Path) -> str:
    p = p.resolve()
    return p.relative_to(root.resolve()).as_posix() if p.is_relative_to(root.resolve()) else p.as_posix()


def summary_rows(path: Path) -> set:
    """The names of the rows of text of the chore summary: the chores of other agencies that it has."""
    rows = set()
    if path.is_file():
        for line in path.read_text(encoding='utf-8-sig').split('\n'):
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            if line.lstrip().startswith('|') and len(cells) == 6 and NAME_RE.match(cells[0]):
                rows.add(cells[0])
    return rows


def locate(root: Path, name: str) -> dict:
    if not NAME_RE.match(name):
        raise Stop(1, f'"{name}" is not a name: give the name of a skill or a chore, with lowercase letters, digits and '
                      'hyphens, not a path')
    cfg = read_config(root)
    groups = cfg.get('skillGroups') or {}
    if not isinstance(groups, dict) or not groups:
        raise Stop(2, f'{root / "config.yaml"} has no skillGroups: set them in config.shared.yaml, then run gen_config.py')
    found = []
    for group, rel in groups.items():  # rule 3
        if rel and (at(root, rel) / 'skills' / name / 'SKILL.md').is_file():
            found.append({'kind': 'skill', 'group': group, 'path': shown(root, at(root, rel) / 'skills' / name / 'SKILL.md')})
    own = root / 'chores' / f'{name}.md'  # rule 4
    if own.is_file():
        found.append({'kind': 'chore', 'agency': 'this', 'path': shown(root, own)})
    else:  # rule 5
        rows = summary_rows(at(root, cfg.get('choreSummary') or 'dashboard/chore-summary.md'))
        for agency, rel in (cfg.get('agencies') or {}).items():
            p = at(root, rel) / 'chores' / f'{name}.md'
            if p.is_file() and name in rows and not PRIVATE_RE.search(p.read_text(encoding='utf-8-sig')):
                found.append({'kind': 'chore', 'agency': agency, 'path': shown(root, p)})
    if not found:  # rule 7
        raise Stop(7, f'{name} is not a skill of a skill group of skillGroups, and not a chore of this workspace or of an '
                      'agency that this workspace does: tell the user, and stop', 1)
    first = min(found, key=lambda f: f['kind'] != 'skill')  # rule 6: a skill before a chore
    return {'name': name, **first, 'also': [f for f in found if f is not first]}


def main() -> int:
    ap = argparse.ArgumentParser(description='Find the SKILL.md of a skill, or the file of a chore, by its name.')
    ap.add_argument('name')
    ap.add_argument('--root', type=Path, help='the root of the workspace (default: found from the current directory)')
    ap.add_argument('--json', action='store_true', help='print one JSON object')
    a = ap.parse_args()
    try:
        root = a.root.resolve() if a.root else find_root(Path.cwd().resolve())
        if a.root and not (root / 'config.yaml').is_file():
            raise Stop(2, f'--root {a.root}: it has no config.yaml')
        r = locate(root, a.name)
    except Stop as e:
        print(e, file=sys.stderr)
        return e.code
    if a.json:
        print(json.dumps(r, ensure_ascii=False))
    else:
        where = lambda f: f"{f['kind']} {f.get('group') or f.get('agency')} {f['path']}"
        print(where(r))
        for f in r['also']:
            print('also ' + where(f))
    return 0


if __name__ == '__main__':
    sys.exit(main())
