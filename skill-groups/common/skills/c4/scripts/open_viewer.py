#!/usr/bin/env python3
"""Open Structurizr local on a c4 directory, for Step 5 of the c4 skill.

Structurizr local is the web server of the structurizr command: it shows the workspace.dsl of one
directory as diagrams, and saves the manual layout of the diagrams to workspace.json in the same
directory. The script:
  1. Looks for a Structurizr local that already serves the c4 directory: a structurizr process with
     `local <c4 directory>` in its command line. If there is one, it uses its port and starts nothing.
  2. If not, it finds the first port from 8080 to 8099 that no process listens on, and starts
     `structurizr local <c4 directory>` in the background, in a session of its own, so that the server
     continues after the run. SERVER_PORT gives it the port, and SERVER_ADDRESS=127.0.0.1 keeps it on
     this computer only. Its output goes to viewer.log in the Working Dir.
  3. Waits until http://127.0.0.1:<port>/ answers, for 120 seconds at most: the server needs about
     20 to 30 seconds to start.
It writes viewer.json in the Working Dir: {"url", "port", "pid", "reused", "c4_dir"}, and prints the
URL on the last line.

A relative --dir is read from the workspace root: the directory --workspace names, or else the nearest
directory, from the current directory up, whose config.yaml has skillGroups. Standard library only.
To stop the server: kill <pid>.

Usage:
  python open_viewer.py --c4-dir <directory of workspace.dsl> --dir <Working Dir> [--workspace <root>]

Exit status: 0 the server answers; 1 the server did not answer in time, or stopped, also when a different
server then answers on its port: viewer.log has its output; 2 a bad argument, no structurizr command, or
no free port from 8080 to 8099.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

FIRST_PORT = 8080
LAST_PORT = 8099
WAIT_SECONDS = 120


def fail(message: str, code: int = 2) -> None:
    print(f'error: {message}', file=sys.stderr)
    sys.exit(code)


def has_skill_groups(directory: Path) -> bool:
    try:
        text = (directory / 'config.yaml').read_text(encoding='utf-8')
    except OSError:
        return False
    return re.search(r'^skillGroups:', text, re.M) is not None


def workspace_root(explicit: str | None) -> Path | None:
    if explicit:
        root = Path(explicit).resolve()
        if not has_skill_groups(root):
            fail(f'--workspace {explicit}: no config.yaml with skillGroups there')
        return root
    here = Path.cwd().resolve()
    for directory in (here, *here.parents):
        if has_skill_groups(directory):
            return directory
    return None


def run_dir(arg: str, workspace: str | None) -> Path:
    path = Path(arg)
    if not path.is_absolute():
        root = workspace_root(workspace)
        if root is None:
            fail(f'--dir {arg} is relative, and no directory from here up has a config.yaml with skillGroups')
        path = root / path
    path.mkdir(parents=True, exist_ok=True)
    return path


def listening_ports(pid: int) -> list[int]:
    done = subprocess.run(['lsof', '-nP', '-a', '-p', str(pid), '-iTCP', '-sTCP:LISTEN'],
                          capture_output=True, text=True)
    return sorted({int(m) for m in re.findall(r':(\d+) \(LISTEN\)', done.stdout)})


def running_server(c4_dir: Path) -> tuple[int, int] | None:
    done = subprocess.run(['ps', '-axo', 'pid=,command='], capture_output=True, text=True)
    for line in done.stdout.splitlines():
        pid_text, _, command = line.strip().partition(' ')
        if 'structurizr' not in command or ' local ' not in command:
            continue
        if not command.rstrip().endswith(f' local {c4_dir}'):
            continue
        ports = listening_ports(int(pid_text))
        if ports:
            return int(pid_text), ports[0]
    return None


def port_free(port: int) -> bool:
    for family, address in ((socket.AF_INET, '127.0.0.1'), (socket.AF_INET6, '::1')):
        with socket.socket(family, socket.SOCK_STREAM) as probe:
            probe.settimeout(0.5)
            try:
                if probe.connect_ex((address, port)) == 0:
                    return False
            except OSError:
                pass
    return True


def answers(url: str) -> bool:
    try:
        with urllib.request.urlopen(url, timeout=3) as response:
            return response.status < 500
    except Exception:
        return False


def main() -> None:
    parser = argparse.ArgumentParser(description='Open Structurizr local on a c4 directory.')
    parser.add_argument('--c4-dir', required=True, help='the directory of workspace.dsl')
    parser.add_argument('--dir', required=True, help='the Working Dir of the run')
    parser.add_argument('--workspace', help='the root of the workspace')
    args = parser.parse_args()

    c4_dir = Path(args.c4_dir).resolve()
    if not (c4_dir / 'workspace.dsl').is_file():
        fail(f'--c4-dir {args.c4_dir}: no workspace.dsl there')
    directory = run_dir(args.dir, args.workspace)
    command = shutil.which('structurizr')
    if command is None:
        fail('no structurizr command on the PATH: install it with `brew install structurizr`')

    found = running_server(c4_dir)
    if found:
        pid, port = found
        reused = True
    else:
        port = next((p for p in range(FIRST_PORT, LAST_PORT + 1) if port_free(p)), None)
        if port is None:
            fail(f'no free port from {FIRST_PORT} to {LAST_PORT}')
        env = dict(os.environ, SERVER_PORT=str(port), SERVER_ADDRESS='127.0.0.1')
        log = open(directory / 'viewer.log', 'w', encoding='utf-8', newline='\n')
        process = subprocess.Popen([command, 'local', str(c4_dir)], cwd=c4_dir, env=env,
                                   stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                                   start_new_session=True)
        pid = process.pid
        reused = False

    url = f'http://127.0.0.1:{port}/'
    record = {'url': url, 'port': port, 'pid': pid, 'reused': reused, 'c4_dir': str(c4_dir)}
    (directory / 'viewer.json').write_text(json.dumps(record, indent=2) + '\n', encoding='utf-8', newline='\n')

    started = time.time()
    while not answers(url):
        if not reused and process.poll() is not None:
            print(f'the server stopped with exit code {process.returncode}: see {directory / "viewer.log"}')
            sys.exit(1)
        if time.time() - started > WAIT_SECONDS:
            print(f'the server did not answer in {WAIT_SECONDS} seconds: see {directory / "viewer.log"}')
            sys.exit(1)
        time.sleep(2)
    # the server started here can stop when another server takes the port first, and the URL then
    # shows that other server: stop, and never print a pid that is not there
    if not reused and process.poll() is not None:
        print(f'the server stopped with exit code {process.returncode}, and a different server answers on port {port}: '
              f'see {directory / "viewer.log"}')
        sys.exit(1)

    print(f'{"reused" if reused else "started"} Structurizr local, pid {pid}, port {port}')
    print(url)


if __name__ == '__main__':
    main()
