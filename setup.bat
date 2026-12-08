@echo off
REM One-time setup: creates the project's single venv and installs the core dependencies.
cd /d "%~dp0"
if not exist venv\Scripts\python.exe (
    echo Creating virtual environment...
    python -m venv venv || goto :fail
)
venv\Scripts\python -m pip install --upgrade pip
venv\Scripts\python -m pip install -r requirements.txt || goto :fail
echo.
echo Setup finished. Start the app with run.bat. For camera rep counting run setup_camera.bat, and for spoken cues and voice commands run setup_voice.bat (both optional).
pause
exit /b 0
:fail
echo.
echo Setup failed. Check that Python 3 is installed and on PATH, and that you are online.
pause
exit /b 1
