@echo off
setlocal
pushd "%~dp0" || exit /b 1
set "runner=python"
python -B -c "import sys; sys.exit(not (sys.version_info >= (3,11) and sys.maxsize > 2**32))" >nul 2>&1
if not errorlevel 1 goto ready
set "runner=py -3"
py -3 -B -c "import sys; sys.exit(not (sys.version_info >= (3,11) and sys.maxsize > 2**32))" >nul 2>&1
if not errorlevel 1 goto ready
echo Install Python 3.11 or later ^(Windows x64^) with pip and Tcl/Tk from python.org.
popd
pause
exit /b 1
:ready
%runner% -B -X utf8 write_gui.py
set "rc=%errorlevel%"
popd
if not "%rc%"=="0" pause
exit /b %rc%
