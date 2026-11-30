#!/usr/bin/env python3
"""Test new_task.py against the correct and incorrect examples of new_task.md.

The cases make a bare origin and two clones in a new temporary directory: the other clone
pushes Task 4 and Task 2.2, and new_task.py in the first clone must give the next numbers.
It needs git on the PATH.

Run it after a change to new_task.py or new_task.md:

  python3 test_new_task.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import importlib.util, io, contextlib, os, shutil, subprocess, sys, tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'new_task.py'
PY = sys.executable
G = ['-c', 'user.name=t', '-c', 'user.email=t@t']


def git(d, *a):
    return subprocess.run(['git', '-C', str(d), *G, *a], capture_output=True, check=True)


def setup():
    top = Path(tempfile.mkdtemp())
    origin, w, other = top / 'origin.git', top / 'w', top / 'other'
    subprocess.run(['git', 'init', '-q', '--bare', '-b', 'main', str(origin)], check=True)
    subprocess.run(['git', 'clone', '-q', str(origin), str(w)], check=True, capture_output=True)
    (w / 'tasks').mkdir(); (w / 'dashboard').mkdir()
    for n in ('1', '2', '3', '2.1'):
        (w / 'tasks' / f'Task {n}.md').write_text(f'# Task {n} - x\n', encoding='utf-8')
    (w / 'dashboard/task-summary.md').write_text('# Tasks\n\n空號：5。\n空號是移出的號碼。\n', encoding='utf-8')
    git(w, 'add', '.'); git(w, 'commit', '-qm', 'a', '--no-verify'); git(w, 'push', '-q', 'origin', 'HEAD:main')
    subprocess.run(['git', 'clone', '-q', str(origin), str(other)], check=True, capture_output=True)
    for n in ('4', '2.2'):
        (other / 'tasks' / f'Task {n}.md').write_text(f'# Task {n} - y\n', encoding='utf-8')
    git(other, 'add', '.'); git(other, 'commit', '-qm', 'b', '--no-verify'); git(other, 'push', '-q', 'origin', 'HEAD:main')
    return top, w


def run(w, *args):
    r = subprocess.run([PY, str(SCRIPT), *args], cwd=w, capture_output=True, text=True, encoding='utf-8')
    return r.returncode, r.stdout + r.stderr


results = []
top, w = setup()
code, out = run(w, '--title', 'new_task.py 做出新 task 的檔', '--why', '測試')
f = w / 'tasks/Task 6.md'
text = f.read_text(encoding='utf-8') if f.is_file() else ''
results.append(('rule 3 correct: Task 6 after Task 4 on origin/main and 空號 5',
                code == 0 and 'Task 6:' in out and text.startswith('# Task 6 - new_task.py 做出新 task 的檔')
                and '- 尚未開始——{PROGRESS}' in text and '{YYYY-MM-DD}' not in text and '測試' in text, out))
code, out = run(w, '--title', '子項', '--parent', '2')
results.append(('rule 3 correct: --parent 2 gives 2.3 after 2.2 on origin/main', code == 0 and 'Task 2.3:' in out, out))
code, out = run(w, '--title', '子項', '--parent', '9', '--no-fetch')
results.append(('rule 3 incorrect: --parent 9', code == 1 and '[FAIL] rule 3: Task 9 has no file in tasks: give the number of a task that is there' in out, out))
code, out = run(w, '--title', '做檔 | 取號', '--no-fetch')
results.append(('rule 1 incorrect', code == 1 and '[FAIL] rule 1: the title "做檔 | 取號" is empty or has "|": write a title with no "|"' in out, out))
git(w, 'remote', 'set-url', 'origin', str(top / 'nothing.git'))
code, out = run(w, '--title', '新的')
results.append(('rule 2 incorrect: the fetch fails', code == 1 and '[FAIL] rule 2: git fetch origin did not complete - ' in out
                and 'try again, or give --no-fetch if you know that no other clone added a task' in out, out))
code, out = run(w, '--title', '新的', '--no-fetch', '--dry-run')
results.append(('rule 2 exception: --no-fetch, --dry-run', code == 0 and 'Task 7 at tasks/Task 7.md' in out and not (w / 'tasks/Task 7.md').exists(), out))

# rule 4: a different session makes the file after the script found the number
spec = importlib.util.spec_from_file_location('new_task', SCRIPT)
nt = importlib.util.module_from_spec(spec); spec.loader.exec_module(nt)
real = nt.numbers
nt.numbers = lambda names: {x for x in real(names) if x != (7, 0)}
(w / 'tasks/Task 7.md').write_text('# Task 7 - 別的 session\n', encoding='utf-8')
cwd = os.getcwd(); os.chdir(w)
err = io.StringIO()
with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
    code = nt.main(['--title', '新的', '--no-fetch'])
os.chdir(cwd)
results.append(('rule 4 incorrect: the file is there', code == 1 and '[FAIL] rule 4: tasks/Task 7.md is there already: a different session made it - run the script again' in err.getvalue()
                and (w / 'tasks/Task 7.md').read_text(encoding='utf-8') == '# Task 7 - 別的 session\n', err.getvalue()))
shutil.rmtree(top, ignore_errors=True)

bad = 0
for name, ok, out in results:
    print(f'{"[PASS]" if ok else "[FAIL]"} {name}')
    if not ok:
        bad += 1
        print('     ' + out.replace('\n', '\n     '))
print(f'{len(results) - bad} of {len(results)} cases passed')
sys.exit(1 if bad else 0)
