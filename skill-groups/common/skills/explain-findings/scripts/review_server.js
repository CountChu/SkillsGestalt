#!/usr/bin/env node
/**
 * Serve the pages of the explain-findings skill, keep the answers that the user picks on a page whose findings
 * have options, and show the files that the excerpts link to.
 *
 * "Step 2 - Draw the page" writes findings.html in the Checkpoint Dir of its run,
 * checkpoints/explain-findings/{yymmdd}.{N}/, with render_findings.py, and makes sure that this server runs when a
 * finding has options. This server serves every such page - /<dir>/ is the page of <root>/<dir>/ - with an index
 * at / that lists each page and how many of its questions have an answer. The page sends all its answers with
 * PUT /<dir>/answers, and this server writes them to answers.json in that Checkpoint Dir: it is the one writer of
 * that file, and "Step 4 - Read the answers" reads it with render_findings.py --answers. A finding or an option
 * letter that the page does not hold is refused. GET /src/<path>?l=N&e=M shows a text file of the workspace with
 * its line numbers, lines N to M marked; a path outside the workspace, or in .git, is refused.
 *
 * The root is checkpoints/explain-findings under the workspace root, and a relative --root is read from the
 * workspace root as well. The workspace root is the directory --workspace names, or else the nearest directory,
 * from the current directory up, whose config.yaml has skillGroups.
 *
 * Loopback only (127.0.0.1), port 8793 unless --port says otherwise - the review servers of asd-ste,
 * check-rsdc and check-skill use 8790 to 8792. Node stdlib only - no npm install, no CDN, works offline.
 * It runs until it is stopped: kill <pid> on macOS and Linux, Stop-Process -Id <pid> in PowerShell;
 * /healthz gives the pid.
 *
 * Usage:
 *   node review_server.js [--workspace DIR] [--root checkpoints/explain-findings] [--port 8793] [--host 127.0.0.1]
 *   node review_server.js --probe [--port 8793] [--host 127.0.0.1]
 *
 * --probe asks whether an explain-findings server answers at host:port, and exits 0 when one does, 1 when nothing
 * answers there, and 2 when something else does; it prints the root of a server that answers.
 * Serving exits 1 when the port is taken, and 2 when it finds no workspace root.
 */

'use strict';

const http = require('http');
const fs = require('fs');
const path = require('path');

