'use strict';
// Unit tests of the control surface and the docks. Node standard library only:
//   node --test tests/app.test.js

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const http = require('http');
const net = require('net');
const os = require('os');
const path = require('path');
const { createApp } = require('../app');

const FIX = path.join(__dirname, 'fixtures');

function freePort() {
  return new Promise((resolve) => {
    const s = net.createServer().listen(0, '127.0.0.1', () => {
      const { port } = s.address();
      s.close(() => resolve(port));
    });
  });
}

function request(port, method, p, { body, headers = {} } = {}) {
  return new Promise((resolve, reject) => {
    const data = body === undefined ? null : (typeof body === 'string' ? body : JSON.stringify(body));
    const h = { ...headers };
    if (data !== null && !h['content-type']) h['content-type'] = 'application/json';
    const req = http.request({ host: '127.0.0.1', port, method, path: p, headers: h }, (res) => {
      let text = '';
      res.on('data', (b) => { text += b; });
      res.on('end', () => {
        let json = null;
        try { json = JSON.parse(text); } catch { /* a page, not JSON */ }
        resolve({ status: res.statusCode, headers: res.headers, text, json });
      });
    });
    req.on('error', reject);
    if (data !== null) req.write(data);
    req.end();
  });
}

/** One AppDock with its control port served, on a registry file in a new directory. */
async function startDock(registry) {
  const port = await freePort();
  const handler = await createApp({ port, registry });
  const server = http.createServer(handler);
  await new Promise((r) => server.listen(port, '127.0.0.1', r));
  return {
    port,
    handler,
    stop: async () => { await handler.close(); server.closeAllConnections(); await new Promise((r) => server.close(r)); },
  };
}

async function setup() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'appdock-'));
  const ports = { home: await freePort(), lab: await freePort() };
  const forgeA = {
    docks: { home: { title: 'Home', port: ports.home } },
    apps: {
      a: { dock: 'home', label: 'Hello A', href: '/hello-a/', appDir: path.join(FIX, 'hello-a'), note: 'first' },
      site: { dock: 'home', label: 'Site', href: 'https://example.org/' },
    },
  };
  const forgeB = {
    docks: { home: { title: 'Home', port: ports.home }, lab: { title: 'Lab', port: ports.lab } },
    apps: {
      b: { dock: 'home', label: 'Hello B', href: '/hello-b/', appDir: path.join(FIX, 'hello-b') },
      c: { dock: 'lab', label: 'Hello C', href: '/hello-c/?x=1', appDir: path.join(FIX, 'hello-c') },
    },
  };
  return { registry: path.join(dir, 'registry.local.json'), ports, forgeA, forgeB };
}

test('two Forges register two docks, and each mount answers', async () => {
  const s = await setup();
  const dock = await startDock(s.registry);
  try {
    assert.equal((await request(dock.port, 'POST', '/api/forges/ForgeA', { body: s.forgeA })).status, 200);
    const b = await request(dock.port, 'POST', '/api/forges/ForgeB', { body: s.forgeB });
    assert.equal(b.status, 200, b.text);

    const a = await request(s.ports.home, 'GET', '/hello-a/x?y=1');
    assert.equal(a.status, 200);
    assert.deepEqual(a.json, { app: 'hello-a', mountedAt: '/hello-a', path: '/x?y=1' });
    assert.equal((await request(s.ports.home, 'GET', '/hello-b/')).json.app, 'hello-b');
    assert.equal((await request(s.ports.lab, 'GET', '/hello-c/')).json.app, 'hello-c');

    const redirect = await request(s.ports.home, 'GET', '/hello-a?q=2');
    assert.equal(redirect.status, 308);
    assert.equal(redirect.headers.location, '/hello-a/?q=2');

    const page = await request(s.ports.home, 'GET', '/');
    assert.equal(page.status, 200);
    for (const text of ['Hello A', 'Hello B', 'Site', 'https://example.org/', 'ForgeA', 'ForgeB', './app.css']) {
      assert.ok(page.text.includes(text), text);
    }
    assert.ok(!page.text.includes('Hello C'), 'the app of the lab dock is not on the home page');

    const health = await request(s.ports.home, 'GET', '/healthz');
    assert.deepEqual(health.json.forges, ['ForgeA', 'ForgeB']);
    assert.ok(health.json.mounts.every((m) => m.ok));

    const overview = await request(dock.port, 'GET', '/');
    assert.ok(overview.text.includes(`:${s.ports.lab}/`));
    assert.ok(overview.text.includes('2 dock(s) from 2 Forge(s)'));
    assert.equal((await request(dock.port, 'GET', '/app.css')).status, 200);
  } finally {
    await dock.stop();
  }
});

