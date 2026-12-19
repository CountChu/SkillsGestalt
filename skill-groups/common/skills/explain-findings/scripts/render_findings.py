"""Step 2 of explain-findings runs this script, Step 4 runs it with --answers, and Step 0 of the answers command
runs it with --runs, as render_findings.md tells.

It reads findings.yaml, reads each excerpt from its file as it is now or from its file at a git revision,
and writes findings.html and highlights.yaml in the output directory.
A finding with options is a question: the page shows its options, and review_server.js keeps the answers that the
user picks in answers.json. With --answers, the script writes nothing: it prints the answer of each question.
With --runs, it writes nothing: it prints the runs of explain-findings, newest first, as JSON.
It exits 2, and writes nothing, when findings.yaml has a wrong shape, or when an excerpt names a file, a revision,
a line range or a highlighted line that is not there.
"""
import argparse
import html
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import yaml

for _stream in (sys.stdout, sys.stderr):  # a Windows console or pipe can be cp1252: print the Chinese text as UTF-8
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8")

LANGS = {"md": "Markdown", "py": "Python", "yaml": "YAML", "mermaid": "Mermaid", "text": "Text"}
FINDING_KEYS = ("n", "kind", "title", "state", "plain")
ID_RE = re.compile(r"^[A-Za-z0-9._+-]+$")
ANSWERS = "answers.json"
E = html.escape

# The words of the page that come with the options, in the language of the page; labels in findings.yaml can change each.
WORDS = {
    "en": {
        "explain": "Explain in plain words", "recommended": "Recommended", "picked": "Picked", "rec_mark": " (recommended)", "all_rec": "Pick each recommended option",
        "comment": "Comment (can be empty)",
        "saved": "Saved", "saving": "Saving…", "save_now": "Save the current choices",
        "not_saved": "Not saved yet: the options picked now are only the recommended ones. Change a question, or press Save the current choices.",
        "can_save": "The server saves each change into answers.json. When you are done, tell the agent.",
        "no_save": "This page cannot save: tell the agent your choices in the chat, such as \"all recommended\" or \"3: B\".",
        "save_fail": "The page could not save: ", "answers_of": " - the answers:", "note": "; comment: ",
    },
    "zh": {
        "explain": "白話解釋", "recommended": "建議", "picked": "目前選的", "rec_mark": "（建議）", "all_rec": "全部選建議",
        "comment": "補充（可空白）",
        "saved": "已存", "saving": "存檔中…", "save_now": "存下目前的選擇",
        "not_saved": "尚未儲存：現在勾的只是預先選好的建議。改任一題，或按「存下目前的選擇」，才會存進 answers.json。",
        "can_save": "每次改動，server 都會存進 answers.json。選好之後，跟 agent 說「選好了」。",
        "no_save": "這一頁不能存：請在 chat 告訴 agent 你的選擇，例如「全部建議」或「3 選 B」。",
        "save_fail": "這一頁沒存成：", "answers_of": " 的回答：", "note": "；補充：",
    },
}


def page_words(data: dict) -> dict:
    """The words of the page: the five labels of a finding, English by default, and the words of the options, in
    the language of the page; labels in findings.yaml change each of them."""
    labels = data.get("labels") or {}
    w = {"where": "Where", "fix": "Fix", "state": "State", "kind": "Kind", "finding": "Finding"}
    w.update(WORDS["zh" if str(data.get("lang", "en")).lower().startswith("zh") else "en"])
    w.update({k: str(v) for k, v in labels.items() if k in w})
    return w


def letter(k: int) -> str:
    return chr(ord("A") + k)


def check_options(f: dict, n: str, errors: list) -> list | None:
    """The options of a finding, as (label, description) pairs; None when it has none, or after an error."""
    if "options" not in f:
        return None
    opts = f["options"]
    if not isinstance(opts, list) or len(opts) < 2:
        errors.append(f"finding {n}: options must be a list of two or more options")
        return None
    if not ID_RE.match(n):
        errors.append(f"finding {n}: a finding with options needs an n of letters, digits and . _ + - only")
        return None
    out = []
    for k, o in enumerate(opts):
        if not isinstance(o, dict) or not str(o.get("label") or "").strip():
            errors.append(f"finding {n}: option {letter(k)} has no label")
            return None
        out.append((str(o["label"]).strip(), str(o.get("description") or "").strip()))
    return out


