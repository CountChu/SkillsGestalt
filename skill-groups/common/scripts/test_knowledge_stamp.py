#!/usr/bin/env python3
"""Test knowledge_stamp.py: which changes of a task make its knowledge stale, and what `stamp` and `due` write.

  python3 test_knowledge_stamp.py

Every case prints one line, [PASS] or [FAIL]. It writes only into the temporary directory it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import knowledge_stamp as ks  # noqa: E402

T = ('# Task 1 - x\n\n**Status**：\n- 進行中——一\n\n## 1. 背景\n\n- 甲\n\n| a | b |\n| --- | --- |\n| 1 | 2 |\n\n## 2. 結論\n\n—\n\n'
     '## 3. 規劃\n\n- 乙\n\n## 4. 要做的\n\n- ⬜ Step 1 - 丙\n\n## 5. 驗證\n\n- 丁\n\n## 6. 知識\n\n### 不算知識\n\n—\n\n## 7. 日誌\n\n### 2026-12-22\n')
OLD = T.replace('## 7. 日誌', '## 8. 日誌').replace('## 6. 知識', '## 6. 與其他 task 的關係\n\n- 戊\n\n## 7. 知識')
S = ks.stamped(T, '2026-12-22 00:20')
O = ks.stamped(OLD, '2026-12-22 00:20')
results = []


def case(name, ok):
    results.append(ok)
    print(f'{"[PASS]" if ok else "[FAIL]"} {name}')


def kind(text):
    return ks.state(text)[0]


case('no stamp is never', ks.state(T) == ('never', ''))
case('the stamp is the first line of the chapter', '## 6. 知識\n\n- 更新：2026-12-22 00:20，內容 `' in S and '`\n\n### 不算知識\n' in S)
case('a stamped task is current', ks.state(S) == ('current', '2026-12-22 00:20'))
case('the earlier layout, with the knowledge in chapter 7', kind(O) == 'current')
case('a second stamp takes the place of the first', ks.stamped(S, '2026-12-23 09:00') == S.replace('2026-12-22 00:20', '2026-12-23 09:00'))
for n, a, b in (('1. 背景', '- 甲', '- 甲甲'), ('2. 結論', '結論\n\n—', '結論\n\n- 好'), ('3. 規劃', '- 乙', '- 己'),
                ('4. 要做的', '- 丙', '- 庚'), ('5. 驗證', '- 丁', '- 辛')):
    case(f'a change of {n} is stale', S.replace(a, b, 1) != S and kind(S.replace(a, b, 1)) == 'stale')
for n, a, b in (('the Status', '進行中——一', '完成——二'), ('the knowledge', '不算知識\n\n—', '不算知識\n\n#### 壬\n\n- x'),
                ('the log', '### 2026-12-22\n', '### 2026-12-22\n\n- x\n'), ('a status icon', '⬜ Step 1', '✅ Step 1'),
                ('the spaces of a table', '| a | b |\n| --- | --- |', '| a   | b |\n| ----- | :-: |'),
                ('an HTML comment', '- 甲\n', '- 甲\n<!-- x -->\n')):
    case(f'a change of {n} is not stale', S.replace(a, b, 1) != S and kind(S.replace(a, b, 1)) == 'current')
case('a change of the chapter 與其他 task 的關係 is not stale', kind(O.replace('- 戊', '- 癸')) == 'current')
case('a stamp that is not the first line does not count', kind(S.replace('## 6. 知識\n\n', '## 6. 知識\n\n- x\n')) == 'never')
case('a task with no chapter 知識 gets no stamp', ks.stamped('# Task 1 - x\n', '2026-12-22 00:20') is None)

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    (root / 'tasks').mkdir()
    (root / 'dashboard').mkdir()
    icons = {'1': '✅', '2': '⬜', '3': '⬜', '4': '✅'}
    (root / 'dashboard/task-summary.md').write_text(
        ''.join(f'| [[Task {n}]] | 2026-12-22 | 標題 {n} | {i} | — |\n' for n, i in icons.items()), encoding='utf-8')
    for n, text in (('1', T), ('2', T), ('3', S.replace('- 甲', '- 改')), ('4', S)):
        (root / f'tasks/Task {n}.md').write_text(text, encoding='utf-8', newline='\r\n' if n == '1' else '\n')

    def run(*args):
        r = subprocess.run([sys.executable, str(HERE / 'knowledge_stamp.py'), *args], cwd=root, capture_output=True, text=True, encoding='utf-8')
        return r.returncode, r.stdout + r.stderr

    code, out = run('due')
    case('due lists a stale task, and a complete task with no stamp',
         code == 0 and [x.split('\t')[:2] for x in out.splitlines()[:-1]] == [['stale', 'Task 3'], ['never', 'Task 1']]
         and out.splitlines()[-1] == '1 stale, 1 complete and never examined')
    code, _ = run('stamp', 'tasks/Task 1.md')
    raw = (root / 'tasks/Task 1.md').read_bytes()
    case('stamp keeps CRLF, and state is then current', code == 0 and raw.count(b'\n') == raw.count(b'\r\n')
         and run('state', 'tasks/Task 1.md')[1].startswith('current '))
    case('a path that is not there', run('state', 'tasks/Task 9.md')[0] == 1)

print(f'{sum(results)} of {len(results)} cases passed')
sys.exit(0 if all(results) else 1)
