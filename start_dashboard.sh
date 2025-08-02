#!/bin/bash

echo "========================================"
echo "    VC Portfolio Dashboard Server"
echo "========================================"
echo

# Change to script directory
cd "$(dirname "$0")"

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3 from https://python.org"
    exit 1
fi

echo "Starting dashboard server..."
echo
python3 run_server.py

echo
echo "Server stopped."
read -p "Press Enter to exit..."