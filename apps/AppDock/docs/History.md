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

## 5 update - run 261201.2, 2026-12-03

```
/imp-app
apps/AppDock
update
AppDock的首頁要有兩種模式，目前是第1種。第2種模式是展開所有dock的app
```

- Summary: 1 requirement; this run did not close reverse, which was closed before; no draft of the C4 model, because the change adds no component and moves no relationship; the app dir itself has not been served, only a throwaway copy; the app documents lag the code until doc.
- The user chose: a link on the page switches the view, and the view is in the address, `./?view=apps`; the table of the docks stays the default; All apps has one section for each dock with the buttons of its apps; a dock that is not open, and a dock with no app, are shown with their status; a mount links to the port of its dock, and a link keeps its href.
- The test runner on the copy gives 29 of 29 pass: 17 Python cases and 12 node cases.
- The probes ran against the throwaway copy `AppDock-copy-2` on a spare port, with two test Forges: they prove that the change did not break what they cover, not that the app dir serves.

| Asked | Lands in | Code | Unit test | Proved by | Undoes |
| --- | --- | --- | --- | --- | --- |
| AppDock的首頁要有兩種模式，目前是第1種。第2種模式是展開所有dock的app | RSDC 2.1 Overview page, 2.8, 2.9 the route `/`, 3.6, 4.1, 4.5; Wireframe 1 the overview page, 3 a state All apps | `app.js`: `renderAllApps`, `viewSwitch`, `appAddress`, and the route `/` reads `view`; `public/app.css`: `.views`, `section.dock`, `a.off` | `the overview page has two views, and the view apps shows each app of each dock`, `in the view apps, the buttons of a dock that is not open do not link` in `tests/app.test.js` | `update-2-probes.txt`: `GET /`, `GET /?view=apps` and `GET /?view=x` on the copy, and the button Hello A answers on its dock port; the two views in a browser, and the link Docks opens the table | — |

checkpoints/imp-app/261201.2/step_3.yaml

## 6 doc - run 261201.2, 2026-12-03

```
/imp-app
apps/AppDock
doc
```

- Summary: 1 update round, update 2, and no hand edit; 7 sections of the design pair are written, 2.1, 2.8, 2.9, 3.4, 3.6, 4.1 and 4.5, and 5 of the wireframe pair, 1, 3, 4, 5 and 6, with the lines Page and Scanned; the RSDC check with the C4 model gives PASS, 51 passed, and its STE check gives PASS, with 6 findings that stay in the sentences of this doc; the RSDC check of the twin gives PASS, 15 passed and 1 warning that was there before; no code file changed; Structurizr local stays running at http://127.0.0.1:8080/, PID 42719.
- The scan ran on a throwaway copy, `checkpoints/imp-app/261201.2/AppDock-copy-3`, on the spare port 53243 with no registry, and not on the app dir: the real AppDock was running on 8780 with the user's registry and the docks 3100 and 3200, and the scan registers test Forges, which would change that registry.
  Two test Forges registered four docks from `tests/fixtures`, `busy` 53246 with a different program on its port, `home` 53244, `lab` 53245 with a mount that has no `app.js`, and `spare` 53247 with no app; the snapshots and the server log are in `checkpoints/imp-app/261201.2/doc-2/`, and the copy's server was stopped after the scan.
- The C4 model keeps its structure: c4 run 261203.3 finds 0 elements and 0 relationships added, removed or renamed; the first step of the dynamic view `Dynamic-app-mount` now names the button in the view All apps too, and the design pair embeds no view that changed.
- The twins are updated in place: chinese run 261203.12 for the design pair, 45 of 947 lines, and chinese run 261203.13 for the wireframe pair, 27 of 100 lines, each with 0 parity failures and a check of the lines it kept.
- The unit tests give 29 of 29 pass: 17 Python cases and 12 node cases.
- The STE findings that stay: `gray` in 2.8 and 4.5, a color; `bold` in 3.6, the typeface of the current view; `absolute` in 4.1, the word of the sentence above it; `registered`, `registers` and the passive `is registered` in 2.8 question 1, the words of the sentence that the RSDC had; the passive `is not mounted` in 2.8, the state of a mount.
- No alternative was tried and rejected in the cycle: the user chose each option of update 2.

