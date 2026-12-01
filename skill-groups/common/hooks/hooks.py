#!/usr/bin/env python3
"""The checks of the git hooks: the rule script of hooks.md beside it.

Each rule, with its cause, exceptions and examples, is in hooks.md; a message names the rule by its number
there. The two hook files of this directory, pre-commit and commit-msg, find a python with PyYAML and call:

  python hooks.py pre-commit            rules 5 to 12, 14 and 16, on the staged files
  python hooks.py commit-msg FILE       rules 1 to 4, 13 and 15, on the commit message in FILE and the staged files

gen_config.py sets core.hooksPath to this directory, so each clone and each Forge uses these hooks. The
workspace is the git top level of the current directory, with its config.yaml; the common skill group is the
parent of this directory, so a Forge, whose common is outside its repository, gets rule 3 only when common is
inside it. Exit 0 when no FAIL was found, 1 when one was: git then stops the commit.
"""
import hashlib
import os
import re
import subprocess
import tempfile
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print(f'[FAIL] hooks: {sys.executable} has no PyYAML: pip install pyyaml in the .venv at the root', file=sys.stderr)
    sys.exit(1)

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, 'reconfigure'):
        _stream.reconfigure(encoding='utf-8')

HERE = Path(__file__).resolve().parent
COMMON = HERE.parent
sys.path.insert(0, str(COMMON / 'scripts'))
import scan_invisible  # noqa: E402

SUBJECT = re.compile(r'^(?:task (?P<task>\d+(?:\.\d+)?)|chore (?P<chore>[a-z0-9][a-z0-9-]*)|spike (?P<spike>\d{6}\.\d+)): \S')
CO_AUTHOR = re.compile(r'^\s*co-authored-by:', re.I)
TEXT_NAME = re.compile(r'^[a-z0-9][a-z0-9-]*$')
PRIVATE = re.compile(r'^\*\*Private\*\*：')
NO_FORGE = re.compile(r'^No Forge change:\s*(?P<cause>.*)$')
NO_CHINESE = re.compile(r'^No chinese run:\s*(?P<path>\S+)\s+-\s+(?P<cause>\S.*)$')
NO_TWIN = re.compile(r'^No twin change:\s*(?P<path>\S+)\s+-\s+(?P<cause>\S.*)$')
RUN_NAME = re.compile(r'^(?P<date>\d{6})\.\d+\.yaml$')
AGENTS_SOURCES = ('config.shared.yaml', 'AGENTS.shared.md')


def git(root, *args, binary=False, ok=False):
    r = subprocess.run(['git', '-C', str(root), *args], capture_output=True)
    if r.returncode and not ok:
        raise RuntimeError(f'git {" ".join(args)}: {r.stderr.decode("utf-8", "replace").strip()}')
    return r if ok else (r.stdout if binary else r.stdout.decode('utf-8'))


class Report:
    def __init__(self, hook):
        self.hook, self.lines, self.fails, self.warns = hook, [], 0, 0

    def fail(self, rule, text):
        self.fails += 1
        self.lines.append(f'[FAIL] rule {rule}: {text}')

    def warn(self, rule, text):
        self.warns += 1
        self.lines.append(f'[WARN] rule {rule}: {text}')

    def done(self):
        for line in self.lines:
            print(line)
        if self.lines:
            verdict = 'FAIL' if self.fails else 'WARN'
            print(f'hooks.py {self.hook}: {verdict} - {self.fails} failure(s), {self.warns} warning(s); '
                  f'the rules are in {HERE / "hooks.md"}')
        return 1 if self.fails else 0


def staged(root):
    """(status, path) of each staged change, renames given as a delete and an add."""
    out = git(root, 'diff', '--cached', '--name-status', '--no-renames', '-z')
    parts = [p for p in out.split('\0') if p]
    return [(parts[i][0], parts[i + 1]) for i in range(0, len(parts) - 1, 2)]


def common_in_repo(root):
    try:
        return COMMON.relative_to(root.resolve()).as_posix()
    except ValueError:
        return None


def load_config(root):
    path = root / 'config.yaml'
    if not path.is_file():
        return None
    return yaml.safe_load(path.read_text(encoding='utf-8')) or {}


