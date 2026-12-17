@echo off
setlocal
cd /d "%~dp0"
set "PYTHON_EXE=python"
set "MAP_ROOT="
if defined DSGBALINK_TOOLCHAINS if exist "%DSGBALINK_TOOLCHAINS%\esp-idf-v5.5.6\tools\idf.py" for %%I in ("%DSGBALINK_TOOLCHAINS%\..") do set "MAP_ROOT=%%~fI"
if exist "%~dp0toolchains\esp-idf-v5.5.6\tools\idf.py" set "MAP_ROOT=%~dp0"
if exist "%~dp0..\download-play-esp32s-port\toolchains\esp-idf-v5.5.6\tools\idf.py" set "MAP_ROOT=%~dp0..\download-play-esp32s-port"
if not defined MAP_ROOT if exist "C:\Espressif\python_env\idf5.5_py3.11_env\Scripts\python.exe" set "PYTHON_EXE=C:\Espressif\python_env\idf5.5_py3.11_env\Scripts\python.exe"
if defined MAP_ROOT (
  if exist X:\ (
    echo X: is already in use. Free X: before building with the bundled toolchain.
    pause
    exit /b 1
  )
  subst X: "%MAP_ROOT%"
  if errorlevel 1 (
    echo Could not create the temporary X: toolchain mapping.
    pause
    exit /b 1
  )
  set "S3_TOOLCHAIN_DRIVE=X:\"
  if exist "%MAP_ROOT%\toolchains\idf-tools\python_env\idf5.5_py3.11_env\Scripts\python.exe" set "PYTHON_EXE=%MAP_ROOT%\toolchains\idf-tools\python_env\idf5.5_py3.11_env\Scripts\python.exe"
)
"%PYTHON_EXE%" build_gui.py
set BUILD_EXIT=%ERRORLEVEL%
if defined MAP_ROOT subst X: /D
if not "%BUILD_EXIT%"=="0" pause
exit /b %BUILD_EXIT%
