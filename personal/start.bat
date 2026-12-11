@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe py -3 -m venv .venv
if errorlevel 1 goto failed
.venv\Scripts\python.exe -m pip install "PyJWT[crypto]>=2.10,<3" "pypdf>=6,<8"
if errorlevel 1 goto failed
.venv\Scripts\python.exe server.py
:failed
pause
