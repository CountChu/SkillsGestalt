#!/usr/bin/env node
/**
 * Serve the review pages of the check-skill skill, and keep the choices that the user makes on each.
 *
 * Step 4 builds a review page, review.html, in the Checkpoint Dir of its run,
 * checkpoints/check-skill/{yymmdd}.{N}/, with make_review.py. This server serves every one of them -
 * /<dir>/ is the page of <root>/<dir>/ - with an index at / that lists each page, the skills that its
 * entries.json names, and how many entries have a choice. On the page, the user gives each entry of the
 * report a choice: apply (a direct fix), an option letter (a decision entry), skip, or ? (to be
 * explained), and a comment. The page sends all of them with PUT /<dir>/status, and this server writes
 * them to review-status.json in that Checkpoint Dir: it is the one writer of that file, and Step 6
 * of check-skill reads it. A key or a choice that the page does not hold is refused, so a page built
 * again after an entry changed cannot bring back the old entry's choice. A page opened as a file
 * cannot save, and says so.
 *
 * The review root is checkpoints/check-skill under the workspace root, and a relative --root is read
 * from the workspace root as well. The workspace root is the directory --workspace names, or else the
 * nearest directory, from the current directory up, whose config.yaml has skillGroups. It is never
 * found from this file: a workspace can read this skill group in place from a different workspace.
 *
 * Loopback only (127.0.0.1), port 8792 unless --port says otherwise - the review servers of asd-ste
 * and check-rsdc use 8790 and 8791. Node stdlib only - no npm install, no CDN, works offline. It
 * runs until it is stopped: kill <pid> on macOS and Linux, Stop-Process -Id <pid> in PowerShell;
 * /healthz gives the pid.
 *
 * Usage:
 *   node review_server.js [--workspace DIR] [--root checkpoints/check-skill] [--port 8792] [--host 127.0.0.1]
 *   node review_server.js --probe [--port 8792] [--host 127.0.0.1]
 *
 * --probe asks whether a check-skill review server answers at host:port, and exits 0 when one does, 1
 * when nothing answers there, and 2 when something else does; it prints the review root of a review
 * server that answers. Serving exits 1 when the port is taken, and 2 when it finds no workspace root.
 */

'use strict';

const http = require('http');
const fs = require('fs');
const path = require('path');

const SERVICE = 'check-skill-review';
const PAGE = 'review.html';
const STATUS = 'review-status.json';
const ENTRIES = 'entries.json';
const DIR_RE = /^[A-Za-z0-9._-]+$/;
const KEY_RE = /^[0-9]+:[1-6]\.[0-9]+:[0-9a-f]{8}$/;
const KEY_IN_PAGE = /class="card" data-key="([^"]+)" data-choices="([^"]*)"/g;
const MAX_BODY = 1024 * 1024;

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
    if (!isWorkspaceConfig(root)) throw new Error(`--workspace ${explicit}: ${root} holds no config.yaml with skillGroups - name the root of the workspace the skill runs in`);
    return root;
  }
  const here = fs.realpathSync(process.cwd());
  for (let dir = here; ; dir = path.dirname(dir)) {
    if (isWorkspaceConfig(dir)) return dir;
    if (path.dirname(dir) === dir) throw new Error(`no config.yaml with skillGroups in ${here} or in a directory above it - run from the workspace the skill runs in, or pass --workspace`);
  }
}

function parseArgs(argv) {
  const opt = { workspace: null, root: 'checkpoints/check-skill', port: 8792, host: '127.0.0.1', probe: false };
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
  if (!opt.probe) opt.root = path.resolve(workspaceRoot(opt.workspace), opt.root);
  return opt;
}

