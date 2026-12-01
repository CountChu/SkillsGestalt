'use strict';
// A small mountable app for the unit tests of AppDock.
exports.createApp = async ({ mountedAt } = {}) => (req, res) => {
  const body = JSON.stringify({ app: 'hello-c', mountedAt, path: req.url });
  res.writeHead(200, { 'content-type': 'application/json' });
  res.end(body);
};
