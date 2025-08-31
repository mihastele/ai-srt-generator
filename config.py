"""
Configuration settings for SRT AI Maker
"""

import os
from pathlib import Path

# Application settings
APP_NAME = "SRT AI Maker"
APP_VERSION = "1.0.0"

# Default settings
DEFAULT_LANGUAGE = "en"
DEFAULT_MODEL = "large-v3"
DEFAULT_OUTPUT_FORMAT = "srt"

# Supported languages
SUPPORTED_LANGUAGES = {
    "en": "English",
    "sl": "Slovene",
    # Add more languages here as needed
    # "de": "German",
    # "fr": "French", 
    # "es": "Spanish",
    # "it": "Italian",
    # "pt": "Portuguese",
    # "ru": "Russian",
    # "ja": "Japanese",
    # "ko": "Korean",
    # "zh": "Chinese",
}

# Whisper model sizes and their characteristics
WHISPER_MODELS = {
    "tiny": {
        "name": "Tiny",
        "size": "~39 MB",
        "speed": "Very Fast",
        "quality": "Low",
        "vram": "~1 GB",
        "description": "Fastest but least accurate"
    },
    "base": {
        "name": "Base", 
        "size": "~74 MB",
        "speed": "Fast",
        "quality": "Medium",
        "vram": "~1 GB",
        "description": "Good balance of speed and accuracy"
    },
    "small": {
        "name": "Small",
        "size": "~244 MB", 
        "speed": "Medium",
        "quality": "Good",
        "vram": "~2 GB",
        "description": "Better accuracy, moderate speed"
    },
    "medium": {
        "name": "Medium",
        "size": "~769 MB",
        "speed": "Slow",
        "quality": "Very Good", 
        "vram": "~5 GB",
        "description": "High accuracy, slower processing"
    },
    "large": {
        "name": "Large",
        "size": "~1550 MB",
        "speed": "Very Slow",
        "quality": "Excellent",
        "vram": "~10 GB", 
        "description": "Highest accuracy, slowest processing"
    },
    "large-v2": {
        "name": "Large v2",
        "size": "~1550 MB",
        "speed": "Very Slow", 
        "quality": "Excellent",
        "vram": "~10 GB",
        "description": "Improved version of large model"
    },
    "large-v3": {
        "name": "Large v3",
        "size": "~1550 MB",
        "speed": "Very Slow",
        "quality": "Best",
        "vram": "~10 GB",
        "description": "Latest and most accurate model (recommended)"
    }
}

# Supported file formats
SUPPORTED_VIDEO_FORMATS = [
    ".mp4", ".avi", ".mov", ".mkv", ".wmv", ".flv", ".webm", ".m4v", 
    ".3gp", ".3g2", ".asf", ".rm", ".rmvb", ".ts", ".mts", ".m2ts"
]

SUPPORTED_AUDIO_FORMATS = [
    ".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a", ".wma", ".opus",
    ".amr", ".awb", ".au", ".ra", ".ac3", ".dts", ".mp2", ".mpa"
]

# File processing settings
MAX_FILE_SIZE_MB = 2000  # Maximum file size to process (in MB)
TEMP_AUDIO_FORMAT = "wav"
AUDIO_SAMPLE_RATE = 16000  # Hz
AUDIO_CHANNELS = 1  # Mono

# SRT formatting settings
SRT_ENCODING = "utf-8"
MAX_SUBTITLE_LENGTH = 84  # Characters per line
MAX_LINES_PER_SUBTITLE = 2

# Transcription settings
TRANSCRIPTION_SETTINGS = {
    "temperature": 0.0,      # Deterministic output
    "beam_size": 5,          # Beam search size
    "best_of": 5,           # Number of candidates to generate
    "patience": 1.0,         # Patience for beam search
    "word_timestamps": True,  # Enable word-level timestamps
    "condition_on_previous_text": True,  # Use context from previous segments
}

# Performance settings
CHUNK_LENGTH_MS = 30000  # Process audio in 30-second chunks for large files
OVERLAP_MS = 1000        # Overlap between chunks to avoid cutting words

# GUI settings
GUI_WINDOW_SIZE = "800x600"
GUI_MIN_SIZE = "600x400"
LOG_MAX_LINES = 1000

# Paths
PROJECT_ROOT = Path(__file__).parent
TEMP_DIR = PROJECT_ROOT / "temp"
CACHE_DIR = PROJECT_ROOT / "cache" 
MODELS_DIR = PROJECT_ROOT / "models"

# Create directories if they don't exist
TEMP_DIR.mkdir(exist_ok=True)
CACHE_DIR.mkdir(exist_ok=True)
MODELS_DIR.mkdir(exist_ok=True)

# Environment variables
WHISPER_CACHE_DIR = os.environ.get("WHISPER_CACHE_DIR", str(MODELS_DIR))
FFMPEG_PATH = os.environ.get("FFMPEG_PATH", "ffmpeg")

# Logging configuration
LOG_FORMAT = "%(asctime)s - %(levelname)s - %(message)s"
LOG_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"
