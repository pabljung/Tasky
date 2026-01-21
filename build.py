#!/usr/bin/env python3
"""
Build script for Tasky - Creates a standalone executable using PyInstaller
"""

import os
import subprocess
import sys
from pathlib import Path

def main():
    """Build Tasky into a standalone executable"""
    
    print("Building Premium Tasky executable...")
    
    # Check if PyInstaller is installed
    try:
        import PyInstaller
        print("PyInstaller found")
    except ImportError:
        print("PyInstaller not found. Installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
        print("PyInstaller installed")
    
    # Build options
    app_name = "Tasky"
    main_script = "app.py"
    icon_path = "tasky.ico"  # Use tasky.ico as the application icon
    
    # PyInstaller command
    cmd = [
        "pyinstaller",
        "--onefile",                    # Create single executable
        "--windowed",                   # Hide console window
        "--name", app_name,             # Name of the executable
        "--distpath", "dist",           # Output directory
        "--workpath", "build",          # Build directory
        "--specpath", ".",              # Spec file location
        "--clean",                      # Clean previous builds
        "--hidden-import", "PySide6.QtCore",
        "--hidden-import", "PySide6.QtWidgets", 
        "--hidden-import", "PySide6.QtGui",
        "--add-data", "ui;ui",          # Include UI directory
        "--add-data", "tasky.ico;.",    # Include icon file
        main_script
    ]
    
    # Add icon if available
    if icon_path and Path(icon_path).exists():
        cmd.extend(["--icon", icon_path])
    
    print(f"Running command: {' '.join(cmd)}")
    
    try:
        # Run PyInstaller
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print("Build completed successfully!")
        
        # Check if executable was created
        exe_path = Path(f"dist/{app_name}.exe")
        if exe_path.exists():
            print(f"Executable created: {exe_path.absolute()}")
            print(f"File size: {exe_path.stat().st_size / (1024*1024):.1f} MB")
        else:
            print("Executable not found")
            
    except subprocess.CalledProcessError as e:
        print(f"Build failed with error:")
        print(e.stderr)
        return False
    
    print("\nTasky build complete!")
    print(f"You can find the executable in: {Path('dist').absolute()}")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