| Change | From | Written into | Cost or alternative |
| --- | --- | --- | --- |
| AppDock的首頁要有兩種模式，目前是第1種。第2種模式是展開所有dock的app | update 2 | RSDC 2.1 Overview page and View, 2.8 three bullets and questions 1, 2, 3 and 5; Wireframe the lines Page and Scanned, 1 the overview page, 3 the states No Forge, Docks, All apps, Buttons of a dock not open, Empty dock and Mounted app opened | The view Docks shows no app, and the view All apps shows no dock name, no Forge list and no app count, so the user switches to see the other; each switch is one more request, because the page has no script |
| `app.js`: the route `/` reads `view`; `viewSwitch`, `renderAllApps`, `appAddress`, `appButton`, `mountNote`, `dockStatus` | update 2 | RSDC 2.9 `GET /`, 3.4 App step 3, 3.6 two rows changed and the row Change the view, 4.1 two rules; Wireframe 4 `/?view=` with another value | A button of a mount is an absolute address on the port of its dock; a button of a dock that is not open is shown faded and does not link, so the user sees the app but cannot open it until the dock opens |
| `public/app.css`: `.views`, `section.dock`, `a.off` | update 2 | Wireframe 1 the view switch, the sections and the faded button; 5 two lines | — |
| `tests/app.test.js`: two new cases | update 2 | RSDC 4.5, two rows | — |
| The button of a mount that is not mounted also looks as each other button in the view All apps | the scan of this doc | RSDC 2.8 the buttons that do not open an app; Wireframe 6 the defect that was there, now with the view All apps | It still opens the 503 page of the mount; the page shows the cause in red above it |

checkpoints/imp-app/261201.2/step_7.yaml

## 7 update - run 261201.2, 2026-12-03

```
/imp-app
apps/AppDock
update
Rename the two views of the overview page to modes, because the RSDC also uses view for a C4 diagram: the query parameter becomes mode, ./?mode=apps is All apps, and any other value, no value and the old ?view=apps show the table; rename view to mode everywhere in the code, but not docks.view() and not viewport; the values docks and apps and the labels Docks and All apps stay.
```

- Summary: 1 requirement; this run did not close reverse, which was closed before; no draft of the C4 model, because the change adds no component and moves no relationship; the app dir itself has not been served, only a throwaway copy; the app documents lag the code until doc.
- The cause: the RSDC also uses the word view for a C4 diagram, for example the view `Containers` of `c4/workspace.dsl`, so the two ways in which the overview page shows its data are now modes.
- The user chose: the query parameter is `mode`, and `./?mode=apps` is All apps; each other value, no value, and the old `?view=apps` show the table; `view` has no alias; the values `docks` and `apps` and the labels `Docks` and `All apps` stay; the entries 5 and 6 stay as they are.
- This round renames the query parameter `view` of update 2, which doc 6 wrote into the documents, and is not an undo in this cycle: the cycle starts after doc 6.
- Not renamed: `docks.view()`, a method of the registry that gives the state of the docks, and the local `view` that holds its result; the meta `viewport` of the page.
- The test runner on the copy gives 29 of 29 pass: 17 Python cases and 12 node cases.
- The probes ran against the throwaway copy `AppDock-copy-4` on the spare port 53608, with no registry of the user and two test Forges from `tests/fixtures`: they prove that the change did not break what they cover, not that the app dir serves.

| Asked | Lands in | Code | Unit test | Proved by | Undoes |
| --- | --- | --- | --- | --- | --- |
| Rename the two views of the overview page to modes: the query parameter `mode`, `./?mode=apps` is All apps, and each other value, no value and `?view=apps` show the table | RSDC 2.1 Overview page and the term View, which becomes Mode, 2.8, 2.9 the route `/` and its query parameter, 3.4 App step 3, 3.6 the row Change the view and the rows that name a view, 4.1 the rule of the address, 4.5 two rows; Wireframe the line Page, 1 the switch, 3 the states, 4 `/?view=`, 5; C4 the first step of `Dynamic-app-mount` | `app.js`: `MODES`, `modeSwitch`, the parameter `mode` of `renderOverview`, the route `/` reads `mode`, and the comments; `public/app.css`: `.modes` and the comments | `the overview page has two modes, and the mode apps shows each app of each dock`, which now also asks that `/?view=apps` gives the table, and `in the mode apps, the buttons of a dock that is not open do not link` in `tests/app.test.js` | `update-4-probes.txt`: on the copy, `GET /` and `GET /?mode=x` give the table, `GET /?mode=apps` gives the sections Home and Lab, `GET /?view=apps` gives the table, and the button Hello A answers on its dock port; in a browser, the link `All apps` opens `./?mode=apps` and the link `Docks` opens the table | — |

checkpoints/imp-app/261201.2/step_3.yaml

## 8 doc - run 261201.2, 2026-12-03

```
/imp-app
apps/AppDock
doc
```

