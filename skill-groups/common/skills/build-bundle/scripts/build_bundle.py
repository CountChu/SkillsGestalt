"""Make the git repository of the workspace into one git bundle, and move it to its directory.

    python build_bundle.py [--dest PATH] [--root DIR]

The bundle has all the refs of the repository (git bundle create --all): each branch and each tag.
The script finds the path of the bundle in this sequence:
  1. --dest: a path that ends in .bundle is the bundle; a different path is a directory,
     and the bundle is <directory>/<name of the workspace directory>.bundle.
  2. gestaltBundle in config.local.yaml at the root of the workspace; ~ is the home directory.
Without both, the script stops: give --dest, or set gestaltBundle.
Then the script puts -{mm}, the month of today, before .bundle in each of these paths,
for example SkillsGestalt.bundle becomes SkillsGestalt-12.bundle in December.
Thus each month has its own bundle, and a run overwrites only the bundle of its month of the year before.
The directory of the bundle must be there: the script does not make it.

Without --root, the root of the workspace is the first directory, from the current directory up,
whose config.yaml has skillGroups. The root must also be the root of a git repository.

The script writes <bundle>.tmp first, verifies it with git bundle verify, and only then moves it
over the bundle. Thus a sync tool, for example Dropbox, never sees a bundle that is half written,
and a failure keeps the bundle of the run before.

It prints the bundle, its size, the number of refs, and the branch and commit of HEAD.
Exit codes: 0 done; 2 a usage, root or directory problem; 3 git bundle create or verify failed.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

KEY = 'gestaltBundle'


class Stop(Exception):
    def __init__(self, code: int, message: str):
        super().__init__(message)
        self.code = code


def git(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(['git', *args], cwd=root, capture_output=True, text=True)


def local_bundle(root: Path) -> str | None:
    p = root / 'config.local.yaml'
    if not p.is_file():
        return None
    import yaml
    data = yaml.safe_load(p.read_text(encoding='utf-8')) or {}
    value = data.get(KEY) if isinstance(data, dict) else None
    return str(value) if value else None


def with_month(p: Path, month: int) -> Path:
    return p.with_name(f'{p.stem}-{month:02d}.bundle')


def find_root(start: Path) -> Path:
    for d in (start, *start.parents):
        c = d / 'config.yaml'
        if c.is_file() and re.search(r'^skillGroups\s*:', c.read_text(encoding='utf-8'), re.M):
            return d
    raise Stop(2, f'no config.yaml with skillGroups in {start} or above it: run the script in the workspace, or give --root')


def find_bundle(root: Path, dest: str | None, month: int | None = None) -> tuple[Path, str]:
    month = month or date.today().month
    name = f'{root.name}.bundle'
    if dest:
        p = Path(dest).expanduser()
        source = '--dest'
        if p.suffix != '.bundle':
            p = p / name
    elif (value := local_bundle(root)):
        p, source = Path(value).expanduser(), f'{KEY} of config.local.yaml'
    else:
        raise Stop(2, f'the prompt gives no destination, and config.local.yaml has no {KEY}: give --dest, or set {KEY} in config.local.yaml')
    if not p.parent.is_dir():
        raise Stop(2, f'the directory {p.parent} is not there ({source}): make it, or give a different path')
    return with_month(p, month), source


def build(root: Path, bundle: Path) -> dict:
    tmp = bundle.with_name(bundle.name + '.tmp')
    tmp.unlink(missing_ok=True)
    for args in (('bundle', 'create', str(tmp), '--all'), ('bundle', 'verify', '-q', str(tmp))):
        r = git(root, *args)
        if r.returncode != 0:
            tmp.unlink(missing_ok=True)
            raise Stop(3, f'git {" ".join(args[:2])} failed, and the bundle before stays: '
                          + (r.stderr or r.stdout).strip())
    tmp.replace(bundle)
    heads = git(root, 'bundle', 'list-heads', str(bundle)).stdout.splitlines()
    return {
        'bundle': str(bundle),
        'size': bundle.stat().st_size,
        'refs': len(heads),
        'branch': git(root, 'rev-parse', '--abbrev-ref', 'HEAD').stdout.strip(),
        'commit': git(root, 'rev-parse', '--short', 'HEAD').stdout.strip(),
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--dest', help='the bundle (.bundle) or its directory')
    ap.add_argument('--root', type=Path, help='the root of the workspace; without it, the first directory up whose config.yaml has skillGroups')
    a = ap.parse_args(argv)
    try:
        root = a.root.resolve() if a.root else find_root(Path.cwd().resolve())
        top = git(root, 'rev-parse', '--show-toplevel')
        if top.returncode != 0 or Path(top.stdout.strip()).resolve() != root:
            raise Stop(2, f'{root} is not the root of a git repository: the root of the workspace must be the root of its git repository')
        bundle, source = find_bundle(root, a.dest)
        r = build(root, bundle)
    except Stop as e:
        print(f'[FAIL] {e}', file=sys.stderr)
        return e.code
    print(f'bundle: {r["bundle"]}  ({source})')
    print(f'size: {r["size"] / 1024 / 1024:.1f} MB')
    print(f'refs: {r["refs"]}')
    print(f'HEAD: {r["branch"]} {r["commit"]}')
    print('verify: okay')
    return 0


if __name__ == '__main__':
    sys.exit(main())
