"""Step 2 of explain-findings runs this script, as render_findings.md tells.

It reads findings.yaml, reads each excerpt from its file as it is now or from its file at a git revision,
and writes findings.html and highlights.yaml in the output directory.
It exits 2, and writes nothing, when findings.yaml has a wrong shape, or when an excerpt names a file, a revision,
a line range or a highlighted line that is not there.
"""
import argparse
import html
import re
import subprocess
import sys
from pathlib import Path

import yaml

for _stream in (sys.stdout, sys.stderr):  # a Windows console or pipe can be cp1252: print the Chinese text as UTF-8
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8")

LANGS = {"md": "Markdown", "py": "Python", "yaml": "YAML", "mermaid": "Mermaid", "text": "Text"}
FINDING_KEYS = ("n", "kind", "title", "state", "plain", "excerpts", "where", "fix")
E = html.escape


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
"""


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Draw findings.yaml as findings.html (render_findings.md).")
    ap.add_argument("--findings", required=True, help="the path of findings.yaml")
    ap.add_argument("--out-dir", required=True, help="the directory of findings.html and highlights.yaml")
    ap.add_argument("--root", help="the root of the workspace; the default is the nearest directory, from the current "
                                   "directory up, whose config.yaml has skillGroups")
    args = ap.parse_args(argv)

    root = workspace_root(args.root)
    if root is None:
        print("render_findings.py: no root of a workspace: " + (f"{args.root} holds no config.yaml with skillGroups"
              if args.root else "no config.yaml with skillGroups in the current directory or above it"))
        return 2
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
    labels = (data.get("labels") or {})
    lab = {"where": labels.get("where", "Where"), "fix": labels.get("fix", "Fix"), "state": labels.get("state", "State"),
           "kind": labels.get("kind", "Kind"), "finding": labels.get("finding", "Finding")}

    cards, rows, highlights = [], [], []
    kinds = {}  # each kind gets a color, in the order in which it first comes
    for fi, f in enumerate(data["findings"], 1):
        if not isinstance(f, dict):
            errors.append(f"finding {fi}: not a map")
            continue
        missing = [k for k in FINDING_KEYS if k not in f and k != "excerpts"]
        if missing:
            errors.append(f"finding {f.get('n', fi)}: no {', '.join(missing)}")
            continue
        n = str(f["n"])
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
            parts.append(f"<div class='lbl'><span class='lbl-t'>{md_inline(ex['label'])}</span>"
                         f"<span class='lang'>{LANGS[ex.get('lang', 'text')]}</span></div>{render_excerpt(ex, got, hl)}")
        rows.append(f"<tr><td>{E(n)}</td><td><span class='tag {kc}'>{E(str(f['kind']))}</span></td><td>{md_inline(f['title'])}</td>"
                    f"<td>{md_inline(f['state'])}</td></tr>")
        cards.append(
            f"<div class='card'><div class='hd'><span class='num'>{E(n)}.</span>"
            f"<span class='ttl'>{md_inline(f['title'])}</span><span class='tag {kc}'>{E(str(f['kind']))}</span></div>"
            f"<div class='state'>{E(lab['state'])}：{md_inline(f['state'])}</div>"
            f"<div class='plain'>{md_inline(f['plain'])}</div>{''.join(parts)}"
            f"<div class='meta'><b>{E(lab['where'])}：</b>{md_inline(f['where'])}</div>"
            f"<div class='meta'><b>{E(lab['fix'])}：</b>{md_inline(f['fix'])}</div></div>")

    if errors:
        print(f"render_findings.py: {len(errors)} error(s) in {fpath}; nothing written")
        for e in errors:
            print(f"  - {e}")
        return 2

    lang = E(str(data.get("lang", "en")))
    intro = f"<p class='sub'>{md_inline(data['intro'])}</p>" if data.get("intro") else ""
    page = (f"<!DOCTYPE html><html lang='{lang}'><head><meta charset='utf-8'><title>{E(str(data['title']))}</title>"
            f"<style>{CSS}</style></head><body><h1>{md_inline(data['title'])}</h1>{intro}"
            f"<table><tr><th>#</th><th>{E(lab['kind'])}</th><th>{E(lab['finding'])}</th><th>{E(lab['state'])}</th></tr>"
            f"{''.join(rows)}</table>{''.join(cards)}</body></html>\n")
    out = Path(args.out_dir)
    out = out if out.is_absolute() else root / out
    out.mkdir(parents=True, exist_ok=True)
    (out / "findings.html").write_text(page, encoding="utf-8", newline="\n")
    (out / "highlights.yaml").write_text(yaml.safe_dump(highlights, allow_unicode=True, sort_keys=False, width=1000),
                                         encoding="utf-8", newline="\n")
    print(f"wrote {out / 'findings.html'}: {len(cards)} finding(s)")
    print(f"wrote {out / 'highlights.yaml'}: {len(highlights)} highlighted line(s)")
    for h in highlights:
        place = f"{h['rev']}:{h['file']}" if h["rev"] else (h["file"] or "text")
        print(f"  {h['finding']}.{h['excerpt']} {place}:{h['line']}  {h['text'].strip()[:100]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
