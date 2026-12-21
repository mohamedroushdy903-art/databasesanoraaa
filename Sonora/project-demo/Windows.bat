@echo off
cd /d "%~dp0"
"runtime\python.exe" -B "website\server.py"
if errorlevel 1 pause
