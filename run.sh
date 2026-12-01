#!/bin/bash
echo "===================================================="
echo "Starting NagarVani - Voice Engine on Port 8000"
echo "===================================================="
python3 -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --reload
