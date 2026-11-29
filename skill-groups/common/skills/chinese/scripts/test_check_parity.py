#!/usr/bin/env python3
"""Test the scripts of the chinese skill: check_parity.py and diff_md.py.

The cases write small English files and their twins in a new temporary directory. check_parity.py must
pass a correct pair, fail or warn on each kind of fault that a case puts in, and pass a twin that only
repeats an inline-code span. diff_md.py must give FULL for a twin that git does not have, and
INCREMENTAL after one line of the committed source changes. The chinese README.md gives this check.

Run it after a change to check_parity.py, diff_md.py or scan_md.py:

  python3 test_check_parity.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It needs git on the PATH, and it writes only into the temporary directory it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARITY, DIFF = HERE / 'check_parity.py', HERE / 'diff_md.py'
EN = '# Doc\n\nRun `a.py` and then `a.py` again.\n\nSee the result.\n'
TW = '# Doc\n\n執行 `a.py`，然後再執行 `a.py` 一次。\n\n看結果。\n'
SKILL_EN = '---\nname: zz\ndescription: >-\n  Does a thing.\n---\n\n# zz\n\nDo it.\n'
SKILL_TW = '---\nname: zz\ndescription: >-\n  做一件事。\n---\n\n本文件為 [SKILL.md](SKILL.md) 的繁體中文版。\n\n# zz\n\n做它。\n'

root = Path(tempfile.mkdtemp())
results = []


def pair(en, tw, name='doc'):
    d = root / name
    d.mkdir(parents=True, exist_ok=True)
    stem = 'SKILL' if en.startswith('---') else 'doc'
    (d / f'{stem}.md').write_text(en, encoding='utf-8')
    (d / f'{stem}-tw.md').write_text(tw, encoding='utf-8')
    r = subprocess.run([sys.executable, str(PARITY), '--en', str(d / f'{stem}.md'), '--tw', str(d / f'{stem}-tw.md')],
                       capture_output=True, text=True, encoding='utf-8')
    return r.returncode, r.stdout + r.stderr


def case(name, got, code, text=None, absent=None):
    rc, out = got
    ok = rc == code and (text is None or text in out) and (absent is None or absent not in out)
    results.append((name, ok, out))


case('correct: a pair with the same spans passes, with no warning', pair(EN, TW, 'ok'), 0, absent='[WARN]')
case('correct: the twin repeats an inline-code span', pair(EN, TW.replace('看結果。', '看 `a.py` 的結果。'), 'repeat'), 0)
case('incorrect: the source gives a span twice and the twin once', pair(EN, TW.replace('然後再執行 `a.py` 一次', '然後再執行一次'), 'lost'), 1,
     'inline-code spans, each at least as often as in the source')
case('incorrect: the twin has a span that the source does not have', pair(EN, TW.replace('看結果。', '看 `b.py`。'), 'extra'), 1,
     'inline-code spans')
case('correct: a description written as >-', pair(SKILL_EN, SKILL_TW, 'fm'), 0)
case('incorrect: a description written on one line', pair(SKILL_EN, SKILL_TW.replace('description: >-\n  做一件事。', 'description: 做一件事。'), 'fm1'), 1,
     'description is a folded block')
case('correct: a template placeholder as the description', pair(SKILL_EN.replace('>-\n  Does a thing.', '{SKILL_DESCRIPTION}'),
                                                                 SKILL_TW.replace('>-\n  做一件事。', '{SKILL_DESCRIPTION}'), 'fm2'), 0)
case('incorrect: a half-width comma against a Chinese character is a warning', pair(EN, TW.replace('看結果。', '看結果,好。'), 'half'), 0,
     'a half-width mark against a Chinese character')
case('correct: a half-width comma in a table row is no warning',
     pair(EN + '\n| a | b |\n| --- | --- |\n| x | y |\n', TW + '\n| a | b |\n| --- | --- |\n| 機構, 代理 | y |\n', 'table'), 0,
     absent='a half-width mark')
case('incorrect: a line break between two Chinese characters is a warning',
     pair(EN.replace('See the result.', 'See the\nresult.'), TW.replace('看結果。', '看\n結果。'), 'break'), 0,
     'the line ends in a Chinese character')
case('correct: a line that ends at a full-width mark is no warning',
     pair(EN.replace('See the result.', 'See it.\nSee the result.'), TW.replace('看結果。', '看它。\n看結果。'), 'mark'), 0,
     absent='the line ends in a Chinese character')

# diff_md.py: FULL with no committed twin, INCREMENTAL after one line of the source changes
g = root / 'git'
g.mkdir()
git = lambda *a: subprocess.run(['git', '-C', str(g), *a], capture_output=True, text=True)
git('init', '-q'); git('config', 'user.name', 't'); git('config', 'user.email', 't@t')
(g / 'doc.md').write_text(EN, encoding='utf-8')
diff = lambda: subprocess.run([sys.executable, str(DIFF), '--en', str(g / 'doc.md'), '--tw', str(g / 'doc-tw.md')],
                              capture_output=True, text=True, encoding='utf-8', cwd=g)
r = diff()
results.append(('diff_md.py gives FULL when the twin is not there', 'verdict: FULL' in r.stdout, r.stdout + r.stderr))
(g / 'doc-tw.md').write_text(TW, encoding='utf-8')
git('add', '-A'); git('commit', '-q', '-m', 'the pair')
(g / 'doc.md').write_text(EN.replace('See the result.', 'See the new result.'), encoding='utf-8')
r = diff()
results.append(('diff_md.py gives INCREMENTAL after one line of the source changes', 'INCREMENTAL' in r.stdout, r.stdout + r.stderr))

shutil.rmtree(root, ignore_errors=True)
bad = 0
for name, ok, out in results:
    print(f'{"[PASS]" if ok else "[FAIL]"} {name}')
    if not ok:
        bad += 1
        print('\n'.join('     ' + l for l in out.strip().split('\n')[-8:]))
print(f'{len(results) - bad} of {len(results)} cases passed')
sys.exit(1 if bad else 0)
