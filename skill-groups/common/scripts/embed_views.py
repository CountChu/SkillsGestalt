#!/usr/bin/env python3
"""Put each view of a C4 model into a document, as its view file holds it.

The document gives each view as one line {VIEW:<key>} inside its mermaid block. The script replaces
that line with the content of views/structurizr-<key>.mmd, unchanged, and writes the document again
in place, as UTF-8 without a byte-order mark. Thus no person and no agent copies a long view by hand.

    python embed_views.py --doc FILE --views DIR [--workspace DIR]

--doc        the document, for example an RSDC that gen-rsdc-skill or gen-rsdc-app writes
--views      the view files: the views directory that "structurizr export -format mermaid" writes
--workspace  the workspace root that a relative path is read from

A relative path is read from the workspace root, as check_rsdc.py reads it: the directory --workspace
names, or else the nearest directory, from the current directory up, whose config.yaml has
skillGroups; with no such directory, from the current directory.

Each placeholder must be the only text on its line, inside a ```mermaid block. The script writes
nothing when a placeholder has no view file, or is not inside a mermaid block: it names each one.
It prints one line for each view that it put in, and the count.

Exit codes: 0 done; 1 a placeholder has no view file or is outside a mermaid block, and nothing is
written; 2 a usage problem, --workspace has no config.yaml with skillGroups, or the document or the
views directory is not there.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

PLACEHOLDER = re.compile(r'^\s*\{VIEW:([A-Za-z0-9_.-]+)\}\s*$')
FENCE = re.compile(r'^\s*(`{3,}|~{3,})(.*)$')


def embed(text: str, views: Path) -> tuple[str, list[str], list[str]]:
    """The text with each placeholder replaced, the keys put in, and the problems."""
    out, done, problems = [], [], []
    fence, lang = None, ''
    for no, line in enumerate(text.split('\n'), 1):
        f = FENCE.match(line)
        if f and (fence is None or f.group(1)[0] == fence[0] and len(f.group(1)) >= len(fence)):
            if fence is None:
                fence, lang = f.group(1), f.group(2).strip().lower()
            elif not f.group(2).strip():
                fence, lang = None, ''
            out.append(line)
            continue
        m = PLACEHOLDER.match(line)
        if not m:
            out.append(line)
            continue
        key = m.group(1)
        view = views / f'structurizr-{key}.mmd'
        if fence is None or lang != 'mermaid':
            problems.append(f'L{no} {{VIEW:{key}}} is not inside a mermaid block')
        elif not view.is_file():
            problems.append(f'L{no} {{VIEW:{key}}} has no view file {view}')
        else:
            out.append(view.read_text(encoding='utf-8-sig').replace('\r\n', '\n').rstrip('\n'))
            done.append(key)
            continue
        out.append(line)
    return '\n'.join(out), done, problems


def has_skill_groups(directory: Path) -> bool:
    try:
        text = (directory / 'config.yaml').read_text(encoding='utf-8')
    except OSError:
        return False
    return re.search(r'^skillGroups:', text, re.M) is not None


def workspace_root(explicit: str | None) -> Path | None:
    """The directory --workspace names, or else the nearest one, from here up, whose config.yaml has skillGroups."""
    if explicit:
        root = Path(explicit).resolve()
        if not has_skill_groups(root):
            print(f'[FAIL] --workspace {explicit}: no config.yaml with skillGroups there', file=sys.stderr)
            sys.exit(2)
        return root
    here = Path.cwd().resolve()
    return next((d for d in (here, *here.parents) if has_skill_groups(d)), None)


def from_root(path: Path, root: Path | None) -> Path:
    """A relative path read from the workspace root; an absolute one, or one with no root, as given."""
    return path if root is None or path.is_absolute() else root / path


def main() -> int:
    ap = argparse.ArgumentParser(description='Put each view of a C4 model into a document, as its view file holds it.')
    ap.add_argument('--doc', required=True, type=Path, help='the document, with a line {VIEW:<key>} in each mermaid block')
    ap.add_argument('--views', required=True, type=Path, help='the views directory of the C4 model')
    ap.add_argument('--workspace', help='the workspace root that a relative path is read from (default: the '
                    'nearest directory, from here up, whose config.yaml has skillGroups)')
    a = ap.parse_args()
    root = workspace_root(a.workspace)
    a.doc, a.views = from_root(a.doc, root), from_root(a.views, root)
    if not a.doc.is_file():
        print(f'[FAIL] {a.doc} is not there', file=sys.stderr)
        return 2
    if not a.views.is_dir():
        print(f'[FAIL] {a.views} is not a directory', file=sys.stderr)
        return 2
    text = a.doc.read_text(encoding='utf-8-sig')
    new, done, problems = embed(text, a.views)
    if problems:
        for p in problems:
            print(f'[FAIL] {a.doc}: {p}')
        print(f'embed_views.py: nothing is written, {len(problems)} problem(s)')
        return 1
    if new != text:
        a.doc.write_bytes(new.encode('utf-8'))
    for key in done:
        print(f'[EMBED] {key}')
    print(f'embed_views.py: {len(done)} view(s) put into {a.doc}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
