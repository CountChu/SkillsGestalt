#!/usr/bin/env python3
"""Make the config.yaml of a workspace from its shared template and the values of this computer, then AGENTS.md.

A workspace that is cloned on more than one computer cannot keep config.yaml in git: its paths name the home
folder of one computer, and a pull on a different computer writes over that computer's own paths. So the
shared part goes into git as a template, the part of each computer stays out of git, and this script puts
the two together:

  config.shared.yaml  the shared settings, in git; a value of this computer is written {name}
  config.local.yaml   the values of this computer, not in git: a mapping of names to values,
                      such as  home: D:/Work
  config.yaml         what this script writes - read by the skills and the scripts, never edited, not in git

config.shared.yaml is read as text, not as YAML, so that its comments and its order go into config.yaml as they
are; each {name} is replaced by the value of name in config.local.yaml, as written there, and {{name}} by
{name}, as it is. A line that starts with # is a comment, and stays as it is, so that a comment can name a
placeholder; a comment at the end of a line is replaced as the line is. The result must be valid YAML. A {name} that config.local.yaml does not have is an error;
a name of config.local.yaml that config.shared.yaml does not use is only told. A value is put into the text as
it is: write paths with / or in single quotes, as the line of config.shared.yaml needs.

config.yaml starts with a comment line that names the two files. Then, in the same run, the script runs
gen_agents_md.py with the same --root and --check, because AGENTS.md takes its paths from config.yaml.
Each workspace has config.shared.yaml: without it, the script stops with 2.

  (no flag)  write config.yaml, then AGENTS.md and CLAUDE.md
  --check    write nothing; compare config.yaml, AGENTS.md and CLAUDE.md with what would be written
  --ste FILE passed to gen_agents_md.py: also write AGENTS.md with its STE header to FILE

A python without PyYAML, such as the one of the system, runs the script again with the python of the
.venv at the root, .venv/Scripts/python.exe or .venv/bin/python, so that AGENTS.md can give the command
as python gen_config.py. Without such a .venv it stops with 2. Its output is UTF-8 on each console.

Run it from the root of the workspace after a change to config.shared.yaml, to config.local.yaml, to the
template of AGENTS.md or to AGENTS.shared.md. Each file is read with its CRLF line ends made LF; config.yaml
is written with LF. Exit status: 0 the files are written, or are already what it would write; 1 under
--check, one is not; 2 a file is missing or unreadable, config.local.yaml is not a mapping of names to
values, config.shared.yaml uses a name that config.local.yaml does not have, or the result is not valid YAML.
gen_agents_md.py stops with 2 also when config.yaml has no workBranch, or no workBranches that lists it.

Last, the script makes git use the hooks of the common skill group: core.hooksPath of the git repository at the
root names the hooks directory beside this script's directory, so each clone and each Forge that runs this
script gets the same hooks. Without --check it sets core.hooksPath when it is not that directory, and says so;
with --check a core.hooksPath that is not that directory is a FAIL. A root that is not a git repository has no
hooks to set, and is only told. hooks/hooks.md gives the rules that the hooks examine.
"""
from __future__ import annotations

import argparse
import difflib
import re
import subprocess
import sys
from pathlib import Path

try:
    import yaml
except ModuleNotFoundError:  # this python has no PyYAML: run again with the python of the .venv at the root
    import os
    import subprocess
    for venv in (Path('.venv/Scripts/python.exe'), Path('.venv/bin/python')):
        if venv.is_file() and not os.environ.get('GESTALT_VENV_RERUN'):
            sys.exit(subprocess.run([str(venv), *sys.argv], env={**os.environ, 'GESTALT_VENV_RERUN': '1'}).returncode)
    print(f'{sys.executable} has no PyYAML, and the root has no .venv with it: pip install pyyaml', file=sys.stderr)
    sys.exit(2)

for _stream in (sys.stdout, sys.stderr):  # a Windows console or pipe can be cp1252: print Chinese text and icons
    if hasattr(_stream, 'reconfigure'):
        _stream.reconfigure(encoding='utf-8')

TEMPLATE = 'config.shared.yaml'
LOCAL = 'config.local.yaml'
TARGET = 'config.yaml'
HEADER = f'# Made by gen_config.py from {TEMPLATE} and {LOCAL}. Do not change this file: change those two, and run gen_config.py.\n'
PLACEHOLDER = re.compile(r'\{\{(\w+)\}\}|\{(\w+)\}')
NAME = re.compile(r'^\w+$')


def fail(message: str) -> None:
    print(message, file=sys.stderr)
    sys.exit(2)


def read(path: Path) -> str:
    if not path.is_file():
        fail(f'{path}: no such file')
    try:
        return path.read_bytes().decode('utf-8').replace('\r\n', '\n')
    except (OSError, UnicodeDecodeError) as e:
        fail(f'{path}: cannot read it: {e}')


