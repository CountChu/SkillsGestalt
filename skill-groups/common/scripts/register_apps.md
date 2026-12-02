# Register Apps Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-27`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-27`  `d1d54608901b`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: app, AppDock, body, button, conflict, control port, digit, dock, Forge, letter, mapping, mount, port, register, registration, rule doc, rule script.

These rules tell how `register_apps.py` registers the docks and the apps of a Forge in AppDock.
`register_apps.py` is the rule script of these rules, and this file is its rule doc.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_register_apps.py`: it examines the script against the examples of this file.

AppDock is one program that runs many docks.
A dock is a port with a page of buttons, one button for each app of the dock.
AppDock does not know the Forges of a computer.
Each Forge sends its docks and its apps to the control port of AppDock, and AppDock keeps them until that Forge registers again.

A Forge writes `docks:` and `apps:` in its `config.shared.yaml`, and `gen_config.py` writes them into `config.yaml`:

```yaml
docks:
  home:
    title: Home
    port: 8791
apps:
  ctl:
    dock: home
    label: Ctl
    href: /ctl/
    appDir: apps/Ctl
    note: the control page
  wiki:
    dock: home
    label: Wiki
    href: https://example.org/
```

Run the script from the root of the Forge after each change to `docks:` or `apps:`:

```bash
python skill-groups/common/scripts/register_apps.py
```

`--forge` gives the name of the Forge, and `--url` gives the control port of AppDock.
`--remove` removes the registration, and with `--dry-run` the script does not send.

Each rule gives a number, the rule, its cause, its exceptions, its result and examples.
When the script stops, it gives the number of the rule and how to continue.
Each result is FAIL: the script does not send, or AppDock keeps the last registration that it accepted.

## 1. The Name of the Forge Is a Name

- **Rule**: The name of the Forge has only letters, digits, `_`, `.` and `-`, and it starts with a letter or a digit.
  It has a maximum of 64 characters.
  When you do not give `--forge`, the name is the name of the root directory.
- **Cause**: The name goes into the path of the request, and AppDock keeps the registration with that name.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: The root is `InvestForge/`, and the name is `InvestForge`.
- **Incorrect**: `--forge ../etc`.
- **The message**: `[FAIL] rule 1: the Forge name '../etc' is not a name - letters, digits, _ . - only, up to 64 characters: give a different name with --forge`.

## 2. config.yaml Has docks: and apps:

- **Rule**: The root of the Forge has `config.yaml`, and it has a `docks:` mapping and an `apps:` mapping.
  Each mapping has one or more entries.
- **Cause**: The script sends the docks and the apps of the Forge, and `config.yaml` is where they are.
- **Exceptions**: `--remove` does not read `config.yaml`.
- **Result**: FAIL.
- **Correct**: `config.yaml` has the `docks:` and the `apps:` of the example above.
- **Incorrect**: `config.shared.yaml` has `docks:` but no `apps:`.
- **The message**: `[FAIL] rule 2: config.yaml has no apps: - write them in config.shared.yaml, and run gen_config.py`.

## 3. Each Dock and Each App Has the Correct Shape

- **Rule**: Each dock has a `title` and a `port` from 1 to 65535.
  Each app has a `dock` of `docks:`, a `label` and an `href`, and it can have an `appDir` and a `note`.
  The script makes each `appDir` an absolute path from the root, and that directory has an `app.js`.
  A dock or an app has no other key.
- **Cause**: AppDock mounts an app from the `app.js` in its `appDir`, at the path of its `href`.
  An app with no `appDir` is only a button with a link.
  When the script finds an error before it sends, you correct it in the Forge, and AppDock keeps the last registration that it accepted.
- **Exceptions**: `--dry-run` examines the shape and shows the body, but it does not send the body.
- **Result**: FAIL, with each problem on its own line.
- **Correct**: The app `ctl` has `appDir: apps/Ctl`, and `apps/Ctl/app.js` is there.
- **Incorrect**: The dock `home` has `port: high`, and the app `wiki` has `dock: lab`.
- **The message**: `[FAIL] rule 3: config.yaml has docks or apps of the wrong shape:`, then a line for each problem, for example `  dock home has no port from 1 to 65535`.

## 4. AppDock Answers

- **Rule**: AppDock answers at the control port that `--url` gives.
  When you do not give `--url`, the control port is `http://127.0.0.1:8780`.
- **Cause**: The registration is a request to AppDock, and AppDock does not run on each computer at all times.
- **Exceptions**: With `--dry-run`, the script does not send.
- **Result**: FAIL.
- **Correct**: AppDock runs, and the script prints a line for each dock.
- **Incorrect**: AppDock does not run.
- **The message**: `[FAIL] rule 4: AppDock does not answer at http://127.0.0.1:8780/api/forges/InvestForge - [Errno 61] Connection refused: start AppDock, or give its control port with --url`.

## 5. AppDock Accepts the Registration

- **Rule**: AppDock accepts the registration.
  AppDock does not accept a registration when the shape is not correct, and when it has a conflict with a registration of a different Forge.
  These are the conflicts:
  - One `appDir` is in two docks.
  - Two apps of one dock have the same mount path.
  - One dock has two ports.
  - Two docks have one port.
- **Cause**: AppDock knows all the Forges of the computer, and the script knows only one Forge.
  Thus, AppDock finds the conflicts, and the script prints each problem and each conflict as AppDock gives it.
- **Exceptions**: None.
- **Result**: FAIL, and AppDock keeps the last registration of the Forge that it accepted.
- **Correct**: The two Forges give the same port to the dock `home`.
- **Incorrect**: The Forge `InvestForge` gives the port 8791 to the dock `home`, and the Forge `BiosForge` gives the port 3100 to it.
- **The message**: `[FAIL] rule 5: AppDock refused the request with 409:`, then a line for each conflict, for example `  dock port: dock home has port 3100 in Forge BiosForge, and port 8791 in Forge InvestForge`.
