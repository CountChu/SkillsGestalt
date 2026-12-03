#!/usr/bin/env python3
"""The RSDC Checker: what a program can check in an RSDC written for a skill's system, or for an app.

It is shared, in {skillGroups.common}/scripts: gen-rsdc-skill runs it four times, gen-rsdc-app and
imp-app run it on the design pair of an app, and check-rsdc on an RSDC already written. Every check has a number, rules 1 to 43, and check_rsdc.md beside this file gives each
rule with its cause, its exceptions and its examples; test_check_rsdc.py runs those examples. The
arguments choose what one run checks:

  --standard RSDC-Standard.md [--template T --tw-template T-tw]
      Rules 4 and 5: the RSDC template and its twin record the version and the content of the standard.
  --rsdc X-RSDC.md [--skill-name NAME] [--c4 workspace.dsl] [--work-dir DIR]
      The English RSDC alone: rule 6 for its encoding and fences, rules 18 to 30 for its text, rules 31
      to 36 for its Dataflow, rules 37 to 42 for its C4 model, c4/workspace.dsl beside it or the one
      --c4 names, and rule 43 for the stages that each line of the CLI or the HTTP API runs; rule 14 with --skill-name. The exports of the model and the full output of the STE
      check go into the Working Dir that --work-dir names, which keeps them; without it, into
      temp/check_rsdc-<pid>/ under the workspace root, which the run removes.
  --rsdc X-RSDC.md --tw X-RSDC-tw.md [--keep tw-keep-english.md]
      Rules 6 to 13: the twin against the English file.
  --rsdc X-RSDC.md --skill SKILL.md
      Rules 3 and 14 to 17: the SKILL.md that cites the RSDC.
  --forbid NAME, repeated, with any of the three above
      Rule 1: an app's design pair names none of the names.
  --rsdc X-RSDC.md [--tw X-RSDC-tw.md] --record-hash FILE | --verify-hash FILE
      Rule 2, alone: record the SHA-256 of the files, or compare the files with the record.

The shape is read from the template the RSDC's header quote names - > [[RSDC-Skill-System-tmp]], or
> [[RSDC-App-tmp]] for an app's - found in the RSDC's vault or else in {skillGroups.common}, and the
shared sentences' wording from the twin beside it. --template names another template, and
--tw-template another twin; an RSDC whose header quote names none, and --standard, read the template
of gen-rsdc-skill, {skillGroups.common}/skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md. The template owns the shape - the title, the heading level of a
chapter, a section and a subsection, which chapters and sections there are, in what order, and which a
system may leave out - and this script holds no second copy of it. The fixed tables and sentences it matches,
and the sections it finds by their titles, must appear in the template, or it stops
with exit status 2: a template and a checker that disagree would fail every RSDC written to
the template.

Every check prints one line, [PASS], [FAIL] or [WARN], that opens with "rule N:"; under a [FAIL] or
a [WARN] come the lines of the RSDC that caused it, and a [FAIL] line ends with the fix after a colon.
A warning never fails the run; it marks something only a reader can settle.

A relative path is read from the workspace root: the directory --workspace names, or else the nearest
directory, from the current directory up, whose config.yaml has skillGroups; with no such directory,
from the current directory. The output is UTF-8, so a Windows console or pipe can take the twin's
Chinese.

Exit status: 0 no check failed; 1 a check failed; 2 the command is malformed, a file cannot
be read, or, with --standard, the standard gives no version in its header quote, or a template
records no version, does not link the standard, or records no fingerprint after a link to a
file of the standard.
"""
from __future__ import annotations

import argparse
import html
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

# {skillGroups.common}: the parent of this script's scripts/, where the shared depends_on.py is
# kept, and under which every RSDC template is kept.
COMMON = Path(__file__).resolve().parents[1]
TEMPLATE = COMMON / 'skills' / 'gen-rsdc-skill' / 'assets' / 'RSDC-Skill-System-tmp.md'
OPTIONAL_MARK = '> **Optional.**'
# A placeholder of the template, {UPPER_SNAKE}.
# The capitals keep it apart from a variable such as {skillGroups.common}, which a document keeps.
PLACEHOLDER_RE = re.compile(r'\{(?!PLACEHOLDER\})[A-Z][A-Z0-9_]+\}')
# A placeholder in the retired form, ___UPPER_SNAKE___: a failure wherever it stands, fenced or not.
OLD_PLACEHOLDER_RE = re.compile(r'___[A-Z0-9_]+___')
# The script that converts each placeholder in the retired form to {UPPER_SNAKE}, in a file and its twin.
PLACEHOLDERS_PY = COMMON / 'scripts' / 'placeholders.py'
# The STE check of the asd-ste skill, which the RSDC Standard's "Write the RSDC in STE" asks of an RSDC.
ASD_STE = COMMON / 'skills' / 'asd-ste'
CHECK_STE = ASD_STE / 'scripts' / 'check_ste.py'
STE_ARGS = ('--dict', ASD_STE / 'references' / 'ste-dictionary.json',
            '--custom', ASD_STE / 'references' / 'ste-custom.md',
            '--spelling', COMMON / 'references' / 'us-spelling.json')
# An RSDC not in STE is a failure since Task 141, once every RSDC of the project was in STE; False makes it a warning.
STE_FAILS = True
# The script that renumbers the citations of an RSDC's sections, and adds the heading to a § citation that
# gives a number alone.
RENUMBER_PY = COMMON / 'scripts' / 'renumber_rsdc.py'

# The shape, which load_shape() reads from the RSDC template: the chapter headings, each
# chapter's sections in order, the ones a system may never leave out, and the Dataflow's parts.
CHAPTERS: list[str] = []
SECTION_ORDER: dict[int, list[str]] = {}
REQUIRED: dict[int, list[str]] = {}
DATAFLOW_PARTS: list[str] = []
INSTRUCTIONS: set[str] = set()
KEPT: set[str] = set()
# A link to the standard, which a document keeps: > [[RSDC-Standard]], with or without the record
# depends_on.py writes after it.
WIKILINK_RE = re.compile(r'>\s*\[\[[^\]]+\]\](?:\s+`[^`]*`)*')
# The header note of an RSDC in STE, which the document keeps as the template has it: the STE statement, and
# the Technical words line, which the document gives its own words on.
STE_NOTE_RE = re.compile(r'>\s*(?:This file is in ASD-STE100 Simplified Technical English \(STE\), Issue 9\.'
                         r'|本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。'
                         r'|Technical words:.*|技術用字：.*)')
# The two links of the header quote of a file in STE. The STE check of the RSDC asks for them, as a warning while the
# RSDCs of the project are not in STE yet; the links to the standard that an RSDC must keep are the others.
STE_LINK_RE = re.compile(r'>\s*\[\[(?:ASD-STE100_ISSUE9\.pdf|ste-custom)\]\].*')
# The heading levels of a chapter, a section and a subsection, which load_shape() also reads from
# the template. The title is always the first heading, at level 1, whatever the chapters' level.
CHAPTER_LEVEL, SECTION_LEVEL, SUB_LEVEL = 1, 2, 3

# The title, which load_shape() also reads from the template: its first line, a placeholder
# standing for any name.
TITLE = ''
TITLE_RE = re.compile(r'^# ')
TW_SUFFIX = '（繁體中文）'
# A bullet in the form the template gave up for the App template's: marked *, or with a colon
# where the template ends a bold name with a dash, "- **Name** — what it is".
OLD_BULLET_RE = re.compile(r'^\s*(?:\*\s|-\s+\*\*[^*\n]+\*\*(?:, the (?:program|module|script) `[^`]+`'
                           r'|，(?:程式|模組) `[^`]+`)?\s*[:：])')

# The fixed tables and sentences this script matches; load_shape() confirms the template has them.
EXCEPTION_LABELS = ['Ending with nothing written', 'Stopping midway', 'Re-entering midway']
ORDER_SENTENCE = 'No stage reads what a later stage writes.'
# The Dataflow's read/write table, and the three types of data its Type column gives, as data-types.md
# beside the standard defines them.
RW_HEADER = '| Data | Type | Written by | Made from | Read by |'
DATA_TYPES = ('external input', 'one-run data', 'record')
# The paragraphs of the Data Read/Write Rules that name the data of a defect the table shows: one for a
# record with more than one writer, one for data with no source.
ONE_WRITER = '**A defect by the one-writer rule.**'
HAS_SOURCE = '**A defect by the has-a-source rule.**'
VERIFY_HEADER = '| Claim | Rule | Proven by | Performed by |'
GOALS_HEADER = '| Goal | Carried by |'
# The sections the checks find by their titles: a template that renamed one would let every check of it
# pass unseen, so load_shape() confirms the template carries each.
NAMED_SECTIONS = ['System Context', 'Dataflow', 'Containers', 'Components', 'Core Component Responsibilities']

FENCE_RE = re.compile(r'^\s*(```|~~~)')
HEADING_RE = re.compile(r'^(#{1,6})\s+(.*?)\s*$')
CHAPTER_RE = re.compile(r'^(?:\*\*)?(\d)\.\s')
SECTION_RE = re.compile(r'^(?:\*\*)?(\d)\.(\d+)\s+(.+?)(?:\*\*)?$')
BOLD_TEXT_RE = re.compile(r'^\*\*(.+?)\*\*$')
# A heading by its number alone, at whatever level: 2 or 2. opens chapter 2, 2.3 opens section 2.3,
# and 2.3.1 is a part of section 2.3. A chapter is read only at level 1 or 2, where an RSDC puts it,
# so that a numbered list item written as a deep heading does not open one.
NUM_CHAPTER_RE = re.compile(r'^(?:\*\*)?([1-4])\.?\s+\S')
NUM_SECTION_RE = re.compile(r'^(?:\*\*)?([1-4])\.(\d+)(?:\.\d+)*\.?\s+\S')
# What chapter 1 names of the code, outside inline code: a URL path, a file name, a command-line flag.
URL_PATH_RE = re.compile(r'(?:\b(?:GET|POST|PUT|PATCH|DELETE)\s+)?(?<![\w.~/:])/[A-Za-z_][\w\-.{}:]*(?:/[\w\-.{}:]*)*')
FILE_NAME_RE = re.compile(r'(?<![\w./-])[\w\-]+\.(?:py|js|mjs|ts|json|ya?ml|toml|md|html?|css|sh|ps1|bat|txt|csv|sql|ini|cfg|xml|db)\b')
FLAG_RE = re.compile(r'(?<![\w\-—–])--?[A-Za-z][\w\-]*')
LINK_TARGET_RE = re.compile(r'\]\([^)]*\)')
CODE_RE = re.compile(r'`[^`]*`')
# A bare section citation such as 2.4, (2.6) or 2.10: not part of a longer number, a version, a
# path, a § citation of another document, or a value such as 2.5px. Only chapter 2 has a tenth
# section, so 3.10, a Python version, stays a value.
CITE_RE = re.compile(r'(?<![A-Za-z0-9_.§−\-+/#])([1-4])\.([1-9]|(?<=2\.)1[0-2])(?!\d|\.\d|[A-Za-z])')
# A chapter cited by number: chapter 2, Chapter 3, chapters 1 and 2.
CHAPTER_CITE_RE = re.compile(r'\b[Cc]hapters?\s+[1-4](?:\s*(?:,|and|or|to)\s*[1-4])*\b')
SKILL_CITE_RE = re.compile(r'§\s?([1-9])\.(\d+)(?:\s*\*([^*]+)\*)?')
EXTERNAL_BEFORE_RE = re.compile(r'(\.md`?|〉|》)\s*$')
LINK_RE = re.compile(r'\]\(([^)\s]+)\)')
EDGE_RE = re.compile(r'<-->|<==>|-\.->|-\.-|==>|-->|---|~~~|--[ox](?=\s)')  # ~~~ is invisible, yet counted
LINKSTYLE_RE = re.compile(r'^\s*linkStyle\s+([\d,\s]+?)\s+\S')
# A view of the C4 model as `structurizr export -f mermaid` writes it: a subgraph whose title gives the
# kind of the view - subgraph diagram ["System Context View: InvFinSight"] - and each element's name in
# bold, then its kind: [Person], [Software System], [Container: Node.js] or [Component: server.js].
EXPORT_TITLE_RE = re.compile(r'^\s*subgraph\s+diagram\s+\["(.*)"\]\s*$')
EXPORT_KIND_RE = re.compile(r'^(System Context|Container|Component|Dynamic|Deployment) View: (.*)$')
EXPORT_NODE_RE = re.compile(r"font-weight: bold'>(.*?)</div><div[^>]*>\[(Person|Software System|Container|Component)\b")
# A view the text names: the view `Components-kernel`.
VIEW_NAME_RE = re.compile(r'\b[Vv]iew:?\s+`([^`]+)`')
CJK = '㐀-䶿一-鿿'
GLUED_RE = re.compile(rf'[A-Za-z0-9][{CJK}]|[{CJK}][A-Za-z0-9]')


class Report:
    def __init__(self) -> None:
        self.passed = self.failed = self.warned = 0

    def ok(self, what: str) -> None:
        self.passed += 1
        print(f'[PASS] {what}')

    def fail(self, what: str, details: list[str] | None = None) -> None:
        self.failed += 1
        print(f'[FAIL] {what}')
        for d in details or []:
            print(f'         {d}')

    def warn(self, what: str, details: list[str] | None = None) -> None:
        self.warned += 1
        print(f'[WARN] {what}')
        for d in details or []:
            print(f'         {d}')

    def check(self, cond: bool, what: str, details: list[str] | None = None, fix: str | None = None) -> None:
        """[PASS] what, or [FAIL] what, with the fix after a colon when one is given."""
        if cond:
            self.ok(what)
        else:
            self.fail(f'{what}: {fix}' if fix else what, details)


