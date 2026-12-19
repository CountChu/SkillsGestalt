"use strict";
// Unit tests of server.js. Node standard library only:
//   node --test tests/server.test.js
// The port is the port of app.config.json, read and never written, so the test
// passes on a copy whose port is different.

const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("fs");
const http = require("http");
const path = require("path");
const { spawn, spawnSync } = require("child_process");

const APP_DIR = path.join(__dirname, "..");
const { port, title } = JSON.parse(fs.readFileSync(path.join(APP_DIR, "app.config.json"), "utf8"));

test("requiring server.js starts nothing", () => {
    const r = spawnSync(process.execPath, ["-e", "const s = require('./server.js'); console.log(typeof s.main)"],
        { cwd: APP_DIR, encoding: "utf8", timeout: 20000 });
    assert.equal(r.error, undefined, "the process ended by itself");
    assert.equal(r.status, 0, r.stderr);
    assert.equal(r.stdout.trim(), "function");
});

test("node server.js listens on the port of app.config.json and answers /healthz", async () => {
    const child = spawn(process.execPath, ["server.js"], { cwd: APP_DIR, stdio: ["ignore", "pipe", "pipe"] });
    let out = "";
    child.stdout.on("data", (b) => (out += b));
    child.stderr.on("data", (b) => (out += b));
    try {
        const line = `${title || "DodoCtl"} running at http://localhost:${port}`;
        const until = Date.now() + 20000;
        while (!out.includes(line) && child.exitCode === null && Date.now() < until) {
            await new Promise((r) => setTimeout(r, 100));
        }
        assert.ok(out.includes(line), `start line not seen: ${out}`);
        const health = await new Promise((resolve, reject) => {
            http.get({ host: "127.0.0.1", port, path: "/healthz" }, (res) => {
                let text = "";
                res.on("data", (b) => (text += b));
                res.on("end", () => resolve({ status: res.statusCode, json: JSON.parse(text) }));
            }).on("error", reject);
        });
        assert.equal(health.status, 200);
        assert.equal(health.json.port, port);
        assert.equal(health.json.root, path.resolve(APP_DIR));
    } finally {
        child.kill();
    }
});
