"""Collect structural facts about a skill for the check-skill workflow.

SKILL.md gives the template, config, leftover and terminology facts; README.md gives the readme
facts - its headings against the README template's, its header quote as depends_on.py reads it,
its Step Purposes and Files Each Step Uses against the steps of SKILL.md - and the dataflow facts
of its Dataflow; every other text file in the skill directory - its scripts, its references, its
own config.yaml, its 繁體中文 twins - gives the hardcoded-path facts, since a path baked into a
script breaks exactly as one baked into SKILL.md does.

The terminology facts also hold each name of the glossary or of # CONFIGURATION that a different
skill of a skillGroups root defines too, with its definition there and whether the two have the same
words (cross_skill_terms); a name that SKILL-tmp.md defines in any section is left out, since
criterion 1.17 holds it, and so is a line of # CONFIGURATION that gives only a path or a link.
A term is used only in the body: the frontmatter and # Prompt Examples give no use and no variant,
thus a term that only they name is in unused_terms (criterion 4.5).

The command facts list each argument of a command, in SKILL.md or in a Markdown reference of the
skill, that is in single quotes with a double quote inside (quoted_arguments): Windows PowerShell 5.1
drops those double quotes before the program gets the argument (criterion 5.9).

Facts only - no verdicts. Every fact carries its line number, the region or file it was
found in, whether it sits inside an inline-code span, and the whole line it came from, so
the agent can judge and quote it without reopening the file.

The workspace config.yaml is the one that --config names, or else the one at the root of the
workspace the skill runs in: the nearest directory, from the current directory up, whose
config.yaml has skillGroups. It is never found from this file. A workspace can read a skill group
in place from a different workspace, and then the config.yaml above this file is that other
workspace's: its skillGroups, its templates and its checkpoints/ would stand in for the ones of the
workspace being checked. The Dashboard Updater finds the root with workspace_root from here.
"""

import argparse
import html
import importlib.util
import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml

STEP_HEAD = re.compile(r"^##\s+Step\s+(\d+)\s*-?\s*(.*)$")
PURPOSE = re.compile(r"^\s*-\s+\*\*Purpose\*\*")
TOP_HEAD = re.compile(r"^#\s+(.+)$")
STEP_REF = re.compile(r"\bSteps?\s+(\d+)\s*(?:-|to|and)\s*(\d+)|\bSteps?\s+(\d+)")
# A Step N right after a bold name or a code span, and a space, can be a step of that document: **compile SOP** Step N.
# The name before it, when it is one.
NAME_BEFORE_STEP = re.compile(r"(?:\*\*([^*]+)\*\*|`([^`]+)`)\s+$")
# A name, a Step N and an italic title: the name is a document with steps, as **SKILL-Compile.md** Step N *Classify...*.
DOCUMENT_STEP_TITLE = re.compile(r"(?:\*\*([^*]+)\*\*|`([^`]+)`)\s+Steps?\s+\d+\s+\*[^*\s][^*]*\*")
WIKI_PATH = re.compile(r"(?<![\w/\\{-])wiki[\\/][\w.*-]*")
REPORT_PATH = re.compile(r"(?<![\w/\\{-])report[\\/][\w.*-]+")
# A machine-specific absolute path: a drive letter - the lookbehind keeps a URL scheme out, since
# `http://host` would otherwise read as drive `p` - or a home or volume directory of macOS and Linux,
# also when a relative path climbs into one, as `../../Users/<name>/...` does, or when it starts at the
# home directory, as `~/Dropbox/...` does.
ABS_PATH = re.compile(
    r"(?<![\w:])[A-Za-z]:[\\/][\w.$%\\/-]+"
    r"|(?<![\w.:/~-])/(?:Users|home|private|Volumes)/[\w.$%/-]+"
    r"|(?<![\w./])(?:\.\./)+(?:Users|home)/[\w.$%/-]+"
    r"|(?<![\w.$%/\\~-])~[\\/][\w.$%-][\w.$%\\/-]*"
)
# A UNC share: two leading backslashes and single separators, or four and double ones where Python
# source escapes each backslash. Two and two is no share but an escaped path that starts at a
# separator, as `\\common\\templates` is in a docstring.
UNC_PATH = re.compile(r"(?<![\w.$\\-])(?:\\{2}[\w.$-]{2,}\\(?!\\)[\w.$-]+|\\{4}[\w.$-]{2,}\\{2}[\w.$-]+)")
GITHUB_PATH = re.compile(r"(?<![\w/])(?:\.github|skill-groups)[\\/][\w.\\/-]+")
CODE_SPAN = re.compile(r"``.+?``|`[^`]*`")  # double-backtick spans first, or a bare token inside one reads as outside
# A placeholder a template leaves to be filled: {UPPER_SNAKE}.
# The name PLACEHOLDER itself only talks about placeholders and is never one.
PLACEHOLDER = re.compile(r"\{(?!PLACEHOLDER\})[A-Z][A-Z0-9_]+\}")
# A placeholder in the retired form ___UPPER_SNAKE___, which Markdown shows in bold italics instead of as
# written: always a fact, shown or not, since common/scripts/placeholders.py converts it to {UPPER_SNAKE}.
OLD_PLACEHOLDER = re.compile(r"___[A-Z0-9_]+___")
# The Run Number of a run, {yymmdd}.{N}: it names the Working Dir, a Checkpoint Dir, that holds the facts file.
RUN_NUMBER = re.compile(r"\d{6}\.[1-9]\d*")
# A use of the Run Number of this run in a step: its placeholder, or the --run of a command. A save of the step
# with save_step.py also gives it, but the run record it updates is not drawn (README-tmp.md), so it is no use here;
# the bare words "Run Number" can name the run of a different skill, as the run of the c4 skill that a step starts.
RUN_NUMBER_USE = re.compile(r"\{yymmdd\}\.\{N\}|--run\b")
STEP_SAVE = re.compile(r"save_step|step saver", re.I)
# A command: a code span or a fenced line that runs a script or gives an option.
COMMAND = re.compile(r"\.py\b|(?<![\w-])--\w")
# An argument in single quotes with a double quote inside: Windows PowerShell 5.1 drops the double quotes.
QUOTED_ARGUMENT = re.compile(r"(?<![\w'])'[^'\n]*\"[^'\n]*'")
# A link into the repository: a literal skill-groups/... path, or one that starts at the root of a skill group,
# {skillGroups.common}/..., which config.yaml resolves.
MD_LINK = re.compile(r"\]\(((?:\.github|skill-groups|\{skillGroups[.\[])[^)]+)\)")
# The stub that gen-skill writes stops with an error that says the script is not written yet: a sys.exit or a
# raise whose message says so. The message can span lines, as adjacent string literals, so the text of the
# call is read up to its closing parenthesis, and the quotes and the spaces between two literals are removed.
STOP_CALL = re.compile(r"\b(?:sys\.exit|raise\s+\w+)\(")
JOINED_LITERALS = re.compile(r"[\"']\s*[rbuf]?[\"']")


def is_stub(text: str) -> bool:
    """True when a sys.exit or a raise of the script says that the script is not written yet."""
    for m in STOP_CALL.finditer(text):
        end = text.find(")", m.end())
        message = JOINED_LITERALS.sub("", text[m.end():end if end != -1 else None])
        if "not written yet" in re.sub(r"\s+", " ", message).lower():
            return True
    return False
NAMED_SCRIPT = re.compile(r"([\w-]+\.py)")


def is_skill_script(name: str) -> bool:
    """Whether a *.py name can be a script of a skill: a name that starts with __, as __init__.py, is a file of a
    Python package, such as one that a skill writes into an app, and never a script that a step runs."""
    return not name.startswith("__")


def unbrace(text: str) -> str:
    """The text with the braces of each placeholder removed, {K} as K: a step writes reverse-{K}-x.txt where a
    README tree or a list writes reverse-K-x.txt, and the two are one name."""
    return re.sub(r"\{(\w+)\}", r"\1", text)


ANY_HEAD = re.compile(r"^#{1,2}\s+(.+)$")
# Any heading line: a heading gives each word a capital, so a term in title case is the term there.
HEADING_LINE = re.compile(r"^#{1,6}\s")
# A span in quotation marks: a heading of another document is quoted, as "Updating a Workspace File" of **c4-modeling-rules.md**.
QUOTED = re.compile(r'"[^"\n]+"|\u201c[^\u201d]+\u201d|\u300c[^\u300d]+\u300d')
# A code span that opens a definition: the raw artefact the term stands for. An article or "this", and at most one
# adjective or possessive, may come before it, as in "the shared `depends_on.py`" or "this skill's `draft.py`".
OPENING_SPAN = re.compile(r"^\s*[-\u2014]+\s*(?:(?:the|a|an|this)\s+)?(?:[\w-]+(?:'s)?\s+)?`([^`]+)`")
BACKTICKED = re.compile(r"`([^`]+)`")
# The two kinds of Working Dir (run-data-rules.md), and the names a skill gives them.
WORKING_DIR_TERMS = ("Working Dir", "Temp Dir", "Checkpoint Dir")
WORKING_DIR_NAME = re.compile(r"\b(?:Temp|Checkpoint) Dir\b")
WORKING_DIR_PATH = re.compile(r"(?<![\w.-])(temp|checkpoints)[\\/]")
# A name of two or more capitalised words, such as Checkpoint Dir: the form a skill gives the things its
# steps pass between them. A determiner before it, and a Step that a number follows, are not part of it.
TITLE_NAME = re.compile(r"(?<![\w.#/{-])([A-Z][a-z]+(?: [A-Z][a-z]+)+)(?![\w-])")
NAME_DETERMINERS = {"In", "On", "At", "For", "From", "To", "With", "Without", "By", "Of", "After", "Before",
                    "If", "When", "Then", "And", "Or", "But", "Also", "Only",
                    "The", "A", "An", "Each", "Every", "This", "That", "These", "Those", "Its", "Their",
                    "Any", "No", "Both", "All", "Some", "One"}
# A number word that opens a sentence counts a thing and names none: "Two Chinese characters ..." names
# no Two Chinese. Inside a sentence it can be part of a name, so only a sentence's first word is dropped.
NUMBER_WORDS = {"Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten"}
# The plain start of a line or a list item: no bold, no colon before the name.
LINE_START = re.compile(r"^\s*(?:[-*+]|\d+\.)?\s*$")
SENTENCE_START = re.compile(r"(?:^\s*(?:[-*+]|\d+\.)?\s*(?:\*\*)?|[.!?:;]\s+(?:\*\*)?)$")
# A file name that opens a definition; a placeholder in it, such as {N}, is part of the name: step_{N}.yaml.
FILE_LITERAL = re.compile(r"^(?:[\w.-]|\{\w+\})+\.\w+$")
COMMENT_LEAD = re.compile(r"^\s*(#|//|/\*|\*|<!--|REM\b|::)")
NAME_CHARSET = re.compile(r"[a-z0-9-]+")

