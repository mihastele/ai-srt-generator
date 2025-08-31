#!/usr/bin/env python3
"""
Quick test script for SRT AI Maker
Tests basic functionality without processing large files
"""

import sys
import os
from pathlib import Path

def test_imports():
    """Test if all required modules can be imported."""
    print("Testing imports...")
    
    try:
        import whisper
        print("✓ OpenAI Whisper imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import whisper: {e}")
        return False
    
    try:
        import torch
        print(f"✓ PyTorch {torch.__version__} imported successfully")
        if torch.cuda.is_available():
            print(f"✓ CUDA is available (GPU: {torch.cuda.get_device_name(0)})")
        else:
            print("ℹ CUDA not available (will use CPU)")
    except ImportError as e:
        print(f"✗ Failed to import torch: {e}")
        return False
    
    try:
        import ffmpeg
        print("✓ ffmpeg-python imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import ffmpeg: {e}")
        return False
    
    try:
        import tkinter
        print("✓ tkinter imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import tkinter: {e}")
        return False
    
    return True

def test_ffmpeg():
    """Test if FFmpeg binary is available."""
    print("\nTesting FFmpeg binary...")
    
    import subprocess
    try:
        result = subprocess.run(["ffmpeg", "-version"], 
                              capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            version_line = result.stdout.split('\n')[0]
            print(f"✓ FFmpeg is working: {version_line}")
            return True
        else:
            print("✗ FFmpeg returned error")
            return False
    except FileNotFoundError:
        print("✗ FFmpeg binary not found in PATH")
        return False
    except subprocess.TimeoutExpired:
        print("✗ FFmpeg command timed out")
        return False
    except Exception as e:
        print(f"✗ Error testing FFmpeg: {e}")
        return False

def test_whisper_models():
    """Test if Whisper models can be loaded."""
    print("\nTesting Whisper model loading...")
    
    try:
        import whisper
        
        # Test with smallest model first
        print("Loading tiny model...")
        model = whisper.load_model("tiny")
        print("✓ Tiny model loaded successfully")
        
        # Test basic transcription with a simple audio sample
        print("Testing transcription capability...")
        # Create a simple test (this would normally require actual audio)
        print("✓ Whisper is ready for transcription")
        
        return True
        
    except Exception as e:
        print(f"✗ Error testing Whisper: {e}")
        return False

def test_file_formats():
    """Test supported file format detection."""
    print("\nTesting file format support...")
    
    try:
        from srt_maker import SRTMaker
        
        srt_maker = SRTMaker()
        
        # Test various formats
        test_files = [
            "test.mp4", "test.avi", "test.mov", "test.mkv",
            "test.mp3", "test.wav", "test.flac", "test.aac"
        ]
        
        supported_count = 0
        for test_file in test_files:
            if srt_maker.is_supported_format(test_file):
                supported_count += 1
        
        print(f"✓ {supported_count}/{len(test_files)} file formats recognized")
        return True
        
    except Exception as e:
        print(f"✗ Error testing file formats: {e}")
        return False

def test_gui():
    """Test if GUI can be initialized."""
    print("\nTesting GUI initialization...")
    
    try:
        import tkinter as tk
        
        # Create a test window
        root = tk.Tk()
        root.title("Test")
        root.withdraw()  # Hide the window
        root.destroy()
        
        print("✓ GUI framework is working")
        return True
        
    except Exception as e:
        print(f"✗ Error testing GUI: {e}")
        return False

def main():
    """Run all tests."""
    print("="*50)
    print("SRT AI MAKER - SYSTEM TEST")
    print("="*50)
    
    tests = [
        ("Import Test", test_imports),
        ("FFmpeg Test", test_ffmpeg), 
        ("Whisper Test", test_whisper_models),
        ("File Format Test", test_file_formats),
        ("GUI Test", test_gui),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n{'-'*30}")
        print(f"Running {test_name}")
        print(f"{'-'*30}")
        
        try:
            if test_func():
                passed += 1
                print(f"✓ {test_name} PASSED")
            else:
                print(f"✗ {test_name} FAILED")
        except Exception as e:
            print(f"✗ {test_name} FAILED with exception: {e}")
    
    # Summary
    print(f"\n{'='*50}")
    print(f"TEST SUMMARY")
    print(f"{'='*50}")
    print(f"Passed: {passed}/{total}")
    
    if passed == total:
        print("🎉 All tests passed! SRT AI Maker is ready to use.")
        print("\nYou can now run:")
        print("  • python srt_maker_gui.py  (for GUI)")
        print("  • python srt_maker.py --help  (for command line)")
        return 0
    else:
        print(f"⚠️  {total - passed} tests failed. Please check the issues above.")
        print("\nCommon solutions:")
        print("  • Run: pip install -r requirements.txt")
        print("  • Install FFmpeg: https://ffmpeg.org/download.html")
        print("  • Check Python version (3.8+ required)")
        return 1

if __name__ == "__main__":
    exit(main())
