'use strict';
// Unit tests of the server and the mountable handler. node:test, standard library only.
const test = require('node:test');
const assert = require('node:assert');
const http = require('node:http');
const path = require('node:path');
const fs = require('node:fs');
const { createApp, readConfig } = require('../app');

const APP_DIR = path.join(__dirname, '..');

function call(handler, method, url, body) {
  // Answers one request through the handler with no port of the app's own config bound.
  return new Promise((resolve, reject) => {
    const server = http.createServer(handler);
    server.listen(0, '127.0.0.1', () => {
      const { port } = server.address();
      const req = http.request({ host: '127.0.0.1', port, method, path: url, headers: { 'Content-Type': 'application/json' } }, (res) => {
        let data = '';
        res.on('data', (d) => { data += d; });
        res.on('end', () => { server.close(); resolve({ status: res.statusCode, type: res.headers['content-type'], body: data }); });
      });
      req.on('error', (e) => { server.close(); reject(e); });
      if (body !== undefined) req.write(body);
      req.end();
    });
  });
}

test('requiring server.js starts nothing', () => {
  const before = process._getActiveHandles().length;
  require('../server');
  assert.strictEqual(process._getActiveHandles().length, before);
});

test('page addresses are relative to the page', () => {
  const html = fs.readFileSync(path.join(APP_DIR, 'public', 'index.html'), 'utf8');
  const js = fs.readFileSync(path.join(APP_DIR, 'public', 'page.js'), 'utf8');
  assert.doesNotMatch(html, /(src|href)="\//);
  assert.doesNotMatch(js, /fetch\('\//);
});

test('healthz says what was resolved', async () => {
  const handler = createApp({ appDir: APP_DIR, config: readConfig(APP_DIR) });
  const r = await call(handler, 'GET', '/healthz');
  assert.strictEqual(r.status, 200);
  const h = JSON.parse(r.body);
  assert.strictEqual(h.port, readConfig(APP_DIR).port);
  assert.ok(h.python);
  assert.ok(h.assembledAt);
});

test('units come from the kernel', async () => {
  const r = await call(createApp(), 'GET', '/api/units');
  const a = JSON.parse(r.body);
  assert.deepStrictEqual(a.quantities.map((q) => q.id), ['length', 'weight', 'temperature']);
});

test('a conversion is relayed to the kernel', async () => {
  const r = await call(createApp(), 'POST', '/api/convert', JSON.stringify({ quantity: 'length', value: '1', from: 'mi', to: 'km' }));
  const a = JSON.parse(r.body);
  assert.strictEqual(a.ok, true);
  assert.strictEqual(a.result, 1.609344);
});

test('below absolute zero comes back as a message, not a number', async () => {
  const r = await call(createApp(), 'POST', '/api/convert', JSON.stringify({ quantity: 'temperature', value: '-300', from: 'C', to: 'K' }));
  const a = JSON.parse(r.body);
  assert.strictEqual(a.ok, false);
  assert.strictEqual(a.error, 'below_absolute_zero');
  assert.match(a.message, /below absolute zero/);
  assert.strictEqual(a.result, undefined);
});

test('a body that is not JSON is refused', async () => {
  const r = await call(createApp(), 'POST', '/api/convert', 'not json');
  assert.strictEqual(r.status, 400);
});

test('a body that is too large is refused', async () => {
  const r = await call(createApp(), 'POST', '/api/convert', JSON.stringify({ value: 'x'.repeat(5000) }));
  assert.strictEqual(r.status, 413);
});

test('an unknown path is 404', async () => {
  const r = await call(createApp(), 'GET', '/etc/passwd');
  assert.strictEqual(r.status, 404);
});

test('swapSelections swaps the from unit and the to unit', () => {
  const { swapSelections } = require('../public/page.js');
  const from = { value: 'm' };
  const to = { value: 'ft' };
  swapSelections(from, to);
  assert.deepStrictEqual([from.value, to.value], ['ft', 'm']);
});

test('the page has a Swap button that converts again', () => {
  const html = fs.readFileSync(path.join(APP_DIR, 'public', 'index.html'), 'utf8');
  const js = fs.readFileSync(path.join(APP_DIR, 'public', 'page.js'), 'utf8');
  assert.match(html, /<button id="swap" type="button"[^>]*>Swap<\/button>/);
  assert.match(js, /\$\('swap'\)\.addEventListener\('click', \(\) => \{ swapSelections\(from, to\); convert\(\); \}\)/);
});
