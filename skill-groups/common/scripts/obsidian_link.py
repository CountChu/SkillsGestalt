#!/usr/bin/env python3
"""Print the obsidian:// link that opens a file in Obsidian.

  python obsidian_link.py <path> [--md] [--text TEXT]

The vault of the file is the nearest directory above it that contains a .obsidian directory: for a file of
a workspace, the root of the workspace. The link is

  obsidian://open?vault=<name of that directory>&file=<path of the file from that directory>

with each character other than a letter, a digit, - _ . ~ and / of the path written as %XX, so a space is
%20. The file does not have to be there yet: a step can link an MD report before it writes it.

A relative path is read from the root of the workspace: the nearest directory, from the current directory
up, that has a config.yaml with skillGroups; with no such directory, from the current directory. \\ and /
are both separators where the separator is /.

--md prints a Markdown link, [<file name>](<link>), and --text gives other text for it.

The script reads Obsidian's vault list (obsidian.json), as check_tasks.py does. It still prints the link,
but it writes a warning to stderr when the vault is not in the list (open the vault in Obsidian one time,
and the link opens), when two vaults in the list have the name, or when it cannot read the list.

Exit status: 0 when it prints the link, 1 when no directory above the file contains .obsidian, 2 for an
error in the command.
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_tasks import obsidian_config, obsidian_vaults  # noqa: E402


def workspace_root() -> Path | None:
    """The nearest directory, from the current directory up, whose config.yaml has skillGroups, or None."""
    here = Path.cwd().resolve()
    for folder in (here, *here.parents):
        try:
            text = (folder / 'config.yaml').read_text(encoding='utf-8')
        except OSError:
            continue
        if re.search(r'^skillGroups:', text, re.M):
            return folder
    return None


def resolve(path: str) -> Path:
    """The absolute path of path: a relative one from the workspace root, or from the current directory."""
    if os.sep == '/':
        path = path.replace('\\', '/')
    p = Path(path).expanduser()
    if not p.is_absolute():
        p = (workspace_root() or Path.cwd()) / p
    return Path(os.path.normpath(p))


def vault_of(path: Path) -> Path | None:
    """The nearest directory above path that contains a .obsidian directory, or None."""
    for folder in path.parents:
        if (folder / '.obsidian').is_dir():
            return folder
    return None


def link(vault: Path, path: Path) -> str:
    file = path.relative_to(vault).as_posix()
    return f'obsidian://open?vault={quote(vault.name, safe="")}&file={quote(file, safe="/")}'


def warnings(vault: Path) -> list[str]:
    known = obsidian_vaults(obsidian_config())
    if isinstance(known, str):
        return [known]
    folders = {f.resolve() for f in known.get(vault.name, [])}
    if vault.resolve() not in folders:
        return [f'the vault "{vault.name}" ({vault}) is not in Obsidian\'s vault list: '
                'open it in Obsidian one time, and the link opens']
    if len(folders) > 1:
        return [f'Obsidian\'s vault list has {len(folders)} vaults with the name "{vault.name}": '
                + ', '.join(sorted(map(str, folders))) + '; the link can open a different one']
    return []


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('path', help='the file; a relative path is read from the root of the workspace')
    ap.add_argument('--md', action='store_true', help='print a Markdown link, [<file name>](<link>)')
    ap.add_argument('--text', help='with --md, the text of the Markdown link (default: the file name)')
    args = ap.parse_args()
    if args.text is not None and not args.md:
        ap.error('--text needs --md')
    path = resolve(args.path)
    vault = vault_of(path)
    if vault is None:
        print(f'error: no directory above {path} contains a .obsidian directory', file=sys.stderr)
        return 1
    for w in warnings(vault):
        print(f'warning: {w}', file=sys.stderr)
    uri = link(vault, path)
    print(f'[{args.text if args.text is not None else path.name}]({uri})' if args.md else uri)
    return 0


if __name__ == '__main__':
    sys.exit(main())
