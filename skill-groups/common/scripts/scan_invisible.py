#!/usr/bin/env python3
"""Find the characters that a person cannot see: rule 7 of hooks/hooks.md.

A character of the Unicode category Cf, Zl or Zp, or a space character that is not ASCII, is invisible; the
ideographic space U+3000 is the one exception, a space that Chinese text shows. A script that needs such a
character writes its escape, such as a backslash, u and feff. The rules, their causes and examples are in
hooks/hooks.md, the rule doc of the git hooks; the pre-commit hook calls find() on each staged file.

  python scan_invisible.py FILE...    the files given
  python scan_invisible.py --all      each file that git tracks in the current repository

A file that is not UTF-8 text is not read. Each finding is one line:
  [FAIL] rule 7: PATH L<line> col <column> - U+XXXX NAME: write its escape, or remove it
Exit 0 when nothing is found, 1 when a character is found, 2 when the script cannot run.
"""
import argparse
import subprocess
import sys
import unicodedata

KEPT = {0x3000}


def invisible(ch: str) -> bool:
    cat = unicodedata.category(ch)
    if ord(ch) in KEPT:
        return False
    return cat in ('Cf', 'Zl', 'Zp') or (cat == 'Zs' and ord(ch) > 127)


def find(path: str, data: bytes):
    """The findings of rule 7 in the bytes of one file, as message lines; none for a file that is not UTF-8."""
    try:
        text = data.decode('utf-8')
    except UnicodeDecodeError:
        return []
    out = []
    for no, line in enumerate(text.split('\n'), 1):
        for col, ch in enumerate(line, 1):
            if invisible(ch):
                code = f'U+{ord(ch):04X}'
                name = unicodedata.name(ch, 'UNNAMED')
                esc = chr(92) + f'u{ord(ch):04x}'
                out.append(f'[FAIL] rule 7: {path} L{no} col {col} - {code} {name}: write {esc}, or remove it')
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description='Find invisible characters (rule 7 of hooks/hooks.md).')
    ap.add_argument('files', nargs='*')
    ap.add_argument('--all', action='store_true', help='each file that git tracks')
    a = ap.parse_args(argv)
    files = a.files
    if a.all:
        r = subprocess.run(['git', 'ls-files', '-z'], capture_output=True)
        if r.returncode:
            print('scan_invisible.py: not in a git repository', file=sys.stderr)
            return 2
        files = [f for f in r.stdout.decode('utf-8').split('\0') if f]
    if not files:
        ap.error('give files, or --all')
    found = []
    for f in files:
        try:
            with open(f, 'rb') as h:
                found += find(f, h.read())
        except OSError:
            continue
    for line in found:
        print(line)
    print(f'verdict: {"FAIL" if found else "PASS"} - {len(files)} file(s), {len(found)} invisible character(s)')
    return 1 if found else 0


if __name__ == '__main__':
    sys.exit(main())
