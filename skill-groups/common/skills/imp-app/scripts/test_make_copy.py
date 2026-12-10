#!/usr/bin/env python3
"""Test the throwaway copy that make_copy.py makes.

Each case builds an app dir in a new temporary directory, makes the copy, and checks the files of
the copy and the JSON that the script prints:

- the code files are copied, and the app config gets the spare port;
- a file whose name has `.local.`, a `.structurizr/` and a `__pycache__/` are not copied, and
  `leftOut` gives each of them with its cause;
- a file that is not a code file, for example local data or `.gitignore`, is not copied;
- with no --with-docs, `docs/` and `.imp-app.json` are not copied; with it, they are, but not
  the `.structurizr/` in `docs/`;
- a relative path of the app config that goes out of the app dir becomes absolute, and one that
  stays in the app dir, or a value that is not a path, does not change;
- an --out that is there already, or an app dir with no app config, stops with exit 2 and copies nothing.

Run it after a change to make_copy.py or to the code files of code_hashes.py:

  python3 test_make_copy.py

It writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "make_copy.py"


def run(*args: str, cwd: Path) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(SCRIPT), *args, "--workspace", str(cwd)],
                          capture_output=True, text=True, encoding="utf-8")


class MakeCopy(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        # the workspace root that make_copy.py resolves the app dir and the copy against
        (self.root / "config.yaml").write_text("skillGroups:\n  common: x\n", encoding="utf-8")
        self.app = self.root / "app"
        for d in ("public", "scripts/__pycache__", "tests", "docs/c4/.structurizr", "data"):
            (self.app / d).mkdir(parents=True)
        files = {
            "server.js": "// server\n",
            "app.js": "// app\n",
            "start.cmd": "node server.js\n",
            "README.txt": "start\n",
            "public/index.html": "<p>hi</p>\n",
            "scripts/kernel.py": "print(1)\n",
            "scripts/__pycache__/kernel.cpython-312.pyc": "x",
            "tests/test_kernel.py": "# test\n",
            "registry.local.json": "{}\n",
            "public/cache.local.json": "{}\n",
            "data/rows.csv": "a\n",
            ".gitignore": "*.local.*\n",
            ".imp-app.json": '{"phase": "doc"}\n',
            "docs/History.md": "# app History\n",
            "docs/c4/workspace.dsl": "workspace {}\n",
            "docs/c4/.structurizr/1.json": "{}\n",
        }
        for rel, text in files.items():
            (self.app / rel).write_text(text, encoding="utf-8")
        self.config = {"title": "T", "port": 8000, "registry": "registry.local.json",
                       "dataDir": "../shared/data", "winDir": "..\\other", "url": "http://x/../y",
                       "nested": {"dirs": ["../a", "public"]}, "pythonCandidates": ["python3"]}
        (self.app / "app.config.json").write_text(json.dumps(self.config), encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def copy(self, *extra: str) -> tuple[dict, Path]:
        r = run("--app-dir", "app", "--out", "work/app-copy-1", "--port", "9123", *extra, cwd=self.root)
        self.assertEqual(r.returncode, 0, r.stderr)
        return json.loads(r.stdout), self.root / "work" / "app-copy-1"

    def files(self, base: Path) -> set[str]:
        return {p.relative_to(base).as_posix() for p in base.rglob("*") if p.is_file()}

    def test_copies_only_the_code_files(self) -> None:
        out, copy = self.copy()
        self.assertEqual(self.files(copy), {
            "server.js", "app.js", "app.config.json", "start.cmd", "README.txt",
            "public/index.html", "scripts/kernel.py", "tests/test_kernel.py"})
        self.assertEqual(out["copied"], 8)

    def test_left_out_gives_each_cause(self) -> None:
        out, _ = self.copy()
        causes = {e["path"]: e["cause"] for e in out["leftOut"]}
        self.assertIn("local data", causes["registry.local.json"])
        self.assertIn("local data", causes["public/cache.local.json"])
        self.assertIn("Python", causes["scripts/__pycache__/"])
        self.assertIn("--with-docs", causes["docs/"])
        self.assertIn("--with-docs", causes[".imp-app.json"])
        self.assertEqual(causes["data/"], "not a code file")
        self.assertEqual(causes[".gitignore"], "not a code file")

    def test_with_docs_copies_docs_but_not_structurizr(self) -> None:
        out, copy = self.copy("--with-docs")
        got = self.files(copy)
        self.assertIn(".imp-app.json", got)
        self.assertIn("docs/History.md", got)
        self.assertIn("docs/c4/workspace.dsl", got)
        self.assertNotIn("docs/c4/.structurizr/1.json", got)
        self.assertNotIn("registry.local.json", got)
        causes = {e["path"]: e["cause"] for e in out["leftOut"]}
        self.assertIn("Structurizr", causes["docs/c4/.structurizr/"])

    def test_config_gets_port_and_absolute_paths(self) -> None:
        out, copy = self.copy()
        config = json.loads((copy / "app.config.json").read_text(encoding="utf-8"))
        self.assertEqual(config["port"], 9123)
        self.assertEqual(config["dataDir"], (self.root / "shared" / "data").resolve().as_posix())
        self.assertEqual(config["winDir"], (self.root / "other").resolve().as_posix())
        self.assertEqual(config["nested"]["dirs"][0], (self.root / "a").resolve().as_posix())
        for key in ("title", "registry", "url", "pythonCandidates"):
            self.assertEqual(config[key], self.config[key])
        self.assertEqual(config["nested"]["dirs"][1], "public")
        self.assertEqual(set(out["madeAbsolute"]), {"dataDir", "winDir", "nested.dirs[0]"})
        self.assertEqual(list(config), list(self.config))  # the keys keep their order

    def test_config_is_written_with_lf(self) -> None:
        _, copy = self.copy()
        self.assertNotIn(b"\r\n", (copy / "app.config.json").read_bytes())

    def test_existing_out_stops(self) -> None:
        (self.root / "work" / "app-copy-1").mkdir(parents=True)
        r = run("--app-dir", "app", "--out", "work/app-copy-1", "--port", "9123", cwd=self.root)
        self.assertEqual(r.returncode, 2)
        self.assertEqual(self.files(self.root / "work"), set())

    def test_no_app_config_stops(self) -> None:
        (self.app / "app.config.json").unlink()
        r = run("--app-dir", "app", "--out", "work/app-copy-1", "--port", "9123", cwd=self.root)
        self.assertEqual(r.returncode, 2)
        self.assertFalse((self.root / "work").exists())

    def test_out_in_app_dir_stops(self) -> None:
        r = run("--app-dir", "app", "--out", "app/copy", "--port", "9123", cwd=self.root)
        self.assertEqual(r.returncode, 2)
        self.assertFalse((self.app / "copy").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
