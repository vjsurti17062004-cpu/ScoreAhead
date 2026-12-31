@echo off
title ScoreAhead — Student Academic Performance & SPI Prediction System
color 0B
echo ===============================================================================
echo             ScoreAhead: Student Academic Performance & SPI Prediction
echo       Lokmanya Institute of Management and Computer Applications (GTU: 581)
echo ===============================================================================
echo.

:: Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in your system PATH!
    echo Please install Python 3.10+ from python.org and try again.
    pause
    exit /b 1
)

:: Set working directory to script location
cd /d "%~dp0"

echo [1/2] Initializing database and demo data...
python -c "from app import app, db, seed_demo_data; app.app_context().push(); db.create_all(); seed_demo_data()" >nul 2>&1

echo [2/2] Launching ScoreAhead Portal...
echo.
echo ===============================================================================
echo   ScoreAhead is now LIVE on ALL Devices!
echo   * Laptop Browser     : http://127.0.0.1:5000
echo   * Phone / Tablet     : Open the Wi-Fi Mobile URL shown below on your phone!
echo.
echo   Evaluation Fast-Pass Logins:
echo     * Lead Dev (Abhishek) : 255810694005 / demo123 (GTU Sem 3 Distinction)
echo     * Co-Dev (Vaishnavi)  : 255810694118 / demo123 (GTU Sem 3 Distinction)
echo     * At-Risk Case Study  : 255810694099 / demo123 (GTU Ordinance Alert)
echo     * Faculty / Admin     : admin        / admin123
echo ===============================================================================
echo.
echo Running server... (Press Ctrl+C to stop)
python app.py
pause