# README.md: its # and ## headings, the step items of its Step Purposes, the step lines of the tree in
# its Files Each Step Uses, and what in SKILL.md belongs in it instead.
README_HEAD = re.compile(r"^(#{1,2})\s+(.+?)\s*$")
SECTION_HEAD = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
STEP_ITEM = re.compile(r"^-\s+(Step\s+\d+\s+-\s+.+?)\s*$")
TREE_STEP = re.compile(r"^(Step\s+\d+\s+-\s+.+?)\s*$")
# A program a step itself runs: a `runs` line of its block, not one nested under a script it runs.
TREE_RUNS = re.compile(r"^\s+runs\s+(.+?)\s*$")
PURPOSE_INTRO = re.compile(r"opens with a \*\*Purpose\*\*")
README_LINK = re.compile(r"\]\(<?(?:\./)?README(?:-tw)?\.md")
SCRIPTED_RULE = re.compile(r"\*\*[^*]*\bscripts?\b[^*]*\*\*")
# One bold span, and the word script in it: a bold sentence of SKILL.md that answers the scripted-versus-not rule.
BOLD_SPAN = re.compile(r"\*\*(.+?)\*\*")
# The words by which a sentence says whether steps run a script: "is scripted", "no script", "runs a script",
# "run scripts"; "the script of Step 1" in a rule that tells a step what to do says none of this.
SCRIPT_WORD = re.compile(r"\bscripted\b|\bno\s+scripts?\b|\bruns?\s+(?:a\s+|no\s+)?scripts?\b", re.I)
README_SECTIONS = ("Dataflow", "Steps at a Glance")

DATAFLOW = "Dataflow"
DFD_KINDS =("external input", "record", "one-run data")
# The shapes of DFD.md as mermaid draws them: (shape, kind, opening, closing). The longer
# delimiters come first, so [[ is never read as [ nor ([ as (; and a flag's > must follow its id
# directly, so the > of an arrow such as --> is never read as one.
DFD_SHAPES = (
    ("double-edged box", "step", r"\[\[", r"\]\]"),
    ("cylinder", "record", r"\[\(", r"\)\]"),
    ("rounded box", "step", r"\(\[", r"\]\)"),
    ("hexagon", "role", r"\{\{", r"\}\}"),
    ("parallelogram", "external input", r"\[/", r"/\]"),
    ("flag", "one-run data", r">", r"\]"),
    ("rectangle", None, r"\[", r"\]"),
    ("round box", None, r"\(", r"\)"),
    ("diamond", None, r"\{", r"\}"),
)
MERMAID_NODE = re.compile(
    r"(?<![\w-])(?P<id>[A-Za-z_]\w*)(?:"
    + "|".join(
        f'{o}"(?P<q{i}>[^"]*)"{c}|{o}(?P<u{i}>[^"\\[\\](){{}}]*?){c}'
        for i, (_, _, o, c) in enumerate(DFD_SHAPES)
    )
    + ")"
)
MERMAID_ARROW = re.compile(r"\s*(?P<l><)?(?P<body>-{2,}|-\.+-|={2,})(?P<r>>)?\s*(?:\|[^|]*\|\s*)?")
MERMAID_SKIP = re.compile(r"^(?:flowchart|graph|subgraph|end|direction|classDef|class|style|click)\b")
LINK_STYLE = re.compile(r"^linkStyle\s+(?P<idx>default|[\d,\s]+?)\s+(?P<style>\S.*)$")
STEP_NUMBER = re.compile(r"^Step\s+(\d+)\b")
BLUE = "#2563eb"
# A mermaid label cannot hold a quotation mark, so a README writes it as an entity: the HTML form, such as
# &quot; and &amp;, or the mermaid form, such as #quot; and #34;. The label is decoded before it is recorded,
# so it is compared with a step heading as the heading is written.
# Only a whole entity is decoded, and only when it names one character: other text stays as it is written.
MERMAID_ENTITY = re.compile(r"[&#](#?\w+);")


def mermaid_text(label):
    """A mermaid label with its entities decoded."""
    def decode(m):
        name = m.group(1)
        entity = f"&#{name};" if name.isdigit() else f"&{name};"
        char = html.unescape(entity)
        return char if len(char) == 1 else m.group(0)
    return MERMAID_ENTITY.sub(decode, label)

PATH_FACTS = (
    ("literal_wiki_path", WIKI_PATH),
    ("literal_report_path", REPORT_PATH),
    ("absolute_path", ABS_PATH),
    ("unc_path", UNC_PATH),
    ("literal_github_path", GITHUB_PATH),
)
TEXT_SUFFIXES = {".py", ".md", ".yaml", ".yml", ".json", ".js", ".css", ".html", ".txt", ".ps1", ".cmd", ".robot"}
SKIP_DIRS = {"__pycache__", ".git", ".venv", "node_modules", "temp"}
MAX_SCAN_BYTES = 512 * 1024
DIR_KINDS = {"scripts": "script", "references": "reference", "templates": "template"}
# A skill's own config: at the root of the skill, or in its assets/ beside the templates it fills.
# The whole file name config.yaml: sync_config.yaml or my.config.yaml is a different file.
CONFIG_YAML = re.compile(r"(?<![\w.-])config\.yaml(?![\w-])")
OWN_CONFIGS = ("config.yaml", "config.yml", "assets/config.yaml", "assets/config.yml")


def workspace_config(d: Path):
    """The workspace configuration in d: its config.yaml when that has a skillGroups mapping, else None."""
    cfg = d / "config.yaml"
    if not cfg.is_file():
        return None
    try:
        doc = yaml.safe_load(cfg.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, yaml.YAMLError):
        return None
    return doc if isinstance(doc, dict) and isinstance(doc.get("skillGroups"), dict) else None


def workspace_root(explicit=None, option="--workspace") -> Path:
    """The root of the workspace the skill runs in: the directory `option` names, or else the nearest
    directory, from the current directory up, whose config.yaml has skillGroups - never found from this
    file, which can be in a different workspace."""
    if explicit:
        root = Path(explicit).expanduser().resolve()
        if workspace_config(root) is None:
            raise SystemExit(f"{option} {explicit}: {root} holds no config.yaml with skillGroups - "
                             "name the root of the workspace the skill runs in")
        return root
    here = Path.cwd().resolve()
    for d in [here, *here.parents]:
        if workspace_config(d) is not None:
            return d
    raise SystemExit(f"no config.yaml with skillGroups in {here} or in a directory above it - "
                     f"run from the workspace the skill runs in, or pass {option}")


def find_config(explicit=None) -> Path:
    """The config.yaml this run reads: --config if given, else the one at the workspace root."""
    if explicit:
        path = Path(explicit).resolve()
        path = path / "config.yaml" if path.is_dir() else path
        if not path.is_file():
            raise SystemExit(f"--config does not name a config.yaml: {path}")
        return path
    return workspace_root(option="--config <path to config.yaml>") / "config.yaml"


def workspace_path(value: str, root: Path) -> Path:
    """A path argument as the workspace sees it: either separator, and a relative path under the root.

    A step can write `skill-groups\\common\\templates\\SKILL-tmp.md` with Windows separators; on macOS and Linux a
    backslash is an ordinary character, so every backslash becomes a forward slash, which Windows
    reads as a separator too. A relative path is taken from the workspace root that config.yaml
    gives, never from the current directory.
    """
    path = Path(value.replace("\\", "/")).expanduser()
    return path if path.is_absolute() else root / path


def load_config(config: Path) -> dict:
    return yaml.safe_load(config.read_text(encoding="utf-8")) or {}


NAME_SECTIONS = ("TERMINOLOGY", "DEDICATED TERMINOLOGY", "CONFIGURATION")

# A name that is a file name, as DFD.md, or a file name with its directory, as c4/SKILL.md.
FILE_NAME_TERM = re.compile(r"(?:[\w{}.-]+/)*[\w{}-][\w{}.-]*\.[A-Za-z0-9]+")


def defined_names(lines) -> list:
    """Each name that a `- **X** —` line defines in the glossary or in # CONFIGURATION, with its section.
    A line of # CONFIGURATION that opens with a path or a link gives a value, not a definition, so it is left out,
    and so is a name of any section that is a file name, as **DFD.md** or **gate.py**: two skills that give one file
    give it one name, and a file name of each skill's own script names only that script."""
    out = []
    for section in NAME_SECTIONS:
        for term, e in glossary_entries(lines, section).items():
            if FILE_NAME_TERM.fullmatch(term) or (section == "CONFIGURATION" and e["text"].startswith(("`", "["))):
                continue
            out.append({"term": term, "section": section, "line": e["line"], "text": e["text"]})
    return out


def all_skills(groups: dict, workspace: Path) -> list:
    """(group, name, SKILL.md) of each skill under each skillGroups root, the first root first."""
    out, seen = [], set()
    for group, group_root in groups.items():
        if not group_root:
            continue
        base = Path(str(group_root)).expanduser()
        if not base.is_absolute():
            base = workspace / base
        for path in sorted((base / "skills").glob("*/SKILL.md")):
            name = path.parent.name
            if name not in seen:
                seen.add(name)
                out.append((group, name, path))
    return out


def cross_skill_terms(name: str, path: Path, others: list, skip: set, workspace: Path) -> list:
    """Each name that this skill defines and that a different skill defines too, case aside,
    with the definition of each other skill and whether its words are the same."""
    own = [e for e in defined_names(path.read_text(encoding="utf-8").split("\n")) if e["term"].lower() not in skip]
    index = defaultdict(list)
    for group, other, other_path in others:
        if other == name:
            continue
        for e in defined_names(other_path.read_text(encoding="utf-8").split("\n")):
            index[e["term"].lower()].append({**e, "skill": other, "group": group,
                                             "file": other_path.relative_to(workspace).as_posix()
                                             if other_path.is_relative_to(workspace) else other_path.as_posix()})
    out = []
    for e in own:
        matches = index.get(e["term"].lower())
        if matches:
            out.append({**e, "others": [{**m, "same_words": m["text"] == e["text"]} for m in matches]})
    return out


def find_skill(groups: dict, name: str, workspace: Path):
    """The skill's SKILL.md under the first skillGroups root that holds it.

    A root is absolute, or relative to the workspace root - and a leading ~ means
    the home directory, so it is expanded before use. A group declared with no
    value at all (`external:`) is skipped rather than resolved.
    """
    for group, group_root in groups.items():
        if not group_root:
            continue
        base = Path(str(group_root)).expanduser()
        if not base.is_absolute():
            base = workspace / base
        path = base / "skills" / name / "SKILL.md"
        if path.is_file():
            return group, path
    return None, None


def required_headings(template: Path) -> list:
    """The template's own top-level headings, in template order - the alignment reference."""
    out, fenced = [], False
    for ln in template.read_text(encoding="utf-8").splitlines():
        if ln.startswith("```"):
            fenced = not fenced
        elif not fenced and (m := TOP_HEAD.match(ln)):
            out.append(m.group(1).strip())
    return out


def heading_texts(path: Path) -> set:
    """The text of every heading of a file, at any level, outside fenced blocks."""
    lines = path.read_text(encoding="utf-8").split("\n")
    in_fence = fenced(lines)
    return {m.group(2) for i, ln in enumerate(lines) if not in_fence[i] and (m := SECTION_HEAD.match(ln))}


def own_template_headings(skill_dir: Path) -> set:
    """The headings of the templates a skill fills, its assets/*-tmp.md: a name they hold, as a
    section of the design template that gen-rsdc-app writes, names a section and not a thing."""
    names = set()
    for p in sorted((skill_dir / "assets").glob("*-tmp.md")):
        names |= heading_texts(p)
    return names


def regions(lines):
    """Map each 0-based line index to 'frontmatter', 'prompt_examples' or 'body'."""
    region = ["body"] * len(lines)
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                for j in range(0, i + 1):
                    region[j] = "frontmatter"
                break
    for i, ln in enumerate(lines):
        if re.match(r"^#\s+Prompt Examples", ln):
            end = len(lines)
            for j in range(i + 1, len(lines)):
                if TOP_HEAD.match(lines[j]):
                    end = j
                    break
            for j in range(i, end):
                region[j] = "prompt_examples"
            break
    return region


def fenced(lines):
    """Map each 0-based line index to whether it sits in a ``` block - a token shown there is displayed, not left behind."""
    out, inside = [False] * len(lines), False
    for i, ln in enumerate(lines):
        if ln.lstrip().startswith("```"):
            out[i], inside = True, not inside
        else:
            out[i] = inside
    return out


