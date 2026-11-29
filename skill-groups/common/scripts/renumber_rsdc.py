#!/usr/bin/env python3
"""Renumber the citations of an RSDC's sections after its sections have moved.

An RSDC cites its own sections by number - "the stages of 2.3" - and a skill cites them as
§2.3 *Dataflow*. When a section is added, removed or moved, the sections after it take other
numbers, and every citation of them must take the new number too. This script reads the RSDC's
headings as they were - at a git revision, HEAD by default, or in a copy of the old file - and as
they are now, pairs each old section with the section of the same heading now, and renumbers:

  the RSDC        every citation - a bare 2.3, (2.6) or 2.10, as check_rsdc.py reads one, and a
                  §2.3 - on a line that is word for word a line of the old RSDC, wherever it stands
                  now. Any other line was written or changed after the move, so it is taken to use
                  the new numbers already: it is left as it is, and listed when it holds a citation,
                  for a person to check.
  each --cites    every § citation of the RSDC, as check_rsdc.py --skill reads one. A citation with
  file            a heading - §2.6 *Derivation Rules*, or a subsection's, §2.6 *The Verdict* - takes
                  the number of the section that heading opens now, so a citation already renumbered
                  stays as it is. A citation without a heading is read by its old number, and the
                  heading of its section is added: without one, a citation lands on whatever section
                  takes its number.

Number the headings first, then run this script: it renumbers no heading, and only reports the
numbers of a chapter that do not run 1, 2, 3 and on. A citation in inline code only shows how one is
written, and one right after another file's name - `plan.md` §2 - is of that file; both stay as they
are, as do link targets, fenced blocks and the frontmatter. A § citation in a fenced block of a
--cites file - a label of the skill's own Dataflow diagram - is listed instead, since no checker reads
it and its number goes stale all the same. A twin is renumbered by a run of its own,
against its own old version, and its --cites are the twins of the skill's files.

Nothing is written without --write: the run prints the pairing of the sections and every change it
would make.

Usage:
  python renumber_rsdc.py <RSDC.md> [--old REV | --old-file OLD.md] [--cites FILE ...] [--write]

Exit status: 0 nothing to change, or the changes are written; 1 changes are waiting for --write;
2 a file is missing or unreadable, the old version cannot be read, or the arguments are malformed.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

# The citations as the RSDC Checker reads them, so that this script renumbers exactly what it checks.
from check_rsdc import CITE_RE, CODE_RE, EXTERNAL_BEFORE_RE, FENCE_RE, LINK_TARGET_RE, SKILL_CITE_RE

HEADING_RE = re.compile(r'^(#{1,6})\s+(.*?)\s*$')
# A section heading's text: its number, then its words - "2.3 Dataflow", or "**2.3 Dataflow**".
SECTION_RE = re.compile(r'^(\d+)\.(\d+)\s+(.+)$')
BOM = '\ufeff'

Number = tuple[int, int]


class Fault(Exception):
    """A file missing or unreadable, or an old version that cannot be read: exit status 2."""


@dataclass
class Section:
    number: Number
    words: str
    subs: list[str] = field(default_factory=list)


@dataclass
class Text:
    path: Path
    lines: list[str]   # each with its own line ending
    bom: bool

    def body(self) -> list[str]:
        return [strip_end(line) for line in self.lines]


def strip_end(line: str) -> str:
    return line.rstrip('\r\n')


def fmt(n: Number) -> str:
    return f'{n[0]}.{n[1]}'


def decode(data: bytes, where: str) -> tuple[str, bool]:
    try:
        text = data.decode('utf-8')
    except UnicodeDecodeError as e:
        raise Fault(f'{where} is not UTF-8 text: {e}')
    return (text[1:], True) if text.startswith(BOM) else (text, False)


def read(path: Path) -> Text:
    try:
        data = path.read_bytes()
    except OSError as e:
        raise Fault(f'cannot read {path}: {e}')
    text, bom = decode(data, str(path))
    return Text(path, text.splitlines(keepends=True), bom)


def old_version(path: Path, rev: str | None, old_file: str | None) -> list[str]:
    """The lines of the RSDC before its sections moved, without their line endings."""
    if old_file:
        return read(Path(old_file)).body()
    folder = path.resolve().parent
    top = subprocess.run(['git', '-C', str(folder), 'rev-parse', '--show-toplevel'],
                         capture_output=True, text=True)
    if top.returncode:
        raise Fault(f'{path} is not in a git repository; give its old version with --old-file')
    rel = path.resolve().relative_to(Path(top.stdout.strip()).resolve()).as_posix()
    shown = subprocess.run(['git', '-C', top.stdout.strip(), 'show', f'{rev}:{rel}'], capture_output=True)
    if shown.returncode:
        raise Fault(f'git has no {rel} at {rev}: {shown.stderr.decode("utf-8", "replace").strip()}')
    text, _ = decode(shown.stdout, f'{rel} at {rev}')
    return [strip_end(line) for line in text.splitlines()]


def body_start(lines: list[str]) -> int:
    """The first line after the frontmatter, or 0 when there is none."""
    if lines and lines[0].strip() == '---':
        for i in range(1, len(lines)):
            if lines[i].strip() == '---':
                return i + 1
    return 0


def outside_fences(lines: list[str]) -> list[int]:
    """The lines of the body that are not a fence or inside a fenced block."""
    return fenced_or_not(lines)[0]


def fenced_or_not(lines: list[str]) -> tuple[list[int], list[int]]:
    """The lines of the body outside any fenced block, and the lines inside one; fences are neither."""
    out, inside, fenced = [], [], False
    for i in range(body_start(lines), len(lines)):
        if FENCE_RE.match(lines[i]):
            fenced = not fenced
        else:
            (inside if fenced else out).append(i)
    return out, inside


def heading_text(raw: str) -> str:
    t = raw.strip()
    if t.startswith('**') and t.endswith('**') and len(t) > 4:
        t = t[2:-2].strip()
    return t


def outline(lines: list[str]) -> tuple[list[Section], list[str]]:
    """The numbered sections of a document in their order, each with the headings of its
    subsections; and what is wrong with their numbering."""
    sections: list[Section] = []
    current, level = None, 0
    for i in outside_fences(lines):
        m = HEADING_RE.match(lines[i])
        if not m:
            continue
        lvl, text = len(m.group(1)), heading_text(m.group(2))
        s = SECTION_RE.match(text)
        if s:
            current, level = Section((int(s.group(1)), int(s.group(2))), s.group(3).strip()), lvl
            sections.append(current)
        elif current is not None and lvl > level:
            current.subs.append(text)
        else:
            current = None
    problems = []
    seen: dict[Number, int] = {}
    for sec in sections:
        seen[sec.number] = seen.get(sec.number, 0) + 1
    problems += [f'{fmt(n)} heads {k} sections' for n, k in seen.items() if k > 1]
    chapters: dict[int, list[int]] = {}
    for sec in sections:
        chapters.setdefault(sec.number[0], []).append(sec.number[1])
    for c, nums in chapters.items():
        if nums != list(range(1, len(nums) + 1)):
            problems.append(f'chapter {c} numbers its sections ' + ', '.join(f'{c}.{n}' for n in nums))
    return sections, problems


def pair(old: list[Section], new: list[Section]) -> tuple[dict[Number, Number], list[str]]:
    """Each old section's number now, found by its heading; and the sections that have none."""
    by_words: dict[str, list[Section]] = {}
    for sec in new:
        by_words.setdefault(sec.words, []).append(sec)
    mapping, notes = {}, []
    for sec in old:
        hits = by_words.get(sec.words, [])
        if len(hits) == 1:
            mapping[sec.number] = hits[0].number
        elif not hits:
            notes.append(f'{fmt(sec.number)} {sec.words}: no section has this heading now, '
                         'so its citations stay as they are')
        else:
            notes.append(f'{fmt(sec.number)} {sec.words}: {len(hits)} sections have this heading now, '
                         'so its citations stay as they are')
    return mapping, notes


