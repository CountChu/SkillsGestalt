#!/usr/bin/env python3
"""Test how setup_forge.py writes .gitattributes and .gitignore from the templates of templates/forge/.

The cases do not run the whole script, which makes a git repository and a .venv: each case makes a new temporary
directory as the root of a Forge, and calls Setup.add_template_lines() of setup_forge.py, as step 2 does.
Task 187 added .gitattributes; the other steps of the script have no case yet.

Run it after a change to setup_forge.py, gitattributes-tmp or gitignore-tmp:

  python3 test_setup_forge.py

Every case prints one line, [PASS] or [FAIL], each failure followed by what the case found.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import importlib.util
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('setup_forge', HERE / 'setup_forge.py')
sf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sf)
TMP = sf.FORGE_TMP / 'gitattributes-tmp'
LINES = sf.Setup(Path('.'), 'm1', '.', '2026-12-01', False).template_lines('gitattributes-tmp')

results = []


def case(name, before, check, want_text, want_created=None, want_missing=None):
    root = Path(tempfile.mkdtemp())
    try:
        path = root / '.gitattributes'
        if before is not None:
            path.write_bytes(before.encode('utf-8'))
        s = sf.Setup(root, 'm1', '.', '2026-12-01', check)
        s.add_template_lines('.gitattributes', 'gitattributes-tmp')
        text = path.read_bytes().decode('utf-8') if path.is_file() else None
        ok = text == want_text
        if want_created is not None:
            ok = ok and s.created == want_created
        if want_missing is not None:
            ok = ok and s.missing == want_missing
        results.append((name, ok, f'text={text!r} created={s.created} missing={s.missing} skipped={s.skipped}'))
    finally:
        shutil.rmtree(root)


template = TMP.read_text(encoding='utf-8')
case('no .gitattributes: the template is copied as it is', None, False, template, ['.gitattributes'])
case('a .gitattributes with the lines of the template: nothing changes', template, False, template, [])
older = '* text=auto eol=lf\n*.png binary\n'
lacking = [line for line in LINES if line not in ('* text=auto eol=lf',)]
case('an older .gitattributes: its lines stay, and the lacking lines go at the end', older, False,
     older + '\n# Added by setup_forge.py (forge-setup.md)\n' + '\n'.join(lacking) + '\n',
     ['.gitattributes: ' + ', '.join(lacking)])
case('--check: nothing is written, and the lacking lines are told', None, True, None,
     [], ['.gitattributes: ' + ', '.join(LINES)])
results.append(('the template has the lines of the .gitattributes of SkillsGestalt', LINES == [
    '* text=auto eol=lf', '*.cmd -text', '*.bat -text', '*.ps1 -text', 'skill-groups/external/** -text'], str(LINES)))

root = Path(tempfile.mkdtemp())
try:
    s = sf.Setup(root, 'm1', '.', '2026-12-01', False)
    s.add_gitignore_lines()
    text = (root / '.gitignore').read_text(encoding='utf-8')
    results.append(('.gitignore still comes from gitignore-tmp', text == (sf.FORGE_TMP / 'gitignore-tmp').read_text(encoding='utf-8')
                    and s.created == ['.gitignore'], text))
finally:
    shutil.rmtree(root)

bad = 0
for name, ok, out in results:
    print(f'{"[PASS]" if ok else "[FAIL]"} {name}')
    if not ok:
        bad += 1
        print('     ' + out.replace('\n', '\n     '))
print(f'{len(results) - bad} of {len(results)} cases passed')
sys.exit(1 if bad else 0)
