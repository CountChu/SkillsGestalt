# AppDock - History

## 1 vibe - run 261201.1, 2026-12-01

```
/imp-app
apps/AppDock
vibe
One Node program that runs many docks: each Forge registers its docks and apps by HTTP, and each dock serves the createApp of its apps under their href prefix, with a page of buttons.
```

- Agreed before the code: AppDock replaces the hub that each Forge copied from a seed.
  The control port, 8780, serves an overview page and the registration API: POST, DELETE and GET of `/api/forges/<forge>`, and GET of `/api/forges`.
  A registration is the docks and the apps of one Forge, and replaces the earlier registration of that Forge.
  The python kernel merges it with the registry and refuses a conflict with 409.
  A registration that is taken goes into `registry.local.json` and changes the open docks at once.
  Each dock serves a page of buttons, and each mounted app answers under the path of its href.
- Files: `server.js`, `app.js`, `app.config.json`, `scripts/registry.py`, `public/app.css`, `start.cmd`, `README.txt`, `.gitignore`, and `tests/` with three small mountable apps in `tests/fixtures/`.
- The python kernel decides: the shape of a registration, and four conflicts.
  The conflicts are one app, by its `appDir`, in two docks; two mounted apps at one path of one dock; one dock with two ports; and two docks with one port.
  A dock port that is the control port is a shape problem.
- A dock whose port is in use is registered and shown as not open; an app with no `app.js` is not mounted, and the dock and its other apps still answer.
- A registration is taken only as `application/json`, and only with no `Origin` or the `Origin` of the control port, because a registration loads code.
- Tests: `tests/test_registry.py`, 17 cases, and `tests/app.test.js`, 7 cases; the test runner gives 24 of 24 pass.
- Proof: with the server started, two Forges registered the docks `home` and `lab`; `/hello-a/x` on the `home` port answered `{"app":"hello-a","mountedAt":"/hello-a","path":"/x"}`.
  A third Forge with a different port for `home` got 409, which named the Forges.
  After a restart with no new registration, both docks answered again.
  `createApp()` answered `/healthz` with no port bound.
- Found: the vibe step of the skill text no longer has its items 2 and 3, Change and Test; this round did both.

checkpoints/imp-app/261201.1/step_1.yaml
