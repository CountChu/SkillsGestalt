#!/usr/bin/env python3
"""Check a commit against the change trees of the skills: the rule script of check_change_tree.md.

Each rule this script applies, with its cause, exceptions and examples, is in check_change_tree.md
beside it; a message names the rule by its number there.

  python check_change_tree.py                       the staged files, with no commit message
  python check_change_tree.py --message FILE        the staged files and that commit message,
                                                    as the commit-msg hook passes it
  python check_change_tree.py --commit REV          the files and the message of a commit made
  python check_change_tree.py --files A B ...       those files, for a test; --message may join

With no --files, the script reads each file of the workspace from the index, or from the commit of
--commit, not from the working tree (rule 6). A file outside the workspace, such as the common skill
group of a Forge, it reads from the disk.

  --root DIR      the workspace, default the git top level of the current directory
  --config FILE   its config.yaml, default <root>/config.yaml

Exit 0 when no FAIL was found, 1 when one was, 2 when the script cannot run.
"""
import argparse
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath

try:
    import yaml
except ImportError:
    print(f'{sys.executable} has no PyYAML: pip install pyyaml', file=sys.stderr)
    sys.exit(2)

HEADING = '# When the Skill Is Changed'
AT_GESTALT_ROOT = ' at the root of SkillsGestalt'
BRANCH = re.compile(r'^(?P<lead>[ │]*)(?P<branch>[├└]─)(?P<arrow>⇄|─▶)? ?(?P<rest>.*)$')
ROOT_PATH = re.compile(r'^[\w.-]+(/[\w.-]+)+$')
SPLIT = re.compile(r', | and ')
NOTE = re.compile(r'\s*\([^()]*\)$')     # a note in parentheses after a path (rules 2 and 4)
NO_CHANGE = re.compile(r'^No change:\s*(?P<body>.*)$')


class Fault(Exception):
    pass


@dataclass
class Target:
    written: str          # the path as the tree writes it, the line's directory added to a short name
    path: PurePosixPath   # the path from the workspace root, or an absolute one outside it
    in_repo: bool


@dataclass
class Pair:
    readme: str           # <skill>/README.md
    line: int
    parents: list         # the Targets of its root: the root file, or the files of the ⇄ line above
    targets: list = field(default_factory=list)


@dataclass
class Finding:
    level: str            # WARN or FAIL
    rule: int
    where: str
    text: str

    def __str__(self):
        return f'[{self.level}] rule {self.rule}: {self.where} - {self.text}'


class Source:
    """Where the script reads the files of the workspace (rule 6): the working tree when rev is None,
    the index when rev is '', else the commit rev. A file outside the workspace is always on the disk."""

    def __init__(self, root: Path, rev=None):
        self.root, self.rev, self.names, self.dirs = root, rev, None, set()
        if rev == '':
            self.names = set(git(root, 'ls-files', '-z').split('\0'))
        elif rev is not None:
            self.names = set(git(root, 'ls-tree', '-r', '--name-only', '-z', rev).split('\0'))
        if self.names is not None:
            self.names.discard('')
            for n in self.names:
                self.dirs.update(str(d) for d in PurePosixPath(n).parents)

    def rel(self, full: Path):
        """The path from the workspace root, or None when the path is outside it."""
        try:
            return full.resolve().relative_to(self.root.resolve()).as_posix()
        except ValueError:
            return None

    def exists(self, full: Path) -> bool:
        rel = self.rel(full)
        if self.names is None or rel is None:
            return full.exists()
        return rel in self.names or rel in self.dirs

    def is_file(self, full: Path) -> bool:
        rel = self.rel(full)
        if self.names is None or rel is None:
            return full.is_file()
        return rel in self.names

    def subdirs(self, full: Path):
        """The directories in a directory, sorted."""
        rel = self.rel(full)
        if self.names is None or rel is None:
            return sorted(p for p in full.iterdir() if p.is_dir()) if full.is_dir() else []
        lead = '' if rel == '.' else rel + '/'
        return sorted(full / d[len(lead):] for d in self.dirs
                      if d.startswith(lead) and d != rel and d != '.' and '/' not in d[len(lead):])

    def read(self, full: Path) -> str:
        rel = self.rel(full)
        if self.names is None or rel is None:
            return full.read_text(encoding='utf-8')
        r = subprocess.run(['git', '-C', str(self.root), 'show', f'{self.rev}:{rel}'], capture_output=True)
        if r.returncode:
            raise Fault(f'git show {self.rev}:{rel}: {r.stderr.decode("utf-8", "replace").strip()}')
        return r.stdout.decode('utf-8')


