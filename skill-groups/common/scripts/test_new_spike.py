#!/usr/bin/env python3
"""Test new_spike.py against the correct and incorrect examples of new_spike.md.

The cases make a bare origin and two clones in a new temporary directory: the other clone
pushes the spike 261129.3, and new_spike.py in the first clone, whose own file has 261129.1 and
261129.2, must give 261129.4. It needs git on the PATH.

Run it after a change to new_spike.py or new_spike.md:

  python3 test_new_spike.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import os, shutil, subprocess, sys, tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'new_spike.py'
PY = sys.executable
G = ['-c', 'user.name=t', '-c', 'user.email=t@t']
DAY = '261129'


def git(d, *a):
    return subprocess.run(['git', '-C', str(d), *G, *a], capture_output=True, check=True)


def spike_file(*ns):
    return f'# {DAY}\n\n' + '\n'.join(f'## {DAY}.{n} - old {n}\n\n試了 1 次，放棄。\n' for n in ns)


def setup():
    top = Path(tempfile.mkdtemp())
    origin, w, other = top / 'origin.git', top / 'w', top / 'other'
    subprocess.run(['git', 'init', '-q', '--bare', '-b', 'main', str(origin)], check=True)
    subprocess.run(['git', 'clone', '-q', str(origin), str(w)], check=True, capture_output=True)
    (w / 'spikes').mkdir()
    (w / 'spikes' / f'{DAY}.md').write_text(spike_file(1, 2), encoding='utf-8')
    git(w, 'add', '.'); git(w, 'commit', '-qm', 'a', '--no-verify'); git(w, 'push', '-q', 'origin', 'HEAD:main')
    subprocess.run(['git', 'clone', '-q', str(origin), str(other)], check=True, capture_output=True)
    (other / 'spikes' / f'{DAY}.md').write_text(spike_file(1, 2, 3), encoding='utf-8')
    git(other, 'add', '.'); git(other, 'commit', '-qm', 'b', '--no-verify'); git(other, 'push', '-q', 'origin', 'HEAD:main')
    return top, w


def run(cwd, *args, env=None):
    r = subprocess.run([PY, str(SCRIPT), *args], cwd=cwd, capture_output=True, text=True, encoding='utf-8',
                       env={**os.environ, **(env or {})})
    return r.returncode, r.stdout + r.stderr


results = []
top, w = setup()
path = w / 'spikes' / f'{DAY}.md'

# rule 1
code, out = run(w, '--title', '  ', '--date', DAY, '--no-fetch')
results.append(('rule 1 incorrect: an empty title', code == 1 and
                '[FAIL] rule 1: the title "  " is empty or has a line break: write a title on one line' in out, out))

# rule 2
bare = top / 'bare'
(bare / 'spikes').mkdir(parents=True)
code, out = run(bare, '--title', 'x', '--date', DAY)
results.append(('rule 2 incorrect: the fetch cannot operate', code == 1 and '[FAIL] rule 2: git fetch origin did not complete'
                in out and 'give --no-fetch if you know that no other clone added a spike today' in out
                and not (bare / 'spikes' / f'{DAY}.md').exists(), out))
code, out = run(bare, '--title', 'x', '--date', DAY, '--no-fetch')
results.append(('rule 2 exception: --no-fetch, and a new file starts at 1', code == 0
                and (bare / 'spikes' / f'{DAY}.md').read_text(encoding='utf-8').startswith(f'# {DAY}\n\n## {DAY}.1 - x\n'), out))

# rule 3
code, out = run(w, '--title', 'diff_md 的增量模式', '--date', DAY, '--dry-run')
results.append(('rule 3 and --dry-run: the number after origin/main, and nothing written', code == 0
                and f'spike {DAY}.4 in' in out and path.read_text(encoding='utf-8') == spike_file(1, 2), out))
code, out = run(w, '--title', 'diff_md 的增量模式', '--date', DAY)
text = path.read_text(encoding='utf-8')
results.append(('rule 3 correct: the file has 1 and 2, origin/main has 3, and the new spike is 4', code == 0
                and f'spike {DAY}.4:' in out and text.startswith(spike_file(1, 2).rstrip('\n'))
                and text.endswith(f'## {DAY}.4 - diff_md 的增量模式\n'), out))
code, out = run(w, '--title', 'next day', '--date', '261130', '--no-fetch')
results.append(('rule 3 correct: a new day starts at 1', code == 0 and
                (w / 'spikes' / '261130.md').read_text(encoding='utf-8') ==
                f'# 261130\n\n## 261130.1 - next day\n', out))

# rule 4
procs = [subprocess.Popen([PY, str(SCRIPT), '--title', f'p{k}', '--date', '261201', '--no-fetch'], cwd=w,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT) for k in range(5)]
outs = [p.communicate()[0].decode('utf-8') for p in procs]
day3 = (w / 'spikes' / '261201.md').read_text(encoding='utf-8')
got = sorted(int(l.split(' - ')[0].split('.')[1]) for l in day3.split('\n') if l.startswith('## 261201.'))
results.append(('rule 4 correct: five sessions at the same time get 1 to 5', all(p.returncode == 0 for p in procs)
                and got == [1, 2, 3, 4, 5] and not (w / 'spikes' / '.261201.lock').exists(), '\n'.join(outs) + day3))
(w / 'spikes' / f'.{DAY}.lock').write_text('', encoding='utf-8')
before = path.read_text(encoding='utf-8')
code, out = run(w, '--title', 'x', '--date', DAY, '--no-fetch', env={'NEW_SPIKE_LOCK_WAIT': '0.3'})
results.append(('rule 4 incorrect: the lock of a different session stays', code == 1 and '[FAIL] rule 4:' in out
                and 'a different session adds a spike - run the script again' in out
                and path.read_text(encoding='utf-8') == before and (w / 'spikes' / f'.{DAY}.lock').exists(), out))
shutil.rmtree(top)

bad = 0
for name, ok, out in results:
    print(f'{"[PASS]" if ok else "[FAIL]"} {name}')
    if not ok:
        bad += 1
        print('     ' + out.strip().replace('\n', '\n     '))
print(f'{len(results) - bad} of {len(results)} cases passed')
sys.exit(1 if bad else 0)
