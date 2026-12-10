/**
 * AppDock: one program that runs many docks.
 *
 * Each Forge registers its docks and its apps over HTTP. Each dock is a port with a page of
 * buttons, one for each app of the dock; a mounted app answers under the path of its href,
 * through the createApp() of its own app.js, so that its own server does not have to run.
 *
 * AppDock knows no Forge, no app and no port of a dock before a Forge registers them. The
 * rules of a registration are in the python kernel, scripts/registry.py: this file passes a
 * request through, writes the registry that the kernel returns, and opens and closes ports.
 *
 * createApp(options) returns the (req, res) handler of the control surface: the overview page
 * and the registration API. The handler also has close(), which closes every dock.
 *
 * Node standard library only.
 */

'use strict';

const http = require('http');
const fs = require('fs');
const path = require('path');
const { spawn, spawnSync } = require('child_process');

const HERE = __dirname;
const APP_CONFIG = path.join(HERE, 'app.config.json');
const KERNEL = path.join(HERE, 'scripts', 'registry.py');
const PUBLIC_DIR = path.join(HERE, 'public');
const BODY_LIMIT = 1024 * 1024;
// A body larger than this is not read to its end: the connection closes after the answer 413.
const DRAIN_LIMIT = 16 * BODY_LIMIT;
// The addresses of this computer. Only they can use the registration API.
const LOCAL = new Set(['127.0.0.1', '::1', '::ffff:127.0.0.1']);
const FORGE_PATH = /^\/api\/forges\/([A-Za-z0-9][A-Za-z0-9_.-]{0,63})$/;

// ------------------------------------------------------------------------------- config ---

const CONFIG_FIELDS = { title: 'string', port: 'number', registry: 'string',
                        pythonCandidates: 'object', assembledAt: 'string' };

/** Read app.config.json. A file that is missing, is not JSON, or lacks a field is never
 *  patched: each problem is named, and AppDock does not start. */
function readAppConfig(file = APP_CONFIG) {
  let app;
  try { app = JSON.parse(fs.readFileSync(file, 'utf8')); }
  catch (err) { return { problems: [`${path.basename(file)} cannot be read as JSON: ${err.message}`] }; }
  if (!app || typeof app !== 'object' || Array.isArray(app)) {
    return { problems: [`${path.basename(file)} is not a JSON object`] };
  }
  const problems = [];
  for (const [k, kind] of Object.entries(CONFIG_FIELDS)) {
    if (app[k] === undefined || app[k] === null) problems.push(`${k} is missing`);
    else if (typeof app[k] !== kind) problems.push(`${k} is not a ${kind}`);
  }
  if (!problems.length && !Number.isInteger(app.port)) problems.push('port is not a whole number');
  if (!problems.length && (!Array.isArray(app.pythonCandidates) || !app.pythonCandidates.length)) {
    problems.push('pythonCandidates is not a list of commands');
  }
  return problems.length ? { problems } : { app };
}

/** The first command of the list that answers as Python 3. */
function findPython(candidates) {
  for (const cmd of candidates) {
    const r = spawnSync(cmd, ['--version'], { encoding: 'utf8', timeout: 10000 });
    const text = `${r.stdout || ''}${r.stderr || ''}`.trim();
    if (r.status === 0 && /^Python 3\./.test(text)) return { cmd, version: text };
  }
  return null;
}

// ------------------------------------------------------------------------------- kernel ---

function kernelSync(python, req) {
  const r = spawnSync(python, [KERNEL], { input: JSON.stringify(req), encoding: 'utf8',
                                           timeout: 30000 });
  if (r.status !== 0) throw new Error(`the kernel failed: ${(r.stderr || '').trim() || r.status}`);
  return JSON.parse(r.stdout);
}

function kernel(python, req) {
  return new Promise((resolve, reject) => {
    const child = spawn(python, [KERNEL], { stdio: ['pipe', 'pipe', 'pipe'] });
    let out = '';
    let err = '';
    child.stdout.on('data', (b) => { out += b; });
    child.stderr.on('data', (b) => { err += b; });
    child.on('error', reject);
    child.on('close', (code) => {
      if (code !== 0) return reject(new Error(`the kernel failed: ${err.trim() || code}`));
      try { resolve(JSON.parse(out)); } catch (e) { reject(new Error(`the kernel gave no JSON: ${e.message}`)); }
    });
    child.stdin.end(JSON.stringify(req));
  });
}