def is_workspace(d: Path) -> bool:
    """d holds a config.yaml that has a skillGroups mapping, as save_step.py finds the root of a workspace."""
    cfg = d / "config.yaml"
    try:
        doc = yaml.safe_load(cfg.read_text(encoding="utf-8")) if cfg.is_file() else None
    except (OSError, UnicodeDecodeError, yaml.YAMLError):
        return False
    return isinstance(doc, dict) and isinstance(doc.get("skillGroups"), dict)


def workspace_root(given: str | None) -> Path | None:
    """--root, or else the nearest directory, from the current directory up, whose config.yaml has skillGroups."""
    if given:
        root = Path(given).expanduser().resolve()
        return root if is_workspace(root) else None
    here = Path.cwd().resolve()
    return next((d for d in [here, *here.parents] if is_workspace(d)), None)


def read_excerpt(ex: dict, root: Path, where: str, errors: list) -> list:
    """The lines of one excerpt, as (line number, text) pairs, or [] after an error."""
    if "text" in ex:
        if "file" in ex or "rev" in ex or "lines" in ex:
            errors.append(f"{where}: give text, or file and lines, not both")
            return []
        return [(None, t) for t in str(ex["text"]).rstrip("\n").split("\n")]
    if "file" not in ex or "lines" not in ex:
        errors.append(f"{where}: give text, or file and lines")
        return []
    lines = ex["lines"]
    if not (isinstance(lines, list) and len(lines) == 2 and all(isinstance(n, int) for n in lines)
            and 1 <= lines[0] <= lines[1]):
        errors.append(f"{where}: lines must be [first, last], with 1 <= first <= last")
        return []
    path = ex["file"]
    if ex.get("rev"):
        out = subprocess.run(["git", "-C", str(root), "show", f"{ex['rev']}:{path}"],
                             capture_output=True, text=True, encoding="utf-8")
        if out.returncode != 0:
            errors.append(f"{where}: git show {ex['rev']}:{path} failed: {out.stderr.strip()}")
            return []
        text = out.stdout
    else:
        f = root / path
        if not f.is_file():
            errors.append(f"{where}: {path} is not a file of the workspace")
            return []
        text = f.read_text(encoding="utf-8")
    all_lines = text.split("\n")
    if text.endswith("\n"):
        all_lines.pop()
    first, last = lines
    if last > len(all_lines):
        errors.append(f"{where}: {path} has {len(all_lines)} lines, and lines gives {first} to {last}")
        return []
    return [(n, all_lines[n - 1]) for n in range(first, last + 1)]


def check_highlight(ex: dict, got: list, where: str, errors: list) -> list:
    hl = ex.get("highlight", [])
    if not (isinstance(hl, list) and all(isinstance(n, int) for n in hl)):
        errors.append(f"{where}: highlight must be a list of line numbers")
        return []
    keys = [n if n is not None else i for i, (n, _) in enumerate(got, 1)]
    for n in hl:
        if n not in keys:
            errors.append(f"{where}: highlight {n} is not in the lines of the excerpt ({keys[0]} to {keys[-1]})")
    return hl


# ---- formatting --------------------------------------------------------------------------------------------

def md_inline(t: str) -> str:
    out = []
    for k, part in enumerate(str(t).split("`")):
        if k % 2:
            out.append(f"<code>{E(part)}</code>")
        else:
            x = E(part)
            x = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", x)
            x = re.sub(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", lambda m: f"<a>{m.group(2) or m.group(1)}</a>", x)
            x = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"<a>\1</a>", x)
            out.append(x)
    return "".join(out)


def md_line(t: str) -> str:
    ind, dash, num, rest = re.match(r"^(\s*)(?:(-)\s+|(\d+)\.\s+)?(.*)$", t).groups()
    level = len(ind.expandtabs(4)) / 2
    mark = "•" if dash else (f"{num}." if num else "")
    pad = level * 1.1 + (1.4 if mark else 0)
    head = f"<span class='mk'>{mark}</span>" if mark else ""
    return f"<div class='md' style='padding-left:{pad:.1f}em'>{head}{md_inline(rest) or '&nbsp;'}</div>"