def opens_with(words: str, cited: str) -> bool:
    return words == cited or words.startswith(cited + ' ') or words.startswith(cited + ':')


def by_heading(cited: str, new: list[Section], hint: Number | None) -> Number | None:
    """The section that a cited heading opens now - its own heading or a subsection's."""
    hits = [s.number for s in new if opens_with(s.words, cited) or any(opens_with(h, cited) for h in s.subs)]
    if len(hits) == 1:
        return hits[0]
    return hint if hint in hits else None


def guarded(line: str) -> list[tuple[int, int]]:
    """The spans of a line that hold no citation: inline code and link targets."""
    return [m.span() for m in CODE_RE.finditer(line)] + [m.span() for m in LINK_TARGET_RE.finditer(line)]


def inside(pos: int, spans: list[tuple[int, int]]) -> bool:
    return any(a <= pos < b for a, b in spans)


@dataclass
class Cite:
    start: int
    end: int
    number: Number
    heading: str | None
    sign: bool        # a § citation, not a bare number
    prefix: str = ''  # the § and the space after it


def citations(line: str, bare: bool) -> list[Cite]:
    """The § citations of a line, and with bare, its bare citations too."""
    spans = guarded(line)
    out: list[Cite] = []
    for m in SKILL_CITE_RE.finditer(line):
        if inside(m.start(), spans) or EXTERNAL_BEFORE_RE.search(line[:m.start()]):
            continue
        out.append(Cite(m.start(), m.end(), (int(m.group(1)), int(m.group(2))),
                        (m.group(3) or '').strip() or None, True, line[m.start():m.start(1)]))
    if bare:
        taken = [(c.start, c.end) for c in out]
        for m in CITE_RE.finditer(line):
            if inside(m.start(), spans) or inside(m.start(), taken):
                continue
            out.append(Cite(m.start(), m.end(), (int(m.group(1)), int(m.group(2))), None, False))
    return sorted(out, key=lambda c: c.start)


