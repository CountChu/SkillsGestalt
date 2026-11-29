"""Resolve the imp-app session of one app: its Run Number, Checkpoint Dir and run record.

One app is one session spread over many invocations: the FIRST command run against an app gets a
Run Number, and every later command - whichever it is - reopens a run of that app: the run the user
names, or else the newest one. That is why this is a script and not a paragraph: two invocations
of one app must not be able to land in different directories.

The layout is the one run-data-rules.md gives:

- Checkpoint Dir  checkpoints\\imp-app\\{yymmdd}.{N}\\
- run record  database\\skill-runs\\imp-app\\{yymmdd}.{N}.yaml

A run belongs to an app when the `step_0.yaml` of its Checkpoint Dir carries `app: <name>`.
A Checkpoint Dir in the older `{app}-{yymmdd-hhmm}` form is not a run and is not reopened.

A new run gets its Run Number and its run record from the shared step saver of common/scripts,
`save_step.py`, with --prompt and --model as the first item of `prompts`: the largest `{N}` of today
in `database\\skill-runs\\imp-app\\` and in the Checkpoint Dir, plus 1, written at once so that a
different run cannot take the same number. A command that reopens a run adds its own item with the
first save of its Step 0, `save_step.py --prompt --model`.

The workspace root is the root of the workspace the skill runs in: the directory `--workspace`
names, or else the nearest directory, from the current directory up, whose `config.yaml` has
`skillGroups` - the workspace configuration, which names the skill groups the workspace reads.

It is never found from this file. A workspace can read a skill group in place from a different
workspace, and then the `config.yaml` above this file is that other workspace's, with its own
`checkpoints`: the Run Number, the Checkpoint Dir and the run record would all land in the wrong
workspace. The walk goes up, so a run from a directory below the root still finds the
root and makes no `checkpoints` there; the `skillGroups` key passes over the `config.yaml` of an
app dir or of a skill, which a workspace can hold below its root.

The test runner and the deploy tool find the root with `workspace_root` from here, so a relative
`--out` naming the Checkpoint Dir this script printed lands where it points.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))  # the step saver of common/scripts
import save_step  # noqa: E402

SKILL = "imp-app"
COMMANDS = ("vibe", "reverse", "update", "doc", "test", "start", "deploy")
RUN_RE = re.compile(r"^(?P<date>\d{6})\.(?P<n>[1-9]\d*)$")
# The app name is the app dir's last path segment with a trailing -app stripped, spelled as the
# directory is. It names a document, so nothing but word characters and dashes.
APP_RE = re.compile(r"^[A-Za-z0-9]+([-_][A-Za-z0-9]+)*$")
WORKSPACE_HELP = ("the root of the workspace the skill runs in (default: the nearest directory, "
                  "from the current directory up, whose config.yaml has skillGroups)")


def workspace_config(d: Path) -> dict | None:
    """The workspace configuration in d: its config.yaml when that has a skillGroups mapping, else None."""
    cfg = d / "config.yaml"
    if not cfg.is_file():
        return None
    try:
        with open(cfg, encoding="utf-8") as fh:
            doc = yaml.safe_load(fh)
    except (OSError, UnicodeDecodeError, yaml.YAMLError):
        return None
    return doc if isinstance(doc, dict) and isinstance(doc.get("skillGroups"), dict) else None


def workspace_root(explicit: str | None = None) -> Path:
    """The root of the workspace the skill runs in: --workspace, or else the nearest directory, from
    the current directory up, whose config.yaml has skillGroups - never found from this file."""
    if explicit:
        root = Path(explicit).expanduser().resolve()
        if workspace_config(root) is None:
            sys.exit(f"--workspace {explicit}: {root} holds no config.yaml with skillGroups; "
                     "name the root of the workspace the skill runs in")
        return root
    here = Path.cwd().resolve()
    for d in (here, *here.parents):
        if workspace_config(d) is not None:
            return d
    sys.exit(f"no config.yaml with skillGroups in {here} or in a directory above it; "
             "run from the workspace the skill runs in, or pass --workspace")


def run_key(run: str) -> tuple[str, int]:
    m = RUN_RE.match(run)
    return (m.group("date"), int(m.group("n")))


def app_runs(skill_ckpt: Path, app: str) -> list[str]:
    """The Run Numbers whose step_0.yaml names this app, oldest first."""
    runs: list[str] = []
    if not skill_ckpt.is_dir():
        return runs
    for d in skill_ckpt.iterdir():
        if not (d.is_dir() and RUN_RE.match(d.name)):
            continue
        step0 = d / "step_0.yaml"
        if not step0.is_file():
            continue
        try:
            with open(step0, encoding="utf-8") as fh:
                doc = yaml.safe_load(fh) or {}
        except yaml.YAMLError:
            continue
        if isinstance(doc, dict) and doc.get("app") == app:
            runs.append(d.name)
    runs.sort(key=run_key)
    return runs



def main() -> None:
    ap = argparse.ArgumentParser(description="Resolve the imp-app session of one app.")
    ap.add_argument("--app", required=True, help="app name, e.g. InvCov")
    ap.add_argument("--command", required=True, choices=COMMANDS, help="the command being run")
    ap.add_argument("--run", help="reopen this run, {yymmdd}.{N}, instead of the newest run of the app")
    ap.add_argument("--new", action="store_true", help="get a new Run Number even though the app has a run")
    ap.add_argument("--prompt", help="the canonical skill invocation, for the run record of a new run")
    ap.add_argument("--model", help="the AI model that operates the command, for the run record of a new run")
    ap.add_argument("--workspace", help=WORKSPACE_HELP)
    ap.add_argument("--dry-run", action="store_true",
                    help="print what would be resolved; create no directory and write no run record")
    args = ap.parse_args()

    if not APP_RE.match(args.app):
        sys.exit(f"app name '{args.app}' names a document; use letters, digits, - or _")
    if args.run and args.new:
        sys.exit("--run reopens a run and --new makes one; pass one of them")
    if args.run and not RUN_RE.match(args.run):
        sys.exit(f"'{args.run}' is not a Run Number; the form is {{yymmdd}}.{{N}}, e.g. 261106.1")

    root = workspace_root(args.workspace)
    skill_ckpt = root / "checkpoints" / SKILL
    records_dir = root / "database" / "skill-runs" / SKILL
    runs = app_runs(skill_ckpt, args.app)

    if args.run:
        if args.run not in runs:
            sys.exit(f"run {args.run} is not a run of {args.app}; its runs are: {', '.join(runs) or 'none'}")
        run, opened = args.run, "reopened"
    elif runs and not args.new:
        run, opened = runs[-1], "reopened"
    else:
        today = datetime.now().strftime("%y%m%d")
        run, opened = f"{today}.{save_step.next_number(root, SKILL, today, 'checkpoints')}", "created"

    ckpt_dir = skill_ckpt / run
    record = records_dir / f"{run}.yaml"

    if opened == "created" and not args.dry_run:
        if not args.prompt or not args.model:
            sys.exit("a new run needs --prompt, the canonical skill invocation, and --model, for its run record")
        try:
            run = save_step.new_run(root, SKILL, args.prompt, args.model)["run"]
        except save_step.SaveError as e:
            sys.exit(f"[FAIL] {e}")
        ckpt_dir, record = skill_ckpt / run, records_dir / f"{run}.yaml"

    print(json.dumps({
        "workspace": root.as_posix(),
        "app": args.app,
        "command": args.command,
        "run": run,
        "checkpointDir": ckpt_dir.relative_to(root).as_posix(),
        "runRecord": record.relative_to(root).as_posix(),
        "opened": opened,
        "runs": runs,
        "dryRun": args.dry_run,
    }, indent=2))


if __name__ == "__main__":
    main()
