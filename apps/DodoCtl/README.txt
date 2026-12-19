DodoCtl
=======

One page that shows the tasks of the dodo files of a workspace as a tree. It runs a task,
or one action of a task, through doit, and shows the output while it runs. A task whose
prerequisites have not passed today is blocked; "Run anyway" runs it all the same.

Everything is set in app.config.json, the only file the app reads:

    title       the name that the page shows
    port        the port of the server
    python      the Python that runs doit, relative to this directory or absolute,
                for example "../../.venv/bin/python"; null finds python3, then python,
                on PATH
    doDoFiles   the dodo files, each with path, tasks and an optional requires
    peerApps    optional: the directories of other DodoCtl apps whose run records count

Start
-----

    node server.js            (or start.cmd on Windows)

Then open http://127.0.0.1:<port>/ - the port of app.config.json.
Node 22 and Python 3 must be there. Nothing has to be installed for the app itself:
no npm install. The Python that runs the tasks must have the doit package, as the dodo
files need it anyway. GET /healthz tells which Python the app found.

Unit tests
----------

Run them in this directory:

    node --test tests/app.test.js tests/server.test.js

The tests that run a task need a Python with doit on PATH; without one they are skipped
and say why. The tests read the port from app.config.json and never change it.

A deploy does not send tests/.
