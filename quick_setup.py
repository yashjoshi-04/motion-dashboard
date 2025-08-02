import os
import subprocess
import sys

def install_packages():
    """Install required packages"""
    packages = ['streamlit', 'pandas', 'plotly', 'numpy', 'openpyxl']
    
    print("Installing required packages...")
    for package in packages:
        print(f"Installing {package}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])

def create_startup_files():
    """Create platform-specific startup files"""
    
    # Windows batch file
    bat_content = '''@echo off
title VC Portfolio Dashboard Server
echo.
echo ========================================
echo    VC Portfolio Dashboard Server
echo ========================================
echo.

cd /d "%~dp0"

echo Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

echo Starting dashboard server...
echo.
python run_server.py

echo.
echo Server stopped. Press any key to exit...
pause'''
    
    with open('start_dashboard.bat', 'w') as f:
        f.write(bat_content)
    
    # Mac/Linux shell script
    sh_content = '''#!/bin/bash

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
read -p "Press Enter to exit..."'''
    
    with open('start_dashboard.sh', 'w') as f:
        f.write(sh_content)
    
    # Make shell script executable on Unix systems
    if os.name != 'nt':  # Not Windows
        os.chmod('start_dashboard.sh', 0o755)

def main():
    print("🚀 VC Dashboard Quick Setup")
    print("=" * 40)
    
    try:
        print("1. Installing Python packages...")
        install_packages()
        
        print("2. Creating startup scripts...")
        create_startup_files()
        
        print("\n✅ Setup complete!")
        print("\n📋 Next steps:")
        print("1. Run: python set_password.py")
        print("2. Update the hash in Dashboard.py")
        print("3. Double-click start_dashboard.bat (Windows) or run ./start_dashboard.sh (Mac/Linux)")
        
    except Exception as e:
        print(f"❌ Error during setup: {str(e)}")
        print("Please install packages manually: pip install streamlit pandas plotly numpy openpyxl")

if __name__ == "__main__":
    main()