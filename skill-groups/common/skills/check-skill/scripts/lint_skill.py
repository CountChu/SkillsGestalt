#!/usr/bin/env python3
"""Check the rules of a skill that a program can decide: the rule script of lint_skill.md.

Each rule this script applies, with its cause, exceptions and examples, is in lint_skill.md beside
it; a message names the rule by its number there. scan_skill.py collects the facts that the agent
of check-skill judges; this script reuses its functions, and gives a verdict only where the rule is
certain. It writes no file and needs no Run Number.

  python lint_skill.py SKILL ...      a name of a skill, or the path of its directory
  python lint_skill.py --all          each skill of each skill group of skillGroups, but external

  --root DIR    the workspace, default the nearest directory up with a config.yaml that has skillGroups

For each skill, each rule gives [PASS] or its findings, [FAIL] or [WARN], each with the file, the
line and how to correct it. The last line gives the verdict.
Exit 0 when no FAIL was found, 1 when one was, 2 when the script cannot run.
"""
import argparse
import ast
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import scan_skill as ss  # noqa: E402

SKIP = {'__pycache__', 'node_modules'}
SYSTEM_TEMP = re.compile(r'\bgettempdir\b|\bos\.tmpdir\(|[\'"`]/tmp\b|\b(?:mkdtemp|mkstemp|TemporaryDirectory|NamedTemporaryFile)\(')
WORKSPACE_TEMP = re.compile(r'\b(?:mkdtemp|mkstemp|TemporaryDirectory)\(.*\bdir\s*=')
CLEANUP = re.compile(r'^\s*finally\s*:|\batexit\.register\(|\bwith\s+(?:tempfile\.)?TemporaryDirectory\(')
ROOT_FROM_FILE = re.compile(r'\bfor\b.*\b(?:__file__|__dirname)\b.*\bparents?\b|(?:__file__|__dirname).*config\.ya?ml|config\.ya?ml.*(?:__file__|__dirname)')
LLM_IMPORT = re.compile(r'^\s*(?:from|import)\s+(anthropic|openai|google\.generativeai|google\.genai|langchain\w*|ollama|mistralai|cohere)\b'
                        r'|\brequire\(\s*[\'"](@anthropic-ai/sdk|openai)[\'"]\s*\)')
AGENT_TOOLS = ('AskUserQuestion', 'vscode_askQuestions', 'TodoWrite', 'TaskCreate', 'WebFetch', 'WebSearch', 'ToolSearch',
               'NotebookEdit', 'run_in_terminal', 'replace_string_in_file', 'mcp__')
AGENT_TOOL = re.compile(r'(?<![\w-])(?:' + '|'.join(re.escape(t) for t in AGENT_TOOLS) + r')\w*')
SCRATCHPAD = re.compile(r'\bscratchpad\b', re.I)
COMMIT = re.compile(r'`git commit\b(?! -a)')
NEVER = re.compile(r'\b(?:Never|never|Do not|do not)\b')
ASK = re.compile(r'^\s*-\s+Ask the user\b.*\bcommit', re.I)
ON_YES = re.compile(r'^\s*-\s+On a yes\b', re.I)
SAVE_WRITE = re.compile(r'^\s*-\s+(?:Save|Write)s?\b')
OBEY_RUN_DATA = re.compile(r'run-data-rules\.md|save_step\.md')
STEP_SAVER = re.compile(r'save_step\.py|\bstep saver\b', re.I)
TABLE_SEPARATOR = re.compile(r'^\s*\|?(?:\s*:?-+:?\s*\|)+\s*:?-*:?\s*$')
NOT_TEXT = re.compile(r'^\s*(?:-{3,}|\*{3,}|_{3,}|>[\s>]*)$')
RESTATED = re.compile(r'`result: stopped`|`stopped_at`|`result: completed`|`prompts`|`time\.(?:begin|end|taken)`|\bsystem clock\b|系統時鐘', re.I)


