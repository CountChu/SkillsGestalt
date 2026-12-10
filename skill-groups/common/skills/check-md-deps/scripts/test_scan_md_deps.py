#!/usr/bin/env python3
"""Test scan_md_deps.py, the Dependency Scanner of the check-md-deps skill.

The cases make a git repository in a new temporary directory, with files whose header quote has
a dependency that did not change, a line that is malformed and a dependency that changed after the
commit, and with a TW twin that was never committed and one whose source changed. The scanner must
give UNCHANGED, malformed, CHANGED, FULL and INCREMENTAL for them, and the exit status 0, 1 or 2. The check-md-deps README.md gives this check.
It needs git on the PATH, and it uses depends_on.py and the chinese skill's diff_md.py of this
skill group.

Run it after a change to scan_md_deps.py:

  python3 test_scan_md_deps.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directory it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import json, os, shutil, stat, subprocess, sys, tempfile
from pathlib import Path


def writable(func, path, _exc):
    """Make a read-only file writable, and remove it again: git writes its objects read-only, and on Windows
    shutil.rmtree cannot remove a read-only file (Task 229)."""
    os.chmod(path, stat.S_IWRITE)
    func(path)

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / 'scan_md_deps.py'
DEPENDS_ON = HERE.parents[2] / 'scripts' / 'depends_on.py'
PY = sys.executable
G = ['-c', 'user.name=t', '-c', 'user.email=t@t']


def git(d, *a):
    return subprocess.run(['git', '-C', str(d), *G, *a], capture_output=True, check=True)


def write(d, name, text):
    (d / name).write_text(text, encoding='utf-8')


def scan(d, *names):
    r = subprocess.run([PY, str(SCRIPT), *names, '--root', str(d)], cwd=d, capture_output=True,
                       text=True, encoding='utf-8')
    try:
        j = json.loads(r.stdout)
    except ValueError:
        j = {}
    return r.returncode, j, r.stdout + r.stderr


def file_of(j, name):
    return next((f for f in j.get('files', []) if Path(f['file']).name == name), {})


results = []
d = Path(tempfile.mkdtemp())
subprocess.run(['git', 'init', '-q', '-b', 'main', str(d)], check=True)
write(d, 'dep.md', '# Dep\n\nThe first text.\n')
write(d, 'moves.md', '# Moves\n\nThe first text.\n')
write(d, 'same.md', '# Same\n\n> [[dep]]\n\nBody.\n')
write(d, 'changed.md', '# Changed\n\n> [[moves]]\n\nBody.\n')
write(d, 'bad.md', '# Bad\n\n> [[dep]] and some words\n\nBody.\n')
write(d, 'record.md', '# Record\n\n> [[dep]]  `yesterday`\n\nBody.\n')
write(d, 'pair.md', '# Pair\n\nOne sentence.\n')
write(d, 'grows.md', '# Grows\n\nOne sentence.\n')
write(d, 'grows-tw.md', '# Grows\n\n一句話。\n')
for name in ('same.md', 'changed.md'):
    subprocess.run([PY, str(DEPENDS_ON), 'record', name, '--root', str(d)], cwd=d, check=True, capture_output=True)
git(d, 'add', '.'); git(d, 'commit', '-qm', 'a', '--no-verify')
write(d, 'moves.md', '# Moves\n\nThe second text.\n')
git(d, 'commit', '-qam', 'b', '--no-verify')
write(d, 'grows.md', '# Grows\n\nOne sentence.\nTwo sentences.\n')
write(d, 'pair-tw.md', '# Pair\n\n一句話，沒有 commit。\n')

code, j, out = scan(d, 'same.md')
deps = file_of(j, 'same.md').get('dependencies', [])
results.append(('correct: a dependency that did not change gives UNCHANGED and exit 0',
                code == 0 and [x['verdict'] for x in deps] == ['UNCHANGED'], out))

code, j, out = scan(d, 'bad.md')
probs = file_of(j, 'bad.md').get('problems', [])
results.append(('incorrect: a line with words after the link is malformed, exit 1',
                code == 1 and [(p['kind'], p['line']) for p in probs] == [('malformed', 3)], out))

code, j, out = scan(d, 'record.md')
probs = file_of(j, 'record.md').get('problems', [])
results.append(('incorrect: a header quote line whose record is not a date and a fingerprint is malformed, exit 1',
                code == 1 and [(p['kind'], p['line']) for p in probs] == [('malformed', 3)]
                and 'after the link come `cited`' in probs[0]['why'], out))

code, j, out = scan(d, 'changed.md')
deps = file_of(j, 'changed.md').get('dependencies', [])
ch = deps[0].get('changes', {}) if deps else {}
results.append(('incorrect: a dependency that changed gives CHANGED, exit 1',
                code == 1 and [x['verdict'] for x in deps] == ['CHANGED'], out))
results.append(('the changes of a CHANGED dependency give the exact baseline and the diff',
                ch.get('git') is True and (ch.get('baseline') or {}).get('exact') is True
                and '+The second text.' in ch.get('diff', []) and '-The first text.' in ch.get('diff', []), out))

code, j, out = scan(d, 'pair.md')
tw = file_of(j, 'pair.md').get('twin') or {}
results.append(('incorrect: a TW twin that was never committed gives FULL, exit 1',
                code == 1 and tw.get('verdict') == 'FULL' and Path(tw.get('file', '')).name == 'pair-tw.md'
                and tw.get('baseline') is None and 'never been committed' in tw.get('why', ''), out))

code, j, out = scan(d, 'grows.md')
tw = file_of(j, 'grows.md').get('twin') or {}
results.append(('incorrect: a source that changed after its twin gives INCREMENTAL with the change set, exit 1',
                code == 1 and tw.get('verdict') == 'INCREMENTAL' and any('Two sentences.' in l for l in tw.get('changeSet', [])), out))

code, j, out = scan(d, 'pair-tw.md')
results.append(('a file that is itself a twin is not checked for a twin', (file_of(j, 'pair-tw.md') or {'twin': 1}).get('twin') is None, out))

code, j, out = scan(d, '.')
results.append(('a directory gives each .md file, and the summary counts each verdict',
                code == 1 and j.get('summary', {}).get('files') == 10
                and j.get('summary', {}).get('verdicts') == {'UNCHANGED': 1, 'CHANGED': 1}
                and j.get('summary', {}).get('problems') == 2
                and j.get('summary', {}).get('twins') == {'FULL': 1, 'INCREMENTAL': 1}, out))

before = subprocess.run(['git', '-C', str(d), 'status', '--porcelain'], capture_output=True, text=True).stdout
code, j, out = scan(d, 'none.md')
results.append(('incorrect: a file that is not there gives exit 2', code == 2 and 'no such file or directory' in out, out))
after = subprocess.run(['git', '-C', str(d), 'status', '--porcelain'], capture_output=True, text=True).stdout
results.append(('the scanner writes no file', before == after, before + after))
# onexc is new in Python 3.12, and onerror is deprecated there; a clone can have an older Python
shutil.rmtree(d, **({'onexc': writable} if sys.version_info >= (3, 12) else {'onerror': writable}))

bad = 0
for name, ok, out in results:
    print(f'{"[PASS]" if ok else "[FAIL]"} {name}')
    if not ok:
        bad += 1
        print('     ' + out.replace('\n', '\n     '))
print(f'{len(results) - bad} of {len(results)} cases passed')
sys.exit(1 if bad else 0)
