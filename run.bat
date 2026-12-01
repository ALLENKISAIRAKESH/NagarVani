@echo off
echo ====================================================
echo Starting NagarVani - Voice Engine
echo Open in browser: http://localhost:8000
echo (Do NOT use http://0.0.0.0:8000 in Windows Chrome)
echo ====================================================
start "" cmd /c "timeout /t 2 /nobreak >nul && start http://localhost:8000"
py -3.11 -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --reload
pause