PY_KEYWORDS = re.compile(r"\b(def|return|import|from|class|for|in|if|else|elif|not|and|or|None|True|False|with|as|"
                         r"lambda|raise|try|except|while|yield)\b")


def py_code(s: str) -> str:
    m = re.search(r"#.*$", s)
    code, comment = (s[:m.start()], s[m.start():]) if m else (s, "")
    x = E(code)
    x = re.sub(r"(r?&quot;.*?&quot;|r?&#x27;.*?&#x27;)", r"<span class='s'>\1</span>", x)
    x = PY_KEYWORDS.sub(r"<span class='k'>\1</span>", x)
    return x + (f"<span class='c'>{E(comment)}</span>" if comment else "")


def py_lines(texts: list) -> list:
    out, in_doc = [], False
    for line in texts:
        res, s = "", line
        while s:
            i = s.find('"""')
            if in_doc:
                if i < 0:
                    res += f"<span class='s'>{E(s)}</span>"
                    s = ""
                else:
                    res += f"<span class='s'>{E(s[:i + 3])}</span>"
                    s, in_doc = s[i + 3:], False
            elif i < 0:
                res += py_code(s)
                s = ""
            else:
                res += py_code(s[:i]) + "<span class='s'>&quot;&quot;&quot;</span>"
                s, in_doc = s[i + 3:], True
        out.append(res)
    return out


def yaml_line(line: str) -> str:
    m = re.search(r"\s#\s.*$", line)
    body, comment = (line[:m.start()], line[m.start():]) if m else (line, "")
    kv = re.match(r"^(\s*-?\s*)([\w.-]+)(:)(.*)$", body)
    x = (E(kv.group(1)) + f"<span class='key'>{E(kv.group(2))}</span>:<span class='val'>{E(kv.group(4))}</span>"
         if kv else E(body))
    return x + (f"<span class='ann'>{E(comment)}</span>" if comment else "")


def mermaid_line(line: str) -> str:
    x = re.sub(r"^(\s*)(\w+)", r"\1<span class='key'>\2</span>", E(line))
    return re.sub(r"(&quot;.*?&quot;)", r"<span class='s'>\1</span>", x)


TABLE_SEP_RE = re.compile(r"^\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")


def cells(line: str) -> list:
    body = line.strip()
    body = body[1:] if body.startswith("|") else body
    body = body[:-1] if body.endswith("|") and not body.endswith("\\|") else body
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", body)]


def md_blocks(text: str) -> str:
    """The explain text of a finding: #### and ### headings, tables, fenced code blocks, and lines that md_line
    draws - paragraphs, bullets, numbers and indents - each with inline Markdown."""
    lines = str(text).rstrip("\n").split("\n")
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith("```"):
                j += 1
            out.append("<pre class='pre'>" + E("\n".join(lines[i + 1:j])) + "</pre>")
            i = j + 1
            continue
        m = re.match(r"^(#{3,4}) +(.*)$", line)
        if m:
            out.append(f"<div class='ph'>{md_inline(m.group(2))}</div>")
            i += 1
            continue
        if line.strip().startswith("|") and i + 1 < len(lines) and TABLE_SEP_RE.match(lines[i + 1].strip()):
            head, rows, j = cells(line), [], i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                rows.append(cells(lines[j]))
                j += 1
            th = "".join(f"<th>{md_inline(c)}</th>" for c in head)
            tb = "".join("<tr>" + "".join(f"<td>{md_inline(c)}</td>" for c in r) + "</tr>" for r in rows)
            out.append(f"<table class='pt'><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table>")
            i = j
            continue
        out.append("<div class='gap'></div>" if not line.strip() else md_line(line))
        i += 1
    return "".join(out)


def render_excerpt(ex: dict, got: list, hl: list) -> str:
    lang = ex.get("lang", "text")
    texts = [t for _, t in got]
    if lang == "md":
        cells = [md_line(t) for t in texts]
    else:
        if lang == "py":
            bodies = py_lines(texts)
        elif lang == "yaml":
            bodies = [yaml_line(t) for t in texts]
        elif lang == "mermaid":
            bodies = [mermaid_line(t) for t in texts]
        else:
            bodies = [E(t) for t in texts]
        cells = [f"<div class='code'>{b or '&nbsp;'}</div>" for b in bodies]
    rows = []
    for i, ((n, _), cell) in enumerate(zip(got, cells), 1):
        key = n if n is not None else i
        on = " hl" if key in hl else ""
        rows.append(f"<div class='row{on}'><div class='ln'>{n if n is not None else ''}</div>"
                    f"<div class='tx'>{cell}</div></div>")
    box = "box md-box" if lang == "md" else "box code-box"
    return f"<div class='{box}'>{''.join(rows)}</div>"


