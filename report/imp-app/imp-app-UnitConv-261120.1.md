# imp-app UnitConv 261120.1

- **Skill**: imp-app
- **Run record**: `database/skill-runs/imp-app/261120.1.yaml`
- **Created**: 2026-11-20 17:19
- **Updated**: 2026-11-20 17:42
- **Prompt**:
```
/imp-app
<scratchpad>/t136v/UnitConv
vibe
A small unit converter: pick length or weight, type a value, choose from and to units, and see the result.
Start it with node server.js. Do the real work in Python.
```

## Vibe

A one-page length and weight converter, started with `node server.js` (Python kernel `scripts/kernel.py` does every conversion); 1 round.

| # | Asked | Changed | Unit test | Proof |
| --- | --- | --- | --- | --- |
| 1 | Length or weight converter, value + from/to units + result; `node server.js`, real work in Python | `server.js`, `app.js`, `app.config.json`, `scripts/kernel.py`, `public/index.html`, `public/app.css`, `public/page.js`, `tests/test_kernel.py`, `tests/server.test.js`, `start.cmd`, `README.txt` | `tests/test_kernel.py` (10 OK), `tests/server.test.js` (6 pass) | `GET /api/convert?category=length&value=1.5&from=m&to=ft` -> `"display":"4.921259843"`; `value=abc` -> `{"ok":false,"error":"value must be a number"}`; `createApp()` with no port -> `handler 200 ... "display":"0.90718474"` |

**Open**: nothing the requirements asked for is missing.
No app server is left running; the page has not been driven in a browser (that is `test` or `start`).

## Reverse

Four documents written (the design pair and the wireframe pair); they name 4 components; the scan gave 3 findings and 2 defects; no code changed; Structurizr local left running at http://127.0.0.1:8080/, PID 45728.

**Documents**: `<scratchpad>/t136v/UnitConv/docs/UnitConv-RSDC.md`, `<scratchpad>/t136v/UnitConv/docs/UnitConv-RSDC-tw.md` (43 headings, 604 lines each, matched line for line), `<scratchpad>/t136v/UnitConv/docs/Wireframe.md`, `<scratchpad>/t136v/UnitConv/docs/Wireframe-tw.md` (6 sections each).

| Component | File | Obligations |
| --- | --- | --- |
| Index | `public/index.html`, `public/page.js` | relative addresses only; shows `value from = display to` or the message (*not verified*) |
| Server | `server.js` | starts nothing when required |
| App | `app.js` | relays a conversion, refusal is `400`; `/healthz`; allow-listed files only; served under a Hub prefix (*not verified*); kernel stopped after `kernelTimeoutMs` (*not verified*) |
| Kernel | `scripts/kernel.py` | converts with the Factors; refuses other-category units, unknown category, non-finite value; lists both categories; answers over stdin/stdout |

| Asked for | What the code does | Recorded as |
| --- | --- | --- |
| — | shows the result to 10 significant digits | RSDC 2.5 |
| — | converts on every change, with no Convert button | RSDC 3.4; Wireframe 1, 5 |
| — | stops a kernel that does not answer after `kernelTimeoutMs` | RSDC 2.6, 2.4 Exception Paths |

## Update

1 requirement this round; this run closed **reverse** (the first update).
It wrote the draft of the C4 model `checkpoints/imp-app/261120.1/dsl-draft-1/workspace.dsl`: it adds the component Conversions (`scripts/conversions.py`) to the Python scripts, narrows Kernel to listing the units, moves the conversion call from App -> Kernel to App -> Conversions, and adds Kernel -> Conversions.
The app dir itself has not been served (the probes ran on a throwaway copy on port 8818), and the app documents lag the code until **doc**.

| Asked | Lands in | Code | Unit test | Proved by | Undoes |
| --- | --- | --- | --- | --- | --- |
| "Add temperature (C, F, K), and move every conversion rule out of the current kernel into its own Python kernel entry point, conversions.py, that the server calls." | RSDC 1.2, 1.4, 2.1, 2.4, 2.5, 2.7, 2.9, 2.11, 3.1-3.5, 4.4; Wireframe 1, 3; C4 model (component Conversions) | `scripts/conversions.py` (new), `scripts/kernel.py`, `app.js`, `README.txt` | `tests/test_conversions.py` (new, 16), `tests/test_kernel.py` (5), `tests/server.test.js` (+3) | copy on 8818: `100 C -> F` `"display":"212"`; `-300 C -> K` `400` `temperature is below absolute zero`; `1.5 m -> ft` still `4.921259843`; `/api/units` lists `temperature` | — |

## Doc

Covered 1 update round and 0 hand edits; wrote 19 sections of each half of the design pair and 3 of each half of the wireframe pair; RSDC Checker `--c4`: PASS - 48 passed, 0 failed, 0 warnings, and `--tw`: PASS - 14 passed, 0 failed, 1 warning; no code file changed; Structurizr local left running at http://127.0.0.1:8080/, PID 45728.

| Change | From | Written into | Cost or alternative |
| --- | --- | --- | --- |
| `scripts/conversions.py` (new) | update 1 | RSDC 2.4, 2.7, 2.9, 2.11, 3.1-3.5, 4.3, 4.4 | two Python entry points instead of one; Kernel cannot run without Conversions |
| `scripts/kernel.py` | update 1 | RSDC 2.4, 3.3, 3.4, 4.4 | — |
| `app.js` | update 1 | RSDC 2.9, 3.3, 3.4, 4.3, 4.4; Wireframe 4 | — |
| `README.txt` | update 1 | RSDC 1.1-1.4 | — |
| tests (`test_conversions.py`, `test_kernel.py`, `server.test.js`) | update 1 | RSDC 3.5, 4.4 | — |
| temperature on the page | update 1 | Wireframe 1, 3 | a temperature below absolute zero is now refused |
