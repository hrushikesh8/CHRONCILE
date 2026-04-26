@echo off
:: ==========================================
:: CHRONICLE v2.0 - PYINSTALLER BUILD SCRIPT
:: ==========================================
:: This script automates the compilation of the Python source code 
:: into a production-ready Windows executable (.exe) file.

echo ========================================================
echo   🎬 IGNITING CHRONICLE v2.0 BUILD ENGINE
echo ========================================================
echo.

:: STEP 1: Clean up old build artifacts to prevent file corruption
echo [1/3] Cleaning up old build files...
rmdir /s /q build
rmdir /s /q dist
del /q *.spec

echo.
:: STEP 2: Run the PyInstaller compiler with strict UI flags
:: --noconsole: Hides the background CMD prompt for a native app feel
:: --icon: Attaches your custom branding (ensure logo.ico is in the folder)
:: --collect-all: Forces inclusion of CustomTkinter and TkinterDnD assets
echo [2/3] Compiling standalone executable...
pyinstaller --noconsole --icon=logo.ico --collect-all customtkinter --collect-all tkinterdnd2 main_gui.py

echo.
:: STEP 3: Success confirmation
echo ========================================================
echo ✅ [3/3] BUILD COMPLETE! 
echo Your production executable is ready in the 'dist/main_gui' folder.
echo ========================================================
pause