# ---- pre-commit: rules 5 to 12

def rule5(root, config, rep):
    r = git(root, 'symbolic-ref', '--quiet', '--short', 'HEAD', ok=True)
    branch = r.stdout.decode().strip() if r.returncode == 0 else ''
    work = (config or {}).get('workBranch')
    if not work:
        rep.fail(5, 'config.yaml has no workBranch: set it in config.local.yaml, then run gen_config.py')
    elif not branch:
        rep.fail(5, f'HEAD is not on a branch, not {work}: do "git switch {work}", then commit again')
    elif branch == 'main' or branch != work:
        rep.fail(5, f'the branch is {branch}, not {work}: do "git switch {work}", then commit again')


def rule6(root, changes, rep):
    def touches(status, path):
        return path in AGENTS_SOURCES or path.endswith('templates/AGENTS-tmp.md')
    if not any(touches(s, p) for s, p in changes):
        return
    gen = COMMON / 'scripts' / 'gen_config.py'
    r = subprocess.run([sys.executable, str(gen), '--root', str(root), '--check'],
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        rep.fail(6, f'AGENTS.md is stale: do "python {(gen.relative_to(root) if gen.is_relative_to(root) else gen).as_posix()}", then add AGENTS.md')


def rule7(root, changes, rep):
    for status, path in changes:
        if status == 'D':
            continue
        data = git(root, 'cat-file', 'blob', f':{path}', binary=True)
        for line in scan_invisible.find(path, data):
            rep.fails += 1
            rep.lines.append(line)


def rule8(root, changes, rep):
    mds = [p for s, p in changes if s != 'D' and p.endswith('.md') and (root / p).is_file()]
    if not mds:
        return
    dep = COMMON / 'scripts' / 'depends_on.py'
    cmd = [sys.executable, str(dep), 'check', *[str(root / p) for p in mds]]
    if (root / 'config.yaml').is_file():
        cmd += ['--config', str(root / 'config.yaml')]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=root)
    current = None
    for line in r.stdout.splitlines():
        if line.startswith('== '):
            current = line[3:].strip()
            try:
                current = Path(current).resolve().relative_to(root.resolve()).as_posix()
            except ValueError:
                pass
        elif line.startswith('[CHANGED]'):
            m = re.match(r'\[CHANGED\] (\S+)', line)
            rep.warn(8, f'{current} - {m.group(1) if m else line} is CHANGED: read the change, then do "depends_on.py record"')


def ending(data):
    crlf = data.count(b'\r\n')
    lf = data.count(b'\n') - crlf
    if not crlf and not lf:
        return None
    return 'CRLF' if crlf > lf else 'LF'


def rule9(root, changes, rep):
    for status, path in changes:
        if status != 'M':
            continue
        before = ending(git(root, 'cat-file', 'blob', f'HEAD:{path}', binary=True))
        after = ending(git(root, 'cat-file', 'blob', f':{path}', binary=True))
        if before and after and before != after:
            rep.warn(9, f'{path} - the line endings change from {before} to {after}: stage it again from the bytes of HEAD')


def run_check(root, rep, rule, script, args):
    """Operate a check of the common skill group on the index, and give its FAIL lines, each named by the rule of
    its own rule doc, with the lines of the problems below them."""
    doc = script.with_suffix('.md').name
    r = subprocess.run([sys.executable, str(script), *args, '--index'],
                       capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=root)
    keep = False
    for line in r.stdout.splitlines():
        if line.startswith('[FAIL]'):
            rep.fails += 1
            rep.lines.append(line.replace('] rule ', f'] {doc} rule ', 1))
            keep = True
        elif line.startswith('['):
            keep = False
        elif keep and line.startswith(' '):
            rep.lines.append(line)
    if r.returncode == 2:
        rep.fail(rule, f'{script.name} cannot run: {r.stderr.strip()}')


def inside(root, path):
    """The path from the root of the repository, or None when the path is outside it."""
    full = (root / path).resolve()
    try:
        return full.relative_to(root.resolve()).as_posix()
    except ValueError:
        return None


