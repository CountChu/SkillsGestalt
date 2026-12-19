#!/usr/bin/env python3
"""Test render_findings.py and review_server.js in a new temporary git repository.

Each case writes a findings.yaml into a repository that has one Markdown file in two commits, and runs
render_findings.py on it. It compares the exit status, the output files and a part of findings.html with the case,
and removes the repository after it.
The cases of the options also start review_server.js on a free port, when Node.js is there, save answers through it,
and read them with render_findings.py --answers.

  python3 test_render_findings.py

Every case prints one line, [PASS] or [FAIL], each failure followed by what the script gave.
It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import json
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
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
         "<span class='lbl-t'>now</span><span class='lang'>Markdown</span></div><div class='srcl'><a class='src' "
         "href='../doc.md' data-file='doc.md' data-l='3' data-e='4'>doc.md:3-4</a></div><div class='box md-box'><div class='row"],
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


EXPLAIN = "#### What it asks\nWhich **option**.\n\n| Option | Cost |\n|---|---|\n| A | `none` |\n\n- a point\n"


def question(n="3", options=None, explain=EXPLAIN):
    q = {"n": n, "kind": "question", "title": f"Question {n}", "state": "open", "plain": "Pick one.",
            "excerpts": [{"label": "now", "lang": "md", "file": "doc.md", "lines": [3, 3]}],
            "options": options if options is not None else [{"label": "Keep", "description": "keep it"}, {"label": "Drop"}]}
    if explain is not None:
        q["explain"] = explain
    return q


OPTION_CASES = [
    ("a finding with options shows them, the recommended option first and picked",
     [question()], 0,
     ["class='card ask' data-id='3' data-choices='A B' id='q0'", "value='0' checked", "A. Keep (recommended)",
      "<small>keep it</small>", "<th>Recommended</th><th>Picked</th>", "id='allrec'", "id='ef-data'",
      "<button id='savebtn' type='button'>Save the current choices</button>", "id='savebtn2'", "Not saved yet"]),
    ("a finding with options needs no where and no fix",
     [question(), {"n": "4", "kind": "k", "title": "t", "state": "s", "plain": "p"}], 0, ["<td></td><td></td>"]),
    ("explain is folded under a button, with its heading, table, list and inline Markdown",
     [question()], 0,
     ["<button type='button' class='pb'>Explain in plain words</button></div><div class='explain' hidden>",
      "<div class='ph'>What it asks</div>", "Which <strong>option</strong>.",
      "<table class='pt'><thead><tr><th>Option</th><th>Cost</th></tr></thead><tbody><tr><td>A</td><td><code>none</code></td>",
      "<span class='mk'>•</span>a point"]),
    ("a finding with options and no explain stops the script", [question(explain=None)], 2, ["needs explain"]),
    ("an empty explain stops the script", [question(explain="  ")], 2, ["must be a text that is not empty"]),
    ("one option stops the script", [question(options=[{"label": "Only"}])], 2, ["two or more options"]),
    ("an option with no label stops the script", [question(options=[{"label": "A"}, {"description": "d"}])], 2,
     ["option B has no label"]),
    ("an n that is used again stops the script", [question("3"), question("3")], 2, ["is used again"]),
    ("an n with a space stops the script when the finding has options", [question("3 a")], 2, ["letters, digits"]),
]


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def http(method: str, url: str, body=None) -> tuple:
    req = urllib.request.Request(url, method=method, data=None if body is None else json.dumps(body).encode())
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()


def answers(repo: Path) -> tuple:
    out = subprocess.run([PY, str(HERE / "render_findings.py"), "--findings", "out/findings.yaml", "--out-dir", "out",
                          "--answers"], capture_output=True, text=True, encoding="utf-8", cwd=repo)
    return out.returncode, out.stdout + out.stderr


def server_cases(repo: Path) -> list:
    """The problems of the server and of --answers, after a page with two questions is drawn in repo/out."""
    problems = []
    data = {"title": "T", "lang": "zh-Hant", "findings": [question("3"), question("5")]}
    code, printed, _ = run(repo, data)
    if code != 0:
        return [f"the page of two questions: exit {code}: {printed}"]
    (repo / "out" / "answers.json").unlink(missing_ok=True)
    code, printed = answers(repo)
    if code != 2 or "is not there" not in printed:
        problems.append(f"--answers with no answers.json: exit {code}, expected 2: {printed}")
    if shutil.which("node") is None:
        print("       (no Node.js: the cases of the server are skipped)")
        return problems
    port = free_port()
    srv = subprocess.Popen(["node", str(HERE / "review_server.js"), "--workspace", str(repo), "--root", ".",
                            "--port", str(port)], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    base = f"http://127.0.0.1:{port}"
    try:
        for _ in range(50):
            try:
                if http("GET", base + "/healthz")[0] == 200:
                    break
            except OSError:
                time.sleep(0.1)
        status, _ = http("GET", base + "/out/")
        if status != 200:
            problems.append(f"GET /out/: {status}, expected 200")
        status, body = http("PUT", base + "/out/answers", {"answers": {"3": {"c": "B", "comment": "ok"}}})
        if status != 200 or json.loads(body).get("answered") != 1:
            problems.append(f"PUT an answer: {status} {body}")
        for bad, want in (({"9": {"c": "A"}}, "no finding 9"), ({"3": {"c": "C"}}, "not an option")):
            status, body = http("PUT", base + "/out/answers", {"answers": bad})
            if status != 400 or want not in body:
                problems.append(f"PUT {bad}: {status} {body}, expected 400 with {want!r}")
        status, body = http("GET", base + "/src/doc.md?l=3&e=3")
        if status != 200 or "id=\"L3\" class=\"m\"" not in body:
            problems.append(f"GET /src/doc.md: {status}, or line 3 is not marked")
        status, _ = http("GET", base + "/src/.git/config")
        if status != 403:
            problems.append(f"GET /src/.git/config: {status}, expected 403")
        code, printed = answers(repo)
        if code != 1 or "- 3：B. Drop；補充：ok" not in printed or "[MISSING] 5" not in printed:
            problems.append(f"--answers with one answer of two: exit {code}, expected 1: {printed}")
        http("PUT", base + "/out/answers", {"answers": {"3": {"c": "B", "comment": "ok"}, "5": {"c": "A", "comment": ""}}})
        code, printed = answers(repo)
        if code != 0 or "- 5：A. Keep" not in printed:
            problems.append(f"--answers with each answer: exit {code}, expected 0: {printed}")
    finally:
        srv.terminate()
        srv.wait(timeout=5)
    return problems


def runs_cases(repo: Path) -> list:
    """--runs lists the runs newest first, with their questions and whether step_4.yaml is there."""
    base = repo / "checkpoints" / "explain-findings"
    q = {"title": "T", "findings": [{"n": "1", "options": [{"label": "a"}, {"label": "b"}]}, {"n": "2"}]}
    for name, data, step4 in (("261209.2", q, True), ("261210.1", q, False), ("261210.10", None, False)):
        d = base / name
        d.mkdir(parents=True)
        if data:
            (d / "findings.yaml").write_text(yaml.safe_dump(data), encoding="utf-8")
        if step4:
            (d / "step_4.yaml").write_text("n: 1\n", encoding="utf-8")
    (base / "notes").mkdir()
    out = subprocess.run([PY, str(HERE / "render_findings.py"), "--runs", "--root", str(repo)],
                         capture_output=True, text=True, encoding="utf-8")
    problems = [] if out.returncode == 0 else [f"exit {out.returncode}, expected 0: {out.stdout}{out.stderr}"]
    try:
        got = json.loads(out.stdout)
    except json.JSONDecodeError:
        return problems + [f"not JSON: {out.stdout!r}"]
    want = [("261210.10", None, False), ("261210.1", 1, False), ("261209.2", 1, True)]
    seen = [(g["run"], g["questions"], g["step_4"]) for g in got]
    if seen != want:
        problems.append(f"runs {seen}, expected {want}")
    if got and got[1]["checkpoint_dir"] != "checkpoints/explain-findings/261210.1":
        problems.append(f"checkpoint_dir {got[1]['checkpoint_dir']!r}")
    bare = subprocess.run([PY, str(HERE / "render_findings.py"), "--root", str(repo)],
                          capture_output=True, text=True, encoding="utf-8")
    if bare.returncode != 2:
        problems.append(f"no --findings and no --runs: exit {bare.returncode}, expected 2")
    return problems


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
        for name, findings, code, needles in OPTION_CASES:
            got, printed, out = run(repo, {"title": "T", "lang": "en", "findings": findings})
            page = (out / "findings.html").read_text(encoding="utf-8") if (out / "findings.html").exists() else ""
            text = page if code == 0 else printed
            problems = ([f"exit {got}, expected {code}"] if got != code else []) + [f"no {n!r}" for n in needles if n not in text]
            failed += bool(problems)
            print(f"[{'FAIL' if problems else 'PASS'}] {name}")
            for p in problems:
                print(f"       {p}")
        problems = runs_cases(repo)
        failed += bool(problems)
        print(f"[{'FAIL' if problems else 'PASS'}] --runs lists the runs newest first, with their questions and step_4.yaml")
        for p in problems:
            print(f"       {p}")
        problems = server_cases(repo)
        failed += bool(problems)
        print(f"[{'FAIL' if problems else 'PASS'}] review_server.js keeps the answers, and --answers prints them")
        for p in problems:
            print(f"       {p}")
    finally:
        shutil.rmtree(repo, ignore_errors=True)
    total = len(CASES) + len(OPTION_CASES) + 2
    print(f"{total - failed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