- Summary: 1 update round, update 3, and no hand edit; 7 sections of the design pair are written, 2.1, 2.8, 2.9, 3.4, 3.6, 4.1 and 4.5, and 5 of the wireframe pair, 1, 3, 4, 5 and 6, with the lines Page and Scanned; the RSDC check with the C4 model gives PASS, 51 passed, and its STE check gives PASS, with no new finding in the sentences of this doc; the RSDC check of the twin gives PASS, 15 passed and 1 warning that was there before; no code file changed; Structurizr local stays running at http://127.0.0.1:8080/, PID 42719.
- The cause: the design pair also uses the word view for a diagram of the C4 model, for example the view `Containers`, so the two ways in which the overview page shows its data are now modes; the term View of 2.1 is now Mode, and 2.1 says that the document uses view for a diagram of the C4 model.
- Each view that means a diagram of the C4 model stays: 2.3, 3.1, 3.2, 3.3 and 3.4 of the design pair; question 5 of 2.8, a line of the template, also stays.
- The cost: an address of a previous version, `/?view=apps`, now gives the mode Docks and not All apps, because the app reads only the query parameter `mode`; 2.8 and 2.9 say so, and the wireframe pair records it in 3 and 4.
- The scan ran on a throwaway copy, `checkpoints/imp-app/261201.2/AppDock-copy-5`, on the spare port 53243 with no registry, and not on the app dir: the real AppDock was running on 8780 with the user's registry and the docks 3100 and 3200.
  Two test Forges registered four docks from `tests/fixtures`, `busy` 53246 with a different program on its port, `home` 53244, `lab` 53245 and `spare` 53247; the link `All apps` opened `/?mode=apps`, the link `Docks` opened `/`, and `/?mode=x` and `/?view=apps` gave the table; the snapshots and the server log are in `checkpoints/imp-app/261201.2/doc-3/`, and the servers of the scan were stopped after it.
- The C4 model keeps its structure: c4 run 261203.4 finds 0 elements and 0 relationships added, removed or renamed; the first step of the dynamic view `Dynamic-app-mount` now names the mode All apps, and the design pair embeds no view that changed.
- The twins are updated in place: chinese run 261203.14 for the design pair, 34 of 951 lines, and chinese run 261203.15 for the wireframe pair, 18 of 100 lines, each with 0 parity failures and a check of the lines it kept; mode stays English in the twins, because Mode is a term of 2.1.
- The unit tests give 29 of 29 pass: 17 Python cases and 12 node cases.
- No alternative was tried and rejected in the cycle: the user chose each option of update 3; the entries 5, 6 and 7 stay as they are.

| Change | From | Written into | Cost or alternative |
| --- | --- | --- | --- |
| Rename the two views of the overview page to modes, because the RSDC also uses view for a C4 diagram | update 3 | RSDC 2.1 Overview page and the term Mode, 2.8 three bullets and questions 1, 2, 3 and 5; Wireframe the lines Page and Scanned, 1 the mode switch, 3 the states No Forge, Docks, All apps, Buttons of a dock not open, Empty dock and Mounted app opened | The word view is left for a diagram of the C4 model |
| `app.js`: `MODES`, `modeSwitch`, the parameter `mode` of `renderOverview`, the route `/` reads `mode` | update 3 | RSDC 2.9 `GET /`, 3.4 App step 3, 3.6 the row Change the mode and two rows that name a mode, 4.1 the rule of the address; Wireframe 4 `/?mode=` and `/?view=apps` | An address with `/?view=apps` of a previous version gives the mode Docks |
| `public/app.css`: `.modes` and the comments | update 3 | Wireframe 1 the mode switch; 5 two lines | — |
| `tests/app.test.js`: the two cases renamed, and one more assert for `/?view=apps` | update 3 | RSDC 4.5, two rows | — |

checkpoints/imp-app/261201.2/step_7.yaml

## 9 update - run 261201.2, 2026-12-06

```
/imp-app
apps/AppDock
update
點一下 app 按鈕就在新分頁開；同一個 app 再點，回到它已開的分頁。只有 app 按鈕，port 連結與模式切換照舊。
```

- Summary: 1 requirement; this run did not close reverse, which was closed before; no draft of the C4 model, because the change adds no component and moves no relationship; the app dir itself has not been served, only a throwaway copy; the app documents lag the code until doc.
- The cause: an app button opened its app in the tab of the page of buttons, so the page of buttons went away, and the user had to go back to choose a different app.
- The user chose: a new tab, not a window of its own; only the app buttons, on the dock page and in the mode All apps; the port links and the mode switch stay in the tab; a second choice of the same app goes back to its tab, so the target is a name of the app and not `_blank`.
- The name of the tab: `app {port}{href}` for a mount, for example `app 54165/hello-a/`, and `app {href}` for a link, for example `app https://example.org/`; the dock page and the mode All apps give one app the same name, so the two pages share its tab.
- A button of a dock that is not open has no link, thus no target.
- The test runner on the copy gives 30 of 30 pass: 17 Python cases and 13 node cases; the new node case fails on the app.js of HEAD.
- The probes ran against the throwaway copy `AppDock-copy-6` on the spare port 54099, with no registry of the user and two test Forges from `tests/fixtures`: they prove that the change did not break what they cover, not that the app dir serves.

