@echo off
chcp 65001 >nul
echo Grabando con OBS los clips de YouTube de lista.txt (deja OBS abierto).
echo Antes junta las fotos de Facebook que estan en Descargas.
echo Podes seguir usando la PC mientras graba.
echo.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0grabar.ps1"
echo.
pause
