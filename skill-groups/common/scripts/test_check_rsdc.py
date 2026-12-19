#!/usr/bin/env python3
"""Test the numbered rules of check_rsdc.py against the correct and incorrect examples of check_rsdc.md.

check_rsdc.md gives each check of check_rsdc.py, rules 1 to 42.
Rule 1 runs on a copy of the ReviewPage-RSDC pair of asd-ste, an app RSDC, and of the
SkillCompiler-RSDC pair of compile-skill, a skill RSDC; rules 2 and 3 run on small files that the
cases write. Rules 4 and 5 run on a copy of RSDC-Standard.md, data-types.md and the RSDC template
pair; rules 6 to 13 on a copy of the ReviewPage-RSDC pair; rules 14 to 17 on a copy of the SKILL.md,
README.md and SkillCompiler-RSDC pair of compile-skill, whose SKILL.md gets a line that links the RSDC
and cites its section 1.2; rules 6 and 18 to 30, for an RSDC alone, on a copy of
SkillCompiler-RSDC.md with its c4/ model, and of ReviewPage-RSDC.md for an app; rules 31 to 42, of the
Dataflow and of the C4 model, on the copy of SkillCompiler-RSDC.md, and some change the copy of its
workspace.dsl. Each correct case is a copy as it is, and each incorrect
case changes one place of a copy. Every file is in a new temporary directory.

Run it after a change to check_rsdc.py or check_rsdc.md:

  python3 test_check_rsdc.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directory it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / 'check_rsdc.py'
SKILLS = HERE.parent / 'skills'
REFS = HERE.parent / 'references'
APP = SKILLS / 'asd-ste' / 'references' / 'ReviewPage-RSDC'
# The skill system cases read copies kept beside this test, since compile-skill and gen-rsdc-skill moved
# to skill-groups/archived (Task 247): the RSDC of a skill system, the skill that cites it, and its template.
FILES = HERE / 'test_check_rsdc_files'
SKILL_RSDC = FILES / 'compile-skill' / 'references' / 'SkillCompiler-RSDC'
TEMPLATE = FILES / 'gen-rsdc-skill' / 'assets' / 'RSDC-Skill-System-tmp'
SKILLED = FILES / 'compile-skill'
KEEP = REFS / 'tw-keep-english.md'
PY = sys.executable
sys.path.insert(0, str(HERE))
import check_rsdc as cr  # noqa: E402  the helpers that find a line of the kind a case changes


def run(d, *args):
    r = subprocess.run([PY, str(SCRIPT), *args], cwd=d, capture_output=True, text=True, encoding='utf-8')
    return r.returncode, r.stdout + r.stderr


def copy_pair(src, d):
    en, tw = d / (src.name + '.md'), d / (src.name + '-tw.md')
    shutil.copy2(src.with_name(src.name + '.md'), en)
    shutil.copy2(src.with_name(src.name + '-tw.md'), tw)
    return en, tw


results = []
d = Path(tempfile.mkdtemp()).resolve()
FORBID = ['--forbid', 'gen-rsdc-app', '--forbid', 'check_rsdc.py']

# rule 1
en, tw = copy_pair(APP, d)
code, out = run(d, '--rsdc', str(en), '--tw', str(tw), *FORBID)
results.append(('rule 1 correct: the app pair names none of the names',
                '[PASS] rule 1: the design pair names none of gen-rsdc-app, check_rsdc.py' in out, out))
lines = tw.read_text(encoding='utf-8').split('\n')
i = next(k for k, l in enumerate(lines) if l.startswith('## ') and k > 10)
lines.insert(i + 1, '\n由 gen-rsdc-app 寫出。\n')
tw.write_text('\n'.join(lines), encoding='utf-8')
code, out = run(d, '--rsdc', str(en), '--tw', str(tw), *FORBID)
results.append(('rule 1 incorrect: the twin names gen-rsdc-app',
                code == 1 and '[FAIL] rule 1: the design pair names gen-rsdc-app: remove each name, and tell what the app itself does' in out
                and f'{tw.name} line {i + 3}: 由 gen-rsdc-app 寫出。' in out, out))
en, tw = copy_pair(APP, d)
text = en.read_text(encoding='utf-8')
en.write_text(text + '\n```\ngen-rsdc-app\n```\n\nThe file is in `checkpoints/gen-rsdc-app/`.\n', encoding='utf-8')
code, out = run(d, '--rsdc', str(en), *FORBID, '--work-dir', str(d / 'wd'))
results.append(('rule 1 exception: a name in a fence or in a path', '[PASS] rule 1: the design pair names none of' in out, out))
s_en, s_tw = copy_pair(SKILL_RSDC, d)
code, out = run(d, '--rsdc', str(s_en), '--tw', str(s_tw), *FORBID)
results.append(('rule 1 exception: a skill RSDC is not examined',
                '[WARN] rule 1: --forbid checks only an app RSDC, whose header quote names RSDC-App-tmp, '
                'and this one is written from RSDC-Skill-System-tmp: the check did not run' in out, out))

# rule 2
a, b = d / 'X-RSDC.md', d / 'X-RSDC-tw.md'
a.write_text('# X\n', encoding='utf-8'); b.write_text('# X\n', encoding='utf-8')
rec = d / 'wd' / 'rsdc-hashes.json'
code, out = run(d, '--rsdc', str(a), '--tw', str(b), '--record-hash', str(rec))
results.append(('rule 2 correct: --record-hash writes the record', code == 0 and rec.is_file()
                and '[PASS] rule 2: recorded the SHA-256 of X-RSDC.md, X-RSDC-tw.md in rsdc-hashes.json' in out, out))
code, out = run(d, '--rsdc', str(a), '--tw', str(b), '--verify-hash', str(rec))
results.append(('rule 2 correct: no change after the record', code == 0
                and '[PASS] rule 2: X-RSDC.md, X-RSDC-tw.md did not change after the record' in out, out))
b.write_text('# X \n', encoding='utf-8')
code, out = run(d, '--rsdc', str(a), '--tw', str(b), '--verify-hash', str(rec))
results.append(('rule 2 incorrect: one space added to the twin', code == 1
                and '[FAIL] rule 2: X-RSDC-tw.md changed after the record: undo each change, because the steps before Step 5 '
                'do not change the checked RSDC or its twin' in out, out))
code, out = run(d, '--rsdc', str(a), '--record-hash', str(rec), '--skill', str(a))
results.append(('rule 2: --record-hash goes with --rsdc and --tw alone', code == 2
                and '--record-hash and --verify-hash go with --rsdc, and --tw, alone' in out, out))

# rule 3
r = d / 'Y-RSDC.md'
r.write_text('# Y\n\n## 1. Requirements\n\nNothing.\n\n## 2. Context\n\nThe script `build.py` takes `--out`.\n\n'
             '## 3. Logical Design\n\nThe flag `--force` is here only.\n', encoding='utf-8')
sk = d / 'SKILL.md'
sk.write_text('---\nname: y\ndescription: y\n---\n\n# y\n\n- Run `build.py --out x`.\n\n```\nbuild.py --never\n```\n',
              encoding='utf-8')
code, out = run(d, '--rsdc', str(r), '--skill', str(sk))
results.append(('rule 3 correct: chapter 2 gives each name, and a fence is not read',
                '[PASS] rule 3: chapter 2 of the RSDC gives each of the 2 program names and flags that SKILL.md uses' in out, out))
sk.write_text(sk.read_text(encoding='utf-8') + '- Give `--force` when the file is there.\n', encoding='utf-8')
code, out = run(d, '--rsdc', str(r), '--skill', str(sk))
results.append(('rule 3 incorrect: --force is only in chapter 3',
                '[WARN] rule 3: chapter 2 of the RSDC does not give 1 name(s) that SKILL.md uses: define each one in chapter 2, '
                'or write it as a word that chapter 2 defines' in out and '--force (SKILL.md line 13)' in out, out))
sk.write_text(sk.read_text(encoding='utf-8').replace('- Give `--force` when the file is there.\n', '')
              + '- Save it with `{skillGroups.common}/scripts/save_step.py --skill y --new-run`.\n'
              + '- Then run `save_step.py --set x=1`.\n', encoding='utf-8')
code, out = run(d, '--rsdc', str(r), '--skill', str(sk))
results.append(('rule 3 exception: a span that runs a shared script of {skillGroups.common}/scripts is not read',
                '[PASS] rule 3: chapter 2 of the RSDC gives each of the 2 program names and flags that SKILL.md uses' in out, out))
# rules 4 and 5
std = d / 'std'
std.mkdir()
for f in ('RSDC-Standard.md', 'data-types.md'):
    shutil.copy2(REFS / f, std / f)
tm_en, tm_tw = copy_pair(TEMPLATE, d)
STD = ('--standard', str(std / 'RSDC-Standard.md'), '--template', str(tm_en), '--tw-template', str(tm_tw))
code, out = run(d, *STD)
results.append(('rules 4 and 5 correct: the template pair records the version and the fingerprints of the standard',
                code == 0 and "[PASS] rule 4: the RSDC template records the standard's version" in out
                and "[PASS] rule 4: the template's twin gives its own version in its header quote" in out
                and '[PASS] rule 5: the RSDC template records RSDC-Standard.md at its content now' in out
                and "[PASS] rule 5: the template's twin records data-types.md at its content now" in out, out))
at = cr.own_version(cr.Doc(std / 'RSDC-Standard.md'))
text = tm_tw.read_text(encoding='utf-8')
tm_tw.write_text(re.sub(r'(\*\*(?:Version|版本)\*\*[:：]?\s*)\d{6}', r'\g<1>200101', text, count=1), encoding='utf-8')
code, out = run(d, *STD)
results.append(("rule 4 incorrect: the template's twin records a different version", code == 1
                and f"[FAIL] rule 4: the template's twin records the standard's version, {at}: bring the template's twin "
                f"in line with the standard, then write {at} after its **Version**" in out and 'it records 200101' in out, out))
tm_tw.write_text(text, encoding='utf-8')
(std / 'RSDC-Standard.md').write_text((REFS / 'RSDC-Standard.md').read_text(encoding='utf-8') + '\nOne word more.\n',
                                       encoding='utf-8')
code, out = run(d, *STD)
results.append(('rule 5 incorrect: the standard changed after the template recorded it', code == 1
                and '[FAIL] rule 5: the RSDC template records RSDC-Standard.md at its content now' in out
                and 'then record it anew - depends_on.py record - in both the template and its twin' in out, out))

# rules 6 to 13
en, tw = copy_pair(APP, d)
PAIR = ('--rsdc', str(en), '--tw', str(tw), '--keep', str(KEEP))
code, out = run(d, *PAIR)
results.append(('rules 6 to 13 correct: the ReviewPage pair', code == 0 and all(s in out for s in (
    '[PASS] rule 6: both files are UTF-8 without a byte-order mark',
    '[PASS] rule 6: every fenced block of the twin is closed',
    '[PASS] rule 7: the twin has as many lines as the English file',
    '[PASS] rule 7: line for line: each line of the twin is the same kind as the English line',
    '[PASS] rule 8: headings are identical, the title included',
    '[PASS] rule 9: fenced blocks are byte-identical',
    '[PASS] rule 9: every section has each of the inline-code spans of the English section, at least as often, and no other',
    '[PASS] rule 9: every section has the same section citations in both files',
    '[PASS] rule 10: link targets match one for one, a link between the two aside',
    '[PASS] rule 10: neither file links to the other',
    "[PASS] rule 11: every shared sentence of the twin is worded as the template's twin words it",
    "[PASS] rule 12: no flagged rendering of the keep-English list in the twin's prose",
    '[PASS] rule 13: a space separates English from Chinese throughout the twin')), out))
TW = tw.read_text(encoding='utf-8')
LINES = TW.split('\n')
doc = cr.Doc(tw)
text_at = next(i for i in range(len(LINES)) if cr.line_kind(doc, i).startswith('text/') and i > 10
               and '`' not in LINES[i] and '](' not in LINES[i])


def twin_case(name, lines, want, code_want=1):
    tw.write_text('\n'.join(lines), encoding='utf-8')
    code, out = run(d, *PAIR)
    results.append((name, code == code_want and all(s in out for s in want), out))
    tw.write_text(TW, encoding='utf-8')


tw.write_bytes(b'\xef\xbb\xbf' + TW.encode('utf-8'))
code, out = run(d, *PAIR)
results.append(('rule 6 incorrect: the twin starts with a byte-order mark', code == 1 and
                '[FAIL] rule 6: both files are UTF-8 without a byte-order mark: save each file as UTF-8 without a '
                'byte-order mark' in out, out))
tw.write_text(TW, encoding='utf-8')
twin_case('rule 7 incorrect: the twin has one line less', LINES[:text_at] + LINES[text_at + 1:],
          ['[FAIL] rule 7: the twin has as many lines as the English file',
           'translate the English file line for line, with one twin line for each English line'])
h = next(i for i, l in enumerate(LINES) if l.startswith('## ') and i > 10)
twin_case('rule 8 incorrect: the twin translates a heading', LINES[:h] + [LINES[h] + ' 譯名'] + LINES[h + 1:],
          ['[FAIL] rule 8: headings are identical, the title included: copy each heading of the English file into '
           'the twin as it is'])
f = next(i for i in range(len(LINES)) if doc.fence[i] and not LINES[i].lstrip().startswith(('```', '~~~')))
twin_case('rule 9 incorrect: the twin changes a line in a fence', LINES[:f] + [LINES[f] + ' 註解'] + LINES[f + 1:],
          ['[FAIL] rule 9: fenced blocks are byte-identical: copy each fenced block of the English file into the twin '
           'as it is'])
en_doc9 = cr.Doc(en)
c = next(i for i in range(len(LINES)) if i > 10 and cr.line_kind(doc, i).startswith('text/') and LINES[i].count('`') == 2
         and en_doc9.lines[i].count('`') == 2 and not doc.fence[i])
span = LINES[c][LINES[c].index('`'):LINES[c].rindex('`') + 1]
twin_case('rule 9 correct: the twin names an inline-code span one time more than the English section',
          LINES[:c] + [LINES[c] + f'（{span}）'] + LINES[c + 1:],
          ['[PASS] rule 9: every section has each of the inline-code spans of the English section, at least as often'], 0)
twin_case('rule 9 incorrect: the twin drops an inline-code span',
          LINES[:c] + [LINES[c].replace(span, span.strip('`'), 1)] + LINES[c + 1:],
          ['[FAIL] rule 9: every section has each of the inline-code spans of the English section, at least as often'])
twin_case('rule 10 incorrect: the twin links to the English file',
          LINES[:text_at] + [LINES[text_at] + f' 見 [英文]({en.name})。'] + LINES[text_at + 1:],
          ['[FAIL] rule 10: neither file links to the other: remove each link between the two files'])
tmpl_en = cr.Doc(cr.named_template(en))
shared = {l.strip() for j, l in enumerate(tmpl_en.lines) if l.strip() and not tmpl_en.fence[j]
          and j not in tmpl_en.head_at and not l.strip().startswith(('>', '|')) and not cr.PLACEHOLDER_RE.search(l)}
en_doc = cr.Doc(en)
s = next(i for i, l in enumerate(en_doc.lines) if l.strip() in shared and not en_doc.fence[i]
         and cr.line_kind(en_doc, i).startswith('text/'))
twin_case("rule 11 incorrect: the twin words a shared sentence otherwise than the template's twin",
          LINES[:s] + [LINES[s] + '另外的字'] + LINES[s + 1:],
          ["[WARN] rule 11: shared sentences the twin words otherwise than the template's twin"], 0)
flag = cr.flagged_renderings(KEEP)[0]
twin_case('rule 12 incorrect: the twin uses a rendering that the keep-English list flags',
          LINES[:text_at] + [LINES[text_at] + flag] + LINES[text_at + 1:],
          ["[WARN] rule 12: flagged renderings of the keep-English list in the twin's prose", f'line {text_at + 1}: {flag}'], 0)
tmpl_src = cr.named_template(en)
t12 = d / 't12'
t12.mkdir()
t12_en, t12_tw = copy_pair(tmpl_src.with_suffix(''), t12)
T12 = t12_tw.read_text(encoding='utf-8').split('\n')
j12 = next(j for j, l in enumerate(tmpl_en.lines) if l.strip() == en_doc.lines[s].strip())
T12[j12] = T12[j12] + flag
t12_tw.write_text('\n'.join(T12), encoding='utf-8')
tw.write_text('\n'.join(LINES[:s] + [LINES[s] + flag] + LINES[s + 1:]), encoding='utf-8')
code, out = run(d, *PAIR, '--template', str(t12_en))
results.append(("rule 12 exception: a shared sentence that the twin words as the template's twin is not read",
                "[PASS] rule 12: no flagged rendering of the keep-English list in the twin's prose" in out
                and "[PASS] rule 11: every shared sentence of the twin is worded as the template's twin words it" in out, out))
tw.write_text(TW, encoding='utf-8')
twin_case('rule 13 incorrect: English run into Chinese',
          LINES[:text_at] + [LINES[text_at] + '執行check之後'] + LINES[text_at + 1:],
          ['[WARN] rule 13: English run into Chinese with no space between them'], 0)

# rules 14 to 17
home = d / 'compile-skill'
(home / 'references').mkdir(parents=True)
for f in ('SKILL.md', 'README.md'):
    shutil.copy2(SKILLED / f, home / f)
h_en, h_tw = copy_pair(SKILL_RSDC, home / 'references')
SK = home / 'SKILL.md'
# No skill of common links its own RSDC, so the copy gets one line that does, with a citation of chapter 1.
SK.write_text(SK.read_text(encoding='utf-8')
              + '\nThe design is in [SkillCompiler-RSDC.md](references/SkillCompiler-RSDC.md), §1.2 *Core Vision*.\n',
              encoding='utf-8')
SKILL_TEXT, README_TEXT, HOME_TEXT = (x.read_text(encoding='utf-8') for x in (SK, home / 'README.md', h_en))
SKILL_ARGS = ('--rsdc', str(h_en), '--skill', str(SK))
code, out = run(d, *SKILL_ARGS)
results.append(('rules 14 to 17 correct: the SKILL.md of compile-skill and SkillCompiler-RSDC', code == 0 and all(s in out for s in (
    "[PASS] rule 14: the skill's frontmatter has a name",
    '[PASS] rule 14: the RSDC never names the skill "compile-skill"',
    "[PASS] rule 15: the skill cites no section of the RSDC's Design or Coding (chapters 3 and 4)",
    '[PASS] rule 15: every § citation names the heading of the section it cites',
    '[PASS] rule 16: SKILL.md keeps no "# Dataflow" section',
    "[PASS] rule 16: every linkStyle index of the skill's DFD names an edge that exists",
    '[PASS] rule 17: the skill links to SkillCompiler-RSDC.md')), out))


def skill_case(name, path, text, want, args=SKILL_ARGS):
    old = path.read_text(encoding='utf-8')
    path.write_text(text, encoding='utf-8')
    code, out = run(d, *args)
    results.append((name, code == 1 and all(s in out for s in want), out))
    path.write_text(old, encoding='utf-8')


skill_case('rule 14 incorrect: the RSDC names the skill', h_en, HOME_TEXT + '\nThe compile-skill skill runs this system.\n',
           ['[FAIL] rule 14: the RSDC never names the skill "compile-skill": remove each name, and tell what the system itself does'])
skill_case('rule 15 incorrect: the skill cites chapter 3', SK, cr.SKILL_CITE_RE.sub('§3.1', SKILL_TEXT, count=1),
           ["[FAIL] rule 15: the skill cites no section of the RSDC's Design or Coding (chapters 3 and 4): cite a section "
            'of chapter 1 or 2, which tell what the system does',
            '[FAIL] rule 15: every § citation names the heading of the section it cites'])
skill_case('rule 16 incorrect: SKILL.md keeps a "# Dataflow" section', SK, SKILL_TEXT + '\n# Dataflow\n\nThe steps.\n',
           ['[FAIL] rule 16: SKILL.md keeps no "# Dataflow" section',
            'move the Dataflow into the README.md beside SKILL.md'])
rd = README_TEXT.split('\n')
start = rd.index('## Dataflow')
close = next(i for i in range(next(i for i in range(start, len(rd)) if rd[i].startswith('```mermaid')) + 1, len(rd))
             if rd[i].startswith('```'))
skill_case('rule 16 incorrect: a linkStyle index names no edge', home / 'README.md',
           '\n'.join(rd[:close] + ['    linkStyle 999 stroke:#f00'] + rd[close:]),
           ["[FAIL] rule 16: every linkStyle index of the skill's DFD names an edge that exists: remove each index "
            'that has no edge, or correct it'])
skill_case('rule 17 incorrect: the skill does not link to its RSDC', SK,
           re.sub(r'\[([^\]]*)\]\([^)]*SkillCompiler-RSDC\.md\)', r'\1', SKILL_TEXT),
           ['[FAIL] rule 17: the skill links to SkillCompiler-RSDC.md: link SkillCompiler-RSDC.md from SKILL.md, where it names the RSDC'])
skill_case('rule 14 incorrect: --skill-name, and the RSDC names the skill', h_en,
           HOME_TEXT + '\nThe compile-skill skill runs this system.\n',
           ['[FAIL] rule 14: the RSDC never names the skill "compile-skill": remove each name'],
           args=('--rsdc', str(h_en), '--skill-name', 'compile-skill', '--work-dir', str(d / 'wd14')))
# rules 6 and 18 to 30: an RSDC alone, which runs the C4 export and the STE check, so each case takes a few seconds
sc = d / 'sc'
shutil.copytree(SKILL_RSDC.parent, sc)
SC = sc / 'SkillCompiler-RSDC.md'
SC_TEXT = SC.read_text(encoding='utf-8')
SC_LINES = SC_TEXT.split('\n')
ALONE = ('--rsdc', str(SC), '--work-dir', str(d / 'wd-alone'))
code, out = run(d, *ALONE)
results.append(('rules 6 and 18 to 30 correct: SkillCompiler-RSDC', code == 0 and all(s in out for s in (
    '[PASS] rule 6: UTF-8 without a byte-order mark',
    '[PASS] rule 6: every fenced block is closed',
    '[PASS] rule 18: no placeholder of the template is left',
    '[PASS] rule 18: no instruction line of the template is left',
    '[PASS] rule 19: the links to the standard are kept',
    '[PASS] rule 19: the header quote links the template it was written from, [[RSDC-Skill-System-tmp]]',
    '[PASS] rule 20: line 1 is the title',
    '[PASS] rule 20: no line links to the twin',
    '[PASS] rule 21: the four chapter headings, verbatim and in order',
    '[PASS] rule 21: sections are numbered N.M within their chapter, from 1, with no gap',
    '[PASS] rule 22: every section the template does not mark Optional is present',
    "[PASS] rule 22: sections follow the template's order",
    '[PASS] rule 22: no Directory Structure section',
    '[PASS] rule 24: chapter 1 names no inline code, URL path, file name or flag',
    '[PASS] rule 25: no forward reference',
    '[PASS] rule 26: the System Context embeds the System Context view of the C4 model',
    '[PASS] rule 26: every person and every external system of the System Context view is named',
    '[PASS] rule 27: the RSDC is in STE',
    '[PASS] rule 28: Invariants ends with the goals table',
    '[PASS] rule 28: the goals table has one row for each goal of 1.4, by its name',
    '[PASS] rule 29: every stage of the Dataflow has a component that performs it')) and
    '[WARN] rule 23' not in out and '[WARN] rule 30' not in out, out))
code, out = run(d, '--rsdc', str(copy_pair(APP, d)[0]), '--work-dir', str(d / 'wd-app'))
results.append(('rule 22 exception: an app template carries Directory Structure and Presentation Form', code == 0
                and '[PASS] rule 22: every section the template does not mark Optional is present' in out
                and 'rule 22: no Directory Structure section' not in out, out))


def at(heading):
    return SC_LINES.index(heading)


def alone_case(name, lines, want, code_want=1, raw=None):
    if raw is None:
        SC.write_text('\n'.join(lines), encoding='utf-8')
    else:
        SC.write_bytes(raw)
    code, out = run(d, *ALONE)
    results.append((name, (code_want is None or code == code_want) and all(s in out for s in want), out))
    SC.write_text(SC_TEXT, encoding='utf-8')


def insert(i, *new):
    return SC_LINES[:i] + list(new) + SC_LINES[i:]


vision = at('## 1.2 Core Vision') + 2
alone_case('rule 6 incorrect: the RSDC starts with a byte-order mark', None,
           ['[FAIL] rule 6: UTF-8 without a byte-order mark: save the file as UTF-8 without a byte-order mark'],
           raw=b'\xef\xbb\xbf' + SC_TEXT.encode('utf-8'))
alone_case('rule 18 incorrect: a placeholder of the template stays', insert(vision, 'The system is {SYSTEM}.', ''),
           ['[FAIL] rule 18: no placeholder of the template is left: replace each placeholder with the text that it '
            'stands for'])
alone_case('rule 19 incorrect: the link to data-types is gone', [l for l in SC_LINES if not l.startswith('> [[data-types]]')],
           ['[FAIL] rule 19: the links to the standard are kept: put each link back into the header quote'])
alone_case('rule 20 incorrect: a line links to the twin',
           insert(vision, 'The Chinese version is in [the twin](SkillCompiler-RSDC-tw.md).', ''),
           ['[FAIL] rule 20: no line links to the twin, SkillCompiler-RSDC-tw.md: remove each link to the twin'])
lines = list(SC_LINES)
lines[at('## 4.5 Defects')] = '## 4.6 Defects'
alone_case('rule 21 incorrect: a number of a section is missing', lines,
           ['[FAIL] rule 21: sections are numbered N.M within their chapter, from 1, with no gap: number the sections '
            'again - renumber_rsdc.py renumbers them and their citations', '4.6 where 4.5 was due'])
alone_case('rule 22 incorrect: a skill RSDC has a Directory Structure section',
           insert(at('# 4. Coding — "How should the code be written?"'), '## 3.5 Directory Structure', '', 'The files.', ''),
           ["[FAIL] rule 22: no Directory Structure section: where the programs sit is the skill's to say: remove the section"])
lines = list(SC_LINES)
lines[at('## 2.1 Terminology')], lines[at('## 2.2 Artifact Types')] = '## 2.1 Artifact Types', '## 2.2 Terminology'
alone_case("rule 22 incorrect: the sections are not in the template's sequence", lines,
           ["[FAIL] rule 22: sections follow the template's order: move the sections into the template's sequence"], None)
alone_case('rule 23 incorrect: a bullet in the old form', insert(vision, '* **Old**: a bullet in the old form.', ''),
           ['[WARN] rule 23: bullets in the old form'], None)
alone_case('rule 24 incorrect: chapter 1 names a program', insert(vision, 'The system runs `build.py`.', ''),
           ['[WARN] rule 24: chapter 1 names the code', 'inline code `build.py`'], None)
alone_case('rule 25 incorrect: chapter 1 cites a section of chapter 2', insert(vision, 'The rules are in 2.3.', ''),
           ['[FAIL] rule 25: no forward reference: every citation is of a chapter or section numbered before it: cite only '
            'a chapter or a section before this one, or move the text after what it cites'])
lines = [l.replace('- **Caller** —', '- **Requester** —', 1) if l.startswith('- **Caller** —') else l for l in SC_LINES]
alone_case('rule 26 incorrect: Terminology gives the person of the view another name', lines,
           ['[FAIL] rule 26: every person and every external system of the System Context view is named as Terminology '
            'or Artifact Types names it', 'name each one as Terminology or Artifact Types names it', 'Person: Caller'], None)
alone_case('rule 27 incorrect: a sentence that is not in STE', insert(vision, ' '.join(['The system examines the file'] * 9) + '.', ''),
           ['[FAIL] rule 27: the RSDC is in STE (the RSDC Standard: Write the RSDC in STE): check_ste.py --ste gives PASS: '
            'correct the RSDC for each [FAIL] line of check_ste.py'])
alone_case('rule 28 incorrect: the goals table has no row for a goal', [l for l in SC_LINES if not l.startswith('| No tokens |')],
           ['[FAIL] rule 28: the goals table has one row for each goal of 1.4, by its name: give each goal of 1.4 one row',
            'goal with no row: No tokens'])
first_stage = next(i for i in range(at('## 2.4 Dataflow'), len(SC_LINES)) if SC_LINES[i].startswith('- **Compile**'))
alone_case('rule 29 incorrect: no component does a stage', insert(first_stage, '- **Publish** puts the script on a server.'),
           ['[FAIL] rule 29: every stage of the Dataflow has a component that performs it - one with none is an activity '
            'nobody implemented: name the component that performs each stage', 'no component performs: Publish'], None)
lines = [l.replace(cr.VERIFY_HEADER, '| Claim | Rule | Proof | Performed by |') for l in SC_LINES]
alone_case('rule 30 incorrect: Verification Obligations has no table of the template', lines,
           ['[WARN] rule 30: Verification Obligations has no table | Claim | Rule | Proven by | Performed by |'], None)
# rules 31 to 42: the Dataflow and the C4 model of an RSDC alone
code, out = run(d, *ALONE)
results.append(('rules 31 to 42 correct: SkillCompiler-RSDC', code == 0 and all(s in out for s in (
    '[PASS] rule 31: the Dataflow has its 4 parts, in order, and no other',
    '[PASS] rule 31: the Dataflow lists its stages as it opens',
    '[PASS] rule 31: the Dataflow draws no diagram',
    '[PASS] rule 31: the Dataflow holds its read/write table',
    '[PASS] rule 32: the read/write table has a row of five cells for each piece of data',
    '[PASS] rule 32: every Type is external input, one-run data or record',
    '[PASS] rule 32: every name in Written by and Read by is a stage the Dataflow lists',
    '[PASS] rule 32: every Data is named as Terminology or Artifact Types defines it',
    '[PASS] rule 32: every stage the Dataflow lists is in the table',
    '[PASS] rule 33: no stage writes an external input',
    '[PASS] rule 33: only a record has a Made from',
    '[PASS] rule 33: every piece of data a Made from names is a row of the table',
    '[PASS] rule 33: the writer of a record reads every piece of data its Made from names',
    '[PASS] rule 34: in the read/write table, no record has more than one writer',
    '[PASS] rule 34: in the read/write table, every piece of data a stage reads is an external input',
    '[PASS] rule 35: the order part states: No stage reads what a later stage writes.',
    '[PASS] rule 35: the exception paths are Ending with nothing written, Stopping midway, Re-entering midway',
    '[PASS] rule 36: every linkStyle index names an edge that exists',
    '[PASS] rule 37: the Containers embed the Container view of the C4 model',
    '[PASS] rule 37: each subsection of the Components names its view and embeds that Component view',
    '[PASS] rule 37: every component of the Core Component Responsibilities names the view of the Components',
    '[PASS] rule 38: every component of the Core Component Responsibilities is a component of workspace.dsl',
    '[PASS] rule 38: every component of workspace.dsl is a component of the Core Component Responsibilities',
    '[PASS] rule 39: every view the Components and the Core Component Responsibilities name is a Component view',
    '[PASS] rule 39: every dynamic view of the Execution Flow is a dynamic view of workspace.dsl',
    '[PASS] rule 40: every embedded diagram is the view workspace.dsl exports now',
    '[PASS] rule 41: every read and write of the read/write table is a relationship of workspace.dsl',
    '[PASS] rule 41: every relationship of workspace.dsl between a component and an external input or a record')) and
    '[WARN] rule 42' not in out, out))


def replaced(old, new):
    assert SC_TEXT.count(old) == 1, old
    return SC_TEXT.replace(old, new).split('\n')


rw = at('### Read/Write Table')
alone_case('rule 31 incorrect: the Dataflow draws a diagram', insert(rw, '```mermaid', 'graph LR', '  A --> B', '```', ''),
           ['[FAIL] rule 31: the Dataflow draws no diagram', 'remove the diagram from the Dataflow'], None)
alone_case('rule 32 incorrect: a Type cell is not one of the three types',
           replaced('| decisions | one-run data |', '| decisions | input |'),
           ['[FAIL] rule 32: every Type is external input, one-run data or record: write one of these types in each Type cell'], None)
alone_case('rule 33 incorrect: a stage writes an external input',
           replaced('| Skill Source | external input | (person revising the skill) |', '| Skill Source | external input | Compile |'),
           ['[FAIL] rule 33: no stage writes an external input - a role that changes one by hand is in brackets: remove the '
            'stage from Written by, or make the data one-run data or a record'], None)
no_source = replaced('| decisions | one-run data | person compiling |', '| decisions | one-run data | — |')
alone_case('rule 34 incorrect: data with no source, which no paragraph names', no_source,
           ['[FAIL] rule 34: the read/write table shows data with no source, and the Data Read/Write Rules do not name it '
            'under **A defect by the has-a-source rule.**: correct the table, or name each piece of data in that paragraph'], None)
rules_at = no_source.index('### Data Read/Write Rules') + 2
alone_case('rule 34 incorrect: data with no source, which the paragraph names',
           no_source[:rules_at] + ['**A defect by the has-a-source rule.** Nothing writes decisions.', ''] + no_source[rules_at:],
           ['[WARN] rule 34: the read/write table shows data with no source, named under **A defect by the has-a-source rule.**'],
           None)
alone_case('rule 35 incorrect: an exception path is missing', [l for l in SC_LINES if not l.startswith('- **Re-entering midway**')],
           ['[FAIL] rule 35: the exception paths are Ending with nothing written, Stopping midway, Re-entering midway: give '
            'each exception path in bold, as the template gives it', 'Re-entering midway'], None)
alone_case('rule 36 incorrect: a linkStyle index has no edge', insert(ctx_at := next(
    i for i in range(at('## 2.3 System Context'), len(SC_LINES)) if SC_LINES[i].startswith('```mermaid')) + 2,
    '  linkStyle 99 stroke:#f00'),
           ['[FAIL] rule 36: every linkStyle index names an edge that exists: remove each index that has no edge, or correct it'],
           None)
alone_case('rule 37 incorrect: a component gives no view',
           replaced('the first part of Compile, and that is in the view `Components-scripts`.', 'the first part of Compile.'),
           ['[FAIL] rule 37: every component of the Core Component Responsibilities names the view of the Components that '
            'draws it: name, in each component, the view of the Components that draws it', 'Source Scanner: names no view'], None)
alone_case('rule 38 incorrect: a component gives files that no component of the model has',
           replaced('- **Contract Checker**, the file `scripts/check_compiled.py`', '- **Contract Checker**, the file `scripts/publish.py`'),
           ['[FAIL] rule 38: every component of the Core Component Responsibilities is a component of workspace.dsl with the same '
            'files: give each component the files that its source property gives in the model'], None)
alone_case('rule 39 incorrect: the Execution Flow gives a dynamic view that the model does not have',
           replaced('`Dynamic-checkCompiled-check`', '`Dynamic-publish`'),
           ['[FAIL] rule 39: every dynamic view of the Execution Flow is a dynamic view of workspace.dsl: name only a dynamic '
            'view of the model, or add the view to the model', '`Dynamic-publish`'], None)
cont = next(i for i in range(at('## 3.1 Containers'), len(SC_LINES)) if SC_LINES[i].startswith('```mermaid'))
lines = list(SC_LINES)
lines[cont + 2] = lines[cont + 2] + ' %% an old export'
alone_case('rule 40 incorrect: an embedded diagram is not the export of now', lines,
           ['[FAIL] rule 40: every embedded diagram is the view workspace.dsl exports now, as `structurizr export -format '
            'mermaid` writes it: export each view again, and embed it'], None)
credentials = '| Credentials | external input | — | — | Run a step |'
for name41, writer, warned in (('rule 41 exception: the copies of rules that the keeper writes need no element', '(keeper)', False),
                               ('rule 41 incorrect: an external input that no element is named as', '—', True)):
    SC.write_text('\n'.join(replaced(credentials, credentials + f'\n| Rule copies | external input | {writer} | — | Run a step |')),
                  encoding='utf-8')
    code, out = run(d, *ALONE)
    block = re.search(r'\[WARN\] rule 41: external inputs and records[^\n]*\n((?:\s+line [^\n]*\n)*)', out)
    results.append((name41, bool(block and 'Rule copies' in block.group(1)) == warned, out))
    SC.write_text(SC_TEXT, encoding='utf-8')
alone_case('rule 29 incorrect: CLI names no component as the program',
           [l.replace('**, the program `', '** is the program `') for l in SC_LINES],
           ['[WARN] rule 29: CLI names no component as "- **Component Name**, the program `file`"'], None)
alone_case('rule 41 incorrect: the model relates a component with data that no stage of it reads',
           replaced('| Workspace configuration | external input | — | — | Compile, Verify, Run a step |',
                    '| Workspace configuration | external input | — | — | Run a step |'),
           ['[FAIL] rule 41: every relationship of workspace.dsl between a component and an external input or a record is a '
            'read or a write of the read/write table, by a stage the component performs: add the read or the write to the '
            'table, or remove the relationship from the model'], None)
DSL = sc / 'c4' / 'workspace.dsl'
DSL_TEXT = DSL.read_text(encoding='utf-8')
DSL.unlink()
code, out = run(d, *ALONE)
results.append(('rule 42 incorrect: no C4 model beside the RSDC',
                '[WARN] rule 42: no C4 model beside the RSDC - the comparison with c4/workspace.dsl is skipped' in out
                and 'rule 38:' not in out, out))
DSL.write_text(re.sub(r'(?m)^\s*"source" "scripts/\w+\.py"\n', '', DSL_TEXT), encoding='utf-8')
code, out = run(d, *ALONE)
results.append(('rule 42 incorrect: the components of the model name no file',
                '[WARN] rule 42: the components of workspace.dsl name no file' in out and 'rule 38:' not in out, out))
DSL.write_text(DSL_TEXT, encoding='utf-8')

# rule 43: the "runs" lines of 2.9 of the app pair
d43 = d / 'rule43'
d43.mkdir()
en43, tw43 = copy_pair(APP, d43)
EN43 = en43.read_text(encoding='utf-8')
PASS43 = '[PASS] rule 43: each stage that a "runs", "it calculates the results of" or "These stages are" line of the CLI or the HTTP API names is a stage of the Dataflow, or "no stage"'
FAIL43 = ('[FAIL] rule 43: each stage that a "runs", "it calculates the results of" or "These stages are" line of the CLI or the HTTP API names is a stage of the Dataflow, or "no stage": '
          'give the name of the stage as the Dataflow lists it, or correct the Dataflow')


def runs_case(name, old, new, want, absent=None):
    assert EN43.count(old) == 1, old
    en43.write_text(EN43.replace(old, new), encoding='utf-8')
    code, out = run(d43, '--rsdc', str(en43), '--work-dir', str(d43 / 'wd'))
    results.append((name, all(s in out for s in want) and (absent is None or absent not in out), out))
    en43.write_text(EN43, encoding='utf-8')


runs_case('rule 43 correct: one stage, and no stage', '`GET /healthz` — runs no stage.', '`GET /healthz` — runs no stage.', [PASS43])
runs_case('rule 43 correct: two stages, quotes and a condition', '`GET /` — runs Show the page.',
          '`GET /` — runs "Show the page" when the page is not in the cache, or with `refresh=1`, and Read the statuses.', [PASS43])
runs_case('rule 43 incorrect: a stage that the Dataflow does not list', '`GET /healthz` — runs no stage.',
          '`GET /healthz` — runs Report health.', [FAIL43, 'Report health'])
runs_case('rule 43 incorrect: the second stage after "and" is not a stage', '`GET /` — runs Show the page.',
          '`GET /` — runs Show the page and Read the status.', [FAIL43, ': Read the status'], absent=': Show the page')
runs_case('rule 43 correct: "No stage" at the start of the sentence', '`GET /healthz` — runs no stage.',
          '`GET /healthz` — runs No stage.', [PASS43])
runs_case('rule 43 incorrect: a name in quotes that is not a stage', '`GET /healthz` — runs no stage.',
          '`GET /healthz` — runs "Report health".', [FAIL43, 'Report health'])
runs_case('rule 43 incorrect: a name that starts with a stage name', '`GET /` — runs Show the page.',
          '`GET /` — runs Show the pages.', [FAIL43, ': Show the pages'])
en43.write_text(EN43.replace('`GET /healthz` — runs no stage.', '`GET /healthz` — runs Report health.'), encoding='utf-8')
code, out = run(d43, '--rsdc', str(en43), '--tw', str(tw43))
results.append(('rule 43 exception: --tw checks the pair, and not this rule', 'rule 43' not in out, out))
en43.write_text(EN43, encoding='utf-8')

# rule 43 on a skill RSDC: its 2.9 says "— it calculates the results of X", or "These stages are X" on the next line
s43 = d / 'rule43s'
s43.mkdir()
sk43, _ = copy_pair(SKILL_RSDC, s43)
SK43 = sk43.read_text(encoding='utf-8')
CALC = '— it calculates the results of Check freshness, Introspect and Run a step.'


def skill_runs_case(name, new, want, absent=None):
    assert SK43.count(CALC) == 1
    sk43.write_text(SK43.replace(CALC, new), encoding='utf-8')
    code, out = run(s43, '--rsdc', str(sk43), '--work-dir', str(s43 / 'wd'))
    results.append((name, all(s in out for s in want) and (absent is None or absent not in out), out))
    sk43.write_text(SK43, encoding='utf-8')


skill_runs_case('rule 43 correct: a skill RSDC calculates the results of three stages', CALC, [PASS43])
skill_runs_case('rule 43 incorrect: a skill RSDC calculates the results of a stage that the Dataflow does not list',
                '— it calculates the results of Check freshness, Inspect and Run a step.', [FAIL43, ': Inspect'],
                absent=': Check freshness')
skill_runs_case('rule 43 correct: the stages on the next line, as "These stages are"',
                '— it calculates the results of three stages.\n  These stages are Check freshness, Introspect and Run a step.',
                [PASS43])
skill_runs_case('rule 43 incorrect: a name on the "These stages are" line that is not a stage',
                '— it calculates the results of three stages.\n  These stages are Check freshness, Introspect and Run steps.',
                [FAIL43, ': Run steps'])
shutil.rmtree(d)

bad = 0
for name, ok, out in results:
    print(f'{"[PASS]" if ok else "[FAIL]"} {name}')
    if not ok:
        bad += 1
        print('     ' + out.strip().replace('\n', '\n     ')[-1500:])
print(f'{len(results) - bad} of {len(results)} cases passed')
sys.exit(1 if bad else 0)