// ----------------------------------------------------------------------------- registry ---

function readRegistry(file) {
  if (!fs.existsSync(file)) return { version: 1, forges: {} };
  return JSON.parse(fs.readFileSync(file, 'utf8'));
}

/** Written to a temporary file first, so that a stop in the middle never leaves half a file. */
function writeRegistry(file, reg) {
  const tmp = `${file}.tmp`;
  fs.writeFileSync(tmp, `${JSON.stringify(reg, null, 2)}\n`);
  fs.renameSync(tmp, file);
}

// ------------------------------------------------------------------------------- pages ---

function esc(s) {
  return String(s === null || s === undefined ? '' : s)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}

function send(res, code, type, body) {
  res.writeHead(code, { 'content-type': type, 'content-length': Buffer.byteLength(body),
                        'cache-control': 'no-store' });
  res.end(body);
}

function sendJson(res, code, obj) {
  send(res, code, 'application/json; charset=utf-8', `${JSON.stringify(obj, null, 2)}\n`);
}

function sendCss(res) {
  try { send(res, 200, 'text/css; charset=utf-8', fs.readFileSync(path.join(PUBLIC_DIR, 'app.css'), 'utf8')); }
  catch { send(res, 500, 'text/plain; charset=utf-8', 'app.css is missing from public/\n'); }
}

function page(title, body) {
  return `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(title)}</title>
<link rel="stylesheet" href="./app.css">
</head>
<body>
<main>
${body}
</main>
</body>
</html>
`;
}

/** The name of the browser tab of an app: an app button opens its app in this tab, so that a
 *  second choice of the same app goes back to the tab that is open. A mount is named by the
 *  port of its dock and its path, and a link by its href, so that the dock page and the mode
 *  All apps name one app with the same name. */
function appTarget(port, a) {
  return /^[a-z][a-z0-9+.-]*:/i.test(a.href) ? `app ${a.href}` : `app ${port}${a.href}`;
}

function renderDockPage(dock) {
  const buttons = dock.apps.length
    ? dock.apps.map((a) => {
      const note = a.note ? `\n      <span class="note">${esc(a.note)}</span>` : '';
      return `    <a href="${esc(a.href)}" target="${esc(appTarget(dock.port, a))}">
      <span class="label">${esc(a.label)}</span>
      <span class="url">${esc(a.href)}</span>${note}
      <span class="forge">${esc(a.forge)}</span>
    </a>`;
    }).join('\n')
    : '    <p class="empty">No app is in this dock.</p>';
  return page(dock.title, `  <h1>${esc(dock.title)}</h1>
  <p>Pick an app.</p>
  <div class="buttons">
${buttons}
  </div>`);
}

/** The two modes of the overview page: `docks`, the table, and `apps`, every app of every
 *  dock. Each mode links to the other, so that the mode is in the address of the page. */
const MODES = [['docks', 'Docks', './'], ['apps', 'All apps', './?mode=apps']];

function modeSwitch(current) {
  const items = MODES.map(([name, label, href]) => (name === current
    ? `<strong>${label}</strong>`
    : `<a class="plain" href="${href}">${label}</a>`));
  return `  <p class="modes">${items.join(' · ')}</p>`;
}

/** The mounts of a dock that are not mounted, in red, or nothing. */
function mountNote(d) {
  const failed = d.mounts.filter((m) => m.error);
  return failed.length
    ? `<br><span class="bad">${failed.length} app(s) not mounted: `
      + `${failed.map((m) => `${esc(m.prefix)} - ${esc(m.error)}`).join('; ')}</span>`
    : '';
}

function dockStatus(d) {
  return d.error ? `<span class="bad">${esc(d.error)}</span>` : '<span class="good">up</span>';
}

/** The address of an app button on the overview page: a mount answers on the port of its dock,
 *  and a link, with a scheme of its own, is its href. */
function appAddress(state, d, a) {
  return /^[a-z][a-z0-9+.-]*:/i.test(a.href) ? a.href : `http://${state.host}:${d.port}${a.href}`;
}

