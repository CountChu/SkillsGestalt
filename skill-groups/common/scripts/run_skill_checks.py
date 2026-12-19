#!/usr/bin/env python3
"""Run the checks of a skill that a program can do: the rule script of run_skill_checks.md.

Each rule this script applies, with its cause, exceptions and examples, is in run_skill_checks.md
beside it; a message names the rule by its number there.

  python run_skill_checks.py SKILL ...       a name of a skill, or the path of its directory

  --files PATH ...    the changed files for check_change_tree.py, from the workspace root;
                      default: the files that git status gives in the directory of the skill,
                      or with --index, the staged files in it
  --skip RULES        the rules not to do, for example 3,6: rule 12 of hooks.md skips the two
                      that rules 8 and 4 of hooks.md do
  --index             examine the files that the commit contains: a copy of the index in a new
                      temporary directory, with the config.yaml of the workspace
  --timeout SECONDS   the time that one command can take, default 600
  --root DIR          the workspace, default the git top level of the current directory

For each skill, in this sequence:
  rule 2  check_parity.py for each X-tw.md of the skill with its X.md
  rule 3  depends_on.py check --config config.yaml on the README.md of the skill
  rule 4  run_tests.py on the directory of the skill, when it has a test_*.py or a test_*.js
  rule 5  each command of the ```checks block of the README.md
  rule 6  check_change_tree.py --files with the changed files
  rule 7  lint_skill.py of check-skill on the skill

Each check prints one line, [PASS], [WARN] or [FAIL]; a check that fails is followed by its last
lines. The last line gives the verdict.
Exit 0 when no FAIL was found, 1 when one was, 2 when the script cannot run.
"""
import argparse
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    import yaml
except ImportError:
    print(f'{sys.executable} has no PyYAML: pip install pyyaml', file=sys.stderr)
    sys.exit(2)

TAIL = 15     # the number of lines that a failed check shows
HERE = Path(__file__).resolve().parent
PARITY = HERE.parent / 'skills' / 'chinese' / 'scripts' / 'check_parity.py'
KEEP = HERE.parent / 'references' / 'tw-keep-english.md'
DEPENDS_ON = HERE / 'depends_on.py'
RUN_TESTS = HERE / 'run_tests.py'
CHANGE_TREE = HERE / 'check_change_tree.py'
LINT = HERE.parent / 'skills' / 'check-skill' / 'scripts' / 'lint_skill.py'
SKIP = {'__pycache__', 'node_modules'}
FENCE_RE = re.compile(r'^(`{3,})\s*checks\s*$')


class Run:
    def __init__(self, root, timeout, skip=(), git_root=None, index=False):
        self.root, self.timeout, self.skip = root, timeout, set(skip)
        self.git_root, self.index = git_root or root, index
        self.fails = self.warns = self.checks = 0

    def line(self, kind, text, out=''):
        self.checks += 1
        print(f'[{kind}] {text}')
        if kind == 'FAIL':
            self.fails += 1
            for ln in out.rstrip().split('\n')[-TAIL:] if out.strip() else []:
                print('    ' + ln)
        elif kind == 'WARN':
            self.warns += 1

    def cmd(self, args):
        """(exit status, output) of a command, from the workspace root; None when it did not end."""
        try:
            r = subprocess.run(args, cwd=self.root, capture_output=True, text=True, encoding='utf-8',
                               errors='replace', timeout=self.timeout)
        except subprocess.TimeoutExpired:
            return None, ''
        except OSError as e:
            return 127, str(e)
        return r.returncode, (r.stdout or '') + (r.stderr or '')

    def rel(self, p):
        return p.relative_to(self.root).as_posix() if p.is_relative_to(self.root) else str(p)


def skill_dir(root, config, name):
    """The directory of a skill (rule 1): a path, or the first skill group of skillGroups that has the name."""
    p = (Path.cwd() / name).resolve()
    if p.is_dir() and (p / 'SKILL.md').is_file():
        return p
    for rel in (config.get('skillGroups') or {}).values():
        if not rel:      # a group with no path, such as an empty external:
            continue
        d = (root / rel / 'skills' / name).resolve()
        if d.is_dir():
            return d
    return None


def checks_block(readme):
    """The commands of the ```checks block of a README.md (rule 5), or a str that tells why it cannot be read."""
    lines = readme.read_text(encoding='utf-8').split('\n')
    cmds, inside, fence, start = [], False, '', 0
    for i, ln in enumerate(lines, 1):
        if not inside:
            m = FENCE_RE.match(ln)
            if m:
                if start:
                    return f'line {i}: a second checks block: put each command in the block at line {start}'
                inside, fence, start = True, m.group(1), i
            continue
        if ln.strip() == fence:
            inside = False
        elif ln.strip() and not ln.strip().startswith('#'):
            cmds.append((i, ln.strip()))
    if inside:
        return f'line {start}: the checks block has no closing {fence}'
    return cmds


