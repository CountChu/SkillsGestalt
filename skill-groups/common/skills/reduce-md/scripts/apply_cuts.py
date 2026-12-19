#!/usr/bin/env python3
"""The cut tool of the reduce-md skill: Step 4 deletes the ticked lines from the target file.

It reads lines.json, the marks files and review-status.json of the Working Dir, takes the lines that
make_review.py selections gives - each ticked line that can be ticked, and the lines below a ticked
first line of an item -, and deletes them from the target file. It refuses, and changes nothing, when
a line to delete is not a markable line of the line list, or when its text in the file is not the text
that Step 1 listed: the file changed after Step 1, and the line numbers no longer hold. It also refuses
when the cut takes the rule of a line from the file: a cut-restated or cut-enforced line whose sources in
the target file the cut also takes, as make_review.py selections shows it. A tick on a line that cannot
be ticked - the first line of an item with a fix-conflict or a keep-* line below it among them - is left
out, as make_review.py selections leaves it out. A blank line that a cut puts directly after a different
blank line also goes, so that a cut leaves no run of blank lines that the file did not have. The
numbered items that stay in a list from which the cut takes an item are numbered again, one by one.

The Working Dir is checkpoints/reduce-md/{run}/ under the workspace root: the directory --root names,
or else the nearest directory, from the current directory up, whose config.yaml has skillGroups.

Usage:
  python apply_cuts.py --run <yymmdd.N> [--root <workspace root>] [--dry-run]

Exit status: 0 deleted (or --dry-run); 1 refused, or nothing to delete; 2 a file cannot be read.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from list_lines import renumber, workspace_root  # noqa: E402
from make_review import allowed, closure, load, lost  # noqa: E402


def cuts(wd: Path) -> tuple[dict, list[int], list[list[int]]]:
    """The line list, the lines to delete, and each line whose rule that cut takes from the file."""
    data, marks, problems = load(wd)
    if problems:
        raise ValueError('the marks files break a rule: run make_review.py build first')
    status = json.loads((wd / 'review-status.json').read_text(encoding='utf-8'))
    ok = allowed(data, marks)
    cut = closure(data, [n for n in status.get('ticks') or [] if n in ok])
    return data, sorted(cut), lost(data, marks, cut)


def join_blanks(text: list[str], drop: set[int]) -> list[str]:
    """The lines that stay: a blank line goes too when a cut put it directly after a blank line."""
    kept, cut_since = [], False
    for i, line in enumerate(text, 1):
        if i in drop:
            cut_since = True
            continue
        if not line.strip() and cut_since and kept and not kept[-1].strip():
            continue
        kept.append(line)
        cut_since = False
    return kept


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description='Delete the ticked lines from the target file (reduce-md Step 4).')
    ap.add_argument('--run', required=True)
    ap.add_argument('--root')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args(argv)
    root = workspace_root(a.root)
    wd = root / 'checkpoints' / 'reduce-md' / a.run
    try:
        data, lines, gone = cuts(wd)
        target = root / data['file']
        text = target.read_text(encoding='utf-8').split('\n')
    except FileNotFoundError as e:
        print(f'apply_cuts.py: {e.filename} is not there', file=sys.stderr)
        return 2
    except (OSError, ValueError) as e:
        print(f'apply_cuts.py: {e}', file=sys.stderr)
        return 2
    if not lines:
        print('apply_cuts.py: no line is ticked, nothing to delete')
        return 1
    if gone:
        for n, *src in gone:
            print(f'[FAIL] L{n}: the cut also takes its source ' + ', '.join(f'L{k}' for k in src) + ', so its rule leaves the file')
        print('apply_cuts.py: nothing deleted: untick one line of each, on the review page')
        return 1
    rows = {r['n']: r for r in data['lines']}
    if len(text) != data['line_count']:
        print(f"apply_cuts.py: {data['file']} has {len(text)} lines, and Step 1 listed {data['line_count']}: "
              'the file changed after Step 1, so run the mark command again')
        return 1
    bad = [n for n in lines if n not in rows or text[n - 1] != rows[n]['text']]
    if bad:
        for n in bad:
            print(f'[FAIL] L{n}: not the line that Step 1 listed')
        print('apply_cuts.py: nothing deleted: the file changed after Step 1, so run the mark command again')
        return 1
    for n in lines:
        print(f'cut L{n}: {text[n - 1].strip()[:100]}')
    renum = renumber(text, set(lines))
    for n in sorted(renum):
        print(f'renumber L{n}: {text[n - 1].strip()[:40]} -> {renum[n].strip()[:40]}')
    if a.dry_run:
        print(f'apply_cuts.py: --dry-run, {len(lines)} line(s) would go')
        return 0
    kept = join_blanks([renum.get(i, t) for i, t in enumerate(text, 1)], set(lines))
    target.write_text('\n'.join(kept), encoding='utf-8', newline='\n')
    extra = len(text) - len(lines) - len(kept)
    print(f"apply_cuts.py: {len(lines)} line(s) deleted from {data['file']}"
          + (f', and {extra} blank line(s) that the cut put after a blank line' if extra else '')
          + (f'; {len(renum)} numbered item(s) numbered again' if renum else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main())
