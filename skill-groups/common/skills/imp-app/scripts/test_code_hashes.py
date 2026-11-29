#!/usr/bin/env python3
"""Test the commit that code_hashes.py --record writes, and the note that --diff gives for none.

Each case builds an app dir in a new temporary directory, records the code hashes, and checks
`codeHashesCommit` in the lifecycle record and `commitNote` in the output:

- every code file committed: the commit at HEAD, and no note;
- a code file that git does not track: null, with a note;
- a code file with a change that is not committed: null, with a note;
- a code file that git ignores: null, with a note;
- an app dir that is not in a git work tree: null, with a note;
- --compare --diff after a record with no commit: no diff file, and a note that says to read each file whole.

Run it after a change to code_hashes.py:

  python3 test_code_hashes.py

It needs git on the PATH, and it writes only into the temporary directories it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "code_hashes.py"
# The git of a hook can give GIT_INDEX_FILE or GIT_DIR; the repositories of a test are its own.
ENV = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}


def run(*args: str, cwd: Path) -> dict:
    r = subprocess.run([sys.executable, str(SCRIPT), *args, "--workspace", str(cwd)],
                       capture_output=True, text=True, encoding="utf-8", env=ENV)
    if r.returncode != 0:
        raise AssertionError(f"code_hashes.py {' '.join(args)} exited {r.returncode}: {r.stderr}")
    return json.loads(r.stdout)


def git(cwd: Path, *args: str) -> str:
    r = subprocess.run(["git", "-C", str(cwd), "-c", "user.name=t", "-c", "user.email=t@t", *args],
                       capture_output=True, text=True, encoding="utf-8", check=True, env=ENV)
    return r.stdout.strip()


class RecordCommit(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        # the workspace root that code_hashes.py resolves the app dir against
        (self.root / "config.yaml").write_text("skillGroups:\n  common: x\n", encoding="utf-8")
        self.app = self.root / "app"
        (self.app / "public").mkdir(parents=True)
        (self.app / "server.js").write_text("// server\n", encoding="utf-8")
        (self.app / "public" / "index.html").write_text("<p>hi</p>\n", encoding="utf-8")
        (self.app / ".imp-app.json").write_text('{"phase": "doc"}\n', encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def commit_all(self) -> str:
        git(self.root, "init", "-q")
        git(self.root, "add", ".")
        git(self.root, "commit", "-qm", "base")
        return git(self.root, "rev-parse", "HEAD")

    def recorded(self) -> tuple[dict, dict]:
        out = run("--app-dir", "app", "--record", cwd=self.root)
        doc = json.loads((self.app / ".imp-app.json").read_text(encoding="utf-8"))
        return out, doc

    def test_clean_tree_records_head(self) -> None:
        head = self.commit_all()
        out, doc = self.recorded()
        self.assertEqual(doc["codeHashesCommit"], head)
        self.assertNotIn("commitNote", out)

    def test_untracked_code_file_records_null(self) -> None:
        self.commit_all()
        (self.app / "public" / "page.js").write_text("// new\n", encoding="utf-8")
        out, doc = self.recorded()
        self.assertIsNone(doc["codeHashesCommit"])
        self.assertIn("not committed", out["commitNote"])

    def test_uncommitted_change_records_null(self) -> None:
        self.commit_all()
        (self.app / "server.js").write_text("// changed\n", encoding="utf-8")
        out, doc = self.recorded()
        self.assertIsNone(doc["codeHashesCommit"])
        self.assertIn("not committed", out["commitNote"])

    def test_ignored_code_file_records_null(self) -> None:
        (self.root / ".gitignore").write_text("app/public/\n", encoding="utf-8")
        self.commit_all()
        out, doc = self.recorded()
        self.assertIsNone(doc["codeHashesCommit"])
        self.assertIn("not committed", out["commitNote"])

    def test_no_git_records_null(self) -> None:
        out, doc = self.recorded()
        self.assertIsNone(doc["codeHashesCommit"])
        self.assertIn("not in a git work tree", out["commitNote"])

    def test_change_to_the_record_alone_keeps_head(self) -> None:
        # the lifecycle record is not a code file: its own change does not clear the commit
        head = self.commit_all()
        (self.app / ".imp-app.json").write_text('{"phase": "update"}\n', encoding="utf-8")
        _, doc = self.recorded()
        self.assertEqual(doc["codeHashesCommit"], head)

    def test_diff_after_null_says_read_whole(self) -> None:
        self.commit_all()
        (self.app / "server.js").write_text("// changed\n", encoding="utf-8")
        self.recorded()
        (self.app / "server.js").write_text("// changed again\n", encoding="utf-8")
        out = run("--app-dir", "app", "--compare", "--diff", "--out", "work", cwd=self.root)
        self.assertIsNone(out["diffFile"])
        self.assertIn("read each one whole", out["diffNote"])
        self.assertFalse((self.root / "work").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
