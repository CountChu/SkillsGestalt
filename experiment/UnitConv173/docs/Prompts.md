# Prompts

The ordered record of each request that changed this app, what it changed, and how the change was proved.

## 1. vibe - run 261127.1

### Requirement 1

> A page that converts one value between two units of length, of weight or of temperature.

- **Files touched**: `server.js`, `app.js`, `app.config.json`, `scripts/convert.py`, `public/index.html`, `public/app.css`, `public/page.js`, `start.cmd`, `README.txt`, `tests/test_convert.py`, `tests/server.test.js`.
  The app dir was empty, so this requirement made the whole fixed shape.
  The units, their factors and the temperature formulas are in the python kernel, `scripts/convert.py`; the server only relays the request.
- **Test**: `tests/test_convert.py` (classes `LengthAndWeight`, `Temperature`, `Catalog`) and `tests/server.test.js` (the relay, `/healthz`, the guarded `listen`, the relative addresses, the 400, 413 and 404 refusals).
- **Proof**: `POST ./api/convert` with `{"quantity":"length","value":"1","from":"m","to":"ft"}` answered `"text":"1 m = 3.28083989501 ft"`; `2 lb` to `kg` answered `0.90718474`; `100 °C` to `°F` answered `212`.
  `require('./app').createApp()` answered `GET /healthz` with status 200 and no port bound.
- **Revealed**: a negative length or weight converts, because only temperature has a floor.
  The kernel refuses a value that is not a finite decimal number, and a value longer than 40 characters.

### Requirement 2

> A temperature below absolute zero gets a message that says so, not a number.

- **Files touched**: `scripts/convert.py` (the `below_absolute_zero` refusal), `public/page.js` (a refusal shows its message in `#message` and hides `#result`).
- **Test**: `Temperature.test_below_absolute_zero_gets_a_message_not_a_number`, `Temperature.test_refusal_answer_carries_no_number`, `Temperature.test_absolute_zero_itself_converts`, and `below absolute zero comes back as a message, not a number` in `tests/server.test.js`.
- **Proof**: `-300 °C` to `K` answered `{"ok":false,"error":"below_absolute_zero","message":"-300 °C is below absolute zero (-273.15 °C), so it is not a temperature."}`; `-1 K` answered the same refusal; `0 K` to `°C` answered `-273.15`, so absolute zero itself converts.
- **Revealed**: the floor is checked in the unit of the value as typed, so `-273.15 °C`, `-459.67 °F` and `0 K` convert and anything below them does not.

## 2. update - run 261127.1

### Requirement 1

> Add a Swap button that swaps the from unit and the to unit, and converts again.

- **Landing**:
  - Design pair: 2.8 question 2 (a new flow the user can start), 3.4 Execution Flow (the steps of Index, and the row of the flow, which uses the dynamic view of Convert, because Swap makes the same calls), 3.6 Presentation Form (a new row, a button named Swap), 4.5 Verification Obligations (a new row).
  - Wireframe pair: 1 Page structure (a new `[Button]` Swap beside Convert), 3 Visibility states (Swap reaches Result or Refused).
  - C4 model: no change of structure; the action of Swap is one action with Convert, so the dynamic view `Dynamic-index-form` carries both.
- **Files changed**: `public/page.js` (`swapSelections`, and the click of `#swap`), `public/index.html` (the button), `public/app.css` (the row of the two buttons), `tests/server.test.js` (two tests, and the `/healthz` test now reads the port from `app.config.json`).
- **Test**: `swapSelections swaps the from unit and the to unit` and `the page has a Swap button that converts again` in `tests/server.test.js`.
- **Probes**: on a throwaway copy on port 8174: metre to foot, Convert, gave `1 m = 3.28083989501 ft`; Swap then showed `ft | m | 1 ft = 0.3048 m`; `-300`, °F to °C, Swap gave the refusal `-300 °C is below absolute zero (-273.15 °C), so it is not a temperature.` with the result hidden.
  The unit tests on the copy: 27 passed, 0 failed (`unit-tests-2.json`); the first run on the copy failed 1, because the `/healthz` test expected the port 8173 written into it.
- **Undoes**: nothing.

## 3. doc - run 261127.1

- **Covered**: update round 2 of this log (the Swap button); no hand edit, as each changed code file is one that round names.
- **Sections written**:
  - Design pair: 1.3 (a new pain point: to convert a value back, the user selects the two units again), 2.8 (question 2 gives the swap, and "A swap converts again" gives its cost: a swap can end in a refusal), 3.3 (the task of Index), 3.4 (the row of the flow and step 5 of Index), 3.6 (the row Swap), 4.1 (`swapSelections` stays apart from the page), 4.5 (a new row), and the view `Components-public` embedded again.
  - Wireframe pair: the Scanned line, 1 (the `[Button]` Swap), 3 (the state Swapped).
- **Requirements of this doc**: none.