function now() {
  const d = new Date(), p = n => String(n).padStart(2, '0');
  return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())} ${p(d.getHours())}:${p(d.getMinutes())}:${p(d.getSeconds())}`;
}

function escape(s) {
  return String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
}

// Each entry key of the page, with the choices that the entry has.
function pageKeys(dir) {
  const text = fs.readFileSync(path.join(dir, PAGE), 'utf8');
  const keys = new Map();
  for (const m of text.matchAll(KEY_IN_PAGE)) keys.set(m[1], new Set(m[2].split(' ').filter(Boolean)));
  return keys;
}

function readStatus(dir) {
  try {
    const j = JSON.parse(fs.readFileSync(path.join(dir, STATUS), 'utf8'));
    if (j && typeof j.entries === 'object' && j.entries) return j;
  } catch (e) { /* no status yet, or one that cannot be read: the page starts from pending */ }
  return { entries: {} };
}

function skillsOf(dir) {
  try {
    const j = JSON.parse(fs.readFileSync(path.join(dir, ENTRIES), 'utf8'));
    return (j.skills || []).map(s => String(s.skill || '')).join(', ');
  } catch (e) { return ''; }
}

function counts(keys, entries) {
  let done = 0, q = 0;
  for (const k of keys.keys()) {
    const c = entries[k] && entries[k].c;
    if (c === '?') q++;
    else if (c) done++;
  }
  return { total: keys.size, done, q, open: keys.size - done - q };
}

function reviewDirs(root) {
  let names = [];
  try { names = fs.readdirSync(root); } catch (e) { return []; }
  return names.filter(n => DIR_RE.test(n) && fs.existsSync(path.join(root, n, PAGE))).sort().reverse();
}

const STYLE = `:root{--bg:#fbfbfa;--fg:#1f2328;--mut:#6b7280;--line:#e5e7eb;--card:#fff;--acc:#2563eb;--ok:#15803d;--q:#b45309}
@media (prefers-color-scheme: dark){:root{--bg:#16181d;--fg:#e6e8eb;--mut:#9aa1ab;--line:#2b2f36;--card:#1d2026;--acc:#6ea8ff;--ok:#4ade80;--q:#f0b35a}}
body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.6 -apple-system,"PingFang TC","Noto Sans TC",system-ui,sans-serif;padding:20px 24px}
h1{font-size:22px;margin:0 0 4px} .mut{color:var(--mut);font-size:13px} a{color:var(--acc)}
table{border-collapse:collapse;margin-top:14px;background:var(--card);border:1px solid var(--line)}
th,td{border-top:1px solid var(--line);padding:6px 12px;text-align:left} th{font-size:12px;color:var(--mut)}
.ok{color:var(--ok)} .q{color:var(--q)} code{font:13px ui-monospace,Menlo,monospace}`;

function indexPage(opt) {
  const rows = reviewDirs(opt.root).map(name => {
    const dir = path.join(opt.root, name);
    let c = { total: 0, done: 0, q: 0, open: 0 }, updated = '';
    try {
      const st = readStatus(dir);
      c = counts(pageKeys(dir), st.entries);
      updated = st.updated || '';
    } catch (e) { /* a page that cannot be read shows no counts */ }
    return `<tr><td><a href="/${encodeURIComponent(name)}/">${escape(name)}</a></td><td><code>${escape(skillsOf(dir))}</code></td>`
      + `<td>${c.total}</td><td class="ok">${c.done}</td><td class="q">${c.q}</td><td>${c.open}</td><td class="mut">${escape(updated)}</td></tr>`;
  });
  return `<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>check-skill 審核</title><style>${STYLE}</style></head><body>
<h1>check-skill 審核</h1><div class="mut">審核伺服器服務 <code>${escape(opt.root)}</code> 底下每一份審核頁；選擇存在各自 Checkpoint Dir 的 <code>${STATUS}</code>。
PID ${process.pid}：要關掉它，macOS／Linux 執行 <code>kill ${process.pid}</code>，PowerShell 執行 <code>Stop-Process -Id ${process.pid}</code>。</div>
<table><tr><th>執行</th><th>Skill</th><th>項目</th><th>已決定</th><th>待解釋</th><th>待定</th><th>最後更新</th></tr>${rows.join('') || '<tr><td colspan="7" class="mut">還沒有任何審核頁</td></tr>'}</table>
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

async function saveStatus(req, res, dir) {
  let body;
  try { body = JSON.parse(await readBody(req)); } catch (e) { return json(res, 400, { error: `not JSON: ${e.message}` }); }
  const entries = body && body.entries;
  if (!entries || typeof entries !== 'object' || Array.isArray(entries)) return json(res, 400, { error: 'the body holds no entries object' });
  let keys;
  try { keys = pageKeys(dir); } catch (e) { return json(res, 404, { error: 'the review page cannot be read' }); }
  const out = {};
  for (const [k, v] of Object.entries(entries)) {
    if (!KEY_RE.test(k) || !keys.has(k)) return json(res, 400, { error: `no entry ${k} on this review page` });
    const c = String((v && v.c) || '');
    const comment = String((v && v.comment) || '').slice(0, 200);
    if (c && !keys.get(k).has(c)) return json(res, 400, { error: `not a choice of entry ${k}: ${JSON.stringify(c)}` });
    if (!c && !comment) continue;
    out[k] = { c, comment };
  }
  const record = { version: 2, updated: now(), entries: out };
  const file = path.join(dir, STATUS), tmp = `${file}.tmp-${process.pid}`;
  try {
    fs.writeFileSync(tmp, JSON.stringify(record, null, 1) + '\n', 'utf8');
    fs.renameSync(tmp, file);
  } catch (e) {
    return json(res, 500, { error: `${STATUS} cannot be written: ${e.message}` });
  }
  return json(res, 200, { saved: Object.keys(out).length, updated: record.updated, ...counts(keys, out) });
}

function handler(opt) {
  return (req, res) => {
    const url = new URL(req.url, 'http://localhost');
    let parts;
    try { parts = url.pathname.split('/').filter(Boolean).map(decodeURIComponent); }
    catch (e) { return send(res, 400, 'text/plain; charset=utf-8', 'bad path\n'); }
    if (url.pathname === '/') return send(res, 200, 'text/html; charset=utf-8', indexPage(opt));
    if (url.pathname === '/healthz') return json(res, 200, { service: SERVICE, root: opt.root, pid: process.pid });
    const name = parts[0];
    if (!name || !DIR_RE.test(name) || parts.length > 2) return send(res, 404, 'text/plain; charset=utf-8', 'not found\n');
    const dir = path.join(opt.root, name);
    if (!fs.existsSync(path.join(dir, PAGE))) return send(res, 404, 'text/plain; charset=utf-8', `no review page in ${name}\n`);
    if (parts.length === 1) {
      if (!url.pathname.endsWith('/')) return send(res, 301, 'text/plain; charset=utf-8', '', { Location: `/${encodeURIComponent(name)}/` });
      if (req.method !== 'GET' && req.method !== 'HEAD') return send(res, 405, 'text/plain; charset=utf-8', 'GET only\n');
      return send(res, 200, 'text/html; charset=utf-8', fs.readFileSync(path.join(dir, PAGE)));
    }
    if (parts[1] !== 'status') return send(res, 404, 'text/plain; charset=utf-8', 'not found\n');
    if (req.method === 'GET') return json(res, 200, readStatus(dir));
    if (req.method === 'PUT') return saveStatus(req, res, dir);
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
        console.log(`a check-skill review server answers at http://${opt.host}:${opt.port}/ - root ${j.root}, pid ${j.pid}`);
        process.exit(0);
      }
      console.log(`something else answers at http://${opt.host}:${opt.port}/ - not a check-skill review server`);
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
    if (e.code === 'EADDRINUSE') console.error(`port ${opt.port} is already in use - another program, or another review server, is running there.`);
    else console.error(`error: ${e.message}`);
    process.exit(1);
  });
  server.listen(opt.port, opt.host, () => {
    console.log(`check-skill review server, pid ${process.pid}`);
    console.log(`  root        ${opt.root}`);
    console.log(`  serving     http://${opt.host}:${server.address().port}/`);
  });
}

main();
