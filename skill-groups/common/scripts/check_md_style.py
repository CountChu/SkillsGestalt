#!/usr/bin/env python3
"""Check Markdown files against md-style.md: the rule script of its section "Checks of check_md_style.py".

  python check_md_style.py FILE...          the files as they are on disk
  python check_md_style.py --index          the staged Markdown files, as the index holds them
  python check_md_style.py --all            each Markdown file that git tracks
  python check_md_style.py --index --skip DIR   and not the files in DIR; give --skip again for more directories

It changes no file. Rule 1 runs reformat_md.py of the reformat-md skill, in clean mode, on a copy of the
text, and a difference fails; the other rules find what the raw-mode transforms would change, and do not
change it; rule 4 examines only a file that reads as a raw paste of an export. The files in
skill-groups/external/, in skill-groups/archived/ and in each --skip DIR are not examined: rule 14 of the
hooks gives each directory of archiveDirs in config.yaml as a --skip. A file and its twin, X.md and X-tw.md,
are also examined together for rule 7, when the two are there and the file has no frontmatter.

Each rule gives one line for each problem, [FAIL] or [WARN], and a file with no problem gives none; the
last line gives the verdict. Exit status: 0 no FAIL; 1 a FAIL; 2 a bad argument.
"""
from __future__ import annotations

import argparse
import difflib
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REFORMAT = HERE.parent / 'skills' / 'reformat-md' / 'scripts'
sys.path.insert(0, str(REFORMAT))
import reformat_md  # noqa: E402

SKIP = ('skill-groups/external/', 'skill-groups/archived/')
FENCE = re.compile(r'^\s*(```+|~~~+)')
HEADING_BOLD = re.compile(r'^#{1,6}\s+\*\*')
HEADING_ESCAPE = re.compile(r'^#{1,6}\s+\d+\\\.')


class Report:
    def __init__(self):
        self.lines, self.fails, self.warns = [], 0, 0

    def add(self, kind, rule, where, text):
        self.lines.append(f'[{kind}] rule {rule}: {where} - {text}')
        if kind == 'FAIL':
            self.fails += 1
        else:
            self.warns += 1


def unfenced(lines):
    """(number, line) of each line outside a fenced block and the frontmatter."""
    fence, front = '', bool(lines) and lines[0].strip() == '---'
    for i, ln in enumerate(lines, 1):
        if front:
            if i > 1 and ln.strip() == '---':
                front = False
            continue
        m = FENCE.match(ln)
        if fence:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence):
                fence = ''
            continue
        if m:
            fence = m.group(1)
            continue
        yield i, ln


def check_text(path: str, text: str, rep: Report):
    lines = text.split('\n')
    new = reformat_md.reformat(text, raw=False)
    if new.rstrip('\n') != text.rstrip('\n'):   # the blank lines at the end of a file are not a rule of the style
        diff = [d for d in difflib.unified_diff(lines, new.split('\n'), lineterm='', n=0) if d.startswith('@@')]
        where = ', '.join(re.match(r'@@ -(\d+)', d).group(1) for d in diff[:5])
        rep.add('FAIL', 1, path, f'reformat_md.py --mode clean changes the lines {where}: one sentence on each line, '
                                 f'no hard break, Obsidian math; run reformat_md.py --mode clean on the file')
    raw = reformat_md.is_raw_paste(text)   # a citation marker comes only from an export, and a number of a written file reads the same
    for i, ln in unfenced(lines):
        where = f'{path}:{i}'
        if reformat_md.convert_bullet(ln) != ln:
            rep.add('FAIL', 2, where, 'an unordered list item starts with *: write - in its place')
        if HEADING_BOLD.match(ln) or HEADING_ESCAPE.match(ln):
            rep.add('FAIL', 3, where, 'a heading has ** around its text or an escaped number, as 1\\.: '
                                      'remove the ** and write 1. name')
        if raw and not ln.lstrip().startswith(('|', '>', '#')) and '`' not in ln and reformat_md.strip_citations_line(ln) != [ln]:
            rep.add('FAIL', 4, where, 'a citation marker of a NotebookLM or Gemini export is at the end of a clause: remove it')
        if reformat_md.deescape_body(reformat_md.outside_code(ln)) != reformat_md.outside_code(ln):
            rep.add('WARN', 5, where, 'a backslash escapes a character that needs no escape: remove the backslash, '
                                      'or keep \\# where a renderer reads a bare # as a tag or a heading')
        if reformat_md.looks_like_tree_start(ln) or reformat_md.looks_like_tree_continuation(ln):
            rep.add('WARN', 6, where, 'a directory tree or a different preformatted block is not in a fenced code block: '
                                      'put it in one')