def archive_dirs(root, config):
    """'<dir>/' of each directory of archiveDirs in config.yaml that is in the repository: rules 13, 14 and 15
    do not examine the files there."""
    out = []
    for rel in (config or {}).get('archiveDirs') or []:
        d = inside(root, str(rel)) if rel else None
        if d and d != '.':
            out.append(d + '/')
    return out


def archived(path, archives):
    return any(path.startswith(a) for a in archives)


def rule10(root, config, changes, rep):
    c = config or {}
    tasks, summary = inside(root, c.get('tasksDir', 'tasks')), inside(root, c.get('taskSummary', 'dashboard/task-summary.md'))
    if tasks is None or summary is None:
        return
    if not any(p == summary or p.startswith(tasks + '/') for _, p in changes):
        return
    run_check(root, rep, 10, COMMON / 'scripts' / 'check_tasks.py',
              ['--summary', summary, '--tasks-dir', tasks, '--vault', c.get('vaultDir', '.')])


def rule11(root, config, changes, rep):
    c = config or {}
    summary = inside(root, c.get('choreSummary', 'dashboard/chore-summary.md'))
    if summary is None:
        return
    if not any(p == summary or p.startswith('chores/') for _, p in changes):
        return
    run_check(root, rep, 11, COMMON / 'scripts' / 'check_chores.py',
              ['--summary', summary, '--chores-dir', 'chores', '--vault', c.get('vaultDir', '.')])


def rule12(root, config, changes, rep):
    """run_skill_checks.py --index on each skill that the commit changes, in a skill group in the repository;
    rules 3 and 6 of run_skill_checks.md are skipped, because rules 8 and 4 do them."""
    names = []
    for rel in ((config or {}).get('skillGroups') or {}).values():
        if not rel:
            continue
        group = inside(root, rel)
        if group is None:
            continue
        prefix = (group + '/' if group != '.' else '') + 'skills/'
        for _, p in changes:
            if p.startswith(prefix) and '/' in p[len(prefix):]:
                skill = prefix + p[len(prefix):].split('/', 1)[0]
                if skill not in names and (root / skill / 'SKILL.md').is_file():
                    names.append(skill)
    if not names:
        return
    script = COMMON / 'scripts' / 'run_skill_checks.py'
    r = subprocess.run([sys.executable, str(script), *names, '--index', '--skip', '3,6', '--root', str(root)],
                       capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=root)
    keep = False
    for line in r.stdout.splitlines():
        if line.startswith(('[FAIL]', '[WARN]')):
            if line.startswith('[FAIL]'):
                rep.fails += 1
            else:
                rep.warns += 1
            rep.lines.append(line.replace('] rule ', '] run_skill_checks.md rule ', 1))
            keep = True
        elif line.startswith(('[', 'verdict:')):
            keep = False
        elif keep and line.startswith(' '):
            rep.lines.append(line)
    if r.returncode == 2:
        rep.fail(12, f'{script.name} cannot run: {r.stderr.strip()}')


def rule14(root, config, changes, rep):
    archives = archive_dirs(root, config)
    if not any(st != 'D' and p.endswith('.md') and not archived(p, archives) for st, p in changes):
        return
    script = COMMON / 'scripts' / 'check_md_style.py'
    skips = [arg for a in archives for arg in ('--skip', a)]
    r = subprocess.run([sys.executable, str(script), '--index', *skips],
                       capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=root)
    for line in r.stdout.splitlines():
        kind = line[1:5]
        if kind in ('FAIL', 'WARN'):
            # its rule numbers are those of the checks section of md-style.md
            rep.lines.append(line.replace('] rule ', '] md-style.md rule ', 1))
            if kind == 'FAIL':
                rep.fails += 1
            else:
                rep.warns += 1
    if r.returncode == 2:
        rep.fail(14, f'check_md_style.py cannot run: {r.stderr.strip()}')


IN_TEST = 'HOOKS_RULE16_TEST'   # set for the tests that rule 16 runs, so that a hook in them does not run them again


