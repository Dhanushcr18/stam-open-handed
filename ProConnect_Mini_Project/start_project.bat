@echo off
echo Starting ProConnect - Professional Networking Platform...

start "ProConnect Backend (Flask)" cmd /k "cd /d %~dp0backend && python run.py"
timeout /t 3 /nobreak >nul
start "ProConnect Frontend (React + Vite)" cmd /k "cd /d %~dp0frontend && npm run dev"

echo.
echo ProConnect Backend  : http://127.0.0.1:5000
echo ProConnect Frontend : http://127.0.0.1:5173
echo.
pause
