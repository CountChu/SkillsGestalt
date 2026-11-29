#!/usr/bin/env python3
"""The review builder of the reduce-md skill: the review page of Step 3, and the ticks for Step 4.

build       reads lines.json and each marks-<n>.json of the Working Dir, checks that each markable line of
            each part has one correct mark, and writes review.html. A mark is cut-restated, cut-enforced,
            cut-idle, keep-rule, keep-reason, keep-example or fix-conflict; a confidence is high, medium or
            low; a cut-restated, a cut-enforced and a fix-conflict mark give a source. A problem gives a
            [FAIL] line, and no page is written. On the page, a cut-* line of high confidence is ticked,
            one of medium confidence is not, and a line of low confidence, a keep-* line and a
            fix-conflict line cannot be ticked; a ticked first line of an item ticks the lines below it.
            Served by review_server.js, the page saves the ticks with PUT /<run>/status, and the server
            writes review-status.json; a page opened as a file cannot save, and says so.
selections  reads review-status.json and shows the lines to delete - each ticked line and the lines
            below a ticked first line of an item -, the fix-conflict lines, and the number of lines. A tick
            on a line that cannot be ticked is left out, and shown.

The Working Dir is checkpoints/reduce-md/{run}/ under the workspace root: the directory --root names,
or else the nearest directory, from the current directory up, whose config.yaml has skillGroups.

Usage:
  python make_review.py build --run <yymmdd.N> [--root <workspace root>]
  python make_review.py selections --run <yymmdd.N> [--root <workspace root>] [--json]

Exit status: 0 done; 1 a marks file breaks a rule, or no status file is there; 2 a file cannot be read.
"""
from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from list_lines import workspace_root  # noqa: E402

MARKS = ('cut-restated', 'cut-enforced', 'cut-idle', 'keep-rule', 'keep-reason', 'keep-example', 'fix-conflict')
NEED_SOURCE = ('cut-restated', 'cut-enforced', 'fix-conflict')
LEVELS = ('high', 'medium', 'low')


def load(wd: Path) -> tuple[dict, dict[int, dict], list[str]]:
    """The line list, the mark of each line, and the problems of the marks files."""
    data = json.loads((wd / 'lines.json').read_text(encoding='utf-8'))
    rows = {r['n']: r for r in data['lines']}
    marks, problems = {}, []
    for p in data['parts']:
        want = {n for n, r in rows.items() if r['part'] == p['n']}
        f = wd / f"marks-{p['n']}.json"
        if not want:
            continue
        if not f.is_file():
            problems.append(f'part {p["n"]}: {f.name} is not there')
            continue
        try:
            got = json.loads(f.read_text(encoding='utf-8'))
        except ValueError as e:
            problems.append(f'{f.name}: not JSON: {e}')
            continue
        seen = set()
        for m in got if isinstance(got, list) else []:
            n = m.get('line') if isinstance(m, dict) else None
            where = f'{f.name} line {n}'
            if n not in want:
                problems.append(f'{where}: not a markable line of part {p["n"]}')
                continue
            if n in seen:
                problems.append(f'{where}: marked twice')
                continue
            seen.add(n)
            if m.get('mark') not in MARKS:
                problems.append(f'{where}: the mark {m.get("mark")!r} is not one of {", ".join(MARKS)}')
            if m.get('confidence') not in LEVELS:
                problems.append(f'{where}: the confidence {m.get("confidence")!r} is not high, medium or low')
            if m.get('mark') in NEED_SOURCE and not str(m.get('source') or '').strip():
                problems.append(f'{where}: a {m.get("mark")} mark gives its source as <file>:<line>')
            marks[n] = m
        for n in sorted(want - seen):
            problems.append(f'{f.name}: line {n} has no mark')
        if not isinstance(got, list):
            problems.append(f'{f.name}: not a JSON list')
    return data, marks, problems


def tickable(m: dict) -> bool:
    return m['mark'].startswith('cut-') and m['confidence'] in ('high', 'medium')


