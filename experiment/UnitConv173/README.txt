UnitConv173 - a unit converter
==============================

Converts one value between two units of length, of weight or of temperature.
A temperature below absolute zero gets a message that says so, not a number.

Needs: Node (any recent version) and Python 3, both with their standard library only.
Nothing to install.

Start:   node server.js        (or double-click start.cmd on Windows)
Open:    http://127.0.0.1:8173/   (host and port are in app.config.json)
Health:  http://127.0.0.1:8173/healthz

Files:
  server.js         starts the server on the host and port of app.config.json
  app.js            createApp(options): the request handler, which a hub can mount
  app.config.json   the only file the app reads: title, host, port, python, limits
  scripts/convert.py  the python kernel: every unit, factor and rule
  public/           the page: index.html, app.css, page.js
  tests/            unit tests: python -m unittest discover -s tests; node --test tests/*.test.js

Config keys:
  python            null to find python3 or python on PATH, or the path of a Python
  maxRequestBytes   the largest request body the server accepts
  kernelTimeoutMs   how long one conversion may take
