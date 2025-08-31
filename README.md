# 🎬 SRT AI Maker

A **highly precise** OpenAI Whisper-based application for converting video or audio files into SRT subtitles with support for multiple languages. Built specifically for accuracy and ease of use.

## ✨ Features

- 🎯 **High Precision**: Uses OpenAI Whisper's most accurate models (large-v3)
- 🌍 **Multi-language**: Currently supports **Slovene** and **English** (easily extensible)
- 🖥️ **User-friendly GUI**: Simple drag-and-drop interface
- ⚡ **Batch Processing**: Process multiple files at once
- 🎵 **Wide Format Support**: Video (MP4, AVI, MOV, MKV, etc.) and Audio (MP3, WAV, FLAC, etc.)
- 🔧 **Command Line Interface**: For automation and scripting
- 📝 **Perfect SRT Output**: Properly formatted with precise timestamps

## 🚀 Quick Start

### Windows Users (Easiest)
1. Double-click `setup_windows.bat` to install everything automatically
2. Run `python quick_start.py` for guided setup
3. Start with `python srt_maker_gui.py`

### Manual Installation
1. **Install Python 3.8+** from [python.org](https://python.org)
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Install FFmpeg**:
   - **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html) or use `choco install ffmpeg`
   - **macOS**: `brew install ffmpeg`
   - **Linux**: `sudo apt install ffmpeg` (Ubuntu/Debian)

4. **Run setup verification**:
   ```bash
   python quick_start.py
   ```

## 🎯 Usage

### 🖥️ GUI Application (Recommended)
```bash
python srt_maker_gui.py
```
- Simple interface with file browser
- Language selection (English/Slovene)
- Model quality selection
- Real-time progress monitoring

### ⌨️ Command Line
```bash
# Basic usage
python srt_maker.py --input "video.mp4" --language "en"

# Slovene subtitles
python srt_maker.py --input "video.mp4" --language "sl"

# Custom output location
python srt_maker.py --input "video.mp4" --language "en" --output "my_subtitles.srt"

# Use different model (for speed vs accuracy)
python srt_maker.py --input "video.mp4" --language "en" --model "medium"
```

### 📁 Batch Processing
```bash
# Process all files in a directory
python batch_processor.py --input-dir "videos/" --language "en"

# Recursive processing with filters
python batch_processor.py --input-dir "videos/" --language "sl" --recursive --filter "*.mp4"
```

## 🌍 Supported Languages

| Code | Language | Status |
|------|----------|--------|
| `en` | English | ✅ Active |
| `sl` | Slovene | ✅ Active |

> **Note**: More languages can be easily added by modifying the `config.py` file. Whisper supports 99+ languages!

## 📁 Supported Input Formats

### 🎥 Video Formats
MP4, AVI, MOV, MKV, WMV, FLV, WEBM, M4V, 3GP, ASF, RM, TS, MTS

### 🎵 Audio Formats  
MP3, WAV, FLAC, AAC, OGG, M4A, WMA, OPUS, AMR, AU, AC3, DTS

## 🎛️ Model Quality Options

| Model | Size | Speed | Quality | VRAM | Best For |
|-------|------|-------|---------|------|----------|
| `tiny` | 39MB | ⚡⚡⚡⚡⚡ | ⭐⭐ | ~1GB | Quick testing |
| `base` | 74MB | ⚡⚡⚡⚡ | ⭐⭐⭐ | ~1GB | Fast processing |
| `small` | 244MB | ⚡⚡⚡ | ⭐⭐⭐⭐ | ~2GB | Balanced |
| `medium` | 769MB | ⚡⚡ | ⭐⭐⭐⭐⭐ | ~5GB | High quality |
| `large-v3` | 1550MB | ⚡ | ⭐⭐⭐⭐⭐⭐ | ~10GB | **Maximum precision** |

> **Recommended**: Use `large-v3` for best results, `medium` for good balance of speed/quality.

## 📊 Performance

- **Processing Speed**: ~1-2x the audio/video length (depends on model and hardware)
- **First Run**: Downloads models automatically (~1.5GB for large-v3)
- **GPU Support**: Automatically uses CUDA if available (much faster)
- **Memory Usage**: 2-10GB RAM depending on model size

## 📝 Output Quality

- ✅ **Precise timestamps** with word-level accuracy
- ✅ **Proper SRT formatting** compatible with all players
- ✅ **UTF-8 encoding** for international character support
- ✅ **Smart text splitting** for readable subtitles
- ✅ **Automatic punctuation** and capitalization

## 🛠️ Advanced Configuration

See `config.py` for advanced settings:
- Custom model paths
- Transcription parameters
- Output formatting options
- Performance tuning

## 🔧 Troubleshooting

### Common Issues

1. **"FFmpeg not found"**
   - Install FFmpeg and add to PATH
   - Restart terminal after installation

2. **"CUDA out of memory"**
   - Use smaller model (`medium` instead of `large-v3`)
   - Close other GPU applications

3. **"Model download fails"**
   - Check internet connection
   - Try running with `python -c "import whisper; whisper.load_model('tiny')"`

4. **Slow processing**
   - Use GPU if available
   - Try smaller model size
   - Close other applications

### System Requirements
- **Minimum**: Python 3.8, 4GB RAM, 2GB storage
- **Recommended**: Python 3.9+, 16GB RAM, GPU with 8GB+ VRAM
- **OS**: Windows 10+, macOS 10.15+, Ubuntu 18.04+

## 🤝 Contributing

Want to add more languages or features? 
1. Fork the repository
2. Add language codes to `config.py`
3. Test with sample files
4. Submit a pull request

## 📄 License

MIT License - feel free to use in your projects!

## 🙏 Acknowledgments

- [OpenAI Whisper](https://github.com/openai/whisper) for the amazing speech recognition
- [FFmpeg](https://ffmpeg.org/) for media processing
- The open-source community for inspiration and tools

---

**Made with ❤️ for precise subtitle generation**
# ai-srt-generator