class Doc:
    """A Markdown file, split into lines, with its fenced blocks and headings located."""

    def __init__(self, path: Path) -> None:
        raw = path.read_bytes()
        self.path = path
        self.bom = raw.startswith(b'\xef\xbb\xbf')
        # a CRLF line ending reads as LF, so that every comparison sees the text alone
        self.crlf = b'\r\n' in raw
        self.lines = raw.decode('utf-8-sig').replace('\r\n', '\n').split('\n')
        self.fence = [False] * len(self.lines)
        self.blocks: list[tuple[int, int]] = []
        self.heads: list[tuple[int, int, str]] = []
        self.unclosed = None
        start = None
        for i, line in enumerate(self.lines):
            if FENCE_RE.match(line):
                self.fence[i] = True
                if start is None:
                    start = i
                else:
                    self.blocks.append((start, i))
                    start = None
                continue
            if start is not None:
                self.fence[i] = True
                continue
            m = HEADING_RE.match(line)
            if m:
                self.heads.append((i, len(m.group(1)), m.group(2)))
        self.unclosed = start
        self.head_at = {i: (lvl, txt) for i, lvl, txt in self.heads}

    def block_text(self, block: tuple[int, int]) -> str:
        return '\n'.join(self.lines[block[0]:block[1] + 1])

    def prose(self, i: int) -> str | None:
        """The line with inline code removed, or None for a fence or heading line."""
        if self.fence[i] or i in self.head_at:
            return None
        return CODE_RE.sub(' ', self.lines[i])

    def sections(self) -> dict[tuple[int, int], tuple[int, str]]:
        out = {}
        for i, lvl, txt in self.heads:
            m = SECTION_RE.match(txt) if lvl == SECTION_LEVEL else None
            if m:
                out[(int(m.group(1)), int(m.group(2)))] = (i, m.group(3))
        return out

    def span(self, start: int, stop_levels: tuple[int, ...]) -> range:
        """Lines after heading `start` up to the next heading of one of `stop_levels`."""
        end = len(self.lines)
        for i, lvl, _ in self.heads:
            if i > start and lvl in stop_levels:
                end = i
                break
        return range(start + 1, end)

    def section_keys(self) -> list[str]:
        """For every line, the text of the latest heading above it, down to the subsection level."""
        keys, cur = [], '(top)'
        for i in range(len(self.lines)):
            h = self.head_at.get(i)
            if h and h[0] <= SUB_LEVEL:
                cur = h[1][:-len(TW_SUFFIX)] if h[0] == 1 and h[1].endswith(TW_SUFFIX) else h[1]
            keys.append(cur)
        return keys


def upto(level: int) -> tuple[int, ...]:
    """The heading levels that end a part opened at `level`: that level, and every one above it."""
    return tuple(range(1, level + 1))


def bare_link(line: str) -> str:
    """A line with the record after its link left out: > [[DFD]]  `2026-10-10`  `1a2b3c4d5e6f` gives > [[DFD]]."""
    return re.sub(r'(?:\s+`[^`]*`)+\s*$', '', line.strip())


def strip_bold(s: str) -> str:
    m = BOLD_TEXT_RE.match(s.strip())
    return m.group(1) if m else s.strip()


def table_rows(doc: Doc, header_line: int) -> list[list[str]]:
    rows = []
    for i in range(header_line + 2, len(doc.lines)):
        s = doc.lines[i].strip()
        if not s.startswith('|'):
            break
        rows.append(split_cells(s))
    return rows


def split_cells(row: str) -> list[str]:
    cells = re.split(r'(?<!\\)\|', row.strip())
    return [c.strip() for c in cells[1:-1]]


def find_line(doc: Doc, lines: range, text: str, startswith: bool = True) -> int | None:
    for i in lines:
        s = doc.lines[i].strip()
        if (s.startswith(text) if startswith else text in s):
            return i
    return None


def links_to(doc: Doc, name: str) -> list[str]:
    """Every line outside a fence that links to the file `name`, whatever path or anchor the link adds."""
    return [f'line {i + 1}: {line.strip()[:90]}' for i, line in enumerate(doc.lines) if not doc.fence[i]
            and any(t.split('#')[0].rsplit('/', 1)[-1] == name for t in LINK_RE.findall(line))]


def mermaid_edges(text: str) -> int:
    n = 0
    for line in text.split('\n'):
        s = line.strip()
        if not s or s.startswith(('%%', 'linkStyle', 'classDef', 'class ', 'style ', 'subgraph',
                                  'end', 'flowchart', 'graph', 'direction')):
            continue
        n += len(EDGE_RE.findall(s))
    return n


def linkstyle_indices(text: str) -> list[tuple[list[int], str]]:
    out = []
    for line in text.split('\n'):
        m = LINKSTYLE_RE.match(line)
        if m:
            out.append(([int(x) for x in re.split(r'[,\s]+', m.group(1)) if x], line))
    return out


def node_labels(text: str) -> list[str]:
    labels = []
    for pat in (r'\[/"?(.*?)"?/\]', r'\[\("?(.*?)"?\)\]', r'\(\["?(.*?)"?\]\)', r'\{\{"?(.*?)"?\}\}',
                r'\[\["?(.*?)"?\]\]', r'\["(.*?)"\]'):
        labels += [m.group(1).strip() for m in re.finditer(pat, text)]
    # The flag shape of one-run data, ID>"label"]: the id must follow a line start or a space,
    # so the > of an arrow such as --> is never read as one.
    labels += [m.group(1).strip() for m in re.finditer(r'(?:^|\s)[A-Za-z_]\w*>"(.*?)"\]', text, re.M)]
    return labels


def strip_md(s: str) -> str:
    """Text with the marks of bold, italics and inline code left out."""
    return re.sub(r'[*`]', '', s).strip()


def name_key(name: str) -> str:
    """A name as the checks compare it: in lower case, without a leading The, A or An, its spaces single -
    so the request of the read/write table is The request of Artifact Types, and The reader is Reader."""
    s = re.sub(r'\s+', ' ', strip_md(name)).strip().rstrip('.:：,;').lower()
    return re.sub(r'^(?:the|a|an)\s+', '', s)


def spec_terms(doc: Doc, sections: dict) -> set[str]:
    """The names Terminology and Artifact Types define - every bold name in the two sections, the name of
    a group of inputs included - each by its name_key()."""
    terms: set[str] = set()
    for (c, s), (i, t) in sections.items():
        if c == 2 and (t == 'Terminology' or t.startswith('Artifact Types')):
            for j in doc.span(i, upto(SECTION_LEVEL)):
                p = doc.prose(j)
                if p is not None:
                    terms |= {name_key(m.group(1)) for m in re.finditer(r'\*\*([^*]+?)\*\*', p)}
    return terms


def listed_stages(doc: Doc, dataflow: int) -> list[str]:
    """The stages the Dataflow lists as it opens, before its first part, each as - **Stage** what it does."""
    body = doc.span(dataflow, upto(SECTION_LEVEL))
    first_part = next((i for i, lvl, _ in doc.heads if lvl == SUB_LEVEL and i in body), body.stop)
    return [m.group(1).strip() for j in range(body.start, first_part) if not doc.fence[j]
            for m in [re.match(r'^[*-]\s+\*\*(.+?)\*\*', doc.lines[j])] if m]


def exported_views(doc: Doc, lines: range) -> list[tuple[tuple[int, int], str | None, str]]:
    """Every mermaid diagram in `lines`, with the kind of view it is an export of - System Context,
    Container, Component, Dynamic or Deployment, or None for a diagram that no export wrote - and the
    name its title gives after the kind: the software system's, for a System Context view."""
    out = []
    for b in doc.blocks:
        if b[0] not in lines or 'mermaid' not in doc.lines[b[0]]:
            continue
        title = next((m.group(1) for m in map(EXPORT_TITLE_RE.match, doc.lines[b[0]:b[1]]) if m), None)
        kind = EXPORT_KIND_RE.match(title) if title is not None else None
        out.append((b, kind.group(1) if kind else None, kind.group(2).strip() if kind else ''))
    return out


def export_names(text: str) -> list[tuple[str, str]]:
    """The name and the kind of every element an exported view draws: ('The reader', 'Person')."""
    return [(html.unescape(re.sub(r'<[^>]+>', ' ', n)).strip(), kind) for n, kind in EXPORT_NODE_RE.findall(text)]


def names_in(cell: str) -> list[str]:
    """The names a cell of the read/write table gives, split at its commas; a dash, or nothing, gives none."""
    cell = strip_md(cell)
    return [] if cell in ('', '—', '–', '-') else [n.strip() for n in cell.split(',') if n.strip()]


@dataclass
class RwRow:
    """A row of the read/write table: a role that changes an external input by hand, written in
    brackets in Written by, is in by_hand and not in writers."""
    line: int
    data: str
    kind: str
    writers: list[str]
    by_hand: list[str]
    made_from: list[str]
    readers: list[str]


# --------------------------------------------------------------------------- the template

def load_shape(template: Doc) -> list[str]:
    """Read the shape from the RSDC template, and return what the template lacks of the fixed
    tables and sentences this script matches."""
    global CHAPTERS, SECTION_ORDER, REQUIRED, DATAFLOW_PARTS, INSTRUCTIONS, KEPT
    global CHAPTER_LEVEL, SECTION_LEVEL, SUB_LEVEL, TITLE, TITLE_RE
    TITLE = template.lines[0].strip() if template.lines else ''
    TITLE_RE = re.compile('^' + '.+'.join(re.escape(part) for part in PLACEHOLDER_RE.split(TITLE)) + '$')
    CHAPTERS, SECTION_ORDER, REQUIRED, DATAFLOW_PARTS = [], {}, {}, []
    CHAPTER_LEVEL = next((lvl for _, lvl, t in template.heads if CHAPTER_RE.match(t)), CHAPTER_LEVEL)
    SECTION_LEVEL = next((lvl for _, lvl, t in template.heads if SECTION_RE.match(t)), SECTION_LEVEL)
    SUB_LEVEL = SECTION_LEVEL + 1
    chapter, dataflow = 0, None
    for i, lvl, txt in template.heads[1:]:
        if lvl == CHAPTER_LEVEL and CHAPTER_RE.match(txt):
            chapter = int(CHAPTER_RE.match(txt).group(1))
            CHAPTERS.append('#' * CHAPTER_LEVEL + ' ' + txt)
            SECTION_ORDER[chapter], REQUIRED[chapter] = [], []
        elif lvl == SECTION_LEVEL:
            m = SECTION_RE.match(txt)
            if not m or chapter not in SECTION_ORDER:
                continue
            title = m.group(3)
            SECTION_ORDER[chapter].append(title)
            # a section the template marks Optional opens with that instruction
            first = next((l.strip() for l in template.lines[i + 1:] if l.strip()), '')
            if not first.startswith(OPTIONAL_MARK):
                REQUIRED[chapter].append(title)
            if title == 'Dataflow':
                dataflow = i
    if dataflow is not None:
        DATAFLOW_PARTS = [strip_bold(t) for j, lvl, t in template.heads
                          if lvl == SUB_LEVEL and j in template.span(dataflow, upto(SECTION_LEVEL))]
    # a > line is an instruction to delete, except a link to the standard and the STE header note, which the
    # document keeps
    quotes = {l.strip() for l in template.lines if l.startswith('>') and l.strip() != '>'}
    KEPT = {q for q in quotes if WIKILINK_RE.fullmatch(q) and not STE_LINK_RE.fullmatch(q)}
    INSTRUCTIONS = {q for q in quotes - KEPT if not (STE_NOTE_RE.fullmatch(q) or STE_LINK_RE.fullmatch(q))}
    text = '\n'.join(template.lines)
    wanted = [ORDER_SENTENCE, RW_HEADER, ONE_WRITER, HAS_SOURCE, VERIFY_HEADER, GOALS_HEADER] + \
        [f'**{x}**' for x in EXCEPTION_LABELS]
    carried = {t for titles in SECTION_ORDER.values() for t in titles}
    return [w for w in wanted if w not in text] + \
        [f'a section titled {t}' for t in NAMED_SECTIONS if t not in carried] + \
        ([] if CHAPTERS else ['every chapter heading'])


# --------------------------------------------------------------------------- the English RSDC

def old_bullets(doc: Doc) -> list[str]:
    """The bullets after the metadata still in the form the template gave up."""
    first = next((i for i, lvl, _ in doc.heads[1:] if lvl == CHAPTER_LEVEL), len(doc.lines))
    return [f'line {i + 1}: {doc.lines[i].strip()[:70]}' for i in range(first, len(doc.lines))
            if not doc.fence[i] and OLD_BULLET_RE.match(doc.lines[i])]


def old_placeholders(doc: Doc) -> list[str]:
    """Each line holding a placeholder in the retired form, with the placeholders it holds."""
    return [f'{doc.path.name} line {i + 1}: ' + ', '.join(sorted(set(OLD_PLACEHOLDER_RE.findall(l))))
            for i, l in enumerate(doc.lines) if OLD_PLACEHOLDER_RE.search(l)]


