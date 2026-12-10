"""Make the throwaway copy of one imp-app app dir, for a server that runs on a spare port.

A step that starts the app to probe or to scan it starts it on this copy, never on the app dir:
a server of the app can write into the app dir, for example the local data that its app config
names, and a copy that carries that data starts what that data names.

The copy has only these files:

- the code files, as `code_hashes.py` gives them: `server.js`, `app.js`, `app.config.json`,
  `start.cmd`, `README.txt` and every file under `public/`, `scripts/` and `tests/`;
- with --with-docs, also the lifecycle record `.imp-app.json` and every file under `docs/`,
  for a scan that reads the app documents.

It never copies a file or a directory whose name has `.local.`, a `.structurizr/` or a
`__pycache__/`, and it copies no other file of the app dir: no local data, no log, no `.gitignore`.
It prints each file and each directory that it left out, with the cause.

In the copy, the app config differs from the app dir's in two ways only:

- its `port` is --port, the spare port;
- each string value that is a relative path that goes out of the app dir, as `../data`, is the
  absolute path that it gives from the app dir, because the copy is in a different directory.

A relative path that stays in the app dir is kept: in the copy it points into the copy, where the
local data that it names is not there.

    python make_copy.py --app-dir <dir> --out <copy dir> --port <spare port> [--with-docs]

--out must not be there: each copy is made fresh. A relative --app-dir or --out is resolved
against the workspace root, found as the session resolver finds it.
It prints one JSON object: the app dir, the copy, the port, the paths it made absolute, the number
of files it copied, and `leftOut`.
Exit status: 0 the copy is made; 2 a fault, and nothing is copied.
"""
from __future__ import annotations

import argparse
import json
import os
import posixpath
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from code_hashes import RECORD, code_files  # noqa: E402  the one list of the code files
from resolve_session import WORKSPACE_HELP, workspace_root  # noqa: E402  the root the session resolver prints its paths relative to

APP_CONFIG = "app.config.json"
DOCS = "docs"
NEVER_DIRS = {".structurizr": "data of Structurizr local", "__pycache__": "a cache of Python"}
LOCAL = ".local."


def fail(message: str) -> None:
    print(message, file=sys.stderr)
    sys.exit(2)


def resolve(path: str, workspace: str | None) -> Path:
    p = Path(path).expanduser()
    return p.resolve() if p.is_absolute() else (workspace_root(workspace) / p).resolve()


def never(name: str) -> str | None:
    """The cause when a file or a directory of this name is never copied, else None."""
    if name in NEVER_DIRS:
        return NEVER_DIRS[name]
    if LOCAL in name:
        return "local data of this computer"
    return None


def wanted(app_dir: Path, with_docs: bool) -> set[str]:
    """The files to copy, as paths relative to the app dir with forward slashes."""
    files = set(code_files(app_dir))
    if with_docs:
        if (app_dir / RECORD).is_file():
            files.add(RECORD)
        base = app_dir / DOCS
        if base.is_dir():
            files.update(p.relative_to(app_dir).as_posix() for p in base.rglob("*") if p.is_file())
    return {f for f in files if not any(never(part) for part in f.split("/"))}


def left_out(app_dir: Path, keep: set[str]) -> list[dict]:
    """Each file and directory of the app dir that is not copied, with the cause.

    A directory that has no file to copy is given once, with the number of its files."""
    keep_dirs = {"/".join(f.split("/")[:i]) for f in keep for i in range(1, f.count("/") + 1)}
    out: list[dict] = []
    for top, dirs, files in os.walk(app_dir):
        rel_top = Path(top).relative_to(app_dir).as_posix()
        rel_top = "" if rel_top == "." else rel_top + "/"
        for d in sorted(dirs):
            rel = rel_top + d
            cause = never(d)
            if cause is None and rel not in keep_dirs:
                cause = "not a code file" if d != DOCS else "the app documents: give --with-docs to copy them"
            if cause is not None:
                count = sum(len(fs) for _, _, fs in os.walk(Path(top) / d))
                if count == 0 and never(d) is None:
                    cause = "no file in it"
                out.append({"path": rel + "/", "files": count, "cause": cause})
        dirs[:] = sorted(d for d in dirs if (rel_top + d) in keep_dirs and never(d) is None)
        for f in sorted(files):
            rel = rel_top + f
            if rel not in keep:
                cause = never(f) or ("the lifecycle record: give --with-docs to copy it" if rel == RECORD else "not a code file")
                out.append({"path": rel, "cause": cause})
    return out


