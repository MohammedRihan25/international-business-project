@echo off
TITLE LinkedIn 1-Time Session Setup (Jarvis)
COLOR 0B

echo ================================================================
echo    LINKEDIN 1-TIME SECURE LOGIN SETUP
echo    Founder: Md Rihan ^| ApexLeads AI
echo ================================================================
echo.
echo A visible browser window will open.
echo 1. Log in to your LinkedIn account normally.
echo 2. Once your home feed appears, return to this terminal.
echo 3. Press Enter to permanently save your session.
echo.

cd /d "%~dp0\automation"
python linkedin_engine.py setup

pause
