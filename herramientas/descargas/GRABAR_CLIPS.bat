@echo off
chcp 65001 >nul
echo Grabando con OBS los clips de YouTube de lista.txt.
echo No toques el mouse ni el teclado mientras graba (podes irte).
echo.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0grabar.ps1"
echo.
pause
