# imp-app - UnitConv173 - 261127.1

- **Skill**: imp-app
- **Run record**: `database/skill-runs/imp-app/261127.1.yaml`
- **Created**: 2026-11-27 15:35
- **Updated**: 2026-11-27 15:56
- **Prompt**:
```
/imp-app
experiment/UnitConv173
vibe
A page that converts one value between two units of length, of weight or of temperature.
A temperature below absolute zero gets a message that says so, not a number.
```

## Vibe

UnitConv173 converts one value between two units of length, of weight or of temperature, and refuses a temperature below absolute zero with a message; it starts with `node server.js` in the app dir; it has had 1 round.

| # | Asked | Changed | Unit test | Proof |
| --- | --- | --- | --- | --- |
| 1 | A page that converts one value between two units of length, weight or temperature; a temperature below absolute zero gets a message, not a number | `server.js`, `app.js`, `app.config.json`, `scripts/convert.py`, `public/index.html`, `public/app.css`, `public/page.js`, `start.cmd`, `README.txt` | `tests/test_convert.py` (16 tests), `tests/server.test.js` (9 tests) | `1 m` to `ft`: `"text":"1 m = 3.28083989501 ft"`; `-300 °C` to `K`: `"message":"-300 °C is below absolute zero (-273.15 °C), so it is not a temperature."`; `createApp()` `GET /healthz` with no port bound: `status 200` |

**Open**: nothing that the requirements asked for is missing.
No app documents are written yet, by design; run **reverse** when the app is right, or **test** or **start** to look at it: this command left no server running.

## Reverse

Four documents written - the design pair and the wireframe pair - naming 4 components; 4 findings and 1 defect came out of the derivation and the scan; no code changed; Structurizr local left running at http://127.0.0.1:8082/, PID 43677 (`kill 43677` stops it).

**Documents**: [UnitConv173-RSDC.md](../../experiment/UnitConv173/docs/UnitConv173-RSDC.md) and [UnitConv173-RSDC-tw.md](../../experiment/UnitConv173/docs/UnitConv173-RSDC-tw.md), matched on 44 headings and 742 lines; [Wireframe.md](../../experiment/UnitConv173/docs/Wireframe.md) and [Wireframe-tw.md](../../experiment/UnitConv173/docs/Wireframe-tw.md), matched on 7 headings and 57 lines.

| Component | File | Obligations |
| --- | --- | --- |
| Index | `public/index.html`, `public/page.js` | relative addresses; a refusal shows in the message area with no number and hides the previous result |
| Server | `server.js` | requiring it starts nothing; App answers with no port bound |
| App | `app.js` | relays a conversion and the units; refuses a body that is not JSON or too large; `/healthz` resolves port, Python, start time; a missing config field gets a message - *not verified* |
| Convert | `scripts/convert.py` | length, weight and temperature conversions; below absolute zero is a refusal with no `result`; bad quantity, unit and value refused; a value of accurately 40 characters accepted - *not verified* |

| Asked for | What the code does | Recorded as |
| --- | --- | --- |
| — | A negative length or weight converts | 2.9 Value and Absolute zero guards |
| — | A value over 40 characters, or not finite, gets `bad_value` | 2.9 Value guard |
| — | A health route and a mountable handler | 2.9 HTTP API, 2.10 Mountable Handler |
| vibe 1, requirement 2 | Absolute zero itself converts; only a smaller value is refused | 2.9 Absolute zero guard |

**vibe** is now closed for this app dir; **update** is how it changes from here.
Nothing was committed: commit the design pair and the wireframe pair with the code, because the twins are translated next time only from what changed after their last commit.
Next: **test**, or **update** to open the first cycle.

## Update

This round carried 1 requirement and closed **reverse** for this app dir; it wrote no draft of the C4 model, because Swap is one action with Convert and changes no structure; the app dir itself has not been served - the probes ran on a throwaway copy on port 8174 - and the app documents lag the code until **doc**.

| Asked | Lands in | Code | Unit test | Proved by | Undoes |
| --- | --- | --- | --- | --- | --- |
| Add a Swap button that swaps the from unit and the to unit, and converts again. | RSDC 2.8 q2, 3.4, 3.6, 4.5; Wireframe 1, 3 | `public/page.js`, `public/index.html`, `public/app.css`, `tests/server.test.js` | `swapSelections swaps the from unit and the to unit`, `the page has a Swap button that converts again` | the copy on 8174: m to ft, then Swap: `ft \| m \| 1 ft = 0.3048 m`; -300 °F to °C, Swap: the refusal, result hidden; unit tests 27 pass (`unit-tests-2.json`) | — |

Next: **start**, to try the change; another **update** if it is not what was meant; **doc** once it is.

## Doc

This doc covered 1 update round and no hand edit; it wrote 8 sections of the design pair and 3 parts of the wireframe pair; the RSDC Checker gave `PASS - 48 passed, 0 failed, 1 warnings` with `--c4` and, after one fix in the twin, `PASS - 14 passed, 0 failed, 1 warnings` with `--tw`; no code file changed; Structurizr local is left running at http://127.0.0.1:8082/, PID 43677 (`kill 43677` stops it).

| Change | From | Written into | Cost or alternative |
| --- | --- | --- | --- |
| `public/page.js`, `public/index.html`, `public/app.css` - the Swap button | update 1 | RSDC 1.3, 2.8, 3.3, 3.4, 3.6, 4.1; Wireframe 1, 3 | a swap converts again at once, so it can end in a refusal (−300 °F that becomes −300 °C) |
| `tests/server.test.js` - two Swap tests, and `/healthz` reads its port from the config | update 1 | RSDC 4.5 | — |

The documents describe the code again; the next change opens a new cycle with **update**.
Nothing was committed: commit both pairs with the code.