def sections(lines):
    """Map each 0-based line index to the nearest preceding `#` or `##` heading."""
    out, cur = [], "(frontmatter)"
    for ln in lines:
        m = ANY_HEAD.match(ln)
        if m:
            cur = m.group(1).strip()
        out.append(cur)
    return out


def title_case(term: str) -> str:
    """The term as a heading writes it, each word with a capital: Checked Skill for checked skill."""
    return " ".join(w[:1].upper() + w[1:] for w in term.split(" "))


def code_label(label: str) -> bool:
    """Whether a glossary label is wholly in backticks, as **`config.yaml`**: a literal token that only inline code
    uses. A label only partly in backticks, as **`#v1` copy**, is a plain term that holds a token."""
    return re.fullmatch(r"`[^`]+`", label) is not None


def label_rx(term: str, label=None):
    """A use of a term, or of its plural: "step files" uses **Step file**. A label partly in backticks, as
    **`#v1` copy**, is used with its backticks or without them."""
    body = re.escape(term)
    if label and "`" in label and not code_label(label):
        body = "".join("`?" if c == "`" else re.escape(c) for c in label)
    return re.compile(r"(?<![\w-])(" + body + r")(?:e?s)?(?![\w-])", re.I)


def same_term(text: str, term: str) -> bool:
    """Whether text is the term itself, its first letter in either case.

    A glossary label opens its bullet with a capital, as SKILL-tmp.md writes **Run record**, and
    running text writes the same term in lowercase, as it writes the run record.
    """
    return text == term or (text[1:] == term[1:] and text[:1].lower() == term[:1].lower())


class TermDef:
    """A bullet that defines one or more bold terms: its labels, as written, backticks kept;
    `tail`, where the text after the last label starts; and `end`, where the text after its dash starts."""

    def __init__(self, labels, tail, end):
        self.labels, self.tail, self.end = labels, tail, end


def term_def(ln: str):
    """Read a line such as `- **Term** — what it is`, or `- **A** and **B** — what they are`, as a
    TermDef; None for any other line. Each `**...**` before the dash is a term, whatever text comes
    between two of them, and the last one ends in white space and a dash, `-` or an em dash."""
    if not ln.startswith("- **"):
        return None
    labels, pos = [], 2
    while True:
        close = ln.find("**", pos + 2)
        if close < 0:
            return None
        label = ln[pos + 2:close]
        if not label.strip():
            return None
        labels.append(label)
        after = j = close + 2
        while j < len(ln) and ln[j].isspace():
            j += 1
        if j > after and j < len(ln) and ln[j] in "-\u2014":
            return TermDef(labels, after, j + 1)
        pos = ln.find("**", after)
        if pos < 0:
            return None


def opening_literal(tail: str) -> list:
    """The filename that opens a definition, the raw artefact the term stands for; a filename the
    definition only mentions later, such as SKILL.md in a definition of the skill directory, is not."""
    m = OPENING_SPAN.match(tail)
    return [m.group(1)] if m and FILE_LITERAL.match(m.group(1)) else []


def config_literal(tail: str) -> list:
    """The path or filename that opens a definition under CONFIGURATION, as `checkpoints\\` for
    **Checkpoints**; a command or an extension that opens one, as `rg` or `.md`, is no raw artefact."""
    m = OPENING_SPAN.match(tail)
    if not m:
        return []
    lit = m.group(1)
    return [lit] if FILE_LITERAL.match(lit) or "/" in lit or "\\" in lit else []


def literal_rx(lit: str):
    """A whole use of a path literal: a longer name, as `clean-checkpoints\\` for `checkpoints\\`, or a
    longer path under it, as `{llmWikiDir}\\write-note\\` for `{llmWikiDir}\\`, is not a use of it."""
    return re.compile(r"(?<![\w{}.\\/-])" + re.escape(lit) + r"(?![\w{}.\\/-])")


def glossary_entries(lines, heading: str) -> dict:
    """The terms defined under the `# <heading>` section, outside fenced blocks: for each, its line
    and its definition - the bullet's text after the dash and its continuation lines, its spaces collapsed."""
    in_fence = fenced(lines)
    # A bullet that defines two terms gives both the same text, its continuation lines too.
    entries, cur, terms = {}, None, []
    for i, ln in enumerate(lines):
        if in_fence[i]:
            continue
        m = TOP_HEAD.match(ln)
        if m:
            cur, terms = m.group(1).strip(), []
            continue
        if cur != heading:
            continue
        d = term_def(ln)
        if d:
            terms = [label.replace("`", "") for label in d.labels]
            for term, label in zip(terms, d.labels):
                entries[term] = {"line": i + 1, "text": ln[d.end:].strip(), "code": code_label(label)}
        elif terms and ln.startswith("  ") and ln.strip():
            for term in terms:
                entries[term]["text"] += " " + ln.strip()
        else:
            terms = []
    for e in entries.values():
        e["text"] = " ".join(e["text"].split())
    return entries


def terminology(lines, secs, in_fence, region, template_terms, heading_names):
    """Glossary terms, where each is used, and where a variant or raw literal is used instead;
    each term of `# TERMINOLOGY` against the definition the SKILL template gives it; and each
    name the file uses that nothing in it defines."""
    glossary = {s for s in set(secs) if "TERMINOLOGY" in s.upper()}
    # A term defined under CONFIGURATION is a definition the glossary does not own.
    # A term that is a file name, as **save_step.py**, is its literal; any other opens its definition with its path.
    in_config = [
        {"term": label.replace("`", ""), "label": label, "line": i + 1, "section": secs[i],
         "literals": [] if FILE_NAME_TERM.fullmatch(label.replace("`", "")) else config_literal(ln[d.tail:])}
        for i, ln in enumerate(lines)
        if "CONFIGURATION" in secs[i].upper() and (d := term_def(ln))
        for label in d.labels
    ]
    config_rxs = [label_rx(c["term"], c.pop("label")) for c in in_config]
    if not glossary:
        return {"has_glossary": False, "terms_defined_in_configuration": in_config}

    terms = []
    for i, ln in enumerate(lines):
        if secs[i] not in glossary:
            continue
        d = term_def(ln)
        if not d:
            continue
        for label in d.labels:
            terms.append({
                "term": label.replace("`", ""),
                # A label in backticks, such as **`config.yaml`**, is a literal token: only inline code uses it.
                "code_term": code_label(label),
                # A label partly in backticks, as **`#v1` copy**, is used with its backticks or without them.
                "label": label,
                "defined_at": i + 1,
                "defined_in": secs[i],
                # A term that is a file name, as **depends_on.py**, is its literal: a use of the file name is the term.
                "literals": [] if FILE_NAME_TERM.fullmatch(label.replace("`", "")) else opening_literal(ln[d.tail:]),
            })

    def tags(i, ln, start, end):
        spans = [(c.start(), c.end()) for c in CODE_SPAN.finditer(ln)]
        return {"backticked": any(s <= start and end <= e for s, e in spans), "fenced": in_fence[i], "line_text": ln.strip()}

    # The description triggers the skill, and a prompt example is what the user types: neither uses a term.
    def outside(i):
        return secs[i] in glossary or region[i] != "body"

    term_rx = label_rx

    rxs = {t["term"]: term_rx(t["term"], t.pop("label")) for t in terms}
    for t in terms:
        used, variants, literal_uses = [], [], []
        rx = rxs[t["term"]]
        # A longer term that holds this one, as **lifecycle record** holds **lifecycle**: a use of it is no use of this one.
        longer = [rxs[o["term"]] for o in terms if o["term"] != t["term"] and rx.search(o["term"])]
        for i, ln in enumerate(lines):
            if secs[i] in glossary:
                continue
            # The places of a longer term, and of a file name, as draft.py for **draft**; a term that is a file name
            # itself, as **save_step.py**, is used in a path too, as scripts/save_step.py.
            covered = [(c.start(), c.end()) for o in longer for c in o.finditer(ln)] + (
                [] if FILE_NAME_TERM.fullmatch(t["term"]) else [(f.start(), f.end()) for f in FILE_NAME_TERM.finditer(ln)])
            for m in (() if outside(i) else rx.finditer(ln)):
                if any(a <= m.start() and m.end() <= b and (a, b) != (m.start(), m.end()) for a, b in covered):
                    continue
                rec = {"line": i + 1, "section": secs[i], "text": m.group(0), **tags(i, ln, m.start(), m.end())}
                if t["code_term"] and not rec["backticked"] and not rec["fenced"]:
                    continue
                same = same_term(m.group(1).replace("`", ""), t["term"]) or (
                    HEADING_LINE.match(ln) is not None and m.group(1) == title_case(t["term"]))
                # The title case of a term in quotation marks is a heading of another document, which
                # gives each word a capital: it is no use of the term and no variant of it.
                if not same and m.group(1) == title_case(t["term"]) and any(
                        q.start() <= m.start() and m.end() <= q.end() for q in QUOTED.finditer(ln)):
                    continue
                # The words of a plain term in another case inside code are a code identifier, such as
                # `{PLACEHOLDER}` for **placeholder**: criterion 4 never judges one, so it is no variant.
                if not same and not t["code_term"] and (rec["backticked"] or rec["fenced"]):
                    continue
                (used if same else variants).append(rec)
            for lit in t["literals"]:
                k = ln.find(lit)
                if k >= 0:
                    literal_uses.append({"line": i + 1, "section": secs[i], "literal": lit, **tags(i, ln, k, k + len(lit))})
        t["used"] = used
        t["variants"] = variants
        t["literal_uses"] = literal_uses

    # A term that CONFIGURATION defines is unused too when no line of the body uses it outside the glossary and its
    # own definition.
    for c, rx in zip(in_config, config_rxs):
        c["used"] = any(not outside(i) and i + 1 != c["line"] and rx.search(ln)
                        for i, ln in enumerate(lines))
        # The raw path where the term is defined for it: outside the glossary, CONFIGURATION and the frontmatter.
        c["literal_uses"] = [
            {"line": i + 1, "section": secs[i], "literal": lit, **tags(i, ln, m.start(), m.end())}
            for lit in c["literals"]
            for i, ln in enumerate(lines)
            if secs[i] not in glossary and "CONFIGURATION" not in secs[i].upper() and region[i] != "frontmatter"
            for m in [literal_rx(lit).search(ln)] if m
        ]
    glossary_names = {t["term"] for t in terms}

    # Each term of `# TERMINOLOGY` means the same thing in every skill: SKILL-tmp.md gives its definition.
    shared_terms = [
        {"term": term, "line": e["line"], "in_template": term in template_terms,
         "same_words": term in template_terms and e["text"] == template_terms[term]["text"],
         "text": e["text"], "template_text": template_terms.get(term, {}).get("text")}
        for term, e in glossary_entries(lines, "TERMINOLOGY").items()
    ]

    return {
        "has_glossary": True,
        "glossary_sections": sorted(glossary),
        "terms": terms,
        "unused_terms": [t["term"] for t in terms if not t["used"] and not t["variants"]]
        + [c["term"] for c in in_config if not c["used"] and c["term"] not in glossary_names],
        "terms_defined_in_configuration": in_config,
        "shared_terms": shared_terms,
        "undefined_names": undefined_names(lines, secs, in_fence, region, template_terms, heading_names),
    }


