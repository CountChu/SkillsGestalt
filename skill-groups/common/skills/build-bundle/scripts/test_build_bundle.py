#!/usr/bin/env python3
"""Test build_bundle.py, the script of the build-bundle skill.

The cases make a git repository and the directories of the bundle in a new temporary directory.
They examine the path that the script finds (--dest, gestaltBundle of config.local.yaml, and a stop
without both), the root from a subdirectory, the two stops for the root, that -{mm} goes before
.bundle, that the bundle has all the refs and verifies, that no .tmp file stays, and that a failure keeps the bundle of the run before.

Run it after a change to build_bundle.py:

  python3 test_build_bundle.py

Every case prints one line, [PASS] or [FAIL].
It writes only into the temporary directory it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import importlib.util, subprocess, sys, tempfile
from datetime import date
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'build_bundle.py'
spec = importlib.util.spec_from_file_location('build_bundle', SCRIPT)
bb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bb)

results = []
MM = f'-{date.today().month:02d}'


def case(name, ok):
    results.append(ok)
    print(f'[{"PASS" if ok else "FAIL"}] {name}')


def sh(cwd, *args):
    return subprocess.run(args, cwd=cwd, capture_output=True, text=True)


def run(root, *args):
    return sh(root, sys.executable, str(SCRIPT), *args)


with tempfile.TemporaryDirectory() as t:
    t = Path(t)
    root = t / 'Work'
    root.mkdir()
    sh(root, 'git', 'init', '-q', '-b', 'm1')
    sh(root, 'git', '-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-q', '--allow-empty', '-m', 'one')
    sh(root, 'git', 'tag', 'archive/x')
    sh(root, 'git', 'branch', 'main')
    (root / 'config.yaml').write_text('skillGroups:\n  common: x\n', encoding='utf-8', newline='\n')
    out = t / 'out'
    out.mkdir()

    r = run(root, '--dest', str(out))
    b = out / f'Work{MM}.bundle'
    heads = sh(root, 'git', 'bundle', 'list-heads', str(b)).stdout
    case('--dest a directory: <dir>/<workspace name>-{mm}.bundle, with each branch and tag',
         r.returncode == 0 and b.is_file() and 'refs/heads/main' in heads and 'refs/tags/archive/x' in heads
         and not (out / f'Work{MM}.bundle.tmp').exists())

    r = run(root, '--dest', str(out / 'other.bundle'))
    case('--dest a .bundle: that file, with -{mm}', r.returncode == 0 and (out / f'other{MM}.bundle').is_file())

    (root / 'config.local.yaml').write_text(f'gestaltBundle: {out}/local.bundle\n', encoding='utf-8', newline='\n')
    r = run(root)
    case('gestaltBundle of config.local.yaml, with -{mm}', r.returncode == 0 and (out / f'local{MM}.bundle').is_file()
         and 'config.local.yaml' in r.stdout)
    (root / 'config.local.yaml').unlink()

    p, source = bb.find_bundle(root.resolve(), str(out), month=3)
    case('the month 3 as -03', p == out / 'Work-03.bundle')

    r = run(root)
    case('no --dest and no gestaltBundle: exit 2, and the message names gestaltBundle',
         r.returncode == 2 and 'gestaltBundle' in r.stderr)

    sub = root / 'sub' / 'dir'
    sub.mkdir(parents=True)
    r = run(sub, '--dest', str(out / 'sub.bundle'))
    case('from a subdirectory: the root is the directory whose config.yaml has skillGroups',
         r.returncode == 0 and (out / f'sub{MM}.bundle').is_file())

    r = run(root, '--dest', str(t / 'missing'))
    case('a directory that is not there: exit 2', r.returncode == 2)

    r = run(root / '..', '--dest', str(out))
    case('no config.yaml with skillGroups up from the current directory: exit 2', r.returncode == 2 and 'skillGroups' in r.stderr)

    nogit = t / 'NoGit'
    nogit.mkdir()
    (nogit / 'config.yaml').write_text('skillGroups:\n  common: x\n', encoding='utf-8', newline='\n')
    r = run(nogit, '--dest', str(out))
    case('the root of the workspace is not the root of a git repository: exit 2', r.returncode == 2 and 'git repository' in r.stderr)

    before = b.read_bytes()
    empty = t / 'Empty'
    empty.mkdir()
    sh(empty, 'git', 'init', '-q')
    (empty / 'config.yaml').write_text('skillGroups:\n  common: x\n', encoding='utf-8', newline='\n')
    r = run(empty, '--dest', str(out / 'Work.bundle'))
    case('git bundle create fails: exit 3, the bundle before stays, no .tmp',
         r.returncode == 3 and b.read_bytes() == before and not (out / f'Work{MM}.bundle.tmp').exists())

sys.exit(0 if all(results) else 1)