| Asked | Lands in | Code | Unit test | Proved by | Undoes |
| --- | --- | --- | --- | --- | --- |
| 點一下 app 按鈕就在新分頁開；同一個 app 再點，回到它已開的分頁。只有 app 按鈕，port 連結與模式切換照舊。 | RSDC 2.8 the bullets of the address of each button and of the mode All apps, 3.6 the rows that open an app, 4.1 a rule of the tab of an app, 4.5 one row; Wireframe 1 and 2 the buttons, 3 the state Mounted app opened | `app.js`: `appTarget`, the attribute `target` of each button of `renderDockPage` and of `appButton`, which takes the target | `an app button opens its app in a tab named for the app, the same on the dock page and in the mode apps` in `tests/app.test.js`, and one more message in `in the mode apps, the buttons of a dock that is not open do not link` | `update-6-probes.txt`: over HTTP, each app button of the dock page and of the mode All apps has its target, and the port links and the mode switch have none; in a browser, choosing `Hello A` in the mode All apps opened tab 1, choosing it again kept 2 tabs, `Hello C` opened tab 2, and `Hello A` on the dock page of `home` kept 3 tabs | — |

checkpoints/imp-app/261201.2/step_3.yaml

## 10 doc - run 261201.2, 2026-12-06

```
/imp-app
apps/AppDock
doc
```

- Summary: 1 update round, update 4, and no hand edit; 6 parts of the design pair are written, the header note, 2.8, 3.4, 3.6, 4.1 and 4.5, and 3 of the wireframe pair, the line Scanned, 1 and 3; the RSDC check with the C4 model gives PASS, 51 passed, and its STE check gives PASS, with no finding left in the sentences of this doc; the RSDC check of the twin gives PASS, 15 passed and 1 warning, same as doc 8; no code file changed; Structurizr local stays running at http://127.0.0.1:8080/, PID 42719.
- The cause: an app button opened its app in the tab of the page of buttons, so the page of buttons went away.
- The cost: a second choice of an app opens its address again in the tab of the app, so the app shows its first page again.
- The alternatives the user rejected before update 4: a window of its own for each app, and a new tab at each choice, `_blank`.
- The design pair gets the technical word tab; the twins keep user in English in the new lines of 2.8, as the lines around them do.
- The scan ran on a throwaway copy, `checkpoints/imp-app/261201.2/AppDock-copy-7`, on the spare port 54416 with no registry, and not on the app dir: the real AppDock was running on 8780, which the user restarted and tried.
  Two test Forges registered the docks `home` 54417 and `lab` 54418 from `tests/fixtures`; each app button had its target, and the port links and the mode switch had none; choosing `Hello A` two times in the mode All apps kept 2 tabs, and choosing it on the dock page of `home` used the same tab; the snapshots, the tab list and the server log are in `checkpoints/imp-app/261201.2/doc-7/`, and the server of the scan was stopped after it.
- The C4 model does not change: c4 run 261206.1 starts from run 261203.4, finds 0 elements and 0 relationships added, removed or renamed, and the 6 views are the same bytes; the design pair embeds no view that changed.
- The twins are updated in place: chinese run 261206.1 for the wireframe pair, 4 of 100 lines, and chinese run 261206.2 for the design pair, 25 of 974 lines, each with 0 parity failures and a check of the lines it kept.
- The unit tests give 30 of 30 pass: 17 Python cases and 13 node cases.

| Change | From | Written into | Cost or alternative |
| --- | --- | --- | --- |
| `app.js`: `appTarget`, and the attribute `target` of each app button of `renderDockPage` and `appButton` | update 4 | RSDC 2.8 the bullets The tab of each app and One tab for each app, and questions 2 and 3; 3.4 App step 3; 3.6 the row Open an app from its button; 4.1 the rule of `target`; Wireframe the line Scanned, 1 the two buttons, 3 the state Mounted app opened | A second choice shows the first page of the app again; a window of its own and `_blank` were rejected |
| `tests/app.test.js`: the case `an app button opens its app in a tab named for the app, the same on the dock page and in the mode apps` | update 4 | RSDC 4.5, one row | — |

checkpoints/imp-app/261201.2/step_7.yaml
