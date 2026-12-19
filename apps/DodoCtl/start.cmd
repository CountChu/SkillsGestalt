@echo off
rem Start DodoCtl on the port of app.config.json.
cd /d "%~dp0"
node server.js %*