def load_values(path: Path) -> dict[str, str]:
    try:
        data = yaml.safe_load(read(path))
    except yaml.YAMLError as e:
        fail(f'{path}: not valid YAML: {e}')
    if data is None:
        return {}
    if not isinstance(data, dict):
        fail(f'{path}: it must be a mapping of names to values, such as  home: D:/Work')
    values = {}
    for k, v in data.items():
        if not isinstance(k, str) or not NAME.match(k):
            fail(f'{path}: {k!r} is not a name: use only letters, digits and _')
        if isinstance(v, (dict, list)) or v is None:
            fail(f'{path}: {k} must have one value, not {"nothing" if v is None else type(v).__name__}')
        values[k] = str(v)
    return values


def render(root: Path) -> str:
    template = read(root / TEMPLATE)
    values = load_values(root / LOCAL)
    used: set[str] = set()
    missing: list[str] = []

    def replace(m: re.Match) -> str:
        if m.group(1):
            return '{' + m.group(1) + '}'
        name = m.group(2)
        if name not in values:
            missing.append(name)
            return m.group(0)
        used.add(name)
        return values[name]

    text = '\n'.join(line if line.lstrip().startswith('#') else PLACEHOLDER.sub(replace, line)
                     for line in template.split('\n'))
    if missing:
        fail(f'{root / TEMPLATE} uses {", ".join(sorted(set(missing)))}, which {LOCAL} does not have')
    for name in sorted(values.keys() - used):
        print(f'{LOCAL}: {name} is not used in {TEMPLATE}')
    try:
        yaml.safe_load(text)
    except yaml.YAMLError as e:
        fail(f'{TARGET} that {TEMPLATE} and {LOCAL} make is not valid YAML: {e}')
    return HEADER + text


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--root', type=Path, default=Path('.'), help='the root of the workspace (default: .)')
    ap.add_argument('--check', action='store_true', help='compare config.yaml, AGENTS.md and CLAUDE.md with what would be written; write nothing')
    ap.add_argument('--ste', type=Path, help='passed to gen_agents_md.py: also write AGENTS.md with its STE header to this file')
    a = ap.parse_args()

    root = a.root.resolve()
    failed = False
    if not (root / TEMPLATE).is_file():
        fail(f'{root / TEMPLATE}: no such file: each agency keeps its settings in it, and the values of each '
             f'computer in {LOCAL}; move them there from {TARGET}, as forge-setup.md tells')
    text = render(root)
    target = root / TARGET
    now = target.read_bytes().decode('utf-8').replace('\r\n', '\n') if target.is_file() else ''
    if not a.check:
        if now != text:
            target.write_bytes(text.encode('utf-8'))
        print(f'{TARGET}: {"written" if now != text else "unchanged"}')
    elif now == text:
        print(f'{TARGET}: PASS - it is what {TEMPLATE} and {LOCAL} make')
    else:
        sys.stdout.writelines(difflib.unified_diff(now.splitlines(True), text.splitlines(True),
                                                   TARGET, f'{TARGET} from {TEMPLATE}'))
        print(f'\n{TARGET}: FAIL - it is not what {TEMPLATE} and {LOCAL} make.')
        print(f'Change {TEMPLATE} or {LOCAL}, not {TARGET}, and then run gen_config.py without --check.')
        failed = True
    sys.stdout.flush()

    command = [sys.executable, str(Path(__file__).with_name('gen_agents_md.py')), '--root', str(root)]
    command += (['--check'] if a.check else []) + (['--ste', str(a.ste)] if a.ste else [])
    code = subprocess.run(command).returncode
    if code == 2:
        sys.exit(2)
    if not hooks_path(root, a.check):
        failed = True
    if failed or code:
        sys.exit(1)


def hooks_path(root: Path, check: bool) -> bool:
    """Make core.hooksPath name the hooks of the common skill group; False when --check finds it is not."""
    hooks = (Path(__file__).resolve().parent.parent / 'hooks').as_posix()
    if subprocess.run(['git', '-C', str(root), 'rev-parse', '--git-dir'], capture_output=True).returncode:
        print(f'core.hooksPath: {root} is not a git repository, so it has no hooks to set')
        return True
    now = subprocess.run(['git', '-C', str(root), 'config', '--local', '--get', 'core.hooksPath'],
                         capture_output=True, text=True).stdout.strip()
    if now == hooks:
        print(f'core.hooksPath: {"PASS - " if check else ""}unchanged, {hooks}')
        return True
    if check:
        print(f'core.hooksPath: FAIL - it is {now or "not set"}, not {hooks}: run gen_config.py without --check')
        return False
    subprocess.run(['git', '-C', str(root), 'config', '--local', 'core.hooksPath', hooks], check=True)
    print(f'core.hooksPath: set to {hooks} (it was {now or "not set"}); hooks/hooks.md gives the rules of the hooks')
    return True


if __name__ == '__main__':
    main()
