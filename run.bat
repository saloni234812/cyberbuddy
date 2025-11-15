@echo off
setlocal
REM Simple launcher for the CyberBuddy app

REM Create a venv if desired (optional)
REM python -m venv .venv
REM call .venv\Scripts\activate

REM Install deps if needed
REM pip install -r requirements.txt

uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
