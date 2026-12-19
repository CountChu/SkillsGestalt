"use strict";
// Unit tests of the mountable handler, app.js. Node standard library only:
//   node --test tests/app.test.js
// Each test prepares the app on a directory of its own, so no test writes the run
// record of the app directory. The tests that run a task need a Python with doit on
// PATH; without one they are skipped, and say why.

const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("fs");
const http = require("http");
const os = require("os");
const path = require("path");
const { Readable } = require("stream");
const { createApp } = require("../app");

const APP_DIR = path.join(__dirname, "..");
const APP_CONFIG = JSON.parse(fs.readFileSync(path.join(APP_DIR, "app.config.json"), "utf8"));

const DODO = `
import sys
PY = '"%s"' % sys.executable

def task_hello():
    return {"actions": ["echo hello from doit"], "verbosity": 2}

def task_after():
    return {"actions": ["echo after"], "verbosity": 2}

def task_two():
    return {"actions": ["echo one", "echo two"], "verbosity": 2}

def task_boom():
    return {"actions": ["exit 3"], "verbosity": 2}

def task_sleepy():
    return {"actions": ["sleep 8"], "verbosity": 2}

def task_ask():
    return {"actions": [PY + " -c \\"import sys; print('got ' + sys.stdin.readline().strip())\\""], "verbosity": 2}

def task_nested():
    return {"actions": ["doit -f dodo.py hello"], "verbosity": 2}

def task_hidden():
    return {"actions": ["echo hidden"]}

def task_mark():
    return {"actions": ["echo x > marker.txt"]}

def task_env():
    import os
    return {"actions": ["venv=%s first=%s" % (os.environ.get("VIRTUAL_ENV"), os.environ.get("PATH", "").split(os.pathsep)[0])]}
`;
const OFFERED = ["task_after", "task_hello", "task_two", "task_boom", "task_sleepy", "task_ask", "task_nested", "task_mark", "task_env"];

const dirs = [];
test.after(() => {
    for (const d of dirs) fs.rmSync(d, { recursive: true, force: true });
});

// A directory with dodo.py and an app config; extra replaces or adds config keys.
function makeRoot(extra = {}, records = null) {
    const root = fs.mkdtempSync(path.join(os.tmpdir(), "dodoctl-test-"));
    dirs.push(root);
    fs.writeFileSync(path.join(root, "dodo.py"), DODO);
    const config = {
        title: "DodoTest",
        port: APP_CONFIG.port,
        python: null,
        doDoFiles: [{ path: "dodo.py", tasks: OFFERED, requires: { task_after: ["hello"] } }],
        ...extra,
    };
    fs.writeFileSync(path.join(root, "app.config.json"), JSON.stringify(config));
    if (records) {
        fs.mkdirSync(path.join(root, ".doit-db"), { recursive: true });
        fs.writeFileSync(path.join(root, ".doit-db", "records.json"), JSON.stringify(records));
    }
    return root;
}

const prepare = (root) => createApp({ root, configPath: path.join(root, "app.config.json") });
const readRecords = (root) => JSON.parse(fs.readFileSync(path.join(root, ".doit-db", "records.json"), "utf8"));
const key = (root, task) => `${path.join(root, "dodo.py")}::${task}`;

// The handler served on a port that the system selects, for the tests that stream.
async function serve(handler) {
    const server = http.createServer(handler);
    await new Promise((r) => server.listen(0, "127.0.0.1", r));
    return {
        port: server.address().port,
        close: () => new Promise((r) => { server.closeAllConnections(); server.close(r); }),
    };
}

function request(port, method, p, body) {
    return new Promise((resolve, reject) => {
        const data = body === undefined ? null : JSON.stringify(body);
        const headers = data === null ? {} : { "content-type": "application/json" };
        const req = http.request({ host: "127.0.0.1", port, method, path: p, headers }, (res) => {
            let text = "";
            res.on("data", (b) => (text += b));
            res.on("end", () => {
                let json = null;
                try {
                    json = JSON.parse(text);
                } catch {
                    // a page or a stream, not JSON
                }
                resolve({ status: res.statusCode, headers: res.headers, text, json });
            });
        });
        req.on("error", reject);
        if (data !== null) req.write(data);
        req.end();
    });
}

