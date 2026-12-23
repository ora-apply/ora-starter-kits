@echo off
REM Double-click this file on Windows to run all tests and build the reports.
cd /d "%~dp0"
python run_tests.py
echo.
echo Open output\report.html in your browser to see the detailed report.
pause
