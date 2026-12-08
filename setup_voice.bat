@echo off
REM Optional: installs the voice libraries and downloads the offline speech model (needs internet, run once).
cd /d "%~dp0"
if not exist venv\Scripts\python.exe (
    echo The virtual environment is missing. Run setup.bat first.
    pause
    exit /b 1
)
venv\Scripts\python scripts\setup_voice.py
pause