class Resolver:
    """Turns a path of a change tree into a path of the workspace (rule 3)."""

    def __init__(self, root: Path, config: dict, source: Source):
        self.root, self.source = root, source
        groups = config.get('skillGroups') or {}
        self.groups = [(name, (root / p).resolve()) for name, p in groups.items() if p]   # not a group with no path
        common = dict(self.groups).get('common')
        if common is None:
            raise Fault('config.yaml has no skillGroups.common')
        self.common = common
        self.gestalt = common.parent.parent
        self.skills = {}
        for _, g in self.groups:
            for s in source.subdirs(g / 'skills'):
                self.skills.setdefault(s.name, s)

    def resolve(self, written: str) -> Target:
        text = written
        at_gestalt = text.endswith(AT_GESTALT_ROOT)
        if at_gestalt:
            text = text[: -len(AT_GESTALT_ROOT)]
            full = self.gestalt / text
        else:
            first, _, rest = text.partition('/')
            if first == 'common':
                full = self.common / rest
            elif first in self.skills:
                full = self.skills[first] / rest
            else:
                full = self.root / text
        full = full.resolve()
        try:
            rel = PurePosixPath(full.relative_to(self.root.resolve()).as_posix())
            return Target(text, rel, True)
        except ValueError:
            return Target(text, PurePosixPath(full.as_posix()), False)

    def exists(self, t: Target) -> bool:
        p = self.root / t.path if t.in_repo else Path(str(t.path))
        return self.source.exists(p)


def readmes(resolver: Resolver):
    """Each README.md of a skill of skillGroups (rule 4), as (name shown, path, the skill directory from
    the workspace root, or None when it is outside the workspace)."""
    seen = set()
    for _, g in resolver.groups:
        for s in resolver.source.subdirs(g / 'skills'):
            r = s / 'README.md'
            if resolver.source.is_file(r) and s.name not in seen:
                seen.add(s.name)
                yield f'{s.name}/README.md', r, resolver.source.rel(s)


def tree_lines(text: str):
    """The first fenced block after the heading of rule 4, as (line number, line)."""
    lines = text.split('\n')
    try:
        start = next(i for i, l in enumerate(lines) if l.strip() == HEADING)
    except StopIteration:
        return None
    i = start + 1
    while i < len(lines) and not lines[i].startswith('```'):
        if lines[i].startswith('#'):
            return None
        i += 1
    if i == len(lines):
        return None
    out = []
    for j in range(i + 1, len(lines)):
        if lines[j].startswith('```'):
            return out
        out.append((j + 1, lines[j]))
    return out


def split_files(spec: str):
    """The files of a ⇄ line (rule 2): None when a part is not a path."""
    head = spec.split(': ', 1)[0].rstrip(':').strip()
    at_gestalt = head.endswith(AT_GESTALT_ROOT)
    if at_gestalt:
        head = head[: -len(AT_GESTALT_ROOT)]
    parts = [NOTE.sub('', p.strip()) for p in SPLIT.split(head)]
    if not parts or any(not p or ' ' in p for p in parts):
        return None
    first = PurePosixPath(parts[0])
    files = [parts[0]] + [p if '/' in p else str(first.parent / p) for p in parts[1:]]
    if at_gestalt:
        files = [f + AT_GESTALT_ROOT for f in files]
    return files


def parse_tree(readme: str, lines, resolver: Resolver, findings: list, scoped=True, commit_files=frozenset()):
    """The ⇄ lines of one tree, each with the Targets of its root (rule 1 to rule 3). A tree that is not
    scoped (rule 6) gives a FAIL only for a file that the commit removes."""
    pairs = []
    stack = []            # (column, Targets or None): the open lines above, root at column -1
    for no, line in lines:
        if not line.strip():
            continue
        if not line.startswith((' ', '│', '├', '└')):
            head = NOTE.sub('', line.split(': ', 1)[0].strip())   # a note in parentheses after the path of a root (rule 4)
            root = None
            if ROOT_PATH.match(head):
                t = resolver.resolve(head)
                if resolver.exists(t):
                    root = [t]
                elif scoped or changed(t, commit_files):
                    findings.append(Finding('FAIL', 3, f'{readme} L{no}',
                                            f'{t.written} is not in the repository: write its new path, or remove the line'))
            stack = [(-1, root)]
            continue
        m = BRANCH.match(line)
        if not m:
            continue      # a note under a line
        col = len(m.group('lead'))
        while stack and stack[-1][0] >= col:
            stack.pop()
        if m.group('arrow') != '⇄':
            stack.append((col, None))
            continue
        parent = next((ts for _, ts in reversed(stack) if ts), None)
        files = split_files(m.group('rest'))
        if files is None:
            name = m.group('rest').split(': ', 1)[0]
            if scoped:
                findings.append(Finding('FAIL', 2, f'{readme} L{no}',
                                        f'"{name}" is not a path: write the path, or make the line a note with no arrow'))
            stack.append((col, None))
            continue
        targets = []
        for f in files:
            t = resolver.resolve(f)
            if resolver.exists(t):
                targets.append(t)
            elif scoped or changed(t, commit_files):
                findings.append(Finding('FAIL', 3, f'{readme} L{no}',
                                        f'{t.written} is not in the repository: write its new path, or remove the line'))
        stack.append((col, targets or None))
        if parent and targets:
            pairs.append(Pair(readme, no, parent, targets))
    return pairs