def check_rsdc(doc: Doc, rep: Report, skill_name: str | None, template: Path, c4: Path | None = None) -> None:
    lines = doc.lines
    left = [f'line {i + 1}: ' + ', '.join(sorted(set(PLACEHOLDER_RE.findall(l))))
            for i, l in enumerate(lines) if PLACEHOLDER_RE.search(l)]
    rep.check(not left, 'rule 18: no placeholder of the template is left', left,
              fix='replace each placeholder with the text that it stands for')
    old = old_placeholders(doc)
    rep.check(not old, 'rule 6: no placeholder in the retired form ___X___',
              [f'convert them: python {PLACEHOLDERS_PY.as_posix()} convert {doc.path}'] + old,
              fix='convert each one to the form {UPPER_SNAKE}')
    told = [f'line {i + 1}: {l.strip()[:90]}' for i, l in enumerate(lines)
            if l.strip() in INSTRUCTIONS or l.strip().startswith(OPTIONAL_MARK)]
    rep.check(not told, 'rule 18: no instruction line of the template is left', told,
              fix='delete each instruction line of the template, after you do what it tells')
    # a link is kept whatever record follows it: the document may have recorded the standard anew
    gone = sorted(q for q in KEPT if bare_link(q) not in {bare_link(l) for l in lines})
    rep.check(not gone, 'rule 19: the links to the standard are kept', gone,
              fix='put each link back into the header quote, as the template gives it')
    # the twin words what the RSDC shares with its template from the template's twin, found by this link
    name = template.stem
    rep.check(name in header_notes(doc.path), f'rule 19: the header quote links the template it was written from, [[{name}]]',
              [f'add > [[{name}]] directly below > [[data-types]], above the two STE links, then record it: '
               f'depends_on.py record <the RSDC> --target "[[{name}]]"'],
              fix=f'add the link [[{name}]] to the header quote, and record it')
    rep.check(not doc.bom, 'rule 6: UTF-8 without a byte-order mark', fix='save the file as UTF-8 without a byte-order mark')
    rep.check(doc.unclosed is None, 'rule 6: every fenced block is closed',
              [f'line {doc.unclosed + 1}: a fence opens and never closes'] if doc.unclosed is not None else None,
              fix='close the fence')

    first = doc.heads[0] if doc.heads else None
    rep.check(first is not None and first[0] == 0 and first[1] == 1 and TITLE_RE.match(lines[0]) is not None,
              f'rule 20: line 1 is the title: {TITLE}',
              [f'line {first[0] + 1}: {first[2]}'] if first else ['no heading'],
              fix='write the title of the template on line 1, with the name of the system')
    # the twin is for a reviewer: the RSDC itself never points to it
    twin = doc.path.stem + '-tw.md'
    rep.check(not links_to(doc, twin), f'rule 20: no line links to the twin, {twin}', links_to(doc, twin),
              fix='remove each link to the twin')

    got = ['#' * CHAPTER_LEVEL + ' ' + t for _, lvl, t in doc.heads[1:] if lvl == CHAPTER_LEVEL]
    rep.check(got == CHAPTERS, 'rule 21: the four chapter headings, verbatim and in order',
              [f'found: {g}' for g in got if g not in CHAPTERS] + [f'missing: {c}' for c in CHAPTERS if c not in got],
              fix='copy the four chapter headings of the template, in its sequence')

    # sections: numbering, required ones, order, and the ones a skill's system has nothing to put in
    chapter, numbering, titles = 0, [], {c: [] for c in SECTION_ORDER}
    for i, lvl, txt in doc.heads[1:]:
        if lvl == CHAPTER_LEVEL:
            m = CHAPTER_RE.match(txt)
            chapter = int(m.group(1)) if m else 0
            expected = 1
        elif lvl == SECTION_LEVEL:
            m = SECTION_RE.match(txt)
            if not m:
                numbering.append(f'line {i + 1}: not "{"#" * SECTION_LEVEL} N.M Title": {txt}')
                continue
            c, s = int(m.group(1)), int(m.group(2))
            if c != chapter or s != expected:
                numbering.append(f'line {i + 1}: {c}.{s} where {chapter}.{expected} was due')
            expected = s + 1
            if c in titles:
                titles[c].append(m.group(3))
    rep.check(not numbering, 'rule 21: sections are numbered N.M within their chapter, from 1, with no gap', numbering,
              fix=f'number the sections again - {RENUMBER_PY.name} renumbers them and their citations')

    missing = [f'{c}: {t}' for c, req in REQUIRED.items() for t in req
               if not any(x == t or x.startswith(t + ' ') for x in titles[c])]
    rep.check(not missing, 'rule 22: every section the template does not mark Optional is present', missing,
              fix='add each section, with the title that the template gives it')

    order_problems, unknown = [], []
    for c, have in titles.items():
        known = [t for t in have if t in SECTION_ORDER[c]]
        unknown += [f'{c}: {t}' for t in have if t not in SECTION_ORDER[c]]
        if known != [t for t in SECTION_ORDER[c] if t in known]:
            order_problems.append(f'chapter {c}: {", ".join(known)}')
    rep.check(not order_problems, "rule 22: sections follow the template's order", order_problems,
              fix="move the sections into the template's sequence")
    if unknown:
        rep.warn('rule 22: sections the template does not carry - keep them only if the standard asks for them',
                 unknown)
    # the sections of the standard's Design that a skill's system has nothing to put in - unless the
    # template carries them, as an app's does
    for title, why in (('Directory Structure', "where the programs sit is the skill's to say"),
                       ('Presentation Form', "a person uses no control of the system's own")):
        if any(title in carried for carried in SECTION_ORDER.values()):
            continue
        found = [f'{c}: {t}' for c, have in titles.items() for t in have if t == title]
        rep.check(not found, f'rule 22: no {title} section: {why}', found, fix='remove the section')

    blank_before = [f'line {i + 1}: {t}' for i, _, t in doc.heads if i > 0 and lines[i - 1].strip()]
    if blank_before:
        rep.warn('rule 23: headings with no blank line before them', blank_before)
    old = old_bullets(doc)
    if old:
        rep.warn('rule 23: bullets in the old form - the template writes "- **Name** — what it is", '
                 'never "* " or a colon after the name', old)

    sections = doc.sections()
    terms = spec_terms(doc, sections)
    check_forward(doc, rep, sections)
    check_requirements(doc, rep)
    check_context(doc, rep, sections, terms)
    stages = check_dataflow(doc, rep, sections, terms)
    check_link_styles(doc, rep)
    check_views(doc, rep, sections)
    check_c4(doc, rep, sections, c4 or doc.path.parent / 'c4' / 'workspace.dsl')
    check_goals(doc, rep, sections)
    check_tables(doc, rep, sections, stages)
    check_runs(doc, rep, sections, stages)

    if skill_name:
        hits = [f'line {i + 1}: {l.strip()[:100]}' for i, l in enumerate(lines)
                if re.search(re.escape(skill_name), l, re.IGNORECASE)]
        rep.check(not hits, f'rule 14: the RSDC never names the skill "{skill_name}"', hits,
                  fix='remove each name, and tell what the system itself does')

    if stages:
        df_line = next((i for (c, s), (i, t) in sections.items() if t == 'Dataflow'), None)
        if df_line is not None:
            early = []
            for i in range(df_line):
                p = doc.prose(i)
                if p is None:
                    continue
                for st in stages:
                    if re.search(rf'(?<![\w-]){re.escape(st)}(?![\w-])', p):
                        early.append(f'line {i + 1}: {st}')
            if early:
                rep.warn('rule 25: stage names used before the Dataflow names them - a forward reference unless the '
                         'word is used in another sense', early)


def numbered(doc: Doc) -> tuple[list[tuple[int, int]], set[tuple[int, int]]]:
    """For every line, the chapter and section it is in, read from the numbers of the headings at any
    level; and the chapters and sections that a heading opens. (0, 0) is above chapter 1."""
    cur, at, known = (0, 0), [], set()
    for i in range(len(doc.lines)):
        h = doc.head_at.get(i)
        if h:
            lvl, txt = h
            m3 = NUM_SECTION_RE.match(txt)
            m2 = NUM_CHAPTER_RE.match(txt) if lvl <= 2 and not m3 else None
            if m3:
                cur = (int(m3.group(1)), int(m3.group(2)))
            elif m2:
                cur = (int(m2.group(1)), 0)
            if m2 or m3:
                known.add(cur)
        at.append(cur)
    return at, known


def check_requirements(doc: Doc, rep: Report) -> None:
    """What chapter 1 names of the code: a warning, since only a reader can tell a name the problem
    needs from one that tells how the system does its work."""
    at, _ = numbered(doc)
    hits = []
    for i, line in enumerate(doc.lines):
        if at[i][0] != 1 or doc.fence[i] or i in doc.head_at:
            continue
        found = [f'inline code {c}' for c in CODE_RE.findall(line)]
        rest = LINK_TARGET_RE.sub(']', CODE_RE.sub(' ', line))
        found += [f'URL path {m.group(0)}' for m in URL_PATH_RE.finditer(rest)]
        found += [f'file name {m.group(0)}' for m in FILE_NAME_RE.finditer(rest)]
        found += [f'flag {m.group(0)}' for m in FLAG_RE.finditer(rest)]
        if found:
            hits.append(f'line {i + 1}: ' + ', '.join(found))
    if hits:
        rep.warn('rule 24: chapter 1 names the code - inline code, a URL path, a file name or a flag; '
                 'chapter 1 must not tell how the system does its work', hits)
    else:
        rep.ok('rule 24: chapter 1 names no inline code, URL path, file name or flag')


def check_forward(doc: Doc, rep: Report, sections: dict) -> None:
    # the chapter and section of each line come from the numbers of the headings, not from their
    # levels, so that an RSDC whose headings are not in the template's form is still read
    at, known = numbered(doc)
    forward, own, unknown = [], [], []
    for i, line in enumerate(doc.lines):
        cur = at[i]
        if i in doc.head_at:
            continue
        p = doc.prose(i)
        if p is None:
            continue
        for m in CITE_RE.finditer(p):
            ref = (int(m.group(1)), int(m.group(2)))
            where = f'line {i + 1}: in {cur[0]}.{cur[1]}, cites {ref[0]}.{ref[1]}: {line.strip()[:90]}'
            if ref not in known and ref not in sections:
                unknown.append(where)
            elif ref > cur:
                forward.append(where)
            elif ref == cur:
                own.append(where)
        for m in CHAPTER_CITE_RE.finditer(p):
            later = [n for n in map(int, re.findall(r'[1-4]', m.group(0))) if n > cur[0]]
            if later:
                forward.append(f'line {i + 1}: in {cur[0]}.{cur[1]}, cites chapter {later[0]}: {line.strip()[:90]}')
    rep.check(not forward, 'rule 25: no forward reference: every citation is of a chapter or section numbered before it',
              forward, fix='cite only a chapter or a section before this one, or move the text after what it cites')
    if own:
        rep.warn('rule 25: sections that cite themselves', own)
    if unknown:
        rep.warn('rule 25: numbers that read as citations of sections that do not exist', unknown)


def check_context(doc: Doc, rep: Report, sections: dict, terms: set[str]) -> None:
    """The System Context: the model's System Context view, exported, its every person and external system
    named as Terminology or Artifact Types names it - two names for one thing leave a reader unable to
    tell that they are one."""
    sc = next(((i, t) for (c, s), (i, t) in sections.items() if t == 'System Context'), None)
    if sc is None:
        return
    views = exported_views(doc, doc.span(sc[0], upto(SECTION_LEVEL)))
    ok = len(views) == 1 and views[0][1] == 'System Context'
    rep.check(ok, 'rule 26: the System Context embeds the System Context view of the C4 model, as '
              '`structurizr export -f mermaid` writes it - a diagram drawn or edited by hand drifts from the code',
              [f'diagram at line {b[0] + 1}: ' + (f'the export of a {k} view' if k else 'no export wrote it')
               for b, k, _ in views] or ['no mermaid diagram'],
              fix='embed the System Context view of the C4 model, as the export writes it')
    if not ok:
        return
    block, _, system = views[0]
    # the system itself is in the view too, by the name the view's title gives
    odd = [f'{kind}: {name}' for name, kind in export_names(doc.block_text(block))
           if kind in ('Person', 'Software System') and name != system and name_key(name) not in terms]
    rep.check(not odd, 'rule 26: every person and every external system of the System Context view is named as Terminology '
              'or Artifact Types names it - settle each other name with the user, then change the model or those '
              'sections', odd, fix='name each one as Terminology or Artifact Types names it')


# Where the exports of the C4 model go: c4-export/<RSDC name>/ in the Working Dir of the caller, set by main.
EXPORT_DIR: Path | None = None


def check_ste(doc: Doc, rep: Report, out: Path | None) -> None:
    """The RSDC in STE, as the RSDC Standard's "Write the RSDC in STE" asks: check_ste.py --ste gives PASS.
    The verdict and each [FAIL] line come here, the number of word warnings with them; the full output goes
    to out, when there is one."""
    import subprocess
    what = 'rule 27: the RSDC is in STE (the RSDC Standard: Write the RSDC in STE): check_ste.py --ste gives PASS'
    if not CHECK_STE.is_file():
        rep.warn(what + ' - not checked', [f'no {CHECK_STE}'])
        return
    cmd = [sys.executable, str(CHECK_STE), '--ste', str(doc.path), *map(str, STE_ARGS)]
    run = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
    text = run.stdout + run.stderr
    saved = []
    if out is not None:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding='utf-8', newline='\n')
        saved = [f'the full output: {out}']
    if run.returncode not in (0, 1):
        rep.warn(what + ' - not checked', [f'check_ste.py ended with {run.returncode}'] + text.strip().splitlines()[-3:])
        return
    if run.returncode == 0:
        rep.ok(what)
        return
    fails = [l.strip()[:150] for l in text.splitlines() if l.startswith('[FAIL]')]
    words = sum(int(m.group(1)) for m in re.finditer(r'^\[WARN\] (?:unapproved word|not in the dictionary) x(\d+)', text, re.M))
    details = fails + [f'{words} word warnings: unapproved words and words outside the STE dictionary'] + saved
    (rep.fail if STE_FAILS else rep.warn)(what + (': correct the RSDC for each [FAIL] line of check_ste.py' if STE_FAILS else ''),
                                          details)


def export_dir(kind: str) -> Path:
    """An empty directory for one export, mermaid or json: an export of an earlier run of the same RSDC goes."""
    import shutil
    d = (EXPORT_DIR or Path.cwd() / 'c4-export') / kind
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)
    return d


