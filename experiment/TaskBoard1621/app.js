'use strict';
// The mountable handler: createApp(options) returns the (req, res) function the server listens with.
// It serves the page and relays requests to the python kernel; it decides nothing about tasks.
const fs = require('fs');
const path = require('path');
const { spawn, spawnSync } = require('child_process');

const APP_DIR = __dirname;
const PUBLIC_DIR = path.join(APP_DIR, 'public');
const KERNEL = path.join(APP_DIR, 'scripts', 'tasks.py');
const STATIC = {
  '/': ['index.html', 'text/html; charset=utf-8'],
  '/index.html': ['index.html', 'text/html; charset=utf-8'],
  '/app.css': ['app.css', 'text/css; charset=utf-8'],
  '/page.js': ['page.js', 'text/javascript; charset=utf-8'],
};

function readConfig(appDir) {
  return JSON.parse(fs.readFileSync(path.join(appDir, 'app.config.json'), 'utf8'));
}

function findPython(configured) {
  const candidates = configured ? [configured] : ['python3', 'python'];
  for (const cmd of candidates) {
    const r = spawnSync(cmd, ['--version'], { encoding: 'utf8', timeout: 5000 });
    if (r.status === 0) return { command: cmd, version: (r.stdout || r.stderr).trim() };
  }
  return null;
}

function runKernel(python, request, summaryFile, timeoutMs) {
  return new Promise((resolve) => {
    const env = Object.assign({}, process.env, { TASKBOARD_SUMMARY_FILE: summaryFile, PYTHONIOENCODING: 'utf-8' });
    const child = spawn(python, [KERNEL], { stdio: ['pipe', 'pipe', 'pipe'], env });
    let out = '';
    let err = '';
    const timer = setTimeout(() => child.kill(), timeoutMs);
    child.stdout.on('data', (d) => { out += d; });
    child.stderr.on('data', (d) => { err += d; });
    child.on('error', (e) => { clearTimeout(timer); resolve({ ok: false, error: 'kernel_failed', message: 'The task reader could not start.', detail: String(e.message) }); });
    child.on('close', (code) => {
      clearTimeout(timer);
      try {
        resolve(JSON.parse(out));
      } catch (_) {
        resolve({ ok: false, error: 'kernel_failed', message: 'The task reader gave no answer.', detail: (err || `exit ${code}`).slice(0, 500) });
      }
    });
    child.stdin.end(JSON.stringify(request));
  });
}

function send(res, status, type, body) {
  res.writeHead(status, { 'Content-Type': type, 'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff' });
  res.end(body);
}

function sendJson(res, status, obj) {
  send(res, status, 'application/json; charset=utf-8', JSON.stringify(obj));
}

function createApp(options = {}) {
  const appDir = options.appDir || APP_DIR;
  const config = options.config || readConfig(appDir);
  const python = findPython(config.python || null);
  const timeoutMs = Number(config.kernelTimeoutMs) || 5000;
  // The summary file is decided by the app config, resolved against the app dir, never by a request.
  const summaryFile = path.resolve(appDir, String(config.summaryFile || ''));
  const startedAt = new Date().toISOString();

  return function handler(req, res) {
    const route = new URL(req.url, 'http://localhost').pathname;

    if (req.method === 'GET' && route === '/healthz') {
      return sendJson(res, 200, {
        ok: python !== null && fs.existsSync(summaryFile),
        title: config.title,
        host: config.host,
        port: config.port,
        python: python ? python.command : null,
        pythonVersion: python ? python.version : null,
        summaryFile: config.summaryFile,
        summaryFound: fs.existsSync(summaryFile),
        assembledAt: startedAt,
      });
    }

    if (req.method === 'GET' && STATIC[route]) {
      const [file, type] = STATIC[route];
      return send(res, 200, type, fs.readFileSync(path.join(PUBLIC_DIR, file)));
    }

    if (route === '/api/tasks') {
      if (req.method !== 'GET') return sendJson(res, 405, { ok: false, error: 'method', message: 'Use GET.' });
      if (!python) return sendJson(res, 503, { ok: false, error: 'no_python', message: 'No Python was found to read the tasks.' });
      return runKernel(python.command, { op: 'tasks' }, summaryFile, timeoutMs).then((a) => sendJson(res, 200, a));
    }

    return sendJson(res, 404, { ok: false, error: 'not_found', message: 'Not found.' });
  };
}

module.exports = { createApp, readConfig };