function appButton(href, target, a) {
  const note = a.note ? `\n        <span class="note">${esc(a.note)}</span>` : '';
  const open = href === null
    ? '<a class="off" aria-disabled="true">'
    : `<a href="${esc(href)}" target="${esc(target)}">`;
  return `      ${open}
        <span class="label">${esc(a.label)}</span>
        <span class="url">${esc(href === null ? a.href : href)}</span>${note}
        <span class="forge">${esc(a.forge)}</span>
      </a>`;
}

/** The mode `apps`: one section for each dock, with the buttons of its apps. The buttons of a
 *  dock that is not open are shown, and do not link, because nothing answers on its port. */
function renderAllApps(state) {
  const sections = state.docks.map((d) => {
    const buttons = d.apps.length
      ? d.apps.map((a) => appButton(d.error ? null : appAddress(state, d, a), appTarget(d.port, a), a)).join('\n')
      : '      <p class="empty">No app is in this dock.</p>';
    return `  <section class="dock">
    <h2>${esc(d.title)}</h2>
    <p><a class="plain" href="http://${esc(state.host)}:${d.port}/">${d.port}</a> · ${dockStatus(d)}${mountNote(d)}</p>
    <div class="buttons">
${buttons}
    </div>
  </section>`;
  }).join('\n');
  return sections;
}

function renderOverview(state, mode = 'docks') {
  const rows = state.docks.map((d) => {
    return `    <tr>
      <td>${esc(d.name)}</td>
      <td>${esc(d.title)}</td>
      <td><a class="plain" href="http://${esc(state.host)}:${d.port}/">${d.port}</a></td>
      <td>${dockStatus(d)}${mountNote(d)}</td>
      <td>${esc(d.forges.join(', '))}</td>
      <td>${d.apps.length}</td>
    </tr>`;
  }).join('\n');
  const empty = '  <p class="empty">No Forge is registered. A Forge registers its docks and apps with POST ./api/forges/&lt;forge&gt;.</p>';
  const table = !state.docks.length ? empty : mode === 'apps' ? renderAllApps(state) : `  <table>
    <thead><tr><th>Dock</th><th>Title</th><th>Port</th><th>Status</th><th>Forges</th><th>Apps</th></tr></thead>
    <tbody>
${rows}
    </tbody>
  </table>`;
  return page(state.title, `  <h1>${esc(state.title)}</h1>
  <p>${state.docks.length} dock(s) from ${state.forgeCount} Forge(s).</p>
${modeSwitch(mode)}
${table}`);
}

// -------------------------------------------------------------------------------- mounts ---

/** Longest prefix first, so that /a/b is not taken by /a. */
function matchMount(mounts, rawPath) {
  for (const m of mounts) {
    if (m.prefix && (rawPath === m.prefix || rawPath.startsWith(`${m.prefix}/`))) return m;
  }
  return null;
}

function mountFailed(res, m, err) {
  const msg = String(err && err.message ? err.message : err);
  console.error(`mount ${m.prefix} failed while answering: ${msg}`);
  if (res.headersSent) { res.destroy(); return; }
  send(res, 502, 'text/plain; charset=utf-8',
       `${m.label} failed while answering this request.\n\n${msg}\n\nThe dock and its other apps still answer.\n`);
}

/** Remove the prefix, then pass the request to the app. */
function delegate(dock, m, req, res) {
  const cut = req.url.indexOf('?');
  const rawPath = cut === -1 ? req.url : req.url.slice(0, cut);
  const query = cut === -1 ? '' : req.url.slice(cut);
  if (!m.handler) {
    return send(res, 503, 'text/plain; charset=utf-8',
                `${m.label} is not mounted.\n\n${m.error}\n\nLooked in ${m.appDir} for app.js.\n`);
  }
  if (rawPath === m.prefix) {
    // Without the trailing slash, the relative addresses of the app go above the mount.
    res.writeHead(308, { location: `${m.prefix}/${query}` });
    return res.end();
  }
  req.url = rawPath.slice(m.prefix.length) + query;
  try {
    const out = m.handler(req, res);
    if (out && typeof out.catch === 'function') out.catch((err) => mountFailed(res, m, err));
  } catch (err) {
    mountFailed(res, m, err);
  }
}

// --------------------------------------------------------------------------------- docks ---

