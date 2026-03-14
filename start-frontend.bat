@echo off
echo ============================================
echo Starting SmartCare AI Frontend Server
echo ============================================
cd /d "%~dp0frontend"
echo Current directory: %CD%
echo Starting Vite dev server on port 5173...
echo.
npm run dev
pause
