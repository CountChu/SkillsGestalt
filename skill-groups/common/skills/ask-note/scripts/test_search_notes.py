#!/usr/bin/env python3
"""Test search_notes.py, the search of the ask-note skill.

The cases make two notes with known sections in a new temporary directory, and examine the Hits:
the sections, the lines and the dates, the newest note first, a term in a different case, and
that the script writes no file. The ask-note README.md gives this check.

Run it after a change to search_notes.py:

  python3 test_search_notes.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directory it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'search_notes.py'
PY = sys.executable

OLD = '''# 2026-11-01

- **Date**: 2026-11-01

## Git hooks

The pre-commit hook runs check_tasks.py.

## Lunch

Rice.
'''
NEW = '''# 261120 notes

## Morning

Nothing.

## Hooks again

A HOOK stops a commit.
'''


def run(*args):
    r = subprocess.run([PY, str(SCRIPT), *args], capture_output=True, text=True, encoding='utf-8')
    return r.returncode, r.stdout, r.stdout + r.stderr


def tree(d):
    return sorted((p.relative_to(d).as_posix(), p.stat().st_mtime_ns) for p in d.rglob('*'))


results = []
d = Path(tempfile.mkdtemp())
(d / 'old 20261101.md').write_text(OLD, encoding='utf-8')
(d / '261120 day.md').write_text(NEW, encoding='utf-8')
(d / 'skip.txt').write_text('hook', encoding='utf-8')
before = tree(d)

code, out, both = run('--notes-dir', str(d), '--terms', 'hook', 'nothing-here')
try:
    j = json.loads(out)
except ValueError:
    j = {}
hits = j.get('hits', [])
results.append(('the script ends with exit 0 and gives JSON', code == 0 and bool(j), both))
results.append(('it reads only the .md notes', j.get('notesRead') == 2, both))
results.append(('two Hits, the newest note first',
                [x['note'] for x in hits] == ['261120 day', 'old 20261101'], both))
h = {x['note']: x for x in hits}
new, old = h.get('261120 day', {}), h.get('old 20261101', {})
results.append(('the date of the name 261120 is 2026-11-20', new.get('date') == '2026-11-20', both))
results.append(('the Date header gives 2026-11-01', old.get('date') == '2026-11-01', both))
results.append(('the section, heading and lines of the newest note',
                (new.get('section'), new.get('heading'), new.get('startLine'), new.get('endLine')) == (2, 'Hooks again', 7, 9), both))
results.append(('the section, heading and lines of the old note',
                (old.get('section'), old.get('heading'), old.get('startLine'), old.get('endLine')) == (1, 'Git hooks', 5, 8), both))
results.append(('"hook" matches "HOOK" and "hooks" in a different case',
                new.get('matchedTerms') == ['hook'] and 'A HOOK stops a commit.' in new.get('body', ''), both))
results.append(('a term that matches nothing is in termsMatchingNothing',
                j.get('termsMatchingNothing') == ['nothing-here'] and j.get('perTermSectionCount', {}).get('hook') == 2, both))
results.append(('the script writes no file', tree(d) == before, both))

code, out, both = run('--notes-dir', str(d / 'none'), '--terms', 'hook')
results.append(('incorrect: a notes dir that is not there gives exit 2', code == 2 and 'notes dir not found' in both, both))
code, out, both = run('--notes-dir', str(d), '--terms', ' ')
results.append(('incorrect: no search term gives exit 3', code == 3 and 'no search terms given' in both, both))
shutil.rmtree(d)

bad = 0
for name, ok, out in results:
    print(f'{"[PASS]" if ok else "[FAIL]"} {name}')
    if not ok:
        bad += 1
        print('     ' + out.replace('\n', '\n     '))
print(f'{len(results) - bad} of {len(results)} cases passed')
sys.exit(1 if bad else 0)
