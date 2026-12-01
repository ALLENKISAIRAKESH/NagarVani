@echo off
echo ====================================================
echo Starting NagarVani - Voice Engine on Port 8000
echo ====================================================
py -3.11 -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --reload
pause