def check_pair(en: str, en_text: str, tw: str, tw_text: str, rep: Report):
    with tempfile.TemporaryDirectory() as d:
        a, b = Path(d) / 'en.md', Path(d) / 'tw.md'
        a.write_text(en_text, encoding='utf-8', newline='\n')
        b.write_text(tw_text, encoding='utf-8', newline='\n')
        r = subprocess.run([sys.executable, str(REFORMAT / 'check_reformat.py'), '--mode', 'clean', str(a), str(a),
                            '--twin', str(b), str(b)], capture_output=True, text=True)
    if r.returncode == 1:
        rep.add('FAIL', 7, f'{en} and {tw}', 'the twin does not keep the sentences of its English file one for one: '
                                             'correct the twin through the chinese skill')


def git(*args):
    return subprocess.run(['git', *args], capture_output=True, text=True, encoding='utf-8')


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description='Check Markdown files against md-style.md.')
    ap.add_argument('files', nargs='*')
    ap.add_argument('--index', action='store_true', help='the staged Markdown files, as the index holds them')
    ap.add_argument('--all', action='store_true', help='each Markdown file that git tracks')
    ap.add_argument('--skip', action='append', default=[], metavar='DIR',
                    help='a directory, from the root of the repository, whose files are not examined')
    a = ap.parse_args(argv)
    if a.index:
        out = git('diff', '--cached', '--name-only', '--diff-filter=AM', '-z').stdout
        files = [f for f in out.split('\0') if f.endswith('.md')]
        read = lambda f: git('show', f':{f}').stdout
    else:
        files = [f for f in git('ls-files', '-z', '*.md').stdout.split('\0') if f] if a.all else a.files
        read = lambda f: Path(f).read_text(encoding='utf-8')
        if not files:
            ap.error('give the files, --index or --all')
    skip = SKIP + tuple(d.replace('\\', '/').strip('/') + '/' for d in a.skip if d.strip('/\\'))
    files = [f for f in files if not f.replace('\\', '/').startswith(skip)]
    rep = Report()
    texts = {}
    for f in files:
        try:
            texts[f] = read(f)
        except (OSError, UnicodeDecodeError) as e:
            print(f'check_md_style.py: cannot read {f}: {e}', file=sys.stderr)
            return 2
        check_text(f, texts[f], rep)
    done = set()
    for f in files:
        en = f[:-len('-tw.md')] + '.md' if f.endswith('-tw.md') else f
        tw = en[:-3] + '-tw.md'
        if en in done or not (Path(en).is_file() and Path(tw).is_file()):
            continue
        done.add(en)
        en_text = texts.get(en) if en in texts else Path(en).read_text(encoding='utf-8')
        if en_text.startswith('---\n'):   # a file with frontmatter is a twin heading by heading, not line for line
            continue
        tw_text = texts.get(tw) if tw in texts else Path(tw).read_text(encoding='utf-8')
        check_pair(en, en_text, tw, tw_text, rep)
    for line in rep.lines:
        print(line)
    verdict = 'FAIL' if rep.fails else 'WARN' if rep.warns else 'PASS'
    print(f'verdict: {verdict} - {len(files)} file(s), {rep.fails} failure(s), {rep.warns} warning(s)')
    return 1 if rep.fails else 0


if __name__ == '__main__':
    sys.exit(main())
