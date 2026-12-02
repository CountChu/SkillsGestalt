#!/usr/bin/env python3
"""Make a Forge, or bring an older workspace up to one: do the fixed steps of forge-setup.md, then check them.

A Forge is an agency that uses the common skill group of SkillsGestalt. references/forge-setup.md gives the steps
to make one; this script does those that need no decision, from the files in templates/forge/ and
templates/config-forge-tmp.yaml:

  step 1  the root folder, and git init on the work branch; with --remote, the remote origin, and a work branch
          that git push refuses (branch.<work>.pushRemote no_push)
  step 2  config.shared.yaml, config.local.yaml, and the lines of .gitignore and .gitattributes; with --remote, the publish: section
          and the keyword file publish-keywords.local.txt, for the chores install-forge, publish-forge and pull-forge
  step 3  .venv, and the packages of requirements.txt
  step 4  .claude/settings.json - AGENTS.shared.md is for a person or an AI to write
  step 5  gen_config.py, which writes config.yaml, AGENTS.md and CLAUDE.md, once AGENTS.shared.md is there
  step 6  tasks/Task 1.md and dashboard/task-summary.md, when the Forge has no tasks/
  step 7  dashboard/chore-summary.md; with --remote, also chores/install-forge.md, publish-forge.md and pull-forge.md
          from templates/forge/chores/, and their rows
  step 8  .obsidian/ (the root is an Obsidian vault), .vscode/settings.json and <Forge>.code-workspace

It never writes over a file that is there: it tells each file it skips, so that it is safe on an older
workspace and safe to run again. Each .gitignore or .gitattributes line it does not find is added at the end. Then it runs the
check of each step, and tells what is left to do by hand: AGENTS.shared.md (step 4) and the commit (step 9).

  setup_forge.py ROOT [--work-branch B] [--llm-wiki-dir D] [--date YYYY-MM-DD] [--remote URL [--remote-branch R]] [--check]

  --work-branch  the work branch of this clone (default: the workBranch of SkillsGestalt's config.local.yaml)
  --llm-wiki-dir the llmWikiDir of config.local.yaml, the vault of the knowledge skills (default: ROOT)
  --date         the day of the setup in Task 1 and the summaries (default: today)
  --remote       the URL of the remote that gets the snapshots of the Forge; without it, the Forge does not publish
  --remote-branch the branch of the remote that gets the snapshots (default: main)
  --check        write nothing: tell what is missing, and run the checks

Exit status: 0 each check passes; 1 a check fails, or a step is left to do; 2 a wrong option or a template
that is missing. Standard library only, so that it runs before .venv is there.
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import subprocess
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
COMMON = SCRIPTS.parent
GESTALT = COMMON.parent.parent
TEMPLATES = COMMON / "templates"
FORGE_TMP = TEMPLATES / "forge"
CONFIG_TMP = TEMPLATES / "config-forge-tmp.yaml"
KEYWORDS = "publish-keywords.local.txt"
# The chores that a Forge with a remote gets from templates/forge/chores/: its own, private chores, which read publish:.
PUBLISH_CHORES = ("install-forge", "publish-forge", "pull-forge")
WINDOWS = os.name == "nt"

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def venv_python(root: Path) -> Path:
    return root / ".venv" / ("Scripts/python.exe" if WINDOWS else "bin/python")


def gestalt_work_branch() -> str | None:
    local = GESTALT / "config.local.yaml"
    if local.is_file():
        match = re.search(r"^workBranch:\s*['\"]?([^'\"\s#]+)", local.read_text(encoding="utf-8"), re.M)
        if match:
            return match.group(1)
    return None


class Setup:
    def __init__(self, root: Path, branch: str, llm_wiki_dir: str, date: str, check: bool,
                 remote: str | None = None, remote_branch: str = "main"):
        self.root, self.branch, self.llm_wiki_dir, self.date, self.check = root, branch, llm_wiki_dir, date, check
        self.remote, self.remote_branch = remote, remote_branch
        self.created: list[str] = []
        self.skipped: list[str] = []
        self.missing: list[str] = []
        self.todo: list[str] = []
        self.results: list[tuple[bool, str, str]] = []

    # ------------------------------------------------------------ writing

    def write(self, rel: str, data: bytes) -> None:
        path = self.root / rel
        if path.exists():
            self.skipped.append(rel)
        elif self.check:
            self.missing.append(rel)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            self.created.append(rel)

    def write_text(self, rel: str, text: str) -> None:
        self.write(rel, text.encode("utf-8"))

    def template(self, name: str, **values: str) -> str:
        text = (FORGE_TMP / name).read_text(encoding="utf-8")
        for key, value in values.items():
            text = text.replace("{" + key + "}", value)
        return text

    def run(self, args: list, cwd: Path | None = None) -> subprocess.CompletedProcess:
        return subprocess.run([str(a) for a in args], cwd=cwd or self.root, capture_output=True, text=True,
                              encoding="utf-8", errors="replace")

    # ------------------------------------------------------------ steps

    def step1_git(self) -> None:
        if not self.check:
            self.root.mkdir(parents=True, exist_ok=True)
        if (self.root / ".git").exists():
            self.skipped.append(".git")
        elif self.check:
            self.missing.append(".git")
        else:
            result = self.run(["git", "init", "-q", "-b", self.branch])
            if result.returncode != 0:
                raise SystemExit(f"git init failed: {result.stderr.strip()}")
            self.created.append(".git")
        if self.remote:
            self.step1_remote()

    def step1_remote(self) -> None:
        if not (self.root / ".git").exists():
            return
        have = self.run(["git", "remote", "get-url", "origin"])
        if have.returncode == 0:
            self.skipped.append(f"the remote origin ({have.stdout.strip()})")
        elif self.check:
            self.missing.append("the remote origin")
        else:
            self.run(["git", "remote", "add", "origin", self.remote])
            self.created.append(f"the remote origin ({self.remote})")
        key = f"branch.{self.branch}.pushRemote"
        if self.run(["git", "config", "--get", key]).stdout.strip() == "no_push":
            self.skipped.append(f"{key} no_push")
        elif self.check:
            self.missing.append(f"{key} no_push")
        else:
            self.run(["git", "config", key, "no_push"])
            self.created.append(f"{key} no_push")

    def step2_config(self) -> None:
        if (self.root / "config.yaml").is_file() and not (self.root / "config.shared.yaml").exists():
            # An older workspace: its own config.yaml becomes config.shared.yaml by hand, so that no value of it is lost,
            # and gen_config.py, which writes config.yaml, must not run before that.
            self.todo.append("step 2: the workspace has its own config.yaml - move it to config.shared.yaml with git mv, "
                             "as the section \"Change an Older Workspace\" of forge-setup.md tells, then run this script again")
            self.add_gitignore_lines()
            self.add_template_lines(".gitattributes", "gitattributes-tmp")
            return
        # The comments of the template name {WORK_BRANCH} too: replace it only in the lines that are not comments.
        shared = "".join(line if line.lstrip().startswith("#") else line.replace("{WORK_BRANCH}", self.branch)
                         for line in CONFIG_TMP.read_text(encoding="utf-8").splitlines(keepends=True))
        if self.remote:
            shared += self.publish_section()
        self.write_text("config.shared.yaml", shared)
        if self.remote:
            if (self.root / "config.shared.yaml").is_file() and not re.search(
                    r"^publish:", (self.root / "config.shared.yaml").read_text(encoding="utf-8"), re.M):
                self.todo.append("step 2: config.shared.yaml has no publish: section - copy the one of "
                                 "config-forge-tmp.yaml, without the #, and give its values")
            self.write_text(KEYWORDS, "# The names that a snapshot of this Forge must not contain, one on each line; "
                                      "not in git\n")
        local = (f"gestaltRoot: {GESTALT.as_posix()}\n"
                 f"workBranch: {self.branch}\n"
                 f"llmWikiDir: {self.llm_wiki_dir}\n")
        self.write_text("config.local.yaml", local)
        self.add_gitignore_lines()
        self.add_template_lines(".gitattributes", "gitattributes-tmp")

    def publish_section(self) -> str:
        name = self.root.resolve().name
        return ("\n# Written by setup_forge.py --remote: the values of the chores install-forge, publish-forge and pull-forge\n"
                "publish:\n"
                f"  name: {name}\n"
                "  chore: publish-forge\n"
                "  branch: main\n"
                "  remote: origin\n"
                f"  remoteBranch: {self.remote_branch}\n"
                "  excluded: []\n"
                "  privatePaths: ['^checkpoints/', '^temp/', '^database/', '^handoff/', '^config\\.yaml$', 'config\\.local\\.yaml$', '^AGENTS\\.md$', '^CLAUDE\\.md$']\n"
                "  scans: [email, privateIP, home, token, keyword]\n"
                f"  keywords: {KEYWORDS}\n"
                "  singleBranch: false\n")

    def template_lines(self, tmp: str) -> list[str]:
        text = (FORGE_TMP / tmp).read_text(encoding="utf-8")
        return [line.strip() for line in text.splitlines() if line.strip() and not line.startswith("#")]

    def gitignore_lines(self) -> list[str]:
        return self.template_lines("gitignore-tmp")

    def add_gitignore_lines(self) -> None:
        self.add_template_lines(".gitignore", "gitignore-tmp")

    def add_template_lines(self, rel: str, tmp: str) -> None:
        """Write the file rel from the template tmp when it is not there, or add at its end each line of tmp it does
        not have, so that the lines of an older workspace stay."""
        path = self.root / rel
        have = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        have_set = {line.strip() for line in have}
        lacking = [line for line in self.template_lines(tmp) if line not in have_set]
        if not lacking:
            self.skipped.append(rel)
        elif self.check:
            self.missing.append(f"{rel}: " + ", ".join(lacking))
        elif not have:
            path.write_text((FORGE_TMP / tmp).read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
            self.created.append(rel)
        else:
            text = path.read_text(encoding="utf-8")
            text += ("" if text.endswith("\n") else "\n") + "\n# Added by setup_forge.py (forge-setup.md)\n" + "\n".join(lacking) + "\n"
            path.write_text(text, encoding="utf-8", newline="\n")
            self.created.append(f"{rel}: " + ", ".join(lacking))

    def step3_venv(self) -> None:
        python = venv_python(self.root)
        if python.exists():
            self.skipped.append(".venv")
        elif self.check:
            self.missing.append(".venv")
            return
        else:
            result = self.run([sys.executable, "-m", "venv", ".venv"])
            if result.returncode != 0:
                raise SystemExit(f"python -m venv failed: {result.stderr.strip()}")
            self.created.append(".venv")
        if self.check or self.run([python, "-c", "import yaml, pypdf"]).returncode == 0:
            return
        result = self.run([python, "-m", "pip", "install", "-q", "-r", COMMON / "requirements.txt"])
        if result.returncode != 0:
            raise SystemExit(f"pip install failed: {result.stderr.strip()[-2000:]}")
        self.created.append(".venv: the packages of requirements.txt")

    def step4_claude(self) -> None:
        self.write_text(".claude/settings.json", self.template("claude-settings.json"))
        if not (self.root / "AGENTS.shared.md").is_file():
            self.todo.append("step 4: write AGENTS.shared.md (forge-setup.md tells what it contains), then run this script again")

    def step5_gen_config(self) -> None:
        python = venv_python(self.root)
        if self.check or not (self.root / "AGENTS.shared.md").is_file() or not python.exists():
            return
        result = self.run([python, COMMON / "scripts" / "gen_config.py", "--root", "."])
        if result.returncode != 0:
            self.todo.append("step 5: gen_config.py stopped: " + (result.stdout + result.stderr).strip()[-1500:])

    def step6_tasks(self) -> None:
        if (self.root / "tasks").exists():
            self.skipped.append("tasks/ (so Task 1 and dashboard/task-summary.md are not written)")
            return
        self.write_text("tasks/Task 1.md", self.template("Task-1-tmp.md", DATE=self.date))
        self.write_text("dashboard/task-summary.md", self.template("task-summary-tmp.md", DATE=self.date))

    def step7_chores(self) -> None:
        # keep-english is a chore of SkillsGestalt, so its name is text; a chore of the Forge itself is a wikilink.
        rows = {"keep-english": ("keep-english", "keep-English 稽核", "tw-keep-english.md 換了版本，和上次稽核的版本不同")}
        if self.remote:
            forge = self.root.resolve().name
            for name in PUBLISH_CHORES:
                text = self.template(f"chores/{name}-tmp.md", FORGE=forge, DATE=self.date)
                self.write_text(f"chores/{name}.md", text)
                title = re.search(rf"^# {name} - (.+)$", text, re.M).group(1).strip()
                when = re.search(r"^\*\*When\*\*：(.+)$", text, re.M).group(1).strip()
                rows[name] = (f"[[{name}]]", title, when)
        # The rows have one Started date, the day of the setup, so they go in the sequence of their names.
        table = "\n".join(f"| {cell} | {self.date} | {title} | {when} | — | 🔁 |" for _, (cell, title, when) in sorted(rows.items()))
        self.write_text("dashboard/chore-summary.md", self.template("chore-summary-tmp.md", ROWS=table))

    def obsidian(self) -> None:
        source = FORGE_TMP / "obsidian"
        for path in sorted(p for p in source.rglob("*") if p.is_file()):
            self.write(".obsidian/" + path.relative_to(source).as_posix(), path.read_bytes())

    def vscode(self) -> None:
        settings = self.template("vscode-settings.json")
        if WINDOWS:
            settings = settings.replace("/.venv/bin/python", "/.venv/Scripts/python.exe")
        self.write_text(".vscode/settings.json", settings)
        gestalt_path = Path(os.path.relpath(GESTALT, self.root.resolve())).as_posix()
        workspace = self.template("code-workspace-tmp.json", GESTALT_PATH=gestalt_path)
        if WINDOWS:
            workspace = workspace.replace("/.venv/bin/python", "/.venv/Scripts/python.exe")
        self.write_text(f"{self.root.resolve().name}.code-workspace", workspace)

    # ------------------------------------------------------------ checks

    def result(self, ok: bool, step: str, text: str) -> None:
        self.results.append((ok, step, text))

    def checks(self) -> None:
        root, python = self.root, venv_python(self.root)
        git = self.run(["git", "rev-parse", "--git-dir"]) if root.is_dir() else None
        self.result(bool(git and git.returncode == 0), "step 1", "the root is a git repository")

        shared = root / "config.shared.yaml"
        shared_text = shared.read_text(encoding="utf-8") if shared.is_file() else ""
        shared_text = "".join(line for line in shared_text.splitlines(keepends=True) if not line.lstrip().startswith("#"))
        self.result(bool(shared_text) and "{WORK_BRANCH}" not in shared_text and re.search(
            r"^workBranches:\s*(#.*)?\n(\s+-\s*.+\n)*?\s+-\s*['\"]?" + re.escape(self.branch) + r"['\"]?\s*(#.*)?$",
            shared_text, re.M) is not None, "step 2", f"workBranches of config.shared.yaml lists {self.branch}")
        local = root / "config.local.yaml"
        local_text = local.read_text(encoding="utf-8") if local.is_file() else ""
        keys = [k for k in ("gestaltRoot", "workBranch", "llmWikiDir") if not re.search(rf"^{k}:\s*\S", local_text, re.M)]
        self.result(not keys, "step 2", "config.local.yaml gives gestaltRoot, workBranch and llmWikiDir"
                    + (f" (not {', '.join(keys)})" if keys else ""))
        ignore = root / ".gitignore"
        have = {line.strip() for line in ignore.read_text(encoding="utf-8").splitlines()} if ignore.is_file() else set()
        lacking = [line for line in self.gitignore_lines() if line not in have]
        self.result(not lacking, "step 2", ".gitignore has the lines of gitignore-tmp"
                    + (f" (not {', '.join(lacking)})" if lacking else ""))
        attrs = root / ".gitattributes"
        have = {line.strip() for line in attrs.read_text(encoding="utf-8").splitlines()} if attrs.is_file() else set()
        lacking = [line for line in self.template_lines("gitattributes-tmp") if line not in have]
        self.result(not lacking, "step 2", ".gitattributes has the lines of gitattributes-tmp"
                    + (f" (not {', '.join(lacking)})" if lacking else ""))

        venv_ok = python.exists() and self.run([python, "-c", "import yaml, pypdf"]).returncode == 0
        self.result(venv_ok, "step 3", ".venv imports yaml and pypdf")

        self.result((root / "AGENTS.shared.md").is_file(), "step 4", "AGENTS.shared.md is at the root")
        self.result((root / ".claude/settings.json").is_file(), "step 4", ".claude/settings.json is at the root")

        if venv_ok and (root / "AGENTS.shared.md").is_file():
            gen = self.run([python, COMMON / "scripts" / "gen_config.py", "--root", ".", "--check"])
            self.result(gen.returncode == 0, "step 5", "gen_config.py --check passes"
                        + ("" if gen.returncode == 0 else ": " + (gen.stdout + gen.stderr).strip()[-600:]))
        else:
            self.result(False, "step 5", "gen_config.py --check: not run, since .venv or AGENTS.shared.md is missing")

        if venv_ok and (root / "dashboard/task-summary.md").is_file():
            tasks = self.run([python, COMMON / "scripts" / "check_tasks.py", "--summary", "dashboard/task-summary.md",
                              "--tasks-dir", "tasks", "--vault", "."])
            self.result(tasks.returncode == 0, "step 6", "check_tasks.py passes"
                        + ("" if tasks.returncode == 0 else ": " + last_lines(tasks.stdout + tasks.stderr)))
        else:
            self.result(False, "step 6", "check_tasks.py: not run, since .venv or dashboard/task-summary.md is missing")
        if venv_ok and (root / "dashboard/chore-summary.md").is_file() and (root / "config.yaml").is_file():
            chores = self.run([python, COMMON / "scripts" / "check_chores.py", "--summary", "dashboard/chore-summary.md",
                               "--chores-dir", "chores", "--vault", "."])
            self.result(chores.returncode == 0, "step 7", "check_chores.py passes"
                        + ("" if chores.returncode == 0 else ": " + last_lines(chores.stdout + chores.stderr)))
        else:
            self.result(False, "step 7", "check_chores.py: not run, since .venv, config.yaml or dashboard/chore-summary.md is missing")

        if self.remote:
            url = self.run(["git", "remote", "get-url", "origin"]).stdout.strip() if git and git.returncode == 0 else ""
            self.result(url == self.remote, "step 1", f"the remote origin is {self.remote}" + ("" if url == self.remote else f" (it is {url or 'missing'})"))
            push = self.run(["git", "config", "--get", f"branch.{self.branch}.pushRemote"]).stdout.strip() if url else ""
            self.result(push == "no_push", "step 1", f"git push of {self.branch} fails: branch.{self.branch}.pushRemote is no_push")
            self.result(re.search(r"^publish:", shared_text, re.M) is not None, "step 2", "config.shared.yaml has a publish: section")
            self.result((root / KEYWORDS).is_file(), "step 2", f"{KEYWORDS} is at the root")

        source = FORGE_TMP / "obsidian"
        absent = [p.relative_to(source).as_posix() for p in source.rglob("*")
                  if p.is_file() and not (root / ".obsidian" / p.relative_to(source)).exists()]
        self.result(not absent, "step 8", ".obsidian/ has each file of the template"
                    + (f" (not {', '.join(absent[:3])}{'…' if len(absent) > 3 else ''})" if absent else ""))

    # ------------------------------------------------------------ all

    def go(self) -> int:
        self.step1_git()
        self.step2_config()
        self.step3_venv()
        self.step4_claude()
        self.obsidian()
        self.vscode()
        self.step6_tasks()
        self.step7_chores()
        self.step5_gen_config()
        self.checks()
        self.report()
        failed = [r for r in self.results if not r[0]]
        return 1 if failed or self.todo or (self.check and self.missing) else 0

    def report(self) -> None:
        print(f"Forge: {self.root.resolve()}  (work branch {self.branch}{', --check' if self.check else ''})")
        for title, items in (("created", self.created), ("missing", self.missing), ("skipped, already there", self.skipped)):
            if items:
                print(f"\n{title}:")
                for item in items:
                    print(f"  {item}")
        print("\nchecks:")
        for ok, step, text in self.results:
            print(f"  [{'PASS' if ok else 'FAIL'}] {step}: {text}")
        todo = list(self.todo)
        if not self.check:
            todo.append("step 8: open the root as a vault in Obsidian one time; before this, Obsidian does not open "
                        "an obsidian:// link to a file of the Forge")
            todo.append("step 9: commit .gitignore, .gitattributes, config.shared.yaml, AGENTS.shared.md, .claude/settings.json, "
                        ".obsidian/, tasks/" + (", chores/" if self.remote else "") + " and dashboard/ with "
                        "commit_own.py, and give each file with --file; then write in tasks/Task 1.md that the setup "
                        "is complete")
        if todo:
            print("\nleft to do:")
            for item in todo:
                print(f"  {item}")


def last_lines(text: str, n: int = 4) -> str:
    lines = [line for line in text.strip().splitlines() if line.strip()]
    return " | ".join(lines[-n:])


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("root", type=Path, help="the root of the Forge")
    ap.add_argument("--work-branch", help="the work branch of this clone (default: the workBranch of SkillsGestalt)")
    ap.add_argument("--llm-wiki-dir", help="the llmWikiDir of config.local.yaml (default: the root of the Forge)")
    ap.add_argument("--date", help="the day of the setup, YYYY-MM-DD (default: today)")
    ap.add_argument("--remote", help="the URL of the remote that gets the snapshots (default: none, the Forge does not publish)")
    ap.add_argument("--remote-branch", default="main", help="the branch of the remote that gets the snapshots (default: main)")
    ap.add_argument("--check", action="store_true", help="write nothing: tell what is missing, and run the checks")
    args = ap.parse_args()

    for path in [CONFIG_TMP, FORGE_TMP / "obsidian"] + [FORGE_TMP / n for n in (
            "gitignore-tmp", "gitattributes-tmp", "claude-settings.json", "Task-1-tmp.md", "task-summary-tmp.md", "chore-summary-tmp.md",
            "vscode-settings.json", "code-workspace-tmp.json")] + [FORGE_TMP / "chores" / f"{n}-tmp.md" for n in PUBLISH_CHORES]:
        if not path.exists():
            print(f"setup_forge.py: the template {path} is missing", file=sys.stderr)
            return 2
    branch = args.work_branch or gestalt_work_branch()
    if not branch or branch == "main" or not re.fullmatch(r"[\w./-]+", branch):
        print("setup_forge.py: give --work-branch, a branch name that is not main", file=sys.stderr)
        return 2
    date = args.date or dt.date.today().isoformat()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        print(f"setup_forge.py: --date {date} is not YYYY-MM-DD", file=sys.stderr)
        return 2
    root = args.root.expanduser()
    if args.check and not root.is_dir():
        print(f"setup_forge.py: {root} is not a folder", file=sys.stderr)
        return 2
    llm_wiki_dir = args.llm_wiki_dir or root.resolve().as_posix()
    return Setup(root, branch, llm_wiki_dir, date, args.check, args.remote, args.remote_branch).go()


if __name__ == "__main__":
    sys.exit(main())
