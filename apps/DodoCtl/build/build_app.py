"""Assemble a DodoCtl app directory from the app dir apps/DodoCtl of SkillsGestalt.

The source of record is apps/DodoCtl, the parent of this build/ directory, which the skill
imp-app develops. The app directory of a workspace is a build product: this
script copies the components over it and writes ``app.config.json`` from the ``dodoCtl``
block of the workspace's ``config.yaml``, which gen_config.py makes from
``config.shared.yaml``. Each workspace names its own app there (InvForgeCtl, InvTradeCtl). Anything edited in the app directory is lost the next time this runs,
which is the point - there is exactly one editable copy of every file.

The app uses only the Node and Python standard libraries: it needs no `npm install`.

TWO KEYS OF AN OLDER dodoCtl BLOCK STILL WORK, so a workspace need not change its block:

  serverPort      the older name of port; written into app.config.json as port.
  python          when the block does not give it, the Python of the workspace's .venv,
                  relative to the app dir, as the app found it before it had this key.

TWO DIRECTORIES ARE NEVER TOUCHED:

  .doit-db/       the app's own run state, one database file per task.
                  Destroying it mid-run makes a task die with a database error that looks
                  like a bug in the app.
  node_modules/   the result of `npm install` for an older DodoCtl, which needed Express.
                  The app no longer reads it; this script says so, and the workspace
                  deletes it.

Neither is source, and neither is a build product. The workspace root is the directory
--workspace names, or else the nearest directory, from the current directory up, whose
config.yaml has skillGroups.
"""

import argparse
import json
import os
import shutil
import sys

import yaml

SOURCE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP_NAME = "DodoCtl"
CONFIG_KEY = "dodoCtl"

# component -> where it lands in the app dir of the workspace.
COMPONENTS = [
    ("server.js", "server.js"),
    ("app.js", "app.js"),          # the mountable handler, at the root beside server.js
    ("start.cmd", "start.cmd"),
    ("README.txt", "README.txt"),
    (".gitignore", ".gitignore"),
    ("public", "public"),
]

# Never written, never deleted, never descended into. See the module docstring.
UNTOUCHABLE = ("node_modules", ".doit-db")

# Written into the app dir and owned by this script rather than copied from a component.
APP_CONFIG_NAME = "app.config.json"

# Keys the app reads that must be present under dodoCtl.config, after normalize_config. A key
# here the dodoCtl block does not carry is a config that has drifted from the design, not a default to invent.
REQUIRED_CONFIG_KEYS = ("title", "port", "doDoFiles")

# Files an earlier layout of the app dir had and this one does not. Removed at assembly so
# the folder never carries two configs that could disagree.
STALE = ("config.yaml", "package.json", "package-lock.json")

# Left behind by the OS; pruned so the assembled folder is only what the components say.
PRUNE_NAMES = {".DS_Store", "__pycache__"}


def find_workspace():
    """The nearest directory, from the current directory up, whose config.yaml has skillGroups.

    That is the root of the workspace the skill runs in. It is never found from the location
    of this file, because a workspace can use this skill group from a different workspace.
    """
    here = os.getcwd()
    d = here
    while True:
        path = os.path.join(d, "config.yaml")
        if os.path.isfile(path):
            try:
                with open(path, encoding="utf-8") as fh:
                    doc = yaml.safe_load(fh)
            except (OSError, UnicodeDecodeError, yaml.YAMLError):
                doc = None
            if isinstance(doc, dict) and isinstance(doc.get("skillGroups"), dict):
                return d
        parent = os.path.dirname(d)
        if parent == d:
            sys.exit("no config.yaml with skillGroups in %s or in a directory above it - "
                     "run from the workspace, or pass --workspace" % here)
        d = parent


def load_skill_config(workspace):
    """The dodoCtl block of the workspace's config.yaml: appDir, and config for the app."""
    path = os.path.join(workspace, "config.yaml")
    if not os.path.isfile(path):
        sys.exit("no config.yaml at %s" % path)
    with open(path, encoding="utf-8") as fh:
        cfg = yaml.safe_load(fh) or {}
    app = cfg.get(CONFIG_KEY)
    if not isinstance(app, dict):
        sys.exit("%s has no top-level '%s' mapping - add it to config.shared.yaml and run "
                 "gen_config.py" % (path, CONFIG_KEY))
    if not isinstance(app.get("appDir"), str) or not app["appDir"]:
        sys.exit("'%s.appDir' is missing - build_app.py would not know where to build" % CONFIG_KEY)
    if not isinstance(app.get("config"), dict):
        sys.exit("'%s.config' is missing - nothing would reach the app" % CONFIG_KEY)
    return app


def normalize_config(app_config, workspace, app_dir):
    """The config the app reads, from a dodoCtl.config that may use the older keys."""
    config = dict(app_config)
    if "serverPort" in config:
        if "port" in config:
            sys.exit("%s.config gives both port and serverPort - keep only port" % CONFIG_KEY)
        config["port"] = config.pop("serverPort")
    if "python" not in config:
        bin_dir, name = ("Scripts", "python.exe") if os.name == "nt" else ("bin", "python")
        venv_python = os.path.join(workspace, ".venv", bin_dir, name)
        config["python"] = (os.path.relpath(venv_python, app_dir).replace(os.sep, "/")
                            if os.path.isfile(venv_python) else None)
    return config


