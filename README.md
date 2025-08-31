# SRT AI Maker

A precise OpenAI Whisper-based application for converting video or audio files into SRT subtitles with support for multiple languages.

## Features

- Convert video and audio files to SRT subtitles
- Support for Slovene and English languages (extensible)
- High precision using OpenAI Whisper
- User-friendly GUI interface
- Batch processing support
- Multiple input formats supported (MP4, MP3, WAV, AVI, MOV, etc.)

## Requirements

- Python 3.8+
- FFmpeg (for audio/video processing)

## Installation

1. Clone or download this repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Install FFmpeg:
   - Windows: Download from https://ffmpeg.org/download.html
   - Or use chocolatey: `choco install ffmpeg`

## Usage

### GUI Application
```bash
python srt_maker_gui.py
```

### Command Line
```bash
python srt_maker.py --input "path/to/video.mp4" --language "en" --output "subtitles.srt"
```

## Supported Languages

- English (en)
- Slovene (sl)
- More languages can be easily added

## Supported Input Formats

- Video: MP4, AVI, MOV, MKV, WMV
- Audio: MP3, WAV, FLAC, AAC, OGG

## Output

- SRT subtitle files with precise timestamps
- UTF-8 encoding for proper character support
# ai-srt-generator
