# AppDock - Wireframe

- **App**: AppDock
- **Page**: `/` of the control port, the overview page, and `/` of each dock port, the dock page; both rendered by `app.js`, with `public/app.css`
- **Scanned**: 2026-12-01 16:45, in HeadlessChrome 158, at 1280 by 720
- **Authority**: any page disagreeing with this inventory is what changes.

# 1 Page structure

Top to bottom, one bullet per element, each tagged with its kind — `[Panel]`, `[Heading]`, `[Text]`, `[Button]`, `[Select]`, `[Input]`, `[Table]`, `[Link]`, `[Status]` — and carrying the label a user actually sees, never the element's id.
Indent to show containment.

- `[Panel]` the overview page — the one card, centred on a grey background, on the control port
  - `[Heading]` AppDock — the `title` of the app config · required: yes
  - `[Text]` `4 dock(s) from 2 Forge(s).` — the number of the open and closed docks, and of the registered Forges · required: yes
  - `[Table]` the docks — one row for each dock, in name order; shown only when a Forge is registered · required: yes
    - `[Link]` the port of each dock, for example `9101` — opens `http://127.0.0.1:<port>/`, the dock page · required: yes
    - `[Status]` `up` in green, or the error of the dock in red, for example `port 9103 is in use by a different program` · required: yes
    - `[Status]` `1 app(s) not mounted: /gone - no app.js in <appDir>` in red, on a line of its own below `up` — only when a mount of the dock is not mounted · required: yes
  - `[Text]` `No Forge is registered. A Forge registers its docks and apps with POST ./api/forges/<forge>.` — in grey, in place of the table, only when no Forge is registered · required: yes
- `[Panel]` the dock page — the one card, centred, on each dock port
  - `[Heading]` the title of the dock, for example `Home` — the title that the first Forge by name gives · required: yes
  - `[Text]` `Pick an app.` — in grey, below the heading · required: yes
  - `[Panel]` the buttons — one button for each app of the dock, in the order of the Forge names and then the app names, wrapping into rows · required: yes
    - `[Button]` one for each app, a blue card that is a link — four lines, top to bottom: the label in bold, for example `Hello A`; the address in monospace, for example `/hello-a/` or `https://example.org/`; the note, only when the app has one, for example `the first fixture`; and the Forge that registered it, small, for example `ProbeA` · required: yes
  - `[Text]` `No app is in this dock.` — in grey, in place of the buttons, only when the dock has no app · required: yes

# 2 Tables

Every table as a table of its own columns, in the order the page shows them.

## 2.1 Docks, on the overview page

| # | Column as shown | Holds | Empty when |
|---|-----------------|-------|------------|
| 1 | Dock | the name of the dock, for example `home` | never |
| 2 | Title | the title of the dock, for example `Home` | never |
| 3 | Port | the port of the dock, as a link to the dock page | never |
| 4 | Status | `up`, or the error of the dock; below it, the mounts that are not mounted | never |
| 5 | Forges | the Forges of the dock, separated by `, `, for example `ProbeA, ProbeB` | never |
| 6 | Apps | the number of the apps of the dock, links and mounts together | never; `0` for a dock with no app |

# 3 Visibility states

Which parts are hidden until something happens, and what makes each appear.
A wireframe of only the opening screen documents a fraction of the app, so each state below was **opened** before it was written down.

| State | What it shows | What makes it appear | Reached in the scan by |
|-------|---------------|----------------------|------------------------|
| No Forge | on the overview page, `0 dock(s) from 0 Forge(s).` and the grey line `No Forge is registered. …`; no table | an empty registry, or the removal of the last Forge | opening `/` of the control port before any registration |
| Docks | on the overview page, the table of the docks | a registered Forge | registering two test Forges with four docks, `home` 9101, `lab` 9102, `busy` 9103 and `spare` 9104, then opening `/` of the control port: `4 dock(s) from 2 Forge(s).` |
| Dock not open | in the row of the dock, the error in red in place of `up`, for example `port 9103 is in use by a different program`; the port link opens nothing | a different program on the port of the dock | a different program listening on 9103 before the registration of the dock `busy` |
| Mount not mounted | in the Status of the dock, `1 app(s) not mounted: /gone - no app.js in <appDir>` in red below `up`; on the dock page, the button of the app looks as each other button | a mount whose `appDir` has no `app.js`, or whose `createApp` fails | registering the app `gone` in the dock `lab` with a directory that does not exist |
| Note on a button | a third line on the button, with the note | an app with a `note` | the app `Hello A` with the note `the first fixture` on the dock page of `home` |
| Empty dock | on the dock page, `No app is in this dock.` in place of the buttons | a dock with no app | the dock `spare`, registered with no app, at `http://127.0.0.1:9104/` |
| Mounted app opened | the page of the mounted app at its path, below the dock port | choosing the button of a mount | choosing `Hello C` on the dock page of `lab`: `http://127.0.0.1:9102/hello-c/?x=1` answered `{"app":"hello-c","mountedAt":"/hello-c","path":"/?x=1"}` |

# 4 Other pages

- The page of a mount that is not mounted, for example `/gone/` on its dock port — plain text with status 503: `Gone is not mounted.`, the error, and `Looked in <appDir> for app.js.`
- The path of a mount with no last `/`, for example `/hello-a?q=2` — status 308 to `/hello-a/?q=2`, with no page.
- Any other path of a dock port, for example `/nothing` — plain text `not found` with status 404.
- Any other path of the control port — plain text `not found` with status 404.
- `/healthz` of the control port — a JSON object: `ok`, `title`, `port`, `registry`, `python` with `cmd` and `version`, `assembledAt`, `forges` and `docks`.
- `/healthz` of a dock port — a JSON object: `ok`, `dock`, `title`, `port`, `forges`, `apps`, the number of the apps, and `mounts`, each with `prefix`, `app`, `forge`, `ok` and `error`.
- `/api/forges` of the control port — the JSON object of the registration routes: `ok`, `forges` and `docks`.

# 5 What the page must not contain

- Nothing loaded from outside the app's own origin — no CDN script, no remote stylesheet, no web font, no tracking pixel.
- No script: both pages are markup and one style sheet, and they change only when they are opened again.
- No control that registers, changes or removes a Forge: only a Forge does that, through the registration routes, because a registration makes the app load code.
- No button for an app of a different dock: each dock page shows only the apps of its own dock.

# 6 Defects

What the scan found that the page should not do, or does wrongly.
A request that the browser makes by itself, as for `/favicon.ico`, is not a defect of the page; a console error that the page's own script causes is.
An element that shows a wrong value is still an element: it is listed in 1 **and** here, and the same defect is written into the design document's Defects.
Any other defect stays in this table only.

| Defect | Where | Observed | Which document must change |
|--------|-------|----------|----------------------------|
| The button of a mount that is not mounted looks as each other button, and gives only an error page | the dock page, the button `Gone` | the button showed `Gone`, `/gone/` and `ProbeB` with the same blue style as `Hello C`; choosing it showed the 503 text `Gone is not mounted.` | this one or the page: decide whether the dock page marks such a button; the design document already says that only the overview page shows the cause |
