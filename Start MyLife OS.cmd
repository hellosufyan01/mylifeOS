@echo off
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" goto run
py -m venv .venv
if errorlevel 1 goto failed
:run
".venv\Scripts\python.exe" -c "import flask, flask_sqlalchemy" >nul 2>&1
if errorlevel 1 goto install
goto launch
:install
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto failed
:launch
start "" http://127.0.0.1:5000
".venv\Scripts\python.exe" app.py
pause
exit /b
:failed
echo Setup failed. Check that Python is installed and try again.
pause

