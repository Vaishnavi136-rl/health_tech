@echo off
REM SmartCare AI Platform - Run Backend Server

echo ========================================
echo Starting SmartCare AI Backend Server
echo ========================================
echo.

cd backend

REM Activate virtual environment
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
) else (
    echo ERROR: Virtual environment not found!
    echo Please run setup.bat first
    pause
    exit /b 1
)

echo Starting Flask server on http://localhost:5000
echo Press Ctrl+C to stop the server
echo.

python app.py

pause
