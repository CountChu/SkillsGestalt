#!/usr/bin/env python3
"""Commit only your own changes, when other sessions change the same working tree: the rule script of
commit_own.md beside it.

Each rule, with its cause, exceptions and examples, is in commit_own.md; a stop names the rule by its number
there. task-rules.md and chore-rules.md tell each agent to commit with this script:

  python commit_own.py -m "task N: ..." [-m "..."] [--file PATH]... [--edits EDITS.json]
  python commit_own.py -F MESSAGE_FILE ...       the message from a file
  add --dry-run to print what it would commit, and stage nothing

  --file PATH     the whole file in the working tree is yours: a new file, a file only you change, or a file
                  that you removed; the index takes it as it is, bytes for bytes
  --edits FILE    a JSON object {"path": [["first text", "second text"], ...]}: your changes to a file;
                  each first text must be once in the file at HEAD, and its second text in the working tree;
                  the blob is the file at HEAD with these replacements, so the lines of other sessions stay out.
                  When the file at HEAD has CRLF line ends, a line end in the texts is written CRLF too.

Before it stages anything, it stops when the index is not empty, when the branch is not the workBranch of
config.yaml, or when a replacement is not found once. It records HEAD, stages the blobs, and commits with
git commit, so the git hooks of hooks/hooks.md run; when HEAD moved meanwhile, when the index holds a path of a
different session, or the commit fails, it takes
its paths out of the index again and stops, so the index is empty after each failure.
In a repository with no commit yet, each path is new: it takes only --file, and it stops when a HEAD comes
before its commit.
Exit 0 committed (or --dry-run), 1 the commit failed or a check stopped it, 2 the arguments are wrong.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, 'reconfigure'):
        _stream.reconfigure(encoding='utf-8')


class Stop(Exception):
    """A rule of commit_own.md stops the script: the number of the rule, and what to do."""

    def __init__(self, rule, text):
        super().__init__(f'[FAIL] rule {rule}: {text}')


def git(root, *args, data=None, ok=False):
    r = subprocess.run(['git', '-C', str(root), *args], input=data, capture_output=True)
    if r.returncode and not ok:
        raise Stop(5, f'git {" ".join(args)}: {r.stderr.decode("utf-8", "replace").strip()}')
    return r


def head_blob(root, path):
    """(bytes, mode) of the file at HEAD, or (None, None) when HEAD has no such file."""
    r = git(root, 'ls-tree', 'HEAD', '--', path, ok=True)
    line = r.stdout.decode('utf-8').strip()
    if not line:
        return None, None
    mode = line.split()[0]
    return git(root, 'cat-file', 'blob', f'HEAD:{path}').stdout, mode


def head_commit(root):
    """The commit of HEAD, or None in a repository with no commit yet."""
    return git(root, 'rev-parse', '--verify', '--quiet', 'HEAD', ok=True).stdout.decode().strip() or None


def work_branch(root):
    try:
        import yaml
    except ImportError:
        return None
    cfg = root / 'config.yaml'
    if not cfg.is_file():
        return None
    return (yaml.safe_load(cfg.read_text(encoding='utf-8')) or {}).get('workBranch')


def plan(root, files, edits):
    """The entries to stage: (path, bytes or None for a removal, mode)."""
    out = []
    for path in files:
        full = root / path
        _, mode = head_blob(root, path)
        if full.is_file():
            out.append((path, full.read_bytes(), mode or '100644'))
        elif mode:
            out.append((path, None, mode))
        else:
            raise Stop(3, f'{path}: not in the working tree and not at HEAD')
    for path, pairs in edits.items():
        data, mode = head_blob(root, path)
        if data is None:
            raise Stop(3, f'{path}: not at HEAD, so it has no lines of other sessions: give it with --file')
        crlf = b'\r\n' in data
        work = (root / path).read_bytes() if (root / path).is_file() else b''
        for i, pair in enumerate(pairs, 1):
            if not (isinstance(pair, list) and len(pair) == 2 and all(isinstance(s, str) for s in pair)):
                raise Stop(4, f'{path}: edit {i} is not ["first text", "second text"]')
            old, new = (s.replace('\r\n', '\n').encode('utf-8') for s in pair)
            if crlf:
                old, new = old.replace(b'\n', b'\r\n'), new.replace(b'\n', b'\r\n')
            n = data.count(old)
            if n != 1:
                raise Stop(4, f'{path}: edit {i}: its first text is {n} times in the file at HEAD, not once: '
                           'give more of the text around it')
            if new not in work:
                raise Stop(4, f'{path}: edit {i}: its second text is not in the working tree: make the change first')
            data = data.replace(old, new)
        out.append((path, data, mode))
    return out


def unstage(root, paths):
    if paths:
        git(root, 'reset', '-q', '--', *paths, ok=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description='Commit only your own changes (task-rules.md).')
    ap.add_argument('-m', dest='messages', action='append', default=[])
    ap.add_argument('-F', dest='message_file', type=Path)
    ap.add_argument('--file', dest='files', action='append', default=[])
    ap.add_argument('--edits', type=Path)
    ap.add_argument('--root', type=Path)
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args(argv)
    if bool(a.messages) == bool(a.message_file):
        ap.error('give the message with -m, or with -F, not both')
    if not a.files and not a.edits:
        ap.error('give --file or --edits')
    try:
        root = (a.root or Path(git(Path.cwd(), 'rev-parse', '--show-toplevel').stdout.decode().strip())).resolve()
        edits = json.loads(a.edits.read_text(encoding='utf-8')) if a.edits else {}
        if not isinstance(edits, dict):
            raise Stop(3, f'{a.edits}: it must be a JSON object of paths')
        both = set(a.files) & set(edits)
        if both:
            raise Stop(3, f'{", ".join(sorted(both))}: give a path with --file or with --edits, not with the two')

        staged = [s for s in git(root, 'diff', '--cached', '--name-only', '-z').stdout.decode().split('\0') if s]
        if staged:
            raise Stop(1, 'the index is not empty - a different session staged '
                       f'{", ".join(staged)}: wait for its commit, then try again')
        branch = git(root, 'symbolic-ref', '--quiet', '--short', 'HEAD', ok=True).stdout.decode().strip()
        work = work_branch(root)
        if work and branch != work:
            raise Stop(2, f'the branch is {branch or "not a branch"}, not {work}: do "git switch {work}"')

        head = head_commit(root)
        if head is None and edits:
            raise Stop(3, f'{", ".join(sorted(edits))}: the repository has no commit yet, thus each path is new: '
                       'give it with --file, not with --edits')
        entries = plan(root, a.files, edits)
        paths = [p for p, _, _ in entries]
        try:
            for path, data, mode in entries:
                if data is None:
                    git(root, 'update-index', '--remove', '--', path)
                    continue
                sha = git(root, 'hash-object', '-w', '--stdin', data=data).stdout.decode().strip()
                git(root, 'update-index', '--add', '--cacheinfo', f'{mode},{sha},{path}')
            print(git(root, 'diff', '--cached', '--stat').stdout.decode().rstrip())
            if a.dry_run:
                unstage(root, paths)
                print('commit_own.py: --dry-run, nothing committed, the index is empty again')
                return 0
            if head_commit(root) != head:
                raise Stop(5, 'HEAD moved while the blobs were staged: try again')
            now = [s for s in git(root, 'diff', '--cached', '--name-only', '-z').stdout.decode().split('\0') if s]
            others = [s for s in now if s not in paths]
            if others:   # git commit commits the whole index, also a path that a different session staged now
                raise Stop(5, f'a different session staged {", ".join(others)} while the blobs were staged: '
                           'wait for its commit, then try again')
            msg = ['-F', str(a.message_file)] if a.message_file else [x for m in a.messages for x in ('-m', m)]
            r = subprocess.run(['git', '-C', str(root), 'commit', '-q', *msg])
            if r.returncode:
                raise Stop(5, 'git commit did not complete, as the lines above tell')
        except Stop:
            unstage(root, paths)
            raise
        print(git(root, 'log', '-1', '--format=%h %s').stdout.decode().rstrip())
        return 0
    except Stop as e:
        print(f'{e}\ncommit_own.py: nothing is committed, and the index holds none of your paths', file=sys.stderr)
        return 1
    except (OSError, ValueError) as e:
        print(f'commit_own.py: {e}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
