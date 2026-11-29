# imp-app UnitConv167 261126.2

- **Skill**: imp-app
- **Run record**: `database/skill-runs/imp-app/261126.2.yaml`
- **Created**: 2026-11-26 22:55
- **Updated**: 2026-11-26 23:14
- **Prompt**:
```
/imp-app
experiment/UnitConv167
doc
```

## Vibe

A local page that converts one value between two units of length, of weight or of temperature, and gives a message, not a number, for a temperature below absolute zero; start it with `node server.js`; 1 round.

| # | Asked | Changed | Unit test | Proof |
|---|-------|---------|-----------|-------|
| 1 | A page that converts one value between two units of length, of weight or of temperature. / A temperature below absolute zero gets a message that says so, not a number. | `server.js`, `app.js`, `app.config.json`, `scripts/convert.py`, `public/index.html`, `public/app.css`, `public/page.js`, `start.cmd`, `README.txt` | `tests/test_convert.py` (12), `tests/server.test.js` (8) | `POST ./api/convert` 1 km to mi: `"1 km = 0.6213711922 mi"`; -300 C: `"-300 °C is below absolute zero (-273.15 °C)."`; `createApp()` handler: `status 200 {"ok":true,...}` with no port bound |

**Open**: nothing that the requirements asked for is missing.
The page was not driven in a browser by this command, and no server of the app is left running: **reverse** next, or **test** or **start** to look at it.

## Reverse

Four documents written: the design pair and the wireframe pair; they name 4 components; 0 findings and 2 defects came out (one in the design, one from the page scan); no code changed; Structurizr local left running at http://127.0.0.1:8082/, PID 3340.

**Documents**: [UnitConv167-RSDC.md](../../../../../../Library/CloudStorage/Dropbox/2-Areas-I/SkillsGestalt/experiment/UnitConv167/docs/UnitConv167-RSDC.md), [UnitConv167-RSDC-tw.md](../../../../../../Library/CloudStorage/Dropbox/2-Areas-I/SkillsGestalt/experiment/UnitConv167/docs/UnitConv167-RSDC-tw.md) - matched on 43 headings, 711 lines; [Wireframe.md](../../../../../../Library/CloudStorage/Dropbox/2-Areas-I/SkillsGestalt/experiment/UnitConv167/docs/Wireframe.md), [Wireframe-tw.md](../../../../../../Library/CloudStorage/Dropbox/2-Areas-I/SkillsGestalt/experiment/UnitConv167/docs/Wireframe-tw.md) - matched on 7 headings, 63 lines.

| Component | File | Obligations |
|---|---|---|
| Index | `public/index.html`, `public/page.js` | sends each request relative to its own address; shows the outcome in the result line, and a message in the message line with the result hidden - *not verified* |
| Server | `server.js` | starts nothing when a program loads it |
| App | `app.js` | relays the outcome of the kernel over HTTP; refuses a body over the Body limit with 413, an unknown path with 404; answers through the handler with no port bound; uses the default of a missing field of the App config - *not verified* |
| Convert | `scripts/convert.py` | exact factors; temperature through kelvin; Absolute zero guard; Number guard and Unit list guard; three quantities in sequence |

| Asked for | What the code does | Recorded as |
|---|---|---|
| — | No disagreement between Prompts.md entries 1 and 2 and the code | — |

## Update

1 requirement; this run closed **reverse** (the first update); no draft of the C4 model, because Swap is a new action of the form that makes the same calls as Convert and changes no component or relationship; the app dir itself has not been served (the probes ran on copy 1 at port 8168); the app documents lag the code until **doc**.

| Asked | Lands in | Code | Unit test | Proved by | Undoes |
|---|---|---|---|---|---|
| Add a Swap button that swaps the from unit and the to unit, and converts again. | RSDC 2.8 q2, 3.4, 3.6, 4.4; Wireframe 1, 3 | `public/index.html`, `public/page.js`, `public/app.css` | `tests/page.test.js` (3 tests, new) | `unit-tests-1.json` 23 pass 0 fail on the copy; browser on the copy: Convert then Swap gave `1 km = 1000 m`; -400 °F to °C then Swap gave `-400 °C is below absolute zero (-273.15 °C).` with the result hidden | — |

## Doc

1 update round and 0 hand edits covered; 8 sections of the design pair and 3 parts of the wireframe pair written; RSDC Checker: `--c4` PASS - 48 passed, 0 failed, 1 warnings (STE), `--tw` PASS - 14 passed, 0 failed, 1 warnings; no code file changed; Structurizr local left running at http://127.0.0.1:8082/, PID 3340.

| Change | From | Written into | Cost or alternative |
|---|---|---|---|
| `public/index.html` (Swap button) | update round 3 | RSDC 3.6; Wireframe 1 | — |
| `public/page.js` (`swap`, then `convert`) | update round 3 | RSDC 1.3, 2.8, 3.3, 3.4; Wireframe 3 | after a swap, a value correct in the old from unit can get a guard message: -400 °F becomes -400 °C (RSDC 2.8) |
| `public/app.css` (`button.secondary`) | update round 3 | Wireframe 1 (Swap grey, Convert blue) | — |
| `tests/page.test.js` (new) | update round 3 | RSDC 3.5, 4.4 | — |
