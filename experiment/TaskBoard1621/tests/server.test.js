'use strict';
// Unit tests of the server and the mountable handler. node:test only; the port comes from app.config.json.
const test = require('node:test');
const assert = require('node:assert');
const http = require('http');
const path = require('path');
const fs = require('fs');
const { createApp, readConfig } = require('../app');

const APP_DIR = path.join(__dirname, '..');

function call(handler, method, url) {
  return new Promise((resolve) => {
    const server = http.createServer(handler);
    server.listen(0, '127.0.0.1', () => {
      const { port } = server.address();
      const req = http.request({ host: '127.0.0.1', port, path: url, method }, (res) => {
        let body = '';
        res.setEncoding('utf8');
        res.on('data', (d) => { body += d; });
        res.on('end', () => { server.close(); resolve({ status: res.statusCode, headers: res.headers, body }); });
      });
      req.end();
    });
  });
}

test('requiring server.js starts nothing', () => {
  const mod = require('../server');
  assert.strictEqual(typeof mod.start, 'function');
});

test('the app config gives a port and a summary file', () => {
  const config = readConfig(APP_DIR);
  assert.ok(Number.isInteger(config.port));
  assert.ok(typeof config.summaryFile === 'string' && config.summaryFile.length > 0);
});

test('healthz says what the app resolved', async () => {
  const r = await call(createApp({ appDir: APP_DIR }), 'GET', '/healthz');
  assert.strictEqual(r.status, 200);
  const h = JSON.parse(r.body);
  assert.strictEqual(h.port, readConfig(APP_DIR).port);
  assert.ok('python' in h && 'summaryFound' in h);
});

test('the page uses addresses relative to itself', () => {
  const html = fs.readFileSync(path.join(APP_DIR, 'public', 'index.html'), 'utf8');
  const js = fs.readFileSync(path.join(APP_DIR, 'public', 'page.js'), 'utf8');
  assert.ok(!/(href|src)="\//.test(html));
  assert.ok(js.includes("'./api/tasks'"));
});

test('api/tasks relays the kernel rows for a summary file set by config', async () => {
  const tmp = fs.mkdtempSync(path.join(require('os').tmpdir(), 'taskboard-'));
  const file = path.join(tmp, 'summary.md');
  fs.writeFileSync(file, '## 3. 所有 Task\n\n| Task | Raised | Title | Status | Depends on |\n| --- | --- | --- | --- | --- |\n| [[Task 7]] | 2026-10-09 | 一個 task | ✅ | — |\n');
  const config = Object.assign({}, readConfig(APP_DIR), { summaryFile: file });
  const r = await call(createApp({ appDir: APP_DIR, config }), 'GET', '/api/tasks');
  const a = JSON.parse(r.body);
  assert.strictEqual(a.ok, true);
  assert.deepStrictEqual(a.tasks, [{ number: '7', title: '一個 task', status: '✅', statusLabel: '完成' }]);
  assert.deepStrictEqual(a.counts, [{ status: '✅', statusLabel: '完成', count: 1 }]);
  fs.rmSync(tmp, { recursive: true, force: true });
});

test('api/tasks refuses a POST and an unknown route is 404', async () => {
  const handler = createApp({ appDir: APP_DIR });
  assert.strictEqual((await call(handler, 'POST', '/api/tasks')).status, 405);
  assert.strictEqual((await call(handler, 'GET', '/nope')).status, 404);
});

test('the filter keeps only the rows of the selected status, and the empty selection keeps all', () => {
  const page = require('../public/page.js');
  const rows = [
    { number: '3', title: 'a', status: '✅', statusLabel: '完成' },
    { number: '2', title: 'b', status: '⬜', statusLabel: '尚未開始' },
    { number: '1', title: 'c', status: '✅', statusLabel: '完成' },
  ];
  assert.deepStrictEqual(page.filterRows(rows, '✅').map((r) => r.number), ['3', '1']);
  assert.strictEqual(page.filterRows(rows, '').length, 3);
  assert.deepStrictEqual(page.statusOptions(rows), [{ status: '✅', label: '完成' }, { status: '⬜', label: '尚未開始' }]);
  assert.strictEqual(page.countText(2, 3), '顯示 2 個，共 3 個 task。');
  assert.strictEqual(page.countText(3, 3), '共 3 個 task。');
});

test('the page has the status filter above the table', () => {
  const html = fs.readFileSync(path.join(APP_DIR, 'public', 'index.html'), 'utf8');
  assert.ok(html.indexOf('id="statusFilter"') > 0);
  assert.ok(html.indexOf('id="statusFilter"') < html.indexOf('id="tasks"'));
});

test('the number of tasks of each status is shown above the table, escaped', () => {
  const page = require('../public/page.js');
  assert.strictEqual(page.countsHtml([{ status: '✅', statusLabel: '完成', count: 2 }]), '<li>✅ 完成：2</li>');
  assert.strictEqual(page.countsHtml([{ status: '<b>', statusLabel: 'x', count: 1 }]), '<li>&lt;b&gt; x：1</li>');
  const html = fs.readFileSync(path.join(APP_DIR, 'public', 'index.html'), 'utf8');
  assert.ok(html.indexOf('id="statusCounts"') > 0 && html.indexOf('id="statusCounts"') < html.indexOf('id="tasks"'));
});