def changed(t: Target, files: set) -> bool:
    if not t.in_repo:
        return False
    p = str(t.path)
    return p in files or any(f.startswith(p + '/') for f in files)


def git(root: Path, *args) -> str:
    r = subprocess.run(['git', '-C', str(root), *args], capture_output=True, text=True)
    if r.returncode:
        raise Fault(f'git {" ".join(args)}: {r.stderr.strip()}')
    return r.stdout


def no_change_lines(message: str):
    """The No change: lines of a commit message (rule 5), as (line number, path, cause)."""
    out = []
    for i, line in enumerate(message.split('\n'), 1):
        if line.startswith('#'):
            continue
        m = NO_CHANGE.match(line.strip())
        if m:
            path, sep, cause = m.group('body').partition(' - ')
            out.append((i, path.strip(), cause.strip() if sep else ''))
    return out


def in_scope(readme: Path, skill, files: set, source: Source) -> bool:
    """True when the commit changes the README.md or a file of its skill (rule 6)."""
    rel = source.rel(readme)
    return skill is not None and (rel in files or any(f.startswith(skill + '/') for f in files))


def run(root: Path, config: dict, files: set, message: str, rev=None):
    source = Source(root, rev)
    resolver = Resolver(root, config, source)
    findings, pairs, trees = [], [], 0
    for name, path, skill in readmes(resolver):
        lines = tree_lines(source.read(path))
        if lines is None:
            continue
        trees += 1
        pairs += parse_tree(name, lines, resolver, findings, in_scope(path, skill, files, source), files)

    missed = []           # (Pair, parent changed, Target) of rule 1
    for p in pairs:
        src = next((t for t in p.parents if changed(t, files)), None)
        if src is None:
            continue
        for t in p.targets:
            if not changed(t, files):
                missed.append((p, src, t))

    excused = set()
    for no, path, cause in no_change_lines(message):
        t = resolver.resolve(path)
        if not cause:
            findings.append(Finding('FAIL', 5, f'commit message L{no}',
                                    f'"No change: {path}" has no cause: add " - <cause>"'))
        elif not any(m[2].path == t.path for m in missed):
            findings.append(Finding('FAIL', 5, f'commit message L{no}',
                                    f'{path} is not a file that rule 1 gives for this commit: remove the line'))
        else:
            excused.add(t.path)

    for p, src, t in missed:
        if t.path in excused:
            continue
        findings.append(Finding('WARN', 1, f'{p.readme} L{p.line}',
                                f'{src.written} changed, {t.written} did not: change it, or add '
                                f'"No change: {t.written} - <cause>" to the commit message'))
    return trees, findings


def main(argv=None):
    ap = argparse.ArgumentParser(description='Check a commit against the change trees of the skills (check_change_tree.md).')
    ap.add_argument('--root', type=Path)
    ap.add_argument('--config', type=Path)
    src = ap.add_mutually_exclusive_group()
    src.add_argument('--commit')
    src.add_argument('--files', nargs='+')
    ap.add_argument('--message', type=Path, help='the commit message file, as the commit-msg hook gives it')
    a = ap.parse_args(argv)
    try:
        root = (a.root or Path(git(Path.cwd(), 'rev-parse', '--show-toplevel').strip())).resolve()
        config = yaml.safe_load((a.config or root / 'config.yaml').read_text(encoding='utf-8')) or {}
        message = a.message.read_text(encoding='utf-8') if a.message else ''
        rev = None if a.files else a.commit or ''
        if a.commit:
            files = set(git(root, 'diff-tree', '--no-commit-id', '--name-only', '-r', '-z', a.commit).split('\0'))
            if not a.message:
                message = git(root, 'log', '-1', '--format=%B', a.commit)
        elif a.files:
            files = {PurePosixPath(Path(f).resolve().relative_to(root).as_posix()).as_posix()
                     if Path(f).is_absolute() else f for f in a.files}
        else:
            files = set(git(root, 'diff', '--cached', '--name-only', '-z').split('\0'))
        files.discard('')
        trees, findings = run(root, config, files, message, rev)
    except (Fault, OSError, yaml.YAMLError) as e:
        print(f'check_change_tree.py: {e}', file=sys.stderr)
        return 2
    def order(f):
        name, _, line = f.where.rpartition(' L')
        return (f.level != 'FAIL', f.rule, name, int(line) if line.isdigit() else 0)
    for f in sorted(findings, key=order):
        print(f)
    fails = sum(f.level == 'FAIL' for f in findings)
    warns = len(findings) - fails
    verdict = 'FAIL' if fails else 'WARN' if warns else 'PASS'
    print(f'verdict: {verdict} - {trees} change tree(s), {fails} failure(s), {warns} warning(s)')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
