@echo off
echo Setting up Pakify for you...
echo.

:: Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python is not installed or not in PATH! Please install Python from https://www.python.org/downloads/
    pause
    exit /b
)

:: Create virtual environment if it doesn't exist
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

:: Activate the virtual environment
call venv\Scripts\activate

:: Install requirements
echo Installing dependencies...
pip install -r requirements.txt

:: Start the app and open the browser
echo.
echo =========================================
echo   Starting Pakify... Opening Browser!
echo =========================================
echo.
start http://localhost:5000
python app.py

pause
