#!/usr/bin/env python3
"""The review builder of the reduce-md skill: the review page of Step 3, the ticks for Step 4, and the runs.

build       reads lines.json and each marks-<n>.json of the Working Dir, checks that each markable line of
            each part has one correct mark, and writes review.html. A mark is cut-restated, cut-enforced,
            cut-idle, keep-rule, keep-reason, keep-example or fix-conflict; a confidence is high, medium or
            low; a cut-restated, a cut-enforced and a fix-conflict mark give a source. A problem gives a
            [FAIL] line, and no page is written. On the page, a cut-* line of high confidence is ticked,
            one of medium confidence is not, and a line of low confidence, a keep-* line and a
            fix-conflict line cannot be ticked; a ticked first line of an item ticks the lines below it,
            and a first line with a fix-conflict or a keep-* line below it cannot be ticked. A
            cut-restated or cut-enforced line loses its rule when the cut also takes each source of it in
            the target file, and each source of that source, and no source in a different file is left:
            the first ticks leave no such line - of the lines of a chain, the one in MUST FOLLOW stays
            unticked, or else the one in TERMINOLOGY or DEDICATED TERMINOLOGY, or else the earlier one -,
            and the page shows each such line with its sources, in red and in a list at the top, as the
            user ticks. Two cut-* lines of which each gives the other as its source are also named.
            Served by review_server.js, the page saves the ticks with PUT /<run>/status, and the server
            writes review-status.json; a page opened as a file cannot save, and says so. A click on the
            line number, or on a <file>:<line> of a source, shows that file in a panel fixed at the bottom
            of the window, with line numbers, at that line; the target file shows the mark and the tick
            of each line in color. The panel reads the file with GET /<run>/file of the review server.
            Below the title, a block that the user can close tells what each mark and each confidence
            means, and a mark in the table tells its meaning when the pointer is on it.
selections  reads review-status.json and shows the lines to delete - each ticked line and the lines
            below a ticked first line of an item -, the fix-conflict lines, and the number of lines. A tick
            on a line that cannot be ticked is left out, and shown with its cause. It also shows each line
            whose rule the cut takes from the file, which apply_cuts.py refuses, and each numbered item
            that apply_cuts.py renumbers. It reads the ticks of an earlier run the same way.
runs        prints, as JSON, the runs of a target file, newest first: each Checkpoint Dir under
            checkpoints/reduce-md/ whose step_0.yaml names the file as target (or target_file, in an older
            run), with its state - cut (step_4.yaml is there, and it did not stop), page made
            (review.html), marked (step_2.yaml), listed (step_1.yaml) or started -, and the paths of
            review.html and review-status.json, or null. A cut that stopped leaves the state of the run,
            and adds the cause as stopped. No run of the file prints an empty list.

The Working Dir is checkpoints/reduce-md/{run}/ under the workspace root: the directory --root names,
or else the nearest directory, from the current directory up, whose config.yaml has skillGroups.

Usage:
  python make_review.py build --run <yymmdd.N> [--root <workspace root>]
  python make_review.py selections --run <yymmdd.N> [--root <workspace root>] [--json]
  python make_review.py runs --file <target file> [--root <workspace root>]

Exit status: 0 done; 1 a marks file breaks a rule, or no status file is there; 2 a file cannot be read.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from list_lines import renumber, workspace_root  # noqa: E402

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


def refusal(data: dict, marks: dict[int, dict], n: int) -> str:
    """Why line n cannot be ticked, or '' when it can: a line that is not a cut-* line sure enough; a line that
    the template of the target gives, or the first line of an item with such a line below it, because such a
    line goes from the template first, and then from each skill; the first line of an item with a fix-conflict
    or a keep-* line below it, because a tick on it would delete that line."""
    rows = {r['n']: r for r in data['lines']}
    r, m = rows.get(n), marks.get(n)
    if r is None or m is None:
        return 'not a markable line'
    if not tickable(m):
        return f"a {m['mark']} line of {m['confidence']} confidence"
    if r.get('template'):
        return 'a line that the template gives'
    for b in r['below']:
        bm = marks.get(b, {}).get('mark', '')
        if rows.get(b, {}).get('template'):
            return f'L{b} below it is a line that the template gives'
        if bm == 'fix-conflict' or bm.startswith('keep-'):
            return f'L{b} below it is {bm}, and a tick would delete it'
    return ''


def allowed(data: dict, marks: dict[int, dict]) -> set[int]:
    """The lines that can be ticked: each line for which refusal() gives no cause."""
    return {r['n'] for r in data['lines'] if not refusal(data, marks, r['n'])}


def closure(data: dict, ticks) -> set[int]:
    """The lines that the ticks delete: each ticked line, and the lines below a ticked first line of an item."""
    rows = {r['n']: r for r in data['lines']}
    return {n for t in ticks if t in rows for n in [t, *rows[t]['below']]}


REF = re.compile(r'([A-Za-z0-9_.{}/-]+\.(?:md|py|js|ya?ml|json)):(\d+)(?:-(\d+))?')
GIVES = ('cut-restated', 'cut-enforced')


def own_sources(data: dict, m: dict) -> tuple[list[int], bool]:
    """The source lines of a mark in the target file, and whether it also gives a source that is not a line of
    the target file: a different file, or a source without a line."""
    lines, other = [], False
    refs = REF.findall(m.get('source') or '')
    for f, a, b in refs:
        if f == data['file'] or data['file'].endswith('/' + f):
            lines.extend(range(int(a), int(b or a) + 1))
        else:
            other = True
    return lines, other or not refs


def lost(data: dict, marks: dict[int, dict], cut: set[int]) -> list[list[int]]:
    """Each cut-restated or cut-enforced line whose rule the cut takes from the file, as [the line, each source
    of it in the target file that the cut also takes]: a line keeps its rule when one of its sources stays, or
    is a different file, or is a line of the cut that keeps its own rule in the same way."""
    def stays(n: int, seen: frozenset) -> bool:
        if n not in cut:
            return True
        m = marks.get(n, {})
        if m.get('mark') not in GIVES:
            return False
        src, other = own_sources(data, m)
        return other or any(stays(k, seen | {n}) for k in src if k not in seen)

    out = []
    for n in sorted(cut):
        m = marks.get(n, {})
        if m.get('mark') in GIVES and not stays(n, frozenset()):
            out.append([n, *sorted({k for k in own_sources(data, m)[0] if k in cut})])
    return out


def settle(data: dict, marks: dict[int, dict], ticks) -> list[int]:
    """The ticks without a line whose rule the cut takes: of each such line and its sources, the one whose stay
    leaves the fewest such lines stays, and of those the one in MUST FOLLOW, or else the one in a TERMINOLOGY
    section, or else the earlier one; the tick that cuts it goes."""
    rows = {r['n']: r for r in data['lines']}
    where, top = {}, ''
    for r in data['lines']:
        if r['heading'].startswith('# '):
            top = r['heading']
        where[r['n']] = top
    ticks = set(ticks)
    while True:
        bad = lost(data, marks, closure(data, ticks))
        if not bad:
            return sorted(ticks)
        def owner(n: int) -> int:
            return n if n in ticks else next(t for t in sorted(ticks) if n in rows[t]['below'])

        def left(n: int) -> int:
            return len(lost(data, marks, closure(data, ticks - {owner(n)})))

        keep = min(bad[0], key=lambda n: (left(n), RANK.get(where.get(n), 2), n))
        ticks.discard(owner(keep))


RANK = {'# MUST FOLLOW': 0, '# TERMINOLOGY': 1, '# DEDICATED TERMINOLOGY': 1}
SOURCE = re.compile(r'([A-Za-z0-9_.{}/-]+\.md):(\d+)')


def pairs(data: dict, marks: dict[int, dict]) -> list[list[int]]:
    """Each two cut-* lines of which each gives the other as its source, as [the line to keep, the line to cut]:
    a cut of both takes their rule from the file."""
    top, where = '', {}
    for r in data['lines']:
        if r['heading'].startswith('# '):
            top = r['heading']
        where[r['n']] = top

    def names(n: int) -> set[int]:
        m = marks.get(n, {})
        if not m.get('mark', '').startswith('cut-'):
            return set()
        return {int(b) for f, b in SOURCE.findall(m.get('source') or '') if f == data['file'] or data['file'].endswith('/' + f)}

    out = []
    for a in sorted(marks):
        for b in sorted(names(a)):
            if a < b and a in names(b):
                keep = min((a, b), key=lambda n: (RANK.get(where.get(n), 2), n))
                out.append([keep, b if keep == a else a])
    return out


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
a.go{color:#2563eb;cursor:pointer;text-decoration:underline} body.open{padding-bottom:calc(var(--ph) + 24px)}
#panel{position:fixed;left:0;right:0;bottom:0;height:var(--ph);background:var(--bg);border-top:1px solid var(--line);display:none;flex-direction:column;z-index:5;box-shadow:0 -4px 12px rgba(0,0,0,.12)}
body.open #panel{display:flex} #grip{height:6px;cursor:ns-resize;background:var(--head)}
#ptop{display:flex;gap:8px;align-items:center;padding:4px 12px;border-bottom:1px solid var(--line);font-size:13px} #ptop code{flex:1}
#ptop button{font:inherit;cursor:pointer} #pbody{overflow:auto;flex:1;font:12.5px/1.45 ui-monospace,Menlo,monospace}
.sl{display:flex;white-space:pre-wrap;word-break:break-word} .sl .ln{flex:none;width:4.5em;text-align:right;padding-right:10px;color:var(--muted);user-select:none}
.sl .tx{flex:1;padding-right:12px} .sl.cut{background:var(--cut)} .sl.keep{background:var(--keep)} .sl.fix{background:var(--fix)}
details.legend{margin:10px 0;border:1px solid var(--line);border-radius:6px;padding:6px 12px;background:var(--head)}
details.legend summary{cursor:pointer;font-weight:600} details.legend table{width:auto;margin:6px 0} details.legend td{border:none;padding:2px 10px 2px 0}
details.legend code{font-family:ui-monospace,Menlo,monospace} td.m{cursor:help}
.sl.off .tx{text-decoration:line-through;opacity:.6} .sl.here{outline:2px solid #2563eb;outline-offset:-2px}
tr.both td{background:var(--cut)!important;box-shadow:inset 3px 0 0 #d1242f} #both{color:#d1242f;font-weight:600} #both:empty{display:none}
#tmpl{color:#9a6700;font-weight:600} #tmpl:empty{display:none} .also.tmpl{color:#9a6700}
.also{display:block;font-family:-apple-system,"PingFang TC",sans-serif;font-size:12px;color:var(--muted);margin-top:2px} .also.warn{color:#d1242f}
</style></head><body>
<div class="bar"><h1>reduce-md · __FILE__</h1>
<span class="muted">run __RUN__ · 勾 = 要刪；「高」的 cut 預設勾、「中」的不勾；「低」、keep 與 fix-conflict 不能勾；勾了清單項的第一行，底下的行一起刪；底下有 fix-conflict 或 keep 的第一行不能勾；出處也被刪、規則會消失的行標紅，Step 4 不刪。</span><br>
<span id="count"></span> · <span id="state"></span><div id="both"></div><div id="tmpl"></div></div>
<details class="legend" id="legend" open><summary>標記與信心的意思</summary>
<table id="marks"></table>
<p class="muted">「別處」只算這次執行會讀到的地方：同一份檔的另一行、step 叫它讀的檔、script 的輸出；README.md 與 -tw.md 不會被讀，不算。</p>
<table><tr><th>信心</th><th>cut-* 的行</th><th>keep-* 與 fix-conflict 的行</th></tr>
<tr><td><code>high</code></td><td>預設已勾</td><td>不能勾</td></tr>
<tr><td><code>medium</code></td><td>可以勾，預設不勾</td><td>不能勾</td></tr>
<tr><td><code>low</code></td><td>不能勾</td><td>不能勾</td></tr></table>
<p class="muted">只有一半在別處說過的行是 medium 或 low，原因寫在「說明」欄。</p>
<p class="muted">出處鏈：一行 cut-restated 或 cut-enforced 的出處是同一份檔的另一行；那一行也被刪（自己勾的，或跟著清單項的第一行一起刪），而它的出處也沒留下，這條規則就從檔裡消失。互為出處的兩行是最短的一條鏈。預設的勾不留下這種行：留下 MUST FOLLOW 那行，沒有時留 TERMINOLOGY 或 DEDICATED TERMINOLOGY 那行，再沒有時留前面那行。你勾出這種行時，那幾列變紅，頂端列出它與它的出處；Step 4 的 apply_cuts.py 不刪，要先取消一個勾。出處是別的檔時算還在。</p></details>
<h2>fix-conflict</h2><div class="wrap"><table id="fix"><thead><tr><th>行</th><th>內容</th><th>對不上的行</th><th>說明</th></tr></thead><tbody></tbody></table></div>
<h2>逐行</h2><div class="wrap"><table id="rows"><thead><tr><th>刪</th><th>行</th><th>內容</th><th>標記</th><th>信心</th><th>出處</th><th>說明</th></tr></thead><tbody></tbody></table></div>
<div id="panel"><div id="grip" title="拖動調整高度"></div><div id="ptop"><code id="pname"></code><span class="muted" id="pnote"></span><button id="pback" title="回到目標檔">目標檔</button><button id="pclose">關閉</button></div><div id="pbody"></div></div>
<script>
const DATA = __DATA__;
const MEANING = {
  'cut-restated': ['可刪', '這次執行會讀到的別處已經給了同一條規則；出處是那一行。'],
  'cut-enforced': ['可刪', '有 script 或 hook 擋下這個錯，agent 做不錯；出處是程式碼的那一行。'],
  'cut-idle': ['可刪', '這行不改變 agent 做的事，例如說明句與背景。'],
  'keep-rule': ['要留', '一條別處都沒給這次執行的規則；定義一個別行還在用的粗體 term 的行也是。'],
  'keep-reason': ['要留', '一個理由，幫 agent 判斷邊界情況。'],
  'keep-example': ['要留', '一個 agent 需要的例子。'],
  'fix-conflict': ['要修', '這行和另一行說兩件不同的事；出處是對不上的那一行。Step 4 問你改哪一行、怎麼改。'],
};
(()=>{ const t=document.getElementById('marks'); t.innerHTML='<tr><th>標記</th><th></th><th>意思</th></tr>';
  for(const [k,[g,v]] of Object.entries(MEANING)){ const tr=t.insertRow(); tr.className=k.startsWith('cut-')?'cut':k==='fix-conflict'?'fix':'keep';
    const a=tr.insertCell(); a.innerHTML='<code></code>'; a.firstChild.textContent=k; a.className='m'; tr.insertCell().textContent=g; tr.insertCell().textContent=v; } })();
const legend=document.getElementById('legend');
try{ if(localStorage.getItem('reduce-md-legend')==='closed') legend.open=false; }catch(e){}
legend.addEventListener('toggle', ()=>{ try{ localStorage.setItem('reduce-md-legend', legend.open?'open':'closed'); }catch(e){} });
const ticks = new Set(DATA.defaults);
const served = location.protocol.startsWith('http');
const byN = Object.fromEntries(DATA.rows.map(r => [r.n, r]));
const GIVES = new Set(['cut-restated','cut-enforced']);
function lostLines(cut){
  const stays=(n,seen)=>{ if(!cut.has(n)) return true; const r=byN[n]; if(!r||!GIVES.has(r.mark)) return false; if(r.other) return true;
    seen.add(n); const ok=r.src.some(k=>!seen.has(k)&&stays(k,seen)); seen.delete(n); return ok; };
  const out=[]; for(const n of [...cut].sort((a,b)=>a-b)){ const r=byN[n]; if(r&&GIVES.has(r.mark)&&!stays(n,new Set())) out.push([n, ...[...new Set(r.src.filter(k=>cut.has(k)))].sort((a,b)=>a-b)]); }
  return out; }
function closure(){ const s=new Set(); for(const n of ticks){ s.add(n); (byN[n].below||[]).forEach(b=>s.add(b)); } return s; }
function render(){
  const cut = closure();
  document.querySelectorAll('#rows tr[data-n]').forEach(tr=>{ const n=+tr.dataset.n; tr.classList.toggle('off', cut.has(n)); const c=tr.querySelector('input'); if(c) c.checked=ticks.has(n); });
  const hit = lostLines(cut), red = new Set(hit.flat());
  document.querySelectorAll('#rows tr[data-n]').forEach(tr=>tr.classList.toggle('both', red.has(+tr.dataset.n)));
  const bx=document.getElementById('both'); bx.textContent='';
  if(hit.length){ bx.append(`出處也會刪、規則會從檔裡消失（Step 4 不刪，請取消一個勾）：`); hit.forEach(([a,...src],i)=>{ if(i) bx.append('、'); link(bx, `L${a} → ` + src.map(k=>'L'+k).join('、'), ()=>{ const tr=document.querySelector('#rows tr[data-n="'+a+'"]'); if(tr) tr.scrollIntoView({block:'center'}); }); }); }
  if(shown===DATA.file) paint(true);
  document.getElementById('count').textContent = `要刪 ${cut.size} 行（勾 ${ticks.size} 個）`;
}
async function save(){
  if(!served){ document.getElementById('state').textContent='以檔案開啟，無法儲存：請用 review server 的連結'; return; }
  const r = await fetch('status', {method:'PUT', headers:{'Content-Type':'application/json'}, body: JSON.stringify({ticks:[...ticks].sort((a,b)=>a-b)})});
  document.getElementById('state').textContent = r.ok ? '已儲存' : '儲存失敗：' + r.status;
}
function cell(tr, text, cls){ const td=document.createElement('td'); if(cls) td.className=cls; td.textContent=text; tr.appendChild(td); return td; }
function link(parent, text, fn){ const a=document.createElement('a'); a.className='go'; a.textContent=text; a.onclick=e=>{ e.preventDefault(); fn(); }; parent.appendChild(a); }
function lineCell(tr, n){ const td=document.createElement('td'); td.className='n'; link(td, 'L'+n, ()=>openFile(DATA.file, n, n)); tr.appendChild(td); }
const SRC = /([A-Za-z0-9_.{}\\/-]+\\.(?:md|py|js|ya?ml|json)):(\\d+)(?:-(\\d+))?/g;
function sourceCell(tr, text){
  const td=document.createElement('td'); let at=0;
  for(const m of text.matchAll(SRC)){ td.append(text.slice(at, m.index)); const a=+m[2], b=m[3]?+m[3]:a; link(td, m[0], ()=>openFile(m[1], a, b)); at=m.index+m[0].length; }
  td.append(text.slice(at)); tr.appendChild(td);
}
const files = {};
let shown = null;
async function getFile(p){
  if(files[p]) return files[p];
  if(!served) throw new Error('以檔案開啟，看不到原文：請用 review server 的連結');
  const r = await fetch('file?path=' + encodeURIComponent(p)); const j = await r.json();
  if(!r.ok) throw new Error(j.error || r.status);
  return files[p] = j;
}
async function openFile(p, a, b){
  document.body.classList.add('open');
  const body=document.getElementById('pbody'), note=document.getElementById('pnote');
  document.getElementById('pname').textContent = p + ':' + a + (b>a ? '-' + b : '');
  let f; try{ f = await getFile(p); }catch(e){ body.textContent=''; note.textContent = String(e.message || e); return; }
  const isTarget = f.path === DATA.file;
  note.textContent = isTarget ? '目標檔：紅 = cut、綠 = keep、黃 = fix-conflict、刪除線 = 會刪' : '出處檔';
  if(shown !== f.path){
    body.textContent='';
    f.lines.forEach((t,i)=>{ const d=document.createElement('div'); d.className='sl'; d.dataset.n=i+1;
      const ln=document.createElement('span'); ln.className='ln'; ln.textContent=i+1; const tx=document.createElement('span'); tx.className='tx'; tx.textContent=t||' ';
      d.append(ln, tx); body.appendChild(d); });
    shown = f.path;
  }
  paint(isTarget);
  body.querySelectorAll('.sl.here').forEach(d=>d.classList.remove('here'));
  for(let n=a;n<=b;n++){ const d=body.querySelector('.sl[data-n="'+n+'"]'); if(d) d.classList.add('here'); }
  const first = body.querySelector('.sl[data-n="'+a+'"]');
  if(first) body.scrollTop = first.offsetTop - body.clientHeight/3;
}
function paint(isTarget){
  const cut = closure();
  document.querySelectorAll('#pbody .sl').forEach(d=>{ const r = isTarget ? byN[+d.dataset.n] : null;
    d.classList.toggle('cut', !!r && r.mark.startsWith('cut-')); d.classList.toggle('keep', !!r && r.mark.startsWith('keep-'));
    d.classList.toggle('fix', !!r && r.mark==='fix-conflict'); d.classList.toggle('off', !!r && cut.has(r.n)); });
}
document.getElementById('pclose').onclick=()=>document.body.classList.remove('open');
document.getElementById('pback').onclick=()=>{ const h=document.querySelector('#pbody .sl.here'); const n=h?+h.dataset.n:1; openFile(DATA.file, shown===DATA.file?n:1, shown===DATA.file?n:1); };
document.documentElement.style.setProperty('--ph', '40vh');
document.getElementById('grip').onmousedown=e=>{ e.preventDefault();
  const move=ev=>{ const h=Math.min(Math.max(window.innerHeight-ev.clientY, 80), window.innerHeight-80); document.documentElement.style.setProperty('--ph', h+'px'); };
  const up=()=>{ removeEventListener('mousemove', move); removeEventListener('mouseup', up); };
  addEventListener('mousemove', move); addEventListener('mouseup', up); };
const tb=document.querySelector('#rows tbody'); let head='';
for(const r of DATA.rows){
  if(r.heading!==head){ head=r.heading; const h=document.createElement('tr'); h.className='h'; const td=cell(h, head||'（檔頭）'); td.colSpan=7; tb.appendChild(h); }
  const tr=document.createElement('tr'); tr.dataset.n=r.n; tr.className=r.mark.startsWith('cut-')?'cut':r.mark==='fix-conflict'?'fix':'keep';
  const td=document.createElement('td'); if(r.tickable){ const c=document.createElement('input'); c.type='checkbox'; c.onchange=()=>{ c.checked?ticks.add(r.n):ticks.delete(r.n); render(); save(); }; td.appendChild(c); } tr.appendChild(td);
  lineCell(tr,r.n); const tt=cell(tr,r.text,'t');
  const fx=(r.below||[]).filter(b=>byN[b]&&byN[b].mark==='fix-conflict'), kp=(r.below||[]).filter(b=>byN[b]&&byN[b].mark.startsWith('keep-'));
  if(r.mark.startsWith('cut-')&&fx.length){ const s=document.createElement('span'); s.className='also warn'; s.textContent='不能勾：底下有 fix-conflict '+fx.map(b=>'L'+b).join('、'); tt.appendChild(s); }
  else if(r.mark.startsWith('cut-')&&kp.length){ const s=document.createElement('span'); s.className='also warn'; s.textContent='不能勾：底下有 keep '+kp.map(b=>'L'+b+'（'+byN[b].mark+'）').join('、'); tt.appendChild(s); }
  if(r.template){ const s=document.createElement('span'); s.className='also tmpl'; s.append('template 行 '); link(s, r.template, ()=>{ const m=r.template.match(/^(.*):(\\d+)$/); openFile(m[1], +m[2], +m[2]); }); s.append('：不能勾，要刪請先改 template'); tt.appendChild(s); }
  else if(r.mark.startsWith('cut-')&&!r.tickable&&(r.below||[]).some(b=>byN[b]&&byN[b].template)){ const s=document.createElement('span'); s.className='also tmpl'; s.textContent='不能勾：底下有 template 行'; tt.appendChild(s); }
  const mate=DATA.pairs.find(p=>p.includes(r.n)); if(mate){ const s=document.createElement('span'); s.className='also'; s.textContent='互為出處：L'+mate.find(x=>x!==r.n)+(mate[0]===r.n?'，預設留這行':''); tt.appendChild(s); }
  cell(tr,r.mark,'m').title=(MEANING[r.mark]||['',''])[1]; cell(tr,r.confidence); sourceCell(tr,r.source||''); cell(tr,r.note||'');
  tb.appendChild(tr);
}
(()=>{ const t=DATA.rows.filter(r=>r.template&&r.mark.startsWith('cut-')); const bx=document.getElementById('tmpl'); if(!t.length) return;
  bx.append(`${t.length} 行 cut 是 template 的行，不能在這裡刪，要先改 template：`); t.forEach((r,i)=>{ if(i) bx.append('、'); link(bx, 'L'+r.n, ()=>{ const tr=document.querySelector('#rows tr[data-n="'+r.n+'"]'); if(tr) tr.scrollIntoView({block:'center'}); }); }); })();
const fb=document.querySelector('#fix tbody');
for(const r of DATA.rows.filter(r=>r.mark==='fix-conflict')){ const tr=document.createElement('tr'); lineCell(tr,r.n); cell(tr,r.text,'t'); sourceCell(tr,r.source||''); cell(tr,r.note||''); fb.appendChild(tr); }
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
    rows, counts, ok = [], {}, allowed(data, marks)
    for r in data['lines']:
        m = marks[r['n']]
        counts[m['mark']] = counts.get(m['mark'], 0) + 1
        src, other = own_sources(data, m)
        rows.append({**r, 'mark': m['mark'], 'confidence': m['confidence'], 'source': m.get('source', ''),
                     'note': m.get('note', ''), 'tickable': r['n'] in ok, 'src': src, 'other': other})
    both = pairs(data, marks)
    defaults = settle(data, marks, [r['n'] for r in rows if r['tickable'] and r['confidence'] == 'high'])
    page = (PAGE.replace('__RUN__', html.escape(run)).replace('__FILE__', html.escape(data['file']))
            .replace('__DATA__', json.dumps({'file': data['file'], 'rows': rows, 'defaults': defaults, 'pairs': both}, ensure_ascii=False).replace('</', '<\\/')))
    (wd / 'review.html').write_text(page, encoding='utf-8', newline='\n')
    print(f"make_review.py: review.html with {len(rows)} lines, {len(defaults)} ticked first: "
          + ', '.join(f'{k} {counts[k]}' for k in MARKS if k in counts)
          + (f'; {len(both)} pair(s) of lines that give each other as the source' if both else ''))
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
    ok = allowed(data, marks)
    good = [n for n in ticks if n in ok]
    bad = [n for n in ticks if n not in good]
    cut = sorted(closure(data, good))
    fix = sorted(n for n, m in marks.items() if m['mark'] == 'fix-conflict')
    both = [p for p in pairs(data, marks) if set(p) <= set(cut)]
    gone = lost(data, marks, set(cut))
    try:
        text = (wd.parents[2] / data['file']).read_text(encoding='utf-8').split('\n')
        renum = renumber(text, set(cut)) if len(text) == data['line_count'] else {}
    except OSError:
        text, renum = [], {}
    if as_json:
        print(json.dumps({'ticks': good, 'cut': cut, 'refused': bad, 'fix_conflict': fix, 'both_cut': both,
                          'lost': gone, 'renumber': sorted(renum)}))
        return 0
    for n in cut:
        print(f'cut L{n}: {rows[n]["text"].strip()[:100]}')
    for n in bad:
        print(f'refused L{n}: {refusal(data, marks, n)}')
    for a, b in both:
        print(f'both cut L{a} and L{b}: each gives the other as its source')
    for n, *src in gone:
        print(f'rule lost L{n}: the cut also takes its source ' + ', '.join(f'L{k}' for k in src)
              + ': untick one of them; apply_cuts.py refuses this cut')
    for n in sorted(renum):
        print(f'renumber L{n}: {text[n - 1].strip()[:40]} -> {renum[n].strip()[:40]}')
    for n in fix:
        print(f'fix-conflict L{n} (with {marks[n].get("source", "")}): {rows[n]["text"].strip()[:80]}')
    print(f'make_review.py: {len(cut)} line(s) to delete, {len(good)} tick(s), {len(fix)} fix-conflict line(s)')
    return 0


def run_key(run: str) -> tuple[int, int]:
    """A Run Number, {yymmdd}.{N}, as a key that sorts the runs by their age; (-1, -1) for a different name."""
    m = re.fullmatch(r'(\d{6})\.(\d+)', run)
    return (int(m.group(1)), int(m.group(2))) if m else (-1, -1)


def runs(root: Path, target: str) -> list[dict]:
    """The runs whose step_0.yaml names the target file, newest first, each with its state."""
    import yaml
    wanted = (Path(target) if Path(target).is_absolute() else root / target).resolve()
    found = []
    for step0 in (root / 'checkpoints' / 'reduce-md').glob('*/step_0.yaml'):
        wd = step0.parent
        if run_key(wd.name) < (0, 0):
            continue
        try:
            data = yaml.safe_load(step0.read_text(encoding='utf-8')) or {}
        except (OSError, yaml.YAMLError):
            continue
        given = (data.get('target') or data.get('target_file')) if isinstance(data, dict) else None
        if not isinstance(given, str) or (root / given).resolve() != wanted:
            continue
        stopped = None
        if (wd / 'step_4.yaml').is_file():
            try:
                step4 = yaml.safe_load((wd / 'step_4.yaml').read_text(encoding='utf-8')) or {}
            except (OSError, yaml.YAMLError):
                step4 = {}
            stopped = step4.get('stopped') if isinstance(step4, dict) else None
        cut = (wd / 'step_4.yaml').is_file() and not stopped
        state = 'cut' if cut else next((s for f, s in (('review.html', 'page made'), ('step_2.yaml', 'marked'),
                                                       ('step_1.yaml', 'listed')) if (wd / f).is_file()), 'started')
        rel = lambda f: (wd / f).relative_to(root).as_posix() if (wd / f).is_file() else None   # noqa: E731
        found.append({'run': wd.name, 'target': given, 'state': state,
                      'checkpoint_dir': wd.relative_to(root).as_posix(),
                      'review': rel('review.html'), 'status': rel('review-status.json'),
                      **({'stopped': stopped} if stopped else {})})
    return sorted(found, key=lambda r: run_key(r['run']), reverse=True)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description='Build the review page of reduce-md, show its ticks, or list the runs of a file.')
    ap.add_argument('action', choices=('build', 'selections', 'runs'))
    ap.add_argument('--run')
    ap.add_argument('--file')
    ap.add_argument('--root')
    ap.add_argument('--json', action='store_true')
    a = ap.parse_args(argv)
    root = workspace_root(a.root)
    if a.action == 'runs':
        if not a.file:
            ap.error('runs needs --file')
        print(json.dumps(runs(root, a.file), ensure_ascii=False, indent=1))
        return 0
    if not a.run:
        ap.error(f'{a.action} needs --run')
    wd = root / 'checkpoints' / 'reduce-md' / a.run
    return build(wd, a.run) if a.action == 'build' else selections(wd, a.json)


if __name__ == '__main__':
    sys.exit(main())
