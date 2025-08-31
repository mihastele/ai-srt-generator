"""
Utility functions for SRT AI Maker
"""

import os
import re
import subprocess
from pathlib import Path
from datetime import timedelta
import config

def validate_file_size(file_path):
    """
    Check if file size is within acceptable limits.
    
    Args:
        file_path (str): Path to the file
        
    Returns:
        bool: True if file size is acceptable
        
    Raises:
        ValueError: If file is too large
    """
    file_size_mb = os.path.getsize(file_path) / (1024 * 1024)
    
    if file_size_mb > config.MAX_FILE_SIZE_MB:
        raise ValueError(f"File too large: {file_size_mb:.1f}MB. Maximum allowed: {config.MAX_FILE_SIZE_MB}MB")
    
    return True

def clean_filename(filename):
    """
    Clean filename to remove invalid characters.
    
    Args:
        filename (str): Original filename
        
    Returns:
        str: Cleaned filename
    """
    # Remove invalid characters for Windows/Linux/Mac
    cleaned = re.sub(r'[<>:"/\\|?*]', '_', filename)
    
    # Remove multiple underscores
    cleaned = re.sub(r'_+', '_', cleaned)
    
    # Remove leading/trailing spaces and dots
    cleaned = cleaned.strip('. ')
    
    return cleaned

def format_time_duration(seconds):
    """
    Format duration in seconds to human-readable format.
    
    Args:
        seconds (float): Duration in seconds
        
    Returns:
        str: Formatted duration (e.g., "2m 30s", "1h 15m")
    """
    if seconds < 60:
        return f"{seconds:.0f}s"
    elif seconds < 3600:
        minutes = seconds // 60
        remaining_seconds = seconds % 60
        return f"{minutes:.0f}m {remaining_seconds:.0f}s"
    else:
        hours = seconds // 3600
        remaining_minutes = (seconds % 3600) // 60
        return f"{hours:.0f}h {remaining_minutes:.0f}m"

def estimate_processing_time(file_duration_seconds, model_size="large-v3"):
    """
    Estimate processing time based on file duration and model size.
    
    Args:
        file_duration_seconds (float): Duration of input file
        model_size (str): Whisper model size
        
    Returns:
        float: Estimated processing time in seconds
    """
    # Rough estimates based on model performance (processing time / audio duration ratio)
    time_ratios = {
        "tiny": 0.1,
        "base": 0.2,
        "small": 0.4,
        "medium": 0.8,
        "large": 1.5,
        "large-v2": 1.6,
        "large-v3": 1.7
    }
    
    ratio = time_ratios.get(model_size, 1.0)
    return file_duration_seconds * ratio

def get_file_duration(file_path):
    """
    Get duration of media file using ffprobe.
    
    Args:
        file_path (str): Path to media file
        
    Returns:
        float: Duration in seconds
        
    Raises:
        Exception: If unable to get duration
    """
    try:
        cmd = [
            "ffprobe",
            "-v", "quiet",
            "-print_format", "json",
            "-show_format",
            file_path
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        
        import json
        data = json.loads(result.stdout)
        duration = float(data["format"]["duration"])
        
        return duration
        
    except Exception as e:
        raise Exception(f"Could not get file duration: {str(e)}")

def split_long_subtitle(text, max_length=config.MAX_SUBTITLE_LENGTH):
    """
    Split long subtitle text into multiple lines.
    
    Args:
        text (str): Subtitle text
        max_length (int): Maximum characters per line
        
    Returns:
        str: Text with line breaks
    """
    if len(text) <= max_length:
        return text
    
    # Try to split at word boundaries
    words = text.split()
    lines = []
    current_line = ""
    
    for word in words:
        test_line = current_line + (" " if current_line else "") + word
        
        if len(test_line) <= max_length:
            current_line = test_line
        else:
            if current_line:
                lines.append(current_line)
                current_line = word
            else:
                # Word is too long, force split
                lines.append(word[:max_length])
                current_line = word[max_length:]
    
    if current_line:
        lines.append(current_line)
    
    # Limit to maximum lines per subtitle
    if len(lines) > config.MAX_LINES_PER_SUBTITLE:
        lines = lines[:config.MAX_LINES_PER_SUBTITLE]
    
    return "\n".join(lines)

def validate_language_code(language_code):
    """
    Validate if language code is supported.
    
    Args:
        language_code (str): Language code (e.g., 'en', 'sl')
        
    Returns:
        bool: True if supported
        
    Raises:
        ValueError: If language not supported
    """
    if language_code not in config.SUPPORTED_LANGUAGES:
        supported = ", ".join(config.SUPPORTED_LANGUAGES.keys())
        raise ValueError(f"Language '{language_code}' not supported. Supported: {supported}")
    
    return True

def check_ffmpeg_installation():
    """
    Check if FFmpeg is properly installed and accessible.
    
    Returns:
        bool: True if FFmpeg is available
    """
    try:
        result = subprocess.run(
            [config.FFMPEG_PATH, "-version"],
            capture_output=True,
            text=True,
            timeout=10
        )
        return result.returncode == 0
    except (subprocess.TimeoutExpired, FileNotFoundError, subprocess.CalledProcessError):
        return False

def get_system_info():
    """
    Get system information for troubleshooting.
    
    Returns:
        dict: System information
    """
    import platform
    import torch
    
    info = {
        "platform": platform.platform(),
        "python_version": platform.python_version(),
        "pytorch_version": torch.__version__,
        "cuda_available": torch.cuda.is_available(),
        "ffmpeg_available": check_ffmpeg_installation(),
    }
    
    if torch.cuda.is_available():
        info["cuda_version"] = torch.version.cuda
        info["gpu_count"] = torch.cuda.device_count()
        info["gpu_name"] = torch.cuda.get_device_name(0) if torch.cuda.device_count() > 0 else "Unknown"
    
    return info

def create_safe_filename(original_name, language, suffix=""):
    """
    Create a safe filename for output SRT file.
    
    Args:
        original_name (str): Original filename without extension
        language (str): Language code
        suffix (str): Additional suffix
        
    Returns:
        str: Safe filename for SRT file
    """
    # Clean the original name
    clean_name = clean_filename(original_name)
    
    # Add language and suffix
    parts = [clean_name, language]
    if suffix:
        parts.append(suffix)
    
    filename = "_".join(parts) + ".srt"
    
    # Ensure filename isn't too long (Windows has 260 char limit for full path)
    if len(filename) > 100:
        # Truncate the original name part
        available_length = 100 - len(f"_{language}{suffix}.srt")
        clean_name = clean_name[:available_length]
        filename = f"{clean_name}_{language}{suffix}.srt"
    
    return filename

def log_system_info():
    """Print system information for debugging."""
    info = get_system_info()
    
    print("System Information:")
    print(f"  Platform: {info['platform']}")
    print(f"  Python: {info['python_version']}")
    print(f"  PyTorch: {info['pytorch_version']}")
    print(f"  CUDA Available: {info['cuda_available']}")
    print(f"  FFmpeg Available: {info['ffmpeg_available']}")
    
    if info['cuda_available']:
        print(f"  CUDA Version: {info['cuda_version']}")
        print(f"  GPU Count: {info['gpu_count']}")
        print(f"  GPU Name: {info['gpu_name']}")
    
    print()