class Docks {
  constructor(host) {
    this.host = host;
    this.live = new Map();      // dock name -> { server, port, plan, mounts, error }
    this.handlers = new Map();  // appDir|prefix -> handler, so that createApp runs once for each mount
  }

  async prepareMount(app) {
    const m = { prefix: app.prefix, label: app.label, appDir: app.appDir, forge: app.forge,
                app: app.name, handler: null, error: null };
    const key = `${app.appDir}|${app.prefix}`;
    try {
      if (this.handlers.has(key)) { m.handler = this.handlers.get(key); return m; }
      const entry = path.join(app.appDir, 'app.js');
      if (!fs.existsSync(entry)) throw new Error(`no app.js in ${app.appDir}`);
      const mod = require(entry);
      if (typeof mod.createApp !== 'function') throw new Error(`${entry} exports no createApp(options)`);
      const handler = await mod.createApp({ mountedAt: app.prefix });
      if (typeof handler !== 'function') throw new Error('createApp did not return a (req, res) handler');
      this.handlers.set(key, handler);
      m.handler = handler;
    } catch (err) {
      // One app that cannot be mounted does not stop the dock or the other apps.
      m.error = String(err && err.message ? err.message : err);
    }
    return m;
  }

  handlerFor(name) {
    return (req, res) => {
      const dock = this.live.get(name);
      if (!dock) return send(res, 503, 'text/plain; charset=utf-8', `dock ${name} is closed\n`);
      const url = new URL(req.url, 'http://localhost');
      const mount = matchMount(dock.mounts, url.pathname);
      if (mount) return delegate(dock, mount, req, res);
      if (url.pathname === '/' || url.pathname === '/index.html') {
        return send(res, 200, 'text/html; charset=utf-8', renderDockPage(dock.plan));
      }
      if (url.pathname === '/app.css') return sendCss(res);
      if (url.pathname === '/healthz') {
        return sendJson(res, 200, {
          ok: true, dock: name, title: dock.plan.title, port: dock.port, forges: dock.plan.forges,
          apps: dock.plan.apps.length,
          mounts: dock.mounts.map((m) => ({ prefix: m.prefix, app: m.app, forge: m.forge,
                                            ok: Boolean(m.handler), error: m.error })),
        });
      }
      return send(res, 404, 'text/plain; charset=utf-8', 'not found\n');
    };
  }

  listen(name, port) {
    return new Promise((resolve) => {
      const server = http.createServer(this.handlerFor(name));
      server.once('error', (err) => {
        resolve({ server: null, error: err.code === 'EADDRINUSE'
          ? `port ${port} is in use by a different program`
          : `port ${port} cannot be opened: ${err.message}` });
      });
      server.listen(port, this.host, () => resolve({ server, error: null }));
    });
  }

  closeOne(name) {
    const dock = this.live.get(name);
    this.live.delete(name);
    if (dock && dock.server) {
      return new Promise((resolve) => {
        dock.server.close(() => resolve());
        dock.server.closeAllConnections();
      });
    }
    return Promise.resolve();
  }

  /** Make the open docks agree with the plan: open the new ones, close the ones that went,
   *  open again the ones whose port changed, and mount the apps of each. */
  async apply(plan) {
    const wanted = new Map(plan.map((d) => [d.name, d]));
    for (const name of [...this.live.keys()]) {
      const w = wanted.get(name);
      if (!w || w.port !== this.live.get(name).port) await this.closeOne(name);
    }
    for (const d of plan) {
      const mounts = [];
      for (const a of d.apps) if (a.appDir) mounts.push(await this.prepareMount(a));
      mounts.sort((x, y) => y.prefix.length - x.prefix.length);
      const now = this.live.get(d.name);
      if (now) {
        Object.assign(now, { plan: d, mounts });
        if (!now.server) {
          const { server, error } = await this.listen(d.name, d.port);
          Object.assign(now, { server, error });
        }
      } else {
        const entry = { plan: d, mounts, port: d.port, server: null, error: null };
        this.live.set(d.name, entry);
        const { server, error } = await this.listen(d.name, d.port);
        Object.assign(entry, { server, error });
      }
    }
  }

