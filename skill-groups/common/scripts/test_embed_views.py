#!/usr/bin/env python3
"""Test embed_views.py, which puts each view of a C4 model into a document.

The cases make a document and a views directory in a new temporary directory. A placeholder in a
mermaid block must become the view file, unchanged; a placeholder with no view file, or outside a
mermaid block, must stop the script, and the document must stay as it was.

Run it after a change to embed_views.py:

  python3 test_embed_views.py

Every case prints one line, [PASS] or [FAIL], each failure followed by the lines the script gave.
It writes only into the temporary directory it makes.
Exit status: 0 every case passed; 1 a case failed.
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'embed_views.py'
VIEW = 'graph TB\n  a["Person"] --> b["System"]\n'
DOC = '# X - RSDC\n\n```mermaid\n{VIEW:SystemContext}\n```\n\nText {VIEW:SystemContext} in a line stays.\n'

root = Path(tempfile.mkdtemp())
views = root / 'views'
views.mkdir()
(views / 'structurizr-SystemContext.mmd').write_text(VIEW, encoding='utf-8')
results = []


def run(doc_text):
    doc = root / 'doc.md'
    doc.write_text(doc_text, encoding='utf-8')
    r = subprocess.run([sys.executable, str(SCRIPT), '--doc', str(doc), '--views', str(views)],
                       capture_output=True, text=True, encoding='utf-8')
    return r.returncode, r.stdout + r.stderr, doc.read_text(encoding='utf-8')


code, out, got = run(DOC)
want = DOC.replace('```mermaid\n{VIEW:SystemContext}\n```', '```mermaid\n' + VIEW.rstrip('\n') + '\n```')
results.append(('correct: the placeholder in a mermaid block becomes the view file, unchanged', code == 0 and got == want, out))
results.append(('correct: a placeholder inside a line of text is not one', 'Text {VIEW:SystemContext} in a line stays.' in got, out))
code, out, got2 = run(got)
results.append(('correct: a document with no placeholder stays as it is', code == 0 and got2 == got and '0 view(s)' in out, out))
bad = DOC.replace('{VIEW:SystemContext}\n```', '{VIEW:Containers}\n```')
code, out, got = run(bad)
results.append(('incorrect: a placeholder with no view file gives exit 1 and writes nothing',
                code == 1 and got == bad and 'has no view file' in out, out))
bad = '# X\n\n{VIEW:SystemContext}\n'
code, out, got = run(bad)
results.append(('incorrect: a placeholder outside a mermaid block gives exit 1 and writes nothing',
                code == 1 and got == bad and 'is not inside a mermaid block' in out, out))
bad = '# X\n\n```text\n{VIEW:SystemContext}\n```\n'
code, out, got = run(bad)
results.append(('incorrect: a placeholder in a block that is not mermaid gives exit 1', code == 1 and got == bad, out))
r = subprocess.run([sys.executable, str(SCRIPT), '--doc', str(root / 'none.md'), '--views', str(views)],
                   capture_output=True, text=True, encoding='utf-8')
results.append(('incorrect: a document that is not there gives exit 2', r.returncode == 2, r.stdout + r.stderr))

# a relative path is read from the workspace root, not from the current directory
ws = root / 'ws'
(ws / 'deep' / 'er').mkdir(parents=True)
(ws / 'config.yaml').write_text('skillGroups:\n  common: x\n', encoding='utf-8')
shutil.copytree(views, ws / 'v')
(ws / 'd.md').write_text(DOC, encoding='utf-8')
r = subprocess.run([sys.executable, str(SCRIPT), '--doc', 'd.md', '--views', 'v'], cwd=ws / 'deep' / 'er',
                   capture_output=True, text=True, encoding='utf-8')
results.append(('correct: relative paths from a subdirectory are read from the workspace root', r.returncode == 0
                and (ws / 'd.md').read_text(encoding='utf-8') == want, r.stdout + r.stderr))
(ws / 'd.md').write_text(DOC, encoding='utf-8')
r = subprocess.run([sys.executable, str(SCRIPT), '--doc', 'd.md', '--views', 'v', '--workspace', str(ws)], cwd=root,
                   capture_output=True, text=True, encoding='utf-8')
results.append(('correct: --workspace names the root', r.returncode == 0
                and (ws / 'd.md').read_text(encoding='utf-8') == want, r.stdout + r.stderr))
r = subprocess.run([sys.executable, str(SCRIPT), '--doc', 'd.md', '--views', 'v', '--workspace', str(views)], cwd=root,
                   capture_output=True, text=True, encoding='utf-8')
results.append(('incorrect: --workspace with no config.yaml gives exit 2', r.returncode == 2
                and 'no config.yaml with skillGroups' in r.stderr, r.stdout + r.stderr))

shutil.rmtree(root, ignore_errors=True)
bad = 0
for name, ok, out in results:
    print(f'{"[PASS]" if ok else "[FAIL]"} {name}')
    if not ok:
        bad += 1
        print('\n'.join('     ' + l for l in out.strip().split('\n')[:6]))
print(f'{len(results) - bad} of {len(results)} cases passed')
sys.exit(1 if bad else 0)