class Run:
    def __init__(self):
        self.fails = self.warns = 0

    def rule(self, number, skill, findings, kind='FAIL'):
        """One line for a rule without findings, or one line for each finding."""
        if not findings:
            print(f'[PASS] rule {number}: {skill}')
        for f in findings:
            print(f'[{kind}] rule {number}: {f}')
            if kind == 'FAIL':
                self.fails += 1
            else:
                self.warns += 1


def code_files(d):
    return sorted(p for p in d.rglob('*') if p.suffix in ('.py', '.js') and p.is_file() and not SKIP & set(p.parts))


def rel(p, root):
    try:
        return p.resolve().relative_to(root).as_posix()
    except ValueError:
        return str(p)


def isolated(lines, i):
    """Whether the temporary directory of line i is isolated: the same function removes it in a finally block."""
    start = next((k for k in range(i, -1, -1) if re.match(r'\s*(?:async\s+)?def\s', lines[k])), None)
    if start is None:
        return False
    indent = len(lines[start]) - len(lines[start].lstrip())
    end = next((k for k in range(start + 1, len(lines))
                if lines[k].strip() and len(lines[k]) - len(lines[k].lstrip()) <= indent), len(lines))
    block = lines[start:end]
    return any(re.match(r'\s*finally\s*:', ln) for ln in block) and any('rmtree' in ln for ln in block)


def step_spans(lines):
    """(number, start, end) of each ## Step section of SKILL.md, by its 0-based lines."""
    starts = [(i, int(m.group(1))) for i, ln in enumerate(lines) if (m := ss.STEP_HEAD.match(ln))]
    out = []
    for k, (i, n) in enumerate(starts):
        end = starts[k + 1][0] if k + 1 < len(starts) else next(
            (j for j in range(i + 1, len(lines)) if ss.TOP_HEAD.match(lines[j])), len(lines))
        out.append((n, i, end))
    return out


def readme_tree(skill_dir):
    """The text that the Files Each Step Uses tree of README.md gives for each step number."""
    path = skill_dir / 'README.md'
    if not path.is_file():
        return None
    lines = path.read_text(encoding='utf-8').split('\n')
    in_fence = ss.fenced(lines)
    span = ss.section(lines, in_fence, 'Files Each Step Uses', 2)
    if span is None:
        return None
    out, cur = {}, None
    for i in range(span[0] + 1, span[1]):
        if not in_fence[i]:
            continue
        m = ss.TREE_STEP.match(lines[i])
        if m:
            cur = int(re.match(r'Step\s+(\d+)', m.group(1)).group(1))
            out[cur] = ''
        elif cur is not None:
            out[cur] += lines[i] + '\n'
    return out