def assert_required_keys(app_config):
    missing = [k for k in REQUIRED_CONFIG_KEYS if k not in app_config]
    if missing:
        sys.exit("%s.config is missing keys the app reads: %s" % (CONFIG_KEY, ", ".join(missing)))


def snapshot_untouchable(app_dir):
    """Entry count and mtime of each untouchable directory, to compare after."""
    out = {}
    for name in UNTOUCHABLE:
        path = os.path.join(app_dir, name)
        if os.path.isdir(path):
            out[name] = (len(os.listdir(path)), int(os.path.getmtime(path)))
        else:
            out[name] = None
    return out


def prune(app_dir):
    removed = []
    for base, dirs, files in os.walk(app_dir, topdown=True):
        # Never descend into what must not be touched.
        dirs[:] = [d for d in dirs if d not in UNTOUCHABLE]
        for name in list(dirs):
            if name in PRUNE_NAMES:
                shutil.rmtree(os.path.join(base, name), ignore_errors=True)
                removed.append(os.path.relpath(os.path.join(base, name), app_dir))
                dirs.remove(name)
        for name in files:
            if name in PRUNE_NAMES:
                os.remove(os.path.join(base, name))
                removed.append(os.path.relpath(os.path.join(base, name), app_dir))
    return removed


def copy_component(src, dst, dry_run):
    if not os.path.exists(src):
        sys.exit("missing component: %s" % src)
    if dry_run:
        return
    if os.path.isdir(src):
        if os.path.isdir(dst):
            shutil.rmtree(dst)
        shutil.copytree(src, dst)
    else:
        os.makedirs(os.path.dirname(dst) or ".", exist_ok=True)
        shutil.copy2(src, dst)


def main():
    ap = argparse.ArgumentParser(description="Assemble the %s app directory." % APP_NAME)
    ap.add_argument("--workspace",
                    help="workspace root (default: the nearest directory, from the current "
                         "directory up, whose config.yaml has skillGroups)")
    ap.add_argument("--dry-run", action="store_true",
                    help="say what would be written without writing it")
    args = ap.parse_args()

    workspace = os.path.abspath(args.workspace) if args.workspace else find_workspace()
    app = load_skill_config(workspace)
    app_dir_rel = app["appDir"]
    app_dir = app_dir_rel if os.path.isabs(app_dir_rel) else os.path.join(workspace, app_dir_rel)

    app_config = normalize_config(app["config"], workspace, app_dir)
    assert_required_keys(app_config)

    print("%s -> %s" % ("DRY RUN" if args.dry_run else "assembling", app_dir))

    before = snapshot_untouchable(app_dir)

    if not args.dry_run:
        os.makedirs(app_dir, exist_ok=True)

    written = []
    for src_rel, dst_rel in COMPONENTS:
        src = os.path.join(SOURCE_DIR, src_rel)
        dst = os.path.join(app_dir, dst_rel)
        copy_component(src, dst, args.dry_run)
        written.append(dst_rel)
        print("  %s  %s -> %s" % ("would copy" if args.dry_run else "copied", src_rel, dst_rel))

    config_path = os.path.join(app_dir, APP_CONFIG_NAME)
    if not args.dry_run:
        with open(config_path, "w", encoding="utf-8", newline='\n') as fh:
            json.dump(app_config, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        with open(config_path, encoding="utf-8") as fh:
            written_config = json.load(fh)
        lost = [k for k in app_config if k not in written_config]
        invented = [k for k in written_config if k not in app_config]
        if lost or invented:
            sys.exit("%s does not match dodoCtl.config - lost %s, invented %s"
                     % (APP_CONFIG_NAME, lost, invented))
        if written_config != app_config:
            sys.exit("%s round-trips to different values than dodoCtl.config" % APP_CONFIG_NAME)
    written.append(APP_CONFIG_NAME)
    print("  %s  %s  (%d keys: %s)" % (
        "would write" if args.dry_run else "wrote", APP_CONFIG_NAME,
        len(app_config), ", ".join(sorted(app_config))))

    for name in STALE:
        stale = os.path.join(app_dir, name)
        if os.path.isfile(stale):
            if not args.dry_run:
                os.remove(stale)
            print("  %s  %s  (not part of this layout of the app)" % (
                "would remove" if args.dry_run else "removed", name))

    if not args.dry_run:
        for name in prune(app_dir):
            print("  pruned      %s" % name)

    # Say what was deliberately left alone, and prove it.
    after = snapshot_untouchable(app_dir)
    for name in UNTOUCHABLE:
        state = "absent" if after[name] is None else "%d entries" % after[name][0]
        print("  left alone  %-14s %s" % (name + "/", state))
    if not args.dry_run and before != after:
        sys.exit("an untouchable directory changed during assembly: before=%s after=%s"
                 % (before, after))

    print("\n%d files in %s" % (len(written), app_dir))
    print("start it with:  cd %s && node server.js" % app_dir_rel)
    if after["node_modules"] is not None:
        print("node_modules/ is from an older DodoCtl that needed Express; the app does not "
              "read it now - delete it")


if __name__ == "__main__":
    main()
