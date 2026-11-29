'use strict';
// The mountable handler: createApp(options) returns the (req, res) function the server listens with.
// It serves the page and relays requests to the python kernel; it decides nothing about units.
const fs = require('fs');
const path = require('path');
const { spawn, spawnSync } = require('child_process');

const APP_DIR = __dirname;
const PUBLIC_DIR = path.join(APP_DIR, 'public');
const KERNEL = path.join(APP_DIR, 'scripts', 'convert.py');
const STATIC = {
  '/': ['index.html', 'text/html; charset=utf-8'],
  '/index.html': ['index.html', 'text/html; charset=utf-8'],
  '/app.css': ['app.css', 'text/css; charset=utf-8'],
  '/page.js': ['page.js', 'text/javascript; charset=utf-8'],
};

function readConfig(appDir) {
  const file = path.join(appDir, 'app.config.json');
  return JSON.parse(fs.readFileSync(file, 'utf8'));
}

function findPython(configured) {
  const candidates = configured ? [configured] : ['python3', 'python'];
  for (const cmd of candidates) {
    const r = spawnSync(cmd, ['--version'], { encoding: 'utf8', timeout: 5000 });
    if (r.status === 0) return { command: cmd, version: (r.stdout || r.stderr).trim() };
  }
  return null;
}

function runKernel(python, request, timeoutMs) {
  return new Promise((resolve) => {
    const child = spawn(python, [KERNEL], { stdio: ['pipe', 'pipe', 'pipe'] });
    let out = '';
    let err = '';
    const timer = setTimeout(() => child.kill(), timeoutMs);
    child.stdout.on('data', (d) => { out += d; });
    child.stderr.on('data', (d) => { err += d; });
    child.on('error', (e) => { clearTimeout(timer); resolve({ ok: false, error: 'kernel_failed', message: 'The converter could not start.', detail: String(e.message) }); });
    child.on('close', (code) => {
      clearTimeout(timer);
      try {
        resolve(JSON.parse(out));
      } catch (_) {
        resolve({ ok: false, error: 'kernel_failed', message: 'The converter gave no answer.', detail: (err || `exit ${code}`).slice(0, 500) });
      }
    });
    child.stdin.end(JSON.stringify(request));
  });
}

function send(res, status, type, body) {
  res.writeHead(status, {
    'Content-Type': type,
    'Cache-Control': 'no-store',
    'X-Content-Type-Options': 'nosniff',
  });
  res.end(body);
}

function sendJson(res, status, obj) {
  send(res, status, 'application/json; charset=utf-8', JSON.stringify(obj));
}

function createApp(options = {}) {
  const appDir = options.appDir || APP_DIR;
  const config = options.config || readConfig(appDir);
  const python = findPython(config.python || null);
  const maxBody = Number(config.maxRequestBytes) || 2048;
  const timeoutMs = Number(config.kernelTimeoutMs) || 5000;
  const startedAt = new Date().toISOString();

  return function handler(req, res) {
    const url = new URL(req.url, 'http://localhost');
    const route = url.pathname;

    if (req.method === 'GET' && route === '/healthz') {
      return sendJson(res, 200, {
        ok: python !== null,
        title: config.title,
        host: config.host,
        port: config.port,
        python: python ? python.command : null,
        pythonVersion: python ? python.version : null,
        assembledAt: startedAt,
      });
    }

    if (req.method === 'GET' && STATIC[route]) {
      const [file, type] = STATIC[route];
      return send(res, 200, type, fs.readFileSync(path.join(PUBLIC_DIR, file)));
    }

    if (route === '/api/units' || route === '/api/convert') {
      if (!python) return sendJson(res, 503, { ok: false, error: 'no_python', message: 'No Python was found to run the converter.' });
      if (route === '/api/units') {
        if (req.method !== 'GET') return sendJson(res, 405, { ok: false, error: 'method', message: 'Use GET.' });
        return runKernel(python.command, { op: 'units' }, timeoutMs).then((a) => sendJson(res, 200, a));
      }
      if (req.method !== 'POST') return sendJson(res, 405, { ok: false, error: 'method', message: 'Use POST.' });
      let body = '';
      let tooLarge = false;
      req.on('data', (chunk) => {
        if (tooLarge) return;
        body += chunk;
        if (body.length > maxBody) { tooLarge = true; body = ''; }
      });
      req.on('end', () => {
        if (tooLarge) return sendJson(res, 413, { ok: false, error: 'too_large', message: 'The request is too large.' });
        let request;
        try { request = JSON.parse(body); } catch (_) {
          return sendJson(res, 400, { ok: false, error: 'bad_request', message: 'The request is not understood.' });
        }
        if (!request || typeof request !== 'object' || Array.isArray(request)) {
          return sendJson(res, 400, { ok: false, error: 'bad_request', message: 'The request is not understood.' });
        }
        // The kernel decides; the server only names the operation.
        const forward = { op: 'convert', quantity: request.quantity, value: request.value, from: request.from, to: request.to };
        runKernel(python.command, forward, timeoutMs).then((a) => sendJson(res, 200, a));
      });
      return undefined;
    }

    return sendJson(res, 404, { ok: false, error: 'not_found', message: 'Not found.' });
  };
}

module.exports = { createApp, readConfig };
