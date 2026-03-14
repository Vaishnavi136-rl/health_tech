@echo off
echo ============================================
echo Starting SmartCare AI Backend Server
echo ============================================
cd /d "%~dp0backend"
echo Current directory: %CD%
echo Starting Flask on port 5000...
echo.
python app.py
pause
