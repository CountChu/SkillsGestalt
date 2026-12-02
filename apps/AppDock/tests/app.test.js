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
