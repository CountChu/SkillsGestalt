#!/usr/bin/env python3
"""The line lister of the reduce-md skill: Step 1 lists the markable lines of the target file.

A markable line is a text line or a list line. A blank line, a heading, a line of a fenced block, a table
row, a quote line (the header quote among them), an HTML comment and a line of the frontmatter are not.
An item is a list line with the lines below it that are indented more; a ticked first line of an item
takes those lines with it. A part is a range of lines between headings of level 1 or 2, about 120 lines;
a part never starts inside an item, and a section longer than the limit is divided at its level 3
headings. The files that the target file names in a link or in inline code, and that are there, are
listed too: the subagents of Step 2 read them for the sources of the marks.
renumber() gives the new number of each numbered item that stays in a list from which a cut takes an
item; apply_cuts.py writes it, and make_review.py selections shows it.

It writes lines.json in the Working Dir, checkpoints/reduce-md/{run}/ under the workspace root, and
shows the number of lines, items and parts. The workspace root is the directory --root names, or else
the nearest directory, from the current directory up, whose config.yaml has skillGroups.

Usage:
  python list_lines.py --file <target file> --run <yymmdd.N> [--root <workspace root>] [--part-size 120]

Exit status: 0 written; 2 the file or the workspace cannot be read.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml

LIST = re.compile(r'^(\s*)(?:[-*+]|\d+[.)])\s+')
HEADING = re.compile(r'^(#{1,6})\s')
FENCE = re.compile(r'^\s*(```|~~~)')
LINK = re.compile(r'\]\(([^)\s]+)\)')
CODE = re.compile(r'`([^`\s]+\.(?:md|py|js|yaml|json))`')


def workspace_root(explicit: str | None) -> Path:
    def ok(d: Path) -> bool:
        cfg = d / 'config.yaml'
        try:
            return cfg.is_file() and isinstance((yaml.safe_load(cfg.read_text(encoding='utf-8')) or {}).get('skillGroups'), dict)
        except yaml.YAMLError:
            return False
    if explicit:
        root = Path(explicit).resolve()
        if not ok(root):
            raise SystemExit(f'list_lines.py: {root} holds no config.yaml with skillGroups')
        return root
    here = Path.cwd().resolve()
    for d in (here, *here.parents):
        if ok(d):
            return d
    raise SystemExit(f'list_lines.py: no config.yaml with skillGroups in {here} or above it')


def classify(lines: list[str]) -> list[dict]:
    """The kind of each line: text, list, or a kind that is not markable."""
    out, fence, front = [], False, bool(lines) and lines[0].strip() == '---'
    for i, line in enumerate(lines):
        s = line.strip()
        if front:
            out.append('frontmatter')
            if i > 0 and s == '---':
                front = False
            continue
        if FENCE.match(line):
            fence = not fence
            out.append('fence')
        elif fence:
            out.append('fence')
        elif not s:
            out.append('blank')
        elif HEADING.match(line):
            out.append('heading')
        elif s.startswith('|'):
            out.append('table')
        elif s.startswith('>'):
            out.append('quote')
        elif s.startswith('<!--'):
            out.append('comment')
        elif LIST.match(line):
            out.append('list')
        else:
            out.append('text')
    return out


def indent(line: str) -> int:
    return len(line) - len(line.lstrip(' '))


NUMBERED = re.compile(r'^(\s*)(\d+)([.)]\s)')


def renumber(lines: list[str], drop: set[int]) -> dict[int, str]:
    """The new text of each numbered item that stays in a list from which a cut takes an item.

    A list is the numbered items at one indent with no blank line between them; a line indented less, or a
    line at that indent that is not a numbered item, ends it. Only a list numbered one by one is renumbered,
    from the number of its first item; the keys are 1-based line numbers."""
    kinds = classify(lines)
    lists, open_ = [], {}
    for i, (line, k) in enumerate(zip(lines, kinds), 1):
        if k in ('blank', 'frontmatter'):
            open_ = {}
            continue
        d = indent(line)
        m = NUMBERED.match(line) if k == 'list' else None
        for depth in [x for x in open_ if x > d or (x == d and not m)]:
            del open_[depth]
        if m:
            if d not in open_:
                open_[d] = []
                lists.append(open_[d])
            open_[d].append(i)
    out = {}
    for items_ in lists:
        nums = [int(NUMBERED.match(lines[n - 1]).group(2)) for n in items_]
        stay = [n for n in items_ if n not in drop]
        if len(stay) == len(items_) or not stay or nums != list(range(nums[0], nums[0] + len(nums))):
            continue
        for k, n in enumerate(stay):
            m = NUMBERED.match(lines[n - 1])
            if int(m.group(2)) != nums[0] + k:
                out[n] = f'{m.group(1)}{nums[0] + k}{m.group(3)}{lines[n - 1][m.end():]}'
    return out


def items(lines: list[str], kinds: list[str]) -> dict[int, list[int]]:
    """For each list line, the numbers of the markable lines below it that are indented more."""
    below = {}
    for i, k in enumerate(kinds):
        if k != 'list':
            continue
        depth, kids = indent(lines[i]), []
        for j in range(i + 1, len(lines)):
            if kinds[j] == 'blank':
                break
            if kinds[j] in ('heading',) or indent(lines[j]) <= depth:
                break
            if kinds[j] in ('text', 'list'):
                kids.append(j + 1)
        below[i + 1] = kids
    return below


def parts(lines: list[str], kinds: list[str], size: int) -> list[dict]:
    """Ranges of lines between headings of level 1 or 2, merged up to about size lines."""
    def cuts(level: int, lo: int, hi: int) -> list[int]:
        return [i for i in range(lo, hi) if kinds[i] == 'heading' and len(HEADING.match(lines[i]).group(1)) <= level]
    starts = cuts(2, 0, len(lines))
    if not starts or starts[0] != 0:
        starts = [0] + starts
    sections = []
    for a, b in zip(starts, starts[1:] + [len(lines)]):
        if b - a > size:
            subs = [a] + [i for i in cuts(3, a + 1, b)]
            sections += list(zip(subs, subs[1:] + [b]))
        else:
            sections.append((a, b))
    out, cur = [], None
    for a, b in sections:
        if cur and b - cur[0] <= size:
            cur[1] = b
        else:
            if cur:
                out.append(cur)
            cur = [a, b]
    if cur:
        out.append(cur)
    return [{'n': k + 1, 'first': a + 1, 'last': b} for k, (a, b) in enumerate(out)]


def named_files(text: str, target: Path, root: Path) -> list[str]:
    """The files that the target names in a link or in inline code, and that are there."""
    cfg = yaml.safe_load((root / 'config.yaml').read_text(encoding='utf-8')) or {}
    groups = cfg.get('skillGroups') or {}
    found = []
    for m in [*LINK.findall(text), *CODE.findall(text)]:
        ref = m.split('#', 1)[0]
        for key, val in groups.items():
            ref = ref.replace('{skillGroups.' + key + '}', str(val))
        if not ref or '://' in ref or '{' in ref:
            continue
        for base in (target.parent, root):
            p = (base / ref).resolve()
            if p.is_file() and p != target:
                rel = p.relative_to(root).as_posix() if p.is_relative_to(root) else str(p)
                if rel not in found:
                    found.append(rel)
                break
        else:
            hits = [h for h in target.parent.rglob(Path(ref).name) if h.is_file() and h != target]
            for h in hits[:1]:
                rel = h.relative_to(root).as_posix()
                if rel not in found:
                    found.append(rel)
    return found


PLACEHOLDER = re.compile(r'\{[A-Z][A-Z0-9_]*\}')


def template_of(target: Path, root: Path) -> Path | None:
    """SKILL-tmp.md for the SKILL.md of a skill, README-tmp.md for its README.md, else None."""
    if target.name not in ('SKILL.md', 'README.md') or target.parent.parent.name != 'skills':
        return None
    cfg = yaml.safe_load((root / 'config.yaml').read_text(encoding='utf-8')) or {}
    common = (cfg.get('skillGroups') or {}).get('common')
    if not common:
        return None
    base = Path(str(common))
    tmp = (base if base.is_absolute() else root / base) / 'templates' / (target.stem + '-tmp.md')
    return tmp if tmp.is_file() and tmp.resolve() != target else None


def template_lines(tmp: Path) -> list[tuple[int, re.Pattern]]:
    """A pattern for each template line with enough words of its own: a placeholder agrees with any text."""
    out = []
    for i, line in enumerate(tmp.read_text(encoding='utf-8').split('\n'), 1):
        s = line.strip()
        if not s or s.startswith(('#', '>', '```', '|')):
            continue
        parts = PLACEHOLDER.split(s)
        if len(re.sub(r'[^A-Za-z]', '', ''.join(parts))) < 12:
            continue
        out.append((i, re.compile('^' + '.+'.join(re.escape(x) for x in parts) + '$')))
    return out


def build(target: Path, root: Path, size: int) -> dict:
    text = target.read_text(encoding='utf-8')
    lines = text.split('\n')
    kinds = classify(lines)
    below = items(lines, kinds)
    owner = {}
    for first, kids in below.items():
        for k in kids:
            owner.setdefault(k, first)
    plist = parts(lines, kinds, size)
    part_of = {ln: p['n'] for p in plist for ln in range(p['first'], p['last'] + 1)}
    heading, rows = '', []
    for i, (line, kind) in enumerate(zip(lines, kinds)):
        if kind == 'heading':
            heading = line.strip()
        if kind not in ('text', 'list'):
            continue
        n = i + 1
        rows.append({'n': n, 'text': line, 'kind': kind, 'heading': heading, 'part': part_of[n],
                     'item': owner.get(n, n), 'below': below.get(n, [])})
    tmp = template_of(target, root)
    if tmp:
        pats = template_lines(tmp)
        where = tmp.resolve().relative_to(root).as_posix() if tmp.resolve().is_relative_to(root) else str(tmp)
        for r in rows:
            hit = next((n for n, pat in pats if pat.match(r['text'].strip())), None)
            if hit:
                r['template'] = f'{where}:{hit}'
    twin = target.with_name(target.stem + '-tw.md')
    return {'file': target.relative_to(root).as_posix(), 'twin': twin.relative_to(root).as_posix() if twin.is_file() else None,
            'line_count': len(lines), 'parts': plist, 'lines': rows, 'named': named_files(text, target, root)}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description='List the markable lines of a Markdown file (reduce-md Step 1).')
    ap.add_argument('--file', required=True)
    ap.add_argument('--run', required=True)
    ap.add_argument('--root')
    ap.add_argument('--part-size', type=int, default=120)
    a = ap.parse_args(argv)
    root = workspace_root(a.root)
    target = Path(a.file)
    target = (target if target.is_absolute() else root / target).resolve()
    if not target.is_file() or target.suffix != '.md' or target.name.endswith('-tw.md'):
        print(f'list_lines.py: {a.file} is not a Markdown file that is there, or it is a twin', file=sys.stderr)
        return 2
    data = build(target, root, a.part_size)
    wd = root / 'checkpoints' / 'reduce-md' / a.run
    wd.mkdir(parents=True, exist_ok=True)
    (wd / 'lines.json').write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')
    n_items = sum(1 for r in data['lines'] if r['kind'] == 'list')
    n_tmp = sum(1 for r in data['lines'] if r.get('template'))
    print(f"list_lines.py: {len(data['lines'])} markable lines, {n_items} items, {len(data['parts'])} parts, "
          f"{len(data['named'])} named files, {n_tmp} template lines -> {(wd / 'lines.json').relative_to(root).as_posix()}")
    for p in data['parts']:
        print(f"  part {p['n']}: L{p['first']}-L{p['last']}")
    return 0


if __name__ == '__main__':
    sys.exit(main())