def changed(run, d):
    """The files that git status gives in the directory d, from the workspace root (rule 6); with --index,
    the staged files in it."""
    rel = run.rel(d)
    if run.index:
        r = subprocess.run(['git', '-C', str(run.git_root), 'diff', '--cached', '--name-only', '-z', '--', rel],
                           capture_output=True, text=True, encoding='utf-8')
        return None if r.returncode else sorted(p for p in r.stdout.split('\0') if p)
    code, out = run.cmd(['git', 'status', '--porcelain', '-z', '--untracked-files=all', '--', str(d)])
    if code != 0:
        return None
    paths = []
    entries = out.split('\0')
    i = 0
    while i < len(entries):
        e = entries[i]
        if e:
            paths.append(e[3:])
            if e[0] in 'RC':
                i += 1      # the second path of a rename
        i += 1
    return sorted(paths)


def check_skill(run, d, files):
    name = run.rel(d)
    readme = d / 'README.md'
    if not readme.is_file():
        run.line('FAIL', f'rule 1: {name} - it has no README.md: give the directory of a skill')
        return

    # rule 2: each twin
    twins = [] if 2 in run.skip else sorted(x for x in d.rglob('*-tw.md') if not SKIP & set(x.parts))
    for tw in twins:
        en = tw.with_name(tw.name[:-len('-tw.md')] + '.md')
        if not en.is_file():
            run.line('FAIL', f'rule 2: {run.rel(tw)} - there is no {en.name} beside it: give the twin an English file, or remove it')
            continue
        keep = ['--keep', str(KEEP)] if KEEP.is_file() else []
        code, out = run.cmd([sys.executable, str(PARITY), '--en', str(en), '--tw', str(tw), *keep])
        warned = [ln for ln in out.split('\n') if ln.startswith('[WARN]')]
        if code == 0 and warned:
            run.line('WARN', f'rule 2: {run.rel(tw)} - check_parity.py gives {len(warned)} warning(s), the first: '
                             f'{warned[0][7:][:120]}: read each one, and correct the twin through the chinese skill')
        elif code == 0:
            run.line('PASS', f'rule 2: check_parity.py {run.rel(en)} with {tw.name}')
        else:
            run.line('FAIL', f'rule 2: {run.rel(tw)} - check_parity.py gives exit {code}: correct the twin through the chinese skill', out)

    # rule 3: the header quote of the README.md
    code, out = (None, '') if 3 in run.skip else run.cmd([sys.executable, str(DEPENDS_ON), 'check', str(readme),
                                                               '--config', str(run.root / 'config.yaml')])
    if 3 in run.skip:
        pass
    elif code == 0:
        run.line('PASS', f'rule 3: depends_on.py check {run.rel(readme)}')
    elif code == 1:
        bad = [ln for ln in out.split('\n') if ln.startswith('[') and not ln.startswith('[UNCHANGED]')]
        run.line('WARN', f'rule 3: {run.rel(readme)} - {len(bad)} dependency(ies) changed or have no record: '
                         'read each change, and then record it with depends_on.py record')
        for ln in bad:
            print('    ' + ln)
    else:
        run.line('FAIL', f'rule 3: {run.rel(readme)} - depends_on.py check gives exit {code}: correct the header quote', out)

    # rule 4: the test scripts
    tests = [] if 4 in run.skip else [x for pat in ('test_*.py', 'test_*.js') for x in d.rglob(pat) if not SKIP & set(x.parts)]
    if tests:
        code, out = run.cmd([sys.executable, str(RUN_TESTS), str(d), '--root', str(run.root), '--timeout', str(run.timeout)])
        if code is None:
            run.line('FAIL', f'rule 4: {name} - run_tests.py did not end in {run.timeout:g} s: run it alone')
        elif code != 0:
            run.line('FAIL', f'rule 4: {name} - run_tests.py gives exit {code}: run it alone, and read its [FAIL] lines', out)
        elif '[WARN]' in out:
            run.line('WARN', f'rule 4: {name} - run_tests.py gives a WARN: read it')
            for ln in out.split('\n'):
                if ln.startswith('[WARN]'):
                    print('    ' + ln)
        else:
            run.line('PASS', f'rule 4: run_tests.py {name}, {len(tests)} test script(s)')

    # rule 5: the checks block
    cmds = [] if 5 in run.skip else checks_block(readme)
    if isinstance(cmds, str):
        run.line('FAIL', f'rule 5: {run.rel(readme)} - {cmds}')
    else:
        for i, c in cmds:
            try:
                args = [a.replace('{python}', sys.executable).replace('{skill}', name) for a in shlex.split(c)]
            except ValueError as e:
                run.line('FAIL', f'rule 5: {run.rel(readme)}:{i} - the command cannot be read ({e}): correct its quotes')
                continue
            code, out = run.cmd(args)
            if code == 0:
                run.line('PASS', f'rule 5: {c}')
            elif code is None:
                run.line('FAIL', f'rule 5: {run.rel(readme)}:{i} - the command did not end in {run.timeout:g} s: {c}')
            else:
                run.line('FAIL', f'rule 5: {run.rel(readme)}:{i} - the command gives exit {code}: {c}', out)

    # rule 7: the lint rules of check-skill
    if 7 not in run.skip:
        code, out = run.cmd([sys.executable, str(LINT), str(d), '--root', str(run.root)])
        lint_fails = [ln for ln in out.split('\n') if ln.startswith('[FAIL]')]
        lint_warns = [ln for ln in out.split('\n') if ln.startswith('[WARN]')]
        if code is None:
            run.line('FAIL', f'rule 7: {name} - lint_skill.py did not end in {run.timeout:g} s: run it alone')
        elif code == 2 or (code != 0 and not lint_fails):
            run.line('FAIL', f'rule 7: {name} - lint_skill.py cannot run, exit {code}: run it alone', out)
        else:
            for ln in lint_fails:
                run.line('FAIL', 'rule 7: lint_skill.md ' + ln[len('[FAIL] '):])
            if lint_warns:
                run.line('WARN', f'rule 7: {name} - lint_skill.py gives {len(lint_warns)} WARN: run it alone, and read them')
            if not lint_fails and not lint_warns:
                run.line('PASS', f'rule 7: lint_skill.py {name}')

    # rule 6: the change tree
    if 6 in run.skip:
        return
    if files is None:
        files = changed(run, d)
        if files is None:
            run.line('FAIL', f'rule 6: {name} - git status did not complete: give --files')
            return
    if not files:
        print(f'[INFO] rule 6: {name} - no changed file, so check_change_tree.py does not run')
        return
    code, out = run.cmd([sys.executable, str(CHANGE_TREE), '--root', str(run.root), '--files', *files])
    verdict = next((ln for ln in reversed(out.split('\n')) if ln.startswith('verdict:')), '')
    if code == 0 and verdict.startswith('verdict: WARN'):
        run.line('WARN', f'rule 6: {name} - check_change_tree.py gives a WARN for {len(files)} changed file(s): '
                         'change each file that it names, or tell why not in the commit message')
        for ln in out.split('\n'):
            if ln.startswith('[WARN]'):
                print('    ' + ln)
    elif code == 0:
        run.line('PASS', f'rule 6: check_change_tree.py with {len(files)} changed file(s)')
    else:
        run.line('FAIL', f'rule 6: {name} - check_change_tree.py gives exit {code}: change each file that it names', out)