CSS = """
body{font-family:-apple-system,'PingFang TC','Noto Sans TC',sans-serif;max-width:980px;margin:24px auto;padding:0 16px;line-height:1.65;color:#1f2328}
h1{font-size:22px;margin-bottom:4px} .sub{color:#57606a;margin-top:0}
.card{border:1px solid #d0d7de;border-radius:10px;padding:16px 18px;margin:18px 0;background:#fff}
.hd{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.num{font-weight:700;font-size:18px} .ttl{font-weight:700;font-size:17px}
.tag{font-size:12px;padding:2px 8px;border-radius:999px;border:1px solid}
.k0{color:#cf222e;border-color:#cf222e;background:#ffebe9}
.k1{color:#9a6700;border-color:#d4a72c;background:#fff8c5}
.k2{color:#57606a;border-color:#8c959f;background:#f6f8fa}
.k3{color:#0969da;border-color:#54aeff;background:#ddf4ff}
.k4{color:#8250df;border-color:#c297ff;background:#fbefff}
.k5{color:#1a7f37;border-color:#4ac26b;background:#dafbe1}
.state{font-size:13px;color:#0969da;margin:6px 0 2px}
.plain{margin:8px 0}
.lbl{font-size:13px;font-weight:600;color:#57606a;margin:12px 0 4px;display:flex;align-items:flex-start;gap:12px}
.lbl-t{flex:1;min-width:0}
.box{border:1px solid #30363d;border-radius:6px;overflow:hidden;background:#0d1117;color:#e6edf3}
.lang{flex:none;white-space:nowrap;font-size:11px;font-weight:400;color:#8c959f;line-height:20px}
.code-box{background:#0d1117}
.row{display:flex;align-items:flex-start}
.row.hl{background:rgba(187,128,9,.25);box-shadow:inset 3px 0 0 #d29922}
.ln{flex:0 0 46px;text-align:right;padding:3px 8px 3px 0;color:#6e7681;font:12px ui-monospace,SFMono-Regular,Menlo,monospace;border-right:1px solid #30363d;user-select:none}
.tx{flex:1;padding:3px 12px;min-width:0}
.code{font:12.5px/1.55 ui-monospace,SFMono-Regular,Menlo,monospace;white-space:pre-wrap;word-break:break-word}
.md{font-size:14px;line-height:1.6;position:relative;word-break:break-word}
.md .mk{position:absolute;margin-left:-1.3em;color:#7d8590}
code{font:12.5px ui-monospace,Menlo,monospace;background:rgba(175,184,193,.25);padding:1px 4px;border-radius:4px}
.box code{background:rgba(110,118,129,.4);color:#e6edf3}
.md a{color:#4493f8;text-decoration:underline}
.s{color:#a5d6ff} .k{color:#ff7b72} .c{color:#8b949e;font-style:italic}
.key{color:#79c0ff} .val{color:#7ee787} .ann{color:#ffa657;font-weight:600}
.meta{font-size:13.5px;margin-top:10px} .meta b{color:#24292f}
table{border-collapse:collapse;width:100%;font-size:14px;margin-top:8px}
td,th{border:1px solid #d0d7de;padding:6px 8px;text-align:left} th{background:#f6f8fa}
.srcl{margin:-2px 0 4px;font-size:12px;word-break:break-all} a.src{color:#0969da;text-decoration:none} a.src:hover{text-decoration:underline}
#status{font-size:14px;margin:6px 0 10px;color:#1a7f37} #status.warn{color:#9a6700}
.opts{margin-top:12px;border-top:1px solid #d0d7de;padding-top:8px}
label.opt{display:block;margin:6px 0;cursor:pointer} label.opt small{display:block;margin-left:26px;color:#57606a;font-size:13.5px}
.rec{color:#1a7f37;font-weight:600}
textarea{width:100%;box-sizing:border-box;font:inherit} textarea.cm{height:44px;margin-top:6px}
button{font:inherit;padding:5px 14px;margin:8px 8px 4px 0;cursor:pointer}
.plainbar{margin:2px 0 6px} .pb{border:1px solid #8250df;background:transparent;color:#8250df;border-radius:5px;padding:2px 10px;margin:0;font-size:13px}
.pb.on{background:#8250df;color:#fff}
.explain{margin:4px 0 10px;padding:8px 12px;border:1px solid #d0d7de;border-left:3px solid #8250df;border-radius:6px;background:#fbfaff}
.explain .ph{font-weight:700;margin:10px 0 2px} .explain .ph:first-child{margin-top:0} .explain .gap{height:6px}
.explain .md .mk{color:#57606a} .explain .md a{color:#0969da}
.explain table.pt{margin:6px 0;font-size:13.5px} .explain .pre{background:#f6f8fa;border:1px solid #d0d7de;border-radius:6px;padding:6px 10px;font:12.5px ui-monospace,Menlo,monospace;white-space:pre-wrap}
"""

