#!/usr/bin/env python3
"""The gate of the write-note skill: Step 0 runs it before the run writes a file.

gate.md is the rule doc of this script: it gives each rule, its cause, its exceptions and its examples.
The script writes no file, and it does not need a Run Number:

  python gate.py
  python gate.py --notes pr-fix_0709 --tags

--notes gives the name of the referenced note, from the notes: line of the prompt.
--tags tells that the prompt has a tags: line.
--workspace gives the root of the workspace; without it, the root is the nearest directory, from the
current directory up, whose config.yaml has skillGroups.

Each rule gives one line, [PASS], [WARN] or [FAIL], and the last line gives the verdict.
The notes directory is the noteDir of config.yaml, from the root of the workspace; without noteDir, it is
{llmWikiDir}/write-note. Rule 1 gives it on its [PASS] line.
Rule 2 gives the path of the referenced note on its [PASS] line: from the root of the LLM wiki for a note
in the wiki, and else the absolute path.
Exit status: 0 no FAIL; 2 a FAIL, and the run stops.
"""
import argparse
import os
import re
import sys
from pathlib import Path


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
    return None


def config_path(root, key):
    """The value of key in config.yaml, as an absolute path, or None."""
    try:
        text = (root / 'config.yaml').read_text(encoding='utf-8')
    except OSError:
        return None
    m = re.search(rf'^{key}:\s*(?:"([^"]*)"|\'([^\']*)\'|([^#\s][^#]*?))\s*(?:#.*)?$', text, re.M)
    value = next((g for g in (m.groups() if m else ()) if g), None)
    if not value:
        return None
    p = Path(value.replace('\\', '/') if os.sep == '/' else value).expanduser()
    return p if p.is_absolute() else root / p


def llm_wiki_dir(root):
    """The value of llmWikiDir in config.yaml, as an absolute path, or None."""
    return config_path(root, 'llmWikiDir')


def note_dir(root, wiki):
    """The notes directory: noteDir of config.yaml, or else {llmWikiDir}/write-note; None without both."""
    notes = config_path(root, 'noteDir')
    if notes is not None:
        return notes
    return wiki / 'write-note' if wiki is not None else None


def shown(path, wiki):
    """The path of a referenced note: from the root of the wiki, or else the absolute path."""
    try:
        return path.relative_to(wiki).as_posix()
    except ValueError:
        return path.as_posix()


def main() -> int:
    ap = argparse.ArgumentParser(description='The gate of the write-note skill.')
    ap.add_argument('--notes', help='the name of the referenced note, from the notes: line')
    ap.add_argument('--tags', action='store_true', help='the prompt has a tags: line')
    ap.add_argument('--workspace', help='the root of the workspace')
    a = ap.parse_args()
    fails = warns = 0
    root = workspace_root(a.workspace)
    wiki = llm_wiki_dir(root) if root else None
    notes_dir = note_dir(root, wiki) if root else None
    if wiki is None:
        print('[FAIL] rule 1: config.yaml has no llmWikiDir - the skill writes into the shared LLM wiki: '
              'set llmWikiDir in config.local.yaml to that vault, and run gen_config.py')
        fails += 1
    elif not wiki.is_dir():
        print(f'[FAIL] rule 1: llmWikiDir is {wiki}, and no directory is there - '
              'correct llmWikiDir in config.local.yaml, and run gen_config.py')
        fails += 1
    else:
        print(f'[PASS] rule 1: llmWikiDir is {wiki}; the notes directory is {notes_dir}')
    if a.notes is None:
        print('[PASS] rule 2: the prompt has no notes: line')
    elif wiki is None or not wiki.is_dir():
        print(f'[FAIL] rule 2: {a.notes} - the LLM wiki is not there, so the referenced note cannot be found')
        fails += 1
    else:
        first = notes_dir / f'{a.notes}.md'
        found = [first] if first.is_file() else sorted(wiki.rglob(f'{a.notes}.md'))
        if len(found) == 1:
            print(f'[PASS] rule 2: {a.notes} is {shown(found[0], wiki)}')
        elif not found:
            print(f'[FAIL] rule 2: {a.notes} - no file {a.notes}.md is in the LLM wiki: '
                  'give the name of a note that is there')
            fails += 1
        else:
            names = ', '.join(shown(f, wiki) for f in found)
            print(f'[FAIL] rule 2: {a.notes} - {len(found)} files have this name: {names}: '
                  'give the path of one of them')
            fails += 1
    if a.tags:
        print('[WARN] rule 3: the prompt has a tags: line - the skill does not support tags, '
              'and it does not write them: the run continues')
        warns += 1
    else:
        print('[PASS] rule 3: the prompt has no tags: line')
    verdict = 'FAIL' if fails else 'WARN' if warns else 'PASS'
    print(f'verdict: {verdict} - 3 rule(s), {fails} failure(s), {warns} warning(s)')
    return 2 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