def rewrite(line: str, cite: Cite, number: Number, heading: str | None) -> str:
    """The text that replaces the citation: the new number, the heading kept or added."""
    if not cite.sign:
        return fmt(number)
    old = line[cite.start:cite.end]
    if cite.heading:
        # keep the spacing and the heading as written: only the number changes
        return cite.prefix + fmt(number) + old[len(cite.prefix) + len(fmt(cite.number)):]
    return f'{cite.prefix}{fmt(number)} *{heading}*' if heading else cite.prefix + fmt(number)


@dataclass
class Change:
    line: int
    before: str
    after: str
    text: str


def renumber_rsdc(doc: Text, old_lines: list[str], mapping: dict[Number, Number]) -> tuple[list[Change], list[str]]:
    """The changes to the RSDC itself, and its lines written since the move that hold a citation."""
    old = set(old_lines)
    body = doc.body()
    changes, unchecked = [], []
    for i in outside_fences(body):
        line = body[i]
        if HEADING_RE.match(line):
            continue
        cites = citations(line, bare=True)
        if not cites:
            continue
        if line not in old:
            unchecked.append(f'line {i + 1}: ' + ', '.join(line[c.start:c.end] for c in cites)
                             + f' | {line.strip()[:100]}')
            continue
        out, at = [], 0
        for c in cites:
            new = mapping.get(c.number, c.number)
            if new == c.number:
                continue
            text = rewrite(line, c, new, None)
            out.append(line[at:c.start] + text)
            changes.append(Change(i, line[c.start:c.end], text, line.strip()))
            at = c.end
        if out:
            set_line(doc, i, ''.join(out) + line[at:])
    return changes, unchecked


def renumber_cites(doc: Text, old: list[Section], new: list[Section],
                   mapping: dict[Number, Number]) -> tuple[list[Change], list[str]]:
    """The changes to a file that cites the RSDC, and the citations it could not place."""
    old_by_number = {s.number: s for s in old}
    new_by_number = {s.number: s for s in new}
    body = doc.body()
    changes, notes = [], []
    for i in outside_fences(body):
        line = body[i]
        out, at = [], 0
        for c in citations(line, bare=False):
            hint = mapping.get(c.number)
            if c.heading:
                target = by_heading(c.heading, new, hint)
                if target is None:
                    target = hint
                    notes.append(f'line {i + 1}: {line[c.start:c.end]} - no section opens with '
                                 f'"{c.heading}" now' + ('' if hint else ', and its number names no old section'))
                if target is None or target == c.number:
                    continue
                text = rewrite(line, c, target, None)
            else:
                if c.number not in old_by_number:
                    notes.append(f'line {i + 1}: {line[c.start:c.end]} - no old section has this number')
                    continue
                if hint is None:
                    notes.append(f'line {i + 1}: {line[c.start:c.end]} - its section '
                                 f'"{old_by_number[c.number].words}" has no place now')
                    continue
                text = rewrite(line, c, hint, new_by_number[hint].words)
            out.append(line[at:c.start] + text)
            changes.append(Change(i, line[c.start:c.end], text, line.strip()))
            at = c.end
        if out:
            set_line(doc, i, ''.join(out) + line[at:])
    # a fenced block, such as the skill's own Dataflow diagram, is read by no checker, so a § in it
    # is not renumbered; it is listed, since its number goes stale all the same
    for i in fenced_or_not(body)[1]:
        found = [m.group(0) for m in SKILL_CITE_RE.finditer(body[i])
                 if mapping.get((int(m.group(1)), int(m.group(2))), None) not in (None, (int(m.group(1)), int(m.group(2))))]
        if found:
            notes.append(f'line {i + 1}: {", ".join(found)} - in a fenced block, which this script does not '
                         f'change: check it by hand | {body[i].strip()[:80]}')
    return changes, notes


