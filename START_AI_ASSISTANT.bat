@echo off
TITLE Jarvis AI Executive Assistant (ApexLeads AI & FolliRoot Labs)
COLOR 0A

echo ================================================================
echo    JARVIS AI EXECUTIVE ASSISTANT (COMMANDER CO-PILOT)
echo    Founder: Md Rihan ^| ApexLeads AI ^& FolliRoot Labs
echo ================================================================
echo.

cd /d "%~dp0\automation"

python assistant_bot.py
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [!] Bot stopped or Bot Token missing.
    echo Edit automation\.env and paste your Telegram Bot Token.
    echo.
    pause
)
