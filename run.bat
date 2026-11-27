@echo off
title RajCord 5.2 - Cracked by @siddhu.v2
echo [*] Launching RajCord 5.2 via runner...
python runner.py
if %errorlevel% neq 0 (
    echo.
    echo [!] Direct launch failed, trying py...
    py runner.py
)
pause
