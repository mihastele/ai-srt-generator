#!/usr/bin/env python3
"""
Installation and setup script for SRT AI Maker
"""

import subprocess
import sys
import os
import platform

def run_command(command, description):
    """Run a command and handle errors."""
    print(f"\n{description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✓ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error during {description}:")
        print(f"  {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible."""
    print("Checking Python version...")
    if sys.version_info < (3, 8):
        print(f"✗ Python 3.8 or higher is required. You have {sys.version}")
        return False
    print(f"✓ Python {sys.version} is compatible")
    return True

def install_requirements():
    """Install Python requirements."""
    requirements = [
        "openai-whisper",
        "torch",
        "torchaudio", 
        "ffmpeg-python",
        "pydub",
        "pathlib2",
    ]
    
    print("\nInstalling Python packages...")
    for package in requirements:
        print(f"  Installing {package}...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"  ✓ {package} installed")
        except subprocess.CalledProcessError:
            print(f"  ✗ Failed to install {package}")
            return False
    
    return True

def check_ffmpeg():
    """Check if FFmpeg is installed."""
    print("\nChecking FFmpeg installation...")
    try:
        result = subprocess.run(["ffmpeg", "-version"], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✓ FFmpeg is installed and working")
            return True
    except (subprocess.TimeoutExpired, FileNotFoundError):
        pass
    
    print("✗ FFmpeg not found or not working")
    return False

def install_ffmpeg_instructions():
    """Provide FFmpeg installation instructions."""
    system = platform.system().lower()
    
    print("\n" + "="*60)
    print("FFMPEG INSTALLATION REQUIRED")
    print("="*60)
    
    if system == "windows":
        print("\nFor Windows:")
        print("1. Download FFmpeg from: https://ffmpeg.org/download.html")
        print("2. Extract to a folder (e.g., C:\\ffmpeg)")
        print("3. Add the bin folder to your PATH environment variable")
        print("   OR")
        print("4. Use chocolatey: choco install ffmpeg")
        print("   OR") 
        print("5. Use winget: winget install ffmpeg")
        
    elif system == "darwin":  # macOS
        print("\nFor macOS:")
        print("1. Install using Homebrew: brew install ffmpeg")
        print("   OR")
        print("2. Download from: https://ffmpeg.org/download.html")
        
    else:  # Linux
        print("\nFor Linux:")
        print("1. Ubuntu/Debian: sudo apt update && sudo apt install ffmpeg")
        print("2. CentOS/RHEL: sudo yum install ffmpeg")
        print("3. Arch Linux: sudo pacman -S ffmpeg")
    
    print("\nAfter installing FFmpeg, run this setup script again.")

def create_example_usage():
    """Create example usage files."""
    print("\nCreating example usage files...")
    
    # Command line example
    cli_example = '''# SRT AI Maker - Command Line Examples

# Basic usage - English subtitles
python srt_maker.py --input "video.mp4" --language "en"

# Slovene subtitles with custom output
python srt_maker.py --input "video.mp4" --language "sl" --output "subtitles_sl.srt"

# Use different model for speed vs quality
python srt_maker.py --input "video.mp4" --language "en" --model "medium"

# Batch processing
python batch_processor.py --input-dir "videos/" --language "en" --recursive

# GUI application
python srt_maker_gui.py
'''
    
    with open("examples.txt", "w", encoding="utf-8") as f:
        f.write(cli_example)
    
    print("✓ Created examples.txt")

def main():
    """Main setup function."""
    print("="*60)
    print("SRT AI MAKER - SETUP SCRIPT")
    print("="*60)
    
    # Check Python version
    if not check_python_version():
        return 1
    
    # Install Python requirements
    if not install_requirements():
        print("\n✗ Failed to install required Python packages")
        return 1
    
    # Check FFmpeg
    if not check_ffmpeg():
        install_ffmpeg_instructions()
        print("\n⚠️  Setup partially complete. Please install FFmpeg and run again.")
        return 1
    
    # Create examples
    create_example_usage()
    
    # Success message
    print("\n" + "="*60)
    print("SETUP COMPLETE! 🎉")
    print("="*60)
    print("\nYou can now use SRT AI Maker:")
    print("  • GUI: python srt_maker_gui.py")
    print("  • CLI: python srt_maker.py --input video.mp4 --language en")
    print("  • Batch: python batch_processor.py --input-dir videos/")
    print("\nSee examples.txt for more usage examples.")
    
    return 0

if __name__ == "__main__":
    exit(main())
