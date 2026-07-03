#!/bin/bash
# Double-click this file on a Mac to open the Commons Assessment Checker.
# It needs no installation. If Python happens to be available it serves the
# page locally (most reliable); otherwise it just opens the HTML file.

cd "$(dirname "$0")"
FILE="Commons_VI_FI_QI_finder.html"

if command -v python3 >/dev/null 2>&1; then
    echo "Starting a local server at http://127.0.0.1:8000"
    echo "Keep this window open while using the tool. Press Ctrl+C to stop."
    ( sleep 1; open "http://127.0.0.1:8000/$FILE" ) &
    python3 -m http.server 8000
else
    echo "Opening $FILE in your default browser."
    open "$FILE"
fi
