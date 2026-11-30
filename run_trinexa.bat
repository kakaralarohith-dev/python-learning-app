@echo off
title TriNexa Desktop Academy
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" trinexa_app.py
) else (
    python trinexa_app.py
)
pause
