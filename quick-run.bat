@echo off
REM ========================================
REM SmartCare AI - One-Click Setup & Run
REM ========================================

echo.
echo =====================================================
echo   SmartCare AI Healthcare Platform - Quick Start
echo =====================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed!
    echo.
    echo Please install Python first:
    echo 1. Go to: https://www.python.org/downloads/
    echo 2. Download Python 3.8 or higher
    echo 3. During installation, CHECK "Add Python to PATH"
    echo 4. Run this script again
    echo.
    pause
    exit /b 1
)

echo [OK] Python found!
python --version
echo.

REM Navigate to backend
cd backend

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo [Step 1/4] Creating virtual environment...
    python -m venv venv
    echo [OK] Virtual environment created
) else (
    echo [OK] Virtual environment already exists
)
echo.

REM Activate virtual environment
echo [Step 2/4] Activating virtual environment...
call venv\Scripts\activate.bat
echo [OK] Virtual environment activated
echo.

REM Install dependencies
echo [Step 3/4] Installing Python packages...
echo This may take 2-3 minutes...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install dependencies
    pause
    exit /b 1
)
echo [OK] Dependencies installed
echo.

REM Initialize database
echo [Step 4/4] Initializing database with sample patients...
python init_db.py
if %errorlevel% neq 0 (
    echo [ERROR] Failed to initialize database
    pause
    exit /b 1
)
echo.

echo =====================================================
echo   Setup Complete! Starting server...
echo =====================================================
echo.
echo Backend will run on: http://localhost:5000
echo.
echo Test it by opening your browser to:
echo   http://localhost:5000/api/health
echo.
echo Press Ctrl+C to stop the server
echo.
echo Starting Flask server...
echo.

python app.py

pause