def views_export(dsl: Path) -> tuple[dict[str, list[str]] | None, str]:
    """Every view of a workspace.dsl, by its key, as `structurizr export -format mermaid` writes it now,
    each line without its trailing space, or why there is none."""
    import shutil
    import subprocess
    exe = shutil.which('structurizr')
    if exe is None:
        return None, 'no structurizr command on this computer'
    out = export_dir('mermaid')
    r = subprocess.run([exe, 'export', '-workspace', str(dsl), '-format', 'mermaid', '-output', str(out)],
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    found = sorted(out.glob('structurizr-*.mmd'))
    if r.returncode != 0 or not found:
        last = [l for l in (r.stderr or r.stdout).splitlines() if l.strip()][-1:]
        return None, f'structurizr export ended with {r.returncode}' + (f': {last[0].strip()}' if last else '')
    return {f.stem[len('structurizr-'):]: [l.rstrip() for l in f.read_text(encoding='utf-8').splitlines()]
            for f in found}, ''


def check_dataflow(doc: Doc, rep: Report, sections: dict, terms: set[str]) -> list[str]:
    df = next(((i, t) for (c, s), (i, t) in sections.items() if t == 'Dataflow'), None)
    if df is None:
        return []
    body = doc.span(df[0], upto(SECTION_LEVEL))
    h4 = [(i, t) for i, lvl, t in doc.heads if lvl == SUB_LEVEL and i in body]
    names = [strip_bold(t) for _, t in h4]
    # the inside of a stage is the Design's: a rule about it is said in words, never shown here
    rep.check(names == DATAFLOW_PARTS,
              f'rule 31: the Dataflow has its {len(DATAFLOW_PARTS)} parts, in order, and no other: ' + ', '.join(DATAFLOW_PARTS),
              [f'found: {", ".join(names) or "no subsection"}'] +
              [f'{n}: what happens inside a stage belongs to the Execution Flow, and a rule about it is said in words'
               for n in names if n.startswith('Inside ')],
              fix='give the Dataflow the parts of the template, in its sequence, and no other')
    part_at = {strip_bold(t): i for i, t in h4}

    stages = listed_stages(doc, df[0])
    rep.check(bool(stages), 'rule 31: the Dataflow lists its stages as it opens, each as - **Stage** what it does',
              fix='open the Dataflow with its stages, one bullet for each')
    drawn = [f'diagram at line {b[0] + 1}' for b in doc.blocks if b[0] in body and 'mermaid' in doc.lines[b[0]]]
    rep.check(not drawn, 'rule 31: the Dataflow draws no diagram - its read/write table is the one place that says who '
              'writes and who reads each piece of data, and a second copy drifts from it', drawn,
              fix='remove the diagram from the Dataflow')
    # the table is found by its header anywhere in the Dataflow, not by its part's name - a name looked up
    # would let a renamed part skip every check of the table without a failure
    hdr = next((i for i in body if not doc.fence[i] and doc.lines[i].strip() == RW_HEADER), None)
    rep.check(hdr is not None, f'rule 31: the Dataflow holds its read/write table, {RW_HEADER}',
              fix='give the Dataflow the read/write table of the template, with this header')
    if hdr is not None:
        check_rw_table(doc, rep, hdr, stages, terms, body)

    if 'Order Imposed by the Data' in part_at:
        obody = doc.span(part_at['Order Imposed by the Data'], upto(SUB_LEVEL))
        rep.check(find_line(doc, obody, ORDER_SENTENCE, startswith=False) is not None,
                  f'rule 35: the order part states: {ORDER_SENTENCE}',
                  fix='write this sentence in Order Imposed by the Data')
    if 'Exception Paths' in part_at:
        ebody = doc.span(part_at['Exception Paths'], upto(SUB_LEVEL))
        absent = [lab for lab in EXCEPTION_LABELS if find_line(doc, ebody, f'**{lab}**', startswith=False) is None]
        rep.check(not absent, 'rule 35: the exception paths are ' + ', '.join(EXCEPTION_LABELS), absent,
                  fix='give each exception path in bold, as the template gives it')
    return stages


def rw_rows(doc: Doc, hdr: int) -> tuple[list[RwRow], list[str]]:
    """The rows of the read/write table whose header is at `hdr`, and each row that has not five cells."""
    rows, malformed = [], []
    for i in range(hdr + 2, len(doc.lines)):
        s = doc.lines[i].strip()
        if not s.startswith('|'):
            break
        cells = split_cells(s)
        if len(cells) != 5:
            malformed.append(f'line {i + 1}: {len(cells)} cells: {s[:80]}')
            continue
        data, kind, wrote, made, read = cells
        # a role that changes an external input by hand is in brackets
        rows.append(RwRow(i, strip_md(data), strip_md(kind).lower(), names_in(re.sub(r'\([^)]*\)', '', wrote)),
                          [n for g in re.findall(r'\(([^)]*)\)', wrote) for n in names_in(g)],
                          names_in(made), names_in(read)))
    return rows, malformed


def check_rw_table(doc: Doc, rep: Report, hdr: int, stages: list[str], terms: set[str], body: range) -> None:
    """The read/write table, as the standard's Dataflow reads it: who writes and who reads each piece of
    data, its type, and the two defects of data-types.md."""
    rows, malformed = rw_rows(doc, hdr)
    rep.check(bool(rows) and not malformed, 'rule 32: the read/write table has a row of five cells for each piece of data',
              malformed or ['no row'], fix='give each piece of data one row of five cells')
    at = {name_key(r.data): r for r in rows}
    staged = {name_key(s) for s in stages}

    def where(r: RwRow) -> str:
        return f'line {r.line + 1}: {r.data}'

    def reads(name: str, r: RwRow) -> bool:
        return name_key(name) in {name_key(x) for x in r.readers}

    kinds = [f'{where(r)}: {r.kind}' for r in rows if r.kind not in DATA_TYPES]
    rep.check(not kinds, f'rule 32: every Type is {", ".join(DATA_TYPES[:-1])} or {DATA_TYPES[-1]}', kinds,
              fix='write one of these types in each Type cell')
    known = staged | terms
    unknown = [f'{where(r)}: {n}' for r in rows for n in r.writers + r.by_hand + r.readers
               if name_key(n) not in known]
    rep.check(not unknown, 'rule 32: every name in Written by and Read by is a stage the Dataflow lists, or a role '
              'Terminology or Artifact Types defines', unknown,
              fix='write the name of a stage, or of a role that Terminology or Artifact Types gives')
    undefined = [where(r) for r in rows if name_key(r.data) not in terms]
    rep.check(not undefined, 'rule 32: every Data is named as Terminology or Artifact Types defines it', undefined,
              fix='name each piece of data as Terminology or Artifact Types names it')
    written = [f'{where(r)}: written by {", ".join(r.writers)}' for r in rows if r.kind == 'external input' and r.writers]
    rep.check(not written, 'rule 33: no stage writes an external input - a role that changes one by hand is in brackets', written,
              fix='remove the stage from Written by, or make the data one-run data or a record')
    not_record = [f'{where(r)}: {r.kind}, made from {", ".join(r.made_from)}'
                  for r in rows if r.kind != 'record' and r.made_from]
    rep.check(not not_record, 'rule 33: only a record has a Made from', not_record,
              fix='remove the Made from, or make the data a record')
    no_row = [f'{where(r)}: {m}' for r in rows for m in r.made_from if name_key(m) not in at]
    rep.check(not no_row, 'rule 33: every piece of data a Made from names is a row of the table', no_row,
              fix='add a row for each piece of data that a Made from names')
    unread = [f'{where(r)}: made from {m}, which its writer {w} does not read' for r in rows if r.kind == 'record'
              for m in r.made_from if name_key(m) in at for w in r.writers if not reads(w, at[name_key(m)])]
    rep.check(not unread, 'rule 33: the writer of a record reads every piece of data its Made from names - otherwise the '
              'record has a source that the table does not show', unread,
              fix='add the writer to Read by of each piece of data that the record is made from')
    named = {name_key(n) for r in rows for n in r.writers + r.by_hand + r.readers}
    idle = [s for s in stages if name_key(s) not in named]
    rep.check(not idle, 'rule 32: every stage the Dataflow lists is in the table - the table is the one place that says '
              'what each stage reads and writes', idle,
              fix='add each stage to the rows of the data that it reads or writes')

    # the two defects: a record whose writer after the first does not read it, so that a rerun of one
    # writer erases the other's result; and data a stage reads that nothing makes
    many = [(r.data, f'{where(r)}: written by {", ".join(r.writers)}; ' + ', '.join(late) + ' does not read it')
            for r in rows if r.kind == 'record'
            for late in [[w for w in r.writers[1:] if not reads(w, r)]] if late]
    no_source = [(r.data, f'{where(r)}: read by {", ".join(readers)}, and nothing writes it')
                 for r in rows if r.kind != 'external input' and not r.writers and not r.by_hand
                 for readers in [[x for x in r.readers if name_key(x) in staged]] if readers]
    check_defect(doc, rep, body, ONE_WRITER, many, 'a record with more than one writer',
                 'no record has more than one writer, unless each writer after the first also reads it')
    check_defect(doc, rep, body, HAS_SOURCE, no_source, 'data with no source',
                 'every piece of data a stage reads is an external input, or one that a stage or a role writes')


def check_defect(doc: Doc, rep: Report, body: range, label: str, found: list[tuple[str, str]], what: str,
                 none: str) -> None:
    """A defect the table shows is the system's, and the RSDC says so: the Data Read/Write Rules keep the
    template's paragraph for it, which names its data. A defect it names is a warning, one it does not
    name a failure, and the paragraph with no defect to name a failure too."""
    start = find_line(doc, body, label)
    end = next((j for j in range(start, body.stop) if not doc.lines[j].strip()), body.stop) if start is not None else 0
    para = '\n'.join(doc.lines[start:end]).lower() if start is not None else ''
    if not found:
        rep.check(start is None, f'rule 34: in the read/write table, {none}, and the Data Read/Write Rules keep no '
                  f'paragraph {label}',
                  [f'line {start + 1}: {label} names a defect the table does not show'] if start is not None else None,
                  fix='remove the paragraph, or correct the table')
        return
    told = [d for name, d in found if start is not None and name.lower() in para]
    hidden = [d for name, d in found if start is None or name.lower() not in para]
    if hidden:
        rep.fail(f'rule 34: the read/write table shows {what}, and the Data Read/Write Rules do not name it under {label}: '
                 'correct the table, or name each piece of data in that paragraph of the template', hidden)
    if told:
        rep.warn(f'rule 34: the read/write table shows {what}, named under {label} - a defect of the system, which the '
                 'RSDC states', told)


def check_link_styles(doc: Doc, rep: Report) -> None:
    """Every mermaid diagram, the exported views included: the linkStyle indices exist."""
    bad = []
    for b in doc.blocks:
        if 'mermaid' not in doc.lines[b[0]]:
            continue
        text = doc.block_text(b)
        n = mermaid_edges(text)
        for idx, line in linkstyle_indices(text):
            over = [x for x in idx if x >= n]
            if over:
                bad.append(f'diagram at line {b[0] + 1}: {n} edges, but linkStyle names {over}')
    rep.check(not bad, 'rule 36: every linkStyle index names an edge that exists', bad,
              fix='remove each index that has no edge, or correct it')


def check_views(doc: Doc, rep: Report, sections: dict) -> None:
    """The Containers and the Components embed the model's views as exported, and every component Core
    Component Responsibilities breaks down names a view the Components embed."""
    def section(title: str) -> range | None:
        s = next((i for (c, n), (i, t) in sections.items() if t == title), None)
        return doc.span(s, upto(SECTION_LEVEL)) if s is not None else None

    containers, components, ccr = section('Containers'), section('Components'), section('Core Component Responsibilities')
    if containers is not None:
        views = exported_views(doc, containers)
        rep.check(len(views) == 1 and views[0][1] == 'Container',
                  'rule 37: the Containers embed the Container view of the C4 model, as `structurizr export -f mermaid` writes it',
                  [f'diagram at line {b[0] + 1}: ' + (f'the export of a {k} view' if k else 'no export wrote it')
                   for b, k, _ in views] or ['no mermaid diagram'],
                  fix='embed the Container view of the C4 model, as the export writes it')
    embedded: list[str] = []
    if components is not None:
        problems = []
        subs = [(i, t) for i, lvl, t in doc.heads if lvl == SUB_LEVEL and i in components]
        for i, t in subs:
            part = doc.span(i, upto(SUB_LEVEL))
            named = [v for j in part if not doc.fence[j] for v in VIEW_NAME_RE.findall(doc.lines[j])]
            views = exported_views(doc, part)
            if not named:
                problems.append(f'line {i + 1}: {t}: names no view, as The view `Components-x`.')
            embedded += named
            if len(views) != 1 or views[0][1] != 'Component':
                problems.append(f'line {i + 1}: {t}: ' + ('; '.join(f'diagram at line {b[0] + 1}: ' +
                                (f'the export of a {k} view' if k else 'no export wrote it') for b, k, _ in views)
                                or 'no mermaid diagram'))
        rep.check(bool(subs) and not problems, 'rule 37: each subsection of the Components names its view and embeds that '
                  'Component view, as `structurizr export -f mermaid` writes it',
                  problems or ['no subsection: one for each container that has components'],
                  fix='give each subsection the name of its view, and the export of that Component view')
    if ccr is not None and components is not None:
        # a component's bullet runs to the next bullet, blank line or heading
        problems = []
        for i in ccr:
            m = re.match(r'^[*-]\s+\*\*(.+?)\*\*', doc.lines[i])
            if not m or doc.fence[i]:
                continue
            end = next((j for j in range(i + 1, ccr.stop) if not doc.lines[j].strip() or
                        re.match(r'^[*-]\s', doc.lines[j]) or j in doc.head_at), ccr.stop)
            named = [v for j in range(i, end) for v in VIEW_NAME_RE.findall(doc.lines[j])]
            if not named:
                problems.append(f'line {i + 1}: {m.group(1)}: names no view')
            problems += [f'line {i + 1}: {m.group(1)}: the view `{v}`, which the Components do not embed'
                         for v in named if v not in embedded]
        rep.check(not problems, 'rule 37: every component of the Core Component Responsibilities names the view of the '
                  'Components that draws it', problems,
                  fix='name, in each component, the view of the Components that draws it')


def model_export(dsl: Path) -> tuple[dict | None, str]:
    """The C4 model of a workspace.dsl, as `structurizr export -format json` writes it, or why there is none."""
    import json
    import shutil
    import subprocess
    exe = shutil.which('structurizr')
    if exe is None:
        return None, 'no structurizr command on this computer'
    out = export_dir('json')
    r = subprocess.run([exe, 'export', '-workspace', str(dsl), '-format', 'json', '-output', str(out)],
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    found = sorted(out.glob('*.json'))
    if r.returncode != 0 or not found:
        last = [l for l in (r.stderr or r.stdout).splitlines() if l.strip()][-1:]
        return None, f'structurizr export ended with {r.returncode}' + (f': {last[0].strip()}' if last else '')
    try:
        return json.loads(found[0].read_text(encoding='utf-8')), ''
    except (OSError, ValueError) as e:
        return None, f'the export cannot be read: {e}'


def check_c4(doc: Doc, rep: Report, sections: dict, dsl: Path) -> None:
    """The RSDC against its C4 model, c4/workspace.dsl, by the files of each component: Core Component
    Responsibilities and the model have the same components, each view the Components and the components
    name is a Component view of the model that draws the component, and each dynamic view of the
    Execution Flow is one of the model."""
    if not dsl.is_file():
        rep.warn('rule 42: no C4 model beside the RSDC - the comparison with c4/workspace.dsl is skipped', [str(dsl)])
        return
    model, why = model_export(dsl)
    if model is None:
        rep.warn(f'rule 42: the C4 model cannot be read - the comparison with {dsl.name} is skipped', [why])
        return

    def files_of(text: str) -> frozenset[str]:
        return frozenset(f.strip() for f in text.split(',') if f.strip())

    comps = {k['id']: (k['name'], files_of(k.get('properties', {}).get('source', '')))
             for ss in model.get('model', {}).get('softwareSystems', [])
             for c in ss.get('containers', []) for k in c.get('components', [])}
    views = model.get('views', {})
    cviews = {v['key']: {e['id'] for e in v.get('elements', [])} for v in views.get('componentViews', [])}
    dviews = {v['key'] for v in views.get('dynamicViews', [])}
    if comps and not any(f for _, f in comps.values()):
        rep.warn(f'rule 42: the components of {dsl.name} name no file - it was drawn before c4 gave each element the '
                 'property source: run /c4 again; the comparison by files is skipped', [str(dsl)])
        return

    def section(title: str) -> range | None:
        i = next((i for (c, n), (i, t) in sections.items() if t == title), None)
        return doc.span(i, upto(SECTION_LEVEL)) if i is not None else None

    ccr = section('Core Component Responsibilities')
    mine = []  # (line, name, files, views)
    texts: dict[int, str] = {}  # the text of each bullet, by its line
    if ccr is not None:
        for i in ccr:
            m = re.match(r'^[*-]\s+\*\*(.+?)\*\*(.*)$', doc.lines[i])
            if not m or doc.fence[i]:
                continue
            end = next((j for j in range(i + 1, ccr.stop) if not doc.lines[j].strip() or
                        re.match(r'^[*-]\s', doc.lines[j]) or j in doc.head_at), ccr.stop)
            head = m.group(2).split(' — ')[0]
            files = frozenset(re.findall(r'`([^`]+)`', head))
            named = [v for j in range(i, end) for v in VIEW_NAME_RE.findall(doc.lines[j])]
            mine.append((i, m.group(1), files, named))
            texts[i] = ' '.join(doc.lines[j] for j in range(i, end))
        problems, matched = [], {}
        for i, name, files, _ in mine:
            same = [k for k, (_, f) in comps.items() if f == files]
            if not files:
                problems.append(f'line {i + 1}: {name}: names no file, as the file `src/x.py`')
            elif same:
                matched[i] = same[0]
            else:
                near = [f'{n} ({", ".join(sorted(f))})' for n, f in comps.values() if f & files]
                problems.append(f'line {i + 1}: {name} ({", ".join(sorted(files))}): ' +
                                (f'{dsl.name} gives these files as {"; ".join(near)}' if near else
                                 f'no component of {dsl.name} has these files as its source'))
        rep.check(bool(mine) and not problems, f'rule 38: every component of the Core Component Responsibilities is a component '
                  f'of {dsl.name} with the same files', problems or ['no component in the Core Component Responsibilities'],
                  fix='give each component the files that its source property gives in the model, or correct the model')
        theirs = [f'{n} ({", ".join(sorted(f))})' for k, (n, f) in comps.items()
                  if f and not any(f == files for _, _, files, _ in mine)]
        rep.check(not theirs, f'rule 38: every component of {dsl.name} is a component of the Core Component Responsibilities, '
                  'by its files', theirs,
                  fix='break down each component in the Core Component Responsibilities, with its files, or correct the model')
        problems = []
        for i, name, _, named in mine:
            for v in named:
                if v not in cviews:
                    problems.append(f'line {i + 1}: {name}: the view `{v}` is not a Component view of {dsl.name}')
                elif i in matched and matched[i] not in cviews[v]:
                    problems.append(f'line {i + 1}: {name}: the view `{v}` of {dsl.name} does not draw it')
        components = section('Components')
        if components is not None:
            for j in components:
                if doc.fence[j]:
                    continue
                problems += [f'line {j + 1}: the view `{v}` is not a Component view of {dsl.name}'
                             for v in VIEW_NAME_RE.findall(doc.lines[j]) if v not in cviews]
        rep.check(not problems, f'rule 39: every view the Components and the Core Component Responsibilities name is a '
                  f'Component view of {dsl.name} that draws the component', problems,
                  fix='name only a Component view of the model, one that draws the component')

    flow = section('Execution Flow')
    if flow is not None:
        rows = [j for j in flow if doc.lines[j].lstrip().startswith('|') and not doc.fence[j]]
        named = [(j, v) for j in rows[2:] for v in re.findall(r'`([^`]+)`', split_cells(doc.lines[j])[-1])]
        missing = [f'line {j + 1}: `{v}`' for j, v in named if v not in dviews]
        rep.check(not missing, f'rule 39: every dynamic view of the Execution Flow is a dynamic view of {dsl.name}', missing,
                  fix='name only a dynamic view of the model, or add the view to the model')

    check_c4_views(doc, rep, section, dsl)
    if ccr is not None:
        check_c4_relationships(doc, rep, sections, model, dsl, mine, matched, texts)


def check_c4_views(doc: Doc, rep: Report, section, dsl: Path) -> None:
    """Every diagram the System Context, the Containers and the Components embed is, line for line, the
    view of the C4 model that `structurizr export -format mermaid` writes now: a diagram exported before
    the model last changed is a second copy that no longer says what the model says."""
    exported, why = views_export(dsl)
    if exported is None:
        rep.warn(f'rule 42: the views of {dsl.name} cannot be exported - the embedded diagrams are not compared', [why])
        return
    wanted: list[tuple[tuple[int, int], str]] = []  # (block, view key)
    for title, key in (('System Context', 'SystemContext'), ('Containers', 'Containers')):
        body = section(title)
        if body is not None:
            wanted += [(b, key) for b, _, _ in exported_views(doc, body)]
    components = section('Components')
    if components is not None:
        for i, lvl, t in doc.heads:
            if lvl != SUB_LEVEL or i not in components:
                continue
            part = doc.span(i, upto(SUB_LEVEL))
            keys = [v for j in part if not doc.fence[j] for v in VIEW_NAME_RE.findall(doc.lines[j])]
            if keys:
                wanted += [(b, keys[0]) for b, _, _ in exported_views(doc, part)]
    problems = []
    for b, key in wanted:
        have = [l.rstrip() for l in doc.lines[b[0] + 1:b[1]]]
        if key not in exported:
            problems.append(f'diagram at line {b[0] + 1}: {dsl.name} exports no view `{key}`')
            continue
        now = exported[key]
        if have != now:
            k = next((k for k in range(max(len(have), len(now)))
                      if k >= len(have) or k >= len(now) or have[k] != now[k]), 0)
            problems.append(f'line {b[0] + 2 + k}: the view `{key}` differs from what {dsl.name} exports now, '
                            f'from its line {k + 1} - export the view again and embed it')
    rep.check(bool(wanted) and not problems, f'rule 40: every embedded diagram is the view {dsl.name} exports now, '
              'as `structurizr export -format mermaid` writes it', problems or ['no embedded view to compare'],
              fix='export each view again, and embed it')


def check_c4_relationships(doc: Doc, rep: Report, sections: dict, model: dict, dsl: Path,
                           mine: list, matched: dict, texts: dict) -> None:
    """The read/write table against the relationships of the C4 model, by name: each external input or
    record the table names is an element of the model with the same name, and a stage reads or writes it
    when a component that performs the stage has a relationship with it - in either direction, since a
    verb phrase is free text; a component performs the stages its bullet of Core Component
    Responsibilities names, but for a stage it performs only part of. One-run data, and a stage no
    component performs whole, are not compared."""
    df = next(((i, t) for (c, s), (i, t) in sections.items() if t == 'Dataflow'), None)
    if df is None:
        return
    body = doc.span(df[0], upto(SECTION_LEVEL))
    hdr = next((i for i in body if not doc.fence[i] and doc.lines[i].strip() == RW_HEADER), None)
    if hdr is None:
        return
    rows, _ = rw_rows(doc, hdr)
    stages = [strip_bold(st) for st in listed_stages(doc, df[0])]
    # the stages each matched component performs, from its bullet; a bullet that says it performs only
    # part of a stage - the first part of Compile - is not held to that stage's reads and writes, which
    # the rest of the stage, done outside the system, may make
    performs: dict[str, set[str]] = {}  # every stage a component takes part in
    whole: dict[str, set[str]] = {}  # the stages it performs whole
    for i, _, _, _ in mine:
        if i in matched:
            text = texts.get(i, '')
            performs[matched[i]] = {st for st in stages if re.search(
                rf'(?<![\w-]){re.escape(st)}(?![\w-])', text, re.IGNORECASE)}
            whole[matched[i]] = {st for st in performs[matched[i]] if not re.search(
                rf'\bpart of {re.escape(st)}(?![\w-])', text, re.IGNORECASE)}
    by_stage: dict[str, set[str]] = {}
    for comp, sts in whole.items():
        for st in sts:
            by_stage.setdefault(name_key(st), set()).add(comp)
    # the elements a record or an external input can be: a container that is not a runtime, an external
    # software system; the people are roles, never data
    elements: dict[str, str] = {}
    for ss in model.get('model', {}).get('softwareSystems', []):
        if ss.get('containers') is None:
            elements[name_key(ss.get('name', ''))] = ss['id']
        for c in ss.get('containers') or []:
            elements[name_key(c.get('name', ''))] = c['id']
    links: set[tuple[str, str]] = set()  # (component, element), either direction
    def rels(e):
        for r in e.get('relationships', []) or []:
            yield r.get('sourceId'), r.get('destinationId')
    every = []
    for p in model.get('model', {}).get('people', []):
        every.append(p)
    for ss in model.get('model', {}).get('softwareSystems', []):
        every.append(ss)
        for c in ss.get('containers') or []:
            every.append(c)
            every += c.get('components') or []
    comp_ids = {k['id'] for ss in model.get('model', {}).get('softwareSystems', [])
                for c in ss.get('containers') or [] for k in c.get('components') or []}
    names = {e['id']: e.get('name', '') for e in every}
    for e in every:
        for a, b in rels(e):
            if a in comp_ids:
                links.add((a, b))
            if b in comp_ids:
                links.add((b, a))
    unmatched, missing, extra = [], [], []
    data_of: dict[str, RwRow] = {}
    for r in rows:
        if r.kind not in ('external input', 'record'):
            continue
        el = elements.get(name_key(r.data))
        if el is None:
            # the copies of rules that the keeper writes in brackets are constants in the programs, which
            # the model does not draw, as the template gives them
            if not (r.kind == 'external input' and any(name_key(n) == 'keeper' for n in r.by_hand)):
                unmatched.append(f'line {r.line + 1}: {r.data}')
            continue
        data_of[el] = r
        for st in dict.fromkeys(r.writers + r.readers):
            comps = by_stage.get(name_key(st))
            if comps and not any((c, el) in links for c in comps):
                missing.append(f'line {r.line + 1}: {r.data}: {st}, which ' +
                               ', '.join(sorted(names[c] for c in comps)) + f' performs, has no relationship with '
                               f'{names[el]} in {dsl.name}')
    for c, el in sorted(links):
        r = data_of.get(el)
        if r is None or c not in performs:
            continue
        touching = {name_key(st) for st in r.writers + r.readers}
        if not any(name_key(st) in touching for st in performs[c]):
            extra.append(f'{names[c]} -> {names[el]}: {dsl.name} relates them, and no stage {names[c]} performs '
                         f'reads or writes {r.data} in the read/write table (line {r.line + 1})')
    if unmatched:
        rep.warn(f'rule 41: external inputs and records of the read/write table that no element of {dsl.name} is named as - '
                 'settle the names with the user, as the System Context does', unmatched)
    rep.check(not missing, f'rule 41: every read and write of the read/write table is a relationship of {dsl.name}, '
              'between a component that performs the stage and the data', missing,
              fix='add the relationship to the model, or correct the table')
    rep.check(not extra, f'rule 41: every relationship of {dsl.name} between a component and an external input or a record '
              'is a read or a write of the read/write table, by a stage the component performs', extra,
              fix='add the read or the write to the table, or remove the relationship from the model')


def check_goals(doc: Doc, rep: Report, sections: dict) -> None:
    goals_sec = sections.get((1, 4))
    if goals_sec is None:
        return
    goals = []
    for i in doc.span(goals_sec[0], upto(SECTION_LEVEL)):
        m = re.match(r'^[*-]\s+\*\*(.+?)\*\*\s*(?:[:：]|—)', doc.lines[i])
        if m:
            goals.append(m.group(1).strip())
    inv = next(((i, t) for (c, s), (i, t) in sections.items() if t == 'Invariants'), None)
    if inv is None:
        return
    body = doc.span(inv[0], upto(SECTION_LEVEL))
    hdr = next((i for i in body if re.match(r'^\|\s*Goal\s*\|', doc.lines[i])), None)
    rep.check(hdr is not None, 'rule 28: Invariants ends with the goals table | Goal | ... |',
              fix='end Invariants with the goals table that the template gives')
    if hdr is None:
        return
    rows = [r[0] for r in table_rows(doc, hdr) if r]
    rep.check(sorted(rows) == sorted(goals) and len(rows) == len(goals),
              'rule 28: the goals table has one row for each goal of 1.4, by its name',
              [f'goal with no row: {g}' for g in goals if g not in rows] +
              [f'row with no goal: {r}' for r in rows if r not in goals],
              fix='give each goal of 1.4 one row, with the name that 1.4 gives it')


# an app's 2.9 gives "— runs X", a skill's "— it calculates the results of X", and a list too long for one
# sentence goes on the next line as "These stages are X"
RUNS_RE = re.compile(r'(?:—\s*(?:runs|it calculates the results of)|^\s*These stages are)\s+(.+?)\.?\s*$')


def unknown_stages(text: str, stages: list[str]) -> list[str]:
    """The names in `text`, the X of "runs X", that are not stages: X is "no stage", or stages joined by commas,
    "and" or "or", each perhaps in quotes and perhaps followed by a condition; a part that opens with a small letter,
    such as "when ..." or "with `refresh=1`", is a condition."""
    text = text.replace('"', '').strip()
    if text.lower() == 'no stage':
        return []
    names = sorted(map(str.lower, stages), key=len, reverse=True)
    bad = []
    for part in text.split(','):
        part = re.sub(r'^\s*(?:and|or)\s+', '', part.strip())
        while part:
            if not part[0].isupper():
                break  # a condition
            hit = next((n for n in names if part.lower().startswith(n)
                        and not re.match(r'[\w-]', part[len(n):len(n) + 1])), None)
            if hit is None:
                bad.append(re.split(r'\s+(?:and|or|when|if|with)\s+', part)[0])
                break
            part = part[len(hit):].strip()
            m = re.match(r'(?:and|or)\s+', part)
            if not m:
                break  # the end, or a condition after the stage
            part = part[m.end():]
    return bad


def check_runs(doc: Doc, rep: Report, sections: dict, stages: list[str]) -> None:
    """Each "— runs X", "— it calculates the results of X" or "These stages are X" line of the section CLI or
    HTTP API of chapter 2, else of 2.9, names stages that the Dataflow lists, or "no stage"."""
    # the interface section: by its title, CLI for a skill and HTTP API for an app, wherever chapter 2 puts it;
    # an RSDC whose template gave neither title, at 2.9
    sec = next(((i, s) for (c, n), (i, s) in sections.items() if c == 2 and s in ('CLI', 'HTTP API')),
               sections.get((2, 9)))
    if sec is None or not stages:
        return
    found = []
    for i in doc.span(sec[0], upto(SECTION_LEVEL)):
        if doc.fence[i]:
            continue
        m = RUNS_RE.search(doc.lines[i])
        if m:
            found += [f'line {i + 1}: {name}' for name in unknown_stages(m.group(1), [strip_bold(s) for s in stages])]
    rep.check(not found, 'rule 43: each stage that a "runs", "it calculates the results of" or "These stages are" line of the CLI or the HTTP API names is a stage of the Dataflow, or "no stage"', found,
              fix='give the name of the stage as the Dataflow lists it, or correct the Dataflow')


def check_tables(doc: Doc, rep: Report, sections: dict, stages: list[str]) -> None:
    vo = next(((i, t) for (c, s), (i, t) in sections.items() if t == 'Verification Obligations'), None)
    if vo is not None and find_line(doc, doc.span(vo[0], upto(SECTION_LEVEL)), VERIFY_HEADER) is None:
        rep.warn(f'rule 30: Verification Obligations has no table {VERIFY_HEADER}')
    # an app is reached through its HTTP API and has no CLI: its components come from Core Component
    # Responsibilities alone
    cli = next(((i, t) for (c, s), (i, t) in sections.items() if t == 'CLI'), None)
    cli_body, progs = [], []
    if cli is not None:
        cli_body = doc.span(cli[0], upto(SECTION_LEVEL))
        # every program is a Python script a caller runs from the command line
        invocations = [(i, m.group(1)) for i in cli_body
                       for m in [re.match(r'^\s*[*-]\s+\*\*Invocation\*\*\s*(?:[:：]|—)\s*`([^`]+)`', doc.lines[i])] if m]
        not_python = [f'line {i + 1}: {cmd[:80]}' for i, cmd in invocations if not cmd.startswith('python ')]
        if not_python:
            rep.warn('rule 29: invocations that do not run the program as python <program> <arguments>', not_python)
        progs = [m.group(1) for i in cli_body
                 for m in [re.match(r'^[*-]\s+\*\*(.+?)\*\*, the (?:program|module|script)\b', doc.lines[i])] if m]
        if not progs:
            rep.warn('rule 29: CLI names no component as "- **Component Name**, the program `file`"')
    ccr = next(((i, t) for (c, s), (i, t) in sections.items() if t == 'Core Component Responsibilities'), None)
    if ccr is None:
        return
    ccr_body = doc.span(ccr[0], upto(SECTION_LEVEL))
    comps = [m.group(1) for i in ccr_body
             for m in [re.match(r'^[*-]\s+\*\*(.+?)\*\*', doc.lines[i])] if m]
    # the standard's Core Component Responsibilities breaks down every component chapter 2 names,
    # beside the components nothing outside the system calls, which CLI rightly leaves unnamed
    unbroken = [p for p in progs if p not in comps]
    if unbroken:
        rep.warn('rule 29: components CLI names that Core Component Responsibilities does not break down', unbroken)
    if stages:
        # a stage finds the component that performs it in CLI, or in Core Component Responsibilities
        text = '\n'.join(doc.lines[i] for i in [*cli_body, *ccr_body])
        idle = [st for st in map(strip_bold, stages)
                if not re.search(rf'(?<![\w-]){re.escape(st)}(?![\w-])', text, re.IGNORECASE)]
        rep.check(not idle, 'rule 29: every stage of the Dataflow has a component that performs it - one with none '
                  'is an activity nobody implemented', [f'no component performs: {st}' for st in idle],
                  fix='name the component that performs each stage, in CLI or in Core Component Responsibilities')
    if vo is not None:
        # the standard asks Verification Obligations to name every component at least once
        table = '\n'.join(doc.lines[i] for i in doc.span(vo[0], upto(SECTION_LEVEL)) if doc.lines[i].lstrip().startswith('|'))
        unproven = [c for c in comps if c not in table]
        if unproven:
            rep.warn('rule 30: components no row of Verification Obligations names - nothing shows they work', unproven)


# --------------------------------------------------------------------------- the pair

def line_kind(doc: Doc, i: int) -> str:
    if doc.fence[i]:
        return 'fence'
    line = doc.lines[i]
    if not line.strip():
        return 'blank'
    m = HEADING_RE.match(line)
    if m:
        return f'h{len(m.group(1))}'
    s = line.lstrip()
    ind = len(line) - len(s)
    if s.startswith('|'):
        return f'table/{ind}/{len(split_cells(s))}'
    if re.match(r'[*+-]\s', s):
        return f'bullet/{ind}'
    if re.match(r'\d+\.\s', s):
        return f'item/{ind}'
    if s.startswith('>'):
        return 'quote'
    return f'text/{ind}'


def per_section(doc: Doc, pattern: re.Pattern) -> dict[str, Counter]:
    keys, out = doc.section_keys(), {}
    for i, line in enumerate(doc.lines):
        if doc.fence[i] or i in doc.head_at:
            continue
        found = pattern.findall(line) if pattern is not CITE_RE else \
            [f'{m.group(1)}.{m.group(2)}' for m in CITE_RE.finditer(CODE_RE.sub(' ', line))]
        if found:
            out.setdefault(keys[i], Counter()).update(found)
    return out


def flagged_renderings(keep: Path) -> list[str]:
    words, in_list = [], False
    for line in keep.read_text(encoding='utf-8').split('\n'):
        if line.startswith('## '):
            in_list = line.strip() == '## The list'
            continue
        if in_list and line.startswith('|') and not re.match(r'^\|\s*(Term|-)', line):
            cells = split_cells(line)
            if len(cells) >= 3 and cells[2] not in ('—', '-', ''):
                words += [w.strip() for w in re.split(r'[,，]', cells[2]) if w.strip()]
    return words


def defined_terms(en: Doc) -> list[str]:
    """The names Terminology, Artifact Types and Naming and Data Structures define, and the stage names."""
    terms: list[str] = []
    for (c, s), (i, t) in en.sections().items():
        # an RSDC written before the section was renamed calls it Data Structures
        if c == 2 and (t == 'Terminology' or t.startswith('Artifact Types') or t.endswith('Data Structures')):
            for j in en.span(i, upto(SECTION_LEVEL)):
                m = re.match(r'^\s*[*-]\s+\*\*(.+?)\*\*', en.lines[j])
                if m:
                    name = re.sub(r'^(The|A|An)\s+', '', m.group(1).strip()).rstrip('.:：,')
                    if name and not re.search(f'[{CJK}`]', name) and len(name) < 40:
                        terms.append(name)
        if c == 2 and t == 'Dataflow':
            terms += listed_stages(en, i)
    return sorted(set(terms))


def shared_sentences(tmpl_en: Doc, tmpl_tw: Doc) -> dict[str, str]:
    """Each sentence line of the template, with no placeholder, and the line of the template's twin that words it."""
    shared: dict[str, str] = {}
    for j, line in enumerate(tmpl_en.lines):
        t = line.strip()
        if not t or tmpl_en.fence[j] or j in tmpl_en.head_at or t.startswith(('>', '|---')) \
                or PLACEHOLDER_RE.search(t):
            continue
        shared.setdefault(t, tmpl_tw.lines[j].strip())
    return shared


def template_lines(en: Doc, tw: Doc, templates: tuple[Doc, Doc] | None) -> set[int]:
    """The lines of a line-for-line pair that copy a shared sentence of the template, in the twin as the
    template's twin words it: rule 12 does not count their terms, as the template chose those words."""
    if templates is None or len(en.lines) != len(tw.lines) or len(templates[0].lines) != len(templates[1].lines):
        return set()
    shared = shared_sentences(*templates)
    return {i for i, line in enumerate(en.lines)
            if not en.fence[i] and (t := line.strip()) in shared and tw.lines[i].strip() == shared[t]}


def check_shared_wording(en: Doc, tw: Doc, rep: Report, tmpl_en: Doc, tmpl_tw: Doc) -> None:
    """A sentence the English RSDC copies from the template is worded in the twin as the
    template's twin words it, so that every RSDC twin says a shared thing the same way."""
    if len(tmpl_en.lines) != len(tmpl_tw.lines):
        rep.fail(f'rule 11: the template and its twin have as many lines ({len(tmpl_en.lines)} / {len(tmpl_tw.lines)}): '
                 "correct the template's twin line for line, because the shared sentences are found by their line")
        return
    shared = shared_sentences(tmpl_en, tmpl_tw)
    off = [f'line {i + 1}: "{tw.lines[i].strip()[:70]}" - the template\'s twin has "{shared[t][:70]}"'
           for i, line in enumerate(en.lines)
           if not en.fence[i] and (t := line.strip()) in shared and tw.lines[i].strip() != shared[t]]
    if off:
        rep.warn("rule 11: shared sentences the twin words otherwise than the template's twin", off)
    else:
        rep.ok("rule 11: every shared sentence of the twin is worded as the template's twin words it")


def check_pair(en: Doc, tw: Doc, rep: Report, keep: Path | None,
               templates: tuple[Doc, Doc] | None = None) -> None:
    rep.check(not en.bom and not tw.bom, 'rule 6: both files are UTF-8 without a byte-order mark',
              fix='save each file as UTF-8 without a byte-order mark')
    if en.crlf != tw.crlf:
        crlf, lf = (en, tw) if en.crlf else (tw, en)
        rep.warn(f'rule 6: the two files end their lines differently: {crlf.path.name} with CRLF, {lf.path.name} with LF - '
                 'every check here reads CRLF as LF, so make the two match')
    old = old_placeholders(en) + old_placeholders(tw)
    rep.check(not old, 'rule 6: neither file holds a placeholder in the retired form ___X___',
              fix='convert each one to the form {UPPER_SNAKE}', details=[f'convert them: python {PLACEHOLDERS_PY.as_posix()} convert {en.path}'] + old)
    rep.check(tw.unclosed is None, 'rule 6: every fenced block of the twin is closed',
              [f'line {tw.unclosed + 1}: a fence opens and never closes'] if tw.unclosed is not None else None,
              fix='close the fence, as the English file closes it')
    same_count = len(en.lines) == len(tw.lines)
    rep.check(same_count, f'rule 7: the twin has as many lines as the English file ({len(en.lines)} / {len(tw.lines)})',
              fix='translate the English file line for line, with one twin line for each English line')
    if same_count:
        diff = [f'line {i + 1}: {line_kind(en, i)} / {line_kind(tw, i)}'
                for i in range(len(en.lines)) if line_kind(en, i) != line_kind(tw, i)]
        rep.check(not diff, 'rule 7: line for line: each line of the twin is the same kind as the English line', diff,
                  fix='give each twin line the kind of its English line: heading, bullet, table row, quote, fence or text')
        if templates is not None:
            check_shared_wording(en, tw, rep, *templates)

    eh, th = [t for _, _, t in en.heads], [t for _, _, t in tw.heads]
    problems = []
    if len(eh) != len(th):
        problems.append(f'{len(eh)} headings / {len(th)}')
    # an older twin's title may still carry the suffix: it passes, with a warning
    old_title = bool(eh) and bool(th) and th[0] == eh[0] + TW_SUFFIX
    for k, (a, b) in enumerate(zip(eh, th)):
        if k == 0 and old_title:
            continue
        if a != b:
            problems.append(f'{a}  /  {b}')
    rep.check(not problems, 'rule 8: headings are identical, the title included', problems,
              fix='copy each heading of the English file into the twin as it is')
    if old_title:
        rep.warn(f"rule 8: the twin's title still ends in {TW_SUFFIX}: drop it, the title is the English file's", [th[0]])
    old = old_bullets(tw)
    if old:
        rep.warn('rule 13: bullets of the twin in the old form - the template\'s twin writes "- **名稱** —— 說明", '
                 'never "* " or a colon after the name', old)

    ef, tf = [en.block_text(b) for b in en.blocks], [tw.block_text(b) for b in tw.blocks]
    fdiff = [f'block {k + 1} (English line {en.blocks[k][0] + 1})' for k, (a, b) in enumerate(zip(ef, tf)) if a != b]
    if len(ef) != len(tf):
        fdiff.insert(0, f'{len(ef)} blocks / {len(tf)}')
    rep.check(not fdiff, 'rule 9: fenced blocks are byte-identical', fdiff,
              fix='copy each fenced block of the English file into the twin as it is')

    # inline code is counted one way: Chinese can name a thing again where English says "which"
    for label, pattern, one_way in (('inline-code spans', re.compile(r'`[^`]+`'), True),
                                    ('section citations', CITE_RE, False)):
        a, b = per_section(en, pattern), per_section(tw, pattern)
        bad = []
        for key in sorted(set(a) | set(b)):
            ca, cb = a.get(key, Counter()), b.get(key, Counter())
            only_en = ca - cb
            only_tw = Counter({s: n for s, n in cb.items() if s not in ca}) if one_way else cb - ca
            if only_en or only_tw:
                bad.append(f'{key}: English only {dict(only_en)}; twin only {dict(only_tw)}')
        what = (f'every section has each of the {label} of the English section, at least as often, and no other'
                if one_way else f'every section has the same {label} in both files')
        rep.check(not bad, f'rule 9: {what}', bad,
                  fix=f'keep each of the {label} of an English section in its twin section, as it is')

    def targets(doc: Doc, other: str) -> list[str]:
        return [t for i, line in enumerate(doc.lines) if not doc.fence[i]
                for t in LINK_RE.findall(line) if t != other]
    rep.check(targets(en, tw.path.name) == targets(tw, en.path.name),
              'rule 10: link targets match one for one, a link between the two aside',
              fix='give each link of the twin the target of its English link, in the same order')
    between = ([f'English {d}' for d in links_to(en, tw.path.name)] +
               [f'twin {d}' for d in links_to(tw, en.path.name)])
    rep.check(not between, 'rule 10: neither file links to the other', between,
              fix='remove each link between the two files')

    from_template = template_lines(en, tw, templates)
    if keep is not None:
        hits = []
        for w in flagged_renderings(keep):
            for i in range(len(tw.lines)):
                p = tw.prose(i) if i not in from_template else None
                if p is not None and w in p:
                    hits.append(f'line {i + 1}: {w}')
        if hits:
            rep.warn('rule 12: flagged renderings of the keep-English list in the twin\'s prose', hits)
        else:
            rep.ok('rule 12: no flagged rendering of the keep-English list in the twin\'s prose')

    def pattern(form: str) -> re.Pattern:
        # a term written in lower case runs in prose and is capitalized only where a sentence or a
        # bullet opens, which the two languages do in different places: fold its first letter
        head = f'[{form[0].lower()}{form[0].upper()}]' if form[0].islower() else re.escape(form[0])
        return re.compile(rf'(?<![A-Za-z]){head}{re.escape(form[1:])}(?![A-Za-z])')

    def count(doc: Doc, form: str, i: int | None = None) -> int:
        pat, rng = pattern(form), (range(len(doc.lines)) if i is None else [i])
        return sum(len(pat.findall(p)) for j in rng if j not in from_template and (p := doc.prose(j)) is not None)

    fewer = []
    for term in defined_terms(en):
        # compare the form the English prose uses most: "Caller" opens a bullet, "caller" runs in prose
        exact = re.compile(rf'(?<![A-Za-z]){re.escape(term)}(?![A-Za-z])')
        lower = term[0].lower() + term[1:]
        form = lower if sum(len(re.findall(rf'(?<![A-Za-z]){re.escape(lower)}(?![A-Za-z])', p))
                            for i in range(len(en.lines)) if (p := en.prose(i)) is not None) > \
            sum(len(exact.findall(p)) for i in range(len(en.lines)) if (p := en.prose(i)) is not None) else term
        if same_count:   # line for line, so compare each line with its own translation
            fewer += [f'line {i + 1}: {form} ({a} / {b})' for i in range(len(en.lines))
                      if (a := count(en, form, i)) > (b := count(tw, form, i))]
        elif (a := count(en, form)) > (b := count(tw, form)):
            fewer.append(f'{form}: {a} / {b}')
    if fewer:
        rep.warn('rule 12: terms the twin uses less often than the English file (English / twin) - a term rendered in '
                 'Chinese, or the same word in another sense', fewer)
    else:
        rep.ok('rule 12: every term of Terminology, Artifact Types, Naming and Data Structures and the stages is used in the twin '
               'wherever the English file uses it')

    glued, bold = [], []
    for i in range(len(tw.lines)):
        if tw.fence[i] or i in tw.head_at:
            continue
        line = CODE_RE.sub('X', tw.lines[i])
        line = LINK_RE.sub('](L)', line)
        if GLUED_RE.search(line):
            glued.append(f'line {i + 1}: ' + ', '.join(m.group(0) for m in GLUED_RE.finditer(line))[:80])
        for m in re.finditer(r'\*\*([^*\n]+?)\*\*', line):
            a, b, inner = m.start(), m.end(), m.group(1)
            if (b < len(line) and re.match(f'[{CJK}]', line[b]) and re.match(r'[A-Za-z0-9X)]', inner[-1])) or \
               (a > 0 and re.match(f'[{CJK}]', line[a - 1]) and re.match(r'[A-Za-z0-9X(]', inner[0])):
                bold.append(f'line {i + 1}: {line[max(0, a - 4):b + 3]}')
    if glued or bold:
        rep.warn('rule 13: English run into Chinese with no space between them', glued + bold)
    else:
        rep.ok('rule 13: a space separates English from Chinese throughout the twin')


# --------------------------------------------------------------------------- the skill

def forbidden_hits(doc: Doc, names: list[str]) -> list[tuple[str, str]]:
    """(name, line) of each line of doc that names one of names: a whole word, outside a fence and a path (rule 1)."""
    hits = []
    for i, line in enumerate(doc.lines):
        if doc.fence[i]:
            continue
        for n in names:
            if re.search(r'(?<![\w\-/\\.])' + re.escape(n) + r'(?![\w\-/\\])', line, re.IGNORECASE):
                hits.append((n, f'{doc.path.name} line {i + 1}: {line.strip()[:100]}'))
                break
    return hits


def check_forbidden(docs: list[Doc], names: list[str], template: Path, rep: Report) -> None:
    """Rule 1: an app's design pair names neither the skill that wrote it, a skill that runs that one, nor a tool."""
    shown = ', '.join(names)
    if template.stem != 'RSDC-App-tmp':
        rep.warn(f'rule 1: --forbid checks only an app RSDC, whose header quote names RSDC-App-tmp, '
                 f'and this one is written from {template.stem}: the check did not run')
        return
    hits = [h for d in docs for h in forbidden_hits(d, names)]
    if hits:
        found = ', '.join(dict.fromkeys(n for n, _ in hits))
        rep.fail(f'rule 1: the design pair names {found}: remove each name, and tell what the app itself does',
                 [line for _, line in hits])
    else:
        rep.ok(f'rule 1: the design pair names none of {shown}')


def file_hashes(paths: list[Path]) -> dict[str, str]:
    import hashlib
    return {str(p.resolve()): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}


def hash_mode(paths: list[Path], record: str | None, verify: str | None) -> int:
    """Rule 2: record the SHA-256 of each file, or compare each file with the record."""
    rep = Report()
    import json
    if record:
        Path(record).parent.mkdir(parents=True, exist_ok=True)
        Path(record).write_text(json.dumps(file_hashes(paths), indent=1) + '\n', encoding='utf-8', newline='\n')
        rep.ok(f'rule 2: recorded the SHA-256 of {", ".join(p.name for p in paths)} in {Path(record).name}')
    else:
        try:
            old = json.loads(Path(verify).read_text(encoding='utf-8'))
        except (OSError, ValueError) as e:
            print(f'cannot read the record of the hashes {verify}: {e}', file=sys.stderr)
            return 2
        now = file_hashes(paths)
        changed = [Path(k).name for k, v in now.items() if old.get(k) != v]
        missing = [Path(k).name for k in old if k not in now]
        if changed or missing:
            rep.fail('rule 2: ' + ', '.join(changed + missing) + ' changed after the record: '
                     'undo each change, because the steps before Step 5 do not change the checked RSDC or its twin')
        else:
            rep.ok(f'rule 2: {", ".join(p.name for p in paths)} did not change after the record')
    verdict = 'FAIL' if rep.failed else 'PASS'
    print(f'verdict: {verdict} - {rep.passed} passed, {rep.failed} failed, {rep.warned} warnings')
    return 1 if rep.failed else 0


def chapter_text(doc: Doc, number: int) -> str:
    """The text of chapter `number`: from its heading up to the next chapter heading."""
    starts = [(i, int(m.group(1))) for i, lvl, txt in doc.heads if (m := NUM_CHAPTER_RE.match(txt)) and not NUM_SECTION_RE.match(txt)]
    for k, (i, n) in enumerate(starts):
        if n == number:
            end = starts[k + 1][0] if k + 1 < len(starts) else len(doc.lines)
            return '\n'.join(doc.lines[i:end])
    return ''


def shared_script(code: str) -> bool:
    """Whether a span of inline code names a script of {skillGroups.common}/scripts, by that path or by a file name there."""
    if re.search(r'\{skillGroups\.common\}[\\/]scripts[\\/]', code):
        return True
    return any((COMMON / 'scripts' / m.group(0)).is_file()
               for m in re.finditer(r'(?<![\w./-])[\w\-]+\.(?:py|js|mjs)\b', code))


def check_chapter_2(rsdc: Doc, skill: Doc, rep: Report) -> None:
    """Rule 3: each program file name and --flag in inline code of SKILL.md is in chapter 2 of the RSDC.
    A span that names a shared script of {skillGroups.common}/scripts, such as save_step.py, is the skill's own
    bookkeeping and not a part of the system: the script does not read its names."""
    ch2 = chapter_text(rsdc, 2)
    names: dict[str, int] = {}
    for i, line in enumerate(skill.lines):
        if skill.fence[i]:
            continue
        for code in CODE_RE.findall(line):
            if shared_script(code):
                continue
            for m in re.finditer(r'(?<![\w./-])[\w\-]+\.(?:py|js|mjs)\b|(?<![\w\-])--[A-Za-z][\w\-]*', code):
                names.setdefault(m.group(0), i + 1)
    missing = [f'{n} (SKILL.md line {ln})' for n, ln in names.items() if n not in ch2]
    if missing:
        rep.warn(f'rule 3: chapter 2 of the RSDC does not give {len(missing)} name(s) that SKILL.md uses: '
                 'define each one in chapter 2, or write it as a word that chapter 2 defines', missing)
    else:
        rep.ok(f'rule 3: chapter 2 of the RSDC gives each of the {len(names)} program names and flags that SKILL.md uses')


def check_skill(rsdc: Doc, skill: Doc, rep: Report) -> None:
    name = None
    if skill.lines and skill.lines[0].strip() == '---':
        for line in skill.lines[1:]:
            if line.strip() == '---':
                break
            m = re.match(r'^name:\s*(\S+)', line)
            if m:
                name = m.group(1).strip('\'"')
    rep.check(name is not None, 'rule 14: the skill\'s frontmatter has a name',
              fix='give the frontmatter of SKILL.md a name: line, which the RSDC must not name')
    if name:
        hits = [f'line {i + 1}: {l.strip()[:100]}' for i, l in enumerate(rsdc.lines)
                if re.search(re.escape(name), l, re.IGNORECASE)]
        rep.check(not hits, f'rule 14: the RSDC never names the skill "{name}"', hits,
                  fix='remove each name, and tell what the system itself does')

    sections = rsdc.sections()
    subs: dict[tuple[int, int], set[str]] = {}
    for key, (i, title) in sections.items():
        subs[key] = {title} | {strip_bold(t) for j, lvl, t in rsdc.heads
                               if lvl == SUB_LEVEL and j in rsdc.span(i, upto(SECTION_LEVEL))}
    design, absent, misnamed, headless, total = [], [], [], [], 0
    for i, line in enumerate(skill.lines):
        if skill.fence[i]:
            continue
        code = [c.span() for c in CODE_RE.finditer(line)]
        for m in SKILL_CITE_RE.finditer(line):
            # one in inline code is an example of the form, not a citation
            if any(a <= m.start() < b for a, b in code) or EXTERNAL_BEFORE_RE.search(line[:m.start()]):
                continue
            total += 1
            ref = (int(m.group(1)), int(m.group(2)))
            where = f'line {i + 1}: §{ref[0]}.{ref[1]}' + (f' *{m.group(3)}*' if m.group(3) else '')
            if ref[0] >= 3:
                design.append(where)
            if not m.group(3):
                headless.append(where)
            if ref not in sections:
                absent.append(where)
            elif m.group(3) and not any(h.startswith(m.group(3).strip()) for h in subs[ref]):
                misnamed.append(f'{where} - the section is "{sections[ref][1]}"')
    rep.check(not design, 'rule 15: the skill cites no section of the RSDC\'s Design or Coding (chapters 3 and 4)', design,
              fix='cite a section of chapter 1 or 2, which tell what the system does')
    rep.check(not headless, 'rule 15: every § citation names the heading of the section it cites - a number alone lands on '
              'whatever section takes that number once the sections are renumbered',
              [f'add each heading: python {RENUMBER_PY.as_posix()} "{rsdc.path}" --old-file "{rsdc.path}" '
               f'--cites "{skill.path}" --write'] + headless,
              fix='add the heading of each cited section after its number')
    rep.check(not absent, f'rule 15: every § citation ({total}) lands on a section of the RSDC', absent,
              fix='correct each number, or remove the citation')
    rep.check(not misnamed, 'rule 15: every heading a § citation names opens that section\'s heading or a subsection\'s',
              misnamed, fix='write the heading that the section has now')

    h1 = [(i, t) for i, lvl, t in skill.heads if lvl == 1]
    def h1_span(title: str) -> range | None:
        start = next((i for i, t in h1 if t.strip() == title), None)
        return skill.span(start, (1,)) if start is not None else None
    wf, df = h1_span('Workflow'), h1_span('Dataflow')
    steps = []
    if wf is not None:
        for i, lvl, t in skill.heads:
            if lvl == 2 and i in wf:
                m = re.match(r'^Step\s+(\d+)\s*[-–—:]\s*(.+?)\s*$', t)
                if m:
                    steps.append(f'Step {m.group(1)} - {m.group(2)}')
    # The skill's Dataflow is the ## Dataflow of the README.md beside SKILL.md: every run reads the
    # whole SKILL.md, so what a run does not need - the Dataflow among it - lives in README.md.
    rep.check(df is None, 'rule 16: SKILL.md keeps no "# Dataflow" section - the skill\'s Dataflow is the "## Dataflow" '
              'of the README.md beside it, which no run reads',
              [f'line {df.start}: move it into {(skill.path.parent / "README.md").as_posix()}'] if df is not None
              else None, fix='move the Dataflow into the README.md beside SKILL.md')
    readme_path = skill.path.parent / 'README.md'
    readme = Doc(readme_path) if readme_path.is_file() else None
    rdf = None
    if readme is not None:
        start = next((i for i, lvl, t in readme.heads if lvl == 2 and t.strip() == 'Dataflow'), None)
        rdf = readme.span(start, (1, 2)) if start is not None else None
    if rdf is None:
        rep.warn('rule 16: the skill has no "## Dataflow" in the README.md beside its SKILL.md, which a skill citing its RSDC '
                 'carries', [f'{readme_path.as_posix()}' + ('' if readme is not None else ' does not exist')])
    else:
        # The skill's Dataflow is one diagram, as the README template draws it: the steps already say
        # what each reads and writes, so it carries no table to compare them with.
        blocks = [b for b in readme.blocks if b[0] in rdf and 'mermaid' in readme.lines[b[0]]]
        rep.check(bool(blocks), 'rule 16: the skill\'s Dataflow in README.md is drawn as a mermaid diagram',
                  fix='draw the Dataflow in a mermaid block')
        if blocks:
            text = readme.block_text(blocks[0])
            undrawn = [s for s in steps if s not in node_labels(text)]
            rep.check(not undrawn, 'rule 16: every step is a node of the skill\'s DFD, by its full name', undrawn,
                      fix='give each step a node, with the full name of the step as its label')
            n = mermaid_edges(text)
            over = [x for idx, _ in linkstyle_indices(text) for x in idx if x >= n]
            rep.check(not over, 'rule 16: every linkStyle index of the skill\'s DFD names an edge that exists',
                      [f'{n} edges, but linkStyle names {over}'] if over else None,
                      fix='remove each index that has no edge, or correct it')

    links = [(i, t) for i, line in enumerate(skill.lines) if not skill.fence[i]
             for t in LINK_RE.findall(line) if re.search(r'-RSDC(-tw)?\.md$', t)]
    rep.check(any(Path(t).name == rsdc.path.name for _, t in links), f'rule 17: the skill links to {rsdc.path.name}',
              fix=f'link {rsdc.path.name} from SKILL.md, where it names the RSDC')
    # a link may be relative to the skill's directory or to the workspace root above it
    bases = [skill.path.resolve().parent, *skill.path.resolve().parent.parents]
    broken = [f'line {i + 1}: {t}' for i, t in links
              if '{' not in t and not any((b / t).exists() for b in bases)]
    rep.check(not broken, 'rule 17: every link to an RSDC file resolves, from the skill\'s directory or a directory above it',
              broken, fix='correct each path')


# --------------------------------------------------------------------------- main

def has_skill_groups(directory: Path) -> bool:
    try:
        text = (directory / 'config.yaml').read_text(encoding='utf-8')
    except OSError:
        return False
    return re.search(r'^skillGroups:', text, re.M) is not None


def workspace_root(explicit: str | None) -> Path | None:
    """The directory --workspace names, or else the nearest one, from here up, whose config.yaml has skillGroups."""
    if explicit:
        root = Path(explicit).resolve()
        if not has_skill_groups(root):
            print(f'--workspace {explicit}: no config.yaml with skillGroups there', file=sys.stderr)
            sys.exit(2)
        return root
    here = Path.cwd().resolve()
    return next((d for d in (here, *here.parents) if has_skill_groups(d)), None)


def from_root(path: str | None, root: Path | None) -> str | None:
    """A relative path read from the workspace root; an absolute one, or one with no root, as given."""
    if path is None or root is None or Path(path).is_absolute():
        return path
    return str(root / path)


def load(path: str, rep_name: str) -> Doc:
    p = Path(path)
    try:
        return Doc(p)
    except (OSError, UnicodeDecodeError) as e:
        print(f'cannot read the {rep_name} {p}: {e}', file=sys.stderr)
        sys.exit(2)


# --------------------------------------------------------------------------- the version

# The standard's version a template records where it names the standard: at **Version** 261010 -
# in a twin, **版本**. A document's own version is the Version line its header quote opens with,
# > Version: 261010, which the shared depends_on.py reads.
VERSION_RE = re.compile(r'\*\*(?:Version|版本)\*\*[:：]?\s*(\d{6})')


def recorded_version(doc: Doc, rep_name: str) -> str:
    m = next((m for m in map(VERSION_RE.search, doc.lines) if m), None)
    if m is None:
        print(f'the {rep_name} {doc.path} records no **Version**', file=sys.stderr)
        sys.exit(2)
    return m.group(1)


def own_version(doc: Doc) -> str | None:
    """The version a document gives itself: the Version line its header quote opens with."""
    return depends_on_module().version(doc.lines)


def check_version(standard: Doc, templates: list[tuple[str, Doc]], rep: Report) -> None:
    at = own_version(standard)
    if at is None:
        print(f'the RSDC standard {standard.path} gives no version: its header quote opens with no > Version: line',
              file=sys.stderr)
        sys.exit(2)
    for name, doc in templates:
        v = recorded_version(doc, name)
        rep.check(v == at, f"rule 4: the {name} records the standard's version, {at}", [f'it records {v}'],
                  fix=f'bring the {name} in line with the standard, then write {at} after its **Version**')
        own = own_version(doc)
        rep.check(own is not None, f'rule 4: the {name} gives its own version in its header quote' + (f', {own}' if own else ''),
                  ['its header quote opens with no > Version: line'],
                  fix='open its header quote with a > Version: yymmdd line')


# A template's links to the standard - its header quote, `> [[RSDC-Standard]]` and `> [[data-types]]` -
# record after each, in the form the shared depends_on.py writes, the fingerprint of the file's
# content as the template was last brought in line with it: > [[RSDC-Standard]]  `2026-10-10`  `1a2b3c4d5e6f`.

def depends_on_module():
    """The shared depends_on.py, which reads a header quote and finds what its links name."""
    shared = COMMON / 'scripts'
    sys.path.insert(0, str(shared))
    try:
        import depends_on
    except ImportError as e:
        print(f'cannot load the shared depends_on.py from {shared}: {e}', file=sys.stderr)
        sys.exit(2)
    return depends_on


def header_notes(path: Path) -> set[str]:
    """The names the [[...]] links of a document's header quote give; none when it cannot be read as one."""
    depends_on = depends_on_module()
    try:
        return {e.target for e in depends_on.entries(path, depends_on.read_lines(path)) if e.kind == 'note'}
    except depends_on.Fault:
        return set()


def named_template(path: Path) -> Path | None:
    """The template an RSDC's header quote names - a [[name]] ending in -tmp - found in the RSDC's vault or
    else in {skillGroups.common}; None when it names none. One it names and nothing holds stops the run."""
    depends_on = depends_on_module()
    names = sorted(n for n in header_notes(path) if n.endswith('-tmp'))
    if not names:
        return None
    if len(names) > 1:
        print(f'{path}: its header quote names several templates: ' + ', '.join(f'[[{n}]]' for n in names), file=sys.stderr)
        sys.exit(2)
    entry = depends_on.Entry(0, f'[[{names[0]}]]', 'note', names[0], False, None, None)
    try:
        found = depends_on.resolve(entry, path, None, None)
    except depends_on.Fault:
        found = None
    try:
        found = found or depends_on.find_note(names[0], COMMON)
    except depends_on.Fault as e:
        print(e, file=sys.stderr)
        sys.exit(2)
    if found is None:
        print(f'{path}: its header quote names [[{names[0]}]], which is in neither its vault nor {COMMON}', file=sys.stderr)
        sys.exit(2)
    return found


def check_pins(standard: Doc, templates: list[tuple[str, Doc]], rep: Report) -> None:
    """Each file of the standard a template links is recorded at its content now: the version
    alone misses a change made under the same version, as every change of one day is."""
    depends_on = depends_on_module()
    here = standard.path.resolve().parent
    for name, doc in templates:
        try:
            links = depends_on.entries(doc.path, depends_on.read_lines(doc.path))
        except depends_on.Fault as e:
            print(e, file=sys.stderr)
            sys.exit(2)
        files = [e for e in links if e.kind == 'note' and (here / f'{e.target}.md').is_file()]
        if standard.path.stem not in {e.target for e in files}:
            print(f'the {name} {doc.path} does not link {standard.path.name} in its header quote', file=sys.stderr)
            sys.exit(2)
        for e in files:
            f = f'{e.target}.md'
            if e.sha is None:
                print(f'the {name} {doc.path} links {f} but records no fingerprint after it', file=sys.stderr)
                sys.exit(2)
            now = depends_on.fingerprint(here / f)
            rep.check(e.sha == now, f'rule 5: the {name} records {f} at its content now, {now}',
                      [f'it records {e.sha}, of {e.date}'],
                      fix=f'bring it in line with what changed in {f}, then record it anew - depends_on.py record - '
                          'in both the template and its twin')


def main() -> None:
    ap = argparse.ArgumentParser(description='Check an RSDC written for a skill\'s system, or for an app.')
    ap.add_argument('--standard', help='the RSDC standard, RSDC-Standard.md: check that the RSDC '
                    'template and its twin record its version, and pin its content')
    ap.add_argument('--rsdc', help='the English RSDC, <SystemName>-RSDC.md (required without --standard)')
    ap.add_argument('--skill-name', help='the skill the RSDC must never name')
    ap.add_argument('--forbid', action='append', default=[], metavar='NAME',
                    help='rule 1: a name that an app design pair must not have, such as a skill or a tool; repeat it')
    ap.add_argument('--record-hash', metavar='FILE', help='rule 2: write the SHA-256 of the RSDC and of the twin into FILE, and do nothing else')
    ap.add_argument('--verify-hash', metavar='FILE', help='rule 2: compare the RSDC and the twin with FILE, and do nothing else')
    ap.add_argument('--tw', help='the 繁體中文 twin, <SystemName>-RSDC-tw.md: check the pair')
    ap.add_argument('--keep', help='the keep-English list, tw-keep-english.md (with --tw)')
    ap.add_argument('--skill', help='the SKILL.md that cites the RSDC: check its citations')
    ap.add_argument('--template',
                    help='the RSDC template, whose shape the RSDC must have (default: the one its header quote '
                    f'names, else {TEMPLATE})')
    ap.add_argument('--tw-template',
                    help="the template's twin, whose wording the RSDC twin keeps (default: the -tw.md beside the template)")
    ap.add_argument('--c4', help='the C4 model, workspace.dsl, of the system the RSDC specifies (default: '
                    'c4/workspace.dsl beside the RSDC)')
    ap.add_argument('--workspace', help='the workspace root that a relative path is read from (default: the '
                    'nearest directory, from here up, whose config.yaml has skillGroups)')
    ap.add_argument('--work-dir', help='the Working Dir of the run of the caller: the exports of the C4 model go '
                    'into its c4-export/<RSDC name>/, and stay there (default: temp/check_rsdc-<pid>/ under the '
                    'workspace root, removed when the check ends)')
    a = ap.parse_args()
    root = workspace_root(a.workspace)
    for name in ('standard', 'rsdc', 'tw', 'keep', 'skill', 'template', 'tw_template', 'c4', 'work_dir',
                 'record_hash', 'verify_hash'):
        setattr(a, name, from_root(getattr(a, name), root))
    if a.standard and (a.rsdc or a.skill_name or a.tw or a.keep or a.skill):
        ap.error('--standard goes alone, or with --template and --tw-template')
    if not a.standard and not a.rsdc:
        ap.error('--rsdc is required, unless --standard is given')
    if a.keep and not a.tw:
        ap.error('--keep goes with --tw')
    if a.record_hash or a.verify_hash:
        if a.record_hash and a.verify_hash:
            ap.error('give --record-hash or --verify-hash, not both')
        if a.standard or not a.rsdc or a.skill or a.forbid or a.skill_name:
            ap.error('--record-hash and --verify-hash go with --rsdc, and --tw, alone')
        paths = [Path(a.rsdc)] + ([Path(a.tw)] if a.tw else [])
        for p in paths:
            if not p.is_file():
                print(f'cannot read {p}', file=sys.stderr)
                sys.exit(2)
        sys.exit(hash_mode(paths, a.record_hash, a.verify_hash))

    if a.standard:
        # before the shape is loaded: a template behind the standard is what this run looks for
        rep = Report()
        std = load(a.standard, 'RSDC standard')
        print(f'== the RSDC template against {std.path.name}')
        template = Path(a.template) if a.template else TEMPLATE
        tw_template = Path(a.tw_template) if a.tw_template else template.with_name(template.stem + '-tw.md')
        templates = [('RSDC template', load(str(template), 'RSDC template')),
                     ("template's twin", load(str(tw_template), "template's twin"))]
        check_version(std, templates, rep)
        check_pins(std, templates, rep)
        verdict = 'FAIL' if rep.failed else 'PASS'
        print(f'verdict: {verdict} - {rep.passed} passed, {rep.failed} failed, {rep.warned} warnings')
        sys.exit(1 if rep.failed else 0)

    named = None if a.template else named_template(Path(a.rsdc))
    template = Path(a.template) if a.template else (named or TEMPLATE)
    tw_template = Path(a.tw_template) if a.tw_template else template.with_name(template.stem + '-tw.md')
    print(f'== the template: {template.name}' + (', as the header quote names it' if named else
                                                ', as --template names it' if a.template else
                                                ', since the header quote names none'))
    tmpl = load(str(template), 'RSDC template')
    lacking = load_shape(tmpl)
    if lacking:
        print('the RSDC template and this script disagree - the template lacks: ' + '; '.join(lacking),
              file=sys.stderr)
        sys.exit(2)

    rep = Report()
    rsdc = load(a.rsdc, 'English RSDC')
    if a.tw:
        tw = load(a.tw, 'twin')
        keep = Path(a.keep) if a.keep else None
        if keep is not None and not keep.is_file():
            print(f'cannot read the keep-English list {keep}', file=sys.stderr)
            sys.exit(2)
        print(f'== the pair: {rsdc.path.name} / {tw.path.name}')
        check_pair(rsdc, tw, rep, keep, (tmpl, load(str(tw_template), "template's twin")))
    if a.skill:
        skill = load(a.skill, 'skill')
        print(f'== the skill: {skill.path} citing {rsdc.path.name}')
        check_skill(rsdc, skill, rep)
        check_chapter_2(rsdc, skill, rep)
    if a.forbid:
        print(f'== the names the design pair must not have: {", ".join(a.forbid)}')
        check_forbidden([rsdc] + ([tw] if a.tw else []), a.forbid, template, rep)
    if not a.tw and not a.skill:
        print(f'== the English RSDC: {rsdc.path.name}')
        global EXPORT_DIR
        if a.work_dir:
            base = Path(a.work_dir)
        else:  # no Working Dir to keep them in: a directory of this check alone, which it removes
            import atexit
            import os
            import shutil
            base = (root or Path.cwd()) / 'temp' / f'check_rsdc-{os.getpid()}'
            atexit.register(shutil.rmtree, base, True)
        EXPORT_DIR = base / 'c4-export' / rsdc.path.stem
        check_rsdc(rsdc, rep, a.skill_name, template, Path(a.c4) if a.c4 else None)
        check_ste(rsdc, rep, base / 'ste' / f'{rsdc.path.stem}.txt' if a.work_dir else None)

    verdict = 'FAIL' if rep.failed else 'PASS'
    print(f'verdict: {verdict} - {rep.passed} passed, {rep.failed} failed, {rep.warned} warnings')
    sys.exit(1 if rep.failed else 0)


if __name__ == '__main__':
    for _stream in (sys.stdout, sys.stderr):  # a Windows console or pipe can be cp1252: print the twin's Chinese
        if hasattr(_stream, 'reconfigure'):
            _stream.reconfigure(encoding='utf-8')
    main()
