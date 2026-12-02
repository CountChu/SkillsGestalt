#!/usr/bin/env python3
"""Register the docks and the apps of a Forge in AppDock: the rule script of register_apps.md beside it.

Each rule, with its cause, exceptions and examples, is in register_apps.md; a stop names the rule by its number there.
A Forge writes docks: and apps: in its config.shared.yaml, and gen_config.py puts them into config.yaml.
Run this script from the root of the Forge after each change to them, and after AppDock moves to a different computer:

  python register_apps.py [--forge NAME] [--url URL] [--remove] [--dry-run]

  --root     the root of the Forge (default: the current directory); its config.yaml is read
  --forge    the name of the Forge (default: the name of the root directory)
  --url      the control port of AppDock (default: http://127.0.0.1:8780)
  --remove   remove the registration of the Forge, and read no docks or apps
  --dry-run  check, and print the body that the script would send; send nothing

The script makes each appDir an absolute path from the root, and sends the docks and the apps in one request.
The registration replaces the earlier registration of the same Forge.
When AppDock refuses it, the script prints each problem and each conflict that AppDock gives, as AppDock gives it.
Exit 0 the registration is done (or --dry-run), 1 a rule stopped it, 2 the arguments are wrong.
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

import yaml

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, 'reconfigure'):
        _stream.reconfigure(encoding='utf-8')

NAME = re.compile(r'^[A-Za-z0-9][A-Za-z0-9_.-]{0,63}$')
DOCK_KEYS = {'title', 'port'}
APP_KEYS = {'dock', 'label', 'href', 'appDir', 'note'}
DEFAULT_URL = 'http://127.0.0.1:8780'


class Stop(Exception):
    """A rule of register_apps.md stops the script: the number of the rule, and what to do."""

    def __init__(self, rule, text):
        super().__init__(text)
        self.rule = rule
        self.text = text


def forge_name(root, given):
    """Rule 1: the name of the Forge is a name that AppDock takes."""
    name = given or Path(root).resolve().name
    if not NAME.match(name):
        raise Stop(1, f'the Forge name {name!r} is not a name - letters, digits, _ . - only, '
                      'up to 64 characters: give a different name with --forge')
    return name


def read_config(root):
    """Rule 2: config.yaml is there and has docks: and apps:."""
    path = Path(root) / 'config.yaml'
    if not path.is_file():
        raise Stop(2, f'{path.as_posix()} is not there: run gen_config.py at the root of the Forge')
    try:
        data = yaml.safe_load(path.read_text(encoding='utf-8')) or {}
    except yaml.YAMLError as err:
        raise Stop(2, f'{path.as_posix()} is not valid YAML - {err}: correct config.shared.yaml, '
                      'and run gen_config.py') from err
    missing = [k for k in ('docks', 'apps') if not isinstance(data.get(k), dict) or not data.get(k)]
    if missing:
        raise Stop(2, f'{path.as_posix()} has no {" and no ".join(k + ":" for k in missing)} - '
                      'write them in config.shared.yaml, and run gen_config.py')
    return data['docks'], data['apps']


def check_shape(root, docks, apps):
    """Rule 3: each dock and each app has the keys of its kind; each appDir has an app.js."""
    problems = []
    for name, d in docks.items():
        where = f'dock {name}'
        if not isinstance(d, dict):
            problems.append(f'{where} is not a mapping with title and port')
            continue
        if not isinstance(d.get('title'), str) or not d['title'].strip():
            problems.append(f'{where} has no title')
        port = d.get('port')
        if not isinstance(port, int) or isinstance(port, bool) or not 1 <= port <= 65535:
            problems.append(f'{where} has no port from 1 to 65535')
        for k in sorted(set(d) - DOCK_KEYS):
            problems.append(f'{where} has the key {k}, which AppDock does not know')
    body = {}
    for name, a in apps.items():
        where = f'app {name}'
        if not isinstance(a, dict):
            problems.append(f'{where} is not a mapping')
            continue
        if a.get('dock') not in docks:
            problems.append(f'{where} names the dock {a.get("dock")!r}, which docks: does not have')
        for k in ('label', 'href'):
            if not isinstance(a.get(k), str) or not a[k].strip():
                problems.append(f'{where} has no {k}')
        for k in sorted(set(a) - APP_KEYS):
            problems.append(f'{where} has the key {k}, which AppDock does not know')
        entry = {k: v for k, v in a.items() if k in APP_KEYS}
        if 'appDir' in a:
            app_dir = (Path(root) / str(a['appDir'])).resolve()
            if not (app_dir / 'app.js').is_file():
                problems.append(f'{where} has the appDir {a["appDir"]}, and {app_dir.as_posix()}/app.js is not there')
            entry['appDir'] = str(app_dir)
        body[name] = entry
    if problems:
        raise Stop(3, 'config.yaml has docks or apps of the wrong shape:\n'
                      + '\n'.join(f'  {p}' for p in problems)
                      + '\n  correct config.shared.yaml, and run gen_config.py')
    return {'docks': docks, 'apps': body}


def send(url, method, body=None):
    """Rule 4: AppDock answers. Rule 5: AppDock takes the request. The answer of AppDock, as JSON."""
    data = None if body is None else json.dumps(body).encode('utf-8')
    req = urllib.request.Request(url, data=data, method=method,
                                 headers={'content-type': 'application/json'} if data else {})
    try:
        with urllib.request.urlopen(req, timeout=30) as res:
            return json.loads(res.read().decode('utf-8'))
    except urllib.error.HTTPError as err:
        text = err.read().decode('utf-8', 'replace')
        try:
            ans = json.loads(text)
        except json.JSONDecodeError:
            ans = {'problems': [text.strip()]}
        lines = [f'  {p}' for p in ans.get('problems', [])]
        lines += [f'  {c.get("kind", "conflict")}: {c.get("message", c)}' for c in ans.get('conflicts', [])]
        raise Stop(5, f'AppDock refused the request with {err.code}:\n' + '\n'.join(lines)
                      + '\n  correct config.shared.yaml or the other Forge that AppDock names, and run the script again') from err
    except (urllib.error.URLError, OSError) as err:
        reason = getattr(err, 'reason', err)
        raise Stop(4, f'AppDock does not answer at {url} - {reason}: start AppDock, '
                      'or give its control port with --url') from err


def main(argv=None):
    ap = argparse.ArgumentParser(description='Register the docks and the apps of a Forge in AppDock.')
    ap.add_argument('--root', default='.')
    ap.add_argument('--forge')
    ap.add_argument('--url', default=DEFAULT_URL)
    ap.add_argument('--remove', action='store_true')
    ap.add_argument('--dry-run', action='store_true')
    args = ap.parse_args(argv)
    base = args.url.rstrip('/')
    try:
        forge = forge_name(args.root, args.forge)
        target = f'{base}/api/forges/{forge}'
        if args.remove:
            if args.dry_run:
                print(f'DELETE {target}')
                return 0
            send(target, 'DELETE')
            print(f'Forge {forge}: the registration is removed from {base}')
            return 0
        docks, apps = read_config(args.root)
        body = check_shape(args.root, docks, apps)
        if args.dry_run:
            print(f'POST {target}')
            print(json.dumps(body, indent=2, ensure_ascii=False))
            return 0
        ans = send(target, 'POST', body)
    except Stop as stop:
        print(f'[FAIL] rule {stop.rule}: {stop.text}')
        return 1
    print(f'Forge {forge}: {len(body["docks"])} dock(s) and {len(body["apps"])} app(s) are registered at {base}')
    for d in ans.get('docks', []):
        state = f'NOT OPEN - {d["error"]}' if d.get('error') else f'{base.rsplit(":", 1)[0]}:{d["port"]}/'
        print(f'  dock {d["dock"]}  {state}')
        for m in d.get('mounts', []):
            print(f'    {m["prefix"]}/  ' + ('mounted' if m.get('ok') else f'NOT MOUNTED - {m.get("error")}'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