def text_writes(source):
    """The lines of each call that writes a text file with no newline= argument: write_text(), and open() with a mode
    of w, a or x and no b. A call such as self.write_text() is a method of the script itself, not of Path."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return []
    out = []
    for n in ast.walk(tree):
        if not isinstance(n, ast.Call):
            continue
        fn = n.func
        if isinstance(fn, ast.Attribute) and isinstance(fn.value, ast.Name) and fn.value.id == 'self':
            continue
        name = fn.attr if isinstance(fn, ast.Attribute) else fn.id if isinstance(fn, ast.Name) else ''
        kw = {k.arg for k in n.keywords}
        if 'newline' in kw or None in kw:
            continue
        if name == 'open':
            mode = n.args[1] if len(n.args) > 1 else next((k.value for k in n.keywords if k.arg == 'mode'), None)
            if not (isinstance(mode, ast.Constant) and isinstance(mode.value, str)
                    and set(mode.value) & set('wax') and 'b' not in mode.value):
                continue
        elif name != 'write_text':
            continue
        out.append(n.lineno)
    return sorted(out)


def frontmatter_problem(lines):
    """(line, problem) of a frontmatter that is not a YAML mapping, by 1-based line, or None. A SKILL.md with no
    frontmatter gives None: check-skill judges a frontmatter that is missing."""
    if not lines or lines[0].strip() != '---':
        return None
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == '---'), None)
    if end is None:
        return 1, 'the frontmatter has no --- at its end: add a line --- after its last key'
    try:
        doc = yaml.safe_load('\n'.join(lines[1:end]))
    except yaml.YAMLError as e:
        mark = getattr(e, 'context_mark', None) or getattr(e, 'problem_mark', None)
        line = min(mark.line + 2, end + 1) if mark else 1
        said = ': '.join(x for x in (getattr(e, 'context', None), getattr(e, 'problem', None)) if x) or str(e).split('\n')[0]
        return line, (f'the frontmatter is not YAML ({said}): put a value that has ": " or " #" between quotation marks, '
                      'and close each quotation mark')
    if not isinstance(doc, dict):
        return 2, 'the frontmatter is not a YAML mapping: write it as keys, for example name: and description:'
    return None


def repeated_lines(lines):
    """The 1-based numbers of each line that is the same as the line above it. Blank lines, lines in a code block,
    the separator row of a table, a rule (---, ***, ___) and a quotation line with no text are not examined."""
    in_fence = ss.fenced(lines)
    out = []
    for i in range(1, len(lines)):
        a, b = lines[i - 1].rstrip(), lines[i].rstrip()
        if a != b or not b.strip() or in_fence[i] or in_fence[i - 1] or TABLE_SEPARATOR.match(b) or NOT_TEXT.match(b):
            continue
        out.append(i + 1)
    return out


def lint(run, skill_md, root):
    d = skill_md.parent
    name = d.name
    lines = skill_md.read_text(encoding='utf-8').split('\n')
    region = ss.regions(lines)
    in_fence = ss.fenced(lines)
    secs = ss.sections(lines)
    where = rel(skill_md, root)
    body = [i for i in range(len(lines)) if region[i] == 'body' and not in_fence[i]]

    # rule 2: at most one Working Dir
    wd = ss.working_dir(lines, secs, region, in_fence)['configuration_lines']
    run.rule(2, name, [f'{where}:{c["line"]} - CONFIGURATION declares {len(wd)} Working Dirs: keep one, '
                       'and name the other directory a different term' for c in wd[1:]])

    files = code_files(d)
    texts = {p: p.read_text(encoding='utf-8', errors='replace').split('\n') for p in files}

    def code_lines(p):
        com = ss.commented(texts[p], p.suffix)
        return [(i, ln) for i, ln in enumerate(texts[p]) if not com[i]]

    # rule 3: no system temporary directory
    found = []
    for p in files:
        if p.name.startswith('test_'):
            continue
        for i, ln in code_lines(p):
            if SYSTEM_TEMP.search(ln) and not WORKSPACE_TEMP.search(ln) and not isolated(texts[p], i):
                found.append(f'{rel(p, root)}:{i + 1} - a directory in the system temporary directory: '
                             'write into the Working Dir of the run, or into temp/<script>-<name>/ of the workspace')
    run.rule(3, name, found)

    # rule 4: the workspace root is not found from the file of the script
    found = [f'{rel(p, root)}:{i + 1} - the script finds the workspace root from its own file: '
             'go up from the current directory to the config.yaml that has skillGroups'
             for p in files if not p.name.startswith('test_') for i, ln in code_lines(p) if ROOT_FROM_FILE.search(ln)]
    run.rule(4, name, found)

    # rule 5: a temporary directory in the workspace is removed
    found = []
    for p in files:
        if p.name.startswith('test_'):
            continue
        hits = [i for i, ln in code_lines(p) if WORKSPACE_TEMP.search(ln)]
        if hits and not any(CLEANUP.search(ln) for ln in texts[p]):
            found.append(f'{rel(p, root)}:{hits[0] + 1} - the script makes a temporary directory and does not remove it: '
                         'remove it in a finally block, or with atexit.register')
    run.rule(5, name, found)

    # rule 6: no literal report path in SKILL.md
    found = [f'{where}:{i + 1} - a literal report path {m.group(0)}: write {{reportDir}}, which "Step 0" resolves'
             for i in body for m in ss.REPORT_PATH.finditer(lines[i])]
    run.rule(6, name, found)

    # rule 7: no scratchpad in SKILL.md
    found = [f'{where}:{i + 1} - the scratchpad of an agent: write into the Working Dir of the run'
             for i in body if SCRATCHPAD.search(lines[i])]
    run.rule(7, name, found)

    # rule 8: the README.md and its twin
    found = []
    if not (d / 'README.md').is_file():
        found.append(f'{rel(d, root)} - the skill has no README.md: write one from README-tmp.md')
    if (d / 'SKILL-tw.md').is_file() and not (d / 'README-tw.md').is_file():
        found.append(f'{rel(d, root)} - SKILL-tw.md has no README-tw.md beside it: write the twin of README.md through the chinese skill')
    found += [f'{where}:{i + 1} - SKILL.md links to README.md: remove the link, because a run must not read README.md'
              for i in body if ss.README_LINK.search(lines[i])]
    run.rule(8, name, found)

    # rule 9: no forward reference
    found = []
    spans = step_spans(lines)
    own_steps = {n for n, _, _ in spans}
    for n, s, e in spans:
        for i in range(s + 1, e):
            if in_fence[i]:
                continue
            for r in ss.STEP_REF.finditer(lines[i]):
                nums = [int(x) for x in r.groups() if x]
                if any(x > n for x in nums) and not ss.other_document_reason(lines[i], r, n, own_steps):
                    found.append(f'{where}:{i + 1} - Step {n} names "{r.group(0)}", a later step: '
                                 'when it uses an output of that step, move the work; when it only tells the flow, keep it; '
                                 'a step of a different skill or document goes between quotation marks, as "Step 5"')
    run.rule(9, name, found, kind='WARN')

    # rule 10: no LLM in the programs of the skill
    found = [f'{rel(p, root)}:{i + 1} - the script imports {m.group(1) or m.group(2)}: '
             'a program of a skill does not call an LLM; give that work to a step of the agent'
             for p in files for i, ln in code_lines(p) if (m := LLM_IMPORT.search(ln))]
    run.rule(10, name, found)

    # rule 11: no tool name of one agent in SKILL.md
    found = [f'{where}:{i + 1} - {m.group(0)} is a tool of one agent: write the action, for example "ask the user"'
             for i in body for m in AGENT_TOOL.finditer(lines[i])]
    run.rule(11, name, found)

    # rule 12: a step that commits asks the user first
    found = []
    for n, s, e in step_spans(lines):
        commits = [i for i in range(s + 1, e) if COMMIT.search(lines[i]) and not NEVER.search(lines[i])]
        if not commits:
            continue
        first = commits[0]
        ask = [i for i in range(s + 1, first) if ASK.search(lines[i])]
        yes = [i for i in range(s + 1, first) if ON_YES.search(lines[i])]
        if not ask or not yes:
            found.append(f'{where}:{first + 1} - Step {n} commits with no gate before it: add "- Ask the user whether to commit, ..." '
                         'and "- On a yes:" above the commit, and "- On a no, commit nothing."')
    run.rule(12, name, found)

    # rule 13: each file that a step saves or writes is in the README tree of that step
    tree = readme_tree(d)
    found = []
    if tree is not None:
        for n, s, e in step_spans(lines):
            for i in range(s + 1, e):
                if in_fence[i] or not SAVE_WRITE.match(lines[i]):
                    continue
                files_named = [t for t in ss.BACKTICKED.findall(lines[i]) if ss.FILE_LITERAL.match(t)]
                if not files_named:
                    continue
                f = files_named[0]
                # {K} and K are one name: a tree writes reverse-K-x.txt for a step that writes reverse-{K}-x.txt.
                if n in tree and ss.unbrace(Path(f).name) not in ss.unbrace(tree[n]):
                    found.append(f'{where}:{i + 1} - Step {n} writes {f}, and the Files Each Step Uses of README.md does not give it '
                                 'for that step: add it to the tree, or correct the step')
    run.rule(13, name, found, kind='WARN')

    # rule 14: MUST FOLLOW does not restate save_step.md after the line of the step saver
    must = next(((i, next((j for j in range(i + 1, len(lines)) if ss.TOP_HEAD.match(lines[j])), len(lines)))
                 for i, ln in enumerate(lines) if re.match(r'^#\s+MUST FOLLOW\s*$', ln)), None)
    found = []
    if must:
        s, e = must
        if any(OBEY_RUN_DATA.search(lines[i]) for i in range(s, e)):
            found = [f'{where}:{i + 1} - MUST FOLLOW restates save_step.md ({m.group(0)}): remove it, because the line of the step saver gives it'
                     for i in range(s + 1, e) if not in_fence[i] and (m := RESTATED.search(lines[i]))]
    run.rule(14, name, found)

    # rule 15: each skill writes a run record, so a line of its Workflow runs the step saver; a SKILL.md with no
    # Workflow is not examined, because check-skill judges a section that is missing
    flow = next(((i, next((j for j in range(i + 1, len(lines)) if ss.TOP_HEAD.match(lines[j])), len(lines)))
                 for i, ln in enumerate(lines) if re.match(r'^#\s+Workflow\s*$', ln)), None)
    runs = flow and any(STEP_SAVER.search(lines[i]) for i in range(flow[0], flow[1]) if not in_fence[i])
    found = [] if runs or not flow else [
        f'{where} - no step of the Workflow runs the step saver, save_step.py: '
        'get the Run Number with it in "Step 0", and update the run record with it in each step']
    run.rule(15, name, found)

    # rule 16: a script writes a text file with LF on each computer
    found = [f'{rel(p, root)}:{i} - the script writes a text file with no newline=: '
             "give newline='\\n', or Windows writes CRLF"
             for p in files if p.suffix == '.py' and not p.name.startswith('test_')
             for i in text_writes('\n'.join(texts[p]))]
    run.rule(16, name, found, kind='WARN')

    # rule 17: the frontmatter of SKILL.md is a YAML mapping
    problem = frontmatter_problem(lines)
    run.rule(17, name, [f'{where}:{problem[0]} - {problem[1]}'] if problem else [])

    # rule 18: no two adjacent lines of SKILL.md or README.md are the same
    found = []
    for p in (skill_md, d / 'README.md'):
        if p.is_file():
            found += [f'{rel(p, root)}:{n - 1} and {n} - the two adjacent lines are the same: remove one of them, or correct one'
                      for n in repeated_lines(p.read_text(encoding='utf-8').split('\n'))]
    run.rule(18, name, found, kind='WARN')


def main(argv=None):
    ap = argparse.ArgumentParser(description='Check the rules of a skill that a program can decide (lint_skill.md).')
    ap.add_argument('skills', nargs='*')
    ap.add_argument('--all', action='store_true')
    ap.add_argument('--root')
    a = ap.parse_args(argv)
    if not a.skills and not a.all:
        print('lint_skill.py: give the name of a skill, or --all', file=sys.stderr)
        return 2
    try:
        root = ss.workspace_root(a.root, option='--root')
        groups = ss.load_config(root / 'config.yaml').get('skillGroups') or {}
    except SystemExit as e:
        print(f'lint_skill.py: {e}', file=sys.stderr)
        return 2

    targets = []
    if a.all:
        for key, g in groups.items():
            if not g or key == 'external':
                continue
            base = Path(str(g)).expanduser()
            base = base if base.is_absolute() else root / base
            targets += [(p.parent.name, p) for p in sorted(base.glob('skills/*/SKILL.md'))]
    for s in a.skills:
        p = Path(s).expanduser()
        if (p / 'SKILL.md').is_file():
            targets.append((p.resolve().name, (p / 'SKILL.md').resolve()))
        else:
            targets.append((s, ss.find_skill(groups, s, root)[1]))

    run = Run()
    for name, path in targets:
        if path is None:
            run.rule(1, name, [f'{name} - no skill group of skillGroups has this skill: give the name of a skill, or the path of its directory'])
            continue
        run.rule(1, name, [])
        lint(run, path, root)
    verdict = 'FAIL' if run.fails else 'WARN' if run.warns else 'PASS'
    print(f'verdict: {verdict} - {len(targets)} skill(s), {run.fails} failure(s), {run.warns} warning(s)')
    return 1 if run.fails else 0


if __name__ == '__main__':
    sys.exit(main())
