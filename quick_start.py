#!/usr/bin/env python3
"""
Quick start script for SRT AI Maker
This will guide you through the initial setup and first use
"""

import os
import sys
import subprocess
from pathlib import Path

def print_header(title):
    """Print a formatted header."""
    print("\n" + "="*60)
    print(f" {title}")
    print("="*60)

def print_step(step_num, title):
    """Print a formatted step."""
    print(f"\n📋 Step {step_num}: {title}")
    print("-" * 40)

def check_python_version():
    """Check Python version."""
    if sys.version_info < (3, 8):
        print(f"❌ Python 3.8+ is required. You have {sys.version}")
        print("Please upgrade Python and try again.")
        return False
    
    print(f"✅ Python {sys.version} is compatible")
    return True

def install_dependencies():
    """Install required Python packages."""
    print("Installing required packages...")
    
    packages = [
        "openai-whisper>=20231117",
        "torch>=2.0.0", 
        "torchaudio>=2.0.0",
        "ffmpeg-python>=0.2.0",
        "pydub>=0.25.0"
    ]
    
    for package in packages:
        print(f"  Installing {package}...")
        try:
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", package
            ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"  ✅ {package}")
        except subprocess.CalledProcessError:
            print(f"  ❌ Failed to install {package}")
            return False
    
    return True

def check_ffmpeg():
    """Check FFmpeg installation."""
    try:
        result = subprocess.run(["ffmpeg", "-version"], 
                              capture_output=True, timeout=5)
        if result.returncode == 0:
            print("✅ FFmpeg is installed and working")
            return True
    except:
        pass
    
    print("❌ FFmpeg not found")
    return False

def show_ffmpeg_install():
    """Show FFmpeg installation instructions."""
    print("\nFFmpeg Installation Instructions:")
    print("🔗 Windows: https://ffmpeg.org/download.html")
    print("   Or use: choco install ffmpeg")
    print("   Or use: winget install ffmpeg")
    print("\n💡 After installing, restart your terminal/command prompt")

def create_sample_files():
    """Create sample configuration and usage files."""
    
    # Create a simple demo script
    demo_script = '''# SRT AI Maker Demo
# This is how you can use the application

# 1. For GUI (easiest):
python srt_maker_gui.py

# 2. For command line:
python srt_maker.py --input "your_video.mp4" --language "en"

# 3. For Slovene subtitles:
python srt_maker.py --input "your_video.mp4" --language "sl"

# 4. For batch processing:
python batch_processor.py --input-dir "videos_folder" --language "en"

# Supported languages:
# - en (English)
# - sl (Slovene)

# Supported formats:
# Video: MP4, AVI, MOV, MKV, WMV, etc.
# Audio: MP3, WAV, FLAC, AAC, OGG, etc.
'''
    
    with open("DEMO_USAGE.txt", "w", encoding="utf-8") as f:
        f.write(demo_script)
    
    print("✅ Created DEMO_USAGE.txt")

def run_quick_test():
    """Run a quick system test."""
    print("Running quick system test...")
    
    try:
        # Test imports
        import whisper
        import torch
        import ffmpeg
        
        print("✅ All required packages imported successfully")
        
        # Test whisper model loading
        print("  Testing Whisper model loading...")
        model = whisper.load_model("tiny")
        print("✅ Whisper is working correctly")
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

def main():
    """Main setup and quick start."""
    print_header("🎬 SRT AI MAKER - QUICK START SETUP")
    
    print("Welcome! This will help you set up and start using SRT AI Maker.")
    print("This tool converts video/audio files to SRT subtitles using AI.")
    
    # Step 1: Check Python
    print_step(1, "Checking Python Version")
    if not check_python_version():
        return 1
    
    # Step 2: Install dependencies
    print_step(2, "Installing Python Dependencies")
    response = input("Install required packages? (y/N): ")
    if response.lower() in ['y', 'yes']:
        if not install_dependencies():
            print("❌ Failed to install some packages. Please install manually:")
            print("pip install -r requirements.txt")
            return 1
        print("✅ All packages installed successfully!")
    else:
        print("⚠️ Skipped package installation")
    
    # Step 3: Check FFmpeg
    print_step(3, "Checking FFmpeg")
    if not check_ffmpeg():
        show_ffmpeg_install()
        print("\n⚠️ Please install FFmpeg and run this script again")
        return 1
    
    # Step 4: Run test
    print_step(4, "Testing System")
    if not run_quick_test():
        print("❌ System test failed. Please check error messages above.")
        return 1
    
    # Step 5: Create demo files
    print_step(5, "Creating Demo Files")
    create_sample_files()
    
    # Success!
    print_header("🎉 SETUP COMPLETE!")
    
    print("SRT AI Maker is ready to use!")
    print("\n🚀 Quick Start Options:")
    print("  1. GUI Mode (Recommended for beginners):")
    print("     python srt_maker_gui.py")
    print("\n  2. Command Line Mode:")
    print("     python srt_maker.py --input video.mp4 --language en")
    print("\n  3. Batch Processing:")
    print("     python batch_processor.py --input-dir videos/ --language en")
    
    print("\n📝 Notes:")
    print("  • First run will download AI models (~1.5GB for best quality)")
    print("  • Processing time: ~1-2x the video length")
    print("  • Supports English (en) and Slovene (sl)")
    print("  • Check DEMO_USAGE.txt for more examples")
    
    print(f"\n📁 Your workspace: {Path.cwd()}")
    
    # Ask if they want to start GUI
    response = input("\n🖥️ Start the GUI application now? (y/N): ")
    if response.lower() in ['y', 'yes']:
        try:
            subprocess.run([sys.executable, "srt_maker_gui.py"])
        except Exception as e:
            print(f"❌ Could not start GUI: {e}")
            print("You can start it manually with: python srt_maker_gui.py")
    
    return 0

if __name__ == "__main__":
    try:
        exit(main())
    except KeyboardInterrupt:
        print("\n\n⚠️ Setup cancelled by user")
        exit(1)
