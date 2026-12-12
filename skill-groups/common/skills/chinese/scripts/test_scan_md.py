#!/usr/bin/env python3
"""Test template_pair() of scan_md.py: how it finds the template that a file was filled from.

The cases write small templates, their twins and filled files in a new temporary directory. template_pair()
must find a template that the header quote names as a [[name]] ending in -tmp, and one that it names as a
Markdown link to <stem>-tmp.md when <stem> is the file's own stem, as README.md names README-tmp.md. Of two
such links it must take the one that matches the file, and with no matching link it must find no template.
The chinese README.md gives this check.

Run it after a change to scan_md.py:

  python3 test_scan_md.py

Every case prints one line, [PASS] or [FAIL], each failure followed by what template_pair() gave.
It writes only into the temporary directory it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import shutil, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from scan_md import template_pair

TMP_EN = '# {NAME}\n\nRead this first.\n\n## Use\n\nDo {THING}.\n'
TMP_TW = '# {NAME}\n\n先讀這一份。\n\n## Use\n\n做 {THING}。\n'

root = Path(tempfile.mkdtemp())
(root / '.obsidian').mkdir()
tmp = root / 'templates'
tmp.mkdir()
for stem in ('README', 'SKILL', 'Note'):
    (tmp / f'{stem}-tmp.md').write_text(TMP_EN, encoding='utf-8')
    (tmp / f'{stem}-tmp-tw.md').write_text(TMP_TW, encoding='utf-8')
results = []


def filled(name, header):
    d = root / 'skill'
    d.mkdir(exist_ok=True)
    p = d / name
    p.write_text(f'# zz\n\n{header}\n\nRead this first.\n\n## Use\n\nDo it.\n', encoding='utf-8')
    return template_pair(p)


def case(name, got, template, shared=True):
    found = got[1].name if got[1] else None
    ok = found == template and (got[3] is not None and 'Read this first.' in got[3]) == shared
    results.append((name, ok, repr(got[:3]) + ' problem: ' + str(got[4])))


case('a [[name]] that ends in -tmp names the template', filled('notes.md', '> [[Note-tmp]]'), 'Note-tmp.md')
case('a Markdown link to <stem>-tmp.md names the template of <stem>.md',
     filled('README.md', '> [README-tmp.md](../templates/README-tmp.md)'), 'README-tmp.md')
case('of two links, the one that matches the file names the template',
     filled('README.md', '> [SKILL-tmp.md](../templates/SKILL-tmp.md)\n> [README-tmp.md](../templates/README-tmp.md)'),
     'README-tmp.md')
case('a link to a template of a different stem names no template',
     filled('README.md', '> [SKILL-tmp.md](../templates/SKILL-tmp.md)'), None, shared=False)
case('a link that does not end in -tmp.md names no template',
     filled('README.md', '> [DFD.md](../templates/DFD.md)'), None, shared=False)

shutil.rmtree(root, ignore_errors=True)
bad = 0
for name, ok, out in results:
    print(f'{"[PASS]" if ok else "[FAIL]"} {name}')
    if not ok:
        bad += 1
        print('     ' + out)
print(f'{len(results) - bad} of {len(results)} cases passed')
sys.exit(1 if bad else 0)
