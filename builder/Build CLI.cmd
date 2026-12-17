@echo off
setlocal
cd /d "%~dp0"
python build.py %*
set BUILD_EXIT=%ERRORLEVEL%
exit /b %BUILD_EXIT%
