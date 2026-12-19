#!/usr/bin/env python3
"""Test the names of the archive/ tags of publish_snapshot.py, and its scan secrets.

The cases make a git repository in a new temporary directory, with a config.yaml whose workBranch is w.
They test free_tag, the tag that restart_work makes after a release, and the subcommand archive: a tag never moves.
They test the scan secrets: the passwords that a note writes, the placeholders that are not passwords, and the
allow list of hashes. They do not test check, publish or incoming. It needs git on the PATH, and detect-secrets.

The made-up passwords of the cases are joined from parts when the cases run, so that the scan secrets of a
release does not find them in this file.

Run it after a change to publish_snapshot.py:

  python3 test_publish_snapshot.py

Every case prints one line, [PASS] or [FAIL], each failure followed by what the case saw.
It writes only into the temporary directory it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import datetime, importlib.util, os, shutil, subprocess, sys, tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'publish_snapshot.py'
PY = sys.executable
ENV = {**os.environ, 'GIT_AUTHOR_NAME': 't', 'GIT_AUTHOR_EMAIL': 't@t',
       'GIT_COMMITTER_NAME': 't', 'GIT_COMMITTER_EMAIL': 't@t'}
DAY = f'{datetime.date.today():%y%m%d}'
FAILS = []


def git(d, *a):
    return subprocess.run(['git', '-C', str(d), *a], capture_output=True, text=True, check=True, env=ENV).stdout.strip()


def commit(d, text):
    (d / 'a.txt').write_text(text, encoding='utf-8')
    git(d, 'add', 'a.txt')
    git(d, 'commit', '-q', '-m', text)
    return git(d, 'rev-parse', 'HEAD')


def at(d, tag):
    r = subprocess.run(['git', '-C', str(d), 'rev-parse', '-q', '--verify', f'refs/tags/{tag}^{{commit}}'],
                       capture_output=True, text=True)
    return r.stdout.strip() or None


def case(name, ok, seen=''):
    print(f'[{"PASS" if ok else "FAIL"}] {name}')
    if not ok:
        FAILS.append(name)
        print(f'       saw: {seen}')


def repo():
    d = Path(tempfile.mkdtemp(prefix='test_publish_snapshot_'))
    git(d, 'init', '-q', '-b', 'w')
    git(d, 'config', 'branch.w.pushRemote', 'no_push')
    (d / 'config.yaml').write_text('skillGroups:\n  common: skill-groups/common\nworkBranch: w\nworkBranches: [w]\n',
                                   encoding='utf-8')
    (d / '.gitignore').write_text('config.yaml\n', encoding='utf-8')
    git(d, 'add', '.gitignore')
    return d


def load():
    spec = importlib.util.spec_from_file_location('publish_snapshot', SCRIPT)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def run_archive(d, *a):
    return subprocess.run([PY, str(SCRIPT), 'archive', '--workspace', str(d), *a],
                          capture_output=True, text=True, cwd=d, env=ENV)


def main():
    m = load()
    old = Path.cwd()
    d = repo()
    try:
        os.chdir(d)
        a = commit(d, 'one')

        # free_tag
        case('free_tag: no tag gives the base', m.free_tag('archive/x') == 'archive/x', m.free_tag('archive/x'))
        git(d, 'tag', 'archive/x', a)
        case('free_tag: the base is there, so -1', m.free_tag('archive/x') == 'archive/x-1', m.free_tag('archive/x'))
        git(d, 'tag', 'archive/x-1', a)
        git(d, 'tag', 'archive/x-2', a)
        case('free_tag: -1 and -2 are there, so -3', m.free_tag('archive/x') == 'archive/x-3', m.free_tag('archive/x'))
        git(d, 'tag', 'archive/y', a)
        git(d, 'tag', 'archive/y-2', a)
        case('free_tag: a gap gives the first free, -1', m.free_tag('archive/y') == 'archive/y-1', m.free_tag('archive/y'))

        # restart_work: two releases on one day
        day = datetime.date.today()
        r1 = git(d, 'commit-tree', f'{a}^{{tree}}', '-m', 'release 1')
        m.restart_work('w', a, r1, day, None)
        first = f'archive/w-{DAY}'
        case('restart_work: the first release of the day keeps the base tag', at(d, first) == a, at(d, first))
        b = commit(d, 'two')
        r2 = git(d, 'commit-tree', f'{b}^{{tree}}', '-m', 'release 2')
        m.restart_work('w', b, r2, day, None)
        case('restart_work: the second release gets -1', at(d, f'{first}-1') == b, at(d, f'{first}-1'))
        case('restart_work: the tag of the first release does not move', at(d, first) == a, at(d, first))

        # the subcommand archive
        tip = git(d, 'rev-parse', 'refs/heads/w')
        p1 = run_archive(d, '--suffix', 'pull')
        case('archive --suffix pull: the first pull of the day',
             p1.returncode == 0 and p1.stdout.strip() == f'archive/w-{DAY}-pull' and at(d, f'archive/w-{DAY}-pull') == tip,
             p1.stdout + p1.stderr)
        c = commit(d, 'three')
        p2 = run_archive(d, '--suffix', 'pull')
        case('archive --suffix pull: the second pull gets -pull-1',
             p2.returncode == 0 and p2.stdout.strip() == f'archive/w-{DAY}-pull-1' and at(d, f'archive/w-{DAY}-pull-1') == c,
             p2.stdout + p2.stderr)
        case('archive: the tag of the first pull does not move', at(d, f'archive/w-{DAY}-pull') == tip,
             at(d, f'archive/w-{DAY}-pull'))
        msg = git(d, 'tag', '-l', '--format=%(contents:subject)', f'archive/w-{DAY}-pull')
        case('archive: the default message names the suffix', msg == 'The history of w before pull', msg)
        bad = run_archive(d, '--suffix', 'Pull-2')
        case('archive: a suffix that is not one lower-case word stops with 2', bad.returncode == 2, bad.stdout + bad.stderr)
        other = run_archive(d, '--work', 'main', '--suffix', 'pull')
        case('archive: a branch that is not workBranch stops with 2', other.returncode == 2, other.stdout + other.stderr)

        # the scan secrets: made-up values, joined from parts
        word, cn, fake = 'pass' + 'word', '\u5bc6' + '\u78bc', 'Sum' + 'mer2026'
        notes = {
            'zh.md': f'- {cn}\uff1a{fake}\n',
            'en.md': f'- Administrator {word}: {fake}x\n',
            'cmd.md': f'- `cmdkey /add:fs01 /user:u /pass:{fake}y`\n',
            'held.md': f'- {cn}\uff1a(removed; ask the team)\n- {word}: <your {word}>\n- {word}: {{PASSWORD}}\n',
        }
        hits = m.secret_hits(list(notes.items()))
        found = sorted({p for p, *_ in hits})
        case('secrets: a password after the Chinese word, the English word and /pass: is found',
             found == ['cmd.md', 'en.md', 'zh.md'], hits)
        case('secrets: a placeholder is not a password', 'held.md' not in found, hits)
        case('secrets: a finding keeps a SHA-1, not the value', all(len(h) == 40 and fake not in h for *_, h in hits), hits)
        for name, text in notes.items():
            (d / name).write_text(text, encoding='utf-8')
        git(d, 'add', *notes)
        git(d, 'commit', '-q', '-m', 'notes')
        tree = git(d, 'rev-parse', 'HEAD^{tree}')
        m.SCANS = ['secrets']
        first = m.scan(tree, [])
        case('secrets: scan gives each finding with its kind and no value',
             len(first) == 3 and all(': secret: ' in f and fake not in f for f in first), first)
        n = m.allow_secrets(m.SECRETS_FOUND)
        case('secrets: allow_secrets adds the hash of each finding', n == 3 and len(m.allowed_secrets()) == 3, n)
        case('secrets: the allow list holds no value', fake not in (d / m.SECRETS_ALLOW).read_text(encoding='utf-8'),
             (d / m.SECRETS_ALLOW).read_text(encoding='utf-8'))
        case('secrets: a value of the allow list is not a finding again', m.scan(tree, []) == [], m.scan(tree, []))
    finally:
        os.chdir(old)
        shutil.rmtree(d, ignore_errors=True)
    sys.exit(1 if FAILS else 0)


if __name__ == '__main__':
    main()
