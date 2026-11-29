#!/usr/bin/env python3
"""The gate of the write-topic skill: Step 0 runs it before the run writes a file.

gate.md is the rule doc of this script: it gives each rule, its cause, its exceptions and its examples.
The script writes no file, and it does not need a Run Number:

  python gate.py --title "Agent Feature in Teams"

--title gives the title of the topic, from the prompt.
--topics-dir gives the topics directory when the prompt gives one; else it is write-topic/ in the LLM wiki.
--workspace gives the root of the workspace; without it, the root is the nearest directory, from the
current directory up, whose config.yaml has skillGroups.

Each rule gives one line, [PASS] or [FAIL], and the last line gives the verdict.
Rule 2 gives the path of the topic file on its [PASS] line, and a title without the forbidden
title characters on its [FAIL] line.
Exit status: 0 no FAIL; 2 a FAIL, and the run stops.
"""
import argparse
import os
import re
import sys
from pathlib import Path

FORBIDDEN = '#^[]|'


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


def llm_wiki_dir(root):
    """The value of llmWikiDir in config.yaml, as an absolute path, or None."""
    try:
        text = (root / 'config.yaml').read_text(encoding='utf-8')
    except OSError:
        return None
    m = re.search(r'^llmWikiDir:\s*(?:"([^"]*)"|\'([^\']*)\'|([^#\s][^#]*?))\s*(?:#.*)?$', text, re.M)
    value = next((g for g in (m.groups() if m else ()) if g), None)
    if not value:
        return None
    p = Path(value.replace('\\', '/') if os.sep == '/' else value).expanduser()
    return p if p.is_absolute() else root / p


def main() -> int:
    ap = argparse.ArgumentParser(description='The gate of the write-topic skill.')
    ap.add_argument('--title', required=True, help='the title of the topic')
    ap.add_argument('--topics-dir', help='the topics directory that the prompt gives')
    ap.add_argument('--workspace', help='the root of the workspace')
    a = ap.parse_args()
    fails = 0
    root = workspace_root(a.workspace)
    wiki = llm_wiki_dir(root) if root else None
    if wiki is None:
        print('[FAIL] rule 1: config.yaml has no llmWikiDir - the skill writes into the shared LLM wiki: '
              'set llmWikiDir in config.local.yaml to that vault, and run gen_config.py')
        fails += 1
    elif not wiki.is_dir():
        print(f'[FAIL] rule 1: llmWikiDir is {wiki}, and no directory is there - '
              'correct llmWikiDir in config.local.yaml, and run gen_config.py')
        fails += 1
    else:
        print(f'[PASS] rule 1: llmWikiDir is {wiki}')
    bad = [c for c in FORBIDDEN if c in a.title]
    if bad:
        clean = ' '.join(''.join(c for c in a.title if c not in FORBIDDEN).split())
        print(f'[FAIL] rule 2: {a.title} - the title has the forbidden title character(s) {" ".join(bad)}: '
              f'ask the user for a different title, for example "{clean}"')
        fails += 1
    else:
        folder = Path(a.topics_dir) if a.topics_dir else (wiki / 'write-topic' if wiki else Path('write-topic'))
        print(f'[PASS] rule 2: {a.title} - the topic file is {(folder / (a.title + ".md")).as_posix()}')
    print(f'verdict: {"FAIL" if fails else "PASS"} - 2 rule(s), {fails} failure(s)')
    return 2 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
