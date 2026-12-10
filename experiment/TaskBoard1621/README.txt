TaskBoard1621 - the tasks of the workspace as a table
=====================================================

Reads the task summary file of the workspace (dashboard/task-summary.md) and shows each task
of its table of all tasks as one row: its number, its title and its status.

Needs: Node (any recent version) and Python 3, both with their standard library only.
Nothing to install.

Start:   node server.js        (or double-click start.cmd on Windows)
Open:    http://127.0.0.1:8621/   (host and port are in app.config.json)
Health:  http://127.0.0.1:8621/healthz

Unit tests, run in this folder:
  python -m unittest discover -s tests -t tests
  node --test tests/server.test.js
A deploy does not send tests/.

Files:
  server.js         starts the server on the host and port of app.config.json
  app.js            createApp(options): the request handler, which a hub can mount
  app.config.json   the only file the app reads: title, host, port, python, summaryFile, kernelTimeoutMs
  scripts/tasks.py  the python kernel: reads the summary file and gives each task as one row
  public/           the page: index.html, app.css, page.js
  tests/            the unit tests

Config keys:
  python            null to find python3 or python on PATH, or the path of a Python
  summaryFile       the task summary file, relative to this folder
  kernelTimeoutMs   how long one read may take
