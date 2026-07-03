@echo off
REM Double-click this file on Windows to open the Commons Assessment Checker.
REM It needs no installation. If Python is available it serves the page
REM locally (most reliable); otherwise it just opens the HTML file.

cd /d "%~dp0"
set FILE=Commons_VI_FI_QI_finder.html

where python >nul 2>&1
if %errorlevel%==0 (
    echo Starting a local server at http://127.0.0.1:8000
    echo Keep this window open while using the tool. Press Ctrl+C to stop.
    start "" http://127.0.0.1:8000/%FILE%
    python -m http.server 8000
) else (
    echo Opening %FILE% in your default browser.
    start "" "%FILE%"
)
