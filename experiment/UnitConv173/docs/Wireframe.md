# UnitConv173 - Wireframe

- **App**: UnitConv173
- **Page**: `/`, served by `public/index.html`, with `public/app.css` and `public/page.js`
- **Scanned**: 2026-11-27 15:52, in HeadlessChrome 158, at 1280 by 720
- **Authority**: any page disagreeing with this inventory is what changes.

# 1 Page structure

Top to bottom, one bullet per element, each tagged with its kind — `[Panel]`, `[Heading]`, `[Text]`, `[Button]`, `[Select]`, `[Input]`, `[Table]`, `[Link]`, `[Status]` — and carrying the label a user actually sees, never the element's id.
Indent to show containment.

- `[Panel]` Unit converter — the one card, centred, 512 px wide at most, that holds the whole page
  - `[Heading]` Unit converter — the title of the page · required: yes
  - `[Select]` Quantity — Length, Weight, Temperature; choosing one fills From and To with its units and hides the result and the message · required: yes
  - `[Input]` Value — the value to convert, as typed; opens holding `1` · required: yes
  - `[Select]` From — the units of the chosen quantity, each as its name and its symbol, for example `metre (m)`; opens on the first unit · required: yes
  - `[Select]` To — the same units; opens on the second unit · required: yes
  - `[Button]` Convert — sends the four fields and shows the answer below the form · required: yes
  - `[Button]` Swap — to the right of Convert, white with a blue border; swaps From and To, then converts again as Convert does; its tooltip is `Swap the from unit and the to unit, and convert again` · required: yes
  - `[Text]` the result, for example `1 m = 3.28083989501 ft` — bold, below the form; hidden until a conversion succeeds · required: yes
  - `[Status]` the message, for example `-300 °C is below absolute zero (-273.15 °C), so it is not a temperature.` — red text on a pale red band, announced as an alert; hidden until a conversion is refused · required: yes

# 2 Tables

The page has no table.

# 3 Visibility states

Which parts are hidden until something happens, and what makes each appear.
A wireframe of only the opening screen documents a fraction of the app, so each state below was **opened** before it was written down.

| State | What it shows | What makes it appear | Reached in the scan by |
|-------|---------------|----------------------|------------------------|
| Opening | the form, with Length, `1`, millimetre to centimetre; no result and no message | opening the page | opening `/` |
| Result | the result line, and no message | Convert, with a value the app converts | `1`, metre to foot, Convert: `1 m = 3.28083989501 ft`; then Temperature, `100`, Celsius to Fahrenheit: `100 °C = 212 °F` |
| Refused | the message, and no result; a result shown before is hidden | Convert, with a value the app refuses | Temperature, `-300`, Celsius to Fahrenheit, Convert, after the `100 °C = 212 °F` result; also `abc`, which showed `Type a number to convert.` |
| Swapped | From and To exchanged, and the result or the message for the swapped units | Swap | metre to foot, Convert, then Swap: From `foot (ft)`, To `metre (m)`, `1 ft = 0.3048 m`; Temperature, `-300`, Fahrenheit to Celsius, Swap: Celsius to Fahrenheit and the message `-300 °C is below absolute zero (-273.15 °C), so it is not a temperature.`, the result hidden |
| Quantity changed | the form with the units of the new quantity; the result and the message hidden | choosing a different Quantity | choosing Temperature after the metre to foot result |

# 4 Other pages

- `/healthz` — a JSON object: `ok`, `title`, `host`, `port`, `python`, `pythonVersion` and `assembledAt`, the values the app found when it started.
- Any other path, for example `/nothing-here` — a JSON body `{"ok":false,"error":"not_found","message":"Not found."}` with status 404, and no page.

# 5 What the page must not contain

- Nothing loaded from outside the app's own origin — no CDN script, no remote stylesheet, no web font, no tracking pixel.
- No unit or factor written into the page itself: the lists are filled from the app's own list of units when the page opens, so a unit the page offers is always one the app converts.
- No number in the message area: a refused conversion shows words only, so that it cannot be read as a value.

# 6 Defects

What the scan found that the page should not do, or does wrongly.
A request that the browser makes by itself, as for `/favicon.ico`, is not a defect of the page; a console error that the page's own script causes is.
An element that shows a wrong value is still an element: it is listed in 1 **and** here, and the same defect is written into the design document's Defects.
Any other defect stays in this table only.

The scan found no defect: the one console error was the 404 of the browser's own request for `/favicon.ico`.
