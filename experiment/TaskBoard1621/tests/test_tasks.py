"""Unit tests of the python kernel, scripts/tasks.py. Standard library only."""
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(APP_DIR, "scripts"))
import tasks  # noqa: E402

SAMPLE = """# Tasks

## 1. 正在進行的

| Task | Title | Status | Depends on |
| --- | --- | --- | --- |
| [[Task 9]] | 不該讀到這一列 | 🔄 | — |

## 3. 所有 Task

**表 3：所有 task**

| Task | Raised | Title | Status | Depends on |
| --- | --- | --- | --- | --- |
| [[Task 12]] | 2026-10-10 | 對齊兩份 template | ✅ | — |
| └─ [[Task 12.1]] | 2026-10-11 | 子 task | ⬜ | [[Task 12]] ✅ |
| [[Task 11]] | 2026-10-10 | 等待中的 task | ⏸ | — |

## 4. 圖例
"""


class ParseSummaryTest(unittest.TestCase):
    def test_reads_only_the_all_tasks_section(self):
        rows = tasks.parse_summary(SAMPLE)
        self.assertEqual([r["number"] for r in rows], ["12", "12.1", "11"])

    def test_each_row_has_number_title_and_status(self):
        rows = tasks.parse_summary(SAMPLE)
        self.assertEqual(rows[1], {"number": "12.1", "title": "子 task", "status": "⬜", "statusLabel": "尚未開始"})
        self.assertEqual(rows[2]["statusLabel"], "等待中")

    def test_unknown_status_is_named_unknown(self):
        self.assertEqual(tasks.status_of("?"), ("?", "未知"))

    def test_no_section_gives_no_rows(self):
        self.assertEqual(tasks.parse_summary("# Tasks\n"), [])


class CountByStatusTest(unittest.TestCase):
    def test_counts_each_status_once_in_order(self):
        rows = tasks.parse_summary(SAMPLE)
        self.assertEqual(tasks.count_by_status(rows), [
            {"status": "✅", "statusLabel": "完成", "count": 1},
            {"status": "⬜", "statusLabel": "尚未開始", "count": 1},
            {"status": "⏸", "statusLabel": "等待中", "count": 1},
        ])

    def test_counts_add_up_to_the_rows(self):
        rows = tasks.parse_summary(SAMPLE) * 2
        self.assertEqual(sum(c["count"] for c in tasks.count_by_status(rows)), len(rows))


class HandleTest(unittest.TestCase):
    def test_missing_file_is_an_error_not_a_crash(self):
        answer = tasks.handle({"op": "tasks"}, os.path.join(HERE, "no-such-file.md"))
        self.assertEqual(answer["error"], "no_summary")

    def test_unknown_op_is_refused(self):
        self.assertEqual(tasks.handle({"op": "x"}, "unused")["error"], "bad_op")

    def test_kernel_over_stdin(self):
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as fh:
            fh.write(SAMPLE)
            path = fh.name
        try:
            env = dict(os.environ, TASKBOARD_SUMMARY_FILE=path, PYTHONIOENCODING="utf-8")
            out = subprocess.run([sys.executable, os.path.join(APP_DIR, "scripts", "tasks.py")],
                                 input='{"op": "tasks"}', capture_output=True, text=True, env=env,
                                 encoding="utf-8", check=True).stdout
            answer = json.loads(out)
            self.assertTrue(answer["ok"])
            self.assertEqual(answer["count"], 3)
            self.assertEqual(len(answer["counts"]), 3)
        finally:
            os.unlink(path)


if __name__ == "__main__":
    unittest.main()