test('a conflict answers 409, names it, and changes nothing', async () => {
  const s = await setup();
  const dock = await startDock(s.registry);
  try {
    await request(dock.port, 'POST', '/api/forges/ForgeA', { body: s.forgeA });
    const before = fs.readFileSync(s.registry, 'utf8');

    const twoDocks = structuredClone(s.forgeB);
    twoDocks.apps.c.appDir = path.join(FIX, 'hello-a');
    let r = await request(dock.port, 'POST', '/api/forges/ForgeB', { body: twoDocks });
    assert.equal(r.status, 409);
    assert.equal(r.json.conflicts[0].kind, 'app in two docks');

    const samePath = structuredClone(s.forgeB);
    samePath.apps.b.href = '/hello-a/';
    r = await request(dock.port, 'POST', '/api/forges/ForgeB', { body: samePath });
    assert.equal(r.status, 409);
    assert.equal(r.json.conflicts[0].kind, 'same mount path');

    const twoPorts = structuredClone(s.forgeB);
    twoPorts.docks.home.port = s.ports.lab;
    twoPorts.docks.lab.port = await freePort();
    r = await request(dock.port, 'POST', '/api/forges/ForgeB', { body: twoPorts });
    assert.equal(r.status, 409);
    assert.equal(r.json.conflicts[0].kind, 'dock port');
    assert.match(r.json.conflicts[0].message, /Forge ForgeA/);

    assert.equal(fs.readFileSync(s.registry, 'utf8'), before);
    assert.equal((await request(s.ports.lab, 'GET', '/').catch((e) => ({ status: e.code }))).status, 'ECONNREFUSED');
  } finally {
    await dock.stop();
  }
});

test('a restart opens each dock of the registry again', async () => {
  const s = await setup();
  let dock = await startDock(s.registry);
  await request(dock.port, 'POST', '/api/forges/ForgeA', { body: s.forgeA });
  await request(dock.port, 'POST', '/api/forges/ForgeB', { body: s.forgeB });
  await dock.stop();
  assert.equal((await request(s.ports.home, 'GET', '/').catch((e) => ({ status: e.code }))).status, 'ECONNREFUSED');

  dock = await startDock(s.registry);
  try {
    assert.equal((await request(s.ports.home, 'GET', '/hello-a/')).status, 200);
    assert.equal((await request(s.ports.lab, 'GET', '/hello-c/')).status, 200);
  } finally {
    await dock.stop();
  }
});

test('DELETE closes a dock that has no app left', async () => {
  const s = await setup();
  const dock = await startDock(s.registry);
  try {
    await request(dock.port, 'POST', '/api/forges/ForgeA', { body: s.forgeA });
    await request(dock.port, 'POST', '/api/forges/ForgeB', { body: s.forgeB });
    assert.equal((await request(dock.port, 'DELETE', '/api/forges/ForgeB')).status, 200);
    assert.equal((await request(s.ports.lab, 'GET', '/').catch((e) => ({ status: e.code }))).status, 'ECONNREFUSED');
    assert.equal((await request(s.ports.home, 'GET', '/hello-b/')).status, 404);
    assert.equal((await request(s.ports.home, 'GET', '/hello-a/')).status, 200);
    assert.equal((await request(dock.port, 'DELETE', '/api/forges/ForgeB')).status, 404);
  } finally {
    await dock.stop();
  }
});

test('a dock whose port is taken is registered and marked as not open', async () => {
  const s = await setup();
  const busy = http.createServer((q, r) => r.end('busy'));
  await new Promise((r) => busy.listen(s.ports.lab, '127.0.0.1', r));
  const dock = await startDock(s.registry);
  try {
    await request(dock.port, 'POST', '/api/forges/ForgeA', { body: s.forgeA });
    const r = await request(dock.port, 'POST', '/api/forges/ForgeB', { body: s.forgeB });
    assert.equal(r.status, 200);
    const lab = r.json.docks.find((d) => d.dock === 'lab');
    assert.match(lab.error, /in use/);
    assert.equal((await request(s.ports.home, 'GET', '/hello-b/')).status, 200);
    assert.ok((await request(dock.port, 'GET', '/')).text.includes('in use'));
  } finally {
    await dock.stop();
    busy.close();
  }
});