  view() {
    return [...this.live.entries()].sort(([a], [b]) => a.localeCompare(b)).map(([name, d]) => ({
      name, title: d.plan.title, port: d.port, forges: d.plan.forges, apps: d.plan.apps,
      error: d.error,
      mounts: d.mounts.map((m) => ({ prefix: m.prefix, app: m.app, forge: m.forge,
                                     ok: Boolean(m.handler), error: m.error })),
    }));
  }

  async closeAll() {
    for (const name of [...this.live.keys()]) await this.closeOne(name);
  }
}

// --------------------------------------------------------------------------- control API ---

/** The body as text, or an error with status 413 when it is larger than 1 MB.
 *  A larger body is read to its end and discarded, so that the client gets the answer 413
 *  before the connection closes: a connection closed while the client still sends gives it
 *  no answer at all. A body larger than DRAIN_LIMIT, or a Content-Length larger than it,
 *  is not read; the answer 413 then closes the connection at once. */
function readBody(req) {
  const tooLarge = (drained) => Object.assign(new Error('the body is larger than 1 MB'),
                                              { status: 413, drained });
  return new Promise((resolve, reject) => {
    const declared = Number(req.headers['content-length']);
    if (Number.isFinite(declared) && declared > DRAIN_LIMIT) { reject(tooLarge(false)); return; }
    let size = 0;
    let over = false;
    const parts = [];
    req.on('data', (b) => {
      size += b.length;
      if (size > DRAIN_LIMIT) { req.pause(); reject(tooLarge(false)); return; }
      if (size > BODY_LIMIT) { over = true; parts.length = 0; return; }
      parts.push(b);
    });
    req.on('end', () => (over ? reject(tooLarge(true)) : resolve(Buffer.concat(parts).toString('utf8'))));
    req.on('error', reject);
  });
}

/** Answer 413, and close the connection after the answer. */
function sendTooLarge(res, err) {
  const body = `${JSON.stringify({ ok: false, problems: [err.message] }, null, 2)}\n`;
  res.writeHead(413, { 'content-type': 'application/json; charset=utf-8',
                       'content-length': Buffer.byteLength(body), 'cache-control': 'no-store',
                       connection: 'close' });
  res.end(body);
}

/** The registration API loads code, and a different computer can reach AppDock when --host
 *  binds it to a different address. So the API takes a connection only from this computer. */
function fromThisComputer(req) {
  return LOCAL.has(String(req.socket && req.socket.remoteAddress));
}

/** A web page in a browser can send a request to this port. A registration loads code, so it
 *  is taken only as JSON, which a page cannot send to a different origin without the consent of
 *  this server, and only with no Origin, or with the Origin of this server. */
function refuseForeign(req, port) {
  const type = String(req.headers['content-type'] || '').split(';')[0].trim().toLowerCase();
  if (req.method === 'POST' && type !== 'application/json') return 'the body must be application/json';
  const origin = req.headers.origin;
  if (origin && origin !== `http://127.0.0.1:${port}` && origin !== `http://localhost:${port}`) {
    return `requests from ${origin} are not taken`;
  }
  return null;
}

/**
 * The control surface of AppDock.
 *
 * options:
 *   mountedAt   the path that a hub serves this handler under; only for the log
 *   configPath  a different app.config.json, for the unit tests
 *   registry    a different registry file, for the unit tests
 *   port        the control port, when it is not the port of the config
 *   host        the host of the docks, 127.0.0.1 if not given
 */
