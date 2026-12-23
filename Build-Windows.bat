@echo off
cd /d "%~dp0"
py -3 -X utf8 configure.py
if errorlevel 1 echo Build failed. Do not deploy an older publish folder.
pause