# The page asks for the saved answers, and saves each change and each press of a save button; served by review_server.js,
# a file:line link opens the file there.
SCRIPT = r"""
const D = JSON.parse(document.getElementById('ef-data').textContent);
document.querySelectorAll('.pb').forEach(b => b.addEventListener('click', () => {
  const box = b.parentElement.nextElementSibling;
  box.hidden = !box.hidden;
  b.classList.toggle('on', !box.hidden);
}));
const W = D.words, served = location.protocol.startsWith('http');
const st = document.getElementById('status');
let timer = null;
const L = k => String.fromCharCode(65 + k);
function picked(i) { const r = document.querySelector(`input[name="q${i}"]:checked`); return r ? +r.value : -1; }
function comment(i) { return document.getElementById('c' + i).value.trim(); }
function refresh() {
  D.questions.forEach((q, i) => { const j = picked(i); document.getElementById('p' + i).textContent = j < 0 ? '—' : `${L(j)}. ${q.options[j]}`; });
}
function save() {
  if (!served) return;
  clearTimeout(timer);
  st.className = ''; st.textContent = W.saving;
  timer = setTimeout(() => {
    const a = {};
    D.questions.forEach((q, i) => { const j = picked(i), c = comment(i); if (j >= 0 || c) a[q.id] = { c: j < 0 ? '' : L(j), comment: c }; });
    fetch('answers', { method: 'PUT', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ answers: a }) })
      .then(r => r.json().then(j => ({ ok: r.ok, j })))
      .then(({ ok, j }) => { st.className = ok ? '' : 'warn'; st.textContent = ok ? `${W.saved} ${j.updated}. ${W.can_save}` : W.save_fail + j.error; })
      .catch(e => { st.className = 'warn'; st.textContent = W.save_fail + e; });
  }, 300);
}
function changed() { refresh(); save(); }
if (served) {
  document.querySelectorAll('a.src').forEach(a => {
    a.href = `/src/${a.dataset.file.split('/').map(encodeURIComponent).join('/')}?l=${a.dataset.l}&e=${a.dataset.e}#L${a.dataset.l}`;
    a.target = '_blank';
  });
}
if (D.questions.length) {
  document.querySelectorAll('input[type=radio]').forEach(r => r.addEventListener('change', changed));
  document.querySelectorAll('textarea.cm').forEach(t => t.addEventListener('input', changed));
  document.getElementById('allrec').addEventListener('click', () => {
    D.questions.forEach((q, i) => { document.querySelector(`input[name="q${i}"][value="0"]`).checked = true; });
    changed();
  });
  ['savebtn', 'savebtn2'].forEach(id => {
    const b = document.getElementById(id);
    if (served) b.addEventListener('click', changed); else b.hidden = true;
  });
  if (served) {
    fetch('answers').then(r => { if (!r.ok) throw new Error(r.status); return r.json(); }).then(j => {
      const a = (j && j.answers) || {};
      D.questions.forEach((q, i) => {
        const s = a[q.id];
        if (!s) return;
        const k = s.c ? s.c.charCodeAt(0) - 65 : -1;
        if (k >= 0) { const r = document.querySelector(`input[name="q${i}"][value="${k}"]`); if (r) r.checked = true; }
        document.getElementById('c' + i).value = s.comment || '';
      });
      if (j.updated) st.textContent = `${W.saved} ${j.updated}. ${W.can_save}`;
      else { st.className = 'warn'; st.textContent = W.not_saved; }
      refresh();
    }).catch(() => { st.className = 'warn'; st.textContent = W.no_save; });
  } else { st.className = 'warn'; st.textContent = W.no_save; }
  refresh();
}
"""


