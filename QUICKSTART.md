# Quick Start Guide

## Installation

1. **Install FFmpeg** (required):
   ```bash
   # Windows (using Chocolatey)
   choco install ffmpeg
   
   # macOS
   brew install ffmpeg
   
   # Linux
   sudo apt-get install ffmpeg
   ```

2. **Install the package**:
   ```bash
   pip install -e .
   ```

## Basic Usage

### Generate subtitles from a video:
```bash
video-subtitle transcribe video.mp4
```

### Add subtitles to a video:
```bash
video-subtitle overlay video.mp4 subtitles.srt
```

### Process 3D videos:
```bash
# Auto-detect 3D format
video-subtitle overlay 3d_video.mp4 subtitles.srt

# Force specific format
video-subtitle overlay video.mp4 subtitles.srt --format SBS
```

### Batch process multiple videos:
```bash
video-subtitle batch ./videos/ --pattern "*.mp4"
```

## CLI Commands

- `video-subtitle transcribe <video>` - Generate subtitles from video
- `video-subtitle overlay <video> <subtitle>` - Add subtitles to video
- `video-subtitle export <video>` - Export subtitle text
- `video-subtitle batch <directory>` - Process multiple videos

## Development

### Run tests:
```bash
pytest
```

### Check code quality:
```bash
black src/ tests/
flake8 src/ tests/
mypy src/
```

### Use the custom skill:
```bash
/video-subtitle check
```

## Documentation

- [README.md](README.md) - Full documentation (English)
- [README_CN.md](README_CN.md) - 完整文档（中文）
- [DEVELOPMENT.md](DEVELOPMENT.md) - Development roadmap
- [CONTRIBUTING.md](CONTRIBUTING.md) - Contribution guidelines

## Support

- Report issues: [GitHub Issues](https://github.com/yourusername/video-subtitle/issues)
- Read docs: [docs/](docs/)
