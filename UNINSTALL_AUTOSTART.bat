@echo off
TITLE Uninstall Jarvis Windows Auto-Start
COLOR 0C

set "STARTUP_DIR=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup"
set "VBS_TARGET=%STARTUP_DIR%\JarvisAutonomousAssistant.vbs"

if exist "%VBS_TARGET%" (
    del "%VBS_TARGET%"
    echo [OK] Jarvis has been removed from Windows Startup.
) else (
    echo [i] Jarvis was not found in Windows Startup.
)
echo.
pause
