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

## 2 reverse - run 261201.2, 2026-12-01

```
/imp-app
apps/AppDock
reverse
```

- Summary: the four documents are written, and they name 3 components; the source and the scan gave 6 findings and 3 defects; no code changed; Structurizr local stays running at http://127.0.0.1:8082/, PID 12076.
- Documents: [AppDock-RSDC.md](AppDock-RSDC.md) and [AppDock-RSDC-tw.md](AppDock-RSDC-tw.md), matched on 45 headings and 895 lines; [Wireframe.md](Wireframe.md) and [Wireframe-tw.md](Wireframe-tw.md), matched on 8 headings, line for line.
- Checks: the RSDC check with the C4 model gives PASS, 50 passed; its STE check gives PASS, with 78 word warnings; the RSDC check of the twin gives PASS, 15 passed and 1 warning; the parity check gives 0 failures for each twin.
- Scan: the pages were opened in HeadlessChrome 158 at 1280 by 720, first with no Forge, then with two test Forges from `tests/fixtures/`: the docks `home` 9101, `lab` 9102, `busy` 9103, whose port another program held, and `spare` 9104, with no app.
  The test Forges were then removed, the servers stopped, and the registry file deleted.

| Component | File | Obligations |
|---|---|---|
| Server | `server.js` | the docks of the registry open again after a start; requiring `app.js` starts nothing, and `createApp` answers with no port bound |
| App | `app.js` | each mount answers with no prefix, and a prefix with no last `/` gets 308; a conflict gets 409 and changes nothing; a removal closes an empty dock; a dock whose port is in use is shown as not open; a foreign origin, another type, text that is not JSON and a bad name are refused; a mount with no `app.js` gets 503; the pages show each element of the wireframe; a body over 1 MB gets 413 (*not verified*: it got no answer); a failing mounted app gets 502 (*not verified*); a missing config field gets a message (*not verified*) |
| Registry kernel | `scripts/registry.py` | two Forges share one dock; a registration replaces only its own Forge; the four conflicts get 409; each shape problem gets 400; stdin and stdout only |

| Asked for | What the code does | Recorded as |
|---|---|---|
| 1 vibe: a registration is taken only with no Origin or the Origin of the control port, because a registration loads code | Only the Origin header and the type are checked. Started with a host other than 127.0.0.1, a program on another computer sends no Origin and can make AppDock require `app.js` from any absolute path. | 2.8 question 8, 4.3 |
| 1 vibe: the files of the fixed shape | The markup of the pages is in `app.js`, and `public/` holds only `app.css`. | 3.5 |
| — | A shared dock takes the title of the first Forge by name, with no conflict: after ProbeA left, the dock `home` showed `Home of B`. | 2.7 |
| — | The handler of each mount stays until AppDock stops, so a changed mounted app needs a restart. | 3.4 App |
| — | `GET /api/forges` has no Origin guard, and `GET /api/forges/<forge>` has one. | 2.9 |
| — | The dock page shows a mount that is not mounted as an ordinary button. | 2.8, Wireframe 6 |

- Defects:
  - A body over 1 MB gets no answer: `readBody` rejects with 413 and then destroys the request, so a `POST` of 1048634 bytes got an empty reply; 1048574 bytes got 200.
    Recorded in the RSDC 4.6; an update fixes `app.js`.
  - On the dock page, the button of a mount that is not mounted looks like a working one, and leads to the 503 text; recorded in the wireframe 6.
  - `public/app.css` cites "Design 2.1" of the seed design document in a comment; not recorded in the pairs.
- Questions: gen-rsdc-app asked to keep the names of the C4 model, and all were kept; each offer to commit was declined.
- Vibe is now closed for this app dir, and update is how it changes from here.
- Not committed: the pairs, `docs/c4/` and this entry wait for the user's commit.

checkpoints/imp-app/261201.2/step_2.yaml

## 3 update - run 261201.2, 2026-12-01

```
/imp-app
apps/AppDock
update
A body over 1 MB gets the answer 413, and the connection closes only after it.
The registration API takes a connection only from this computer, also when --host binds AppDock to a different address.
GET /api/forges checks the Origin as GET /api/forges/<forge> does.
```

