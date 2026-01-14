@echo off
echo Starting SQLForge LiveOps Frontend...
echo.
cd /d "%~dp0\frontend"
python -m http.server 8080
pause

