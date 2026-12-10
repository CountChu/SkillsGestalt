#!/usr/bin/env python3
"""Test open_viewer.py with a structurizr command of its own, which starts no Structurizr local.

A temporary directory holds a c4 directory with a workspace.dsl, and a fake structurizr command that
goes first on the PATH. The fake reads SERVER_PORT, as Structurizr local does:
  - started: it serves the port itself, with the http.server of Python, as a running server does.
  - taken: it starts a different server on the port, waits until that server answers, and stops
    with exit code 1, as Structurizr local does when another server takes the port first.

Run it after a change to open_viewer.py:

  python3 test_open_viewer.py

Every case prints one line, [PASS] or [FAIL], each failure followed by what the script gave.
It writes only into the temporary directory it makes, and stops each server that a case starts.
On Windows the test prints [SKIP] and does nothing: the c4 skill runs on macOS and Linux only, and the fake
structurizr command is a script with a #! line, which Windows does not run.
Exit status: 0 every case passed, or the test was skipped; 1 a case failed.
"""
import os, signal, subprocess, sys, tempfile, time
from pathlib import Path

if sys.platform == 'win32':
    print('[SKIP] the c4 skill runs on macOS and Linux only: open_viewer.py is not tested on Windows')
    sys.exit(0)

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / 'open_viewer.py'
PY = sys.executable

FAKE = '''#!{py}
import os, subprocess, sys, time, urllib.request
port = os.environ['SERVER_PORT']
server = [{py!r}, '-m', 'http.server', port, '--bind', '127.0.0.1']
if {mode!r} == 'started':
    os.execv(server[0], server)
other = subprocess.Popen(server, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
open({pidfile!r}, 'w').write(str(other.pid))
for _ in range(50):
    try:
        urllib.request.urlopen(f'http://127.0.0.1:{{port}}/', timeout=1)
        break
    except Exception:
        time.sleep(0.2)
print('the port is taken', flush=True)
sys.exit(1)
'''


def stop(pid):
    try:
        os.kill(pid, signal.SIGTERM)
    except (OSError, ValueError):
        pass


def case(mode):
    d = Path(tempfile.mkdtemp()).resolve()
    (d / 'c4').mkdir()
    (d / 'c4' / 'workspace.dsl').write_text('workspace {\n}\n', encoding='utf-8')
    (d / 'bin').mkdir()
    pidfile = d / 'other.pid'
    fake = d / 'bin' / 'structurizr'
    fake.write_text(FAKE.format(py=PY, mode=mode, pidfile=str(pidfile)), encoding='utf-8', newline='\n')
    fake.chmod(0o755)
    env = dict(os.environ, PATH=f'{d / "bin"}{os.pathsep}{os.environ.get("PATH", "")}')
    r = subprocess.run([PY, str(SCRIPT), '--c4-dir', str(d / 'c4'), '--dir', str(d / 'wd')],
                       capture_output=True, text=True, env=env, timeout=180)
    out = r.stdout + r.stderr
    pids = []
    if pidfile.is_file():
        pids.append(int(pidfile.read_text()))
    for line in r.stdout.splitlines():
        if line.startswith('started Structurizr local, pid '):
            pids.append(int(line.split('pid ')[1].split(',')[0]))
    return r.returncode, out, pids


results = []
code, out, pids = case('started')
alive = bool(pids) and all(subprocess.run(['kill', '-0', str(p)]).returncode == 0 for p in pids)
results.append(('started: the server answers, and the pid it prints is a running process',
                code == 0 and 'started Structurizr local, pid ' in out and alive, out))
for p in pids:
    stop(p)
code, out, pids = case('taken')
results.append(('taken: the server it started stopped, and a different server answers on the port',
                code == 1 and 'a different server answers on port' in out and 'started Structurizr local' not in out, out))
for p in pids:
    stop(p)
time.sleep(0.5)

for name, ok, out in results:
    print(f'[{"PASS" if ok else "FAIL"}] {name}')
    if not ok:
        print('\n'.join('     ' + line for line in out.splitlines()))
passed = sum(ok for _, ok, _ in results)
print(f'{passed} of {len(results)} cases passed')
sys.exit(0 if passed == len(results) else 1)
