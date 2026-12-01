AppDock
=======

One program that runs many docks. A dock is a port with a page of buttons, one for each app
of the dock. A mounted app answers under the path of its href, through the createApp() of
its own app.js, so its own server does not have to run.

AppDock knows no Forge before the Forge registers. Each Forge sends its docks and its apps
to the control port. The registrations are kept in registry.local.json, which is not in git,
and each dock opens again when AppDock starts again.

Start
-----

    node server.js            (or start.cmd on Windows)

The control port is the port of app.config.json, 8780. Open http://127.0.0.1:8780/ for the
overview of the docks. Each dock has its own port, http://127.0.0.1:<port>/.
Node and Python 3 must be on PATH. Nothing has to be installed.

Register a Forge
----------------

    POST   /api/forges/<forge>   body: {"docks": {...}, "apps": {...}}, as application/json
    GET    /api/forges/<forge>
    DELETE /api/forges/<forge>
    GET    /api/forges

    {"docks": {"home": {"title": "Home", "port": 8791}},
     "apps":  {"ctl":  {"dock": "home", "label": "Ctl", "href": "/ctl/",
                        "appDir": "/absolute/path/to/Ctl", "note": "optional"},
               "wiki": {"dock": "home", "label": "Wiki", "href": "https://example.org/"}}}

An app with appDir is mounted under the path of its href; an app with no appDir is a link.
A registration replaces the earlier registration of the same Forge.
AppDock refuses a registration, with 409 and the names of the Forges, docks and apps, when:
  - one app, the same appDir, is in two docks;
  - two apps of one dock are mounted at the same path;
  - one dock has two ports, or two docks have one port.

Unit tests
----------

Run them in this directory:

    python -m unittest discover -s tests -t tests
    node --test tests/app.test.js

A deploy does not send tests/.
