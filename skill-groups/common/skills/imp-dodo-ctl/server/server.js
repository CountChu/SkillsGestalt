// Owns the address (design 2.1). Loading this file starts nothing -- the listen
// sits behind require.main === module, so app.js can be required by a host.

const fs = require("fs");
const path = require("path");
const { createApp } = require("./app");

function main() {
    const configPath = path.join(__dirname, "app.config.json");
    const { serverPort, title } = JSON.parse(fs.readFileSync(configPath, "utf8"));
    const app = createApp({ root: __dirname, configPath });
    app.listen(serverPort, () => {
        console.log(`${title || "DodoCtl"} running at http://localhost:${serverPort}`);
    });
}

if (require.main === module) {
    main();
}

module.exports = { main };
