@echo off
echo ========================================
echo   Game Ranking Dashboard - Quick Start
echo ========================================
echo.

echo [1/2] Starting API Server...
start "API Server" cmd /k "python server.py"
timeout /t 2 /nobreak >nul

echo [2/2] Opening Dashboard...
start index.html

echo.
echo ========================================
echo   Dashboard is ready!
echo   API Server: http://localhost:8080
echo ========================================
echo.
echo Press any key to exit...
pause >nul