const SERVICE = 'explain-findings-review';
const PAGE = 'findings.html';
const ANSWERS = 'answers.json';
const DIR_RE = /^[A-Za-z0-9._-]+$/;
const ID_RE = /^[A-Za-z0-9._+-]+$/;
const CARD_IN_PAGE = /class='card ask' data-id='([^']+)' data-choices='([^']*)'/g;
const TITLE_IN_PAGE = /<title>([^<]*)<\/title>/;
const MAX_BODY = 1024 * 1024;
const MAX_SRC = 2 * 1024 * 1024;
const MAX_COMMENT = 2000;

// The workspace configuration: a config.yaml with a top-level skillGroups mapping. Node has no YAML
// parser, so the one key is read as text: a line `skillGroups:` with nothing after it but a comment,
// and then an indented key; or a flow mapping on the line itself.
function isWorkspaceConfig(dir) {
  let lines;
  try { lines = fs.readFileSync(path.join(dir, 'config.yaml'), 'utf8').split(/\r?\n/); } catch (e) { return false; }
  for (let i = 0; i < lines.length; i++) {
    const m = /^skillGroups:(.*)$/.exec(lines[i]);
    if (!m) continue;
    const rest = m[1].replace(/(^|\s)#.*$/, '').trim();
    if (rest) return rest.startsWith('{');
    for (let j = i + 1; j < lines.length; j++) {
      if (/^\s*(#.*)?$/.test(lines[j])) continue;
      return /^\s+[^\s#-][^:]*:(\s|$)/.test(lines[j]);
    }
    return false;
  }
  return false;
}

function workspaceRoot(explicit) {
  if (explicit) {
    let root;
    try { root = fs.realpathSync(path.resolve(explicit)); } catch (e) { throw new Error(`--workspace ${explicit}: no such directory`); }
    if (!isWorkspaceConfig(root)) throw new Error(`--workspace ${explicit}: ${root} holds no config.yaml with skillGroups - name the root of the workspace`);
    return root;
  }
  const here = fs.realpathSync(process.cwd());
  for (let dir = here; ; dir = path.dirname(dir)) {
    if (isWorkspaceConfig(dir)) return dir;
    if (path.dirname(dir) === dir) throw new Error(`no config.yaml with skillGroups in ${here} or in a directory above it - run from the workspace, or pass --workspace`);
  }
}

function parseArgs(argv) {
  const opt = { workspace: null, root: 'checkpoints/explain-findings', port: 8793, host: '127.0.0.1', probe: false };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--probe') opt.probe = true;
    else if (a === '--workspace' || a === '--root' || a === '--port' || a === '--host') {
      const v = argv[++i];
      if (v === undefined) throw new Error(`${a} needs a value`);
      opt[a.slice(2)] = a === '--port' ? Number(v) : v;
    } else throw new Error(`unknown argument: ${a}`);
  }
  if (!Number.isInteger(opt.port) || opt.port < 0 || opt.port > 65535) throw new Error(`not a port: ${opt.port}`);
  if (!opt.probe) {
    opt.workspace = workspaceRoot(opt.workspace);
    opt.root = path.resolve(opt.workspace, opt.root);
  }
  return opt;
}

function now() {
  const d = new Date(), p = n => String(n).padStart(2, '0');
  return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())} ${p(d.getHours())}:${p(d.getMinutes())}:${p(d.getSeconds())}`;
}

function escape(s) {
  return String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
}

// Each question id of the page, with the option letters that it has.
function pageCards(dir) {
  const text = fs.readFileSync(path.join(dir, PAGE), 'utf8');
  const cards = new Map();
  for (const m of text.matchAll(CARD_IN_PAGE)) cards.set(m[1], new Set(m[2].split(' ').filter(Boolean)));
  const t = TITLE_IN_PAGE.exec(text);
  return { cards, title: t ? t[1] : '' };
}

function readAnswers(dir) {
  try {
    const j = JSON.parse(fs.readFileSync(path.join(dir, ANSWERS), 'utf8'));
    if (j && typeof j.answers === 'object' && j.answers) return j;
  } catch (e) { /* no answers yet, or a file that cannot be read: the page starts from the recommended options */ }
  return { answers: {} };
}

function reviewDirs(root) {
  let names = [];
  try { names = fs.readdirSync(root); } catch (e) { return []; }
  return names.filter(n => DIR_RE.test(n) && fs.existsSync(path.join(root, n, PAGE))).sort().reverse();
}

const STYLE = `:root{--bg:#fbfbfa;--fg:#1f2328;--mut:#6b7280;--line:#e5e7eb;--card:#fff;--acc:#2563eb;--ok:#15803d;--mark:#fff3bf}
@media (prefers-color-scheme: dark){:root{--bg:#16181d;--fg:#e6e8eb;--mut:#9aa1ab;--line:#2b2f36;--card:#1d2026;--acc:#6ea8ff;--ok:#4ade80;--mark:#4a3f12}}
body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.6 -apple-system,"PingFang TC","Noto Sans TC",system-ui,sans-serif;padding:20px 24px}
h1{font-size:20px;margin:0 0 4px} .mut{color:var(--mut);font-size:13px} a{color:var(--acc)}
table{border-collapse:collapse;margin-top:14px;background:var(--card);border:1px solid var(--line)}
th,td{border-top:1px solid var(--line);padding:6px 12px;text-align:left} th{font-size:12px;color:var(--mut)}
.ok{color:var(--ok)} code{font:13px ui-monospace,Menlo,monospace}
pre{font:12.5px/1.5 ui-monospace,Menlo,monospace;margin:12px 0;background:var(--card);border:1px solid var(--line)}
pre div{padding:0 10px;white-space:pre}pre div.m{background:var(--mark)}
pre span{display:inline-block;width:4.5em;padding-right:12px;text-align:right;color:var(--mut);user-select:none}`;

function indexPage(opt) {
  const rows = reviewDirs(opt.root).map(name => {
    const dir = path.join(opt.root, name);
    let total = 0, done = 0, title = '', updated = '';
    try {
      const p = pageCards(dir);
      const a = readAnswers(dir);
      title = p.title;
      updated = a.updated || '';
      total = p.cards.size;
      for (const id of p.cards.keys()) if (a.answers[id] && a.answers[id].c) done++;
    } catch (e) { /* a page that cannot be read shows no counts */ }
    return `<tr><td><a href="/${encodeURIComponent(name)}/">${escape(name)}</a></td><td>${title}</td>`
      + `<td>${total}</td><td class="ok">${done}</td><td class="mut">${escape(updated)}</td></tr>`;
  });
  return `<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>explain-findings</title><style>${STYLE}</style></head><body>
<h1>explain-findings</h1><div class="mut">This server serves each page under <code>${escape(opt.root)}</code>; the answers go into the <code>${ANSWERS}</code> of each Checkpoint Dir.
PID ${process.pid}: to stop it, run <code>kill ${process.pid}</code> on macOS and Linux, or <code>Stop-Process -Id ${process.pid}</code> in PowerShell.</div>
<table><tr><th>Run</th><th>Title</th><th>Questions</th><th>Answered</th><th>Updated</th></tr>${rows.join('') || '<tr><td colspan="5" class="mut">No page yet</td></tr>'}</table>
</body></html>\n`;
}

function send(res, code, type, body, extra = {}) {
  res.writeHead(code, { 'Content-Type': type, 'Cache-Control': 'no-store', ...extra });
  res.end(body);
}

function json(res, code, value) {
  send(res, code, 'application/json; charset=utf-8', JSON.stringify(value));
}

function readBody(req) {
  return new Promise((resolve, reject) => {
    const chunks = [];
    let size = 0;
    req.on('data', c => {
      size += c.length;
      if (size > MAX_BODY) { reject(new Error('body over 1 MiB')); req.destroy(); return; }
      chunks.push(c);
    });
    req.on('end', () => resolve(Buffer.concat(chunks).toString('utf8')));
    req.on('error', reject);
  });
}

async function saveAnswers(req, res, dir) {
  let body;
  try { body = JSON.parse(await readBody(req)); } catch (e) { return json(res, 400, { error: `not JSON: ${e.message}` }); }
  const answers = body && body.answers;
  if (!answers || typeof answers !== 'object' || Array.isArray(answers)) return json(res, 400, { error: 'the body holds no answers object' });
  let cards;
  try { cards = pageCards(dir).cards; } catch (e) { return json(res, 404, { error: 'the page cannot be read' }); }
  const out = {};
  for (const [id, v] of Object.entries(answers)) {
    if (!ID_RE.test(id) || !cards.has(id)) return json(res, 400, { error: `no finding ${id} with options on this page` });
    const c = String((v && v.c) || '');
    const comment = String((v && v.comment) || '').slice(0, MAX_COMMENT);
    if (c && !cards.get(id).has(c)) return json(res, 400, { error: `not an option of finding ${id}: ${JSON.stringify(c)}` });
    if (!c && !comment) continue;
    out[id] = { c, comment };
  }
  const record = { version: 1, updated: now(), answers: out };
  const file = path.join(dir, ANSWERS), tmp = `${file}.tmp-${process.pid}`;
  try {
    fs.writeFileSync(tmp, JSON.stringify(record, null, 1) + '\n', 'utf8');
    fs.renameSync(tmp, file);
  } catch (e) {
    return json(res, 500, { error: `${ANSWERS} cannot be written: ${e.message}` });
  }
  let done = 0;
  for (const id of cards.keys()) if (out[id] && out[id].c) done++;
  return json(res, 200, { saved: Object.keys(out).length, answered: done, total: cards.size, updated: record.updated });
}

// A text file of the workspace, with its line numbers, lines l to e marked.
function sourcePage(opt, parts, url, res) {
  const rel = parts.join('/');
  if (parts.some(p => p === '..' || p === '' || p === '.git')) return send(res, 403, 'text/plain; charset=utf-8', 'not a file that this server shows\n');
  let file;
  try { file = fs.realpathSync(path.join(opt.workspace, ...parts)); } catch (e) { return send(res, 404, 'text/plain; charset=utf-8', `no file ${rel}\n`); }
  const inside = path.relative(opt.workspace, file);
  if (!inside || inside.startsWith('..') || path.isAbsolute(inside) || inside.split(path.sep)[0] === '.git') {
    return send(res, 403, 'text/plain; charset=utf-8', 'not a file of the workspace\n');
  }
  let st;
  try { st = fs.statSync(file); } catch (e) { return send(res, 404, 'text/plain; charset=utf-8', `no file ${rel}\n`); }
  if (!st.isFile() || st.size > MAX_SRC) return send(res, 403, 'text/plain; charset=utf-8', 'not a text file of 2 MiB or less\n');
  const buf = fs.readFileSync(file);
  if (buf.includes(0)) return send(res, 403, 'text/plain; charset=utf-8', 'not a text file\n');
  const lines = buf.toString('utf8').split(/\r?\n/);
  const l = Number(url.searchParams.get('l')) || 0;
  const e = Number(url.searchParams.get('e')) || l;
  const body = lines.map((t, i) => {
    const n = i + 1;
    return `<div id="L${n}"${n >= l && n <= e ? ' class="m"' : ''}><span>${n}</span>${escape(t)}</div>`;
  }).join('');
  return send(res, 200, 'text/html; charset=utf-8', `<!doctype html><html><head><meta charset="utf-8"><title>${escape(rel)}</title>
<style>${STYLE}</style></head><body><h1><code>${escape(rel)}</code></h1><div class="mut">${l ? `L${l}${e !== l ? `-${e}` : ''}` : ''}</div><pre>${body}</pre>
<script>const t=document.getElementById(location.hash.slice(1));if(t)t.scrollIntoView({block:'center'});</script></body></html>\n`);
}

function handler(opt) {
  return (req, res) => {
    const url = new URL(req.url, 'http://localhost');
    let parts;
    try { parts = url.pathname.split('/').filter(Boolean).map(decodeURIComponent); }
    catch (e) { return send(res, 400, 'text/plain; charset=utf-8', 'bad path\n'); }
    if (url.pathname === '/') return send(res, 200, 'text/html; charset=utf-8', indexPage(opt));
    if (url.pathname === '/healthz') return json(res, 200, { service: SERVICE, root: opt.root, pid: process.pid });
    if (parts[0] === 'src') {
      if (req.method !== 'GET' && req.method !== 'HEAD') return send(res, 405, 'text/plain; charset=utf-8', 'GET only\n');
      return sourcePage(opt, parts.slice(1), url, res);
    }
    const name = parts[0];
    if (!name || !DIR_RE.test(name) || parts.length > 2) return send(res, 404, 'text/plain; charset=utf-8', 'not found\n');
    const dir = path.join(opt.root, name);
    if (!fs.existsSync(path.join(dir, PAGE))) return send(res, 404, 'text/plain; charset=utf-8', `no findings.html in ${name}\n`);
    if (parts.length === 1) {
      if (!url.pathname.endsWith('/')) return send(res, 301, 'text/plain; charset=utf-8', '', { Location: `/${encodeURIComponent(name)}/` });
      if (req.method !== 'GET' && req.method !== 'HEAD') return send(res, 405, 'text/plain; charset=utf-8', 'GET only\n');
      return send(res, 200, 'text/html; charset=utf-8', fs.readFileSync(path.join(dir, PAGE)));
    }
    if (parts[1] !== 'answers') return send(res, 404, 'text/plain; charset=utf-8', 'not found\n');
    if (req.method === 'GET') return json(res, 200, readAnswers(dir));
    if (req.method === 'PUT') return saveAnswers(req, res, dir);
    return send(res, 405, 'text/plain; charset=utf-8', 'GET or PUT only\n');
  };
}

function probe(opt) {
  const req = http.get({ host: opt.host, port: opt.port, path: '/healthz', timeout: 1500 }, res => {
    let body = '';
    res.on('data', c => { body += c; });
    res.on('end', () => {
      let j = null;
      try { j = JSON.parse(body); } catch (e) { /* not ours */ }
      if (j && j.service === SERVICE) {
        console.log(`an explain-findings server answers at http://${opt.host}:${opt.port}/ - root ${j.root}, pid ${j.pid}`);
        process.exit(0);
      }
      console.log(`something else answers at http://${opt.host}:${opt.port}/ - not an explain-findings server`);
      process.exit(2);
    });
  });
  req.on('timeout', () => { req.destroy(); console.log(`nothing answers at http://${opt.host}:${opt.port}/`); process.exit(1); });
  req.on('error', () => { console.log(`nothing answers at http://${opt.host}:${opt.port}/`); process.exit(1); });
}

function main() {
  let opt;
  try { opt = parseArgs(process.argv.slice(2)); } catch (e) { console.error(`error: ${e.message}`); process.exit(2); }
  if (opt.probe) return probe(opt);
  const server = http.createServer(handler(opt));
  server.on('error', e => {
    if (e.code === 'EADDRINUSE') console.error(`port ${opt.port} is already in use - another program, or another explain-findings server, is running there.`);
    else console.error(`error: ${e.message}`);
    process.exit(1);
  });
  server.listen(opt.port, opt.host, () => {
    console.log(`explain-findings review server, pid ${process.pid}`);
    console.log(`  root        ${opt.root}`);
    console.log(`  serving     http://${opt.host}:${server.address().port}/`);
  });
}

main();
