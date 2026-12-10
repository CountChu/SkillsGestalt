# DodoCtl — Wireframe

The element inventory of the DodoCtl page, read off the running page in a browser rather than written from the markup.

Scanned 2026-10-07 in the desktop app's browser pane, from the live DOM after the page's script had run.
The page became a tree that afternoon and lost its file switcher that evening; every state below was reached again after the second change, before it was written down.
Later that night the status moved behind Run and a passing run began to carry its `Pass` down.
The rows, the run states and the two new states (N, O) were reached again for that, on a smaller probe file.
The states with no status in them — the expansions, not offered, cycle — stand as the evening scan read them.
Last that night, a run began to update what lies below it as it goes, from progress the server now reports.
The run states, the targets below a run and states N, O and P were reached again for that, on a probe file of tasks that depend on one another, sleep, fail midway and call `doit` on a second file.
The scan before all of these, of the card list, was taken on 2026-09-16 in headless Chromium.

On 2026-12-04 the app became DodoCtl, assembled in each workspace under its own name, and the page began to take its file from its address again.
The heading and states A, B and C were read again on InvForgeCtl, mounted at `/inv-forge-ctl/` in AppDock: `?file=..%2FInv%2Ftask.py` gave `InvForgeCtl — task.py` and that file's tree.
Below, `{title}` is the `title` of the app config: `InvForgeCtl` there.
Later that night a task began to be held back by its prerequisites; the Run anyway button, the `Blocked` status and states Q and R were read on a probe app on a spare port, whose probe file has tasks that require one another.

## How each state was reached

- **The listed tree, Expand all and Collapse all on the real files** — a probe host on a spare port configured with the workspace's own `dodo.py` and `task.py`.
  On it the tree was only listed and expanded; nothing was run.
- **Everything that runs, and the file parameter** — the same code on another spare port, configured only with probe dodo files written for the scan; and an Express host mounting the same handler under `/ctl/`.
- No task of this workspace was started.
  Every one of them does real work — crawls, reports, dashboard uploads — and `task_test` opens an application and runs eight pytest suites.
- The probe dodo files carry tasks whose one action is all they do — a command, a failing one, a callable, one that waits for input, one that prints markup — beside one with two actions, one with a dependency and one action, and one whose one action calls `doit` on a second probe file.
  Others sleep, mix actions of every kind, depend on a task the configuration does not offer, call `doit` for two tasks at once and on an unconfigured file, and depend on each other.
  Each verdict is produced by a real run rather than asserted.
- The run states were read by a script in the page that waited for the status to settle, because a dump taken at once races the stream.
- A refused request cannot be reached from the page's own controls, which build only valid requests.
  It was reached by calling the page's run path with an index the server refuses.

## 1 Page frame

- **[Page]** `body` — one column, no wrapper element, content flowing from the heading down.
- **[Text]** `h1` — the heading.
  Static text `DodoCtl` until the script rewrites it.
  See 2.
- **[Panel]** `div.tree-tools#treeTools` — two buttons above the tree, both `disabled` until the tree is drawn:
  - **[Button]** `button#expandAll` — `Expand all`.
  - **[Button]** `button#collapseAll` — `Collapse all`.
- **[Panel]** `div.task-tree#taskTree` — the tree.
  Holds the text `Loading tasks...` before the first response, then one `ul.tree` of top-level nodes.
  See 3.

## 2 Heading

- **[Text]** `h1` — rewritten to `{title} — {basename}` from the configured file the address names, or else the first configured file: `InvForgeCtl — day.py`, not `InvForgeCtl — ../Inv/day.py`.
  The page's `title` becomes `{title}` at the same time.
- The page has no file switcher and no link at all.
  Another configured file shows only where the tree contains one of its tasks, as that node's file prefix (3).

## 3 Tree node

- **[List]** `ul.tree` — one level of the tree.
  A nested `ul.tree` is indented and carries a guide line down its left edge.
  Built at runtime; the markup declares none.
