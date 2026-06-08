@echo off
echo Starting Backend Server...
start "" cmd /k "cd backend && python app.py"

echo Opening Frontend...
timeout /t 2 >nul
start "" "frontend\index.html"
echo All services started! You can now use the app.
