@echo off
title VC Portfolio Dashboard Server
echo.
echo ========================================
echo    VC Portfolio Dashboard Server
echo ========================================
echo.

cd /d "%~dp0"

echo Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

echo Starting dashboard server...
echo.
python run_server.py

echo.
echo Server stopped. Press any key to exit...
pause