- Summary: 3 requirements; this run closed reverse; no draft of the C4 model, because no component and no relationship changes; the app dir itself has not been served; the app documents lag the code until doc.

| Asked | Lands in | Code | Unit test | Proved by | Undoes |
| --- | --- | --- | --- | --- | --- |
| A body over 1 MB gets the answer 413, and the connection closes only after it. | RSDC 2.9 Body, 3.4 App, 4.5, 4.6 | `app.js` | `a body over 1 MB gets the answer 413, and nothing is registered` in `tests/app.test.js` | A body of 1048673 bytes on the copy got 413 with the JSON problem | — |
| The registration API takes a connection only from this computer, also when --host binds AppDock to a different address. | RSDC 2.9 guards, 2.8 Q8, 4.3, 4.5 | `app.js` | `the registration API takes requests only from this computer` in `tests/app.test.js` | The copy, started with `--host 0.0.0.0`, gave 403 to `/api/forges` from the LAN address and 200 to its overview page | — |
| GET /api/forges checks the Origin as GET /api/forges/<forge> does. | RSDC 2.9 `GET /api/forges` | `app.js` | `GET /api/forges checks the Origin` in `tests/app.test.js` | The copy gave 403 to an Origin of `https://evil.example`, and 200 with no Origin | — |

- A body up to 16 MB is read to its end and discarded, so that the client gets the answer; a larger body, or a larger Content-Length, gets 413 at once, and the connection closes.
- A request from this computer to its own LAN address is not from loopback, so the API refuses it too.
- The test runner on the copy gives 27 of 27 pass: 17 Python cases and 10 node cases.
- The probes ran against a throwaway copy on port 8781: they prove that the change did not break what they cover, not that the app dir serves.

checkpoints/imp-app/261201.2/step_3.yaml

## 4 doc - run 261201.2, 2026-12-01

```
/imp-app
apps/AppDock
doc
```

- Summary: 1 update round with 3 requirements and no hand edit; 8 sections of the design pair are written, 2.8, 2.9, 2.10, 3.3, 3.4, 4.3, 4.5 and 4.6, and 0 of the wireframe pair; the RSDC check with the C4 model gives PASS, 51 passed, and its STE check gives PASS, with 4 word findings that stay in the sentences of this doc; the RSDC check of the twin gives PASS, 15 passed and 1 warning that was there before; no code file changed; Structurizr local stays running at http://127.0.0.1:8082/, PID 12076.
- The C4 model does not change: c4 run 261201.2 finds 0 elements and 0 relationships added, removed or renamed, and each view file is the one that the design pair embeds.
- The twin is updated in place by chinese run 261201.13, 38 of 912 lines, with 0 parity failures and a check of the lines it kept.
- The unit tests give 27 of 27 pass: 17 Python cases and 10 node cases.
- The STE findings that stay: `origin` and `size` in 3.3, in a sentence that the RSDC had and that this doc split; `refuses` in the guard lines of 2.9, the word of the shape of each route; `overview` in a row of 4.5, from the term overview page.

| Change | From | Written into | Cost or alternative |
| --- | --- | --- | --- |
| `app.js`: a body over 1 MB gets 413 with `connection: close`, after the body is read to its end up to 16 MB | update 1 | RSDC 2.8 question 6, 2.9 Body, 3.4 App, 4.5, 4.6 | A body over 16 MB, or a `Content-Length` over 16 MB, gets the answer at once, and a client that still sends can miss it |
| `app.js`: the registration API takes a request only from 127.0.0.1, ::1 or ::ffff:127.0.0.1 | update 1 | RSDC 2.8 question 8, 2.9 routes and the guard Address, 2.10, 3.3 App, 3.4 App, 4.3, 4.5 | A request that this computer sends to its own LAN address is refused too; behind a hub, the guard reads the address of the connection to the hub |
| `app.js`: `GET /api/forges` checks the Origin | update 1 | RSDC 2.9 `GET /api/forges` and the guard Origin, 3.4 App, 4.5 | — |
| `tests/app.test.js`: three new cases | update 1 | RSDC 4.5, three rows that replace the row not verified of the body | — |

checkpoints/imp-app/261201.2/step_7.yaml
