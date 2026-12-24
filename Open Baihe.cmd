@echo off
setlocal
cd /d "%~dp0"
if not exist "model\separate.gguf" goto setup
if not exist "runtime\llama-server.exe" goto setup
python -B desk.py
if errorlevel 1 pause
exit /b
:setup
echo Run python fetch.py in this folder first. Read GUIDE.md for setup.
pause
exit /b 1
