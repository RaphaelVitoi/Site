@echo off
rem Windows launcher: Orca recipe scripts are bash; run the sibling .sh under Git Bash.
rem stdin/stdout pass through untouched (lifecycle payloads travel on stdin).
setlocal
set "BASH="
if exist "%ProgramFiles%\Git\bin\bash.exe" set "BASH=%ProgramFiles%\Git\bin\bash.exe"
if not defined BASH if exist "%LOCALAPPDATA%\Programs\Git\bin\bash.exe" set "BASH=%LOCALAPPDATA%\Programs\Git\bin\bash.exe"
if not defined BASH set "BASH=bash"
"%BASH%" "%~dp0vercel-base-snapshot.sh" %*
exit /b %ERRORLEVEL%
