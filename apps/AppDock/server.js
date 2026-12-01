#!/usr/bin/env node
/**
 * Start AppDock: the control port, and a port for each dock in the registry.
 *
 *   node server.js [--port N] [--host H]
 *
 * The control port serves the overview page and the registration API. The docks of the
 * registry open again at each start, so a Forge does not have to register again after a
 * restart. Requiring this file starts nothing.
 *
 * Node standard library only.
 */

'use strict';

const http = require('http');
const { createApp } = require('./app');

function parseArgs(argv) {
  const out = {};
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (!a.startsWith('--')) continue;
    const eq = a.indexOf('=');
    if (eq > -1) { out[a.slice(2, eq)] = a.slice(eq + 1); continue; }
    const next = argv[i + 1];
    if (next === undefined || next.startsWith('--')) out[a.slice(2)] = true;
    else { out[a.slice(2)] = next; i++; }
  }
  return out;
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  let handler;
  try {
    handler = await createApp({ port: args.port ? Number(args.port) : undefined, host: args.host });
  } catch (err) {
    console.error(`AppDock cannot start - ${err.message}`);
    process.exitCode = 2;
    return;
  }
  const info = handler.info();
  const server = http.createServer(handler);

  server.on('error', (err) => {
    if (err.code === 'EADDRINUSE') {
      console.error(`port ${info.port} is already in use - another server is running there.`);
      process.exit(3);
    }
    throw err;
  });

  server.listen(info.port, info.host, () => {
    // A mounted app that throws on a later tick gives the dock no request to answer for. It is
    // recorded, and the other docks and apps go on answering. Installed after listen, so that a
    // failure at the start stays loud.
    const survive = (kind) => (err) => {
      console.error(`[${new Date().toISOString()}] ${kind} - AppDock is still answering.`);
      console.error(err && err.stack ? err.stack : String(err));
    };
    process.on('uncaughtException', survive('uncaught exception'));
    process.on('unhandledRejection', survive('unhandled rejection'));

    console.log(info.title);
    console.log(`  python      ${info.python.cmd} (${info.python.version})`);
    console.log(`  registry    ${info.registryFile}`);
    console.log(`  docks       ${info.docks.length}`);
    for (const d of info.docks) {
      const up = d.mounts.filter((m) => m.ok).length;
      console.log(d.error
        ? `    ${d.name}  NOT OPEN  ${d.error}`
        : `    ${d.name}  http://${info.host}:${d.port}/  ${d.apps.length} app(s), ${up}/${d.mounts.length} mounted`);
    }
    console.log(`  control     http://${info.host}:${info.port}/`);
    console.log(info.host === '127.0.0.1'
      ? '  bound to loopback - this machine only'
      : `  bound to ${info.host} - reachable from other machines`);
    console.log('  Ctrl+C to stop');
  });

  const stop = () => { handler.close().then(() => server.close(() => process.exit(0))); };
  process.on('SIGINT', stop);
  process.on('SIGTERM', stop);
}

if (require.main === module) {
  main().catch((err) => { console.error(err); process.exit(1); });
}

module.exports = { parseArgs };