- **[Panel]** `li.tree-node` — one node, classed `node-task` or `node-action`; also `node-muted` on a task leaf that cannot run, and `node-sole` on an action that is its task's only child and cannot open.
  Its children, in order: `div.node-row`; then, on a node that can run, `div.output-area` and `div.input-row`; then, on a node that can open, `ul.tree`, `hidden` while the node is shut.
- **[Button]** `button.toggle` — `▸` shut, `▾` open, carrying `aria-expanded`.
  Only on a node that can open; any other node has `span.toggle-spacer` in its place, so the labels line up.
- **[Text]** `span.node-label` — what the node is:
  - **[Text]** `span.node-badge` — `dep`, on a dependency.
  - **[Text]** `span.node-file` — `{basename} ›`, on a task from a file other than the page's, e.g. `sub.py ›`.
  - **[Text]** `span.node-name` — a task's name with its `task_` prefix stripped.
  - **[Text]** `span.action-index` — an action's position in its task, counted from 1.
  - **[Text]** `span.action-text` — the action: with `action-cmd`, the command as written; with `action-python`, the callable's name followed by `()`.
    Cut short with an ellipsis when it does not fit; its `title` carries the whole text.
  - **[Text]** `span.node-note` — `not offered` or `cycle`, on a leaf that cannot run.
- **[Button]** `button.btn-run` — `Run`.
  `disabled` while its run target is running.
- **[Text]** `div.task-status` — the verdict, directly after Run.
  See 5.
- **[Button]** `button.btn-force` — `Run anyway`, on a task node only, directly after the status.
  `hidden` except while its run target is `Blocked`; it starts the run that the prerequisites held back.
- **[Button]** `button.output-toggle` — `Log`.
  Toggles that node's log open and shut.
- **[Panel]** `div.output-area` — the log, hidden until it carries `visible`.
  See 4.
- **[Panel]** `div.input-row` — hidden until it carries `visible`.
  Shown for the whole of a run, on every node of the run target that started it, not only when a task asks for input.
  Never shown on a target below a run, whose input goes through the node the run was started from.
- **[Input]** the input row's `input` — placeholder `Press Enter to send input...`.
  Enter sends, and the field is cleared.
- **[Button]** the input row's own button — `Send`.
  Same effect as Enter.

Each kind of node, element by element:

