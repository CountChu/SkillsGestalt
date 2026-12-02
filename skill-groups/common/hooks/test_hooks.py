#!/usr/bin/env python3
"""Test the git hooks and commit_own.py against the correct and incorrect examples of hooks.md and commit_own.md.

The test clones the workspace into a new temporary directory, on the work branch, with the same
folder name. It copies config.yaml and config.local.yaml, links .venv (on Windows with a junction,
which needs no privilege), and copies hooks/ and scripts/ of the common skill group from the
working tree, so that the test examines the files that you changed and did not commit. It puts
three small task files and their summary into zz-tasks/ and dashboard/zz-task-summary.md, and sets
tasksDir and taskSummary to them, so that check_tasks.py at each commit does not read all the tasks
of the workspace. Then it sets core.hooksPath and makes each commit of the examples in the clone.
Each case starts again from the same commit.

The cases take their files from the clone: the first two small task files, the first chore file,
task-rules.md, glossary.md and the small task summary. They do not need a given task.

Run it after a change to hooks.py, the hook files, commit_own.py, hooks.md or commit_own.md:

  python3 test_hooks.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the first lines that git gave.
When every case passes, the test writes its key, HEAD and the files of hooks/ and scripts/, into test_hooks.pass in
the git directory; rule 16 then does not run it again at a commit with the same key.
It needs git on the PATH and the .venv of the workspace, and it writes only into the temporary
directory that it makes. When the common skill group is not in this workspace, as in a Forge, the
hooks are not this workspace's: the test prints [SKIP] and does nothing.
Exit status: 0 every case passed, or the test did not apply; 1 a case failed.
"""
import json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

import yaml

HOOKS = Path(__file__).resolve().parent
ROOT = Path(subprocess.run(['git', '-C', str(HOOKS), 'rev-parse', '--show-toplevel'],
                           capture_output=True, text=True, check=True).stdout.strip())
CONFIG = yaml.safe_load((ROOT / 'config.yaml').read_text(encoding='utf-8')) or {}
COMMON = (ROOT / CONFIG['skillGroups']['common']).resolve()
if COMMON / 'hooks' != HOOKS or not COMMON.is_relative_to(ROOT.resolve()):
    print(f'[SKIP] the common skill group is not in {ROOT}: its own workspace tests these hooks')
    sys.exit(0)
sys.path.insert(0, str(HOOKS))
import hooks as HOOKS_PY  # noqa: E402
# The key of this test, taken before it starts: when every case passes, it goes into the pass file, and rule 16
# then does not run the test again at a commit with the same HEAD and the same hooks/ and scripts/ (Task 191).
KEY = HOOKS_PY.hooks_test_key(ROOT)
WB = CONFIG['workBranch']
REL = COMMON.relative_to(ROOT.resolve()).as_posix()
BS = chr(92)

TOP = Path(tempfile.mkdtemp())
C = TOP / ROOT.name
PY = str(C / '.venv/bin/python')


def sh(*a, check=False):
    return subprocess.run(a, cwd=C, capture_output=True, text=True, encoding='utf-8', check=check)


def git(*a, **k):
    return sh('git', *a, **k)


def write(path, data):
    p = C / path; p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data) if isinstance(data, bytes) else p.write_text(data, encoding='utf-8', newline='\n')


def append(path, s='\n'):
    p = C / path; p.write_bytes(p.read_bytes() + s.encode())


# The tasks of the clone: three small task files and their summary, as in test_check_tasks.py, in place of
# the tasks of the workspace. Rule 10 runs check_tasks.py at most commits of the cases, and on all the task
# files of the workspace it takes some seconds each time (Task 191). The tasks of the workspace stay in the
# clone, so that the links of the chores to them still land on a file.
TASKS, SUM = 'zz-tasks', 'dashboard/zz-task-summary.md'


def small_task(n, title, status, raised, deps='- —'):
    return (f'# Task {n} - {title}\n\n**Status**：\n- {status}\n\n**Goal**：\n- 一個結果。\n\n**Raised**：\n'
            f'- {raised}，原因。\n\n**Depends on**：\n{deps}\n\n**Related**：\n- —\n\n## 1. 背景\n\n—\n\n'
            '### 白話說明\n\n這是一個例子。\n一句話：一個例子。\n\n## 2. 結論\n\n—\n\n## 3. 規劃\n\n—\n\n'
            '## 4. 要做的\n\n—\n\n## 5. 驗證\n\n—\n\n## 6. 知識\n\n—\n\n## 7. 日誌\n\n'
            f'### {raised}\n\n#### 當天摘要\n\n- 提出\n  - 開了 task。\n\n#### 當天成果\n\n- 狀態：{status}\n')


