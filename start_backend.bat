@echo off
echo Starting SQLForge LiveOps Backend...
echo.
echo Make sure you have:
echo 1. Run all SQL scripts in SSMS (01-05)
echo 2. Created the SQLForgeLiveOps database
echo.
cd /d "%~dp0"
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
pause

