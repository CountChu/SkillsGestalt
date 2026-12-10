#!/usr/bin/env python3
"""Test render_findings.py in a new temporary git repository.

Each case writes a findings.yaml into a repository that has one Markdown file in two commits, and runs
render_findings.py on it. It compares the exit status, the output files and a part of findings.html with the case,
and removes the repository after it.

  python3 test_render_findings.py

Every case prints one line, [PASS] or [FAIL], each failure followed by what the script gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
PY = sys.executable
OLD = "# Doc\n\n- **old term** — `a.yaml` in the **Working Dir**.\n"
NEW = "# Doc\n\nA new first line.\n- **a.yaml** — `a.yaml` in the **Working Dir**.\n"


def git(repo: Path, *args):
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)


def make_repo() -> Path:
    repo = Path(tempfile.mkdtemp(prefix="render-findings-"))
    git(repo, "init", "-q")
    git(repo, "config", "user.email", "test@example.com")
    git(repo, "config", "user.name", "test")
    (repo / "config.yaml").write_text("skillGroups:\n  common: skill-groups/common\n", encoding="utf-8", newline="\n")
    (repo / "doc.md").write_text(OLD, encoding="utf-8", newline="\n")
    git(repo, "add", "doc.md")
    git(repo, "commit", "-q", "-m", "old")
    (repo / "doc.md").write_text(NEW, encoding="utf-8", newline="\n")
    git(repo, "commit", "-q", "-am", "new")
    return repo


def finding(excerpts):
    return {"title": "T", "lang": "en", "findings": [
        {"n": "1", "kind": "false positive", "title": "A **bold** title", "state": "open",
         "plain": "It reads `a.yaml`.", "excerpts": excerpts, "where": "w", "fix": "f"}]}


def run(repo: Path, data, root=None) -> tuple:
    fy = repo / "out" / "findings.yaml"
    fy.parent.mkdir(exist_ok=True)
    for name in ("findings.html", "highlights.yaml"):
        (fy.parent / name).unlink(missing_ok=True)
    fy.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8", newline="\n")
    # Relative paths, from a subdirectory of the workspace: the script finds the root above it.
    cmd = [PY, str(HERE / "render_findings.py"), "--findings", "out/findings.yaml", "--out-dir", "out"]
    out = subprocess.run(cmd + (["--root", str(root)] if root else []), capture_output=True, text=True,
                         encoding="utf-8", cwd=fy.parent)
    return out.returncode, out.stdout + out.stderr, fy.parent


CASES = [
    ("a file as it is now, formatted, with the highlighted line",
     [{"label": "now", "lang": "md", "file": "doc.md", "lines": [3, 4], "highlight": [4]}],
     0, ["<strong>a.yaml</strong>", "<code>a.yaml</code>", "class='row hl'><div class='ln'>4</div>",
         "<span class='lbl-t'>now</span><span class='lang'>Markdown</span></div><div class='box md-box'><div class='row"],
     [{"line": 4, "text": NEW.split("\n")[3]}]),
    ("a file at a git revision",
     [{"label": "before", "lang": "md", "file": "doc.md", "rev": "HEAD^", "lines": [3, 3], "highlight": [3]}],
     0, ["<strong>old term</strong>"], [{"line": 3, "rev": "HEAD^"}]),
    ("a text, with a highlighted line counted from 1",
     [{"label": "scan", "lang": "yaml", "text": "- line: 3\n  stopped: true   # ← wrong\n", "highlight": [2]}],
     0, ["<span class='key'>stopped</span>", "<span class='ann'>"], [{"line": 2, "file": None}]),
    ("a wikilink, and a color for each kind",
     [{"label": "see [[Task 7|the task]] and [[Task 8]]", "lang": "text", "text": "x"}],
     0, ["<a>the task</a>", "<a>Task 8</a>", "<span class='tag k0'>false positive</span>"], []),
    ("a range past the end of the file stops the script",
     [{"label": "x", "lang": "md", "file": "doc.md", "lines": [3, 9], "highlight": [3]}],
     2, ["has 4 lines"], None),
    ("a highlighted line outside the range stops the script",
     [{"label": "x", "lang": "md", "file": "doc.md", "lines": [3, 4], "highlight": [2]}],
     2, ["highlight 2 is not in the lines"], None),
    ("a file that is not there stops the script",
     [{"label": "x", "lang": "md", "file": "nope.md", "lines": [1, 1]}],
     2, ["is not a file of the workspace"], None),
    ("a revision that is not there stops the script",
     [{"label": "x", "lang": "md", "file": "doc.md", "rev": "no-such-rev", "lines": [1, 1]}],
     2, ["git show no-such-rev:doc.md failed"], None),
    ("a --root with no config.yaml stops the script (no root)",
     [{"label": "x", "lang": "text", "text": "x"}],
     2, ["holds no config.yaml with skillGroups"], None),
    ("an unknown language stops the script",
     [{"label": "x", "lang": "rust", "text": "fn main() {}"}],
     2, ["lang must be one of"], None),
]


def main() -> int:
    repo = make_repo()
    failed = 0
    try:
        for name, excerpts, code, needles, hl in CASES:
            got, printed, out = run(repo, finding(excerpts), repo / "out" if "no root" in name else None)
            problems = []
            if got != code:
                problems.append(f"exit {got}, expected {code}")
            page = (out / "findings.html").read_text(encoding="utf-8") if (out / "findings.html").exists() else ""
            text = page if code == 0 else printed
            problems += [f"no {n!r}" for n in needles if n not in text]
            if code == 2 and page:
                problems.append("wrote findings.html after an error")
            if hl is not None:
                items = yaml.safe_load((out / "highlights.yaml").read_text(encoding="utf-8")) or []
                for want, item in zip(hl, items):
                    problems += [f"highlights.yaml {k}={item.get(k)!r}, expected {v!r}" for k, v in want.items()
                                 if item.get(k) != v]
                if len(items) != len(hl):
                    problems.append(f"highlights.yaml has {len(items)} item(s), expected {len(hl)}")
            if problems:
                failed += 1
                print(f"[FAIL] {name}")
                for p in problems:
                    print(f"       {p}")
                print("       " + printed.strip().replace("\n", "\n       "))
            else:
                print(f"[PASS] {name}")
    finally:
        shutil.rmtree(repo, ignore_errors=True)
    print(f"{len(CASES) - failed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
