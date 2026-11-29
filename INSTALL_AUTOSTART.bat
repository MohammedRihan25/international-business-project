@echo off
TITLE Install Jarvis Windows Auto-Start
COLOR 0A

echo ================================================================
echo    JARVIS WINDOWS AUTO-START INSTALLER
echo    Founder: Md Rihan ^| ApexLeads AI ^& FolliRoot Labs
echo ================================================================
echo.

set "STARTUP_DIR=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup"
set "VBS_TARGET=%STARTUP_DIR%\JarvisAutonomousAssistant.vbs"
set "BATCH_PATH=%~dp0START_AI_ASSISTANT.bat"

echo Installing invisible background boot service to:
echo %VBS_TARGET%
echo.

(
echo Set WshShell = CreateObject^("WScript.Shell"^)
echo WshShell.Run chr^(34^) ^& "%BATCH_PATH%" ^& Chr^(34^), 0
echo Set WshShell = Nothing
) > "%VBS_TARGET%"

if exist "%VBS_TARGET%" (
    echo ================================================================
    echo [OK] SUCCESS: Jarvis is now installed in Windows Startup!
    echo.
    echo Every time your laptop boots up:
    echo 1. Jarvis starts silently in the background (zero popup windows).
    echo 2. Pings your Telegram instantly with a full process status briefing.
    echo 3. Listens for your voice notes and speaks back with audio!
    echo ================================================================
) else (
    echo [!] Failed to install into Startup directory.
)
echo.
pause
