# imp-app UnitConv159 261126.1

- **Skill**: imp-app
- **Run record**: `database/skill-runs/imp-app/261126.1.yaml`
- **Created**: 2026-11-26 13:35
- **Updated**: 2026-11-26 13:55
- **Prompt**:
```
/imp-app
artifacts/UnitConv159
vibe
A small unit converter: pick length, weight or temperature (C, F, K), type a value, choose from and to units, and see the result. A temperature below absolute zero is refused with a message.
Start it with node server.js. Do the real work in Python.
```

## Vibe

A unit converter for length, weight and temperature (C, F, K) that refuses a temperature below absolute zero; it starts with `node server.js`; 1 round.

| # | Asked | Changed | Unit test | Proof |
| --- | --- | --- | --- | --- |
| 1 | A small unit converter for length, weight or temperature (C, F, K), below absolute zero refused; start with node server.js, real work in Python | `server.js`, `app.js`, `app.config.json`, `scripts/convert.py`, `public/index.html`, `public/app.css`, `public/page.js`, `tests/test_convert.py`, `tests/server.test.js`, `start.cmd`, `README.txt` | `tests/test_convert.py` (18), `tests/server.test.js` (9), all pass | `GET /api/convert?category=temperature&value=100&from=C&to=F` → `{"ok":true,"result":212}`; `value=-300&from=C&to=K` → `{"ok":false,"error":"-300 C is below absolute zero (-273.15 C)."}`; `createApp()` with no port bound gave the same refusal |

**Open**: nothing that the requirements asked for is missing.

## Reverse

Prompt: `/imp-app` · `artifacts/UnitConv159` · `reverse`.
Four documents written; they name 4 components; 2 findings and 2 defects; no code changed; Structurizr local left running at http://127.0.0.1:8081/ (PID 54488).

Documents: [UnitConv159-RSDC.md](../../artifacts/UnitConv159/docs/UnitConv159-RSDC.md) and [UnitConv159-RSDC-tw.md](../../artifacts/UnitConv159/docs/UnitConv159-RSDC-tw.md), matched on 43 headings and 607 lines; [Wireframe.md](../../artifacts/UnitConv159/docs/Wireframe.md) and [Wireframe-tw.md](../../artifacts/UnitConv159/docs/Wireframe-tw.md), matched on 7 headings and 58 lines.

| Component | File | Obligations |
| --- | --- | --- |
| Index | `public/index.html`, `public/page.js` | emits only relative addresses; shows the result and the refusal as text, and hides the other (*not verified*) |
| Server | `server.js` | starts nothing when it is required |
| App | `app.js` | relays the unit list, a conversion and a refusal; answers under a mount path; keeps the method and page-file guards; answers `/healthz`; cuts a field to 64 characters and stops Convert after 5 seconds (*not verified*) |
| Convert | `scripts/convert.py` | base-unit and kelvin conversions; below absolute zero refused, absolute zero converted; negative length converted; non-numbers and unknown units refused; 10 significant digits; JSON on stdout |

| Asked for | What the code does | Recorded as |
| --- | --- | --- |
| "A temperature below absolute zero is refused with a message." | Only a temperature has a lower limit; a negative length or weight is converted. | RSDC 2.11 Invariants |
| — | The handler answers under any prefix by its last path segments, and does not read `mountedAt`. | RSDC 2.10 Mountable Handler |

## Update

Prompt: `/imp-app` · `artifacts/UnitConv159` · `update` · "Add a button that swaps the from unit and the to unit, and converts again."
1 requirement; this run closed **reverse**; no draft of the C4 model, because the structure does not change; the probes ran on a throwaway copy, so the app dir itself has not been served; the app documents lag the code until **doc**.

| Asked | Lands in | Code | Unit test | Proved by | Undoes |
| --- | --- | --- | --- | --- | --- |
| Add a button that swaps the from unit and the to unit, and converts again. | RSDC 2.8 (question 2), 3.4, 3.6, 4.4; Wireframe 1, 3 | `public/index.html`, `public/page.js`, `public/app.css`, `README.txt` | `tests/page.test.js` (3, new) | copy on 8812: Temperature `-300` C to F → refusal; Swap → "-300 F = -184.4444444 C"; Swap → refusal again; unit tests on the copy 30 passed, 0 failed | — |

## Doc

Prompt: `/imp-app` · `artifacts/UnitConv159` · `doc`.
1 update round and 0 hand edits covered; 8 sections of the design pair and 3 of the wireframe pair written in each half; RSDC Checker `--c4`: PASS - 48 passed, 0 failed, 2 warnings; `--tw`: PASS - 14 passed, 0 failed, 1 warning; no code file changed; Structurizr local left running at http://127.0.0.1:8081/ (PID 54488).

| Change | From | Written into | Cost or alternative |
| --- | --- | --- | --- |
| `public/index.html`, `public/page.js`, `public/app.css` | update 1 | RSDC 1.2, 1.3, 2.8, 3.3, 3.4, 3.6; Wireframe 1, 3 | the same value can be accepted one way and refused the other after a swap; with no value a swap only exchanges the units |
| `tests/page.test.js` | update 1 | RSDC 3.5, 4.4 | — |
| `README.txt` | update 1 | RSDC 3.5 (unchanged sentence still true) | — |