// The frames of one run stream; onFrame sees each frame as it comes.
function stream(port, p, onFrame = () => {}) {
    return new Promise((resolve, reject) => {
        const req = http.request({ host: "127.0.0.1", port, method: "POST", path: p }, (res) => {
            const frames = [];
            let pending = "";
            res.on("data", (b) => {
                pending += b;
                const parts = pending.split("\n\n");
                pending = parts.pop();
                for (const part of parts) {
                    if (!part.startsWith("data: ")) continue;
                    const frame = JSON.parse(part.slice(6));
                    frames.push(frame);
                    onFrame(frame, req);
                }
            });
            res.on("end", () => resolve({ status: res.statusCode, headers: res.headers, frames }));
            res.on("error", () => resolve({ status: res.statusCode, headers: res.headers, frames }));
        });
        req.on("error", reject);
        req.end();
    });
}

const textOf = (frames, type) => frames.filter((f) => f.type === type).map((f) => f.text).join("");
const doneOf = (frames) => frames.filter((f) => f.type === "done");

// One request through the handler with no port bound: what a hub does.
function invoke(handler, method, url) {
    return new Promise((resolve) => {
        const req = Readable.from([]);
        Object.assign(req, { method, url, headers: {} });
        const out = { status: 200, headers: {}, body: "" };
        const res = new (require("events").EventEmitter)();
        Object.assign(res, {
            headersSent: false,
            setHeader: (k, v) => (out.headers[k.toLowerCase()] = v),
            writeHead: (s, h = {}) => {
                out.status = s;
                for (const [k, v] of Object.entries(h)) out.headers[k.toLowerCase()] = v;
                res.headersSent = true;
            },
            write: (c) => (out.body += c),
            end: (c) => {
                if (c) out.body += c;
                resolve(out);
            },
        });
        handler(req, res);
    });
}

async function waitFor(check, ms = 5000) {
    const until = Date.now() + ms;
    for (;;) {
        const v = await check();
        if (v) return v;
        if (Date.now() > until) return v;
        await new Promise((r) => setTimeout(r, 100));
    }
}

// Does the Python on PATH have doit, and is a doit command on PATH?
const probeRoot = makeRoot();
const PROBE = prepare(probeRoot);
let HEALTH = null;
const healthReady = invoke(PROBE, "GET", "/healthz").then((r) => (HEALTH = JSON.parse(r.body)));
const onPath = (name) => (process.env.PATH || "").split(path.delimiter).some((d) => d && fs.existsSync(path.join(d, name)));
const unixOnly = process.platform === "win32" ? "the dodo actions of these tests are POSIX shell commands" : false;
async function needDoit() {
    await healthReady;
    if (unixOnly) return unixOnly;
    return HEALTH.python.doit ? false : `the Python on PATH (${HEALTH.python.cmd}) has no doit`;
}

// --- The handler, its config and its health --------------------------------------

test("createApp returns a handler that answers /api/app and /api/dodo-files with no port bound", async () => {
    const handler = createApp();
    assert.equal(typeof handler, "function");
    const appInfo = await invoke(handler, "GET", "/api/app");
    assert.equal(appInfo.status, 200);
    assert.deepEqual(JSON.parse(appInfo.body), { title: APP_CONFIG.title });
    const files = await invoke(handler, "GET", "/api/dodo-files");
    assert.deepEqual(JSON.parse(files.body), APP_CONFIG.doDoFiles);
});

test("the app config of this directory has port and python, and no serverPort", () => {
    assert.equal(Number.isInteger(APP_CONFIG.port), true);
    assert.equal("serverPort" in APP_CONFIG, false);
    assert.equal(APP_CONFIG.python, null);
});

test("/healthz answers what the app resolved: the port, the dodo files and the Python", async () => {
    const r = await invoke(createApp(), "GET", "/healthz");
    assert.equal(r.status, 200);
    const h = JSON.parse(r.body);
    assert.equal(h.ok, true);
    assert.equal(h.port, APP_CONFIG.port);
    assert.equal(h.title, APP_CONFIG.title);
    assert.deepEqual(h.doDoFiles, APP_CONFIG.doDoFiles.map((f) => f.path));
    assert.equal(h.python.configured, null);
    assert.match(h.python.from, /^(PATH|not found on PATH)$/);
    assert.equal(typeof h.preparedAt, "string");
});

