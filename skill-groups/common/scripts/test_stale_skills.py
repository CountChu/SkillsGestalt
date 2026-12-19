#!/usr/bin/env python3
"""Test stale_skills.py: the order of the list, the fingerprints that record writes, and what changes them.

The cases make a skill group, a Skills Dashboard and a fingerprints file in a new temporary directory,
which is not in a git repository, thus each hash reads every file of the directory.

Run it after a change to stale_skills.py:

  python3 test_stale_skills.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directory it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'stale_skills.py'
PY = sys.executable
HEAD = ('| Skill | Checked | Template alignment | Config conformance | Description accuracy | Terminology usage '
        '| Cross-platform compatibility | Dataflow | Verdict | Needs check |\n| --- | --- | --- | --- | --- | --- '
        '| --- | --- | --- | --- |\n')


def row(name, checked, needs=''):
    return f'| [{name}](../skills/{name}/SKILL.md) | {checked} | ✅ 0 · 0 | ✅ 0 · 0 | ✅ 0 · 0 | ✅ 0 · 0 | ✅ 0 · 0 | ✅ 0 · 0 | ✅ 0 · 0 | {needs} |\n'


class Fixture:
    def __init__(self):
        self.d = Path(tempfile.mkdtemp())
        self.g = self.d / 'group'
        for s in ('alpha', 'beta', 'gamma', 'delta'):
            (self.g / 'skills' / s).mkdir(parents=True)
            (self.g / 'skills' / s / 'SKILL.md').write_text(f'# {s}\n', encoding='utf-8')
        (self.g / 'skills' / 'notaskill').mkdir()
        (self.g / 'templates').mkdir()
        (self.g / 'templates' / 'SKILL-tmp.md').write_text('template\n', encoding='utf-8')
        self.dash = self.d / 'skills.md'
        self.dash.write_text('# Skills\n\n## common\n\n' + HEAD + row('alpha', '2026-12-01') + row('beta', '2026-11-01', '✓')
                             + row('gamma', '2026-11-20') + '\n## other\n\n' + HEAD + row('delta', '2026-10-01'),
                             encoding='utf-8')
        self.fp = self.d / 'fingerprints.json'

    def run(self, *args):
        base = ['--group-dir', str(self.g), '--fingerprints', str(self.fp)]
        if args[0] == 'list':
            base += ['--dashboard', str(self.dash)]
        r = subprocess.run([PY, str(SCRIPT), args[0], *base, *args[1:]], capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr


def lines(out):
    return [l.strip() for l in out.splitlines() if l.startswith('  ')]


def case(name, ok, out):
    print(f'[{"PASS" if ok else "FAIL"}] {name}')
    if not ok:
        print('    ' + out.replace('\n', '\n    '))
    return ok


def main():
    results = []
    f = Fixture()
    try:
        code, out = f.run('list')
        want = ['1. delta  checked never  - not in the dashboard',
                '2. beta  checked 2026-11-01  - needs check',
                '3. gamma  checked 2026-11-20  - no fingerprint',
                '4. alpha  checked 2026-12-01  - no fingerprint']
        results.append(case('list orders the classes, then the Checked dates; a skill of another section has no row',
                            code == 0 and lines(out) == want and out.strip().endswith('batch: delta, beta, gamma'), out))

        code, out = f.run('list', '--batch', '1')
        results.append(case('--batch gives the size of the batch', out.strip().endswith('batch: delta'), out))

        code, out = f.run('record', '--skill', 'alpha', '--skill', 'gamma')
        data = json.loads(f.fp.read_text(encoding='utf-8'))
        results.append(case('record writes a fingerprint for each skill named, under the group',
                            code == 0 and sorted(data['common']) == ['alpha', 'gamma']
                            and all(len(v['skill']) == 64 and len(v['shared']) == 64 and v['recorded'] for v in data['common'].values()), out))

        code, out = f.run('list')
        results.append(case('a skill with the same fingerprint is not stale',
                            [l.split('  ')[0] for l in lines(out)] == ['1. delta', '2. beta'], out))

        (f.g / 'skills' / 'alpha' / 'SKILL.md').write_text('# alpha\r\n', encoding='utf-8', newline='')
        code, out = f.run('list')
        results.append(case('CRLF in place of LF does not change the fingerprint', 'alpha' not in out.split('batch:')[0], out))

        (f.g / 'skills' / 'alpha' / 'new.md').write_text('new\n', encoding='utf-8')
        code, out = f.run('list')
        results.append(case('a new file in the skill directory makes it "skill changed"',
                            '3. alpha  checked 2026-12-01  - skill changed' in lines(out), out))

        (f.g / 'templates' / 'SKILL-tmp.md').write_text('template 2\n', encoding='utf-8')
        code, out = f.run('list')
        results.append(case('a change to a shared file makes a skill "shared files changed"',
                            '4. gamma  checked 2026-11-20  - shared files changed' in lines(out), out))

        code, out = f.run('record', '--skill', 'notaskill')
        results.append(case('record of a directory with no SKILL.md exits 2', code == 2 and 'no SKILL.md' in out, out))

        f.dash.unlink()
        code, out = f.run('list')
        results.append(case('a dashboard that cannot be read exits 2', code == 2 and 'cannot be read' in out, out))
    finally:
        shutil.rmtree(f.d)
    print(f'{sum(results)} of {len(results)} passed')
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