def tests_of(root, changes):
    """The test of each changed file of common/scripts and common/hooks: scripts/test_X.py for X.py, X.md and
    X-tw.md, the test itself when it changed, and hooks/test_hooks.py for hooks/ and commit_own."""
    common = common_in_repo(root)
    if common is None:
        return []
    out = []
    for _, p in changes:
        if not p.startswith(common + '/'):
            continue
        rel = p[len(common) + 1:]
        folder, _, name = rel.rpartition('/')
        base = re.sub(r'(-tw)?\.(md|py)$', '', name)
        if folder == 'hooks' or (folder == 'scripts' and base == 'commit_own'):
            test = COMMON / 'hooks' / 'test_hooks.py'
        elif folder == 'scripts':
            test = COMMON / 'scripts' / (name if base.startswith('test_') and name.endswith('.py') else f'test_{base}.py')
        else:
            continue
        if test.is_file() and test not in out:
            out.append(test)
    return out


PASS_FILE = 'test_hooks.pass'   # in the git directory: the key of the last test_hooks.py that passed on this clone


def hooks_test_key(root):
    """What test_hooks.py examines: HEAD, and each file of hooks/ and scripts/ of the working tree, which it copies
    into its clone. The same key gives the same test."""
    h = hashlib.sha256(git(root, 'rev-parse', 'HEAD').strip().encode())
    for d in ('hooks', 'scripts'):
        for p in sorted((COMMON / d).rglob('*')):
            if p.is_file() and '__pycache__' not in p.parts:
                h.update(p.relative_to(COMMON).as_posix().encode() + b'\0' + p.read_bytes() + b'\0')
    return h.hexdigest()


def pass_path(root):
    return root / git(root, 'rev-parse', '--git-path', PASS_FILE).strip()


def hooks_test_passed(root):
    p = pass_path(root)
    return p.is_file() and p.read_text(encoding='utf-8').strip() == hooks_test_key(root)


def rule16(root, changes, rep):
    if os.environ.get(IN_TEST):
        return
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    env[IN_TEST] = '1'
    for test in tests_of(root, changes):
        if test.name == 'test_hooks.py' and hooks_test_passed(root):
            # It takes minutes, and it passed on the same HEAD and the same hooks/ and scripts/: not again.
            print('[SKIP] rule 16: test_hooks.py passed on this HEAD with these hooks/ and scripts/')
            continue
        r = subprocess.run([sys.executable, str(test)], capture_output=True, text=True, encoding='utf-8',
                           errors='replace', cwd=test.parent, env=env)
        if r.returncode != 0:
            failed = [l.strip() for l in r.stdout.splitlines() if l.startswith('[FAIL]')]
            shown = '; '.join(failed[:3]) + (f'; and {len(failed) - 3} more' if len(failed) > 3 else '')
            rep.fail(16, f'{test.relative_to(root).as_posix()} fails: {shown or r.stderr.strip()[-300:]} - '
                         'correct the script or its test, and commit again')


def pre_commit(root):
    rep = Report('pre-commit')
    config = load_config(root)
    changes = staged(root)
    rule5(root, config, rep)
    rule6(root, changes, rep)
    rule7(root, changes, rep)
    rule8(root, changes, rep)
    rule9(root, changes, rep)
    rule10(root, config, changes, rep)
    rule11(root, config, changes, rep)
    rule12(root, config, changes, rep)
    rule14(root, config, changes, rep)
    rule16(root, changes, rep)
    return rep.done()


# ---- commit-msg: rules 1 to 4

def message_lines(text):
    """The lines of the message that git keeps, as (number, line): not the comment lines."""
    return [(i, l) for i, l in enumerate(text.split('\n'), 1) if not l.startswith('#')]


def summary_names(root, config):
    """The names of the rows of text of the chore summary, the chores of other agencies: from the index when
    the summary is in the repository, else from the file."""
    rel = (config or {}).get('choreSummary', 'dashboard/chore-summary.md')
    path = inside(root, rel)
    if path is not None:
        r = git(root, 'show', f':{path}', ok=True)
        text = r.stdout.decode('utf-8', 'replace') if r.returncode == 0 else ''
    else:
        full = Path(rel).expanduser()
        full = full if full.is_absolute() else root / full
        text = full.read_text(encoding='utf-8-sig') if full.is_file() else ''
    names = set()
    for line in text.split('\n'):
        cells = [c.strip() for c in line.strip().strip('|').split('|')] if line.lstrip().startswith('|') else []
        if len(cells) == 6 and TEXT_NAME.match(cells[0]):
            names.add(cells[0])
    return path or rel, names