test("python null finds python3 or python on PATH", async () => {
    await healthReady;
    if (HEALTH.python.from === "not found on PATH") return;
    assert.equal(HEALTH.python.from, "PATH");
    assert.match(path.basename(HEALTH.python.cmd), /^python3?(\.exe)?$/);
    assert.equal(HEALTH.python.venv, null);
    assert.match(HEALTH.python.version, /^3\./);
});

test("python of the app config, relative to the app directory, is the Python of the runs, and its venv goes first on PATH",
    { skip: unixOnly }, async () => {
        await healthReady;
        if (HEALTH.python.from !== "PATH") return;
        const root = makeRoot({ python: "venv/bin/python3" });
        fs.mkdirSync(path.join(root, "venv", "bin"), { recursive: true });
        fs.writeFileSync(path.join(root, "venv", "pyvenv.cfg"), "home = x\n");
        fs.symlinkSync(HEALTH.python.cmd, path.join(root, "venv", "bin", "python3"));
        const handler = prepare(root);
        const h = JSON.parse((await invoke(handler, "GET", "/healthz")).body);
        assert.equal(h.python.configured, "venv/bin/python3");
        assert.equal(h.python.cmd, path.join(root, "venv", "bin", "python3"));
        assert.equal(h.python.from, "app.config.json");
        assert.equal(h.python.venv, path.join(root, "venv"));
        assert.match(h.python.version, /^3\./);
        const tasks = JSON.parse((await invoke(handler, "GET", "/api/tasks?file=dodo.py")).body);
        const env = tasks.find((t) => t.name === "env").actions[0].text;
        assert.equal(env, `venv=${path.join(root, "venv")} first=${path.join(root, "venv", "bin")}`);
    });

test("a python of the app config that is not there is used as it is, and the list gives its error", async () => {
    const root = makeRoot({ python: "missing/python3" });
    const handler = prepare(root);
    const h = JSON.parse((await invoke(handler, "GET", "/healthz")).body);
    assert.equal(h.python.cmd, path.join(root, "missing", "python3"));
    assert.equal(h.python.version, null);
    const r = await invoke(handler, "GET", "/api/tasks");
    assert.equal(r.status, 500);
    assert.match(JSON.parse(r.body).error, /^Cannot run .*missing.python3/);
});

// --- The page ----------------------------------------------------------------------

test("/ and /index.html answer the page from public/, and a path outside it is not there", async () => {
    const handler = createApp();
    const page = await invoke(handler, "GET", "/");
    assert.equal(page.status, 200);
    assert.match(page.headers["content-type"], /^text\/html/);
    const index = await invoke(handler, "GET", "/index.html?file=x");
    assert.equal(index.status, 200);
    for (const p of ["/nope.html", "/../app.js", "/%2e%2e/app.config.json", "/..%2fserver.js", "/.hidden"]) {
        assert.equal((await invoke(handler, "GET", p)).status, 404, p);
    }
    assert.equal((await invoke(handler, "POST", "/api/app")).status, 404);
});

