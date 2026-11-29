'use strict';
// Starts the app on the host and port of app.config.json. Requiring this file starts nothing.
const http = require('http');
const { createApp, readConfig } = require('./app');

function start() {
  const config = readConfig(__dirname);
  const server = http.createServer(createApp({ appDir: __dirname, config }));
  server.listen(config.port, config.host, () => {
    console.log(`${config.title} listening on http://${config.host}:${config.port}`);
  });
  return server;
}

if (require.main === module) start();

module.exports = { start };