def agency_chore(root, config, no, name, rep):
    """Rule 1 for a chore that is not in the index: one agency of config.yaml has chores/<name>.md, the chore
    summary has a row of text for it, and the chore is not private."""
    path = f'chores/{name}.md'
    hits = []
    for agency, where in ((config or {}).get('agencies') or {}).items():
        base = Path(str(where)).expanduser()
        base = base if base.is_absolute() else root / base
        if (base / path).is_file():
            hits.append((agency, base / path))
    if not hits:
        rep.fail(1, f'commit message L{no} - {path} is not in the index, and no agency of config.yaml has it: '
                    f'give a task or a chore that has a file')
        return
    if len(hits) > 1:
        rep.fail(1, f'commit message L{no} - {path} is not in the index, and more than one agency has it: '
                    f'{", ".join(a for a, _ in hits)}: keep it in one agency')
        return
    agency, file = hits[0]
    if any(PRIVATE.match(l) for l in file.read_text(encoding='utf-8-sig').split('\n')):
        rep.fail(1, f'commit message L{no} - {path} of the agency {agency} is private: only {agency} does it')
        return
    summary, names = summary_names(root, config)
    if name not in names:
        rep.fail(1, f'commit message L{no} - {path} is a chore of the agency {agency}, and {summary} has no row '
                    f'{name}: add its row, as chore-rules.md tells')


def spike_subject(root, config, no, spike, rep):
    """Rule 1 for a spike: the file of its day in the index has its heading, and the commit has only the files of
    spikesDir."""
    folder = inside(root, (config or {}).get('spikesDir', 'spikes')) or 'spikes'
    day, n = spike.split('.')
    path = f'{folder}/{day}.md'
    r = git(root, 'show', f':{path}', ok=True)
    text = r.stdout.decode('utf-8', 'replace') if r.returncode == 0 else ''
    if not re.search(rf'^## {day}\.{n} - ', text, re.M):
        rep.fail(1, f'commit message L{no} - {path} in the index has no heading "## {spike} - ": give the number of the '
                    f'spike that the commit records')
    other = [p for _, p in staged(root) if not p.startswith(folder + '/')]
    if other:
        rep.fail(1, f'commit message L{no} - a spike commit has only the files of {folder}/, and this one also has '
                    f'{", ".join(other[:3])}: commit a change of the repository with "task N: "')


def task_subject(root, config, no, task, rep):
    """Rule 1 for a task: the task file of tasksDir is in the index; when tasksDir is outside the repository, as the
    vault of a Forge, the task file exists there."""
    folder = (config or {}).get('tasksDir', 'tasks')
    name = f'Task {task}.md'
    rel = inside(root, folder)
    if rel is None:
        path = (root / folder / name).as_posix()
        if not Path(path).is_file():
            rep.fail(1, f'commit message L{no} - {path} does not exist: give a task or a chore that has a file')
        return
    path = f'{rel}/{name}'
    if git(root, 'cat-file', '-e', f':{path}', ok=True).returncode:
        rep.fail(1, f'commit message L{no} - {path} is not in the index: give a task or a chore that has a file')


def rule1(root, config, lines, rep):
    subject = next(((i, l) for i, l in lines if l.strip()), None)
    if subject is None:
        return
    no, line = subject
    m = SUBJECT.match(line)
    if not m:
        rep.fail(1, f'commit message L{no} - the subject does not start with "task N: ", "task N.M: ", '
                    f'"chore <name>: " or "spike yymmdd.N: ": start it with the primary task')
        return
    if m.group('spike'):
        spike_subject(root, config, no, m.group('spike'), rep)
        return
    if m.group('task'):
        task_subject(root, config, no, m.group('task'), rep)
        return
    path = f'chores/{m.group("chore")}.md'
    if git(root, 'cat-file', '-e', f':{path}', ok=True).returncode == 0:
        return
    agency_chore(root, config, no, m.group('chore'), rep)