test("every address that the page uses is relative to the page", () => {
    const html = fs.readFileSync(path.join(APP_DIR, "public", "index.html"), "utf8");
    assert.match(html, /fetch\("\.\/api\/dodo-files"\)/);
    assert.doesNotMatch(html, /["'`]\/api\//);
    assert.doesNotMatch(html, /(src|href)="\//);
});

test("a hub that strips its prefix serves the page and the API below it", async () => {
    const handler = createApp();
    const hub = await serve((req, res) => {
        if (!req.url.startsWith("/ctl/")) return res.writeHead(404).end();
        req.url = req.url.slice("/ctl".length);
        handler(req, res);
    });
    try {
        const page = await request(hub.port, "GET", "/ctl/");
        assert.equal(page.status, 200);
        assert.match(page.text, /<html/i);
        const appInfo = await request(hub.port, "GET", "/ctl/api/app");
        assert.deepEqual(appInfo.json, { title: APP_CONFIG.title });
    } finally {
        await hub.close();
    }
});

// --- The guards ----------------------------------------------------------------------

test("the guards refuse a task name, an index and a dodo file with 400", async () => {
    const handler = prepare(makeRoot());
    const cases = [
        ["POST", "/api/run/a%20b", "Invalid task name"],
        ["POST", "/api/run/%E0%A4%A", "Invalid task name"],
        ["POST", "/api/run/hello?action=x", "Invalid action index"],
        ["POST", "/api/run/hello?action=", "Invalid action index"],
        ["POST", "/api/run/hello?file=other.py", "Invalid dodo file"],
        ["GET", "/api/tasks?file=../dodo.py", "Invalid dodo file"],
        ["POST", "/api/input/a;b", "Invalid task name"],
        ["POST", "/api/input/hello?action=-1", "Invalid action index"],
    ];
    for (const [method, url, error] of cases) {
        const r = await invoke(handler, method, url);
        assert.equal(r.status, 400, url);
        assert.deepEqual(JSON.parse(r.body), { error }, url);
    }
});

test("input for a task that does not run gets 404", async () => {
    const r = await invoke(prepare(makeRoot()), "POST", "/api/input/hello");
    assert.equal(r.status, 404);
    assert.deepEqual(JSON.parse(r.body), { error: "No running process for this task" });
});

// --- The list of the tasks ----------------------------------------------------------

test("the list gives the offered tasks in the order of the app config, with kind, text and invokes, and runs no action", async () => {
    const root = makeRoot();
    const r = await invoke(prepare(root), "GET", "/api/tasks?file=dodo.py");
    assert.equal(r.status, 200);
    const tasks = JSON.parse(r.body);
    assert.deepEqual(tasks.map((t) => `task_${t.name}`), OFFERED);
    const two = tasks.find((t) => t.name === "two");
    assert.deepEqual(two.actions, [{ kind: "cmd", text: "echo one" }, { kind: "cmd", text: "echo two" }]);
    const nested = tasks.find((t) => t.name === "nested");
    assert.deepEqual(nested.actions[0].invokes, { file: "dodo.py", as: "dodo.py", tasks: ["hello"] });
    assert.equal(fs.existsSync(path.join(root, "marker.txt")), false);
});

test("a dodo file that does not import gives 500 with the stderr of Python", async () => {
    const root = makeRoot();
    fs.writeFileSync(path.join(root, "dodo.py"), "raise RuntimeError('broken dodo')\n");
    const r = await invoke(prepare(root), "GET", "/api/tasks");
    assert.equal(r.status, 500);
    assert.match(JSON.parse(r.body).error, /RuntimeError: broken dodo/);
});

// --- The prerequisites ------------------------------------------------------------------

test("a task run with a prerequisite that has no run on record is refused with 409", async () => {
    const r = await invoke(prepare(makeRoot()), "POST", "/api/run/after");
    assert.equal(r.status, 409);
    assert.deepEqual(JSON.parse(r.body), {
        error: "Prerequisites not met",
        unmet: [{ file: "dodo.py", task: "hello", reason: "has no run on record" }],
    });
});

test("each cause of a prerequisite that is not met gives its reason", async () => {
    const now = new Date();
    const yesterday = new Date(now.getTime() - 36 * 3600 * 1000).toISOString();
    const earlier = new Date(now.getTime() - 60 * 1000).toISOString();
    const later = now.toISOString();
    const at = (root, task) => key(root, task);
    const scenarios = [
        [(root) => ({ [at(root, "hello")]: { status: "fail", start: earlier, end: earlier } }), /^failed at /],
        [(root) => ({ [at(root, "hello")]: { status: "pass", start: yesterday, end: yesterday, lastPass: yesterday } }), /, before today$/],
        [(root) => ({ [at(root, "hello")]: { status: "running", start: earlier } }), /^did not finish - the app stopped while it ran/],
    ];
    for (const [records, reason] of scenarios) {
        const root = makeRoot();
        fs.mkdirSync(path.join(root, ".doit-db"));
        fs.writeFileSync(path.join(root, ".doit-db", "records.json"), JSON.stringify(records(root)));
        const r = await invoke(prepare(root), "POST", "/api/run/after");
        assert.equal(r.status, 409);
        assert.match(JSON.parse(r.body).unmet[0].reason, reason);
    }
    // Out of date: after needs hello, hello needs two, and two passed after hello.
    const root = makeRoot({ doDoFiles: [{ path: "dodo.py", tasks: OFFERED, requires: { task_after: ["hello"], task_hello: ["two"] } }] });
    fs.mkdirSync(path.join(root, ".doit-db"));
    fs.writeFileSync(path.join(root, ".doit-db", "records.json"), JSON.stringify({
        [at(root, "hello")]: { status: "pass", start: earlier, end: earlier, lastPass: earlier },
        [at(root, "two")]: { status: "pass", start: later, end: later, lastPass: later },
    }));
    const r = await invoke(prepare(root), "POST", "/api/run/after");
    assert.equal(r.status, 409);
    assert.match(JSON.parse(r.body).unmet[0].reason, /^is out of date: hello last passed at .*, before its prerequisite two passed at /);
    // An item that is neither a name nor { file, task }.
    const odd = makeRoot({ doDoFiles: [{ path: "dodo.py", tasks: OFFERED, requires: { task_after: [42] } }] });
    const o = await invoke(prepare(odd), "POST", "/api/run/after");
    assert.equal(JSON.parse(o.body).unmet[0].reason, "is not a prerequisite this app can read");
});

test("the newer record of a peer app counts", async () => {
    const earlier = new Date(Date.now() - 60 * 1000).toISOString();
    const later = new Date().toISOString();
    const peer = fs.mkdtempSync(path.join(os.tmpdir(), "dodoctl-peer-"));
    dirs.push(peer);
    const root = makeRoot({ peerApps: [peer] });
    fs.mkdirSync(path.join(root, ".doit-db"));
    fs.writeFileSync(path.join(root, ".doit-db", "records.json"), JSON.stringify({
        [key(root, "hello")]: { status: "pass", start: earlier, end: earlier, lastPass: earlier },
    }));
    fs.mkdirSync(path.join(peer, ".doit-db"));
    fs.writeFileSync(path.join(peer, ".doit-db", "records.json"), JSON.stringify({
        [key(root, "hello")]: { status: "fail", start: later, end: later },
    }));
    const r = await invoke(prepare(root), "POST", "/api/run/after");
    assert.equal(r.status, 409);
    assert.match(JSON.parse(r.body).unmet[0].reason, /^failed at /);
});

test("a task that is running when the app prepares becomes fail and interrupted", () => {
    const start = new Date().toISOString();
    const root = makeRoot({}, null);
    fs.mkdirSync(path.join(root, ".doit-db"));
    fs.writeFileSync(path.join(root, ".doit-db", "records.json"), JSON.stringify({ [key(root, "hello")]: { status: "running", start } }));
    prepare(root);
    assert.deepEqual(readRecords(root)[key(root, "hello")], { status: "fail", start, end: start, interrupted: true });
});

// --- The runs (doit) ---------------------------------------------------------------------

test("a task run streams stdout, progress and one done, and writes the run record", async (t) => {
    const why = await needDoit();
    if (why) return t.skip(why);
    const root = makeRoot();
    const srv = await serve(prepare(root));
    try {
        const r = await stream(srv.port, "/api/run/hello?file=dodo.py");
        assert.equal(r.status, 200);
        assert.equal(r.headers["content-type"], "text/event-stream");
        assert.match(textOf(r.frames, "stdout"), /hello from doit/);
        const progress = r.frames.filter((f) => f.type === "progress").map((f) => `${f.task}${f.action === undefined ? "" : "#" + f.action}:${f.state}`);
        assert.deepEqual(progress, ["hello:start", "hello#0:start", "hello#0:pass", "hello:pass"]);
        assert.deepEqual(doneOf(r.frames), [{ type: "done", status: "Pass", code: 0 }]);
        assert.equal(r.frames[r.frames.length - 1].type, "done");
        const rec = await waitFor(() => (readRecords(root)[key(root, "hello")] || {}).status === "pass" && readRecords(root)[key(root, "hello")]);
        assert.equal(rec.status, "pass");
        assert.equal(rec.lastPass, rec.end);
        // Now the prerequisite of after is met.
        const after = await stream(srv.port, "/api/run/after");
        assert.equal(after.status, 200);
        assert.equal(doneOf(after.frames)[0].status, "Pass");
    } finally {
        await srv.close();
    }
});

test("force=1 runs a task whose prerequisite is not met", async (t) => {
    const why = await needDoit();
    if (why) return t.skip(why);
    const srv = await serve(prepare(makeRoot()));
    try {
        const r = await stream(srv.port, "/api/run/after?force=1");
        assert.equal(r.status, 200);
        assert.match(textOf(r.frames, "stdout"), /after/);
        assert.equal(doneOf(r.frames)[0].status, "Pass");
    } finally {
        await srv.close();
    }
});

test("an action run runs only action n, and writes no run record", async (t) => {
    const why = await needDoit();
    if (why) return t.skip(why);
    const root = makeRoot();
    const srv = await serve(prepare(root));
    try {
        const r = await stream(srv.port, "/api/run/two?action=1");
        const out = textOf(r.frames, "stdout");
        assert.match(out, /two/);
        assert.doesNotMatch(out, /one/);
        assert.equal(r.frames.some((f) => f.type === "progress"), false);
        assert.equal(doneOf(r.frames)[0].status, "Pass");
        const records = fs.existsSync(path.join(root, ".doit-db", "records.json")) ? readRecords(root) : {};
        assert.equal(key(root, "two") in records, false);
        const missing = await stream(srv.port, "/api/run/two?action=5");
        assert.match(textOf(missing.frames, "stderr"), /task two has no action 5 - it has 2/);
        assert.equal(doneOf(missing.frames)[0].status, "Fail");
    } finally {
        await srv.close();
    }
});

test("a task that fails ends with Fail, and the run record says fail", async (t) => {
    const why = await needDoit();
    if (why) return t.skip(why);
    const root = makeRoot();
    const srv = await serve(prepare(root));
    try {
        const r = await stream(srv.port, "/api/run/boom");
        assert.equal(doneOf(r.frames)[0].status, "Fail");
        const rec = await waitFor(() => (readRecords(root)[key(root, "boom")] || {}).status === "fail");
        assert.equal(rec, true);
    } finally {
        await srv.close();
    }
});

test("a line of input gets to a task that waits for it", async (t) => {
    const why = await needDoit();
    if (why) return t.skip(why);
    const srv = await serve(prepare(makeRoot()));
    try {
        let sent = null;
        const r = await stream(srv.port, "/api/run/ask", (frame) => {
            if (!sent && frame.type === "progress" && frame.action === 0 && frame.state === "start") {
                sent = request(srv.port, "POST", "/api/input/ask", { text: "abc\n" });
            }
        });
        assert.deepEqual((await sent).json, { ok: true });
        assert.match(textOf(r.frames, "stdout"), /got abc/);
        assert.equal(doneOf(r.frames)[0].status, "Pass");
    } finally {
        await srv.close();
    }
});

test("a closed connection stops the child process of its run", async (t) => {
    const why = await needDoit();
    if (why) return t.skip(why);
    const srv = await serve(prepare(makeRoot()));
    try {
        const started = Date.now();
        await stream(srv.port, "/api/run/sleepy", (frame, req) => {
            if (frame.type === "progress" && frame.action === 0 && frame.state === "start") req.destroy();
        }).catch(() => {});
        const gone = await waitFor(async () => (await request(srv.port, "POST", "/api/input/sleepy")).status === 404, 8000);
        assert.equal(gone, true);
        assert.ok(Date.now() - started < 15000);
    } finally {
        await srv.close();
    }
});

test("two runs started together each get a verdict and a database file of their own", async (t) => {
    const why = await needDoit();
    if (why) return t.skip(why);
    const root = makeRoot();
    const srv = await serve(prepare(root));
    try {
        const [a, b] = await Promise.all([stream(srv.port, "/api/run/hello"), stream(srv.port, "/api/run/two")]);
        for (const r of [a, b]) {
            assert.equal(doneOf(r.frames)[0].status, "Pass");
            assert.doesNotMatch(textOf(r.frames, "stderr"), /DatabaseException/);
        }
        const files = fs.readdirSync(path.join(root, ".doit-db"));
        assert.ok(files.some((f) => f.startsWith("dodo-hello.db")), files.join(","));
        assert.ok(files.some((f) => f.startsWith("dodo-two.db")), files.join(","));
    } finally {
        await srv.close();
    }
});

test("a task run writes the tasks of a nested doit call into the run record", async (t) => {
    const why = (await needDoit()) || (onPath("doit") ? false : "no doit command on PATH for the nested call");
    if (why) return t.skip(why);
    const root = makeRoot();
    const srv = await serve(prepare(root));
    try {
        const r = await stream(srv.port, "/api/run/nested");
        assert.equal(doneOf(r.frames)[0].status, "Pass");
        assert.match(textOf(r.frames, "stdout"), /hello from doit/);
        const rec = await waitFor(() => {
            const all = readRecords(root);
            return all[key(root, "nested")] && all[key(root, "hello")] && all[key(root, "hello")].status === "pass" ? all : null;
        });
        assert.ok(rec, "the run record has nested and hello");
        assert.equal(rec[key(root, "nested")].status, "pass");
    } finally {
        await srv.close();
    }
});
