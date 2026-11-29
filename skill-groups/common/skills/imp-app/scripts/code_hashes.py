"""Record and compare the code hashes of one imp-app app dir.

The code hashes are the SHA-256 of each code file of an app dir, kept in its lifecycle record,
`.imp-app.json`, with the time they were recorded and, when every code file is committed, the
commit at HEAD. They are what the code was when the app documents last caught up with it: `doc`
records them when it has written the documents, and the first `update` of an app that has none
records them before it changes anything.

--record   writes `codeHashes`, `codeHashesAt` and `codeHashesCommit` into the lifecycle record,
           and changes no other key of it. `codeHashesCommit` is null, and `commitNote` says why,
           when the app dir is not in a git work tree, or when a code file is untracked or has a
           change that is not committed: HEAD is then not the state the hashes were taken of, and
           a diff from it would add or lose changes without a word.
--compare  prints the code files changed, added and removed since the hashes were recorded, and
           whether the documents lag the code. With --diff it also writes `code-diff-{K}.txt` into
           --out: the git diff of those files since the recorded commit, `{K}` one more than the
           largest one there. A file git does not track is listed apart, because git cannot diff it;
           when git tracks none of them, no diff is written, and `diffNote` says why.

The code files are `server.js`, `app.js`, `app.config.json`, `start.cmd`, `README.txt` and every
file under `public/`, `scripts/` and `tests/`, except the `__pycache__/` a run of Python leaves
there. The documents, the lifecycle record and the app's own data are not code.

A relative --app-dir or --out is resolved against the workspace root, found as the session resolver
finds it.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from resolve_session import WORKSPACE_HELP, workspace_root  # noqa: E402  the root the session resolver prints its paths relative to

RECORD = ".imp-app.json"
ROOT_FILES = ("server.js", "app.js", "app.config.json", "start.cmd", "README.txt")
CODE_DIRS = ("public", "scripts", "tests")
SKIP_DIRS = {"__pycache__"}
DIFF_RE = re.compile(r"^code-diff-(\d+)\.txt$")


def fail(message: str) -> None:
    print(message, file=sys.stderr)
    sys.exit(2)


def resolve(path: str, workspace: str | None) -> Path:
    p = Path(path).expanduser()
    return p.resolve() if p.is_absolute() else (workspace_root(workspace) / p).resolve()


def code_files(app_dir: Path) -> list[str]:
    """The code files of the app dir, as paths relative to it with forward slashes, sorted."""
    files = [name for name in ROOT_FILES if (app_dir / name).is_file()]
    for d in CODE_DIRS:
        base = app_dir / d
        if not base.is_dir():
            continue
        for p in base.rglob("*"):
            rel = p.relative_to(app_dir)
            if p.is_file() and not SKIP_DIRS.intersection(rel.parts):
                files.append(rel.as_posix())
    return sorted(files)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def git(app_dir: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(app_dir), *args], capture_output=True, text=True, encoding="utf-8")


def git_head(app_dir: Path) -> str | None:
    """The commit at HEAD when the app dir is in a git work tree, else None."""
    try:
        r = git(app_dir, "rev-parse", "HEAD")
    except OSError:
        return None
    return r.stdout.strip() if r.returncode == 0 else None


def commit_of(app_dir: Path, files: list[str]) -> tuple[str | None, str | None]:
    """HEAD and no note when every code file is committed, else None and why."""
    head = git_head(app_dir)
    if head is None:
        return None, "the app dir is not in a git work tree"
    if not files:
        return head, None  # no code file, so nothing a diff could miss; and git status with no path reads the whole tree
    r = git(app_dir, "status", "--porcelain", "--untracked-files=all", "--ignored=matching", "--", *files)
    if r.returncode != 0:
        return None, f"git status failed: {r.stderr.strip()}"
    if r.stdout.strip():
        return None, "a code file is not committed: the next doc reads each one whole"
    return head, None


def read_record(app_dir: Path) -> tuple[Path, dict]:
    path = app_dir / RECORD
    if not path.is_file():
        fail(f"{path}: no lifecycle record; Step 0 writes it before this tool runs")
    with open(path, encoding="utf-8") as fh:
        doc = json.load(fh)
    if not isinstance(doc, dict):
        fail(f"{path}: the lifecycle record is not a JSON object")
    return path, doc


def record(app_dir: Path) -> dict:
    path, doc = read_record(app_dir)
    files = code_files(app_dir)
    hashes = {f: sha256(app_dir / f) for f in files}
    commit, note = commit_of(app_dir, files)
    doc["codeHashes"] = hashes
    doc["codeHashesAt"] = datetime.now().astimezone().strftime("%Y-%m-%dT%H:%M:%S%z")
    doc["codeHashesCommit"] = commit
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(doc, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    body = {"files": len(hashes), "recordedAt": doc["codeHashesAt"], "commit": commit}
    if note:
        body["commitNote"] = note
    return body


def write_diff(app_dir: Path, out: Path, commit: str | None, paths: list[str]) -> dict:
    """The git diff of paths since commit, written as code-diff-{K}.txt into out."""
    if not paths:
        return {"diffFile": None, "diffNote": "no code file changed"}
    if not commit:
        return {"diffFile": None, "diffNote": "no commit was recorded with the hashes: a code file was not committed then, or the app dir was not in git: read each one whole"}
    if git_head(app_dir) is None:
        return {"diffFile": None, "diffNote": "the app dir is not in a git work tree now"}
    tracked = set(git(app_dir, "ls-files", "--", *paths).stdout.splitlines())
    if not tracked & set(paths):
        # an app dir that git ignores is in a work tree but has no file git can diff: an empty file would read as "no change"
        return {"diffFile": None, "diffNote": "git tracks none of these code files, so there is no diff: read each one whole",
                "untracked": list(paths)}
    r = git(app_dir, "diff", commit, "--", *paths)
    if r.returncode != 0:
        return {"diffFile": None, "diffNote": f"git diff {commit} failed: {r.stderr.strip()}"}
    out.mkdir(parents=True, exist_ok=True)
    k = 1 + max((int(m.group(1)) for p in out.iterdir() if (m := DIFF_RE.match(p.name))), default=0)
    diff_file = out / f"code-diff-{k}.txt"
    with open(diff_file, "x", encoding="utf-8", newline="\n") as fh:
        fh.write(r.stdout)
    return {"diffFile": diff_file.as_posix(), "untracked": [p for p in paths if p not in tracked]}


def compare(app_dir: Path, out: Path | None, diff: bool) -> dict:
    _, doc = read_record(app_dir)
    recorded = doc.get("codeHashes")
    if not isinstance(recorded, dict):
        return {"recorded": False, "changed": [], "added": [], "removed": [], "documentsLag": None}
    now = {f: sha256(app_dir / f) for f in code_files(app_dir)}
    changed = [f for f in now if f in recorded and now[f] != recorded[f]]
    added = [f for f in now if f not in recorded]
    removed = sorted(f for f in recorded if f not in now)
    result = {
        "recorded": True,
        "recordedAt": doc.get("codeHashesAt"),
        "commit": doc.get("codeHashesCommit"),
        "changed": changed,
        "added": added,
        "removed": removed,
        "unchanged": len(now) - len(changed) - len(added),
        "documentsLag": bool(changed or added or removed),
    }
    if diff:
        result.update(write_diff(app_dir, out, doc.get("codeHashesCommit"), changed + added + removed))
    return result


def main() -> None:
    ap = argparse.ArgumentParser(description="Record and compare the code hashes of one imp-app app dir.")
    ap.add_argument("--app-dir", required=True, help="the app dir, e.g. artifacts/InvCov")
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--record", action="store_true", help="write the code hashes into the lifecycle record")
    mode.add_argument("--compare", action="store_true",
                      help="print the code files changed, added and removed since the hashes were recorded")
    ap.add_argument("--diff", action="store_true",
                    help="with --compare: write code-diff-{K}.txt, the git diff since the recorded commit, into --out")
    ap.add_argument("--out", help="the directory --diff writes into: the Checkpoint Dir of the run")
    ap.add_argument("--workspace", help=WORKSPACE_HELP)
    args = ap.parse_args()
    if args.diff and not args.compare:
        ap.error("--diff goes with --compare")
    if args.diff and not args.out:
        ap.error("--diff needs --out")

    app_dir = resolve(args.app_dir, args.workspace)
    if not app_dir.is_dir():
        fail(f"--app-dir {args.app_dir}: {app_dir} is not a directory")
    out = resolve(args.out, args.workspace) if args.out else None
    body = record(app_dir) if args.record else compare(app_dir, out, args.diff)
    print(json.dumps({"appDir": app_dir.as_posix(), "mode": "record" if args.record else "compare", **body},
                     indent=2, ensure_ascii=False))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    main()
