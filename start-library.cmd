@echo off
cd /d "%~dp0"
where py >nul 2>&1
if errorlevel 1 (
 python web.py
) else (
 py -3 web.py
)
pause
