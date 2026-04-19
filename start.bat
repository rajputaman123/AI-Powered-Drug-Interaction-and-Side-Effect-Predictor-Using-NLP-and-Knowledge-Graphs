@echo off
echo 🧬 Starting RxGuard AI — Drug Interaction Predictor
echo ==================================================

echo.
echo Starting Flask Backend on port 5000...
cd backend
start "RxGuard Backend" cmd /k "pip install -r requirements.txt && python app.py"

timeout /t 3 /nobreak > nul

echo.
echo Starting React Frontend on port 3000...
cd ..\frontend
start "RxGuard Frontend" cmd /k "npm install && npm start"

echo.
echo ==================================================
echo App will open at: http://localhost:3000
echo API running at:   http://localhost:5000
echo ==================================================
echo.
echo Close the terminal windows to stop the servers.
pause