def undefined_names(lines, secs, in_fence, region, template_terms, heading_names):
    """Each name the file uses that no `- **Name** —` line of it defines, in the glossary, under
    CONFIGURATION or anywhere else: a name of capitalised words, and a term the SKILL template defines
    for every skill. A name that a heading's words hold, of this file or of either template, names a
    section and not a thing; the frontmatter and the prompt examples are not searched."""
    defined = [label.replace("`", "") for ln in lines if (d := term_def(ln)) for label in d.labels]
    headings = set(heading_names) | {m.group(2) for ln in lines if (m := SECTION_HEAD.match(ln))}

    def defines(name):
        return any(re.fullmatch(re.escape(d) + r"(?:e?s)?", name, re.I) for d in defined)

    # A code term, such as `config.yaml`, is only used in code; any other term only outside it.
    shared = [
        (term, e.get("code", False), re.compile(r"(?<![\w-])(" + re.escape(term) + r")(?:e?s)?(?![\w-])", re.I))
        for term, e in template_terms.items() if not defines(term)
    ]
    found = {}

    def note(name, template_term, i, ln):
        # A name and its plural are one name: House Rule and House Rules.
        key = name.casefold()
        key = next((k for k in (key, key[:-1] if key.endswith("s") else key + "s") if k in found), key)
        rec = found.setdefault(key, {"name": name, "template_term": False, "uses": []})
        rec["template_term"] = rec["template_term"] or template_term
        if all(u["line"] != i + 1 for u in rec["uses"]):
            rec["uses"].append({"line": i + 1, "section": secs[i], "line_text": ln.strip()[:400]})

    for i, ln in enumerate(lines):
        if in_fence[i] or region[i] != "body" or SECTION_HEAD.match(ln):
            continue
        spans = [(c.start(), c.end()) for c in CODE_SPAN.finditer(ln)]

        def in_code(a, b):
            return any(s <= a and b <= e for s, e in spans)

        for m in TITLE_NAME.finditer(ln):
            if in_code(m.start(), m.end()):
                continue
            words = m.group(1).split()
            # The first word of a plain line or list item is the verb of an instruction: Confirm Node and `doit`...
            if LINE_START.match(ln[:m.start()]):
                words.pop(0)
            while words and words[0] in NAME_DETERMINERS:
                words.pop(0)
            if words and words[0] in NUMBER_WORDS and SENTENCE_START.search(ln[:m.start()]):
                words.pop(0)
            if words and words[-1] in ("Step", "Steps", "Prompt", "Prompts") and re.match(r"\s*\d", ln[m.end():]):
                words.pop()
            if len(words) < 2:
                continue
            name = " ".join(words)
            # A verb before a defined name, as in Read Plan Docs, leaves the name defined.
            if any(defines(" ".join(words[k:])) for k in range(len(words) - 1)) or any(name in h for h in headings):
                continue
            note(name, False, i, ln)
        for term, code, rx in shared:
            for m in rx.finditer(ln):
                if code == in_code(m.start(), m.end()):
                    note(term, True, i, ln)
    return sorted(found.values(), key=lambda r: r["uses"][0]["line"])


def working_dir(lines, secs, region, in_fence):
    """The Working Dir lines of CONFIGURATION, and each Temp Dir or Checkpoint Dir that the body names after it."""
    in_config = ["CONFIGURATION" in s.upper() and "TERMINOLOGY" not in s.upper() for s in secs]
    starts = [i for i, c in enumerate(in_config) if c]
    config_lines = []
    for i in starts:
        d = term_def(lines[i])
        if not d:
            continue
        kinds = {k.lower() for k in WORKING_DIR_PATH.findall(lines[i])}
        for label in d.labels:
            if label.replace("`", "") not in WORKING_DIR_TERMS:
                continue
            config_lines.append({
                "line": i + 1,
                "term": label.replace("`", ""),
                # The path on the line tells the kind: temp for the Temp Dir, checkpoints for the Checkpoint Dir.
                "kind": next(iter(kinds)) if len(kinds) == 1 else "unknown",
                "line_text": lines[i].strip(),
                # The lines indented under it say what the directory holds, which criterion 1.15 compares.
                "continuation": [
                    {"line": k + 1, "line_text": lines[k].strip()}
                    for k in range(i + 1, len(lines))
                    if in_config[k] and lines[k].startswith("  ") and lines[k].strip()
                    and all(lines[j].startswith("  ") and lines[j].strip() for j in range(i + 1, k + 1))
                ],
            })

    names, paths = [], []
    if starts:
        end = max(starts)
        for i in range(end + 1, len(lines)):
            if in_config[i] or region[i] != "body":
                continue
            ln = lines[i]
            spans = [(c.start(), c.end()) for c in CODE_SPAN.finditer(ln)]
            for rx, out, key in ((WORKING_DIR_NAME, names, "text"), (WORKING_DIR_PATH, paths, "kind")):
                for m in rx.finditer(ln):
                    item = {
                        "line": i + 1,
                        key: m.group(1).lower() if key == "kind" else m.group(0),
                        "backticked": any(s <= m.start() and m.end() <= e for s, e in spans),
                        "fenced": in_fence[i],
                        "line_text": ln.strip(),
                    }
                    # Two paths of one kind on one line, as --app-dir and --out, give the same item: keep one.
                    if item not in out:
                        out.append(item)

    return {
        "has_configuration": bool(starts),
        "configuration_lines": config_lines,
        "kinds": sorted({c["kind"] for c in config_lines}),
        "names_after_configuration": names,
        "paths_after_configuration": paths,
    }


LAST_FLAG = re.compile(r"--last\b")
STOPPED_FLAG = re.compile(r"--stopped\b")
# A line that saves: it names save_step.py or the step saver in bold, it gives a save_step.py command with --new-run
# or --step, or it is "- Save `step_N.yaml` with save_step.py". A line that only describes save_step.py, the path of
# "Step 0" and a command with only --next-k do not save.
SAVE_LINE = re.compile(r"\*\*(?:save_step\.py|step saver)\*\*|save_step\.py\b[^`]*--(?:new-run|step)\b"
                       r"|^\s*-\s+Save `step_[^`]*\.yaml` with save_step\.py", re.I)


def indent(ln: str) -> int:
    return len(ln) - len(ln.lstrip())


def step_saves(lines, in_fence) -> list:
    """Each step with each line of its section that saves with the step saver (SAVE_LINE), outside fenced blocks, and whether the line
    or a line indented under it gives --last or --stopped: what criterion 1.4 reads, since a step that does not save
    leaves the run record behind, and the last step of a path that does not give --last leaves it stopped.
    A line indented under a saver line, as its example, is part of it and is not listed again."""
    out, cur = [], None
    covered = -1
    for i, ln in enumerate(lines):
        if m := STEP_HEAD.match(ln):
            cur = {"step": int(m.group(1)), "line": i + 1, "saver_lines": []}
            out.append(cur)
            continue
        if TOP_HEAD.match(ln):
            cur = None
        if cur is None or in_fence[i] or i <= covered or not SAVE_LINE.search(ln):
            continue
        end = i + 1
        while end < len(lines) and lines[end].strip() and indent(lines[end]) > indent(ln) \
                and not STEP_HEAD.match(lines[end]) and not in_fence[end]:
            end += 1
        covered = end - 1
        block = "\n".join(lines[i:end])
        cur["saver_lines"].append({
            "line": i + 1,
            "last": bool(LAST_FLAG.search(block)),
            "stopped": bool(STOPPED_FLAG.search(block)),
            "line_text": ln.strip()[:400],
        })
    for s in out:
        s["has_last"] = any(x["last"] for x in s["saver_lines"])
    return out


def named_data_files(lines, in_fence, tool_names=frozenset()) -> list:
    """Each file name in backticks that # MUST FOLLOW or # CONFIGURATION gives, as `reverse-{K}-parity-wireframe.txt`,
    with each step whose section names the same file: what criterion 1.15 reads, since a file that the rules name and
    no step writes is never there. A placeholder and its name without braces, {K} and K, are one name.
    A placeholder that no step writes, as {command} in `{command}-{K}-server.log`, stands for any name, but not for a
    different file of the list. A name that no step names is left out when it is not a data file: a file of a skill
    group (tool_names), as `lint_skill.py` or `gate.md`, a twin, `*-tw.md`, or the step file, `step_{N}.yaml`."""
    steps, cur, step_raw = {}, None, []
    for i, ln in enumerate(lines):
        if m := STEP_HEAD.match(ln):
            cur = int(m.group(1))
            continue
        if TOP_HEAD.match(ln):
            cur = None
        if cur is not None and not in_fence[i]:
            steps.setdefault(cur, []).append((i + 1, unbrace(ln)))
            step_raw.append(ln)
    raw = "\n".join(step_raw)
    found, seen, top = [], set(), None
    for i, ln in enumerate(lines):
        if not in_fence[i] and (m := TOP_HEAD.match(ln)):
            top = m.group(1).strip().upper()
            continue
        if in_fence[i] or top not in ("MUST FOLLOW", "CONFIGURATION"):
            continue
        for name in BACKTICKED.findall(ln):
            # The text after a # in a longer name, as v1.md in SKILL#v1.md, is the heading that a link opens, no file.
            if re.search(r"[\w-]#" + re.escape(name) + r"(?![\w.-])", ln):
                continue
            if FILE_LITERAL.match(name) and (top, name) not in seen:
                seen.add((top, name))
                found.append((name, i, top, ln))
    listed = {unbrace(name) for name, *_ in found}
    out = []
    for name, i, top, ln in found:
        rx = "".join(r"[\w.-]+" if p.startswith("{") and p not in raw else re.escape(unbrace(p))
                     for p in re.split(r"(\{\w+\})", name) if p)
        # A # joins a longer file name too: SKILL#v1.md names no v1.md.
        rx = re.compile(r"(?<![\w.#-])" + rx + r"(?![\w-])")
        wild = rx.pattern != r"(?<![\w.#-])" + re.escape(unbrace(name)) + r"(?![\w-])"
        named_by = [{"step": n, "lines": [k for k, t in ls
                                          if any(not wild or m.group(0) not in listed for m in rx.finditer(t))]}
                    for n, ls in steps.items()]
        named_by = [s for s in named_by if s["lines"]]
        if not named_by and (name in tool_names or name.endswith("-tw.md") or name.startswith("step_")):
            continue
        out.append({
            "file": name,
            "line": i + 1,
            "section": top,
            "named_by_steps": named_by,
            "line_text": ln.strip()[:400],
        })
    return out


def mermaid_edges(text):
    """Every link on one diagram line whose node definitions are already reduced to ids: (from, to, arrow)."""
    ends, arrows, last = [], [], 0
    for m in MERMAID_ARROW.finditer(text):
        ends.append(text[last:m.start()])
        arrows.append(m)
        last = m.end()
    ends.append(text[last:])
    ids = [[x.strip() for x in e.split("&")] for e in ends]
    return [
        (a, b, m)
        for k, m in enumerate(arrows)
        for a in ids[k]
        for b in ids[k + 1]
        if re.fullmatch(r"\w+", a) and re.fullmatch(r"\w+", b)
    ]


def section(lines, in_fence, title, level):
    """(start, end) of the section headed `title` at `level`: from its heading up to the next heading of
    that level or above, outside fenced blocks - or None when there is no such heading."""
    start = next(
        (i for i, ln in enumerate(lines)
         if not in_fence[i] and (m := SECTION_HEAD.match(ln)) and len(m.group(1)) == level and m.group(2) == title),
        None,
    )
    if start is None:
        return None
    end = next(
        (i for i in range(start + 1, len(lines))
         if not in_fence[i] and (m := SECTION_HEAD.match(lines[i])) and len(m.group(1)) <= level),
        len(lines),
    )
    return start, end


