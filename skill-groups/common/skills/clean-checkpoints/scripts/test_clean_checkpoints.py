#!/usr/bin/env python3
"""Test clean_checkpoints.py, the script of the clean-checkpoints skill.

The cases make a workspace in a new temporary directory, with a config.yaml, an open task and a
checkpoints\\ that has old, new, kept, chore and task items. `list` must give each item the
correct verdict and reason. `recycle` must move only the confirmed items that are still clean, and
skip the others. The clean-checkpoints README.md gives this check.

`recycle` runs in this process with a stand-in for the recycle bin, which removes the item from the
temporary directory: the test puts nothing into the recycle bin of the user.

Run it after a change to clean_checkpoints.py:

  python3 test_clean_checkpoints.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directory it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import contextlib, importlib.util, io, os, shutil, subprocess, sys, tempfile, time, types
from pathlib import Path

import yaml

SCRIPT = Path(__file__).resolve().parent / 'clean_checkpoints.py'
PY = sys.executable
RUN = '261128.1'
OLD = time.time() - 100 * 86400

CONFIG = '''skillGroups:
  common: skill-groups/common
tasksDir: tasks
taskSummary: dashboard/task-summary.md
cleanCheckpoints:
  keepDays: 30
  keep: [imp-app]
'''
SUMMARY = '''| Task | Raised | Title | Status | Depends on |
| --- | --- | --- | --- | --- |
| [[Task 6]] | 2026-11-01 | waits | ⏸ | — |
| [[Task 5]] | 2026-11-01 | open | 🔄 | — |
| [[Task 4]] | 2026-11-01 | done | ✅ | — |
'''


def item(root, rel, old, folder=True):
    p = root / 'checkpoints' / rel
    f = p / 'a.txt' if folder else p
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text('x' * 10, encoding='utf-8')
    if old:
        os.utime(f, (OLD, OLD))
        if folder:
            os.utime(p, (OLD, OLD))


def setup():
    root = Path(tempfile.mkdtemp())
    (root / 'config.yaml').write_text(CONFIG, encoding='utf-8')
    (root / 'tasks').mkdir(); (root / 'dashboard').mkdir()
    (root / 'dashboard/task-summary.md').write_text(SUMMARY, encoding='utf-8')
    (root / 'tasks/Task 5.md').write_text('# Task 5 - open\n\nThe run 1234567 is in checkpoints.\nRead the notes first.\n', encoding='utf-8')
    (root / 'tasks/Task 6.md').write_text('# Task 6 - waits\n\nThe run 2345678 waits for a BMC.\n', encoding='utf-8')
    (root / 'tasks/Task 4.md').write_text('# Task 4 - done\n\nasd/done-7654321\n', encoding='utf-8')
    item(root, 'asd/old', True)
    item(root, 'asd/new', False)
    item(root, 'asd/run-1234567', True)
    item(root, 'asd/done-7654321', True)
    item(root, 'asd/wait-2345678', True)
    item(root, 'imp-app/old', True)
    item(root, 'chores/old', True)
    item(root, 'top.log', True, folder=False)
    item(root, 'notes.txt', True, folder=False)
    return root


def run(root, *args):
    r = subprocess.run([PY, str(SCRIPT), *args], cwd=root, capture_output=True, text=True, encoding='utf-8')
    return r.returncode, r.stdout + r.stderr


def recycle(root):
    """`recycle` in this process, with a stand-in for the recycle bin."""
    spec = importlib.util.spec_from_file_location('clean_checkpoints', SCRIPT)
    cc = importlib.util.module_from_spec(spec); spec.loader.exec_module(cc)
    cc.to_recycle_bin = lambda p: (shutil.rmtree(p) if p.is_dir() else p.unlink()) or None
    sys.modules.setdefault('send2trash', types.ModuleType('send2trash'))
    argv, out, code = sys.argv, io.StringIO(), 0
    sys.argv = ['clean_checkpoints.py', 'recycle', '--run', RUN, '--root', str(root)]
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            cc.main()
    except SystemExit as e:
        code = e.code or 0
    finally:
        sys.argv = argv
    return code, out.getvalue()


def snapshot(d):
    return sorted((p.relative_to(d).as_posix(), p.is_dir(), 0 if p.is_dir() else p.stat().st_size, p.stat().st_mtime_ns)
                  for p in d.rglob('*'))


results = []
root = setup()
try:
    wd = root / 'temp/clean-checkpoints' / RUN

    before = snapshot(root / 'checkpoints')
    code, out = run(root, 'list', '--run', RUN)
    results.append(('list changes nothing in checkpoints\\, and writes items.yaml in the Working Dir',
                    snapshot(root / 'checkpoints') == before and (wd / 'items.yaml').is_file()
                    and not list((root / 'checkpoints').rglob('items.yaml')), out))
    try:
        data = yaml.safe_load((wd / 'items.yaml').read_text(encoding='utf-8'))
    except (OSError, yaml.YAMLError):
        data = {}
    got = {i['path']: (i['verdict'], i['reason']) for i in data.get('items') or []}
    results.append(('list ends with exit 0 and writes items.yaml', code == 0 and bool(data), out))
    results.append(('list reads the settings and gives the defaults that apply',
                    data.get('keepDays') == 30 and data.get('keep') == ['imp-app'] and data.get('defaults') == ['maxSizeGB']
                    and data.get('openTasks') == 2, out))
    expect = {
        'asd/old': ('clean', 'newest file is 100 days old, more than 30'),
        'asd/new': ('keep', 'newest file is 0 days old'),
        'asd/run-1234567': ('keep', 'in an open task: Task 5'),
        'asd/wait-2345678': ('keep', 'in an open task: Task 6'),
        'asd/done-7654321': ('clean', 'newest file is 100 days old, more than 30'),
        'imp-app/old': ('keep', 'imp-app is in keep'),
        'chores/old': ('keep', 'checkpoints\\chores\\ is for the chores'),
        'top.log': ('clean', 'newest file is 100 days old, more than 30'),
        # a task names a file by its name without the extension
        'notes.txt': ('keep', 'in an open task: Task 5'),
    }
    for rel, want in expect.items():
        results.append((f'list: {rel} is {want[0]}: {want[1]}', got.get(rel) == want, f'{got.get(rel)}\n{out}'))
    results.append(('list gives the count of the clean items', data.get('cleanCount') == 3 and data.get('overThreshold') is False, out))

    root2 = setup()
    try:
        (root2 / 'config.yaml').write_text(CONFIG.replace('tasksDir: tasks\n', '').replace('taskSummary: dashboard/task-summary.md\n', ''), encoding='utf-8')
        code2, out2 = run(root2, 'list', '--run', RUN)
        try:
            data2 = yaml.safe_load((root2 / 'temp/clean-checkpoints' / RUN / 'items.yaml').read_text(encoding='utf-8'))
        except (OSError, yaml.YAMLError):
            data2 = {}
        got2 = {i['path']: i['reason'] for i in data2.get('items') or []}
        results.append(('list without tasksDir and taskSummary reads tasks\\ and dashboard\\task-summary.md',
                        code2 == 0 and data2.get('openTasks') == 2 and got2.get('asd/run-1234567') == 'in an open task: Task 5', out2))
    finally:
        shutil.rmtree(root2, ignore_errors=True)

    (wd / 'step_2.yaml').write_text('confirmed:\n  - "asd/old"\n  - "top.log"\n  - "asd/new"\n  - "asd/gone"\n', encoding='utf-8')
    code, out = recycle(root)
    try:
        rec = yaml.safe_load((wd / 'recycled.yaml').read_text(encoding='utf-8'))
    except (OSError, yaml.YAMLError):
        rec = {}
    results.append(('recycle moves only the confirmed items that are clean',
                    code == 0 and [m['path'] for m in rec.get('moved') or []] == ['asd/old', 'top.log']
                    and not (root / 'checkpoints/asd/old').exists() and not (root / 'checkpoints/top.log').exists(), out))
    results.append(('recycle skips a confirmed item that is not clean now, and one that is not there',
                    [(s['path'], s['cause']) for s in rec.get('skipped') or []]
                    == [('asd/new', 'not clean now: newest file is 0 days old'), ('asd/gone', 'not an item of checkpoints\\ now')]
                    and (root / 'checkpoints/asd/new').exists() and (root / 'checkpoints/asd/done-7654321').exists(), out))

    code, out = run(root, 'list', '--run', '2611')
    results.append(('incorrect: a --run that is not a Run Number gives exit 2', code == 2 and '--run must be the Run Number' in out, out))
    (root / 'config.yaml').write_text(CONFIG + '  maxSize: 3\n', encoding='utf-8')
    code, out = run(root, 'list', '--run', RUN)
    results.append(('incorrect: an unknown key of cleanCheckpoints gives exit 2', code == 2 and 'unknown key maxSize' in out, out))
finally:
    shutil.rmtree(root, ignore_errors=True)

bad = 0
for name, ok, out in results:
    print(f'{"[PASS]" if ok else "[FAIL]"} {name}')
    if not ok:
        bad += 1
        print('     ' + out.replace('\n', '\n     '))
print(f'{len(results) - bad} of {len(results)} cases passed')
sys.exit(1 if bad else 0)