PAGE = """<!doctype html>
<html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>reduce-md __RUN__</title>
<style>
:root{--bg:#fff;--fg:#1f2328;--muted:#59636e;--line:#d1d9e0;--head:#f6f8fa;--cut:#fff1f0;--keep:#eefbf1;--fix:#fff8c5;--code:#eff1f3}
@media (prefers-color-scheme:dark){:root{--bg:#0d1117;--fg:#e6edf3;--muted:#9198a1;--line:#3d444d;--head:#151b23;--cut:#2d1517;--keep:#12261b;--fix:#2e2a12;--code:#262c36}}
body{background:var(--bg);color:var(--fg);font:14px/1.5 -apple-system,"PingFang TC","Noto Sans TC",sans-serif;margin:0 auto;max-width:1400px;padding:16px}
h1{font-size:1.3em;margin:0 0 4px} .muted{color:var(--muted)} #state{font-weight:600}
table{border-collapse:collapse;width:100%} th,td{border:1px solid var(--line);padding:4px 8px;vertical-align:top;text-align:left}
th{background:var(--head);position:sticky;top:0;z-index:1} td.n{white-space:nowrap;font-variant-numeric:tabular-nums}
td.t{font-family:ui-monospace,Menlo,monospace;white-space:pre-wrap;word-break:break-word;font-size:12.5px}
tr.cut td.m{background:var(--cut)} tr.keep td.m{background:var(--keep)} tr.fix td.m{background:var(--fix)}
tr.h td{background:var(--head);font-weight:600} tr.off td.t{opacity:.55;text-decoration:line-through}
.bar{position:sticky;top:0;background:var(--bg);padding:8px 0;z-index:2} .wrap{overflow-x:auto}
</style></head><body>
<div class="bar"><h1>reduce-md · __FILE__</h1>
<span class="muted">run __RUN__ · 勾 = 要刪；「高」的 cut 預設勾、「中」的不勾；「低」、keep 與 fix-conflict 不能勾；勾了清單項的第一行，底下的行一起刪。</span><br>
<span id="count"></span> · <span id="state"></span></div>
<h2>fix-conflict</h2><div class="wrap"><table id="fix"><thead><tr><th>行</th><th>內容</th><th>對不上的行</th><th>說明</th></tr></thead><tbody></tbody></table></div>
<h2>逐行</h2><div class="wrap"><table id="rows"><thead><tr><th>刪</th><th>行</th><th>內容</th><th>標記</th><th>信心</th><th>出處</th><th>說明</th></tr></thead><tbody></tbody></table></div>
<script>
const DATA = __DATA__;
const ticks = new Set(DATA.defaults);
const served = location.protocol.startsWith('http');
const byN = Object.fromEntries(DATA.rows.map(r => [r.n, r]));
function closure(){ const s=new Set(); for(const n of ticks){ s.add(n); (byN[n].below||[]).forEach(b=>s.add(b)); } return s; }
function render(){
  const cut = closure();
  document.querySelectorAll('#rows tr[data-n]').forEach(tr=>{ const n=+tr.dataset.n; tr.classList.toggle('off', cut.has(n)); const c=tr.querySelector('input'); if(c) c.checked=ticks.has(n); });
  document.getElementById('count').textContent = `要刪 ${cut.size} 行（勾 ${ticks.size} 個）`;
}
async function save(){
  if(!served){ document.getElementById('state').textContent='以檔案開啟，無法儲存：請用 review server 的連結'; return; }
  const r = await fetch('status', {method:'PUT', headers:{'Content-Type':'application/json'}, body: JSON.stringify({ticks:[...ticks].sort((a,b)=>a-b)})});
  document.getElementById('state').textContent = r.ok ? '已儲存' : '儲存失敗：' + r.status;
}
function cell(tr, text, cls){ const td=document.createElement('td'); if(cls) td.className=cls; td.textContent=text; tr.appendChild(td); return td; }
const tb=document.querySelector('#rows tbody'); let head='';
for(const r of DATA.rows){
  if(r.heading!==head){ head=r.heading; const h=document.createElement('tr'); h.className='h'; const td=cell(h, head||'（檔頭）'); td.colSpan=7; tb.appendChild(h); }
  const tr=document.createElement('tr'); tr.dataset.n=r.n; tr.className=r.mark.startsWith('cut-')?'cut':r.mark==='fix-conflict'?'fix':'keep';
  const td=document.createElement('td'); if(r.tickable){ const c=document.createElement('input'); c.type='checkbox'; c.onchange=()=>{ c.checked?ticks.add(r.n):ticks.delete(r.n); render(); save(); }; td.appendChild(c); } tr.appendChild(td);
  cell(tr,'L'+r.n,'n'); cell(tr,r.text,'t'); cell(tr,r.mark,'m'); cell(tr,r.confidence); cell(tr,r.source||''); cell(tr,r.note||'');
  tb.appendChild(tr);
}
const fb=document.querySelector('#fix tbody');
for(const r of DATA.rows.filter(r=>r.mark==='fix-conflict')){ const tr=document.createElement('tr'); cell(tr,'L'+r.n,'n'); cell(tr,r.text,'t'); cell(tr,r.source||''); cell(tr,r.note||''); fb.appendChild(tr); }
if(!fb.children.length){ const tr=document.createElement('tr'); const td=cell(tr,'沒有'); td.colSpan=4; fb.appendChild(tr); }
(async()=>{ if(served){ try{ const r=await fetch('status'); if(r.ok){ const s=await r.json(); if(Array.isArray(s.ticks)){ ticks.clear(); s.ticks.forEach(n=>{ if(byN[n]&&byN[n].tickable) ticks.add(n); }); } else { await save(); } } }catch(e){} } else { save(); } render(); })();
</script></body></html>
"""