def main(argv=None):
    ap = argparse.ArgumentParser(description='Run the checks of a skill that a program can do (run_skill_checks.md).')
    ap.add_argument('skills', nargs='+')
    ap.add_argument('--files', nargs='+')
    ap.add_argument('--timeout', type=float, default=600)
    ap.add_argument('--root', type=Path)
    ap.add_argument('--skip', default='')
    ap.add_argument('--index', action='store_true')
    a = ap.parse_args(argv)
    try:
        skip = {int(x) for x in a.skip.replace(' ', '').split(',') if x}
    except ValueError:
        skip = {0}
    if not skip <= {2, 3, 4, 5, 6, 7}:
        print(f'run_skill_checks.py: --skip {a.skip}: give the numbers of rules 2 to 7, for example 3,6', file=sys.stderr)
        return 2
    top = str(a.root) if a.root else subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True,
                                                    text=True, encoding='utf-8').stdout.strip()
    if not top:
        print('run_skill_checks.py: not in a git work tree: give --root', file=sys.stderr)
        return 2
    root = Path(top).resolve()
    try:
        config = yaml.safe_load((root / 'config.yaml').read_text(encoding='utf-8')) or {}
    except (OSError, yaml.YAMLError) as e:
        print(f'run_skill_checks.py: {e}', file=sys.stderr)
        return 2

    copy = None
    if a.index:
        # the files that the commit contains, and the config.yaml, which git does not keep
        copy = Path(tempfile.mkdtemp(prefix='run_skill_checks-')).resolve()
        r = subprocess.run(['git', '-C', str(root), 'checkout-index', '-a', f'--prefix={copy}/'], capture_output=True, text=True)
        if r.returncode:
            shutil.rmtree(copy, ignore_errors=True)
            print(f'run_skill_checks.py: git checkout-index: {r.stderr.strip()}', file=sys.stderr)
            return 2
        shutil.copy2(root / 'config.yaml', copy / 'config.yaml')
        (copy / '.obsidian').mkdir(exist_ok=True)      # the vault that a [[Name]] link of a header quote is found in
    run = Run(copy or root, a.timeout, skip, git_root=root, index=a.index)
    try:
        for s in a.skills:
            p = (Path.cwd() / s).resolve()
            if copy and p.is_dir() and p.is_relative_to(root):
                s = str(copy / p.relative_to(root))
            d = skill_dir(run.root, config, s)
            if d is None:
                run.line('FAIL', f'rule 1: {Path(s).name if copy else s} - no skill group of skillGroups has this skill: give the name of a skill, or the path of its directory')
                continue
            check_skill(run, d, a.files)
    finally:
        if copy:
            shutil.rmtree(copy, ignore_errors=True)

    verdict = 'FAIL' if run.fails else 'WARN' if run.warns else 'PASS'
    print(f'verdict: {verdict} - {len(a.skills)} skill(s), {run.checks} check(s), {run.fails} failure(s), {run.warns} warning(s)')
    return 1 if run.fails else 0


if __name__ == '__main__':
    sys.exit(main())