SMALL_SUMMARY = '''# Tasks

跨 session 的待辦工作，hook 的測試用。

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


def small_tasks():
    """Write the small tasks and their summary into the clone, set tasksDir and taskSummary in its
    config.shared.yaml, and make config.yaml and AGENTS.md again with gen_config.py."""
    for n, title, status, raised, deps in [(1, '第一個', '完成——做好了。', '2026-11-01', '- —'),
                                           (2, '第二個', '進行中——Step 1 完成。', '2026-11-02', '- [[Task 1]]'),
                                           ('2.1', '子項', '尚未開始——還沒做。', '2026-11-02', '- —')]:
        write(f'{TASKS}/Task {n}.md', small_task(n, title, status, raised, deps))
    write(SUM, SMALL_SUMMARY)
    p = C / 'config.shared.yaml'
    if p.is_file():
        p.write_text(p.read_text(encoding='utf-8').rstrip('\n') + f'\ntasksDir: {TASKS}\ntaskSummary: {SUM}\n',
                     encoding='utf-8', newline='\n')
        sh(sys.executable, f'{REL}/scripts/gen_config.py', check=True)


def setup():
    subprocess.run(['git', 'clone', '-q', '-b', WB, str(ROOT), str(C)], check=True, capture_output=True)
    for f in ('config.yaml', 'config.local.yaml'):
        if (ROOT / f).is_file():
            shutil.copy2(ROOT / f, C / f)
    try:
        (C / '.venv').symlink_to(ROOT / '.venv')
    except OSError:
        # Windows without the symlink privilege: a junction needs no privilege. Without it the hooks find a python
        # on the PATH, which can be a slow shim (pyenv-win: 1.4 s for each start), and each commit starts it 4 times.
        # shutil.rmtree removes a junction and does not go into it.
        if os.name == 'nt' and (ROOT / '.venv').is_dir():
            import _winapi
            try:
                _winapi.CreateJunction(str(ROOT / '.venv'), str(C / '.venv'))
            except OSError:
                pass
    for d in ('hooks', 'scripts'):
        shutil.copytree(COMMON / d, C / REL / d, dirs_exist_ok=True, ignore=shutil.ignore_patterns('__pycache__'))
    small_tasks()
    git('config', 'user.name', 't'); git('config', 'user.email', 't@t')
    git('add', '-A', REL, TASKS, SUM, 'config.shared.yaml', 'AGENTS.md', 'CLAUDE.md')
    git('commit', '-q', '--no-verify', '-m', 'the hooks and scripts of the working tree, and the small tasks')
    git('config', 'core.hooksPath', f'{REL}/hooks')
    return git('rev-parse', 'HEAD').stdout.strip()


try:
    BASE = setup()
except subprocess.CalledProcessError as e:
    print(f'[FAIL] the clone: {e.stderr}'); shutil.rmtree(TOP, ignore_errors=True); sys.exit(1)
PY = next((str(p) for p in (C / '.venv/bin/python', C / '.venv/Scripts/python.exe') if p.exists()), sys.executable)


def reset():
    git('checkout', '-q', '-f', WB); git('reset', '-q', '--hard', BASE); git('clean', '-qfd', '-e', '.venv')
    git('branch', '-q', '-D', 'main')


def head():
    return git('rev-parse', 'HEAD').stdout.strip()


def commit(*msgs, verify=True):
    return git('commit', '-q', *[x for m in msgs for x in ('-m', m)], *([] if verify else ['--no-verify']))


def number(name):
    m = re.fullmatch(r'Task (\d+(?:\.\d+)*)\.md', name)
    return tuple(int(x) for x in m.group(1).split('.')) if m else None


names = sorted((p.name for p in (C / TASKS).glob('Task *.md') if number(p.name)), key=number)
T, T2 = f'{TASKS}/{names[0]}', f'{TASKS}/{names[1]}'
N, N2 = names[0][5:-3], names[1][5:-3]
SUBJECT = f'task {N}: a test'
TABLE = '\n| a | b |\n| --- | --- |\n| 1 | 2 |\n'
CHORE = sorted((C / 'chores').glob('*.md'))[0]
R = f'{REL}/rules/task-rules.md'
G = f'{REL}/references/glossary.md'
FORGE = 'No Forge change: a test'
rows = []


def case(name, expect_commit, expect_text, fn, index_empty=False, before=None):
    """Do fn on the base commit, after the commit of before, and compare what git gives."""
    reset()
    if before:
        before()
    h0 = head()
    r = fn()
    out = (r.stdout or '') + (r.stderr or '')
    made = head() != h0
    ok = made == expect_commit and all(t in out for t in expect_text)
    if not expect_text:
        ok = ok and '[FAIL]' not in out and '[WARN]' not in out
    if index_empty:
        ok = ok and git('diff', '--cached', '--quiet').returncode == 0
    rows.append((name, ok, out))


def staged(path, text=None):
    """Change a file, stage it, and give the commit result for the message that follows."""
    append(path) if text is None else append(path, text)
    git('add', path)


# ---- hooks.md, rules 1 to 8
case('hooks 1 correct', True, [], lambda: (staged(T), commit(SUBJECT))[-1])
for name, subj in [('hooks 1 incorrect: no prefix', 'mods: task-band shows the full title'),
                   ('hooks 1 incorrect: two tasks', f'task {N}, task {N2}: back in table 2')]:
    case(name, False, ['[FAIL] rule 1: commit message L1 - the subject does not start with "task N: ", "task N.M: ", "chore <name>: " or "spike yymmdd.N: ": start it with the primary task'],
         lambda s=subj: (staged(T), commit(s))[-1])
case('hooks 1 incorrect: no task file', False, [f'[FAIL] rule 1: commit message L1 - {TASKS}/Task 99999.md is not in the index'],
     lambda: (staged(T), commit('task 99999: x'))[-1])
case('hooks 2 correct', True, [], lambda: (staged(T), commit(SUBJECT, 'a body line'))[-1])
case('hooks 2 incorrect', False, ['"Co-Authored-By:" is not permitted: remove the line'],
     lambda: (staged(T), commit(SUBJECT, 'body', 'Co-Authored-By: Claude <noreply@anthropic.com>'))[-1])
NO_TW_R = f'No twin change: {R[:-3]}-tw.md - a blank line at the end'
case('hooks 3 correct', True, [], lambda: (staged(R), commit(SUBJECT, 'No Forge change: the change corrects one word', NO_TW_R))[-1])
case('hooks 3 incorrect', True, [f'[WARN] rule 3: {REL}/ changed, CHANGES.md did not: add an entry, or add "No Forge change: <cause>" to the commit message'],
     lambda: (staged(R), commit(SUBJECT, NO_TW_R))[-1])
TW = f'{REL}/rules/task-rules-tw.md'
TW_SRC = f'{REL}/rules/task-rules.md'
case('hooks 13 incorrect: a twin with no run of chinese', False,
     [f'[FAIL] rule 13: {TW} - no completed run of the chinese skill after its last commit names {TW_SRC}: run /chinese {TW_SRC}, '
      f'or add "No chinese run: {TW} - <cause>" to the commit message'],
     lambda: (staged(TW), commit(SUBJECT, FORGE))[-1])
case('hooks 13 exception: only the header quote of the twin changes', True, [],
     lambda: (write(TW, (C / TW).read_text(encoding='utf-8').replace('> [[ASD-STE100_ISSUE9.pdf]]  `2026-10-18`', '> [[ASD-STE100_ISSUE9.pdf]]  `2026-10-19`', 1)),
              git('add', TW), commit(SUBJECT, FORGE))[-1])
case('hooks 13 exception: a No chinese run line', True, [],
     lambda: (staged(TW_SRC), staged(TW), commit(SUBJECT, FORGE, f'No chinese run: {TW} - a one-time script changed it'))[-1])
case('hooks 13 correct: a completed run of chinese names the source', True, [],
     lambda: (write('database/skill-runs/chinese/991231.1.yaml',
                    f"skill: chinese\nrun: '991231.1'\nprompts:\n- prompt: /chinese {TW_SRC}\n  model: m\n  begin: '2099-12-31 10:00:00'\nresult: completed\n"),
              staged(TW_SRC), staged(TW), commit(SUBJECT, FORGE))[-1])
case('hooks 15 incorrect: an English file changes, and its twin does not', True,
     [f'[WARN] rule 15: {TW_SRC} changed, and {TW} did not: put the change into the twin through the chinese skill, '
      f'or add "No twin change: {TW} - <cause>" to the commit message'],
     lambda: (staged(TW_SRC), commit(SUBJECT, FORGE))[-1])
case('hooks 15 exception: a No twin change line', True, [],
     lambda: (staged(TW_SRC), commit(SUBJECT, FORGE, f'No twin change: {TW} - a blank line at the end'))[-1])
case('hooks 15 incorrect: a twin outside the skills that fails check_parity.py', False,
     [f'[FAIL] rule 15: {TW} - check_parity.py gives exit 1: correct the twin through the chinese skill'],
     lambda: (staged(TW), commit(SUBJECT, FORGE, f'No chinese run: {TW} - the test'))[-1])
case('hooks 15 correct: the English file and its twin change together', True, [],
     lambda: (staged(TW_SRC), staged(TW), commit(SUBJECT, FORGE, f'No chinese run: {TW} - the test'))[-1])
case('hooks 14 incorrect: two sentences on a line', False,
     ['[FAIL] md-style.md rule 1: ' + T + ' - reformat_md.py --mode clean changes the lines'],
     lambda: (staged(T, '\nOne sentence. Two sentences.\n'), commit(SUBJECT))[-1])
case('hooks 14 correct: one sentence on each line', True, [],
     lambda: (staged(T, '\nOne sentence.\nTwo sentences.\n'), commit(SUBJECT))[-1])
case('hooks 5 incorrect', False, [f'[FAIL] rule 5: the branch is main, not {WB}: do "git switch {WB}", then commit again'],
     lambda: (git('switch', '-q', '-c', 'main'), staged(T), commit(SUBJECT))[-1])
S = f'{REL}/skills/zz-example/SKILL.md'
SKILL = '---\nname: zz-example\ndescription: An example skill of the hook test.\n---\n\n# zz-example\n'
SR = f'{REL}/skills/zz-example/README.md'
case('hooks 6 correct', True, [], lambda: (write(S, SKILL), write(SR, '# zz-example\n'), sh(PY, f'{REL}/scripts/gen_config.py'),
                                          git('add', S, SR, 'AGENTS.md'), commit(SUBJECT, FORGE))[-1])
AT = f'{REL}/templates/AGENTS-tmp.md'
case('hooks 6 incorrect', False, [f'[FAIL] rule 6: AGENTS.md is stale: do "python {REL}/scripts/gen_config.py", then add AGENTS.md'],
     lambda: (staged(AT, '\nOne more line.\n'), commit(SUBJECT, FORGE))[-1])
case('hooks 6: a new skill alone does not operate it', True, [],
     lambda: (write(S, SKILL), write(SR, '# zz-example\n'), git('add', S, SR), commit(SUBJECT, FORGE))[-1])
WIP = f'{REL}/skills/zz-wip'
WIP_README = '# zz-wip\n\n# When the Skill Is Changed\n\n```text\nzz-wip/SKILL.md\n└─⇄ zz-wip/README-tw.md\n```\n'
case('hooks 4 exception: a README of a different skill that is not staged, and not complete', True, [],
     lambda: (write(f'{WIP}/SKILL.md', SKILL), write(f'{WIP}/README.md', WIP_README), staged(T), commit(SUBJECT))[-1])
case('hooks 4 incorrect: a staged README gives a file that is not staged', False,
     [f'[FAIL] check_change_tree.md rule 3: zz-wip/README.md L7 - zz-wip/README-tw.md is not in the repository: write its new path, or remove the line'],
     lambda: (write(f'{WIP}/SKILL.md', SKILL), write(f'{WIP}/README.md', WIP_README), write(f'{WIP}/README-tw.md', WIP_README),
              git('add', f'{WIP}/SKILL.md', f'{WIP}/README.md'), commit(SUBJECT, FORGE))[-1])
P7 = f'{REL}/scripts/zz_bom.py'
case('hooks 7 correct', True, [], lambda: (write(P7, "BOM = '" + BS + "ufeff'\n"), git('add', P7), commit(SUBJECT, FORGE))[-1])
case('hooks 7 incorrect', False, [f'[FAIL] rule 7: {P7} L1 col 8 - U+FEFF ZERO WIDTH NO-BREAK SPACE: write {BS}ufeff, or remove it'],
     lambda: (write(P7, "BOM = '" + chr(0xfeff) + "'\n"), git('add', P7), commit(SUBJECT, FORGE))[-1])
NO_TW_G = f'No twin change: {G[:-3]}-tw.md - a blank line at the end'
case('hooks 8 correct', True, [], lambda: (staged(G), commit(SUBJECT, FORGE, NO_TW_G))[-1])


def h8i():
    p = C / G
    p.write_text(re.sub(r'(> \[\[ste-custom\]\]  `[^`]+`  `)[0-9a-f]{12}`', r'\g<1>111111111111`', p.read_text(encoding='utf-8'), count=1), encoding='utf-8', newline='\n')
    git('add', G)
    return commit(SUBJECT, FORGE)


case('hooks 8 incorrect', True, [f'[WARN] rule 8: {G} - [[ste-custom]] is CHANGED: read the change, then do "depends_on.py record"'], h8i)
# ---- hooks.md, rules 10 and 11
case('hooks 10 correct: a task file change passes', True, [], lambda: (staged(T), commit(SUBJECT))[-1])
case('hooks 10 incorrect: a table with no name', False, ['[FAIL] check_tasks.md rule 28:', f'Task {N}: line'],
     lambda: (staged(T, TABLE), commit(SUBJECT))[-1])
case('hooks 10: a broken file that is not staged does not count', True, [],
     lambda: (append(T2, TABLE), staged(T), commit(SUBJECT))[-1])


def broken():
    """A commit with no hooks puts a task file with a problem in the index."""
    staged(T2, TABLE); commit(f'task {N2}: broken on purpose', verify=False)


case('hooks 10: a problem in a file that you did not change also stops it', False, [f'Task {N2}: line'],
     lambda: (staged(T), commit(SUBJECT))[-1], before=broken)
case('hooks 10: a commit with no task file does not operate it', True, [],
     lambda: (write('zz-note.txt', 'x\n'), git('add', 'zz-note.txt'), commit(SUBJECT))[-1], before=broken)


def h11():
    p = CHORE; first = p.read_text(encoding='utf-8').split('\n', 1)[0]
    p.write_text(p.read_text(encoding='utf-8').replace(first, first + ' X', 1), encoding='utf-8', newline='\n')
    rel = p.relative_to(C).as_posix(); git('add', rel)
    return commit(f'chore {p.stem}: a test')


case('hooks 11 incorrect: a chore title without its row', False, ['[FAIL] check_chores.md rule 7:', f'{CHORE.stem}: row'], h11)

# ---- hooks.md, rule 1: the spikes
SPK = CONFIG.get('spikesDir', 'spikes')
SPK_FILE = f'{SPK}/261129.md'


def spike():
    return '# 261129\n\n## 261129.1 - a test\n\n改一個 hunk，只翻譯那幾行；試了 1 次。\n'


case('hooks 1 correct: a spike commit whose number has its section', True, [],
     lambda: (write(SPK_FILE, spike()), git('add', SPK_FILE), commit('spike 261129.1: a test'))[-1])
case('hooks 1 incorrect: a spike subject whose number has no section', False,
     [f'[FAIL] rule 1: commit message L1 - {SPK_FILE} in the index has no heading "## 261129.2 - "'],
     lambda: (write(SPK_FILE, spike()), git('add', SPK_FILE), commit('spike 261129.2: a test'))[-1])
case('hooks 1 incorrect: a spike commit that has a file outside the spikes', False,
     [f'[FAIL] rule 1: commit message L1 - a spike commit has only the files of {SPK}/, and this one also has {T}'],
     lambda: (write(SPK_FILE, spike()), git('add', SPK_FILE), staged(T), commit('spike 261129.1: a test'))[-1])

# ---- hooks.md, rule 1: a chore of another agency
AG = TOP / 'Other'
CSUM = CONFIG.get('choreSummary', 'dashboard/chore-summary.md')
AG_CHORE = '# zz-agency - a chore of another agency\n\n**Status**：使用中——for the hook test.\n'


def agency(row=True, private=False):
    """A commit with no hooks gives the summary a row of text for zz-agency; Other has chores/zz-agency.md."""
    (AG / 'chores').mkdir(parents=True, exist_ok=True)
    (AG / 'chores' / 'zz-agency.md').write_text(AG_CHORE + ('**Private**：only Other does it.\n' if private else ''), encoding='utf-8', newline='\n')
    if row:
        append(CSUM, '| zz-agency | 2026-11-28 | a test | — | — | 🔁 |\n')
        git('add', CSUM); commit(f'{SUBJECT} - the row', verify=False)


def agency_commit(subject):
    """The commit of zz-note.txt with the subject, with agencies set in config.yaml for this commit only."""
    p = C / 'config.yaml'; old = p.read_text(encoding='utf-8')
    p.write_text(old + f'\nagencies:\n  Other: {AG}\n', encoding='utf-8', newline='\n')
    try:
        write('zz-note.txt', 'x\n'); git('add', 'zz-note.txt')
        return commit(subject)
    finally:
        p.write_text(old, encoding='utf-8', newline='\n')


case('hooks 1 correct: a chore of another agency, with its row', True, [],
     lambda: agency_commit('chore zz-agency: a test'), before=agency)
case('hooks 1 incorrect: a chore of no agency', False,
     ['[FAIL] rule 1: commit message L1 - chores/no-such-chore.md is not in the index, and no agency of config.yaml has it'],
     lambda: agency_commit('chore no-such-chore: a test'), before=agency)
case('hooks 1 incorrect: a chore of another agency, without its row', False,
     [f'[FAIL] rule 1: commit message L1 - chores/zz-agency.md is a chore of the agency Other, and {CSUM} has no row zz-agency'],
     lambda: agency_commit('chore zz-agency: a test'), before=lambda: agency(row=False))
case('hooks 1 incorrect: a private chore of another agency', False,
     ['[FAIL] rule 1: commit message L1 - chores/zz-agency.md of the agency Other is private: only Other does it'],
     lambda: agency_commit('chore zz-agency: a test'), before=lambda: agency(private=True))

# ---- hooks.md, rule 1: tasksDir outside the repository, as the vault of a Forge
VAULT_TASKS = TOP / 'Vault' / 'tasks'


def vault_commit(subject):
    """The commit of zz-note.txt with the subject, with tasksDir set to VAULT_TASKS in config.yaml for this commit
    only; VAULT_TASKS has Task 7.md."""
    VAULT_TASKS.mkdir(parents=True, exist_ok=True)
    (VAULT_TASKS / 'Task 7.md').write_text('# Task 7 - a test\n', encoding='utf-8', newline='\n')
    p = C / 'config.yaml'; old = p.read_text(encoding='utf-8')
    p.write_text(old + f'\ntasksDir: {VAULT_TASKS.as_posix()}\n', encoding='utf-8', newline='\n')
    try:
        write('zz-note.txt', 'x\n'); git('add', 'zz-note.txt')
        return commit(subject)
    finally:
        p.write_text(old, encoding='utf-8', newline='\n')


case('hooks 1 correct: a task of a tasksDir outside the repository', True, [],
     lambda: vault_commit('task 7: a test'))
case('hooks 1 incorrect: a task of a tasksDir outside the repository, with no file', False,
     [f'[FAIL] rule 1: commit message L1 - {VAULT_TASKS.as_posix()}/Task 8.md does not exist'],
     lambda: vault_commit('task 8: a test'))

# ---- hooks.md, rule 12
Z = f'{REL}/skills/zz-twin'
Z_EN = '---\nname: zz-twin\ndescription: >-\n  A skill with a twin, for the hook test.\n---\n\n# zz-twin\n\n## Step 1 - Do It\n\nDo the work.\n'
Z_TW = Z_EN.replace('Do the work.', '做這件事。').replace('---\n\n# zz-twin', '---\n\n本文件為 [SKILL.md](SKILL.md) 的繁體中文版。\n\n# zz-twin')
STEP2 = '\n## Step 2 - Do More\n\nMore.\n'


def zz_twin():
    """A commit with no hooks adds a skill with a twin and a README.md that has no change tree."""
    write(f'{Z}/SKILL.md', Z_EN); write(f'{Z}/SKILL-tw.md', Z_TW); write(f'{Z}/README.md', '# zz-twin\n'); write(f'{Z}/README-tw.md', '# zz-twin\n')
    sh(PY, f'{REL}/scripts/gen_config.py'); git('add', Z, 'AGENTS.md'); commit(SUBJECT, verify=False)


case('hooks 12 correct: a step added to SKILL.md and to SKILL-tw.md', True, [],
     lambda: (append(f'{Z}/SKILL.md', STEP2), append(f'{Z}/SKILL-tw.md', STEP2.replace('More.', '更多。')),
              git('add', Z), commit(SUBJECT, FORGE, f'No chinese run: {Z}/SKILL-tw.md - the test writes the twin'))[-1], before=zz_twin)
case('hooks 12 incorrect: a step added to SKILL.md, and not to SKILL-tw.md', False,
     [f'[FAIL] run_skill_checks.md rule 2: {Z}/SKILL-tw.md - check_parity.py gives exit 1: correct the twin through the chinese skill'],
     lambda: (append(f'{Z}/SKILL.md', STEP2), git('add', Z), commit(SUBJECT, FORGE))[-1], before=zz_twin)
case('hooks 12: a broken twin that is not staged does not count', True, [],
     lambda: (write(f'{Z}/SKILL-tw.md', '# zz-twin\n'), write(f'{Z}/SKILL.md', Z_EN.replace('Do the work.', 'Do all the work.')),
              git('add', f'{Z}/SKILL.md'), commit(SUBJECT, FORGE))[-1], before=zz_twin)


def empty_group():
    """config.yaml with an empty skill group, as config-forge-tmp.yaml gives external; the case puts config.yaml back."""
    cfg = C / 'config.yaml'
    old = cfg.read_bytes()
    data = yaml.safe_load(old.decode('utf-8')) or {}
    data.setdefault('skillGroups', {})['zz-empty'] = None
    cfg.write_text(yaml.safe_dump(data, allow_unicode=True), encoding='utf-8', newline='\n')
    try:
        return (staged(T), commit(SUBJECT))[-1]
    finally:
        cfg.write_bytes(old)


case('hooks 12: a skill group with no value does not stop the hook', True, [], empty_group)

# ---- rules 13, 14 and 15: the archiveDirs of config.yaml
ARC = 'zz-arc/skills/old'
ARC_EN = '# Old\n\nOne sentence.\nTwo sentences.\n'
ARC_TW = '# 舊\n\n一句。\n兩句。\n'   # a translated heading: check_parity.py fails it, as an old archived twin, and md-style.md does not


def arc_base():
    """A commit with no hooks adds an archived English file and a twin that check_parity.py fails."""
    write(f'{ARC}/README.md', ARC_EN); write(f'{ARC}/README-tw.md', ARC_TW)
    git('add', 'zz-arc'); commit(f'{SUBJECT} - the archive', verify=False)


def arc_commit(archives, more='\nOne more. And more.\n'):
    """Change the archived file and its twin, by default with two sentences on a line, and commit them with
    archiveDirs set in config.yaml for this commit only."""
    cfg = C / 'config.yaml'
    old = cfg.read_bytes()
    if archives:
        data = yaml.safe_load(old.decode('utf-8')) or {}
        data['archiveDirs'] = archives
        cfg.write_text(yaml.safe_dump(data, allow_unicode=True), encoding='utf-8', newline='\n')
    try:
        append(f'{ARC}/README.md', more); append(f'{ARC}/README-tw.md', '\n再一句。\n')
        git('add', 'zz-arc')
        return commit(SUBJECT)
    finally:
        cfg.write_bytes(old)


case('hooks 13, 14, 15 exception: the files in a directory of archiveDirs', True, [],
     lambda: arc_commit(['zz-arc']), before=arc_base)
case('hooks 14 incorrect: an archived file when archiveDirs does not give its directory', False,
     [f'[FAIL] md-style.md rule 1: {ARC}/README.md - reformat_md.py --mode clean changes the lines'],
     lambda: arc_commit(['zz-other']), before=arc_base)
case('hooks 13, 15 incorrect: an archived twin when archiveDirs does not give its directory', False,
     [f'[FAIL] rule 13: {ARC}/README-tw.md - no completed run of the chinese skill',
      f'[FAIL] rule 15: {ARC}/README-tw.md - check_parity.py gives exit 1'],
     lambda: arc_commit(None, '\nOne more.\n'), before=arc_base)

# ---- rule 16: a changed script of common runs its test
NT = f'{REL}/scripts/new_task.py'


def commit16(text):
    """Change new_task.py of the clone, and commit it with the guard of rule 16 taken away, so that the hook runs
    test_new_task.py, also when rule 16 of the workspace runs this test."""
    append(NT, text); git('add', NT)
    env = {k: v for k, v in os.environ.items() if k != 'HOOKS_RULE16_TEST'}
    return subprocess.run(['git', 'commit', '-q', '-m', SUBJECT, '-m', FORGE], cwd=C, capture_output=True, text=True,
                          encoding='utf-8', env=env)


case('hooks 16 correct: a change of new_task.py runs test_new_task.py, which passes', True, [],
     lambda: commit16('# a comment of the test\n'))
case('hooks 16 incorrect: test_new_task.py fails', False, ['[FAIL] rule 16: ', 'scripts/test_new_task.py fails'],
     lambda: commit16('raise SystemExit(3)\n'))


def commit16_passed():
    """Change the pre-commit file of the clone, write the key of the clone into its pass file, as a test_hooks.py
    that passed does, and commit with the guard of rule 16 taken away: rule 16 then does not run test_hooks.py."""
    pc = f'{REL}/hooks/pre-commit'
    append(pc, '# a comment of the test\n'); git('add', pc)
    sh(PY, '-c', f'import sys; sys.path.insert(0, r"{C / REL / "hooks"}"); import hooks; from pathlib import Path; '
                 'r = Path.cwd(); hooks.pass_path(r).write_text(hooks.hooks_test_key(r))', check=True)
    env = {k: v for k, v in os.environ.items() if k != 'HOOKS_RULE16_TEST'}
    return subprocess.run(['git', 'commit', '-q', '-m', SUBJECT, '-m', FORGE], cwd=C, capture_output=True, text=True,
                          encoding='utf-8', env=env)


case('hooks 16 correct: test_hooks.py passed on this HEAD and these files, so it does not run again', True,
     ['[SKIP] rule 16: test_hooks.py passed on this HEAD with these hooks/ and scripts/'], commit16_passed)

# ---- commit_own.md
CO = [PY, f'{REL}/scripts/commit_own.py']
line = next(l for l in (C / SUM).read_text(encoding='utf-8').split('\n') if l and not l.startswith(('#', '|', '*', '-', '>')))
NEW = line[:-1] + '（測試）' + line[-1] if line.endswith(('。', '.')) else line + '（測試）'   # one sentence, as rule 14 asks
EJ = TOP / 'edits.json'


def co(*a):
    return sh(*CO, *a)


def edits(obj):
    EJ.write_text(json.dumps(obj, ensure_ascii=False), encoding='utf-8', newline='\n')
    return str(EJ)


def o1():
    write('zz-other.txt', 'x\n'); git('add', 'zz-other.txt'); append(T)
    r = co('-m', SUBJECT, '--file', T); git('reset', '-q')
    return r


case('commit_own 1 incorrect', False, ['[FAIL] rule 1: the index is not empty - a different session staged zz-other.txt: wait for its commit, then try again'], o1)
case('commit_own 2 incorrect', False, [f'[FAIL] rule 2: the branch is main, not {WB}: do "git switch {WB}"'],
     lambda: (git('switch', '-q', '-c', 'main'), append(T), co('-m', SUBJECT, '--file', T))[-1])


def o3c():
    t = (C / SUM).read_text(encoding='utf-8')
    (C / SUM).write_text(t.replace(line, NEW, 1) + '| other session row |\n', encoding='utf-8', newline='\n')
    return co('-m', SUBJECT, '--edits', edits({SUM: [[line, NEW]]}))


case('commit_own 3 correct', True, [], o3c, index_empty=True)
shown = git('show', 'HEAD:' + SUM).stdout
rows.append(('commit_own 3 correct: the row of the other session is not committed', '| other session row |' not in shown and NEW in shown, ''))
case('commit_own 3 incorrect', False, [f'[FAIL] rule 3: {SUM}: give a path with --file or with --edits, not with the two'],
     lambda: ((C / SUM).write_text((C / SUM).read_text(encoding='utf-8').replace(line, NEW, 1), encoding='utf-8', newline='\n'),
              co('-m', SUBJECT, '--file', SUM, '--edits', edits({SUM: [[line, NEW]]})))[-1])
case('commit_own 4 incorrect', False, [f'[FAIL] rule 4: {SUM}: edit 1: its first text is', 'times in the file at HEAD, not once: give more of the text around it'],
     lambda: co('-m', SUBJECT, '--edits', edits({SUM: [['⬜', '🔄']]})))
case('commit_own 4 incorrect: the change is not made', False, [f'[FAIL] rule 4: {SUM}: edit 1: its second text is not in the working tree: make the change first'],
     lambda: co('-m', SUBJECT, '--edits', edits({SUM: [[line, NEW]]})))


def o5():
    """HEAD moves between the staging and the commit: a different session committed."""
    append(T)
    code = (f"import sys,subprocess; sys.path.insert(0,'{REL}/scripts'); import commit_own as c\n"
            "orig=c.git; n={'k':0}\n"
            "def g(root,*a,**k):\n"
            "    if a[0]=='rev-parse' and a[-1]=='HEAD':\n"
            "        n['k']+=1\n"
            "        if n['k']==2:\n"
            "            t=subprocess.run(['git','commit-tree','HEAD^{tree}','-p','HEAD','-m','task " + N + ": other'],capture_output=True,text=True).stdout.strip()\n"
            "            subprocess.run(['git','update-ref','HEAD',t])\n"
            "    return orig(root,*a,**k)\n"
            f"c.git=g; sys.exit(c.main(['-m','{SUBJECT}','--file','{T}']))\n")
    return sh(PY, '-c', code)


def o5b():
    """A different session stages a path between the check of the index and the commit."""
    append(T)
    code = (f"import sys,subprocess; sys.path.insert(0,'{REL}/scripts'); import commit_own as c\n"
            "orig=c.git; n={'k':0}\n"
            "def g(root,*a,**k):\n"
            "    if a[0]=='rev-parse' and a[-1]=='HEAD':\n"
            "        n['k']+=1\n"
            "        if n['k']==2:\n"
            "            open('zz-other.txt','w').write('x\\n'); subprocess.run(['git','add','zz-other.txt'])\n"
            "    return orig(root,*a,**k)\n"
            f"c.git=g; sys.exit(c.main(['-m','{SUBJECT}','--file','{T}']))\n")
    return sh(PY, '-c', code)


reset(); r = o5b(); out = r.stdout + r.stderr
ok = ('[FAIL] rule 5: a different session staged zz-other.txt while the blobs were staged' in out
      and git('diff', '--cached', '--name-only').stdout.split() == ['zz-other.txt'] and head() == BASE)
rows.append(('commit_own 5 incorrect: a different session staged a path', ok, out))
git('reset', '-q')

reset(); r = o5(); out = r.stdout + r.stderr
ok = ('[FAIL] rule 5: HEAD moved while the blobs were staged: try again' in out and git('diff', '--cached', '--quiet').returncode == 0
      and git('log', '-1', '--format=%s').stdout.strip() == f'task {N}: other')
rows.append(('commit_own 5 incorrect: HEAD moved', ok, out))
case('commit_own 5: a hook stops the commit, and the index is empty', False, ['git commit did not complete'],
     lambda: (append(T), co('-m', 'mods: x', '--file', T))[-1], index_empty=True)

# A repository with no commit yet, as setup_forge.py makes it: commit_own.py makes its first commit with --file only.
E = TOP / 'zz-empty'


def empty_repo():
    shutil.rmtree(E, ignore_errors=True)
    E.mkdir()
    subprocess.run(['git', 'init', '-q', '-b', WB], cwd=E, check=True)
    for k, v in (('user.name', 'test'), ('user.email', 'test@example.com'), ('core.hooksPath', '/dev/null')):
        subprocess.run(['git', 'config', k, v], cwd=E, check=True)
    (E / 'a.txt').write_text('a\n', encoding='utf-8', newline='\n')


def in_empty(*a):
    return subprocess.run([PY, str(C / REL / 'scripts/commit_own.py'), *a], cwd=E, capture_output=True, text=True,
                          encoding='utf-8')


def empty_head():
    return subprocess.run(['git', 'rev-parse', '--verify', '--quiet', 'HEAD'], cwd=E, capture_output=True,
                          text=True).stdout.strip()


empty_repo(); r = in_empty('-m', SUBJECT, '--file', 'a.txt'); out = r.stdout + r.stderr
shown = subprocess.run(['git', 'show', '--name-only', '--format=', 'HEAD'], cwd=E, capture_output=True, text=True).stdout.split()
rows.append(('commit_own 3 correct: the first commit of a repository, with --file', r.returncode == 0 and shown == ['a.txt'], out))
empty_repo(); (E / 'e.json').write_text(json.dumps({'a.txt': [['a', 'b']]}), encoding='utf-8')
r = in_empty('-m', SUBJECT, '--edits', 'e.json'); out = r.stdout + r.stderr
rows.append(('commit_own 3 incorrect: --edits in a repository with no commit',
             '[FAIL] rule 3: a.txt: the repository has no commit yet, thus each path is new: give it with --file, not with --edits'
             in out and not empty_head(), out))
empty_repo()
code = (f"import sys,subprocess; sys.path.insert(0,{str(C / REL / 'scripts')!r}); import commit_own as c\n"
        "orig=c.git; n={'k':0}\n"
        "def g(root,*a,**k):\n"
        "    if a[0]=='rev-parse' and a[-1]=='HEAD':\n"
        "        n['k']+=1\n"
        "        if n['k']==2:\n"
        "            t=subprocess.run(['git','commit-tree','4b825dc642cb6eb9a060e54bf8d69288fbee4904','-m','other'],capture_output=True,text=True).stdout.strip()\n"
        "            subprocess.run(['git','update-ref','HEAD',t])\n"
        "    return orig(root,*a,**k)\n"
        f"c.git=g; sys.exit(c.main(['-m','{SUBJECT}','--file','a.txt']))\n")
r = subprocess.run([PY, '-c', code], cwd=E, capture_output=True, text=True, encoding='utf-8'); out = r.stdout + r.stderr
ok = ('[FAIL] rule 5: HEAD moved while the blobs were staged: try again' in out
      and subprocess.run(['git', 'diff', '--cached', '--quiet'], cwd=E).returncode == 0
      and subprocess.run(['git', 'log', '-1', '--format=%s'], cwd=E, capture_output=True, text=True).stdout.strip() == 'other')
rows.append(('commit_own 5 incorrect: a first commit comes while the blobs are staged', ok, out))

shutil.rmtree(TOP, ignore_errors=True)
bad = 0
for name, ok, out in rows:
    print(f'{"[PASS]" if ok else "[FAIL]"} {name}')
    if not ok:
        bad += 1
        print('\n'.join('     ' + l for l in out.strip().split('\n')[:6]))
print(f'{len(rows) - bad} of {len(rows)} cases passed')
if not bad:
    HOOKS_PY.pass_path(ROOT).write_text(KEY + '\n', encoding='utf-8')
sys.exit(1 if bad else 0)