async function createApp(options = {}) {
  const { app, problems } = readAppConfig(options.configPath || APP_CONFIG);
  if (problems) throw new Error(`app.config.json breaks its schema: ${problems.join('; ')}`);
  const python = findPython(app.pythonCandidates);
  if (!python) throw new Error(`no Python 3 answers as any of: ${app.pythonCandidates.join(', ')}`);

  const port = Number(options.port || app.port);
  const host = String(options.host || '127.0.0.1');
  const registryFile = options.registry || path.resolve(HERE, app.registry);
  const docks = new Docks(host);

  let registry = readRegistry(registryFile);
  const first = kernelSync(python.cmd, { action: 'plan', registry, controlPort: port });
  if (!first.ok) throw new Error(`the registry ${registryFile} is not valid: ${(first.problems || []).join('; ')}`);
  await docks.apply(first.docks);

  // One registration at a time, so that two Forges never write the registry over each other.
  let queue = Promise.resolve();
  const serial = (fn) => { const p = queue.then(fn, fn); queue = p.catch(() => {}); return p; };

  const state = () => ({ title: app.title, host, docks: docks.view(),
                         forgeCount: Object.keys(registry.forges).length });

  async function change(req) {
    const ans = await kernel(python.cmd, { ...req, registry, controlPort: port });
    if (!ans.ok) return ans;
    writeRegistry(registryFile, ans.registry);
    registry = ans.registry;
    await docks.apply(ans.docks);
    return ans;
  }

  function summary(forge) {
    const view = docks.view().filter((d) => d.forges.includes(forge));
    return view.map((d) => ({ dock: d.name, port: d.port, error: d.error,
                              mounts: d.mounts.filter((m) => m.forge === forge) }));
  }

  const handler = async (req, res) => {
    const url = new URL(req.url, 'http://localhost');
    const p = url.pathname;
    try {
      if (p === '/' || p === '/index.html') {
        const mode = url.searchParams.get('mode') === 'apps' ? 'apps' : 'docks';
        return send(res, 200, 'text/html; charset=utf-8', renderOverview(state(), mode));
      }
      if (p === '/app.css') return sendCss(res);
      if (p === '/healthz') {
        return sendJson(res, 200, { ok: true, title: app.title, port, registry: registryFile,
                                    python: python, assembledAt: app.assembledAt,
                                    forges: Object.keys(registry.forges).sort(), docks: docks.view() });
      }
      if (p === '/api/forges' || p.startsWith('/api/forges/')) {
        if (!fromThisComputer(req)) {
          return sendJson(res, 403, { ok: false, problems: ['the registration API takes requests only from this computer'] });
        }
      }
      if (p === '/api/forges') {
        if (req.method !== 'GET') return sendJson(res, 405, { ok: false, problems: ['use GET'] });
        const refused = refuseForeign(req, port);
        if (refused) return sendJson(res, 403, { ok: false, problems: [refused] });
        return sendJson(res, 200, { ok: true, forges: registry.forges, docks: docks.view() });
      }
      const m = FORGE_PATH.exec(p);
      if (m) {
        const forge = m[1];
        const refused = refuseForeign(req, port);
        if (refused) return sendJson(res, 403, { ok: false, problems: [refused] });
        if (req.method === 'POST') {
          let payload;
          try { payload = JSON.parse(await readBody(req)); }
          catch (err) {
            if (err.status === 413) return sendTooLarge(res, err);
            return sendJson(res, 400, { ok: false, problems: [`the body is not JSON: ${err.message}`] });
          }
          const ans = await serial(() => change({ action: 'register', forge, payload }));
          if (!ans.ok) return sendJson(res, ans.status || 400, { ok: false, forge, ...ans });
          return sendJson(res, 200, { ok: true, forge, docks: summary(forge) });
        }
        if (req.method === 'DELETE') {
          const ans = await serial(() => change({ action: 'remove', forge }));
          if (!ans.ok) return sendJson(res, ans.status || 400, { ok: false, forge, ...ans });
          return sendJson(res, 200, { ok: true, forge, removed: true });
        }
        if (req.method === 'GET') {
          if (!registry.forges[forge]) return sendJson(res, 404, { ok: false, problems: [`Forge ${forge} is not registered`] });
          return sendJson(res, 200, { ok: true, forge, registration: registry.forges[forge], docks: summary(forge) });
        }
        return sendJson(res, 405, { ok: false, problems: ['use POST, DELETE or GET'] });
      }
      if (p.startsWith('/api/forges/')) {
        return sendJson(res, 400, { ok: false, problems: ['the Forge name is not a name: letters, digits, _ . - only'] });
      }
      return send(res, 404, 'text/plain; charset=utf-8', 'not found\n');
    } catch (err) {
      console.error(err && err.stack ? err.stack : String(err));
      if (!res.headersSent) sendJson(res, 500, { ok: false, problems: [String(err && err.message ? err.message : err)] });
    }
  };
  handler.close = () => docks.closeAll();
  handler.info = () => ({ title: app.title, port, host, python, registryFile,
                          assembledAt: app.assembledAt, docks: docks.view() });
  if (options.mountedAt) console.log(`AppDock control mounted at ${options.mountedAt}`);
  return handler;
}

module.exports = { createApp, readAppConfig };
