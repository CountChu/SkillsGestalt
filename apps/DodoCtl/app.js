// The mountable handler (design 2.11). createApp() prepares the app once and
// returns the (req, res) function server.js listens with, so a host can serve
// the app under a path of its own without starting its server. The host strips
// its prefix from req.url before the request arrives (design 2.10).
// Node standard library only: no package has to be installed (design 4.2).

const { spawn, spawnSync, execFile } = require("child_process");
const path = require("path");
const fs = require("fs");

// The one interpreter the app starts (design 2.7). The `python` of app.config.json,
// relative to the app directory or absolute, is used as it is - a path that is not
// there makes each run show the error of the start, not the result of a different
// Python. With `python` null or absent, python3 and then python on PATH.
function findPython(root, configured) {
    if (configured !== null && configured !== undefined) {
        return { cmd: path.resolve(root, String(configured)), from: "app.config.json" };
    }
    const names = process.platform === "win32" ? ["python3.exe", "python.exe"] : ["python3", "python"];
    for (const dir of (process.env.PATH || "").split(path.delimiter)) {
        if (!dir) continue;
        for (const name of names) {
            const candidate = path.join(dir, name);
            try {
                fs.accessSync(candidate, fs.constants.X_OK);
                if (fs.statSync(candidate).isFile()) return { cmd: candidate, from: "PATH" };
            } catch {
                // keep looking
            }
        }
    }
    return { cmd: "python3", from: "not found on PATH" };
}

// What the Python answers about itself, once, for /healthz: its version and the
// version of its doit package, or null for each that it does not give.
function probePython(cmd) {
    const r = spawnSync(cmd, ["-c", "import sys\nprint(sys.version.split()[0])\nimport doit\nprint(doit.__version__)"],
        { encoding: "utf8", timeout: 15000 });
    const lines = String(r.stdout || "").split("\n").map((s) => s.trim());
    return { version: lines[0] || null, doit: lines[1] || null, error: r.error ? r.error.message : null };
}

const CONTENT_TYPES = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "text/javascript; charset=utf-8",
    ".json": "application/json; charset=utf-8",
    ".svg": "image/svg+xml",
    ".png": "image/png",
    ".ico": "image/x-icon",
    ".txt": "text/plain; charset=utf-8",
};

function sendJson(res, status, value) {
    const body = JSON.stringify(value);
    res.writeHead(status, { "Content-Type": "application/json; charset=utf-8", "Content-Length": Buffer.byteLength(body) });
    res.end(body);
}

const notFound = (res) => sendJson(res, 404, { error: "Not found" });

// The JSON body of a request: an object, {} when the request does not say it is
// JSON or has no body, and an error for a body that is not a JSON object.
const BODY_LIMIT = 100 * 1024;
function readJsonBody(req) {
    return new Promise((resolve, reject) => {
        const type = String(req.headers["content-type"] || "");
        const chunks = [];
        let size = 0;
        req.on("data", (c) => {
            size += c.length;
            if (size <= BODY_LIMIT) chunks.push(c);
        });
        req.on("error", reject);
        req.on("end", () => {
            if (size > BODY_LIMIT) return reject(Object.assign(new Error("Body too large"), { status: 413 }));
            const text = Buffer.concat(chunks).toString("utf8");
            if (!/^application\/json\b/i.test(type) || text.trim() === "") return resolve({});
            try {
                const value = JSON.parse(text);
                if (value && typeof value === "object") return resolve(value);
            } catch {
                // falls through to the refusal
            }
            reject(Object.assign(new Error("Invalid JSON body"), { status: 400 }));
        });
    });
}

