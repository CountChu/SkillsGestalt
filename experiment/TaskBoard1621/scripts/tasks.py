"""The python kernel of TaskBoard1621: reads the task summary file and returns each task as one row.

It reads one JSON request on stdin and writes one JSON answer on stdout.
Standard library only. The server decides nothing about tasks: every rule of the summary is here.
"""
import json
import os
import re
import sys

# The section of the summary file that lists every task, and the statuses its legend gives.
ALL_TASKS_HEADING = re.compile(r"^##\s+\d+\.\s+所有 Task\s*$")
TASK_CELL = re.compile(r"\[\[Task (?P<num>\d+(?:\.\d+)*)\]\]")
STATUS_LABELS = {
    "⬜": "尚未開始",
    "🔄": "進行中",
    "⏸": "等待中",
    "✅": "完成",
    "⊘": "取消",
}


def split_row(line):
    """The cells of one Markdown table row, without the outer pipes."""
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|"):
        body = body[:-1]
    return [cell.strip() for cell in body.split("|")]


def status_of(cell):
    """The icon and its label of a status cell; an unknown icon keeps its text and the label 未知."""
    for icon, label in STATUS_LABELS.items():
        if icon in cell:
            return icon, label
    return cell, "未知"


def number_key(num):
    return tuple(int(part) for part in num.split("."))


def parse_summary(text):
    """Each task of the 所有 Task section: number, title and status, in the order of the file."""
    rows = []
    in_section = False
    header = None
    for line in text.splitlines():
        if line.startswith("## "):
            in_section = bool(ALL_TASKS_HEADING.match(line))
            header = None
            continue
        if not in_section or not line.strip().startswith("|"):
            continue
        cells = split_row(line)
        if header is None:
            header = cells
            continue
        if set("".join(cells)) <= set("-: "):
            continue  # the separator row
        record = dict(zip(header, cells))
        match = TASK_CELL.search(record.get("Task", ""))
        if not match:
            continue
        icon, label = status_of(record.get("Status", ""))
        rows.append({
            "number": match.group("num"),
            "title": record.get("Title", ""),
            "status": icon,
            "statusLabel": label,
        })
    return rows


def count_by_status(rows):
    """The number of rows of each status, in the order the statuses first appear."""
    counts = []
    index = {}
    for row in rows:
        key = row["status"]
        if key not in index:
            index[key] = len(counts)
            counts.append({"status": key, "statusLabel": row["statusLabel"], "count": 0})
        counts[index[key]]["count"] += 1
    return counts


def handle(request, summary_file):
    if request.get("op") != "tasks":
        return {"ok": False, "error": "bad_op", "message": "The operation is not known."}
    try:
        with open(summary_file, encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        return {"ok": False, "error": "no_summary", "message": "The task summary file cannot be read."}
    rows = parse_summary(text)
    if not rows:
        return {"ok": False, "error": "no_tasks", "message": "The task summary file has no table of all tasks."}
    return {"ok": True, "tasks": rows, "count": len(rows), "counts": count_by_status(rows)}


def main():
    try:
        request = json.loads(sys.stdin.read() or "{}")
    except ValueError:
        request = {}
    if not isinstance(request, dict):
        request = {}
    # The server gives the summary file it resolved from the app config; nothing from the browser.
    summary_file = os.environ.get("TASKBOARD_SUMMARY_FILE", "")
    answer = handle(request, summary_file) if summary_file else {
        "ok": False, "error": "no_summary", "message": "No task summary file is configured."}
    sys.stdout.write(json.dumps(answer, ensure_ascii=False))


if __name__ == "__main__":
    main()