def rule2(lines, rep):
    for no, line in lines:
        if CO_AUTHOR.match(line):
            rep.fail(2, f'commit message L{no} - "Co-Authored-By:" is not permitted: remove the line')


def rule3(root, changes, lines, rep):
    common = common_in_repo(root)
    if common is None:
        return
    changes_md = f'{common}/CHANGES.md'
    touched = [p for _, p in changes if p.startswith(common + '/')]
    if not touched or any(p == changes_md for p in touched):
        return
    for _, line in lines:
        m = NO_FORGE.match(line.strip())
        if m and m.group('cause').strip():
            return
    rep.warn(3, f'{common}/ changed, CHANGES.md did not: add an entry, or add "No Forge change: <cause>" '
                f'to the commit message')


def rule4(root, message_file, rep):
    script = COMMON / 'scripts' / 'check_change_tree.py'
    r = subprocess.run([sys.executable, str(script), '--root', str(root), '--message', str(message_file)],
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    for line in r.stdout.splitlines():
        level = line[1:5]
        if level in ('FAIL', 'WARN'):
            # its rule numbers are those of check_change_tree.md, not of hooks.md
            line = line.replace('] rule ', '] check_change_tree.md rule ', 1)
            rep.lines.append(line)
            if level == 'FAIL':
                rep.fails += 1
            else:
                rep.warns += 1
    if r.returncode == 2:
        rep.fail(4, f'check_change_tree.py cannot run: {r.stderr.strip()}')


def chinese_runs(root):
    """(date, prompts) of each completed run of the chinese skill, from its run records: the old field
    prompt and the new list prompts both give the prompts."""
    out = []
    for f in sorted((root / 'database' / 'skill-runs' / 'chinese').glob('*.yaml')):
        m = RUN_NAME.match(f.name)
        try:
            doc = yaml.safe_load(f.read_text(encoding='utf-8')) or {}
        except (OSError, UnicodeDecodeError, yaml.YAMLError):
            continue
        if not m or not isinstance(doc, dict) or doc.get('result') != 'completed':
            continue
        prompts = [str(doc['prompt'])] if doc.get('prompt') else []
        prompts += [str(p.get('prompt', '')) for p in doc.get('prompts') or [] if isinstance(p, dict)]
        out.append((m.group('date'), prompts))
    return out


def header_quote_only(root, path):
    """True when the staged change of path, against HEAD, changes only lines of its header quote:
    depends_on.py record writes them, and no text to translate changes."""
    r = git(root, 'diff', '--cached', '--unified=0', 'HEAD', '--', path, ok=True)
    if r.returncode:
        return False
    changed = [ln for ln in r.stdout.decode('utf-8', 'replace').splitlines()
               if ln[:1] in '+-' and not ln.startswith(('+++', '---'))]
    return bool(changed) and all(re.match(r'^[+-]> \[', ln) for ln in changed)


def rule13(root, config, changes, lines, rep):
    archives = archive_dirs(root, config)
    twins = [p for st, p in changes if st != 'D' and p.endswith('-tw.md') and not archived(p, archives)]
    if not twins:
        return
    excused = {m.group('path') for _, line in lines if (m := NO_CHINESE.match(line.strip()))}
    runs = chinese_runs(root)
    for twin in twins:
        if twin in excused or header_quote_only(root, twin):
            continue
        source = twin[:-len('-tw.md')] + '.md'
        last = git(root, 'log', '-1', '--format=%cd', '--date=format:%y%m%d', 'HEAD', '--', twin, ok=True)
        since = last.stdout.decode('utf-8').strip() if last.returncode == 0 else ''
        names = (source, str((root / source).resolve()))
        if any(date >= since and any(n in p for p in prompts for n in names) for date, prompts in runs):
            continue
        rep.fail(13, f'{twin} - no completed run of the chinese skill after its last commit names {source}: '
                     f'run /chinese {source}, or add "No chinese run: {twin} - <cause>" to the commit message')


def skill_prefixes(root, config):
    """'<group>/skills/' of each skill group of config.yaml that is in the repository: rule 12 examines the twins there."""
    out = []
    for rel in ((config or {}).get('skillGroups') or {}).values():
        group = inside(root, rel) if rel else None
        if group is not None:
            out.append((group + '/' if group != '.' else '') + 'skills/')
    return out


def parity(root, en, tw):
    """(exit status, output) of check_parity.py --keep on the two files as the index holds them."""
    script = COMMON / 'skills' / 'chinese' / 'scripts' / 'check_parity.py'
    keep = COMMON / 'references' / 'tw-keep-english.md'
    same = all(git(root, 'diff', '--quiet', '--', p, ok=True).returncode == 0 for p in (en, tw))
    with tempfile.TemporaryDirectory() as tmp:
        if same:
            a, b = root / en, root / tw
        else:
            a, b = Path(tmp) / Path(en).name, Path(tmp) / Path(tw).name
            a.write_bytes(git(root, 'cat-file', 'blob', f':{en}', binary=True))
            b.write_bytes(git(root, 'cat-file', 'blob', f':{tw}', binary=True))
        r = subprocess.run([sys.executable, str(script), '--en', str(a), '--tw', str(b), '--keep', str(keep)],
                           capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=root)
    return r.returncode, r.stdout


def rule15(root, config, changes, lines, rep):
    """Outside the directories of the skills: an English file staged without its twin is a WARN, and a
    staged twin that check_parity.py --keep fails is a FAIL."""
    prefixes = skill_prefixes(root, config) + archive_dirs(root, config)
    outside = [(st, p) for st, p in changes if p.endswith('.md') and not any(p.startswith(x) for x in prefixes)]
    if not outside:
        return
    paths = {p for _, p in changes}
    excused = {m.group('path') for _, line in lines if (m := NO_TWIN.match(line.strip()))}
    for st, p in outside:
        if st == 'D' or p.endswith('-tw.md'):
            continue
        twin = p[:-len('.md')] + '-tw.md'
        if twin in paths or twin in excused or git(root, 'cat-file', '-e', f':{twin}', ok=True).returncode:
            continue
        rep.warn(15, f'{p} changed, and {twin} did not: put the change into the twin through the chinese skill, '
                     f'or add "No twin change: {twin} - <cause>" to the commit message')
    for st, tw in outside:
        if st == 'D' or not tw.endswith('-tw.md'):
            continue
        en = tw[:-len('-tw.md')] + '.md'
        if git(root, 'cat-file', '-e', f':{en}', ok=True).returncode or header_quote_only(root, tw):
            continue
        code, out = parity(root, en, tw)
        if code == 1:
            rep.fail(15, f'{tw} - check_parity.py gives exit 1: correct the twin through the chinese skill')
            rep.lines += ['    ' + ln for ln in out.splitlines() if ln.startswith('[FAIL]')][:6]
        elif code:
            rep.fail(15, f'{tw} - check_parity.py cannot run, exit {code}: {out.strip()[-200:]}')
        else:
            warned = [ln for ln in out.splitlines() if ln.startswith('[WARN]')]
            if warned:
                rep.warn(15, f'{tw} - check_parity.py gives {len(warned)} warning(s): read each one')
                rep.lines += ['    ' + ln for ln in warned[:6]]


def commit_msg(root, message_file):
    rep = Report('commit-msg')
    text = Path(message_file).read_text(encoding='utf-8')
    lines = message_lines(text)
    changes = staged(root)
    config = load_config(root)
    rule1(root, config, lines, rep)
    rule2(lines, rep)
    rule3(root, changes, lines, rep)
    rule4(root, message_file, rep)
    rule13(root, config, changes, lines, rep)
    rule15(root, config, changes, lines, rep)
    return rep.done()


def main(argv):
    if not argv or argv[0] not in ('pre-commit', 'commit-msg') or (argv[0] == 'commit-msg' and len(argv) < 2):
        print('usage: hooks.py pre-commit | hooks.py commit-msg FILE', file=sys.stderr)
        return 1
    try:
        root = Path(git(Path.cwd(), 'rev-parse', '--show-toplevel').strip())
        return pre_commit(root) if argv[0] == 'pre-commit' else commit_msg(root, argv[1])
    except (RuntimeError, OSError, yaml.YAMLError) as e:
        print(f'[FAIL] hooks: {e}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
