#!/usr/bin/env python3
"""Test check_chores.py against the correct and incorrect examples of check_chores.md.

Each case makes a small workspace in a new temporary directory, with a file changed as an
example of the rule doc tells, runs check_chores.py on it, and compares the status line and the
detail line that the script gives with the lines that the case expects.

Run it after a change to check_chores.py or check_chores.md:

  python3 test_check_chores.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'check_chores.py'
PY = sys.executable

ALPHA = '''# alpha - 第一個 chore

**Status**：使用中——跑過一次。
**Started**：2026-11-01，原因。
**When**：每週一

## 1. 目的

- 見 [[alpha]]。

## 2. 何時要做

—

## 3. 怎麼做

1. 跑 `python {skillGroups.common}/scripts/check_chores.py`。

## 4. 驗證

—

## 5. 與其他 task、chore 的關係

—
'''
BETA = ALPHA.replace('# alpha - 第一個 chore', '# beta - 第二個 chore').replace('2026-11-01', '2026-11-05')
ROW_A = '| [[alpha]] | 2026-11-01 | 第一個 chore | 每週一 | 2026-11-03 | 🔁 |'
SUMMARY = f'''# Chores

| Chore | Started | Title | 何時要做 | 上次執行 | Status |
| --- | --- | --- | --- | --- | --- |
{ROW_A}

Status：🔁 使用中　⏸️ 暫停　⏹️ 停用。

## 執行紀錄

### alpha

#### 2026-11-03

- 跑過。

#### 2026-11-02

- 跑過。
'''
BASE = {'chores/alpha.md': ALPHA, 'dashboard/chore-summary.md': SUMMARY}
A, S = 'chores/alpha.md', 'dashboard/chore-summary.md'


def run(files, other=None):
    d = Path(tempfile.mkdtemp())
    for p, t in files.items():
        (d / p).parent.mkdir(parents=True, exist_ok=True)
        (d / p).write_text(t, encoding='utf-8')
    o = d / 'other'
    (o / 'chores').mkdir(parents=True)
    for n, t in (other or {}).items():
        (o / 'chores' / n).write_text(t, encoding='utf-8')
    (d / 'config.yaml').write_text(f'skillGroups:\n  common: skill-groups/common\nagencies:\n  Other: {o}\n', encoding='utf-8')
    r = subprocess.run([PY, str(SCRIPT), '--summary', str(d / S), '--chores-dir', str(d / 'chores'), '--vault', str(d)],
                       capture_output=True, text=True, encoding='utf-8')
    shutil.rmtree(d)
    return r.returncode, r.stdout


def edit(files, path, old, new):
    f = dict(files)
    assert f[path].count(old) >= 1, (path, old)
    f[path] = f[path].replace(old, new, 1)
    return f


TWO = edit({**BASE, 'chores/beta.md': BETA}, S, ROW_A, '| [[beta]] | 2026-11-05 | 第二個 chore | 每週一 | — | 🔁 |\n' + ROW_A)
TEXT_B = edit(BASE, S, ROW_A, ROW_A + '\n| beta | 2026-10-01 | 第二個 chore | 每週一 | — | 🔁 |')
cases = [
    (0, 'base', BASE, None, None, None),
    (1, 'incorrect', {**BASE, 'chores/my_chore.md': ALPHA}, None, '[FAIL] rule 1:', 'not a <name>.md file: my_chore.md'),
    (2, 'incorrect', edit(BASE, S, ROW_A, '| [[alpha]] | 2026-11-01 | 第一個 chore | 每週一 | 🔁 |'), None, '[FAIL] rule 2:',
     'row 1: [[alpha]] | 2026-11-01 | 第一個 chore | 每週一 | 🔁'),
    (3, 'incorrect', {**BASE, 'chores/beta.md': BETA}, None, '[FAIL] rule 3:', 'no row for the file beta.md'),
    (4, 'correct', TEXT_B, {'beta.md': BETA}, None, None),
    (4, 'incorrect', edit(BASE, S, ROW_A, ROW_A + '\n| gamma | 2026-10-01 | 第三個 chore | 每週一 | — | 🔁 |'), None, '[FAIL] rule 4:',
     'gamma: no agency of '),
    (5, 'correct', TWO, None, None, None),
    (5, 'incorrect', edit({**BASE, 'chores/beta.md': BETA}, S, ROW_A, ROW_A + '\n| [[beta]] | 2026-11-05 | 第二個 chore | 每週一 | — | 🔁 |'),
     None, '[FAIL] rule 5:', 'rows:     alpha, beta'),
    (6, 'incorrect', edit(BASE, A, '# alpha - 第一個 chore', '# beta - 第一個 chore'), None, '[FAIL] rule 6:', 'alpha.md opens with: # beta - 第一個 chore'),
    (7, 'incorrect', edit(BASE, S, '| 第一個 chore |', '| 第 1 個 chore |'), None, '[FAIL] rule 7:', 'alpha: row "第 1 個 chore", heading "第一個 chore"'),
    (8, 'incorrect', edit(BASE, A, '**When**：每週一\n', ''), None, '[FAIL] rule 8:', 'alpha: no When line'),
    (9, 'incorrect', edit(BASE, S, '| [[alpha]] | 2026-11-01 |', '| [[alpha]] | 2026-10-31 |'), None, '[FAIL] rule 9:', 'alpha: row 2026-10-31, file 2026-11-01'),
    (10, 'incorrect', edit(BASE, S, '| 每週一 |', '| 每週二 |'), None, '[FAIL] rule 10:', 'alpha: row "每週二", When "每週一"'),
    (11, 'incorrect', edit(BASE, S, '| 🔁 |', '| ⏸️ |'), None, '[FAIL] rule 11:', 'alpha: row ⏸️, Status "使用中"'),
    (12, 'incorrect', edit(BASE, S, 'Status：🔁 使用中　⏸️ 暫停　⏹️ 停用。\n\n', ''), None, '[FAIL] rule 12:', 'found: ## 執行紀錄'),
    (13, 'incorrect', edit(BASE, A, '- 見 [[alpha]]。', '- 見 [[nothing]]。'), None, '[FAIL] rule 13:', 'alpha: [[nothing]]'),
    (14, 'incorrect', edit(BASE, A, '## 3. 怎麼做\n\n1. 跑 `python {skillGroups.common}/scripts/check_chores.py`。\n\n## 4. 驗證\n\n—',
                           '## 4. 驗證\n\n—\n\n## 3. 怎麼做\n\n1. 跑 `python {skillGroups.common}/scripts/check_chores.py`。'), None, '[FAIL] rule 14:',
     "alpha: \"##\" chapters ['1. 目的', '2. 何時要做', '4. 驗證', '3. 怎麼做', '5. 與其他 task、chore 的關係'], expected ['1. 目的', '2. 何時要做', '3. 怎麼做', '4. 驗證', '5. 與其他 task、chore 的關係']"),
    (15, 'incorrect', edit(BASE, S, '#### 2026-11-03\n\n- 跑過。\n\n#### 2026-11-02', '#### 2026-11-02\n\n- 跑過。\n\n#### 2026-11-03'),
     None, '[FAIL] rule 15:', 'alpha: not one per day, newest first: 2026-11-02, 2026-11-03'),
    (16, 'incorrect', edit(BASE, S, '| 每週一 | 2026-11-03 |', '| 每週一 | 2026-11-02 |'), None, '[FAIL] rule 16:', 'alpha: row 2026-11-02, newest run 2026-11-03'),
    (17, 'incorrect', edit(BASE, A, '{skillGroups.common}/scripts', 'skill-groups/common/scripts'), None, '[FAIL] rule 17:',
     'alpha: skill-groups/common/scripts/check_chores.py - write it as {skillGroups.X}/..., in a skill group'),
    (18, 'incorrect', TEXT_B, {'beta.md': BETA.replace('**When**：每週一\n', '**When**：每週一\n**Private**：只有 Other 做。\n')}, '[FAIL] rule 18:', 'beta: '),
    (19, 'correct', edit(BASE, A, '## 2. 何時要做\n\n—', '## 2. 何時要做\n\n5. 只 commit 本 agency 自己的檔。'), None, None, None),
    (19, 'incorrect', edit(BASE, A, '## 2. 何時要做\n\n—', '## 2. 何時要做\n\n5. 只提交本 agency 自己的檔。'), None, '[FAIL] rule 19:', 'alpha: L13 提交→commit'),
    (20, 'incorrect', {**BASE, 'chores/alpha-tw.md': ALPHA}, None, '[FAIL] rule 20:',
     'alpha-tw.md: a chore file has no TW twin - remove it, and write the chore file in Traditional Chinese'),
]

bad = 0
for rule, name, files, other, want, detail in cases:
    code, out = run(files, other)
    lines = out.split('\n')
    if want is None:
        ok = code == 0 and '[FAIL]' not in out
    else:
        at = [k for k, l in enumerate(lines) if l.startswith(want)]
        ok = bool(at) and any(l.strip().startswith(detail) for l in lines[at[0] + 1:at[0] + 15]) and code == 1
    print(f'{"[PASS]" if ok else "[FAIL]"} rule {rule} {name}')
    if not ok:
        bad += 1
        print('\n'.join('     ' + l for l in lines if l.startswith(('[FAIL]', '  ', 'verdict'))))
print(f'{len(cases) - bad} of {len(cases)} cases passed')
sys.exit(1 if bad else 0)
