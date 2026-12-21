@echo off
cd /d "%~dp0"
"runtime\python.exe" -B -c "import sys,runpy;sys.path.insert(0,'website');runpy.run_path('website/check.py')"
pause