def dataflow(lines, in_fence, steps, path, skill_lines=()):
    """The skill's own Dataflow, the `## Dataflow` of its README.md: its diagram's nodes and arrows, and
    what they say against the Workflow of SKILL.md. Every line number is a line of README.md, except the
    lines of SKILL.md that run_number_reads_not_drawn gives."""
    span = section(lines, in_fence, DATAFLOW, 2) if lines else None
    if span is None:
        return {"has_dataflow": False, "file": str(path) if lines else None}
    start, end = span

    blocks, i = [], start + 1
    while i < end:
        if lines[i].strip().startswith("```mermaid"):
            j = next((k for k in range(i + 1, end) if lines[k].strip().startswith("```")), end)
            blocks.append((i, j))
            i = j + 1
        else:
            i += 1

    # The facts are read from the first diagram alone; the legend is what follows it, up to a heading or a fence.
    nodes, links, blue, legend = {}, [], set(), 0
    if blocks:
        b0, b1 = blocks[0]
        for i in range(b0 + 1, b1):
            raw = lines[i].strip()
            if m := LINK_STYLE.match(raw):
                if BLUE in m.group("style").lower():
                    idx = m.group("idx")
                    blue |= {"default"} if idx == "default" else {int(x) for x in re.findall(r"\d+", idx)}
                continue
            if not raw or raw.startswith("%%") or MERMAID_SKIP.match(raw):
                continue
            for m in MERMAID_NODE.finditer(raw):
                k = next(k for k in range(len(DFD_SHAPES)) if m.group(f"q{k}") is not None or m.group(f"u{k}") is not None)
                label = m.group(f"q{k}") if m.group(f"q{k}") is not None else m.group(f"u{k}")
                nodes.setdefault(m.group("id"), {
                    "label": mermaid_text(label.strip()), "shape": DFD_SHAPES[k][0], "kind": DFD_SHAPES[k][1], "line": i + 1,
                })
            for a, b, arrow in mermaid_edges(MERMAID_NODE.sub(lambda m: m.group("id"), raw)):
                l, r = arrow.group("l"), arrow.group("r")
                links.append((a, b, {
                    "line": i + 1,
                    "index": len(links),
                    "direction": "both" if l and r else "forward" if r else "backward" if l else "none",
                    "dotted": "." in arrow.group("body"),
                }))
        for _, _, e in links:
            e["blue"] = "default" in blue or e["index"] in blue
        k = b1 + 1
        while k < end and not ANY_HEAD.match(lines[k]) and not lines[k].strip().startswith("```"):
            legend += bool(lines[k].strip())
            k += 1

    kind = {n: v["kind"] for n, v in nodes.items()}
    name = {n: v["label"] for n, v in nodes.items()}
    data = set(DFD_KINDS)
    writers, readers, sources = defaultdict(set), defaultdict(set), defaultdict(set)
    for a, b, e in links:
        # A dotted line carries no data, and an undirected one says nothing of which way it moves.
        if e["dotted"] or e["direction"] == "none":
            continue
        pairs = [(a, b)] if e["direction"] in ("forward", "both") else []
        pairs += [(b, a)] if e["direction"] in ("backward", "both") else []
        for src, dst in pairs:
            if kind.get(dst) in data and kind.get(src) in ("step", "role"):
                sources[dst].add(src)
                if kind.get(src) == "step":
                    writers[dst].add(src)
            if kind.get(src) in data and kind.get(dst) == "step":
                readers[src].add(dst)

    def number(n):
        m = STEP_NUMBER.match(name.get(n, ""))
        return int(m.group(1)) if m else None

    headings = [s["heading"] for s in steps]
    drawn = [v["label"] for v in nodes.values() if v["kind"] == "step"]

    # A record several steps write is not one that a later step overwrites when every writer after the
    # first also reads it - the two-headed arrow - for each builds on what the one before left. Such a
    # record is edited in turn, and its first writer, when it reads the record too, starts from a state
    # that was there before the run: a step before it reads the record as found, not a later write.
    def order(d):
        ws = sorted(writers.get(d, ()), key=lambda w: (number(w) is None, number(w) or 0))
        return ws if all(number(w) is not None for w in ws) else None

    edited_in_turn, overwritten, as_found = {}, {}, {}
    for d, ws in writers.items():
        if kind.get(d) != "record":
            continue
        ordered = order(d)
        if len(ws) > 1:
            later = [w for w in ordered[1:] if w not in readers.get(d, ())] if ordered else sorted(ws)
            if later:
                overwritten[d] = later
            else:
                edited_in_turn[d] = ordered
        if ordered and ordered[0] in readers.get(d, ()):
            before = [r for r in sorted(readers[d], key=lambda r: number(r) or 0)
                      if number(r) is not None and number(r) < number(ordered[0])]
            if before:
                as_found[d] = (ordered[0], before)

    def exempt(d, r):
        """Whether step r reads record d without reading a later write: d is edited in turn and r comes
        after its first writer, or its first writer reads it too (so r reads it as found)."""
        if d in edited_in_turn:
            first = order(d)[0]
            return number(r) >= number(first) or first in readers.get(d, ())
        return d in as_found and r in as_found[d][1]

    # A step after "Step 0" that uses the Run Number of this run reads what "Step 0" gives (criterion 6.3): a solid
    # arrow from data that "Step 0" writes into the step draws that read.
    step_node = {v["label"]: n for n, v in nodes.items() if v["kind"] == "step"}
    step_0_outputs = sorted(d for d, ws in writers.items() if any(number(w) == 0 for w in ws))
    starts = [s["line"] for s in steps]
    run_number_reads = []
    for k, st in enumerate(steps):
        n = step_node.get(st["heading"])
        if st["number"] == 0 or n is None:
            continue
        stop = starts[k + 1] - 1 if k + 1 < len(steps) else len(skill_lines)
        stop = next((j for j in range(st["line"], stop) if TOP_HEAD.match(skill_lines[j])), stop)
        uses = [{"line": j + 1, "line_text": skill_lines[j].strip()} for j in range(st["line"], stop)
                if RUN_NUMBER_USE.search(skill_lines[j]) and not STEP_SAVE.search(skill_lines[j])]
        if uses and not any(n in readers.get(d, ()) for d in step_0_outputs):
            run_number_reads.append({
                "step": st["heading"],
                "uses": uses,
                "step_0_outputs": [name[d] for d in step_0_outputs],
                "dotted_from_step_0": any(e["dotted"] and {a, b} & set(step_0_outputs) and n in (a, b) for a, b, e in links),
            })

    return {
        "has_dataflow": True,
        "file": str(path),
        "line": start + 1,
        "mermaid_blocks": len(blocks),
        "nodes": [{"id": n, **v} for n, v in nodes.items()],
        "edges": [{"from": name.get(a, a), "to": name.get(b, b), **e} for a, b, e in links],
        "legend_lines": legend,
        "steps_not_drawn": [h for h in headings if h not in drawn],
        "processes_not_steps": [d for d in drawn if d not in headings],
        "multi_writer_records": [
            {"record": name[d], "line": nodes[d]["line"], "writers": sorted(name[w] for w in ws),
             "overwritten_by": [name[w] for w in overwritten[d]]}
            for d, ws in writers.items()
            if d in overwritten
        ],
        "records_edited_in_turn": [
            {"record": name[d], "line": nodes[d]["line"], "writers": [name[w] for w in ws]}
            for d, ws in edited_in_turn.items()
        ],
        "records_read_as_found": [
            {"record": name[d], "line": nodes[d]["line"], "first_writer": name[w], "readers": [name[r] for r in rs]}
            for d, (w, rs) in as_found.items()
        ],
        "unsourced_data": [
            {"data": v["label"], "kind": v["kind"], "line": v["line"]}
            for n, v in nodes.items()
            if v["kind"] in ("record", "one-run data") and not sources.get(n)
        ],
        "reads_of_later_writes": [
            {"data": name[d], "reader": name[r], "writer": name[w]}
            for d, rs in readers.items()
            for r in sorted(rs)
            for w in sorted(writers.get(d, ()))
            if number(r) is not None and number(w) is not None and number(w) > number(r)
            and not exempt(d, r)
        ],
        "run_number_reads_not_drawn": run_number_reads,
        "edges_between_data": [
            {"from": name.get(a, a), "to": name.get(b, b), "line": e["line"]}
            for a, b, e in links
            if not e["dotted"] and kind.get(a) in data and kind.get(b) in data
        ],
    }


