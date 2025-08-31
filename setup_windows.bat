@echo off
echo ========================================
echo  SRT AI Maker - Windows Setup Script
echo ========================================
echo.

echo Checking Python installation...
python --version > nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

echo Python found. Installing dependencies...
echo.

echo Installing OpenAI Whisper...
pip install openai-whisper
if %errorlevel% neq 0 (
    echo ERROR: Failed to install openai-whisper
    pause
    exit /b 1
)

echo Installing PyTorch...
pip install torch torchaudio
if %errorlevel% neq 0 (
    echo ERROR: Failed to install PyTorch
    pause
    exit /b 1
)

echo Installing other dependencies...
pip install ffmpeg-python pydub
if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo Checking FFmpeg...
ffmpeg -version > nul 2>&1
if %errorlevel% neq 0 (
    echo WARNING: FFmpeg not found!
    echo Please install FFmpeg:
    echo 1. Download from https://ffmpeg.org/download.html
    echo 2. Extract to a folder (e.g., C:\ffmpeg)
    echo 3. Add the bin folder to your PATH
    echo.
    echo Or use package managers:
    echo - Chocolatey: choco install ffmpeg
    echo - Winget: winget install ffmpeg
    echo.
    pause
) else (
    echo FFmpeg found and working!
)

echo.
echo ========================================
echo  SETUP COMPLETE!
echo ========================================
echo.
echo You can now use SRT AI Maker:
echo.
echo 1. GUI Mode: python srt_maker_gui.py
echo 2. Command Line: python srt_maker.py --help
echo 3. Quick Start: python quick_start.py
echo.
echo For first-time setup help, run: python quick_start.py
echo.
pause