def print_answers(data: dict, out: Path) -> int:
    """Print the answer of each question of findings.yaml from answers.json: 0 when each has one, 1 when some have
    none, 2 when there is no question or no answers.json."""
    errors = []
    qs = []
    for fi, f in enumerate(data["findings"], 1):
        if isinstance(f, dict) and "options" in f:
            n = str(f.get("n", fi))
            opts = check_options(f, n, errors)
            if opts:
                qs.append((n, str(f.get("title", "")), opts))
    if errors:
        print("render_findings.py: " + "; ".join(errors))
        return 2
    if not qs:
        print("render_findings.py: no finding of findings.yaml has options: there is no answer to read")
        return 2
    path = out / ANSWERS
    try:
        saved = json.loads(path.read_text(encoding="utf-8"))
    except OSError:
        print(f"render_findings.py: {path} is not there: the user has not saved the page")
        return 2
    except json.JSONDecodeError as exc:
        print(f"render_findings.py: {path} is not JSON: {exc}")
        return 2
    answers = saved.get("answers") if isinstance(saved, dict) else None
    if not isinstance(answers, dict):
        print(f"render_findings.py: {path} holds no answers")
        return 2
    w = page_words(data)
    print(str(data["title"]).strip() + w["answers_of"])
    missing = []
    for n, title, opts in qs:
        a = answers.get(n) or {}
        c, note = str(a.get("c") or ""), str(a.get("comment") or "").strip()
        k = ord(c) - ord("A") if len(c) == 1 else -1
        tail = f"{w['note']}{note}" if note else ""
        if 0 <= k < len(opts):
            print(f"- {n}：{c}. {opts[k][0]}{tail}")
        else:
            missing.append((n, title))
            print(f"- {n}：—{tail}")
    for n, title in missing:
        print(f"[MISSING] {n}: {title}")
    return 1 if missing else 0


RUN_DIR = re.compile(r"^(\d{6})\.(\d+)$")


