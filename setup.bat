@echo off
REM SmartCare AI Platform - Setup Script for Windows

echo ========================================
echo SmartCare AI Healthcare Platform Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher
    pause
    exit /b 1
)

echo [1/4] Python found!
echo.

REM Navigate to backend directory
cd backend

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo [2/4] Creating Python virtual environment...
    python -m venv venv
) else (
    echo [2/4] Virtual environment already exists
)
echo.

REM Activate virtual environment and install dependencies
echo [3/4] Installing Python dependencies...
call venv\Scripts\activate.bat
pip install -r requirements.txt
echo.

REM Initialize database
echo [4/4] Initializing database with sample data...
python init_db.py
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To start the backend server, run:
echo   cd backend
echo   .\venv\Scripts\Activate
echo   python app.py
echo.
echo Backend will run on http://localhost:5000
echo.

pause
