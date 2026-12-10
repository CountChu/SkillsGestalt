# TaskBoard1621 - Wireframe

- **App**: TaskBoard1621
- **Page**: `/`, served by `public/index.html` with `public/page.js` and `public/app.css`
- **Scanned**: 2026-12-03 10:16, in Chromium through playwright-cli 0.1.7, at 1280 by 720
- **Authority**: any page disagreeing with this inventory is what changes.

# 1 Page structure

Top to bottom, one bullet per element, each tagged with its kind — `[Panel]`, `[Heading]`, `[Text]`, `[Button]`, `[Select]`, `[Input]`, `[Table]`, `[Link]`, `[Status]` — and carrying the label a user actually sees, never the element's id.
Indent to show containment.

- `[Panel]` main — the whole page, one column
  - `[Heading]` TaskBoard1621 — the name of the app · required: yes
  - `[Text]` `每個 task 一列：編號、標題與狀態。` — says what the table shows · required: yes
  - `[Status]` the message of a refusal, for example "The task summary file cannot be read." — says why no table is shown · required: yes, hidden until a refusal
  - `[Text]` the counts of each status, one item for each status, for example `✅ 完成：277` — the number of the tasks of each status, for all the tasks whatever the filter · required: yes, hidden until the rows arrive
  - `[Select]` Status — `全部`, then one option for each status of the rows, for example `⬜ 尚未開始`; a choice shows only the rows of that status · required: yes, hidden until the rows arrive
  - `[Table]` the tasks — one row for each task of the table of all the tasks · required: yes, hidden until the rows arrive
  - `[Text]` `共 295 個 task。` — the number of the rows shown; with a status selected, `顯示 12 個，共 295 個 task。` · required: yes, hidden until the rows arrive

# 2 Tables

Every table as a table of its own columns, in the order the page shows them.

## 2.1 The tasks

| # | Column as shown | Holds | Empty when |
|---|-----------------|-------|------------|
| 1 | Task | the number of the task, for example `212` or `162.1`, with no tree mark | never |
| 2 | Title | the title of the task as the task summary gives it | the task summary gives no title |
| 3 | Status | the status icon and its name, for example `✅ 完成` or `⬜ 尚未開始` | never; an unknown icon shows its text and `未知` |

# 3 Visibility states

Which parts are hidden until something happens, and what makes each appear.
A wireframe of only the opening screen documents a fraction of the app, so each state below was **opened** before it was written down.

| State | What it shows | What makes it appear | Reached in the scan by |
|-------|---------------|----------------------|------------------------|
| Rows | the counts of each status, the select Status at `全部`, the table with 295 rows, and the line `共 295 個 task。`; the message stays hidden | the answer of `./api/tasks` has `ok: true` | opening `/` on the app dir; saved as `open.yaml` |
| Filtered | only the rows of the selected status, and the line `顯示 5 個，共 295 個 task。`; the counts do not change | a status selected in Status | selecting `⊘ 取消`: 5 rows; saved as `filtered.yaml` |
| Refusal | the message `The task summary file cannot be read.`; the table, the select and the count stay hidden, and an empty list of counts shows | the answer of `./api/tasks` has `ok: false`, or the request gets no answer | opening `/` on a copy whose `summaryFile` names no file |

# 4 Other pages

Every page that is not the main one — including the ones nobody clicks to: an error body, an empty view, `/healthz`.
Each with what it carries.

- `/healthz` — JSON: `ok`, `title`, `host`, `port`, `python`, `pythonVersion`, `summaryFile`, `summaryFound`, `assembledAt`.
- Any other path — JSON `{"ok":false,"error":"not_found","message":"Not found."}` with status 404.
- `POST /api/tasks` — JSON `{"ok":false,"error":"method","message":"Use GET."}` with status 405.

# 5 What the page must not contain

- Nothing loaded from outside the app's own origin — no CDN script, no remote stylesheet, no web font, no tracking pixel.
- No control but the select Status: the page only shows the tasks, so it has no button, no input and no link, and it changes no task.

# 6 Defects

What the scan found that the page should not do, or does wrongly.
A request that the browser makes by itself, as for `/favicon.ico`, is not a defect of the page; a console error that the page's own script causes is.

| Defect | Where | Observed | Which document must change |
|--------|-------|----------|----------------------------|
| the empty list of counts is shown before the rows arrive and after a refusal | the counts of each status | in the Refusal state the list is on the page with no item: `#statusCounts { display: flex }` overrides its `hidden` attribute | the RSDC records it in its Defects; the page changes, not this inventory |