test('a registration is taken only as JSON from this machine', async () => {
  const s = await setup();
  const dock = await startDock(s.registry);
  try {
    let r = await request(dock.port, 'POST', '/api/forges/ForgeA',
                          { body: JSON.stringify(s.forgeA), headers: { 'content-type': 'text/plain' } });
    assert.equal(r.status, 403);
    r = await request(dock.port, 'POST', '/api/forges/ForgeA',
                      { body: s.forgeA, headers: { origin: 'https://evil.example' } });
    assert.equal(r.status, 403);
    r = await request(dock.port, 'POST', '/api/forges/ForgeA', { body: '{not json' });
    assert.equal(r.status, 400);
    r = await request(dock.port, 'POST', '/api/forges/..%2Fx', { body: s.forgeA });
    assert.equal(r.status, 400);
    assert.ok(!fs.existsSync(s.registry));
  } finally {
    await dock.stop();
  }
});

test('an app with no app.js is not mounted, and the dock still answers', async () => {
  const s = await setup();
  const dock = await startDock(s.registry);
  try {
    const broken = structuredClone(s.forgeA);
    broken.apps.a.appDir = path.join(FIX, 'no-such-app');
    const r = await request(dock.port, 'POST', '/api/forges/ForgeA', { body: broken });
    assert.equal(r.status, 200);
    assert.match(r.json.docks[0].mounts[0].error, /no app\.js/);
    assert.equal((await request(s.ports.home, 'GET', '/hello-a/')).status, 503);
    assert.equal((await request(s.ports.home, 'GET', '/')).status, 200);
  } finally {
    await dock.stop();
  }
});

test('a body over 1 MB gets the answer 413, and nothing is registered', async () => {
  const s = await setup();
  const dock = await startDock(s.registry);
  try {
    const big = JSON.stringify({ ...s.forgeA, pad: 'x'.repeat(1024 * 1024) });
    const r = await request(dock.port, 'POST', '/api/forges/ForgeA', { body: big });
    assert.equal(r.status, 413);
    assert.deepEqual(r.json.problems, ['the body is larger than 1 MB']);
    assert.ok(!fs.existsSync(s.registry));
    const ok = await request(dock.port, 'POST', '/api/forges/ForgeA', { body: s.forgeA });
    assert.equal(ok.status, 200, 'a body under 1 MB is still taken');
  } finally {
    await dock.stop();
  }
});

test('the registration API takes requests only from this computer', async () => {
  const s = await setup();
  const handler = await createApp({ port: await freePort(), registry: s.registry });
  const call = (method, url, address, headers = {}) => new Promise((resolve) => {
    const res = {
      headersSent: false,
      writeHead(code) { this.code = code; },
      end(body) { resolve({ status: this.code, json: JSON.parse(body) }); },
    };
    handler({ method, url, headers, socket: { remoteAddress: address },
              on() {} }, res);
  });
  try {
    for (const [method, url] of [['GET', '/api/forges'], ['GET', '/api/forges/ForgeA'],
                                 ['DELETE', '/api/forges/ForgeA'],
                                 ['POST', '/api/forges/ForgeA']]) {
      const r = await call(method, url, '192.0.2.7', { 'content-type': 'application/json' });
      assert.equal(r.status, 403, `${method} ${url}`);
      assert.match(r.json.problems[0], /only from this computer/);
    }
    assert.equal((await call('GET', '/api/forges', '::ffff:127.0.0.1')).status, 200);
    assert.equal((await call('GET', '/api/forges', '::1')).status, 200);
    assert.equal((await call('GET', '/healthz', '192.0.2.7')).status, 200, 'the overview routes stay open');
  } finally {
    await handler.close();
  }
});

test('GET /api/forges checks the Origin', async () => {
  const s = await setup();
  const dock = await startDock(s.registry);
  try {
    const r = await request(dock.port, 'GET', '/api/forges', { headers: { origin: 'https://evil.example' } });
    assert.equal(r.status, 403);
    assert.equal((await request(dock.port, 'GET', '/api/forges')).status, 200);
  } finally {
    await dock.stop();
  }
});

