@echo off
rem Start AppDock: the control port and each dock of the registry.
cd /d "%~dp0"
node server.js %*
