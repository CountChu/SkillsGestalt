#!/usr/bin/env python3
"""The registry kernel of AppDock: every rule about what a Forge may register lives here.

The server reads one JSON object on stdin and gets one JSON object back on stdout.
It parses none of the domain: it passes the request through, writes the registry
this kernel returns, and opens and closes the dock ports of the plan.

Request:
    {"action": "register", "forge": "<name>", "payload": {...}, "registry": {...}, "controlPort": 8780}
    {"action": "remove",   "forge": "<name>", "registry": {...}, "controlPort": 8780}
    {"action": "plan",     "registry": {...}, "controlPort": 8780}

Answer:
    {"ok": true,  "registry": {...}, "docks": [...]}
    {"ok": false, "status": 400, "problems": ["..."]}       - the payload has the wrong shape
    {"ok": false, "status": 404, "problems": ["..."]}       - remove of a Forge that is not registered
    {"ok": false, "status": 409, "conflicts": [{...}]}      - the payload conflicts with the registry

A payload is the docks and the apps of one Forge:
    {"docks": {"<dock>": {"title": "...", "port": 8791}},
     "apps":  {"<app>":  {"dock": "<dock>", "label": "...", "href": "/x/",
                          "appDir": "/abs/path", "note": "..."}}}
An app with no appDir is a plain link; an app with one is mounted under the path of its href.
A registration replaces the earlier registration of the same Forge, and nothing else.

Standard library only.
"""

import json
import os
import re
import sys
from datetime import datetime, timezone

NAME = re.compile(r'^[A-Za-z0-9][A-Za-z0-9_.-]{0,63}$')
# The routes of a dock itself. A mount prefix that is one of them would hide it.
RESERVED = {'/', '/index.html', '/app.css', '/healthz'}
TEXT_FIELDS = ('label', 'href', 'note')


def empty_registry():
    return {'version': 1, 'forges': {}}


def mount_prefix(href):
    """The path of a mounted app's href is its prefix, without a trailing slash."""
    raw = str(href).split('?')[0].split('#')[0]
    if not raw.startswith('/'):
        return None
    return raw.rstrip('/') or '/'


def check_registry(reg):
    if not isinstance(reg, dict) or not isinstance(reg.get('forges'), dict):
        return ['the registry is not an object with a forges object']
    return []


def check_payload(forge, payload, control_port):
    """The problems of shape, each named. A payload with a problem changes nothing."""
    problems = []
    if not isinstance(forge, str) or not NAME.match(forge):
        problems.append(f'the Forge name {forge!r} is not a name: letters, digits, _ . - only')
    if not isinstance(payload, dict):
        return problems + ['the body is not a JSON object with docks and apps']
    extra = sorted(set(payload) - {'docks', 'apps'})
    if extra:
        problems.append(f'the body has keys that AppDock does not know: {", ".join(extra)}')
    docks, apps = payload.get('docks'), payload.get('apps')
    if not isinstance(docks, dict) or not docks:
        problems.append('docks is missing, or is not a mapping with at least one dock')
        docks = {}
    if not isinstance(apps, dict):
        problems.append('apps is missing, or is not a mapping')
        apps = {}

    for name, d in docks.items():
        where = f'dock {name}'
        if not NAME.match(name):
            problems.append(f'{where}: the name is not a name: letters, digits, _ . - only')
        if not isinstance(d, dict):
            problems.append(f'{where}: is not a mapping with title and port')
            continue
        if not isinstance(d.get('title'), str) or not d['title'].strip():
            problems.append(f'{where}: title is missing, or is not text')
        port = d.get('port')
        if not isinstance(port, int) or isinstance(port, bool) or not 1 <= port <= 65535:
            problems.append(f'{where}: port is not a whole number from 1 to 65535')
        elif port == control_port:
            problems.append(f'{where}: port {port} is the control port of AppDock')
        extra = sorted(set(d) - {'title', 'port'})
        if extra:
            problems.append(f'{where}: keys that AppDock does not know: {", ".join(extra)}')

    for name, a in apps.items():
        where = f'app {name}'
        if not NAME.match(name):
            problems.append(f'{where}: the name is not a name: letters, digits, _ . - only')
        if not isinstance(a, dict):
            problems.append(f'{where}: is not a mapping')
            continue
        if a.get('dock') not in docks:
            problems.append(f'{where}: dock {a.get("dock")!r} is not one of the docks of this Forge')
        for k in TEXT_FIELDS:
            if k in a and not isinstance(a[k], str):
                problems.append(f'{where}: {k} is not text')
        if not isinstance(a.get('label'), str) or not a['label'].strip():
            problems.append(f'{where}: label is missing')
        if not isinstance(a.get('href'), str) or not a['href'].strip():
            problems.append(f'{where}: href is missing')
        if 'appDir' in a:
            app_dir = a['appDir']
            if not isinstance(app_dir, str) or not os.path.isabs(app_dir):
                problems.append(f'{where}: appDir is not an absolute path')
            prefix = mount_prefix(a.get('href', ''))
            if prefix is None:
                problems.append(f'{where}: a mounted app needs an href that is a path, such as /name/')
            elif prefix in RESERVED:
                problems.append(f'{where}: the path {prefix} is a route of the dock itself')
        extra = sorted(set(a) - {'dock', 'appDir', *TEXT_FIELDS})
        if extra:
            problems.append(f'{where}: keys that AppDock does not know: {", ".join(extra)}')
    return problems