function createApp(options) {
    const opts = options || {};
    // Resolved to absolute before anything is joined onto it: the config, the
    // dodo paths, the venv and .doit-db are all derived from it, and a relative
    // value would resolve them against whatever directory the caller is in.
    const root = path.resolve(opts.root || __dirname);
    const configPath = path.resolve(opts.configPath || path.join(root, "app.config.json"));

    // Read app.config.json -- once, at prepare time (design 2.2).
    const config = JSON.parse(fs.readFileSync(configPath, "utf8"));
    const doDoFiles = config.doDoFiles || [];

    // The server is usually started from a terminal where no venv is active, and a
    // bare `python` is not there on macOS, so the interpreter is resolved here once
    // (design 2.7). Every run reaches doit through this Python's own doit package,
    // so no doit executable is resolved.
    const python = findPython(root, config.python);
    const PYTHON_BIN = python.cmd;

    // A configured Python puts its own directory first on the child's PATH, so the
    // `python ...` / `doit -f ...` commands inside the dodo actions resolve to it too;
    // VIRTUAL_ENV is set when that directory is the bin directory of a venv.
    // PYTHONUNBUFFERED reaches every Python a task starts, a nested doit included,
    // so its `.  {task}` line arrives when the task starts, not when it next prints
    // (design 2.7, 4.4).
    const pythonBin = python.from === "app.config.json" ? path.dirname(PYTHON_BIN) : null;
    const venvDir = pythonBin && fs.existsSync(path.join(pythonBin, "..", "pyvenv.cfg")) ? path.dirname(pythonBin) : null;
    const childEnv = { ...process.env, PYTHONUNBUFFERED: "1" };
    if (pythonBin) childEnv.PATH = `${pythonBin}${path.delimiter}${process.env.PATH || ""}`;
    if (venvDir) childEnv.VIRTUAL_ENV = venvDir;

    // What the app resolved when it prepared, for GET /healthz: the values it read,
    // the Python it found, and when it prepared. Nothing in app.config.json is secret.
    const probe = probePython(PYTHON_BIN);
    const health = {
        ok: true,
        title: config.title || "DodoCtl",
        port: config.port === undefined ? null : config.port,
        root,
        configPath,
        doDoFiles: doDoFiles.map((f) => f.path),
        peerApps: config.peerApps || [],
        python: {
            configured: config.python === undefined ? null : config.python,
            cmd: PYTHON_BIN,
            from: python.from,
            venv: venvDir,
            version: probe.version,
            doit: probe.doit,
            error: probe.error,
        },
        node: process.version,
        assembledAt: config.assembledAt || null,
        preparedAt: new Date().toISOString(),
    };

    // doit keeps its run database in `<dodo dir>/.doit.db`, and the gdbm backend
    // allows a single process at a time -- a second one dies with
    // "DatabaseException: [Errno 35] Resource temporarily unavailable".
    // That would hit every task started while another one is still running, and
    // every task whose actions call `doit -f task.py ...` again.  Give each task
    // its own db file so runs never contend; no task here uses file_dep/targets,
    // so the db holds no state worth sharing.
    const dbDir = path.join(root, ".doit-db");
    fs.mkdirSync(dbDir, { recursive: true });

    // An action run alone gets a file of its own too, so it never contends with
    // its own task, or with another action of it (design 2.7).
    function dbFileFor(fileName, task, action) {
        const run = action === undefined ? task : `${task}-action${action}`;
        return path.join(dbDir, `${path.basename(fileName, ".py")}-${run}.db`);
    }

    // The run record (design 2.12): for each task, keyed by the absolute path of its dodo
    // file and its name, when it last started, when it last ended, how, and when it last
    // passed. Only whole-task runs started here write it - and the tasks they reach, a
    // task of a nested doit call of a configured file included. It lives in .doit-db,
    // the app's own state, and another DodoCtl reads it through peerApps (2.2).
    const recordPath = path.join(dbDir, "records.json");
    function readRecords(file) {
        try {
            const data = JSON.parse(fs.readFileSync(file, "utf8"));
            return data && typeof data === "object" && !Array.isArray(data) ? data : {};
        } catch {
            return {};
        }
    }
    function saveRecords() {
        try {
            const tmp = `${recordPath}.${process.pid}.tmp`;
            fs.writeFileSync(tmp, JSON.stringify(records, null, 2) + "\n");
            fs.renameSync(tmp, recordPath);
        } catch {
            // A record that cannot be written changes nothing about the run.
        }
    }
    const records = readRecords(recordPath);
    // A run still marked running when the app prepares never came back: it did not pass.
    let interrupted = false;
    for (const r of Object.values(records)) {
        if (r && r.status === "running") {
            Object.assign(r, { status: "fail", end: r.start, interrupted: true });
            interrupted = true;
        }
    }
    if (interrupted) saveRecords();
    const recordKey = (absFile, task) => `${absFile}::${task}`;
    function writeRecord(absFile, task, state) {
        const at = new Date().toISOString();
        const key = recordKey(absFile, task);
        const r = records[key] || (records[key] = {});
        if (state === "start") {
            Object.assign(r, { status: "running", start: at });
            delete r.interrupted;
        } else {
            Object.assign(r, { status: state, end: at });
            if (state === "pass") r.lastPass = at;
        }
        saveRecords();
    }

    // The newest record of a task, in this app's record or a peer's (design 2.12).
    const peerRecordPaths = (config.peerApps || []).map(p => path.join(path.resolve(root, p), ".doit-db", "records.json"));
    function latestRecord(absFile, task) {
        const key = recordKey(absFile, task);
        const found = [records[key], ...peerRecordPaths.map(p => readRecords(p)[key])].filter(Boolean);
        const when = (r) => [r.start || "", r.end || ""].sort().pop();
        return found.sort((a, b) => (when(a) < when(b) ? -1 : when(a) > when(b) ? 1 : 0)).pop() || null;
    }

    const localTime = (iso) => {
        const d = new Date(iso);
        const p = (n) => String(n).padStart(2, "0");
        return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())} ${p(d.getHours())}:${p(d.getMinutes())}`;
    };

    // The prerequisites that a task of an entry lists, each as { file, task }: file is
    // relative to the app dir, or null for an item that is neither a name nor { file, task }.
    function prerequisitesOf(entry, task) {
        const list = (entry.requires || {})[`task_${task}`] || [];
        return list.map((item) => {
            const [file, name] = typeof item === "string" ? [entry.path, item]
                : item && typeof item.file === "string" && typeof item.task === "string" ? [item.file, item.task]
                    : [null, JSON.stringify(item)];
            return { file, task: String(name).replace(/^task_/, "") };
        });
    }

    // The first link out of date below a task (design 2.12): a prerequisite of it, by this
    // app's own requires, that passed after the task last passed, looked for up the chain.
    // A task of a file this app does not configure has no requires here, and ends the chain.
    function staleLink(absFile, task, visited) {
        const key = recordKey(absFile, task);
        if (visited.has(key)) return null;
        visited.add(key);
        const entry = doDoFiles.find((e) => path.resolve(root, e.path) === absFile);
        const r = latestRecord(absFile, task);
        if (!entry || !r || !r.lastPass) return null;
        for (const p of prerequisitesOf(entry, task)) {
            if (p.file === null) continue;
            const abs = path.resolve(root, p.file);
            const q = latestRecord(abs, p.task);
            if (q && q.lastPass && new Date(q.lastPass) > new Date(r.lastPass)) {
                return `${task} last passed at ${localTime(r.lastPass)}, before its prerequisite ${p.task} passed at ${localTime(q.lastPass)}`;
            }
            const deeper = staleLink(abs, p.task, visited);
            if (deeper) return deeper;
        }
        return null;
    }

    // The prerequisites of a task that are not met (design 2.12): one that has no run on
    // record, is running, last failed, has not passed since today's local midnight, or is
    // out of date because a prerequisite up its chain passed after it.
    // A prerequisite is a task name of the same file, or { file, task } for any dodo
    // file, its path relative to the app dir; it is only looked up, never read or run.
    function unmetPrerequisites(entry, task) {
        const midnight = new Date();
        midnight.setHours(0, 0, 0, 0);
        const unmet = [];
        for (const { file, task: bare } of prerequisitesOf(entry, task)) {
            if (file === null) {
                unmet.push({ file, task: bare, reason: "is not a prerequisite this app can read" });
                continue;
            }
            const abs = path.resolve(root, file);
            const r = latestRecord(abs, bare);
            let reason = null;
            if (!r) reason = "has no run on record";
            else if (r.status === "running") reason = `is still running, since ${localTime(r.start)}`;
            else if (r.interrupted) reason = `did not finish - the app stopped while it ran, from ${localTime(r.start)}`;
            else if (r.status !== "pass") reason = `failed at ${localTime(r.end)}`;
            else if (new Date(r.lastPass) < midnight) reason = `last passed at ${localTime(r.lastPass)}, before today`;
            else {
                const link = staleLink(abs, bare, new Set());
                if (link) reason = `is out of date: ${link}`;
            }
            if (reason) unmet.push({ file, task: bare, reason });
        }
        return unmet;
    }

    // Helper: resolve a doDoFile path to { dir, file }
    function resolveDoDoFile(filePath) {
        const resolved = path.resolve(root, filePath);
        return {
            dir: path.dirname(resolved),
            file: path.basename(resolved),
        };
    }

    // Helper: find a doDoFile entry by path
    function findDoDoEntry(filePath) {
        return doDoFiles.find(f => f.path === filePath);
    }

    // Every configured dodo file by its resolved path, so an action calling
    // `doit -f other.py ...` is matched to a configured path without other.py
    // ever being read (design 2.4, 4.2).
    const configuredByResolved = new Map(doDoFiles.map(f => [path.resolve(root, f.path), f.path]));

    // Track running child processes so we can write to their stdin. Keyed by
    // task name - `task` for a whole task, `task#n` for one action - not by run
    // and not by file (design 2.6).
    const runningProcesses = new Map();
    const runKey = (task, action) => (action === undefined ? task : `${task}#${action}`);

    // The files of public/ by name, `/` as index.html (design 2.9). A path that
    // leaves public/, or names a dotfile, is not there.
    const publicDir = path.join(root, "public");
    function serveStatic(pathname, req, res) {
        let rel;
        try {
            rel = decodeURIComponent(pathname);
        } catch {
            return notFound(res);
        }
        if (rel.includes("\0") || rel.split("/").some((s) => s.startsWith("."))) return notFound(res);
        if (rel.endsWith("/")) rel += "index.html";
        const file = path.join(publicDir, rel);
        if (!file.startsWith(publicDir + path.sep)) return notFound(res);
        fs.stat(file, (err, st) => {
            if (err || !st.isFile()) return notFound(res);
            res.writeHead(200, {
                "Content-Type": CONTENT_TYPES[path.extname(file).toLowerCase()] || "application/octet-stream",
                "Content-Length": st.size,
                "Cache-Control": "no-cache",
            });
            if (req.method === "HEAD") return res.end();
            fs.createReadStream(file).pipe(res);
        });
    }

    // The parser's child (design 2.4): it imports one configured dodo file, calls every
    // task_* function and answers its tasks, unfiltered, each invokes with the resolved path.
    // /api/tasks answers from it, and so does the run record when it follows a nested doit
    // call (design 2.12). It answers exactly once: a failed spawn emits error and close.
    function parseDodo(entry) {
        const { dir, file: fileName } = resolveDoDoFile(entry.path);
        return new Promise((resolve) => {
            const py = spawn(PYTHON_BIN, ["-c", `
import importlib.util, json, os, re, shlex, sys
DIR = ${JSON.stringify(dir)}
os.chdir(DIR)
spec = importlib.util.spec_from_file_location("dodo", ${JSON.stringify(fileName)})
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
NAME = re.compile(r"^[a-zA-Z0-9_-]+$")

def invokes(words):
    # One doit call and nothing else: doit [run] [-f FILE] TASK... (design 2.4)
    if not words or os.path.basename(words[0]) != "doit":
        return None
    words = words[1:]
    if words[:1] == ["run"]:
        words = words[1:]
    dodo, tasks, i = "dodo.py", [], 0
    while i < len(words):
        word = words[i]
        if word in ("-f", "--file") and i + 1 < len(words):
            dodo, i = words[i + 1], i + 2
        elif word.startswith("--file="):
            dodo, i = word[len("--file="):], i + 1
        elif NAME.match(word) and not word.startswith("-"):
            tasks.append(word)
            i += 1
        else:
            return None
    if not tasks:
        return None
    return {"path": os.path.normpath(os.path.join(DIR, dodo)), "as": dodo, "tasks": tasks}

def command(text, words):
    item = {"kind": "cmd", "text": text}
    call = invokes(words)
    if call:
        item["invokes"] = call
    return item

def describe(action):
    if isinstance(action, str):
        try:
            words = shlex.split(action)
        except ValueError:
            words = []
        return command(action, words)
    if isinstance(action, (list, tuple)) and action and all(isinstance(w, str) for w in action):
        return command(" ".join(shlex.quote(w) for w in action), list(action))
    fn = action[0] if isinstance(action, (list, tuple)) and action else action
    return {"kind": "python", "text": getattr(fn, "__name__", repr(fn))}

tasks = []
for name in sorted(dir(mod)):
    if name.startswith("task_"):
        fn = getattr(mod, name)
        info = fn()
        task_name = name[5:]  # strip "task_"
        # Every action, whatever its kind, so a position is the index doit uses.
        actions = [describe(a) for a in info.get("actions") or []]
        task_deps = info.get("task_dep", [])
        tasks.append({"name": task_name, "actions": actions, "task_dep": task_deps})
print(json.dumps(tasks))
`], { env: childEnv });
            let out = "";
            let err = "";
            let answered = false;
            const answer = (result) => {
                if (answered) return;
                answered = true;
                resolve(result);
            };
            py.stdout.on("data", (d) => (out += d));
            py.stderr.on("data", (d) => (err += d));
            // Without this the ENOENT of a missing interpreter takes the server down.
            py.on("error", (e) => answer({ status: 500, error: `Cannot run ${PYTHON_BIN}: ${e.message}` }));
            py.on("close", (code) => {
                if (code !== 0) return answer({ status: 500, error: err || "Failed to parse dodo.py" });
                try {
                    answer({ status: 200, tasks: JSON.parse(out) });
                } catch {
                    answer({ status: 500, error: "Invalid JSON from parser" });
                }
            });
        });
    }

    // Parse dodo file to extract task names and their actions
    async function listTasks(query, res) {
        const filePath = query("file") || (doDoFiles[0] && doDoFiles[0].path);
        const entry = findDoDoEntry(filePath);
        if (!entry) {
            return sendJson(res, 400, { error: "Invalid dodo file" });
        }
        const configTasks = entry.tasks || [];
        const parsed = await parseDodo(entry);
        if (parsed.status !== 200) {
            return sendJson(res, parsed.status, { error: parsed.error });
        }
        const taskMap = new Map(parsed.tasks.map(t => [`task_${t.name}`, t]));
        const filtered = configTasks
            .map(name => taskMap.get(name))
            .filter(Boolean);
        // The child reports the resolved path; the page gets the configured
        // one, or null for a file it must never ask for.
        for (const t of filtered) {
            for (const a of t.actions) {
                if (!a.invokes) continue;
                a.invokes = {
                    file: configuredByResolved.get(a.invokes.path) || null,
                    as: a.invokes.as,
                    tasks: a.invokes.tasks,
                };
            }
        }
        sendJson(res, 200, filtered);
    }

    // One action run alone (design 2.5): the action is read from the dodo file,
    // never from the request, and handed to doit as a task of that one action
    // under the same name, so doit runs it - and judges it - as it would inside
    // the whole task. argv: dodo dir, dodo file, task, action index, db file.
    // doit's documented custom loader rather than ModuleTaskLoader, which reads
    // each creator's source lines - and a creator made inside -c has none.
    const ACTION_RUNNER = `
import os, sys
from doit.cmd_base import TaskLoader2
from doit.doit_cmd import DoitMain
from doit.loader import get_module
from doit.task import dict_to_task

dodo_dir, dodo_file, task, index, db_file = sys.argv[1:6]
index = int(index)
mod = get_module(os.path.join(dodo_dir, dodo_file))   # doit's own loader: sys.path, cwd, import
make = getattr(mod, "task_" + task, None)
if not callable(make):
    sys.exit("%s defines no task %s" % (dodo_file, task))
info = make()
if not isinstance(info, dict):
    sys.exit("task %s is not a single task, so it has no action %d" % (task, index))
actions = list(info.get("actions") or [])
if index >= len(actions):
    sys.exit("task %s has no action %d - it has %d" % (task, index, len(actions)))
one = {"name": task, "actions": [actions[index]]}
if "verbosity" in info:
    one["verbosity"] = info["verbosity"]

class OneAction(TaskLoader2):
    def setup(self, opt_values):
        pass

    def load_doit_config(self):
        return dict(getattr(mod, "DOIT_CONFIG", {}))

    def load_tasks(self, cmd, pos_args):
        return [dict_to_task(one)]

sys.exit(DoitMain(OneAction()).run(["--db-file", db_file, task]))
`;

    // A whole task (design 2.5): doit's own loader imports the dodo module and
    // ModuleTaskLoader loads every task of it, as the command line would. Each
    // task and each of its actions is wrapped to report on fd 3 when it starts and
    // how it ends; the wrappers call the originals and change nothing about how a
    // task runs. Shell actions do not inherit fd 3 (subprocess closes it).
    // argv: dodo dir, dodo file, task, db file.
    const TASK_RUNNER = `
import json, os, sys
from doit.cmd_base import ModuleTaskLoader
from doit.doit_cmd import DoitMain
from doit.exceptions import BaseFail
from doit.loader import get_module

dodo_dir, dodo_file, task, db_file = sys.argv[1:5]
mod = get_module(os.path.join(dodo_dir, dodo_file))   # doit's own loader: sys.path, cwd, import
progress = os.fdopen(3, "w")

def report(**event):
    print(json.dumps(event), file=progress, flush=True)

def verdict(result):
    return "fail" if isinstance(result, BaseFail) else "pass"

def wrap_action(t, index, action):
    run = action.execute
    def execute_action(out=None, err=None):
        report(task=t.name, action=index, state="start")
        result = run(out, err)
        report(task=t.name, action=index, state=verdict(result))
        return result
    action.execute = execute_action

def wrap(t):
    run_task = t.execute
    def execute(stream):
        report(task=t.name, state="start")
        # Actions are wrapped only when their task runs - doit creates them lazily,
        # and creating every task's actions up front could fail where doit would not.
        for index, action in enumerate(t.actions):
            wrap_action(t, index, action)
        result = run_task(stream)
        report(task=t.name, state=verdict(result))
        return result
    t.execute = execute

class Reporting(ModuleTaskLoader):
    def load_tasks(self, cmd, pos_args):
        tasks = super().load_tasks(cmd, pos_args)
        for t in tasks:
            wrap(t)
        return tasks

sys.exit(DoitMain(Reporting(mod)).run(["--db-file", db_file, task]))
`;

    // One progress line from fd 3, validated (design 4.2): a task name of the
    // run pattern, an optional whole-number action, a known state - or nothing.
    const PROGRESS_STATES = new Set(["start", "pass", "fail"]);
    function progressFrame(line) {
        let e;
        try {
            e = JSON.parse(line);
        } catch {
            return null;
        }
        if (!e || typeof e.task !== "string" || !/^[a-zA-Z0-9_-]+$/.test(e.task)) return null;
        if (!PROGRESS_STATES.has(e.state)) return null;
        if (e.action === undefined) return { type: "progress", task: e.task, state: e.state };
        if (!Number.isInteger(e.action) || e.action < 0) return null;
        return { type: "progress", task: e.task, action: e.action, state: e.state };
    }

    // What one whole-task run writes into the run record (design 2.12). The run's progress
    // names the tasks of its own file; a task that an action reaches through a nested doit
    // call of a configured file reports nothing, so it, with everything below it, follows
    // that action: running when the action starts, then the action's verdict. Every write
    // is chained in the order the frames arrived. At done, what the run left running takes
    // the run's verdict.
    function recorderFor(entry, task) {
        const absRun = path.resolve(root, entry.path);
        const open = new Map();     // record key -> [absolute file, task], marked running by this run
        const lists = new Map();    // configured path -> Promise of Map(task name -> task)
        const tasksOf = (file) => {
            if (!lists.has(file)) {
                const e = findDoDoEntry(file);
                lists.set(file, e
                    ? parseDodo(e).then(r => new Map(r.status === 200 ? r.tasks.map(t => [t.name, t]) : []))
                    : Promise.resolve(new Map()));
            }
            return lists.get(file);
        };
        const mark = (abs, name, state) => {
            const k = recordKey(abs, name);
            if (state === "start") open.set(k, [abs, name]);
            else open.delete(k);
            writeRecord(abs, name, state);
        };
        // A task of a configured file and everything below it, each once.
        async function below(file, name, seen) {
            const k = `${file}::${name}`;
            if (seen.has(k)) return [];
            seen.add(k);
            const t = (await tasksOf(file)).get(name);
            if (!t) return [];
            const found = [[path.resolve(root, file), name]];
            for (const dep of t.task_dep || []) {
                if (typeof dep === "string") found.push(...await below(file, dep, seen));
            }
            for (const a of t.actions) found.push(...await invokedBelow(a, seen));
            return found;
        }
        async function invokedBelow(a, seen) {
            const file = a && a.invokes ? configuredByResolved.get(a.invokes.path) : null;
            if (!file) return [];
            const found = [];
            for (const name of a.invokes.tasks) found.push(...await below(file, name, seen));
            return found;
        }
        let chain = Promise.resolve();
        const queue = (step) => { chain = chain.then(step).catch(() => {}); };
        queue(() => mark(absRun, task, "start"));
        return {
            progress(frame) {
                queue(async () => {
                    if (frame.action === undefined) return mark(absRun, frame.task, frame.state);
                    const t = (await tasksOf(entry.path)).get(frame.task);
                    const reached = await invokedBelow(t && t.actions[frame.action], new Set());
                    for (const [abs, name] of reached) mark(abs, name, frame.state);
                });
            },
            done(status) {
                const state = status === "Pass" ? "pass" : "fail";
                queue(() => {
                    for (const [abs, name] of [...open.values()]) mark(abs, name, state);
                });
            },
        };
    }

    // Run a specific task through doit, or one of its actions
    function runTask(task, query, req, res) {
        // Validate task name: only allow alphanumeric, underscore, hyphen
        if (task === null || !/^[a-zA-Z0-9_-]+$/.test(task)) {
            return sendJson(res, 400, { error: "Invalid task name" });
        }
        // An index, never a command (design 4.2).
        const action = query("action");
        if (action !== undefined && !/^[0-9]+$/.test(String(action))) {
            return sendJson(res, 400, { error: "Invalid action index" });
        }

        const filePath = query("file") || (doDoFiles[0] && doDoFiles[0].path);
        const entry = findDoDoEntry(filePath);
        if (!entry) {
            return sendJson(res, 400, { error: "Invalid dodo file" });
        }
        const { dir, file: fileName } = resolveDoDoFile(entry.path);

        // A whole task whose prerequisites are not met is refused before anything is
        // spawned, unless the request says to run it anyway (design 2.12).
        if (action === undefined && query("force") !== "1") {
            const unmet = unmetPrerequisites(entry, task);
            if (unmet.length > 0) {
                return sendJson(res, 409, { error: "Prerequisites not met", unmet });
            }
        }

        res.setHeader("Content-Type", "text/event-stream");
        res.setHeader("Cache-Control", "no-cache");
        res.setHeader("Connection", "keep-alive");

        const dbFile = dbFileFor(fileName, task, action);
        // A whole task gets a fourth pipe for its progress; an action run alone has none.
        const [args, stdio] = action === undefined
            ? [["-u", "-c", TASK_RUNNER, dir, fileName, task, dbFile], ["pipe", "pipe", "pipe", "pipe"]]
            : [["-u", "-c", ACTION_RUNNER, dir, fileName, task, action, dbFile], ["pipe", "pipe", "pipe"]];
        const child = spawn(PYTHON_BIN, args, { cwd: dir, env: childEnv, stdio });
        const key = runKey(task, action);
        runningProcesses.set(key, child);
        // Only a whole task writes the run record; an action run alone does not (design 2.12).
        const recorder = action === undefined ? recorderFor(entry, task) : null;

        // "error" (e.g. doit not installed) is followed by "close", so only the
        // first of the two gets to finish the stream.
        let finished = false;
        const finish = (status, code) => {
            if (finished) return;
            finished = true;
            runningProcesses.delete(key);
            if (recorder) recorder.done(status);
            res.write(`data: ${JSON.stringify({ type: "done", status, code })}\n\n`);
            res.end();
        };

        child.on("error", (e) => {
            res.write(`data: ${JSON.stringify({ type: "stderr", text: `Cannot run ${PYTHON_BIN}: ${e.message}\n` })}\n\n`);
            finish("Fail", -1);
        });

        // Progress arrives on its own pipe, never in the output (design 2.5).
        if (child.stdio[3]) {
            let pending = "";
            child.stdio[3].on("data", (data) => {
                pending += data.toString();
                const lines = pending.split("\n");
                pending = lines.pop();
                for (const line of lines) {
                    const frame = progressFrame(line);
                    if (frame && !finished) {
                        res.write(`data: ${JSON.stringify(frame)}\n\n`);
                        if (recorder) recorder.progress(frame);
                    }
                }
            });
        }

        // The processes under the child, about once a second, so the page can show an
        // action that prints nothing and starts no doit (design 2.5, 2.9).
        let lastProcs = "";
        const readProcs = () => {
            if (finished || !child.pid) return;
            execFile("ps", ["-axo", "pid=,ppid=,args="], { maxBuffer: 8 * 1024 * 1024 }, (err, out) => {
                if (err || finished) return;
                const kids = new Map();   // ppid -> [{ pid, args }]
                for (const line of out.split("\n")) {
                    const m = /^\s*(\d+)\s+(\d+)\s+(.*)$/.exec(line);
                    if (!m) continue;
                    if (!kids.has(m[2])) kids.set(m[2], []);
                    kids.get(m[2]).push({ pid: m[1], args: m[3] });
                }
                const commands = [];
                const walk = (pid) => {
                    for (const k of kids.get(pid) || []) {
                        commands.push(k.args);
                        walk(k.pid);
                    }
                };
                walk(String(child.pid));
                const now = JSON.stringify(commands);
                if (now === lastProcs) return;
                lastProcs = now;
                res.write(`data: ${JSON.stringify({ type: "procs", commands })}\n\n`);
            });
        };
        const procsTimer = setInterval(readProcs, 1000);
        child.on("close", () => clearInterval(procsTimer));
        child.on("error", () => clearInterval(procsTimer));

        child.stdout.on("data", (data) => {
            res.write(`data: ${JSON.stringify({ type: "stdout", text: data.toString() })}\n\n`);
        });

        child.stderr.on("data", (data) => {
            const text = data.toString();
            res.write(`data: ${JSON.stringify({ type: "stderr", text })}\n\n`);
            // A nested `doit -f task.py ...` action still uses the default db, so it
            // can collide with a doit running in a terminal. Say so plainly.
            if (text.includes("DatabaseException")) {
                const hint = `\nHint: another doit process is using ${path.join(dir, ".doit.db")}. `
                    + `doit allows only one process per db file -- finish or stop that run, then try again.\n`;
                res.write(`data: ${JSON.stringify({ type: "stderr", text: hint })}\n\n`);
            }
        });

        child.on("close", (code) => {
            finish(code === 0 ? "Pass" : "Fail", code);
        });

        // A closed connection stops the child of its run (design 4.3). The answer
        // closes when the client goes away; after `done` the child is already gone.
        res.on("close", () => {
            if (!finished) child.kill();
        });
    }

    // Send input to a running task's stdin
    function sendInput(task, query, body, res) {
        if (task === null || !/^[a-zA-Z0-9_-]+$/.test(task)) {
            return sendJson(res, 400, { error: "Invalid task name" });
        }
        const action = query("action");
        if (action !== undefined && !/^[0-9]+$/.test(String(action))) {
            return sendJson(res, 400, { error: "Invalid action index" });
        }
        const child = runningProcesses.get(runKey(task, action));
        if (!child) {
            return sendJson(res, 404, { error: "No running process for this task" });
        }
        const text = body.text != null ? String(body.text) : "\n";
        child.stdin.write(text);
        sendJson(res, 200, { ok: true });
    }

    // The (req, res) handler (design 2.9, 2.10): each route by the path that stays
    // after a host removed its prefix.
    const segment = (s) => {
        try {
            return decodeURIComponent(s);
        } catch {
            return null;
        }
    };
    function handler(req, res) {
        const url = String(req.url || "/");
        const cut = url.indexOf("?");
        const pathname = cut === -1 ? url : url.slice(0, cut);
        const params = new URLSearchParams(cut === -1 ? "" : url.slice(cut + 1));
        const query = (name) => (params.has(name) ? params.get(name) : undefined);
        const fail = (e) => {
            if (res.headersSent) return res.end();
            sendJson(res, (e && e.status) || 500, { error: (e && e.message) || "Internal error" });
        };
        try {
            if (req.method === "GET" || req.method === "HEAD") {
                if (pathname === "/healthz") return sendJson(res, 200, health);
                // Return list of dodo files from config
                if (pathname === "/api/dodo-files") return sendJson(res, 200, doDoFiles);
                // The app's name, which the page shows in its title and heading (design 2.2, 2.8)
                if (pathname === "/api/app") return sendJson(res, 200, { title: config.title || "DodoCtl" });
                if (pathname === "/api/tasks") return listTasks(query, res).catch(fail);
                if (!pathname.startsWith("/api/")) return serveStatic(pathname, req, res);
            }
            if (req.method === "POST") {
                let m = /^\/api\/run\/([^/]+)$/.exec(pathname);
                if (m) return runTask(segment(m[1]), query, req, res);
                m = /^\/api\/input\/([^/]+)$/.exec(pathname);
                if (m) {
                    const task = segment(m[1]);
                    return readJsonBody(req).then((body) => sendInput(task, query, body, res), fail);
                }
            }
            return notFound(res);
        } catch (e) {
            return fail(e);
        }
    }
    return handler;
}

module.exports = { createApp };