def list_runs(root: Path) -> list:
    """The runs of explain-findings in checkpoints/explain-findings, newest first, each with its questions."""
    base = root / "checkpoints" / "explain-findings"
    found = []
    for d in base.iterdir() if base.is_dir() else []:
        m = RUN_DIR.match(d.name)
        if not d.is_dir() or not m:
            continue
        fy = d / "findings.yaml"
        questions = None
        if fy.is_file():
            try:
                data = yaml.safe_load(fy.read_text(encoding="utf-8"))
                fs = data.get("findings") if isinstance(data, dict) else None
                questions = sum(1 for f in fs if isinstance(f, dict) and f.get("options")) if isinstance(fs, list) else None
            except yaml.YAMLError:
                questions = None
        found.append(((int(m.group(1)), int(m.group(2))), {
            "run": d.name,
            "checkpoint_dir": d.relative_to(root).as_posix(),
            "findings": fy.is_file(),
            "questions": questions,
            "answers_json": (d / "answers.json").is_file(),
            "step_4": (d / "step_4.yaml").is_file(),
        }))
    return [item for _, item in sorted(found, key=lambda x: x[0], reverse=True)]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Draw findings.yaml as findings.html (render_findings.md).")
    ap.add_argument("--findings", help="the path of findings.yaml; required without --runs")
    ap.add_argument("--out-dir", help="the directory of findings.html and highlights.yaml; required without --runs")
    ap.add_argument("--root", help="the root of the workspace; the default is the nearest directory, from the current "
                                   "directory up, whose config.yaml has skillGroups")
    ap.add_argument("--answers", action="store_true",
                    help="write nothing, and print the answers of answers.json in --out-dir")
    ap.add_argument("--runs", action="store_true",
                    help="write nothing, and print the runs of explain-findings, newest first, as JSON")
    args = ap.parse_args(argv)
    if not args.runs and not (args.findings and args.out_dir):
        ap.error("--findings and --out-dir are required without --runs")

    root = workspace_root(args.root)
    if root is None:
        print("render_findings.py: no root of a workspace: " + (f"{args.root} holds no config.yaml with skillGroups"
              if args.root else "no config.yaml with skillGroups in the current directory or above it"))
        return 2
    if args.runs:
        print(json.dumps(list_runs(root), ensure_ascii=False, indent=1))
        return 0
    fpath = Path(args.findings)
    fpath = fpath if fpath.is_absolute() else root / fpath
    if not fpath.is_file():
        print(f"render_findings.py: {fpath} is not a file")
        return 2
    try:
        data = yaml.safe_load(fpath.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        print(f"render_findings.py: {fpath} is not YAML: {exc}")
        return 2
    errors = []
    if not isinstance(data, dict) or not isinstance(data.get("findings"), list) or not data.get("title"):
        print("render_findings.py: findings.yaml needs title and a list findings")
        return 2
    out = Path(args.out_dir)
    out = out if out.is_absolute() else root / out
    if args.answers:
        return print_answers(data, out)
    lab = page_words(data)

    cards, rows, highlights, questions = [], [], [], []
    kinds = {}  # each kind gets a color, in the order in which it first comes
    seen = set()
    has_options = any(isinstance(f, dict) and "options" in f for f in data["findings"])
    for fi, f in enumerate(data["findings"], 1):
        if not isinstance(f, dict):
            errors.append(f"finding {fi}: not a map")
            continue
        missing = [k for k in FINDING_KEYS if k not in f]
        if missing:
            errors.append(f"finding {f.get('n', fi)}: no {', '.join(missing)}")
            continue
        n = str(f["n"])
        if n in seen:
            errors.append(f"finding {n}: the n {n} is used again")
        seen.add(n)
        opts = check_options(f, n, errors)
        if "explain" in f and not str(f["explain"] or "").strip():
            errors.append(f"finding {n}: explain, when it is there, must be a text that is not empty")
        elif opts and "explain" not in f:
            errors.append(f"finding {n}: a finding with options needs explain, its plain explanation for the button")
        kc = f"k{kinds.setdefault(str(f['kind']), len(kinds)) % 6}"
        parts = []
        for xi, ex in enumerate(f.get("excerpts") or [], 1):
            where = f"finding {n}, excerpt {xi}"
            if not isinstance(ex, dict) or not ex.get("label"):
                errors.append(f"{where}: needs a label")
                continue
            if ex.get("lang", "text") not in LANGS:
                errors.append(f"{where}: lang must be one of {', '.join(LANGS)}")
                continue
            got = read_excerpt(ex, root, where, errors)
            if not got:
                continue
            hl = check_highlight(ex, got, where, errors)
            by_key = {(n2 if n2 is not None else i): t for i, (n2, t) in enumerate(got, 1)}
            for h in hl:
                if h in by_key:
                    highlights.append({"finding": n, "excerpt": xi, "label": ex["label"], "file": ex.get("file"),
                                       "rev": ex.get("rev"), "line": h, "text": by_key[h]})
            src = ""
            if ex.get("file") and not ex.get("rev"):
                first, last = ex["lines"]
                href = Path(os.path.relpath(root / ex["file"], out)).as_posix()
                ref = f"{ex['file']}:{first}" + (f"-{last}" if last != first else "")
                src = (f"<div class='srcl'><a class='src' href='{E(href)}' data-file='{E(ex['file'])}' data-l='{first}' "
                       f"data-e='{last}'>{E(ref)}</a></div>")
            parts.append(f"<div class='lbl'><span class='lbl-t'>{md_inline(ex['label'])}</span>"
                         f"<span class='lang'>{LANGS[ex.get('lang', 'text')]}</span></div>{src}{render_excerpt(ex, got, hl)}")
        ask_cells, ask_html, card_attrs = "", "", "class='card'"
        if has_options:
            ask_cells = "<td></td><td></td>"
        if opts:
            qi = len(questions)
            questions.append({"id": n, "options": [o[0] for o in opts]})
            ask_cells = f"<td class='rec'>A. {md_inline(opts[0][0])}</td><td id='p{qi}'>—</td>"
            card_attrs = (f"class='card ask' data-id='{E(n)}' data-choices='{' '.join(letter(k) for k in range(len(opts)))}' "
                          f"id='q{qi}'")
            ask_html = "<div class='opts'>" + "".join(
                f"<label class='opt'><input type='radio' name='q{qi}' value='{k}'{' checked' if k == 0 else ''}> "
                f"<span class='{'rec' if k == 0 else ''}'>{letter(k)}. {md_inline(label)}{E(lab['rec_mark']) if k == 0 else ''}</span>"
                + (f"<small>{md_inline(desc)}</small>" if desc else "") + "</label>"
                for k, (label, desc) in enumerate(opts)
            ) + f"<textarea class='cm' id='c{qi}' placeholder='{E(lab['comment'])}'></textarea></div>"
        rows.append(f"<tr><td>{E(n)}</td><td><span class='tag {kc}'>{E(str(f['kind']))}</span></td><td>{md_inline(f['title'])}</td>"
                    f"<td>{md_inline(f['state'])}</td>{ask_cells}</tr>")
        explain = ""
        if str(f.get("explain") or "").strip():
            explain = (f"<div class='plainbar'><button type='button' class='pb'>{E(lab['explain'])}</button></div>"
                       f"<div class='explain' hidden>{md_blocks(f['explain'])}</div>")
        meta = "".join(f"<div class='meta'><b>{E(lab[k])}：</b>{md_inline(f[k])}</div>"
                       for k in ("where", "fix") if f.get(k))
        cards.append(
            f"<div {card_attrs}><div class='hd'><span class='num'>{E(n)}.</span>"
            f"<span class='ttl'>{md_inline(f['title'])}</span><span class='tag {kc}'>{E(str(f['kind']))}</span></div>"
            f"<div class='state'>{E(lab['state'])}：{md_inline(f['state'])}</div>"
            f"<div class='plain'>{md_inline(f['plain'])}</div>{explain}{''.join(parts)}{meta}{ask_html}</div>")

    if errors:
        print(f"render_findings.py: {len(errors)} error(s) in {fpath}; nothing written")
        for e in errors:
            print(f"  - {e}")
        return 2

    lang = E(str(data.get("lang", "en")))
    intro = f"<p class='sub'>{md_inline(data['intro'])}</p>" if data.get("intro") else ""
    status, ask_th, under_table, tail = "", "", "", ""
    if questions:
        status = "<div id='status'></div>"
        ask_th = f"<th>{E(lab['recommended'])}</th><th>{E(lab['picked'])}</th>"
        under_table = (f"<button id='allrec' type='button'>{E(lab['all_rec'])}</button>"
                       f"<button id='savebtn' type='button'>{E(lab['save_now'])}</button>")
        tail = f"<div class='endbar'><button id='savebtn2' type='button'>{E(lab['save_now'])}</button></div>"
    payload = {"title": str(data["title"]).strip(), "words": lab, "questions": questions}
    data_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    page = (f"<!DOCTYPE html><html lang='{lang}'><head><meta charset='utf-8'><title>{E(str(data['title']))}</title>"
            f"<style>{CSS}</style></head><body><h1>{md_inline(data['title'])}</h1>{intro}{status}"
            f"<table><tr><th>#</th><th>{E(lab['kind'])}</th><th>{E(lab['finding'])}</th><th>{E(lab['state'])}</th>{ask_th}</tr>"
            f"{''.join(rows)}</table>{under_table}{''.join(cards)}{tail}"
            f"<script id='ef-data' type='application/json'>{data_json}</script><script>{SCRIPT}</script></body></html>\n")
    out.mkdir(parents=True, exist_ok=True)
    (out / "findings.html").write_text(page, encoding="utf-8", newline="\n")
    (out / "highlights.yaml").write_text(yaml.safe_dump(highlights, allow_unicode=True, sort_keys=False, width=1000),
                                         encoding="utf-8", newline="\n")
    print(f"wrote {out / 'findings.html'}: {len(cards)} finding(s), {len(questions)} with options")
    print(f"wrote {out / 'highlights.yaml'}: {len(highlights)} highlighted line(s)")
    for h in highlights:
        place = f"{h['rev']}:{h['file']}" if h["rev"] else (h["file"] or "text")
        print(f"  {h['finding']}.{h['excerpt']} {place}:{h['line']}  {h['text'].strip()[:100]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
