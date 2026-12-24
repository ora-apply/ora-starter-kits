@echo off
REM Double-click this file to check your GitHub Pages profile.
REM It uses Python 3, which you installed for the earlier steps.
setlocal
cd /d "%~dp0"
title Check my page

where python >nul 2>nul
if errorlevel 1 (
  echo Python was not found. Please install Python 3 from https://www.python.org/downloads/
  echo and tick "Add python.exe to PATH" during installation.
  pause
  exit /b 1
)

if not "%~1"=="" (
  python validate_page.py %*
  echo.
  pause
  exit /b %errorlevel%
)

echo ============================================
echo   Check my page
echo ============================================
echo.
echo   1 = Step 1: my live empty page with my name
echo   2 = Step 2: my page with About + LinkedIn + photo + CV (files on this computer)
echo   3 = Step 2: files on this computer AND my live page
echo.
set /p choice="Type 1, 2 or 3 and press Enter: "

if "%choice%"=="1" goto step1
if "%choice%"=="2" goto step2
if "%choice%"=="3" goto step3
echo Please type 1, 2 or 3.
pause
exit /b 1

:step1
set /p user="Type your GitHub username and press Enter: "
python validate_page.py --step 1 --url https://%user%.github.io
goto end

:step2
python validate_page.py --step 2
goto end

:step3
set /p user="Type your GitHub username and press Enter: "
python validate_page.py --step 2 --url https://%user%.github.io
goto end

:end
echo.
pause
