@echo off
REM Google Jobs Scraper Startup Script for Windows

echo 🚀 Starting Google Jobs Scraper...
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -q -r requirements.txt

echo.
echo ✅ Dependencies installed!
echo.
echo 🌐 Starting server at http://localhost:8000
echo Press Ctrl+C to stop the server
echo.

REM Start the server
python main.py
