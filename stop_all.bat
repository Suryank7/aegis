@echo off
echo Stopping Aegis System...

taskkill /F /IM python.exe /T
taskkill /F /IM node.exe /T

echo All Aegis processes stopped.
pause
