@echo off
setlocal

if not exist .venv\Scripts\python.exe (
  echo [ERROR] .venv not found. Create it with: python -m venv .venv
  exit /b 1
)

.venv\Scripts\python main.py
