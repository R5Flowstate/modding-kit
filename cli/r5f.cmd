@echo off
setlocal
if defined R5F_PYTHON goto use_env
where py >nul 2>nul
if errorlevel 1 goto use_python
py -3 -I "%~dp0cli.py" %*
exit /b %ERRORLEVEL%
:use_env
"%R5F_PYTHON%" -I "%~dp0cli.py" %*
exit /b %ERRORLEVEL%
:use_python
python -I "%~dp0cli.py" %*
exit /b %ERRORLEVEL%
