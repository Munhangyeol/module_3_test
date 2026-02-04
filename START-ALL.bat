@echo off
echo ========================================
echo  Firewall Monitor - Full Stack
echo ========================================
echo.
echo This will start both backend and frontend servers.
echo.
echo Backend:  http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo Two command windows will open.
echo Press any key to continue...
pause > nul

echo.
echo Starting backend server...
start "Firewall Monitor - Backend" cmd /k "cd /d %~dp0 && start-backend.bat"

timeout /t 3 /nobreak > nul

echo Starting frontend server...
start "Firewall Monitor - Frontend" cmd /k "cd /d %~dp0 && start-frontend.bat"

echo.
echo ========================================
echo  Servers are starting!
echo ========================================
echo.
echo Backend:  http://localhost:8000/docs
echo Frontend: http://localhost:3000
echo.
echo Check the opened windows for status.
echo Close this window when done.
echo.

pause