def outside(value: str, app_dir: Path) -> Path | None:
    """The absolute path when value is a relative path that goes out of the app dir, else None."""
    if not value or "://" in value or value.startswith("-"):
        return None
    p = Path(value.replace("\\", "/"))
    if p.is_absolute() or p.drive:
        return None
    norm = posixpath.normpath(p.as_posix())   # os.path on Windows writes \ and the test below would never match
    if norm != ".." and not norm.startswith("../"):
        return None
    return (app_dir / norm).resolve()


def fix_config(node, app_dir: Path, where: str, changed: dict):
    """The app config with each relative path that goes out of the app dir made absolute."""
    if isinstance(node, dict):
        return {k: fix_config(v, app_dir, f"{where}.{k}" if where else k, changed) for k, v in node.items()}
    if isinstance(node, list):
        return [fix_config(v, app_dir, f"{where}[{i}]", changed) for i, v in enumerate(node)]
    if isinstance(node, str):
        absolute = outside(node, app_dir)
        if absolute is not None:
            changed[where] = {"from": node, "to": absolute.as_posix()}
            return absolute.as_posix()
    return node


def make_copy(app_dir: Path, out: Path, port: int, with_docs: bool) -> dict:
    keep = wanted(app_dir, with_docs)
    if APP_CONFIG not in keep:
        fail(f"{app_dir}: no {APP_CONFIG}, thus the copy cannot get the spare port")
    try:
        config = json.loads((app_dir / APP_CONFIG).read_text(encoding="utf-8"))
    except ValueError as error:
        fail(f"{app_dir / APP_CONFIG}: not JSON: {error}")
    if not isinstance(config, dict):
        fail(f"{app_dir / APP_CONFIG}: not a JSON object")
    changed: dict = {}
    config = fix_config(config, app_dir, "", changed)
    config["port"] = port

    out.mkdir(parents=True)
    for rel in sorted(keep):
        if rel == APP_CONFIG:
            continue
        target = out / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(app_dir / rel, target)
    with open(out / APP_CONFIG, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(config, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    return {"port": port, "madeAbsolute": changed, "copied": len(keep), "leftOut": left_out(app_dir, keep)}


def main() -> None:
    ap = argparse.ArgumentParser(description="Make the throwaway copy of one imp-app app dir.")
    ap.add_argument("--app-dir", required=True, help="the app dir, e.g. artifacts/InvCov")
    ap.add_argument("--out", required=True, help="the copy, e.g. checkpoints/imp-app/{yymmdd}.{N}/InvCov-copy-{K}; it must not be there")
    ap.add_argument("--port", required=True, type=int, help="the spare port that the copy listens on")
    ap.add_argument("--with-docs", action="store_true", help="also copy .imp-app.json and docs/, for a scan")
    ap.add_argument("--workspace", help=WORKSPACE_HELP)
    args = ap.parse_args()

    app_dir = resolve(args.app_dir, args.workspace)
    out = resolve(args.out, args.workspace)
    if not app_dir.is_dir():
        fail(f"--app-dir {args.app_dir}: {app_dir} is not a directory")
    if out.exists():
        fail(f"--out {args.out}: {out} is there; make each copy fresh, in a new directory")
    if out.is_relative_to(app_dir) or app_dir.is_relative_to(out):
        fail(f"--out {args.out}: the copy and the app dir must not contain each other")
    if not 0 < args.port < 65536:
        fail(f"--port {args.port}: not a port")
    body = make_copy(app_dir, out, args.port, args.with_docs)
    print(json.dumps({"appDir": app_dir.as_posix(), "copy": out.as_posix(), **body}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    main()