def load_depends_on(path: Path):
    """The shared depends_on.py, loaded as a module: the header quote is read and fingerprinted as its
    check command does, so a status here is never one that command would not give."""
    spec = importlib.util.spec_from_file_location("depends_on", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules["depends_on"] = module
    spec.loader.exec_module(module)
    return module


def readme_required_headings(template: Path) -> list:
    """The README template's # and ## headings, in template order, each with its # marks - all but its
    title, which names the skill and so is a placeholder in the template."""
    out, inside = [], False
    for ln in template.read_text(encoding="utf-8").splitlines():
        if ln.lstrip().startswith("```"):
            inside = not inside
        elif not inside and (m := README_HEAD.match(ln)) and not PLACEHOLDER.search(m.group(2)):
            out.append(f"{m.group(1)} {m.group(2)}")
    return out


def twin_literal_links(skill_dir: Path) -> list:
    """Each link of a -tw.md twin under the skill directory that writes the root of a skill group literally.

    A twin is read by a person, in a workspace where the group may be elsewhere, as in a Forge; `pairing` is true for
    a link to the file the twin translates, which chinese/SKILL.md tells to write by its file name.
    """
    out = []
    for twin in sorted(skill_dir.rglob("*-tw.md")):
        source = twin.name[:-len("-tw.md")] + ".md"
        for i, ln in enumerate(twin.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            for m in MD_LINK.finditer(ln):
                if m.group(1).startswith("{"):
                    continue
                out.append({"file": twin.relative_to(skill_dir).as_posix(), "line": i, "target": m.group(1),
                            "pairing": m.group(1).split("#")[0].replace("\\", "/").rsplit("/", 1)[-1] == source,
                            "line_text": ln.strip()[:400]})
    return out


def unlisted_links(path: Path, lines: list, dep, dep_config, root: Path) -> list:
    """Each file outside the skill that SKILL.md links to and the header quote of README.md does not declare.

    `through` names a declared file whose text names the file, which tracks it indirectly, as DFD.md does data-types.md.
    """
    readme_path = path.parent / "README.md"
    if not readme_path.is_file():
        return []
    try:
        declared = []
        for e in dep.entries(readme_path, dep.read_lines(readme_path)):
            try:
                t = dep.resolve(e, readme_path, dep_config, None)
            except dep.Fault:
                t = None
            if t is not None:
                declared.append(t.resolve())
    except dep.Fault:
        return []
    skill_dir = path.parent.resolve()
    out, seen = [], set()
    for i, ln in enumerate(lines, 1):
        for m in MD_LINK.finditer(ln):
            target = m.group(1).split("#")[0].replace("\\", "/")
            if target.startswith("{"):
                try:
                    target = dep.PLACEHOLDER_RE.sub(lambda k: dep.lookup(dep_config, k.group(1)), target)
                except dep.Fault:
                    continue
            found = (Path(target) if Path(target).is_absolute() else root / target).resolve()
            if not found.is_file() or found in declared or found in seen or skill_dir in found.parents:
                continue
            seen.add(found)
            through = next((d.name for d in declared if d.is_file() and found.name in
                            d.read_text(encoding="utf-8", errors="replace")), None)
            out.append({"line": i, "target": m.group(1), "file": found.name, "through": through})
    return out


def header_quote(path: Path, dep, dep_config) -> dict:
    """Each dependency the header quote of README.md declares, with the status depends_on.py check gives it."""
    try:
        lines = dep.read_lines(path)
        deps = dep.entries(path, lines)
    except dep.Fault as e:
        return {"error": str(e), "entries": []}
    cites = dep.citations(lines)
    out = []
    for e in deps:
        try:
            target = dep.resolve(e, path, dep_config, None)
            now = None if target is None else dep.fingerprint(target, cites if e.cited else None)
        except dep.Fault as ex:
            target, now = None, str(ex)
        if target is None:
            status = "MISSING"
        elif now is None:
            status = "NOTHING_CITED"
        elif e.sha is None:
            status = "NO_RECORD"
        else:
            status = "UNCHANGED" if e.sha == now else "CHANGED"
        out.append({
            "line": e.line + 1,
            "link": e.link,
            "status": status,
            "recorded": e.sha,
            "date": e.date,
            "now": now if target is not None else None,
            "line_text": lines[e.line].strip(),
        })
    return {"entries": out}


def step_purposes(lines, in_fence, headings) -> dict:
    """The items of README.md's Step Purposes: each step it names, and whether a Purpose is indented beneath it."""
    span = section(lines, in_fence, "Step Purposes", 2)
    if span is None:
        return {"present": False}
    start, end = span
    items, cur = [], None
    for i in range(start + 1, end):
        ln = lines[i]
        if in_fence[i]:
            continue
        if m := STEP_ITEM.match(ln):
            cur = {"step": m.group(1), "line": i + 1, "purpose_lines": 0}
            items.append(cur)
        elif cur is not None and ln.startswith("  ") and ln.strip():
            cur["purpose_lines"] += 1
        elif ln.strip():
            cur = None
    listed = [it["step"] for it in items]
    return {
        "present": True,
        "line": start + 1,
        "items": [{"step": it["step"], "line": it["line"], "has_purpose": it["purpose_lines"] > 0} for it in items],
        "steps_missing": [h for h in headings if h not in listed],
        "items_not_steps": [s for s in listed if s not in headings],
        "items_without_purpose": [it["step"] for it in items if not it["purpose_lines"]],
        "order_ok": [s for s in listed if s in headings] == [h for h in headings if h in listed],
    }


OVERVIEW_ROW = re.compile(r"^\|\s*(Step\s+\d+\s+-\s+.+?)\s*\|")
OVERVIEW_FILE = re.compile(r"^-\s+`([^`]+)`\s+—")
OVERVIEW_DIRS = ("scripts", "references", "assets")


def overview_candidates(skill_dir: Path) -> list:
    """The files directly in scripts/, references/ and assets/ that an Overview's file list is expected to
    name: not a twin (-tw.md), not a test (test_*), and not the rule doc of a script (scripts/X.md beside X.py)."""
    out = []
    for d in OVERVIEW_DIRS:
        for f in sorted((skill_dir / d).glob("*")):
            if not f.is_file() or f.name.endswith("-tw.md") or f.name.startswith("test_"):
                continue
            if d == "scripts" and f.suffix == ".md" and any(f.with_suffix(x).is_file() for x in (".py", ".js")):
                continue
            out.append(f"{d}/{f.name}")
    return out


def overview(lines, in_fence, headings, skill_dir: Path) -> dict:
    """README.md's # Overview: the steps that its table names, against the step headings of SKILL.md, and
    the files that its list names, against the files of the skill directory."""
    span = section(lines, in_fence, "Overview", 1)
    if span is None:
        return {"present": False}
    start, end = span
    rows, files = [], []
    for i in range(start + 1, end):
        if in_fence[i]:
            continue
        if m := OVERVIEW_ROW.match(lines[i]):
            rows.append({"step": m.group(1), "line": i + 1})
        elif m := OVERVIEW_FILE.match(lines[i]):
            files.append({"file": m.group(1), "line": i + 1})
    listed = [r["step"] for r in rows]
    named = [f["file"].rstrip("/") for f in files]
    return {
        "present": True,
        "line": start + 1,
        "rows": rows,
        "steps_missing": [h for h in headings if h not in listed],
        "items_not_steps": [s for s in listed if s not in headings],
        "order_ok": [s for s in listed if s in headings] == [h for h in headings if h in listed],
        "files": files,
        "files_not_on_disk": [f for f in files if not (skill_dir / f["file"].rstrip("/")).exists()],
        "files_not_listed": [c for c in overview_candidates(skill_dir) if c not in named],
    }


def files_each_step_uses(lines, in_fence, headings) -> dict:
    """The steps the tree of README.md's Files Each Step Uses names, with the programs each one runs,
    and the bold sentence of its prose that answers the scripted-versus-not rule."""
    span = section(lines, in_fence, "Files Each Step Uses", 2)
    if span is None:
        return {"present": False}
    start, end = span
    steps, cur = [], None
    for i in range(start + 1, end):
        if not in_fence[i] or lines[i].lstrip().startswith("```"):
            continue
        if m := TREE_STEP.match(lines[i]):
            cur = {"step": m.group(1), "line": i + 1, "runs": []}
            steps.append(cur)
        elif cur is not None and (r := TREE_RUNS.match(lines[i])):
            cur["runs"].append({"line": i + 1, "text": r.group(1)})
    listed = [s["step"] for s in steps]
    rule = [
        {"line": i + 1, "text": m.group(0)}
        for i in range(start + 1, end) if not in_fence[i]
        for m in SCRIPTED_RULE.finditer(lines[i])
    ]
    return {
        "present": True,
        "line": start + 1,
        "answers_scripted_rule": bool(rule),
        "scripted_rule": rule,
        "steps": steps,
        "steps_missing": [h for h in headings if h not in listed],
        "items_not_steps": [s for s in listed if s not in headings],
    }


def readme_content_in_skill_md(lines, in_fence) -> dict:
    """What SKILL.md still holds that belongs in README.md - a Dataflow or Steps at a Glance heading, a
    Purpose line, the paragraph that introduces the Purposes, a bold sentence that answers the
    scripted-versus-not rule - and every link it makes to README.md.

    A bold span, outside the glossary and CONFIGURATION, that says whether steps run a script is such a
    sentence, as **No script for this step** or **No step of this skill is scripted**; a condition, as **If the
    script exits `2`**, and a rule that only names a script, as **Make the Bundle only with the bundle
    script**, are not."""
    found, links, top = [], [], ""
    for i, ln in enumerate(lines):
        if in_fence[i]:
            continue
        if m := TOP_HEAD.match(ln):
            top = m.group(1).strip().upper()
        kind = None
        if (m := TOP_HEAD.match(ln)) and m.group(1).strip() in README_SECTIONS:
            kind = "heading"
        elif PURPOSE.match(ln):
            kind = "purpose"
        elif PURPOSE_INTRO.search(ln):
            kind = "purpose intro"
        elif top and "TERMINOLOGY" not in top and "CONFIGURATION" not in top and any(
                SCRIPT_WORD.search(b.group(1)) and not b.group(1).startswith("If ") for b in BOLD_SPAN.finditer(ln)):
            kind = "scripted rule"
        if kind:
            found.append({"line": i + 1, "kind": kind, "line_text": ln.strip()[:400]})
        if README_LINK.search(ln):
            links.append({"line": i + 1, "line_text": ln.strip()[:400]})
    return {"found": found, "links_to_readme": links}


def other_header_quotes(skill_dir: Path, dep, dep_config) -> list:
    """The header quote of each Markdown file of the skill other than README.md - a reference, a template, a
    twin - with the status depends_on.py check gives each dependency: what criterion 1.13 reads besides the
    README's, since a reference that records a file that changed is as stale as a README that does."""
    out = []
    for f in sorted(skill_dir.rglob("*.md")):
        rel = f.relative_to(skill_dir)
        if rel.as_posix() == "README.md" or any(part in SKIP_DIRS for part in rel.parts[:-1]):
            continue
        quote = header_quote(f, dep, dep_config)
        if quote.get("entries") or quote.get("error"):
            out.append({"file": rel.as_posix(), **quote})
    return out


def readme(skill_dir: Path, name: str, steps, required: list, dep, dep_config):
    """The readme facts of the skill's README.md, with its lines and fence map for the dataflow facts."""
    path = skill_dir / "README.md"
    twins = {
        "has_twin": (skill_dir / "README-tw.md").is_file(),
        "skill_has_twin": (skill_dir / "SKILL-tw.md").is_file(),
    }
    if not path.is_file():
        return {"has_readme": False, "path": str(path), **twins}, [], []
    lines = path.read_text(encoding="utf-8").split("\n")
    in_fence = fenced(lines)
    title, heads = None, {}
    for i, ln in enumerate(lines):
        if in_fence[i] or not (m := README_HEAD.match(ln)):
            continue
        if title is None and m.group(1) == "#":
            title = {"line": i + 1, "text": m.group(2)}
            continue
        heads.setdefault(f"{m.group(1)} {m.group(2)}", i + 1)
    headings = [s["heading"] for s in steps]

    def tokens(pattern):
        out = []
        for i, ln in enumerate(lines, 1):
            spans = [(c.start(), c.end()) for c in CODE_SPAN.finditer(ln)]
            for m in pattern.finditer(ln):
                out.append({
                    "line": i,
                    "text": m.group(0),
                    "backticked": any(s <= m.start() and m.end() <= e for s, e in spans),
                    "fenced": in_fence[i - 1],
                    "line_text": ln.strip()[:400],
                })
        return out

    present = [h for h in heads if h in required]
    facts = {
        "has_readme": True,
        "path": str(path),
        **twins,
        "title": title,
        "title_is_skill_name": bool(title) and title["text"] == name,
        "required_headings": required,
        "headings": heads,
        "missing_headings": [h for h in required if h not in heads],
        "heading_order_ok": present == [h for h in required if h in heads],
        "header_quote": header_quote(path, dep, dep_config),
        "overview": overview(lines, in_fence, headings, skill_dir),
        "step_purposes": step_purposes(lines, in_fence, headings),
        "files_each_step_uses": files_each_step_uses(lines, in_fence, headings),
        "placeholder_tokens": tokens(PLACEHOLDER),
        "old_placeholder_tokens": tokens(OLD_PLACEHOLDER),
    }
    return facts, lines, in_fence


def commented(lines, suffix):
    """Which lines sit in a comment or a Python docstring - a path shown there is an example, not a value."""
    out, quote = [False] * len(lines), None
    for i, ln in enumerate(lines):
        if quote:
            out[i] = True
            if ln.count(quote) % 2:
                quote = None
            continue
        if suffix == ".py":
            for q in ('"""', "'''"):
                if ln.count(q) % 2:
                    quote, out[i] = q, True
                    break
        if not out[i]:
            out[i] = bool(COMMENT_LEAD.match(ln))
    return out


def file_kind(rel: Path) -> str:
    """What the file is to the skill - a path in its own config.yaml is placed, one in a script is baked."""
    if rel.parts in (("assets", "config.yaml"), ("assets", "config.yml")):
        return "skill config"  # a skill such as imp-app keeps its own config beside its assets
    if len(rel.parts) == 1:
        if rel.name in ("config.yaml", "config.yml"):
            return "skill config"
        if rel.suffix.lower() == ".md":
            return "twin" if rel.stem.endswith("-tw") else "doc"
    return DIR_KINDS.get(rel.parts[0], "other")


def scan_dir(skill_dir: Path) -> dict:
    """Hardcoded-path facts for every text file in the skill directory except its own SKILL.md."""
    files, hardcoded, skipped, skipped_dirs = [], [], [], set()
    for path in sorted(skill_dir.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(skill_dir)
        hit = next((k for k, part in enumerate(rel.parts[:-1]) if part in SKIP_DIRS), None)
        if hit is not None:
            skipped_dirs.add(Path(*rel.parts[:hit + 1]).as_posix())
            continue
        if rel.as_posix() == "SKILL.md":
            continue
        suffix = path.suffix.lower()
        if suffix not in TEXT_SUFFIXES:
            skipped.append({"file": rel.as_posix(), "reason": f"not a text file ({suffix or 'no suffix'})"})
            continue
        size = path.stat().st_size
        if size > MAX_SCAN_BYTES:
            skipped.append({"file": rel.as_posix(), "reason": f"{size} bytes, over the {MAX_SCAN_BYTES} byte scan limit"})
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as e:
            skipped.append({"file": rel.as_posix(), "reason": f"unreadable: {e}"})
            continue

        lines = text.split("\n")
        markdown = suffix == ".md"
        in_fence = fenced(lines) if markdown else [False] * len(lines)
        in_comment = [False] * len(lines) if markdown else commented(lines, suffix)
        found = 0
        for i, ln in enumerate(lines, 1):
            # Backticks mark code in Markdown and in a script's comments and docstrings; elsewhere in a
            # script they are its syntax, such as a template literal of JavaScript.
            spans = [(c.start(), c.end()) for c in CODE_SPAN.finditer(ln)] if markdown or in_comment[i - 1] else []
            for fact, pattern in PATH_FACTS:
                for m in pattern.finditer(ln):
                    found += 1
                    hardcoded.append({
                        "file": rel.as_posix(),
                        "kind": file_kind(rel),
                        "fact": fact,
                        "line": i,
                        "text": m.group(0),
                        "backticked": any(s <= m.start() and m.end() <= e for s, e in spans),
                        "fenced": in_fence[i - 1],
                        "commented": in_comment[i - 1],
                        "line_text": ln.strip()[:400],
                    })
        files.append({
            "file": rel.as_posix(),
            "kind": file_kind(rel),
            "lines": len(text.splitlines()),
            "reads_config_yaml": [i for i, ln in enumerate(lines, 1) if CONFIG_YAML.search(ln)],
            "hardcoded_paths": found,
        })
    # A directory the scan does not enter is listed once, so an unread file is never taken for a clean one.
    skipped.extend({"file": d + "/", "reason": "a directory the scan does not enter"} for d in sorted(skipped_dirs))
    return {
        "has_own_config": any((skill_dir / p).is_file() for p in OWN_CONFIGS),
        "files_scanned": files,
        "skipped": skipped,
        "hardcoded_paths": hardcoded,
    }


def frontmatter(text: str, lines, skill_name: str) -> dict:
    if not lines or lines[0].strip() != "---":
        return {"parses": False, "reason": "no leading --- fence"}
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        return {"parses": False, "reason": "unterminated --- fence"}
    try:
        data = yaml.safe_load("\n".join(lines[1:end])) or {}
    except yaml.YAMLError as e:
        return {"parses": False, "reason": f"YAML error: {e}"}
    name = data.get("name")
    desc = data.get("description")
    name_text = "" if name is None else str(name)
    desc_text = str(desc) if desc else ""
    return {
        "parses": True,
        "name": name,
        "name_matches_dir": name == skill_name,
        "name_chars": len(name_text),
        "name_charset_ok": bool(NAME_CHARSET.fullmatch(name_text)),
        "has_description": bool(desc),
        "description_words": len(desc_text.split()),
        # UTF-16 code units, as a JavaScript string counts its length: never fewer than the
        # characters, so text carrying an emoji is measured as the stricter count would.
        "description_chars": len(desc_text.encode("utf-16-le")) // 2,
    }


SCRIPT_SUFFIXES = (".py", ".js", ".sh", ".ps1")


SCRIPT_NAME = re.compile(r"[\w.-]+(?:" + "|".join(re.escape(x) for x in SCRIPT_SUFFIXES) + r")\b")


def term_scripts(lines) -> dict:
    """Each term of the glossary or of # CONFIGURATION whose definition opens with a script, lowercased, with the
    name of that script: - **lifecycle writer** — `lifecycle.py` in this skill's scripts\\, or the path of it in
    # CONFIGURATION. A step that names the term in bold runs the script, as a step that names the script does."""
    out, top = {}, None
    for ln in lines:
        if m := TOP_HEAD.match(ln):
            top = m.group(1).strip()
            continue
        if top not in NAME_SECTIONS or not (d := term_def(ln)):
            continue
        span = OPENING_SPAN.match(ln[d.tail:])
        name = re.split(r"[\\/]", span.group(1))[-1] if span else ""
        if name.endswith(SCRIPT_SUFFIXES) and SCRIPT_NAME.fullmatch(name):
            for label in d.labels:
                out.setdefault(label.replace("`", "").lower(), name)
    return out


def quoted(ln: str, m) -> bool:
    """The Step N of m is between double quotes, as "Step 0": a step of a different skill or document."""
    return m.start() > 0 and ln[m.start() - 1] == '"' and ln[m.end():m.end() + 1] == '"'


def document_names(lines) -> set:
    """Each bold name or code span that the file writes once before a Step N and an italic title: a document with steps."""
    return {a or b for ln in lines for d in DOCUMENT_STEP_TITLE.finditer(ln) for a, b in [d.groups()]}


def other_document_reason(ln: str, m, cur: int, own_steps, documents=frozenset()):
    """Why the later Step N of m, in Step cur, is a step of a different skill or document, or None when it is a step of
    this skill: the name of a document right before it (named_before), double quotes around it (quoted), or
    no step of this skill with that number (no_such_step). A bold name or a code span before it names a document only
    when the file writes that name once before a Step N and an italic title; any other name, as the **Run Number**
    Step N got, is a thing of this skill, and the Step N is a step of this skill."""
    n = NAME_BEFORE_STEP.search(ln[:m.start()])
    if n and (n.group(1) or n.group(2)) in documents:
        return "named_before"
    if quoted(ln, m):
        return "quoted"
    if all(n not in own_steps for n in (int(x) for x in m.groups() if x) if n > cur):
        return "no_such_step"
    return None


def script_step_references(skill_dir: Path, lines) -> list:
    """Each script of the skill whose text names a Step N, with every such line, and the steps of SKILL.md whose
    section names the script, by its name or by the bold term of the glossary that stands for it: what criterion
    1.19 compares, since a script keeps a step number that a renumbering of the steps leaves behind, as a docstring
    that says "Step 5" where "Step 6" runs the script. A "Step N" in double quotes is a step of a different
    skill or document, and is not listed."""
    terms = term_scripts(lines)
    run_by, cur = {}, None
    for ln in lines:
        if m := STEP_HEAD.match(ln):
            cur = int(m.group(1))
            continue
        if TOP_HEAD.match(ln):
            cur = None
        if cur is not None:
            for w in SCRIPT_NAME.findall(ln):
                run_by.setdefault(w, set()).add(cur)
            for b in BOLD_SPAN.finditer(ln):
                if (w := terms.get(b.group(1).replace("`", "").lower())):
                    run_by.setdefault(w, set()).add(cur)
    out = []
    for d in (skill_dir / "scripts", skill_dir):
        if not d.is_dir():
            continue
        for f in sorted(d.iterdir()):
            # a test names a step as data of its cases, which a renumbering does not leave behind
            if f.suffix not in SCRIPT_SUFFIXES or not f.is_file() or f.name.startswith("test_"):
                continue
            refs = [
                {"line": i, "ref": r.group(0), "line_text": ln.strip()[:400]}
                for i, ln in enumerate(f.read_text(encoding="utf-8", errors="replace").split("\n"), 1)
                for r in STEP_REF.finditer(ln) if not quoted(ln, r)
            ]
            if refs:
                out.append({"script": f.name, "file": f.relative_to(skill_dir).as_posix(),
                            "run_by_steps": sorted(run_by.get(f.name, ())), "step_references": refs})
    return out


def skill_scripts(skills: list) -> set:
    """The name of each *.py in the scripts/ of each skill that all_skills gives: a step can name a script of a
    different skill, such as the lint_skill.py of check-skill, and it is not missing."""
    return {p.name for _, _, path in skills for p in (path.parent / "scripts").glob("*.py")}


def quoted_arguments(skill_dir: Path) -> list:
    """Each argument of a command, in SKILL.md or in a Markdown reference of the skill, that is in single quotes and
    has a double quote inside, such as --json confirmed='["a", "b"]': criterion 5.9."""
    out = []
    files = [skill_dir / "SKILL.md"] + sorted(p for p in skill_dir.rglob("*.md")
                                              if p.name != "SKILL.md" and not p.name.endswith("-tw.md")
                                              and not set(p.relative_to(skill_dir).parts) & SKIP_DIRS)
    for f in files:
        if not f.is_file():
            continue
        lines = f.read_text(encoding="utf-8", errors="replace").split("\n")
        in_fence = fenced(lines)
        for i, ln in enumerate(lines, 1):
            if ln.lstrip().startswith("```"):
                continue
            spans = [ln] if in_fence[i - 1] else [m.group(0) for m in CODE_SPAN.finditer(ln)]
            for span in spans:
                if not COMMAND.search(span):
                    continue
                for m in QUOTED_ARGUMENT.finditer(span):
                    out.append({"file": f.relative_to(skill_dir).as_posix(), "line": i, "text": m.group(0),
                                "fenced": in_fence[i - 1], "line_text": ln.strip()[:400]})
    return out


def scan(path: Path, group: str, name: str, required: list, readme_required: list, root: Path,
         dep, dep_config, group_scripts: set, template_terms: dict, heading_names: set,
         other_scripts: set = frozenset(), tool_names: set = frozenset()) -> dict:
    text = path.read_text(encoding="utf-8")
    lines = text.split("\n")
    region = regions(lines)
    in_fence = fenced(lines)
    secs = sections(lines)

    headings = {}
    for i, ln in enumerate(lines, 1):
        m = TOP_HEAD.match(ln)
        if m:
            headings.setdefault(m.group(1).strip(), i)

    steps, forward_refs, other_document_steps, cur = [], [], [], None
    own_steps = {int(m.group(1)) for ln in lines if (m := STEP_HEAD.match(ln))}
    documents = document_names(lines)
    for i, ln in enumerate(lines, 1):
        m = STEP_HEAD.match(ln)
        if m:
            cur = int(m.group(1))
            steps.append({"number": cur, "title": m.group(2).strip(), "heading": ln[2:].strip(), "line": i})
            continue
        if cur is None:
            continue
        for r in STEP_REF.finditer(ln):
            nums = [int(x) for x in r.groups() if x]
            if not any(n > cur for n in nums):
                continue
            ref = {"line": i, "in_step": cur, "ref": r.group(0)}
            if reason := other_document_reason(ln, r, cur, own_steps, documents):
                other_document_steps.append({**ref, "reason": reason, "line_text": ln.strip()})
            else:
                forward_refs.append(ref)

    readme_facts, readme_lines, readme_fence = readme(path.parent, name, steps, readme_required, dep, dep_config)
    script_steps = script_step_references(path.parent, lines)
    readme_facts["readme_content_in_skill_md"] = readme_content_in_skill_md(lines, in_fence)
    readme_facts["other_header_quotes"] = other_header_quotes(path.parent, dep, dep_config)

    def collect(pattern):
        out = []
        for i, ln in enumerate(lines, 1):
            spans = [(c.start(), c.end()) for c in CODE_SPAN.finditer(ln)]
            for m in pattern.finditer(ln):
                out.append({
                    "line": i,
                    "text": m.group(0),
                    "backticked": any(s <= m.start() and m.end() <= e for s, e in spans),
                    "fenced": in_fence[i - 1],
                    "line_text": ln.strip(),
                    "region": region[i - 1],
                })
        return out

    numbers = [s["number"] for s in steps]
    # The scripts of the skill: under its scripts/ and directly in its directory; a name that starts with __ is none.
    on_disk = sorted({p.name for d in (path.parent / "scripts", path.parent) if d.is_dir() for p in d.glob("*.py")
                      if is_skill_script(p.name)})
    named = {m for m in NAMED_SCRIPT.findall(text) if is_skill_script(m)}

    broken_links = []
    for i, ln in enumerate(lines, 1):
        for m in MD_LINK.finditer(ln):
            target = m.group(1).split("#")[0].replace("\\", "/")
            if target.startswith("{"):
                try:
                    target = dep.PLACEHOLDER_RE.sub(lambda k: dep.lookup(dep_config, k.group(1)), target)
                except dep.Fault:
                    broken_links.append({"line": i, "target": m.group(1)})
                    continue
            found = Path(target) if Path(target).is_absolute() else root / target
            if not found.exists():
                broken_links.append({"line": i, "target": m.group(1)})
    stubs = sorted(p.name for d in (path.parent / "scripts", path.parent) if d.is_dir() for p in d.glob("*.py")
                   if is_stub(p.read_text(encoding="utf-8", errors="replace")))
    # A link that writes the root of its skill group literally, as skill-groups/common/...: it resolves only in a
    # workspace that holds the group at that path.
    literal_links = [{"line": i, "target": m.group(1), "line_text": ln.strip()[:400]}
                     for i, ln in enumerate(lines, 1) for m in MD_LINK.finditer(ln) if not m.group(1).startswith("{")]
    twin_links = twin_literal_links(path.parent)
    readme_facts["unlisted_links"] = unlisted_links(path, lines, dep, dep_config, root)

    return {
        "skill": name,
        "group": group,
        "path": str(path),
        "lines": len(text.splitlines()),
        "template_shape": {
            "frontmatter": frontmatter(text, lines, name),
            "required_headings": required,
            "headings": headings,
            "missing_headings": [h for h in required if h not in headings],
            # Order is judged over the required headings that are present; extra sections may sit between or before them.
            "heading_order_ok": [h for h in headings if h in required]
            == [h for h in required if h in headings],
            "extra_headings": [h for h in headings if h not in required],
            "steps": steps,
            "step_numbers_contiguous_from_0": numbers == list(range(len(numbers))),
            "step_0_is_warmup": bool(steps) and steps[0]["number"] == 0 and "Warmup" in steps[0]["title"],
            "forward_references": forward_refs,
            "other_document_steps": other_document_steps,
            "working_dir": working_dir(lines, secs, region, in_fence),
            "named_data_files": named_data_files(lines, in_fence, tool_names),
            "step_saves": step_saves(lines, in_fence),
            "script_step_references": script_steps,
        },
        "config_shape": {
            "reads_config_yaml": [i for i, ln in enumerate(lines, 1) if CONFIG_YAML.search(ln)],
            "literal_wiki_paths": collect(WIKI_PATH),
            "literal_report_paths": collect(REPORT_PATH),
            "absolute_paths": collect(ABS_PATH),
            "unc_paths": collect(UNC_PATH),
            "literal_github_paths": collect(GITHUB_PATH),
            "literal_group_links": literal_links,
            "twin_literal_group_links": twin_links,
            "placeholders": {
                key: [i for i, ln in enumerate(lines, 1) if key in ln]
                for key in ("{reportDir}", "{llmWikiDir}", "{wikiDir}", "{vaultName}", "{skillGroups")
            },
            # A "Step 0" bullet resolves a key as **`key`**: - or, for two keys in one bullet, **`a`** and **`b`**:.
            "resolves_reportdir": bool(re.search(r"\*\*`reportDir`\*\*(?::| and \*\*`\w+`\*\*:)", text)),
            "resolves_llmwikidir": bool(re.search(r"(?:\*\*`\w+`\*\* and )?\*\*`llmWikiDir`\*\*:", text)),
            "resolves_wikidir": "**`wikiDir`**:" in text,
            "resolves_vaultname": "vaultName`**:" in text,
        },
        "dir_config_shape": scan_dir(path.parent),
        "leftovers": {
            "placeholder_tokens": collect(PLACEHOLDER),
            "old_placeholder_tokens": collect(OLD_PLACEHOLDER),
            "broken_github_links": broken_links,
            # A script of a skill group, such as common/scripts/depends_on.py, or of a different skill, is not missing.
            "scripts_named_but_missing": sorted(n for n in named
                                                if n not in on_disk and n not in group_scripts and n not in other_scripts),
            # A test script is run after a change, never by a step, so SKILL.md does not name it.
            "scripts_on_disk_not_named": sorted(n for n in on_disk if n not in named and not n.startswith("test_")),
            "scripts_that_are_stubs": stubs,
        },
        "readme_shape": readme_facts,
        "terminology": terminology(lines, secs, in_fence, region, template_terms,
                                   heading_names | own_template_headings(path.parent)),
        "dataflow": dataflow(readme_lines, readme_fence, steps, path.parent / "README.md", lines),
        "commands": {"quoted_arguments": quoted_arguments(path.parent)},
    }


def summarize(doc: dict) -> dict:
    """One row per skill for the Scan table - counts only; the facts file holds the detail."""
    shape = doc["template_shape"]
    term = doc["terminology"]
    readme_facts = doc["readme_shape"]
    return {
        "skill": doc["skill"],
        "group": doc["group"],
        "lines": doc["lines"],
        "description_chars": shape["frontmatter"].get("description_chars"),
        "steps": len(shape["steps"]),
        "missing_headings": shape["missing_headings"],
        "heading_order_ok": shape["heading_order_ok"],
        "forward_references": len(shape["forward_references"]),
        "working_dir_lines": len(shape["working_dir"]["configuration_lines"]),
        "dir_names_after_configuration": len(shape["working_dir"]["names_after_configuration"]),
        "config_facts": sum(len(v) for v in doc["config_shape"].values() if isinstance(v, list)),
        "dir_files": len(doc["dir_config_shape"]["files_scanned"]),
        "dir_hardcoded_paths": len(doc["dir_config_shape"]["hardcoded_paths"]),
        "leftovers": sum(len(v) for v in doc["leftovers"].values()),
        "has_glossary": term["has_glossary"],
        "terms": len(term.get("terms", [])),
        "terms_defined_in_configuration": len(term.get("terms_defined_in_configuration", [])),
        "has_readme": readme_facts["has_readme"],
        "readme_missing_headings": readme_facts.get("missing_headings", []),
        "header_quote_not_unchanged": sum(
            e["status"] != "UNCHANGED" for e in readme_facts.get("header_quote", {}).get("entries", [])
        ),
        "readme_content_in_skill_md": len(readme_facts["readme_content_in_skill_md"]["found"]),
        "overview_steps_not_matched": len(readme_facts.get("overview", {}).get("steps_missing", []))
        + len(readme_facts.get("overview", {}).get("items_not_steps", [])),
        "has_dataflow": doc["dataflow"]["has_dataflow"],
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--skill", action="append", required=True, help="skill name; repeat per skill")
    ap.add_argument("--run-number", required=True,
                    help="the Run Number of the run, {yymmdd}.{N}; the facts file is facts.yaml in the Working Dir of the run, "
                         "the Checkpoint Dir checkpoints/check-skill/{yymmdd}.{N}/ under the workspace root")
    ap.add_argument("--template", required=True, help="path to SKILL-tmp.md; its headings are the reference (relative: from the workspace root)")
    ap.add_argument("--readme-template", required=True,
                    help="path to README-tmp.md; its # and ## headings are the reference for README.md")
    ap.add_argument("--depends-on", required=True,
                    help="path to the shared depends_on.py, which reads README.md's header quote")
    ap.add_argument("--config", help="path to the workspace config.yaml, or its directory; default: the config.yaml of the "
                                     "nearest directory, from the current directory up, whose config.yaml has skillGroups")
    args = ap.parse_args()
    if not RUN_NUMBER.fullmatch(args.run_number):
        raise SystemExit(f"--run-number is not a Run Number {{yymmdd}}.{{N}}: {args.run_number}")

    config = find_config(args.config)
    root = config.parent
    groups = load_config(config).get("skillGroups") or {}
    if not groups:
        raise SystemExit(f"{config} has no skillGroups")

    template = workspace_path(args.template, root)
    if not template.is_file():
        raise SystemExit(f"SKILL template was not found: {template}")
    required = required_headings(template)
    if not required:
        raise SystemExit(f"SKILL template defines no top-level heading: {template}")
    # The terms every skill shares, with the definitions the template gives them.
    template_terms = glossary_entries(template.read_text(encoding="utf-8").split("\n"), "TERMINOLOGY")

    readme_template = workspace_path(args.readme_template, root)
    if not readme_template.is_file():
        raise SystemExit(f"README template was not found: {readme_template}")
    readme_required = readme_required_headings(readme_template)
    if not readme_required:
        raise SystemExit(f"README template defines no heading but its title: {readme_template}")
    # The words of every heading of both templates: a name they hold names a section, not a thing.
    heading_names = heading_texts(template) | heading_texts(readme_template)

    depends_on = workspace_path(args.depends_on, root)
    if not depends_on.is_file():
        raise SystemExit(f"depends_on.py was not found: {depends_on}")
    dep = load_depends_on(depends_on)
    dep_config = dep.load_config(config)

    # The scripts every skill can run: the *.py in the scripts/ of each skill group.
    group_scripts = set()
    for group_root in groups.values():
        if group_root:
            group_dir = workspace_path(str(group_root), root) / "scripts"
            if group_dir.is_dir():
                group_scripts |= {p.name for p in group_dir.glob("*.py")}

    # The skills of every skillGroups root, and the scripts in their scripts/.
    skills = all_skills(groups, root)
    other_scripts = skill_scripts(skills)
    # The name of each file of a skill group, a tool or a document that a rule can name but no run writes.
    tool_names = {p.name for group_root in groups.values() if group_root
                  for p in workspace_path(str(group_root), root).rglob("*")
                  if p.is_file() and not SKIP_DIRS & set(p.parts)}

    docs, missing = [], []
    for name in args.skill:
        group, path = find_skill(groups, name, root)
        if path is None:
            missing.append(name)
            continue
        docs.append(scan(path, group, name, required, readme_required, root, dep, dep_config, group_scripts, template_terms,
                         heading_names, other_scripts, tool_names))

    # The names that SKILL-tmp.md defines in any section mean the same in every skill (criterion 1.17).
    template_lines = template.read_text(encoding="utf-8").split("\n")
    skip = {term.lower() for section in NAME_SECTIONS for term in glossary_entries(template_lines, section)}
    for d in docs:
        d["terminology"]["cross_skill_terms"] = cross_skill_terms(d["skill"], Path(d["path"]), skills, skip, root)

    for name in missing:
        print(f"# not found under any skillGroups root: {name}", file=sys.stderr)
    if not docs:
        return 1

    # The Working Dir of the run, a Checkpoint Dir; the skill does not remove it.
    facts_path = root / "checkpoints" / "check-skill" / args.run_number / "facts.yaml"
    facts_path.parent.mkdir(parents=True, exist_ok=True)
    facts_path.write_text(
        yaml.safe_dump_all(docs, sort_keys=False, allow_unicode=True, width=4096),
        encoding="utf-8", newline="\n",
    )

    print(yaml.safe_dump(
        {
            "facts_file": str(facts_path),
            "config": str(config),
            "template": str(template),
            "required_headings": required,
            "readme_template": str(readme_template),
            "readme_required_headings": readme_required,
            "scanned": [summarize(d) for d in docs],
        },
        sort_keys=False, allow_unicode=True, width=4096,
    ), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