def build(wd: Path, run: str) -> int:
    try:
        data, marks, problems = load(wd)
    except (OSError, ValueError) as e:
        print(f'make_review.py: cannot read the Working Dir {wd}: {e}', file=sys.stderr)
        return 2
    if problems:
        for p in problems:
            print(f'[FAIL] {p}')
        print(f'make_review.py: {len(problems)} problem(s), no page written')
        return 1
    rows, counts = [], {}
    for r in data['lines']:
        m = marks[r['n']]
        counts[m['mark']] = counts.get(m['mark'], 0) + 1
        rows.append({**r, 'mark': m['mark'], 'confidence': m['confidence'], 'source': m.get('source', ''),
                     'note': m.get('note', ''), 'tickable': tickable(m)})
    defaults = [r['n'] for r in rows if r['tickable'] and r['confidence'] == 'high']
    page = (PAGE.replace('__RUN__', html.escape(run)).replace('__FILE__', html.escape(data['file']))
            .replace('__DATA__', json.dumps({'rows': rows, 'defaults': defaults}, ensure_ascii=False).replace('</', '<\\/')))
    (wd / 'review.html').write_text(page, encoding='utf-8')
    print(f"make_review.py: review.html with {len(rows)} lines, {len(defaults)} ticked first: "
          + ', '.join(f'{k} {counts[k]}' for k in MARKS if k in counts))
    return 0


def selections(wd: Path, as_json: bool) -> int:
    try:
        data, marks, problems = load(wd)
    except (OSError, ValueError) as e:
        print(f'make_review.py: cannot read the Working Dir {wd}: {e}', file=sys.stderr)
        return 2
    status = wd / 'review-status.json'
    if not status.is_file():
        print('make_review.py: no review-status.json: the user has not saved the page')
        return 1
    ticks = json.loads(status.read_text(encoding='utf-8')).get('ticks') or []
    rows = {r['n']: r for r in data['lines']}
    good = [n for n in ticks if n in marks and tickable(marks[n])]
    bad = [n for n in ticks if n not in good]
    cut = sorted({n for t in good for n in [t, *rows[t]['below']]})
    fix = sorted(n for n, m in marks.items() if m['mark'] == 'fix-conflict')
    if as_json:
        print(json.dumps({'ticks': good, 'cut': cut, 'refused': bad, 'fix_conflict': fix}))
        return 0
    for n in cut:
        print(f'cut L{n}: {rows[n]["text"].strip()[:100]}')
    for n in bad:
        print(f'refused L{n}: the line cannot be ticked')
    for n in fix:
        print(f'fix-conflict L{n} (with {marks[n].get("source", "")}): {rows[n]["text"].strip()[:80]}')
    print(f'make_review.py: {len(cut)} line(s) to delete, {len(good)} tick(s), {len(fix)} fix-conflict line(s)')
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description='Build the review page of reduce-md, or show its ticks.')
    ap.add_argument('action', choices=('build', 'selections'))
    ap.add_argument('--run', required=True)
    ap.add_argument('--root')
    ap.add_argument('--json', action='store_true')
    a = ap.parse_args(argv)
    wd = workspace_root(a.root) / 'checkpoints' / 'reduce-md' / a.run
    return build(wd, a.run) if a.action == 'build' else selections(wd, a.json)


if __name__ == '__main__':
    sys.exit(main())