def set_line(doc: Text, i: int, text: str) -> None:
    raw = doc.lines[i]
    doc.lines[i] = text + raw[len(strip_end(raw)):]


def write(doc: Text) -> None:
    data = ((BOM if doc.bom else '') + ''.join(doc.lines)).encode('utf-8')
    try:
        doc.path.write_bytes(data)
    except OSError as e:
        raise Fault(f'cannot write {doc.path}: {e}')


def report(name: str, changes: list[Change], notes: list[str], unchecked: list[str] | None = None) -> None:
    print(f'== {name}')
    for c in changes:
        print(f'  line {c.line + 1}: {c.before} -> {c.after} | {c.text[:100]}')
    for n in notes:
        print(f'  not placed, line kept: {n}')
    for u in unchecked or []:
        print(f'  written since the move, left as it is - check its numbers: {u}')
    if not (changes or notes or unchecked):
        print('  nothing to change')


def main() -> int:
    ap = argparse.ArgumentParser(description='Renumber the citations of an RSDC after its sections moved.')
    ap.add_argument('rsdc', help='the RSDC, its headings numbered as they are now')
    old = ap.add_mutually_exclusive_group()
    old.add_argument('--old', default='HEAD', help='the git revision that holds the RSDC as it was (default HEAD)')
    old.add_argument('--old-file', help='a copy of the RSDC as it was, in place of a git revision')
    ap.add_argument('--cites', nargs='+', default=[], help='the files that cite the RSDC, such as its skill')
    ap.add_argument('--write', action='store_true', help='write the changes; without it, only print them')
    a = ap.parse_args()
    try:
        rsdc = read(Path(a.rsdc))
        old_lines = old_version(Path(a.rsdc), a.old, a.old_file)
        old_sections, _ = outline(old_lines)
        new_sections, problems = outline(rsdc.body())
        if not old_sections or not new_sections:
            raise Fault(f'{a.rsdc} has no numbered section heading, now or in its old version')
        mapping, gone = pair(old_sections, new_sections)
        print(f'== the sections of {rsdc.path.name}, against {a.old_file or a.old}')
        moved = [f'  {fmt(s.number)} {s.words} -> {fmt(mapping[s.number])}'
                 for s in old_sections if s.number in mapping and mapping[s.number] != s.number]
        added = [f'  new: {fmt(s.number)} {s.words}' for s in new_sections
                 if s.number not in set(mapping.values())]
        print('\n'.join(moved + added) if moved or added else '  no section has moved')
        for p in problems:
            print(f'  numbering: {p}')
        for g in gone:
            print(f'  {g}')

        total, docs = 0, []
        changes, unchecked = renumber_rsdc(rsdc, old_lines, mapping)
        report(rsdc.path.name, changes, [], unchecked)
        total += len(changes)
        docs.append((rsdc, changes))
        for name in a.cites:
            doc = read(Path(name))
            changes, notes = renumber_cites(doc, old_sections, new_sections, mapping)
            report(f'{name} (cites it)', changes, notes)
            total += len(changes)
            docs.append((doc, changes))

        if not total:
            print('\nverdict: nothing to change')
            return 0
        if not a.write:
            print(f'\nverdict: {total} change(s) waiting - run again with --write to make them')
            return 1
        for doc, changes in docs:
            if changes:
                write(doc)
        print(f'\nverdict: {total} change(s) written')
        return 0
    except Fault as e:
        print(f'error: {e}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
