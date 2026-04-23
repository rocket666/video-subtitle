# Video Subtitle

Automatic video subtitle generation with 3D video support using AI-powered speech recognition.

## Features

- **AI-Powered Transcription**: Automatically generate subtitles from video audio using OpenAI Whisper
- **3D Video Support**: Add subtitles to 3D videos (side-by-side and top-bottom formats) with proper positioning
- **Multiple Formats**: Export subtitles in SRT, VTT, and ASS formats
- **Batch Processing**: Process multiple videos at once
- **Easy CLI**: Simple command-line interface for all operations

## Requirements

- Python 3.9 or higher
- FFmpeg (must be installed separately)

## Installation

### 1. Install FFmpeg

**Windows:**
```bash
# Using Chocolatey
choco install ffmpeg

# Or download from https://ffmpeg.org/download.html
```

**macOS:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt-get install ffmpeg  # Ubuntu/Debian
sudo yum install ffmpeg      # CentOS/RHEL
```

### 2. Install Video Subtitle

```bash
# Clone the repository
git clone https://github.com/yourusername/video-subtitle.git
cd video-subtitle

# Install the package
pip install -e .

# Or install with development dependencies
pip install -e ".[dev]"
```

## Quick Start

### Generate Subtitles from Video

```bash
# Basic usage (generates SRT file)
video-subtitle transcribe video.mp4

# Specify output file and format
video-subtitle transcribe video.mp4 --output subtitles.srt --format srt

# Use different Whisper model (tiny, base, small, medium, large)
video-subtitle transcribe video.mp4 --model medium

# Specify language
video-subtitle transcribe video.mp4 --language zh  # Chinese
video-subtitle transcribe video.mp4 --language en  # English
```

### Add Subtitles to Video

```bash
# Add subtitles to 2D video (auto-detect format)
video-subtitle overlay video.mp4 subtitles.srt

# Add subtitles to 3D video (auto-detect SBS/TB format)
video-subtitle overlay 3d_video.mp4 subtitles.srt --output output_3d.mp4

# Force specific 3D format
video-subtitle overlay video.mp4 subtitles.srt --format SBS  # Side-by-side
video-subtitle overlay video.mp4 subtitles.srt --format TB   # Top-bottom

# Customize subtitle appearance
video-subtitle overlay video.mp4 subtitles.srt --font-size 28 --font-color yellow
```

### Export Subtitles in Different Formats

```bash
# Export as VTT
video-subtitle export video.mp4 --format vtt

# Export as ASS
video-subtitle export video.mp4 --format ass

# Export as SRT with specific model
video-subtitle export video.mp4 --format srt --model large
```

### Batch Process Multiple Videos

```bash
# Process all MP4 files in a directory
video-subtitle batch ./videos/

# Process specific file pattern
video-subtitle batch ./videos/ --pattern "*.mkv"

# Batch process with specific settings
video-subtitle batch ./videos/ --model medium --language zh --format vtt
```

## 3D Video Support

This tool automatically detects 3D video formats:

- **Side-by-Side (SBS)**: Two images placed horizontally (left eye | right eye)
- **Top-Bottom (TB)**: Two images stacked vertically (top eye / bottom eye)
- **2D**: Standard video format

The subtitle overlay is automatically adjusted for each format to ensure proper viewing experience.

## Supported Subtitle Formats

- **SRT (SubRip)**: Most widely supported format
- **VTT (WebVTT)**: Web-based video format
- **ASS (Advanced SubStation Alpha)**: Advanced styling support

## Whisper Models

Choose the right model based on your needs:

| Model  | Size | Speed | Accuracy | Use Case |
|--------|------|-------|----------|----------|
| tiny   | 39M  | Fast  | Basic    | Quick testing |
| base   | 74M  | Fast  | Good     | General use (default) |
| small  | 244M | Medium| Better   | Better accuracy |
| medium | 769M | Slow  | Great    | High accuracy |
| large  | 1550M| Slowest| Best    | Maximum accuracy |

## Examples

See the [examples](examples/) directory for Python API usage:

- [basic_usage.py](examples/basic_usage.py) - Basic transcription and overlay
- [batch_processing.py](examples/batch_processing.py) - Batch processing example

## Documentation

- [Installation Guide](docs/installation.md)
- [Usage Guide](docs/usage.md)
- [3D Video Guide](docs/3d_video_guide.md)
- [API Reference](docs/api_reference.md)

## Development

See [DEVELOPMENT.md](DEVELOPMENT.md) for project roadmap and development guidelines.

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Acknowledgments

- [OpenAI Whisper](https://github.com/openai/whisper) - AI speech recognition
- [FFmpeg](https://ffmpeg.org/) - Video processing

## Support

- Report bugs: [GitHub Issues](https://github.com/yourusername/video-subtitle/issues)
- Documentation: [docs/](docs/)

---

Made with ❤️ for video creators and 3D enthusiasts
