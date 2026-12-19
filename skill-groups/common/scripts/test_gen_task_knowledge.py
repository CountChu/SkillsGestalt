#!/usr/bin/env python3
"""Test gen_task_knowledge.py against the correct and incorrect examples of gen_task_knowledge.md.

Run it after a change to gen_task_knowledge.py or gen_task_knowledge.md:

  python3 test_gen_task_knowledge.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directory it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'gen_task_knowledge.py'
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

NEW, MERGE, NOT = '適合寫成新 topic', '適合併進現有 topic', '不算知識'


def task(root, number, new='—', merge='—', nots='—'):
    (root / 'tasks' / f'Task {number}.md').write_text(
        f'# Task {number} - x\n\n## 6. 知識\n\n### {NEW}\n\n{new}\n\n### {MERGE}\n\n{merge}\n\n### {NOT}\n\n{nots}\n\n'
        '## 7. 日誌\n\n#### 不是知識\n\n- x\n', encoding='utf-8')


def run(cwd, *args):
    r = subprocess.run([sys.executable, str(SCRIPT), *args], cwd=cwd, capture_output=True, text=True, encoding='utf-8')
    return r.returncode, r.stdout + r.stderr


results = []
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    (root / 'tasks').mkdir()
    (root / 'dashboard').mkdir()
    numbers = ('10', '3', '2.2', '2.1', '2', '1')
    (root / 'dashboard/task-summary.md').write_text(
        '# Tasks\n\n' + ''.join(f'| [[Task {n}]] | 2026-12-19 | 標題 {n} | ⬜ | — |\n' for n in numbers), encoding='utf-8')
    task(root, '1', new='- 一\n- 二\n  - 二之一', nots='- 三')
    task(root, '2', new='#### 甲\n\n- 內容\n- ✅ 第二項',
         merge='#### 乙\n\n- ✅ 已併進 [Topic B](obsidian://open?vault=W&file=b.md) 的 §3（2026-12-19）\n\n'
               '#### 丙 | 丁\n\n- ✅ 已寫進 [[Topic C]]')
    for n in ('2.1', '2.2', '10'):
        task(root, n, nots='#### 戊\n\n- x')
    task(root, '3')
    (root / 'tasks/Task 4 的草稿.md').write_text('## 6. 知識\n\n### 不算知識\n\n- x\n', encoding='utf-8')

    code, out = run(root)
    made = root / 'dashboard/task-knowledge.md'
    text = made.read_text(encoding='utf-8') if made.is_file() else ''
    rows = {m.group(1): m.group(0) for m in re.finditer(r'^\| \[\[(Task [\d.]+)\]\] .*$', text, re.M)}

    def case(name, ok, shown=None):
        results.append((name, ok, shown if shown is not None else text))

    case('rule 1 correct: the root of a workspace', code == 0 and '5 tasks' in out, out)
    case('rule 2 correct: the sequence of the rows, and no row for Task 3',
         list(rows) == ['Task 10', 'Task 2', 'Task 2.2', 'Task 2.1', 'Task 1'] and '| 標題 10 |' in rows['Task 10'])
    case('rule 3 correct: a title is a link', '[[Task 2#甲\\|甲]]' in rows.get('Task 2', ''))
    case('rule 3 correct: a | in a title', '[[Task 2#丙 丁\\|丙 \\| 丁]]' in rows.get('Task 2', ''))
    case('rule 3 exception: items with no ####', f'| [[Task 1#{NEW}\\|2 項]] | — | [[Task 1#{NOT}\\|1 項]] |' in rows.get('Task 1', ''))
    case('rule 4 correct: ✅, the topic and its section',
         '✅ [[Task 2#乙\\|乙]]<br>&emsp;→ [Topic B](obsidian://open?vault=W&file=b.md) §3<br>' in rows.get('Task 2', ''))
    case('rule 4 exception: no Markdown link', '✅ [[Task 2#丙 丁\\|丙 \\| 丁]] |' in rows.get('Task 2', ''))
    case('rule 4 incorrect: ✅ in the second item', '✅ [[Task 2#甲' not in text)

    code, out = run(root, '--out', 'other.md')
    case('rule 1 exception: --out', code == 0 and (root / 'other.md').read_text(encoding='utf-8') == text, out)
    code, out = run(root / 'dashboard')
    case('rule 1 incorrect: not the root',
         code == 1 and '[FAIL] rule 1: tasks is not there: run the script from the root of the workspace, or give '
                       '--tasks-dir and --summary' in out and not (root / 'dashboard/dashboard').exists(), out)

bad = 0
for name, ok, shown in results:
    print(f'{"[PASS]" if ok else "[FAIL]"} {name}')
    if not ok:
        bad += 1
        print(''.join(f'         {line}\n' for line in shown.splitlines()), end='')
print(f'{len(results) - bad} of {len(results)} cases passed')
sys.exit(1 if bad else 0)