| Node | Row | Opens to | Run starts |
|---|---|---|---|
| top-level task | toggle, name, Run, status, Run anyway when `Blocked`, Log | its dependencies, then its actions | the whole task |
| dependency | toggle, `dep`, file prefix when from another file, name, Run, status, Run anyway when `Blocked`, Log | the same | the whole task, in its own file |
| invoked task | toggle, file prefix when from another file, name, Run, status, Run anyway when `Blocked`, Log | the same | the whole task, in its own file |
| action | toggle when it is a `doit` call, else spacer; index, text, Run, status, Log | the tasks that call names | that one action |
| sole action | spacer, index, text — nothing else | — | — (its task's Run starts it) |
| not offered | spacer, `dep` or file prefix, name, `not offered` | — | — |
| cycle | spacer, `dep` or file prefix, name, `cycle` | — | — |

A row reads, left to right: the toggle or spacer, the label, then Run, the status and Log.
The label takes the width that is left, so Run, the status and Log stand in the same three columns at every depth.
A task with neither dependencies nor actions has a spacer instead of a toggle.
A *sole action* is an action that is its task's only child and cannot open: `li.node-sole` holds `div.node-row` alone, with no log and no input row.
An action beside a dependency, or one that opens, is an ordinary action row.

## 4 Log panel

- Standard output is appended as plain escaped text.
- Standard error is appended inside `span.stderr`, so it is distinguishable from standard output.
- An annotation is appended on a `DatabaseException`, naming the colliding database file.
- A refused request, or a stream that ends without `done`, appends its reason inside `span.stderr`.
- A run refused for its prerequisites appends, inside `span.stderr`, `Not run - a prerequisite is not met:`, one line per prerequisite — its file when it is not the node's own, its task and its reason, e.g. `  slow did not finish - the app stopped while it ran, from 2026-12-04 22:09` — and `Run anyway runs it regardless.`
- The panel is cleared at the start of each run and stays as it is after the run ends.
- Every node of one run target carries the same log.
  Run opens only the log of the node clicked.
- A run target below a run is emptied when that run starts.
  From then on it carries one line naming the run, which changes as the run reaches it: `Running as part of {run}; …`, `Pass — ran as part of {run}; …` or `Fail — failed as part of {run}; …`, each ending `its log holds the output.` Here `{run}` is the task's name, with ` action {n}` for an action and the file prefix when the task is from another file — e.g. `failed as part of solo action 1`.

## 5 Status states

| Status | Class | Text | Reached when |
|---|---|---|---|
| idle | `status-idle` | `—` | the node has been drawn and its run target never run, or a run above it has started and not reached it — or never reached it before failing |
| running | `status-running` | `Running` | Run was clicked on any node of the run target and no `done` frame has arrived, or a run above it has reached it |
| pass | `status-pass` | `Pass` | `done` arrived with exit code 0, or a run above it reported it passed, or passed itself |
| fail | `status-fail` | `Fail` | `done` arrived with a non-zero code, the request was refused, or the stream ended without `done`; or a run above it reported it failed |
| blocked | `status-blocked` | `Blocked` | the run of a whole task was refused because a prerequisite is not met (`409`) |

A status belongs to a run target, not to a node: every node of one target shows the same one.
A sole action has none; its task's status is the one that moves.

## 6 Page states

| State | `h1` | `#treeTools` | `#taskTree` |
|---|---|---|---|
| A loading | `DodoCtl` | both `disabled` | text `Loading tasks...` |
| B listed | `{title} — dodo.py` | enabled | 21 top-level task nodes, each open one level, every status idle; the actions of `init`, `d_0`, `d_9` and `d_10_2` drawn as sole actions |
| C file parameter | `{title} — task.py` for `?file=..%2FInv%2Ftask.py`; `{title} — {first}` for `nope.py` | enabled | the tree of the file `?file=` names when it is configured, else the tree of the first file; only that file's list requested |
| D dependency open | unchanged | unchanged | a `dep` node's toggle `▾`, its own dependencies and actions beneath it — `dep ok`'s one action a sole action |
| E invoked task open | unchanged | unchanged | an action's toggle `▾`; beneath it the tasks its `doit` call names, e.g. `task.py › crawl_1`, or both of `doit -f sub.py child child2`; that file's list requested only now |
| F not offered | unchanged | unchanged | a muted leaf: `dep` `hidden` `not offered`, or `unlisted.py ›` `ghost` `not offered`, with `unlisted.py` never requested |
| G cycle | unchanged | unchanged | `cyc_a` › `dep` `cyc_b` › `dep` `cyc_a` `cycle` |
| H all expanded | unchanged | unchanged | every toggle `▾` — 52 nodes on the probe file, 203 on the real `dodo.py`, 14 of them sole actions — and no run request made |
| I all collapsed | unchanged | unchanged | every toggle `▸`, only the top-level rows visible; every status as it was |
| J log open | unchanged | unchanged | one node's `output-area` carries `visible` |
| K running | unchanged | unchanged | every node of the run target `Running`, its Run `disabled`, its input row `visible`; only the clicked node's log open |
| L settled | unchanged | unchanged | those nodes `Pass` or `Fail`, Run enabled, input rows hidden, every log as it was; a task whose action is sole settles on its own row, and the sole row stays as drawn |
| M action run alone | unchanged | unchanged | an action node `Pass` or `Fail`, its log carrying only that action's output; its task's node still idle |
| N followed from above | unchanged | unchanged | each run target below a run in flight shows `Running` as the run reaches it and `Pass` or `Fail` as it ends, with Run `disabled` while it runs and no input row. Running `b`: at 600 ms its `dep a` and the top-level `a` were `Running`, `a`'s first action `Pass`, its `sleep 1` `Running` and its third `—`; at the end `a` and its actions were `Pass`, `b`'s first action `Pass` and its second `Fail — failed as part of b; …`. The node above an action run alone stays as it was |
| O reset below | unchanged | unchanged | when a run starts, every run target below it shows `—` with an empty log, except one running on its own, which stays `Running`. A run that ends `Fail` keeps what it reported, and leaves `—` what it never reached |
| P invoked task follows | unchanged | unchanged | a task an action invokes through a nested `doit` call shows `Running` while that action runs, and `Pass` with everything below it once the action passes: `sub.py › child`, drawn while `c`'s second action ran, came up `Running` with its own actions `—`, then all turned `Pass`. When the action fails, a task it invokes alone shows `Fail` (`solo` › `boom`), and several go back to `—` (`multi` › `child`, `boom`) |
| Q blocked | unchanged | unchanged | every node of the run target `Blocked`, Run enabled, `Run anyway` shown, input rows hidden; the clicked node's log open with the reasons: `after_slow` gave `slow did not finish - the app stopped while it ran, from 2026-12-04 22:09` |
| R run anyway | unchanged | unchanged | from Q, Run anyway gives K and then L, and `Run anyway` is hidden again: `after_slow` came up `Pass` with `.  after_slow` in its log |

- States J to R apply per run target: one target running leaves every other node idle and untouched, apart from the targets below it (N, O, P).
- Counts in B are what the configuration offers, not what the dodo file defines.
- Served under `/ctl/` by an Express host, the page draws the same tree, a `file` parameter changing nothing there either, and every request goes through the prefix: `/ctl/api/dodo-files`, `/ctl/api/tasks?…`, `/ctl/api/run/…`.
- State A was read from the served page parsed without running its script, because it lasts only until the first response.

## 7 What the scan found

- The page has no link left.
  The file switcher is gone, and a `file` query parameter that is not configured draws the first file's tree, so the heading can no longer name a refused file.
  Since 2026-12-04 a configured one draws its own tree.
  Design 2.10 records that defect as gone.
- On the real files, 14 rows are sole actions once everything is open: those of `init`, `d_0`, `d_9` and `d_10_2`, and of `task.py`'s `crawl_1`, `crawl_3`, `crawl_4`, `crawl_5` and `upload_dashboard`.
  `d_3_2`'s one action opens to `task.py › trade_hist`, so it keeps its Run.
- **Defect — the input row is shown for every run**, on every node of its run target.
  Nothing distinguishes a task that reads stdin from one that does not, so every run shows a field most tasks will never read.
  Design 2.10 records it.
- The dead `EventSource` the 2026-09-16 scan found is gone; the run path issues only the `POST` that streams the run.
- A node an expansion draws while its run target runs comes up `Running`, with Run `disabled` and its input row visible.
  It was seen with `slow` drawn under `parent › doit -f sub.py child child2 › sub.py › child2 › doit -f dodo.py slow` while the top-level `slow` ran.
  Its log is not opened, and it carries the same content.
- Task output reaches the log escaped.
  A probe action printing `<b>bold</b> & <img src=x onerror=alert(1)>` showed as that text, with no `b` or `img` element in the log, in the stored copy a later node is drawn from, or in the action's own text, and no alert fired.
- The Run buttons of a running target are the only controls that become disabled.
  Every other node stays fully operable, Expand all and Collapse all included, and expanding changes no status.
- A run fetches the task lists of the files below it as soon as it starts, to work out what it covers.
  Running `calls` requested `sub.py`'s list before anything had been expanded.
  This is listing, the same request an expansion makes.
- A `Pass` carried down replaces a target's own log.
  `slow`'s first action, run on its own while `slow` itself ran, was left `Running`.
  It finished first, so `slow`'s `Pass` then gave it the one-line note in place of its own output.
- Progress arrives as the run goes.
  In `b`'s run, `a`'s `sleep 1` showed `Running` on both of `a`'s nodes from the moment it started until it passed about a second later, while `b`'s own row carried the only input row.
- A task reached through a nested `doit` call shows only `Running`, then its action's verdict.
  Its own actions stay `—` until that action passes, because the nested process reports nothing.
