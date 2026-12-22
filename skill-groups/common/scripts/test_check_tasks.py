#!/usr/bin/env python3
"""Test check_tasks.py against the correct and incorrect examples of check_tasks.md.

Each case makes a small workspace in a new temporary directory, with a file changed as an
example of the rule doc tells, runs check_tasks.py on it, and compares the status line and the
detail line that the script gives with the lines that the case expects.

Run it after a change to check_tasks.py or check_tasks.md:

  python3 test_check_tasks.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):  # a Windows console or pipe can be cp1252: print the Chinese text of a failure
    if hasattr(_stream, 'reconfigure'):
        _stream.reconfigure(encoding='utf-8')

SCRIPT = Path(__file__).resolve().parent / 'check_tasks.py'
PY = sys.executable


def task(n, title, status, raised, deps='- —', related='- —', days=None, extra=''):
    days = days or [(raised, None)]
    log = ''
    for d, body in days:
        log += f'### {d}\n\n' + (body or f'#### 當天摘要\n\n- 提出\n  - 開了 task。\n\n#### 當天成果\n\n- 狀態：{status}\n') + '\n'
    return f'''# Task {n} - {title}

**Status**：
- {status}

**Goal**：
- 一個結果。

**Raised**：
- {raised}，原因。

**Depends on**：
{deps}

**Related**：
{related}

## 1. 背景

{extra or '—'}

### 白話說明

這是一個例子。
一句話：一個例子。

## 2. 結論

—

## 3. 規劃

—

## 4. 要做的

—

## 5. 驗證

—

## 6. 知識

—

## 7. 日誌

{log}'''


LAST2 = '#### 提出\n\n- 開了 task。\n'


def base():
    return {
        'tasks/Task 1.md': task(1, '第一個', '完成——做好了。', '2026-11-01'),
        'tasks/Task 2.md': task(2, '第二個', '進行中——Step 1 完成。', '2026-11-02', deps='- [[Task 1]]',
                                days=[('2026-11-02', LAST2)]),
        'tasks/Task 2.1.md': task('2.1', '子項', '尚未開始——還沒做。', '2026-11-02', days=[('2026-11-02', LAST2)]),
        'dashboard/task-summary.md': SUMMARY,
    }


SUMMARY = '''# Tasks

## 1. 正在進行的

**表 1：正在進行的 task**

| Task | Title | Status | Depends on |
| --- | --- | --- | --- |
| [[Task 2]] | 第二個 | 🔄 | [[Task 1]] ✅ |

## 2. 尚未完成的

**表 2.1：工作**

| Task | Title | Status | Depends on |
| --- | --- | --- | --- |
| [[Task 2]] | 第二個 | 🔄 | [[Task 1]] ✅ |
| └─ [[Task 2.1]] | 子項 | ⬜ | — |

## 3. 所有 Task

**表 3：所有 task**

| Task | Raised | Title | Status | Depends on |
| --- | --- | --- | --- | --- |
| [[Task 2]] | 2026-11-02 | 第二個 | 🔄 | [[Task 1]] ✅ |
| └─ [[Task 2.1]] | 2026-11-02 | 子項 | ⬜ | — |
| [[Task 1]] | 2026-11-01 | 第一個 | ✅ | — |

## 4. 圖例

Status：⬜ 尚未開始　🔄 進行中　⏸ 等待中　✅ 完成　⊘ 取消。
'''


def run(files):
    d = Path(tempfile.mkdtemp())
    for p, t in files.items():
        (d / p).parent.mkdir(parents=True, exist_ok=True)
        (d / p).write_text(t, encoding='utf-8')
    cfg = d / 'obsidian.json'
    cfg.write_text(json.dumps({'vaults': {}}), encoding='utf-8')
    r = subprocess.run([PY, str(SCRIPT), '--summary', str(d / 'dashboard/task-summary.md'), '--tasks-dir', str(d / 'tasks'),
                        '--vault', str(d), '--obsidian-config', str(cfg)], capture_output=True, text=True, encoding='utf-8')
    shutil.rmtree(d, ignore_errors=True)
    return r.returncode, r.stdout


def run_git(files, new_name, new_text):
    d = Path(tempfile.mkdtemp())
    for p, t in files.items():
        (d / p).parent.mkdir(parents=True, exist_ok=True)
        (d / p).write_text(t, encoding='utf-8')
    g = lambda *a: subprocess.run(['git', '-C', str(d), *a], capture_output=True, check=True)
    g('init', '-q'); g('add', '.'); g('-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-qm', 'a', '--no-verify')
    a = g('rev-parse', 'HEAD').stdout.decode().strip()
    (d / 'tasks/Task 3.md').write_text(task(3, '別的 clone', '尚未開始——還沒做。', '2026-11-03'), encoding='utf-8')
    g('add', '.'); g('-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-qm', 'b', '--no-verify')
    g('update-ref', 'refs/remotes/origin/main', 'HEAD'); g('reset', '-q', '--hard', a)
    (d / 'tasks' / new_name).write_text(new_text, encoding='utf-8')
    cfg = d / 'obsidian.json'
    cfg.write_text(json.dumps({'vaults': {}}), encoding='utf-8')
    r = subprocess.run([PY, str(SCRIPT), '--summary', str(d / 'dashboard/task-summary.md'), '--tasks-dir', str(d / 'tasks'),
                        '--vault', str(d), '--obsidian-config', str(cfg)], capture_output=True, text=True, encoding='utf-8')
    shutil.rmtree(d, ignore_errors=True)
    return r.returncode, r.stdout


def edit(files, path, old, new):
    f = dict(files)
    assert f[path].count(old) >= 1, (path, old)
    f[path] = f[path].replace(old, new, 1)
    return f


def renumber_three(files):
    """Task 1 and Task 3, the 空號 line given by the caller."""
    f = {k: v for k, v in files.items() if k != 'tasks/Task 2.md' and k != 'tasks/Task 2.1.md'}
    f['tasks/Task 3.md'] = task(3, '第三個', '完成——做好了。', '2026-11-03')
    s = SUMMARY
    s = s.replace('| [[Task 2]] | 第二個 | 🔄 | [[Task 1]] ✅ |\n\n## 2', '\n## 2')
    s = re.sub(r'\*\*表 2\.1：工作\*\*\n\n.*?\n\n## 3', '## 3', s, flags=re.S)
    s = s.replace('| [[Task 2]] | 2026-11-02 | 第二個 | 🔄 | [[Task 1]] ✅ |\n| └─ [[Task 2.1]] | 2026-11-02 | 子項 | ⬜ | — |\n',
                  '| [[Task 3]] | 2026-11-03 | 第三個 | ✅ | — |\n')
    s = s.replace('## 2. 尚未完成的\n\n## 3', '## 2. 尚未完成的\n\n## 3')
    f['dashboard/task-summary.md'] = s
    return f


B = base()
ROW2 = '| [[Task 2]] | 2026-11-02 | 第二個 | 🔄 | [[Task 1]] ✅ |'
T2 = 'tasks/Task 2.md'
SUM = 'dashboard/task-summary.md'
three = renumber_three(B)
three_gap = edit(three, SUM, '⊘ 取消。\n', '⊘ 取消。\n\n空號：2。\n空號是移出本 workspace 的 task 留下的號碼，不再使用。\n')
# Task 2.1 waits for a different person: ⏸ in table 2 and table 3, not in table 1
T21 = 'tasks/Task 2.1.md'
WAIT = '等待中——等 PM：新版韌體何時支援這個功能。'
wait = edit(edit(edit(B, T21, '- 尚未開始——還沒做。', '- ' + WAIT), SUM, '| └─ [[Task 2.1]] | 子項 | ⬜ | — |', '| └─ [[Task 2.1]] | 子項 | ⏸ | — |'),
            SUM, '| └─ [[Task 2.1]] | 2026-11-02 | 子項 | ⬜ | — |', '| └─ [[Task 2.1]] | 2026-11-02 | 子項 | ⏸ | — |')

# 6. 知識 in the format of 2026-12-10: a new topic in a section of its own (rules 29 and 31)
KN = '## 6. 知識\n\n### 適合寫成新 topic\n\n#### Git Hooks\n\n'

cases = [
    # rule, name, files, expected status line, expected detail (or None)
    (0, 'base', B, None, None),
    (1, 'correct', three_gap, None, None),
    (1, 'incorrect', three, '[FAIL] rule 1:', 'tasks with no file, not on the 空號 line: 2'),
    (2, 'incorrect',
        edit(B, SUM, ROW2 + '\n| └─ [[Task 2.1]] | 2026-11-02 | 子項 | ⬜ | — |\n| [[Task 1]] | 2026-11-01 | 第一個 | ✅ | — |',
             '| [[Task 1]] | 2026-11-01 | 第一個 | ✅ | — |\n' + ROW2 + '\n| └─ [[Task 2.1]] | 2026-11-02 | 子項 | ⬜ | — |'),
        '[FAIL] rule 2: one row per file', 'rows:  1, 2, 2.1'),
    (4, 'incorrect', edit(B, T2, '# Task 2 - 第二個', '# Task 3 - 第二個'), '[FAIL] rule 4:', 'Task 2.md opens with: # Task 3 - 第二個'),
    (5, 'incorrect', edit(B, SUM, '| 2026-11-02 | 第二個 |', '| 2026-11-02 | 第 2 個 |'), '[FAIL] rule 5:', 'Task 2: row "第 2 個", heading "第二個"'),
    (6, 'incorrect', edit(B, T2, '- 進行中——Step 1 完成。\n', '- 進行中——Step 1 完成。\n- 下一步是 Step 2。\n'), '[FAIL] rule 6:', 'Task 2: the Status list has 2 items, not one'),
    (7, 'incorrect', edit(B, SUM, '| [[Task 2]] | 2026-11-02 |', '| [[Task 2]] | 2026-11-03 |'), '[FAIL] rule 7:', 'Task 2: row 2026-11-03, file 2026-11-02'),
    (8, 'incorrect', edit(B, SUM, '| 2026-11-02 | 第二個 | 🔄 |', '| 2026-11-02 | 第二個 | ⬜ |'), '[FAIL] rule 8:', 'Task 2: row ⬜, Status "進行中"'),
    (9, 'incorrect', edit(B, SUM, '## 4. 圖例\n\n', '## 4. 圖例\n\n空號：2。\n\n'), '[FAIL] rule 9:', 'found: 空號：2。'),
    (9, 'incorrect: the earlier legend, with no 等待中', edit(B, SUM, '　⏸ 等待中', ''), '[FAIL] rule 9:', 'the legend has no "⏸ 等待中": add it'),
    (8, 'correct: a task that waits', wait, None, None),
    (8, 'incorrect: 等待中 with 🔄', edit(wait, SUM, '| └─ [[Task 2.1]] | 2026-11-02 | 子項 | ⏸ | — |', '| └─ [[Task 2.1]] | 2026-11-02 | 子項 | 🔄 | — |'),
     '[FAIL] rule 8:', 'Task 2.1: row 🔄, Status "等待中"'),
    (18, 'incorrect: a task that waits is not in table 2', edit(wait, SUM, '| └─ [[Task 2.1]] | 子項 | ⏸ | — |\n', ''),
     '[FAIL] rule 18:', 'table 2 has 1 rows, table 3 gives 2'),
    (18, 'incorrect: a task that waits is in table 1', edit(wait, SUM, '| [[Task 2]] | 第二個 | 🔄 | [[Task 1]] ✅ |\n\n## 2',
                                                            '| [[Task 2]] | 第二個 | 🔄 | [[Task 1]] ✅ |\n| └─ [[Task 2.1]] | 子項 | ⏸ | — |\n\n## 2'),
     '[FAIL] rule 18:', 'table 1 has 2 rows, table 3 gives 1'),
    (26, 'incorrect: 等待中 with no 等 <who>：<what>', edit(wait, T21, WAIT, '等待中——PM 還沒回。'), '[FAIL] rule 26:',
     'Task 2.1: the Status item is "等待中——PM 還沒回。": write "等待中——等 <who>：<what>"'),
    (26, 'incorrect: 等待中 with no <what>', edit(wait, T21, WAIT, '等待中——等 PM：'), '[FAIL] rule 26:',
     'Task 2.1: the Status item is "等待中——等 PM：": write "等待中——等 <who>：<what>"'),
    (30, 'incorrect: a task that waits, with no section', edit(wait, T21, '### 白話說明\n\n這是一個例子。\n一句話：一個例子。\n\n', ''), '[FAIL] rule 30:',
     'Task 2.1: 1. 背景 does not end with "### 白話說明": add it, as Task-tmp.md shows'),
    (10, 'incorrect', edit(B, T2, '## 1. 背景\n\n—', '## 1. 背景\n\n- 見 [[Task 9]]。'), '[FAIL] rule 10:', 'Task 2: [[Task 9]]'),
    (10, 'correct: a path that a snapshot leaves out',
     edit(B, T2, '## 1. 背景\n\n—', '## 1. 背景\n\n- 見 [README](../skill-groups/archived/README.md)。'), None, None),
    (10, 'incorrect: the left-out path is here',
     {**edit(B, T2, '## 1. 背景\n\n—', '## 1. 背景\n\n- 見 [README](../skill-groups/archived/README.md)。'),
      'skill-groups/archived/other.md': 'x\n'}, '[FAIL] rule 10:', 'Task 2: ../skill-groups/archived/README.md'),
    (30, 'correct', B, '[PASS] rule 30:', None),
    (30, 'correct: a complete task with no section', edit(B, 'tasks/Task 1.md', '### 白話說明\n\n這是一個例子。\n一句話：一個例子。\n\n', ''), '[PASS] rule 30:', None),
    (30, 'incorrect: no section', edit(B, T2, '### 白話說明\n\n這是一個例子。\n一句話：一個例子。\n\n', ''), '[FAIL] rule 30:',
     'Task 2: 1. 背景 does not end with "### 白話說明": add it, as Task-tmp.md shows'),
    (30, 'incorrect: no summary', edit(B, T2, '一句話：一個例子。', '以上。'), '[FAIL] rule 30:',
     'Task 2: line 25 - the last line of "### 白話說明" does not start with 一句話：: add the summary in one sentence'),
    (11, 'incorrect', edit(B, T2, '- [[Task 1]]\n', '- [[Task 1]] 先做完\n'), '[FAIL] rule 11:', 'Task 2: [[Task 1]] 先做完'),
    (12, 'incorrect', edit(B, SUM, ROW2, '| [[Task 2]] | 2026-11-02 | 第二個 | 🔄 | — |'), '[FAIL] rule 12:', "Task 2: row —, file ['1']"),
    (13, 'incorrect', edit(edit(B, 'tasks/Task 1.md', '**Depends on**：\n- —', '**Depends on**：\n- [[Task 2]]'),
                           SUM, '| [[Task 1]] | 2026-11-01 | 第一個 | ✅ | — |', '| [[Task 1]] | 2026-11-01 | 第一個 | ✅ | [[Task 2]] 🔄 |'),
     '[FAIL] rule 13:', 'a loop: Task 2 -> Task 1 -> Task 2'),
    (14, 'incorrect', edit(B, SUM, ROW2, '| [[Task 2]] | 2026-11-02 | 第二個 | 🔄 | [[Task 1]] 🔄 |'), '[FAIL] rule 14:', 'Task 2: shows Task 1 as 🔄, which is now ✅'),
    (15, 'incorrect', edit(B, T2, '### 2026-11-02\n', '### 2026-11-03\n\n' + '#### 當天摘要\n\n- 提出\n  - 開了 task。\n\n#### 當天成果\n\n- 狀態：進行中——Step 1 完成。\n\n### 2026-11-02\n'),
     '[FAIL] rule 15:', 'Task 2: not one per day, oldest first: 2026-11-03, 2026-11-02'),
    (16, 'incorrect', edit(B, T2, '## 5. 驗證\n\n—\n\n## 6. 知識\n\n—', '## 6. 知識\n\n—\n\n## 5. 驗證\n\n—'), '[FAIL] rule 16:',
     "Task 2: \"##\" chapters ['1. 背景', '2. 結論', '3. 規劃', '4. 要做的', '6. 知識', '5. 驗證', '7. 日誌'], expected ['1. 背景', '2. 結論', '3. 規劃', '4. 要做的', '5. 驗證', '6. 知識', '7. 日誌'] (Task-tmp.md) or the earlier ['1. 背景', '2. 結論', '3. 過程', '4. 要做的', '5. 驗證', '6. 與其他 task 的關係', '7. 知識', '8. 日誌']"),
    (17, 'correct', edit(B, T2, '## 1. 背景\n\n—', '## 1. 背景\n\n- 從 Task-tmp.md 這份 template 做出檔案。'), None, None),
    (17, 'incorrect', edit(B, T2, '## 1. 背景\n\n—', '## 1. 背景\n\n- 從 Task-tmp.md 這份範本做出檔案。'), '[FAIL] rule 17:', 'Task 2: L20 範本→template'),
    (18, 'incorrect', edit(B, SUM, '| --- | --- | --- | --- |\n| [[Task 2]] | 第二個 | 🔄 | [[Task 1]] ✅ |\n\n## 2', '| --- | --- | --- | --- |\n\n## 2'),
     '[FAIL] rule 18:', 'table 1 has 0 rows, table 3 gives 1'),
    (19, 'correct', edit(B, T2, '**Related**：\n- —', '**Related**：\n\n| Task | Reason |\n| --- | --- |\n| [[Task 1]] - 第一個 | 它先做好資料。 |'), None, None),
    (19, 'incorrect', edit(B, T2, '**Related**：\n- —', '**Related**：\n\n| Task | Reason |\n| --- | --- |\n| [[Task 1]] - 第 1 個 | 它先做好資料。 |'),
     '[FAIL] rule 19:', 'Task 2: Related gives Task 1 the title "第 1 個", table 3 "第一個"'),
    (20, 'incorrect', edit(B, SUM, '## 3. 所有 Task', '## 3. 所有的 Task'), '[FAIL] rule 20:',
     'the "##" headings are "## 1. 正在進行的", "## 2. 尚未完成的", "## 3. 所有的 Task", "## 4. 圖例", not "## 1. 正在進行的", "## 2. 尚未完成的", "## 3. 所有 Task", "## 4. 圖例"'),
    (21, 'incorrect', edit(B, T2, '### 2026-11-02\n\n#### 提出', '### 2026-11-02\n\n#### 提出\n\n- 開了 task。\n\n### 2026-11-03\n\n#### 提出'),
     '[FAIL] rule 21:', 'Task 2: 2026-11-02 has the topics 提出, not only 當天摘要 and 當天成果'),
    (22, 'correct', edit(B, T2, '## 4. 要做的\n\n—', '## 4. 要做的\n\n- ⬜ Step 2 - 寫 rule doc。'), None, None),
    (22, 'incorrect', edit(B, T2, '## 4. 要做的\n\n—', '## 4. 要做的\n\n- [ ] Step 2 - 寫 rule doc。'), '[FAIL] rule 22:',
     'Task 2: line 37 starts its list item with a check box: - [ ] Step 2 - 寫 rule doc。'),
    (1, 'incorrect twin', {**B, 'tasks/Task 1-tw.md': 'x'}, '[FAIL] rule 1:', 'not a Task N.md file: Task 1-tw.md'),
    (23, 'correct', ('git', 'Task 4.md', task(4, '新的', '尚未開始——還沒做。', '2026-11-04')), '[PASS] rule 23:', None),
    (23, 'incorrect', ('git', 'Task 3.md', task(3, '新的', '尚未開始——還沒做。', '2026-11-04')), '[FAIL] rule 23:',
     'Task 3: a new task, and the largest number at HEAD or on origin/main is 3: give it the number 4 or more'),
    (24, 'correct', edit(B, SUM, '⊘ 取消。\n', '⊘ 取消。\n\n空號：3。\n空號是移出本 workspace 的 task 留下的號碼，不再使用。\n'), '[PASS] rule 24:', None),
    (24, 'incorrect', edit(B, SUM, '⊘ 取消。\n', '⊘ 取消。\n\n空號：3。\n'), '[FAIL] rule 24:',
     'the 空號 line is not followed by a sentence: write that the tasks moved to a different workspace'),
    (25, 'incorrect', edit(B, T2, '- 一個結果。', '- {GOAL}'), '[FAIL] rule 25:', 'Task 2: line 7 - {GOAL}: replace it with its value'),
    (25, 'incorrect date', edit(B, T2, '- 2026-11-02，原因。', '- {YYYY-MM-DD}，原因。'), '[FAIL] rule 25:', 'Task 2: line 10 - {YYYY-MM-DD}: replace it with its value'),
    (26, 'incorrect', edit(B, T2, '- 進行中——Step 1 完成。', '- 進行中——'), '[FAIL] rule 26:',
     'Task 2: the Status item is "進行中——": write the state of the work after ——'),
    (27, 'correct', edit(B, T2, '## 3. 規劃\n\n—', '## 3. 規劃\n\n- 已有 3 個 commit，2026-11-13 之後沒有 commit 含它。'), None, None),
    (27, 'incorrect', edit(B, T2, '## 3. 規劃\n\n—', '## 3. 規劃\n\n- 已有 3 個 commit（2026-11-02）。'), '[FAIL] rule 27:',
     'Task 2: line 33 - "（2026-11-02）": remove it, the log gives the date'),
    (27, 'incorrect heading', edit(B, T2, '#### 提出', '#### 提出（2026-11-02）'), '[FAIL] rule 27:',
     'Task 2: line 51 - a date in a heading: remove it, the day section gives the date'),
    (28, 'correct', edit(B, T2, '## 1. 背景\n\n—', '## 1. 背景\n\n**表 1：資料**\n\n| a | b |\n| --- | --- |\n| 1 | 2 |'), None, None),
    (28, 'incorrect', edit(B, T2, '## 1. 背景\n\n—', '## 1. 背景\n\n| a | b |\n| --- | --- |\n| 1 | 2 |'), '[FAIL] rule 28:',
     'Task 2: line 20 - no "**表 1：<name>**" line before the table'),
    (28, 'incorrect number', edit(B, T2, '## 1. 背景\n\n—', '## 1. 背景\n\n**表 2：資料**\n\n| a | b |\n| --- | --- |\n| 1 | 2 |'), '[FAIL] rule 28:',
     'Task 2: line 22 - 表 2, where 表 1 or 表 1.1 comes next'),
    (28, 'correct: sub tables', edit(B, T2, '## 1. 背景\n\n—', '## 1. 背景\n\n**表 1.1：資料**\n\n| a | b |\n| --- | --- |\n| 1 | 2 |\n\n**表 1.2：資料**\n\n| a | b |\n| --- | --- |\n| 1 | 2 |\n\n**表 2：資料**\n\n| a | b |\n| --- | --- |\n| 1 | 2 |'), None, None),
    (28, 'incorrect: a sub table number', edit(B, T2, '## 1. 背景\n\n—', '## 1. 背景\n\n**表 1.1：資料**\n\n| a | b |\n| --- | --- |\n| 1 | 2 |\n\n**表 1.3：資料**\n\n| a | b |\n| --- | --- |\n| 1 | 2 |'), '[FAIL] rule 28:',
     'Task 2: line 28 - 表 1.3, where 表 2 or 表 2.1 or 表 1.2 comes next'),
    (28, 'incorrect indent', edit(B, T2, '## 1. 背景\n\n—', '## 1. 背景\n\n- 資料：\n\n  **表 1：資料**\n\n  | a | b |\n  | --- | --- |\n  | 1 | 2 |'), '[FAIL] rule 28:',
     'Task 2: line 24 - the table is indented: start it at the left margin'),
    (29, 'correct', edit(B, T2, '## 6. 知識\n\n—', KN + '- ✅ 已寫進 [[Task 1]]'), None, None),
    (29, 'incorrect', edit(B, T2, '## 6. 知識\n\n—', KN + '- ✅ 已寫進 Git Hooks'), '[FAIL] rule 29:',
     'Task 2: line 49 - ✅ with no link: add the link to the topic'),
    (31, 'correct', edit(B, T2, '## 6. 知識\n\n—', KN + '- 定義：\n  - hook 是 git 在 commit 前後跑的程式。'), None, None),
    (31, 'correct: a complete task in the format before 2026-12-10', edit(B, 'tasks/Task 1.md', '## 6. 知識\n\n—',
     '## 6. 知識\n\n### 適合寫成新 topic\n\n- 題名：Git Hooks。'), None, None),
    (31, 'incorrect: a title item', edit(B, T2, '## 6. 知識\n\n—', '## 6. 知識\n\n### 適合寫成新 topic\n\n- 題名：Git Hooks。'),
     '[FAIL] rule 31:', 'Task 2: line 47 - an item of 適合寫成新 topic before its first "#### <Title>" section: '
     'put each topic or matter in a section of its own, as task-rules.md tells'),
    (31, 'correct: the stamp on the first line', edit(B, T2, '## 6. 知識\n\n—', '## 6. 知識\n\n- 更新：2026-12-22 00:20，內容 `d1f4ea9e7cd6`\n\n—'), None, None),
    (31, 'incorrect: a stamp with no fingerprint', edit(B, T2, '## 6. 知識\n\n—', '## 6. 知識\n\n- 更新：2026-12-22 00:20'),
     '[FAIL] rule 31:', 'Task 2: line 45 - an item before the three "###" sections: '
     'put each topic or matter in a section of its own, as task-rules.md tells'),
    (31, 'incorrect: an item before the three sections', edit(B, T2, '## 6. 知識\n\n—', '## 6. 知識\n\n- hook 是 git 的程式。'),
     '[FAIL] rule 31:', 'Task 2: line 45 - an item before the three "###" sections: '
     'put each topic or matter in a section of its own, as task-rules.md tells'),
    (31, 'correct: a matter of 不算知識 in a section', edit(B, T2, '## 6. 知識\n\n—',
     '## 6. 知識\n\n### 不算知識\n\n#### 一個檔的路徑\n\n- `tmp/a.txt` 只給這次用。'), None, None),
    (31, 'incorrect: an item of 不算知識 before its first section', edit(B, T2, '## 6. 知識\n\n—',
     '## 6. 知識\n\n### 不算知識\n\n- `tmp/a.txt` 只給這次用。'),
     '[FAIL] rule 31:', 'Task 2: line 47 - an item of 不算知識 before its first "#### <Title>" section: '
     'put each topic or matter in a section of its own, as task-rules.md tells'),
]

bad = 0
for rule, name, files, want, detail in cases:
    code, out = run_git(B, files[1], files[2]) if isinstance(files, tuple) else run(files)
    lines = out.split('\n')
    if want and want.startswith('[PASS]'):
        ok = any(l.startswith(want) for l in lines)
    elif want is None:
        ok = code == 0 and '[FAIL]' not in out and '[WARN]' not in out
    else:
        at = [k for k, l in enumerate(lines) if l.startswith(want)]
        ok = bool(at) and (detail is None or any(l.strip() == detail for l in lines[at[0] + 1:at[0] + 15]))
        ok = ok and (code == 1) == want.startswith('[FAIL]')
    print(f'{"[PASS]" if ok else "[FAIL]"} rule {rule} {name}')
    if not ok:
        bad += 1
        print('\n'.join('     ' + l for l in lines if l.startswith(('[FAIL]', '[WARN]', '  ', 'verdict'))))
# rule 17 on the templates: the templates of the common skill group, when the group is in the workspace
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_tasks as ct  # noqa: E402
common = Path(__file__).resolve().parents[1]
extra = [
    ('templates are read when the common skill group is in the workspace',
     set(ct.templates_here(ct.TASK_TEMPLATES, common.parents[1])) == set(ct.TASK_TEMPLATES)),
    ('templates are not read when the common skill group is outside the workspace, as in a Forge',
     ct.templates_here(ct.TASK_TEMPLATES, Path(tempfile.mkdtemp())) == {}),
    ('a template that writes a flagged rendering is found',
     any('templates/Task-tmp.md: L3 範本→template' in f for f in
         ct.renderings({'templates/Task-tmp.md': ['# Task', '', '從這份範本做出檔案。']}, ['templates/Task-tmp.md'], '{}'))),
]
for name, ok in extra:
    print(f'{"[PASS]" if ok else "[FAIL]"} rule 17 {name}')
    bad += 0 if ok else 1
print(f'{len(cases) + len(extra) - bad} of {len(cases) + len(extra)} cases passed')
sys.exit(1 if bad else 0)
