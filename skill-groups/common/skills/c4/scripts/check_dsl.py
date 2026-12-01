#!/usr/bin/env python3
"""Check a Structurizr workspace.dsl with the local structurizr command, for Step 4 of the c4 skill.

The script runs three commands of the structurizr command on the DSL:
  1. `structurizr validate -workspace <dsl>`: the real parser of Structurizr reads the DSL.
  2. `structurizr inspect -workspace <dsl>`: the findings about the modeling conventions, one line
     each, `<LEVEL> | <rule> | <message>`.
  3. `structurizr export -workspace <dsl> -format json -output <Working Dir>/export`: the workspace as
     JSON, from which the script counts the elements and the relationships of each view.
inspect and export run only when validate gives no error. The output of each command is kept in the
Working Dir without its WARNING lines: validate.txt, inspect.txt and export.txt.

The script writes check.json in the Working Dir:
  {"dsl": <path>, "valid": true|false, "validate_errors": [<line>, ...],
   "findings": [{"level": "ERROR", "rule": "...", "message": "..."}, ...],
   "views": [{"type": "systemContext", "key": "SystemContext", "elements": 5, "relationships": 5,
              "element_ids": ["user", "invFinSight", ...]}, ...],
   "model": {"people": N, "softwareSystems": N, "containers": N, "components": N,
             "deploymentNodes": N, "relationships": N},
   "not_shown": ["invFinSight.scripts.mopsParse", ...],
   "no_source": ["invFinSight.public", ...],
   "diff": null | {"added": [<id>, ...], "removed": [<id>, ...],
                   "renamed": [{"what": "id", "from": <old id>, "to": <new id>},
                               {"what": "name", "id": <id>, "from": <old name>, "to": <new name>}, ...],
                   "relationships": {"added": ["<from id> -> <to id>", ...], "removed": [...]}}
                | {"error": <why the previous workspace file cannot be read>}}
An element id is the DSL identifier that the export keeps, for example `invFinSight.scripts.fetchReport`;
a deployment view gives the ids of the containers of its container instances. not_shown lists each
person, software system, container and component that no view shows, and no_source each one that has
no property `source`: the file path, from the root of the app, that the c4 skill read it from.

With --previous, the workspace file as it was before the run, the script also exports that file and
compares the two models, which is the diff: an element is added or removed by its id; it is renamed
when its id changed and its kind and its source did not, or when its name changed under the same id. A
relationship is the pair of the ids it joins, counted as often as the DSL declares it, whatever its
verb phrase; a relationship that Structurizr implies from another one is not counted. A pair of a
renamed element is compared under its new id. diff is null without --previous.
It prints a short summary of the same data.

The DSL is read where it is: a `!adrs` or `!include` in it is read from its directory, and no file
beside the DSL changes. A relative --dir is read from the workspace root: the directory --workspace
names, or else the nearest directory, from the current directory up, whose config.yaml has
skillGroups. Standard library only.

Usage:
  python check_dsl.py --dsl <path to workspace.dsl> --dir <Working Dir> [--previous <previous.dsl>]
                      [--workspace <root>]

Exit status: 0 the DSL is valid; 1 validate gives an error, and check.json lists it; 2 a bad argument,
no structurizr command, or an export of the DSL that cannot be read. A previous workspace file that
cannot be exported does not change the exit status: its diff gives the error.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path

VIEW_TYPES = [
    ('systemLandscapeViews', 'systemLandscape'),
    ('systemContextViews', 'systemContext'),
    ('containerViews', 'container'),
    ('componentViews', 'component'),
    ('dynamicViews', 'dynamic'),
    ('deploymentViews', 'deployment'),
]
FINDING_RE = re.compile(r'^\s*([A-Z]+)\s*\|\s*([^|]+?)\s*\|\s*(.+?)\s*$')
ANSI_RE = re.compile(r'\x1b\[[0-9;]*m')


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


def run(command: list[str], cwd: Path) -> tuple[int, list[str]]:
    done = subprocess.run(command, cwd=cwd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    lines = []
    for line in (done.stdout + done.stderr).splitlines():
        line = ANSI_RE.sub('', line).rstrip()
        if line and 'WARNING' not in line:
            lines.append(line)
    return done.returncode, lines


def keep(directory: Path, name: str, lines: list[str]) -> None:
    (directory / name).write_text('\n'.join(lines) + '\n', encoding='utf-8', newline='\n')


def error_lines(lines: list[str]) -> list[str]:
    found = [line for line in lines if 'ERROR' in line or 'Exception' in line]
    return found or lines[-5:]


def identifiers(model: dict) -> tuple[dict, list[str]]:
    """Map each element id of the export to its DSL identifier, and list the people, software
    systems, containers and components in the order of the model."""
    names: dict = {}
    listed: list[str] = []

    def add(element: dict, keep: bool) -> None:
        identifier = element.get('properties', {}).get('structurizr.dsl.identifier', element.get('name', ''))
        names[element['id']] = identifier
        if keep:
            listed.append(identifier)

    for person in model.get('people', []):
        add(person, True)
    for system in model.get('softwareSystems', []):
        add(system, True)
        for container in system.get('containers', []):
            add(container, True)
            for component in container.get('components', []):
                add(component, True)

    def nodes(node: dict) -> None:
        add(node, False)
        for child in node.get('children', []):
            nodes(child)
        for instance in node.get('containerInstances', []):
            names[instance['id']] = names.get(instance.get('containerId'), instance['id'])
        for instance in node.get('softwareSystemInstances', []):
            names[instance['id']] = names.get(instance.get('softwareSystemId'), instance['id'])

    for node in model.get('deploymentNodes', []):
        nodes(node)
    return names, listed


def count_model(model: dict) -> dict:
    counts = {'people': len(model.get('people', [])), 'softwareSystems': 0, 'containers': 0,
              'components': 0, 'deploymentNodes': 0, 'relationships': 0}

    def relationships(element: dict) -> None:
        counts['relationships'] += len(element.get('relationships', []))

    for person in model.get('people', []):
        relationships(person)
    for system in model.get('softwareSystems', []):
        counts['softwareSystems'] += 1
        relationships(system)
        for container in system.get('containers', []):
            counts['containers'] += 1
            relationships(container)
            for component in container.get('components', []):
                counts['components'] += 1
                relationships(component)

    def nodes(node: dict) -> None:
        counts['deploymentNodes'] += 1
        relationships(node)
        for child in node.get('children', []):
            nodes(child)
        for instance in node.get('containerInstances', []) + node.get('softwareSystemInstances', []):
            relationships(instance)

    for node in model.get('deploymentNodes', []):
        nodes(node)
    return counts


def export_json(command: str, dsl: Path, out: Path) -> tuple[list[str], dict | None, str | None]:
    """Export a DSL file as JSON into `out`, read where it is: the output lines, and the workspace, or
    None with the cause. The export is named after the DSL file: workspace.dsl gives workspace.json."""
    out.mkdir(exist_ok=True)
    _, lines = run([command, 'export', '-workspace', dsl.name, '-format', 'json', '-output', str(out)], dsl.parent)
    exported = out / f'{dsl.stem}.json'
    try:
        return lines, json.loads(exported.read_text(encoding='utf-8')), None
    except (OSError, ValueError) as e:
        # the export's own error tells why: a DSL that does not parse writes no JSON
        return lines, None, '; '.join(error_lines(lines)) if lines else f'{exported}: {e}'


def elements_of(model: dict) -> dict[str, dict]:
    """Each person, software system, container and component, by its DSL identifier: its kind, its name and
    its property source."""
    found: dict[str, dict] = {}

    def add(element: dict, kind: str) -> None:
        properties = element.get('properties', {})
        identifier = properties.get('structurizr.dsl.identifier', element.get('name', ''))
        found[identifier] = {'kind': kind, 'name': element.get('name', ''), 'source': properties.get('source')}

    for person in model.get('people', []):
        add(person, 'person')
    for system in model.get('softwareSystems', []):
        add(system, 'softwareSystem')
        for container in system.get('containers', []):
            add(container, 'container')
            for component in container.get('components', []):
                add(component, 'component')
    return found


def relationships_of(model: dict, names: dict) -> Counter:
    """Each relationship the DSL declares, as the pair of ids it joins, counted as often as it is declared.
    One that Structurizr implies from another, which carries linkedRelationshipId, is left out."""
    pairs: Counter = Counter()

    def scan(element: dict) -> None:
        for relationship in element.get('relationships', []):
            if 'linkedRelationshipId' not in relationship:
                pairs[(names.get(relationship['sourceId'], relationship['sourceId']),
                       names.get(relationship['destinationId'], relationship['destinationId']))] += 1

    for person in model.get('people', []):
        scan(person)
    for system in model.get('softwareSystems', []):
        scan(system)
        for container in system.get('containers', []):
            scan(container)
            for component in container.get('components', []):
                scan(component)
    return pairs


def compare(before: dict, after: dict) -> dict:
    """What changed from the previous model to this one: elements added, removed and renamed, and the
    relationships added and removed."""
    old, new = elements_of(before), elements_of(after)
    removed = [i for i in old if i not in new]
    added = [i for i in new if i not in old]
    renamed: list[dict] = []
    moved: dict[str, str] = {}
    # an element whose id changed, while its kind and its source stayed
    for identifier in list(removed):
        was = old[identifier]
        match = next((i for i in added if was['source'] and new[i]['kind'] == was['kind']
                      and new[i]['source'] == was['source']), None)
        if match is not None:
            renamed.append({'what': 'id', 'from': identifier, 'to': match})
            moved[identifier] = match
            removed.remove(identifier)
            added.remove(match)
    renamed += [{'what': 'name', 'id': i, 'from': old[i]['name'], 'to': new[i]['name']}
                for i in old if i in new and old[i]['name'] != new[i]['name']]
    old_names, _ = identifiers(before)
    new_names, _ = identifiers(after)
    # a relationship of an element whose id changed is compared under its new id
    was = Counter({(moved.get(a, a), moved.get(b, b)): n for (a, b), n in relationships_of(before, old_names).items()})
    now = relationships_of(after, new_names)

    def listed(pairs: Counter) -> list[str]:
        return [f'{a} -> {b}' for (a, b), n in sorted(pairs.items()) for _ in range(n)]

    return {'added': added, 'removed': removed, 'renamed': renamed,
            'relationships': {'added': listed(now - was), 'removed': listed(was - now)}}


def main() -> None:
    parser = argparse.ArgumentParser(description='Check a workspace.dsl with the local structurizr command.')
    parser.add_argument('--dsl', required=True, help='the workspace.dsl to check')
    parser.add_argument('--dir', required=True, help='the Working Dir of the run')
    parser.add_argument('--previous', help='the workspace file as it was before the run: compare the two models')
    parser.add_argument('--workspace', help='the root of the workspace')
    args = parser.parse_args()

    dsl = Path(args.dsl).resolve()
    if not dsl.is_file():
        fail(f'--dsl {args.dsl}: no such file')
    previous = Path(args.previous).resolve() if args.previous else None
    if previous is not None and not previous.is_file():
        fail(f'--previous {args.previous}: no such file')
    directory = run_dir(args.dir, args.workspace)
    command = shutil.which('structurizr')
    if command is None:
        fail('no structurizr command on the PATH: install it with `brew install structurizr`')

    result = {'dsl': str(dsl), 'valid': False, 'validate_errors': [], 'findings': [], 'views': [], 'model': {},
              'not_shown': [], 'no_source': [], 'diff': None}

    code, lines = run([command, 'validate', '-workspace', dsl.name], dsl.parent)
    keep(directory, 'validate.txt', lines)
    if code != 0 or any('ERROR' in line for line in lines):
        result['validate_errors'] = error_lines(lines)
        (directory / 'check.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
        print(f'validate: FAIL ({len(result["validate_errors"])} lines)')
        for line in result['validate_errors']:
            print(f'  {line}')
        sys.exit(1)
    result['valid'] = True

    _, lines = run([command, 'inspect', '-workspace', dsl.name], dsl.parent)
    keep(directory, 'inspect.txt', lines)
    for line in lines:
        match = FINDING_RE.match(line)
        if match:
            result['findings'].append({'level': match.group(1), 'rule': match.group(2), 'message': match.group(3)})

    lines, data, error = export_json(command, dsl, directory / 'export')
    keep(directory, 'export.txt', lines)
    if data is None:
        fail(f'the export cannot be read: {error}')
    views = data.get('views', {})
    names, listed = identifiers(data.get('model', {}))
    shown: set[str] = set()
    for group, kind in VIEW_TYPES:
        for view in views.get(group, []):
            ids = [names.get(e['id'], e['id']) for e in view.get('elements', [])]
            shown.update(ids)
            result['views'].append({'type': kind, 'key': view.get('key', ''),
                                    'elements': len(view.get('elements', [])),
                                    'relationships': len(view.get('relationships', [])),
                                    'element_ids': ids})
    result['model'] = count_model(data.get('model', {}))
    result['not_shown'] = [identifier for identifier in listed if identifier not in shown]
    result['no_source'] = [i for i, element in elements_of(data.get('model', {})).items() if not element['source']]
    if previous is not None:
        lines, before, error = export_json(command, previous, directory / 'previous-export')
        keep(directory, 'previous-export.txt', lines)
        result['diff'] = {'error': error} if before is None else compare(before.get('model', {}), data.get('model', {}))

    (directory / 'check.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
    print('validate: OK')
    print(f'inspect: {len(result["findings"])} findings')
    for finding in result['findings']:
        print(f'  {finding["level"]} | {finding["rule"]} | {finding["message"]}')
    print('views:')
    for view in result['views']:
        print(f'  {view["type"]} {view["key"]}: {view["elements"]} elements, {view["relationships"]} relationships')
    print('model: ' + ', '.join(f'{key} {value}' for key, value in result['model'].items()))
    print('not shown in any view: ' + (', '.join(result['not_shown']) or 'none'))
    print('no source: ' + (', '.join(result['no_source']) or 'none'))
    diff = result['diff']
    if diff is None:
        print('changes: no previous workspace file')
    elif 'error' in diff:
        print(f'changes: the previous workspace file cannot be exported: {diff["error"]}')
    else:
        moves = diff['relationships']
        print(f'changes: {len(diff["added"])} added, {len(diff["removed"])} removed, {len(diff["renamed"])} renamed; '
              f'relationships {len(moves["added"])} added, {len(moves["removed"])} removed')
        for identifier in diff['added']:
            print(f'  + {identifier}')
        for identifier in diff['removed']:
            print(f'  - {identifier}')
        for change in diff['renamed']:
            print(f'  ~ id {change["from"]} -> {change["to"]}' if change['what'] == 'id' else
                  f'  ~ name of {change["id"]}: {change["from"]} -> {change["to"]}')
        for pair in moves['added']:
            print(f'  + {pair}')
        for pair in moves['removed']:
            print(f'  - {pair}')


if __name__ == '__main__':
    main()
