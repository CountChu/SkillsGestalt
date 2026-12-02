#!/usr/bin/env python3
"""Test register_apps.py against the correct and incorrect examples of register_apps.md.

Each case makes a Forge in a new temporary directory: a config.yaml with docks: and apps:, and an app
directory with an app.js. A small HTTP server in this file stands in for AppDock: it records each request
and gives the answer that the case sets. So the test needs no AppDock and no Node.

Run it after a change to register_apps.py or register_apps.md:

  python3 test_register_apps.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import json
import subprocess
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'register_apps.py'
PY = sys.executable

CONFIG = """\
docks:
  home:
    title: Home
    port: 9101
apps:
  ctl:
    dock: home
    label: Ctl
    href: /ctl/
    appDir: apps/Ctl
    note: the control page
  wiki:
    dock: home
    label: Wiki
    href: https://example.org/
"""


class Stub:
    """A stand-in for the control port of AppDock."""

    def __init__(self, status=200, answer=None):
        self.requests = []
        stub = self

        class Handler(BaseHTTPRequestHandler):
            def answer(self):
                size = int(self.headers.get('content-length') or 0)
                body = self.rfile.read(size).decode('utf-8') if size else ''
                stub.requests.append({'method': self.command, 'path': self.path,
                                      'type': self.headers.get('content-type'),
                                      'body': json.loads(body) if body else None})
                data = json.dumps(answer if answer is not None else {'ok': True, 'docks': []}).encode()
                self.send_response(status)
                self.send_header('content-type', 'application/json')
                self.send_header('content-length', str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            do_POST = do_DELETE = answer

            def log_message(self, *a):
                pass

        self.server = HTTPServer(('127.0.0.1', 0), Handler)
        self.url = f'http://127.0.0.1:{self.server.server_port}'
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def close(self):
        self.server.shutdown()
        self.server.server_close()


def forge(tmp, name='ForgeA', config=CONFIG, app_js=True):
    root = Path(tmp) / name
    (root / 'apps' / 'Ctl').mkdir(parents=True)
    if app_js:
        (root / 'apps' / 'Ctl' / 'app.js').write_text('exports.createApp = () => (q, r) => r.end();\n')
    if config is not None:
        (root / 'config.yaml').write_text(config, encoding='utf-8')
    return root


def run(root, *args):
    r = subprocess.run([PY, str(SCRIPT), '--root', str(root), *args], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


RESULTS = []


def case(name, ok, out=''):
    RESULTS.append(ok)
    print(f'[{"PASS" if ok else "FAIL"}] {name}')
    if not ok:
        print('\n'.join(f'    {line}' for line in out.splitlines()))


def main():
    with tempfile.TemporaryDirectory() as tmp:
        # rule 1: the name of the Forge
        root = forge(tmp)
        stub = Stub()
        code, out = run(root, '--url', stub.url)
        case('rule 1 correct: no --forge gives the name of the root directory',
             code == 0 and stub.requests and stub.requests[0]['path'] == '/api/forges/ForgeA', out)
        code, out = run(root, '--url', stub.url, '--forge', '../etc')
        case('rule 1 incorrect: --forge ../etc stops', code == 1 and '[FAIL] rule 1:' in out, out)

        # the body of a registration
        sent = stub.requests[0]
        app_dir = sent['body']['apps']['ctl']['appDir']
        case('the body is JSON, with the docks and the apps',
             sent['method'] == 'POST' and sent['type'] == 'application/json'
             and sent['body']['docks'] == {'home': {'title': 'Home', 'port': 9101}}, out)
        case('each appDir becomes an absolute path from the root',
             Path(app_dir).is_absolute() and Path(app_dir) == (root / 'apps' / 'Ctl').resolve(), app_dir)
        case('an app with no appDir is sent as a link', 'appDir' not in sent['body']['apps']['wiki'], out)
        stub.close()

        # rule 2: config.yaml with docks: and apps:
        code, out = run(forge(tmp, 'NoConfig', config=None))
        case('rule 2 incorrect: no config.yaml stops', code == 1 and '[FAIL] rule 2:' in out, out)
        code, out = run(forge(tmp, 'NoApps', config='docks:\n  home: {title: Home, port: 9101}\n'))
        case('rule 2 incorrect: no apps: stops', code == 1 and '[FAIL] rule 2:' in out and 'apps:' in out, out)

        # rule 3: the shape of each dock and each app
        bad = CONFIG.replace('port: 9101', 'port: high').replace('dock: home\n    label: Wiki', 'dock: lab\n    label: Wiki')
        code, out = run(forge(tmp, 'BadShape', config=bad))
        case('rule 3 incorrect: a port that is not a number, and a dock that docks: does not have',
             code == 1 and '[FAIL] rule 3:' in out and 'dock home has no port' in out and "'lab'" in out, out)
        code, out = run(forge(tmp, 'NoAppJs', app_js=False))
        case('rule 3 incorrect: an appDir with no app.js stops', code == 1 and 'app.js is not there' in out, out)
        code, out = run(forge(tmp, 'DryRun'), '--dry-run', '--url', 'http://127.0.0.1:9')
        case('rule 3 exception: --dry-run checks and prints the body, and sends nothing',
             code == 0 and 'POST http://127.0.0.1:9/api/forges/DryRun' in out and '"appDir"' in out, out)

        # rule 4: AppDock answers
        code, out = run(forge(tmp, 'NoDock'), '--url', 'http://127.0.0.1:9')
        case('rule 4 incorrect: no AppDock at the URL stops', code == 1 and '[FAIL] rule 4:' in out, out)

        # rule 5: AppDock takes the request
        conflict = {'ok': False, 'status': 409, 'conflicts': [
            {'kind': 'dock port', 'message': 'dock home has port 9101 in Forge Refused, and port 9109 in Forge ForgeB'}]}
        stub = Stub(409, conflict)
        code, out = run(forge(tmp, 'Refused'), '--url', stub.url)
        case('rule 5 incorrect: a 409 prints the conflict as AppDock gives it',
             code == 1 and '[FAIL] rule 5:' in out and 'refused the request with 409' in out
             and 'port 9109 in Forge ForgeB' in out, out)
        stub.close()

        # --remove
        stub = Stub()
        code, out = run(forge(tmp, 'Gone', config=None), '--url', stub.url, '--remove')
        case('--remove sends DELETE, and reads no config.yaml',
             code == 0 and stub.requests[0]['method'] == 'DELETE' and stub.requests[0]['path'] == '/api/forges/Gone', out)
        stub.close()

    failed = RESULTS.count(False)
    print(f'{len(RESULTS) - failed} of {len(RESULTS)} cases passed')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
