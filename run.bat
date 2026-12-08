@echo off
REM Starts AI GYM TRAINER using the project venv (run setup.bat first).
cd /d "%~dp0"
if not exist venv\Scripts\python.exe (
    echo The virtual environment is missing. Run setup.bat first.
    pause
    exit /b 1
)
venv\Scripts\python main.py
if errorlevel 1 pause
