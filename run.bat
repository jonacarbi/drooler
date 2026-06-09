@echo off
REM DABC Wallet Analyzer - Windows Run Script
REM ==========================================

echo 🎯 DABC Wallet Analyzer v1.0.0
echo ==============================

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: Python not found. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install/update dependencies
echo 📥 Installing dependencies...
pip install -q --upgrade pip
pip install -q -r requirements.txt

REM Run the analyzer
echo 🚀 Starting DABC Wallet Analyzer...
echo.

if "%~1"=="" (
    REM Interactive mode
    set PYTHONPATH=%cd%\src
    python main.py
) else (
    REM CLI mode with arguments
    set PYTHONPATH=%cd%\src
    python -m dabc_analyzer.cli %*
)

pause