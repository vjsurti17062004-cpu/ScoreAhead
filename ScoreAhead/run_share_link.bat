@echo off
title ScoreAhead — Mobile Phone Live Share
color 0B
echo ===============================================================================
echo            ScoreAhead: 1-Click Mobile Phone Link Generator
echo       Lokmanya Institute of Management and Computer Applications (GTU: 581)
echo ===============================================================================
echo.
echo [1/2] Starting ScoreAhead Server...
start /b python app.py >nul 2>&1
timeout /t 3 /nobreak >nul

echo [2/2] Generating Secure Mobile Link...
echo.
echo ===============================================================================
echo   Copy or type this HTTPS link on your Mobile Phone Browser (Chrome/Safari):
echo ===============================================================================
echo.
ssh -o StrictHostKeyChecking=no -R 80:localhost:5000 nokey@localhost.run
pause