def entries(reg):
    """Each dock and each app of each Forge, in a fixed order: Forge name, then entry name."""
    docks, apps = [], []
    for forge in sorted(reg['forges']):
        f = reg['forges'][forge]
        for name in sorted(f.get('docks', {})):
            docks.append((forge, name, f['docks'][name]))
        for name in sorted(f.get('apps', {})):
            apps.append((forge, name, f['apps'][name]))
    return docks, apps


def find_conflicts(reg, forge):
    """The conflicts that the registration of this Forge makes with the other Forges.

    Each conflict names the Forges, the dock and the apps, so that the user can fix one of them."""
    out = []
    docks, apps = entries(reg)

    by_name = {}
    for f, name, d in docks:
        by_name.setdefault(name, []).append((f, d))
    for name, owners in by_name.items():
        ports = {d['port'] for _, d in owners}
        if len(ports) > 1:
            mine = [(f, d) for f, d in owners if f == forge]
            if mine:
                others = [(f, d) for f, d in owners if f != forge]
                out.append({
                    'kind': 'dock port',
                    'dock': name,
                    'message': f'dock {name} has port {mine[0][1]["port"]} in Forge {forge}, '
                               + ', '.join(f'and port {d["port"]} in Forge {f}' for f, d in others),
                    'forges': sorted({f for f, _ in owners}),
                })

    by_port = {}
    for f, name, d in docks:
        by_port.setdefault(d['port'], set()).add(name)
    for port, names in by_port.items():
        if len(names) > 1 and any(name in reg['forges'][forge]['docks'] for name in names):
            out.append({
                'kind': 'port shared',
                'port': port,
                'message': f'port {port} is the port of more than one dock: {", ".join(sorted(names))}',
                'docks': sorted(names),
            })

    by_dir = {}
    for f, name, a in apps:
        if 'appDir' in a:
            by_dir.setdefault(os.path.normcase(os.path.normpath(a['appDir'])), []).append((f, name, a))
    for app_dir, owners in by_dir.items():
        dock_names = {a['dock'] for _, _, a in owners}
        if len(dock_names) > 1 and any(f == forge for f, _, _ in owners):
            out.append({
                'kind': 'app in two docks',
                'appDir': owners[0][2]['appDir'],
                'message': f'the app at {owners[0][2]["appDir"]} is in more than one dock: '
                           + ', '.join(f'dock {a["dock"]} as app {n} of Forge {f}' for f, n, a in owners),
                'apps': [{'forge': f, 'app': n, 'dock': a['dock']} for f, n, a in owners],
            })

    by_mount = {}
    for f, name, a in apps:
        if 'appDir' in a:
            by_mount.setdefault((a['dock'], mount_prefix(a['href'])), []).append((f, name))
    for (dock, prefix), owners in by_mount.items():
        if len(owners) > 1 and any(f == forge for f, _ in owners):
            out.append({
                'kind': 'same mount path',
                'dock': dock,
                'path': prefix,
                'message': f'dock {dock} has more than one app at {prefix}: '
                           + ', '.join(f'app {n} of Forge {f}' for f, n in owners),
                'apps': [{'forge': f, 'app': n} for f, n in owners],
            })
    return out


def plan(reg):
    """The docks to serve: each dock name once, with its port, its title and its entries.

    Two Forges can use one dock with the same port. The title is the title that the first
    Forge, in name order, gives."""
    docks, apps = entries(reg)
    out = {}
    for f, name, d in docks:
        dock = out.setdefault(name, {'name': name, 'title': d['title'], 'port': d['port'],
                                     'forges': [], 'apps': []})
        dock['forges'].append(f)
    for f, name, a in apps:
        out[a['dock']]['apps'].append({
            'forge': f, 'name': name, 'label': a['label'], 'href': a['href'],
            'note': a.get('note', ''), 'appDir': a.get('appDir'),
            'prefix': mount_prefix(a['href']) if 'appDir' in a else None,
        })
    return [out[k] for k in sorted(out)]


def handle(req):
    if not isinstance(req, dict):
        return {'ok': False, 'status': 400, 'problems': ['the request is not a JSON object']}
    reg = req.get('registry') or empty_registry()
    problems = check_registry(reg)
    if problems:
        return {'ok': False, 'status': 500, 'problems': problems}
    control_port = req.get('controlPort')
    action = req.get('action')

    if action == 'plan':
        return {'ok': True, 'registry': reg, 'docks': plan(reg)}

    forge = req.get('forge')
    if action == 'remove':
        if forge not in reg['forges']:
            return {'ok': False, 'status': 404, 'problems': [f'Forge {forge} is not registered']}
        new = {**reg, 'forges': {k: v for k, v in reg['forges'].items() if k != forge}}
        return {'ok': True, 'registry': new, 'docks': plan(new)}

    if action == 'register':
        payload = req.get('payload')
        problems = check_payload(forge, payload, control_port)
        if problems:
            return {'ok': False, 'status': 400, 'problems': problems}
        entry = {'registeredAt': datetime.now(timezone.utc).isoformat(timespec='seconds'),
                 'docks': payload['docks'], 'apps': payload['apps']}
        new = {**reg, 'forges': {**reg['forges'], forge: entry}}
        conflicts = find_conflicts(new, forge)
        if conflicts:
            return {'ok': False, 'status': 409, 'conflicts': conflicts}
        return {'ok': True, 'registry': new, 'docks': plan(new)}

    return {'ok': False, 'status': 400, 'problems': [f'the action {action!r} is not register, remove or plan']}


def main():
    try:
        req = json.loads(sys.stdin.read() or 'null')
    except json.JSONDecodeError as err:
        ans = {'ok': False, 'status': 400, 'problems': [f'the request is not JSON: {err}']}
    else:
        ans = handle(req)
    sys.stdout.write(json.dumps(ans, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