test('the overview page has two modes, and the mode apps shows each app of each dock', async () => {
  const s = await setup();
  const dock = await startDock(s.registry);
  try {
    const none = await request(dock.port, 'GET', '/?mode=apps');
    assert.ok(none.text.includes('No Forge is registered'));

    await request(dock.port, 'POST', '/api/forges/ForgeA', { body: s.forgeA });
    await request(dock.port, 'POST', '/api/forges/ForgeB', { body: s.forgeB });

    const docks = await request(dock.port, 'GET', '/');
    assert.ok(docks.text.includes('<table>'), 'the mode docks is the default');
    assert.ok(docks.text.includes('<strong>Docks</strong>'));
    assert.ok(docks.text.includes('href="./?mode=apps"'));
    assert.ok(!docks.text.includes('Hello C'), 'the mode docks shows no app');
    const other = await request(dock.port, 'GET', '/?mode=other');
    assert.ok(other.text.includes('<table>'), 'an unknown mode is the mode docks');
    const old = await request(dock.port, 'GET', '/?view=apps');
    assert.ok(old.text.includes('<table>') && old.text.includes('<strong>Docks</strong>'),
      'the old parameter view is not read: /?view=apps is the mode docks');

    const apps = await request(dock.port, 'GET', '/?mode=apps');
    assert.equal(apps.status, 200);
    assert.ok(!apps.text.includes('<table>'));
    assert.ok(apps.text.includes('<strong>All apps</strong>'));
    assert.ok(apps.text.includes('href="./"'));
    assert.ok(apps.text.includes('<h2>Home</h2>') && apps.text.includes('<h2>Lab</h2>'));
    assert.ok(apps.text.includes(`href="http://127.0.0.1:${s.ports.home}/hello-a/"`), 'a mount links to the port of its dock');
    assert.ok(apps.text.includes(`href="http://127.0.0.1:${s.ports.lab}/hello-c/?x=1"`));
    assert.ok(apps.text.includes('href="https://example.org/"'), 'a link keeps its href');
    for (const text of ['Hello A', 'Hello B', 'Hello C', 'Site', 'first', 'ForgeA', 'ForgeB']) {
      assert.ok(apps.text.includes(text), text);
    }
  } finally {
    await dock.stop();
  }
});

test('an app button opens its app in a tab named for the app, the same on the dock page and in the mode apps', async () => {
  const s = await setup();
  const dock = await startDock(s.registry);
  try {
    await request(dock.port, 'POST', '/api/forges/ForgeA', { body: s.forgeA });
    await request(dock.port, 'POST', '/api/forges/ForgeB', { body: s.forgeB });
    const page = (await request(s.ports.home, 'GET', '/')).text;
    const apps = (await request(dock.port, 'GET', '/?mode=apps')).text;
    const mount = `target="app ${s.ports.home}/hello-a/"`;
    assert.ok(page.includes(`href="/hello-a/" ${mount}`), 'a mount on the dock page');
    assert.ok(apps.includes(`href="http://127.0.0.1:${s.ports.home}/hello-a/" ${mount}`),
      'the same mount in the mode apps has the same target');
    const link = 'href="https://example.org/" target="app https://example.org/"';
    assert.ok(page.includes(link) && apps.includes(link), 'a link is named by its href');
    assert.ok(apps.includes(`target="app ${s.ports.lab}/hello-c/?x=1"`), 'each app has a name of its own');
    assert.ok(!page.includes('target="_blank"') && !apps.includes('target="_blank"'));
    const docks = (await request(dock.port, 'GET', '/')).text;
    assert.ok(!docks.includes('target='), 'the mode docks: the port links and the mode switch keep the tab');
    for (const a of apps.match(/<a class="plain"[^>]*>/g)) {
      assert.ok(!a.includes('target='), `a port link or the mode switch keeps the tab: ${a}`);
    }
  } finally {
    await dock.stop();
  }
});

test('in the mode apps, the buttons of a dock that is not open do not link', async () => {
  const s = await setup();
  const busy = http.createServer((q, r) => r.end('busy'));
  await new Promise((r) => busy.listen(s.ports.lab, '127.0.0.1', r));
  const dock = await startDock(s.registry);
  try {
    await request(dock.port, 'POST', '/api/forges/ForgeB', { body: s.forgeB });
    const apps = (await request(dock.port, 'GET', '/?mode=apps')).text;
    assert.ok(apps.includes('in use'));
    assert.ok(apps.includes('<a class="off" aria-disabled="true">'), 'a button that does not link has no target');
    assert.ok(!apps.includes(`href="http://127.0.0.1:${s.ports.lab}/hello-c/`), 'no link into a dock that is not open');
    assert.ok(apps.includes(`href="http://127.0.0.1:${s.ports.home}/hello-b/"`));
  } finally {
    await dock.stop();
    busy.close();
  }
});
