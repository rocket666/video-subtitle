# Development Plan

## Project Vision

Video Subtitle is an AI-powered tool for automatic video subtitle generation with specialized support for 3D video formats. The goal is to make subtitle creation effortless for content creators, especially those working with 3D content.

## Architecture

### Core Components

1. **Audio Extraction** (`core/audio_extractor.py`)
   - Uses FFmpeg to extract audio from video files
   - Converts to WAV format optimized for Whisper (16kHz, mono)

2. **Transcription** (`core/transcriber.py`)
   - Integrates OpenAI Whisper for speech-to-text
   - Supports multiple languages and model sizes
   - Returns timestamped segments

3. **Subtitle Generation** (`core/subtitle_generator.py`)
   - Converts transcription segments to subtitle formats
   - Handles timing and formatting

4. **3D Video Detection** (`video_3d/detector.py`)
   - Analyzes video aspect ratio to detect format
   - Identifies side-by-side (SBS) and top-bottom (TB) 3D formats

5. **Subtitle Overlay** (`video_3d/overlay.py`)
   - Adds subtitles to videos using FFmpeg
   - Adapts positioning for 3D formats

6. **Format Exporters** (`exporters/`)
   - SRT, VTT, and ASS format support
   - Extensible architecture for new formats

## Development Roadmap

### Phase 1: Core Foundation ✓ (Current)

**Status**: Implemented

- [x] Project structure and packaging
- [x] Audio extraction from video
- [x] Whisper integration for transcription
- [x] SRT, VTT, ASS exporters
- [x] CLI interface with subcommands
- [x] Configuration management
- [x] Basic documentation

### Phase 2: 3D Video Support ✓ (Current)

**Status**: Implemented

- [x] 3D format detection (SBS/TB)
- [x] Subtitle overlay for 3D videos
- [x] Auto-detection of video format
- [x] Manual format override option

### Phase 3: Testing & Quality (Next)

**Target**: Q2 2026

- [ ] Unit tests for all core modules
- [ ] Integration tests for CLI commands
- [ ] Test fixtures with sample videos
- [ ] Code coverage >80%
- [ ] CI/CD with GitHub Actions
- [ ] Pre-commit hooks for code quality

### Phase 4: Advanced Features

**Target**: Q3 2026

- [ ] GPU acceleration for Whisper
- [ ] Real-time progress tracking
- [ ] Subtitle editing and correction
- [ ] Multi-language subtitle generation
- [ ] Custom subtitle styling (fonts, colors, positions)
- [ ] Subtitle synchronization adjustment

### Phase 5: GUI & Web Interface

**Target**: Q4 2026

- [ ] Desktop GUI application (PyQt/Tkinter)
- [ ] Drag-and-drop interface
- [ ] Preview window with subtitle overlay
- [ ] Web-based interface (Flask/FastAPI)
- [ ] REST API for integration

### Phase 6: Cloud & Integration

**Target**: 2027

- [ ] Cloud API for remote processing
- [ ] Integration with video editing software
- [ ] Plugin for popular video players
- [ ] Batch processing queue system
- [ ] Distributed processing support

## Technical Decisions

### Why Whisper?

- State-of-the-art accuracy for speech recognition
- Multi-language support (99+ languages)
- Open-source and free to use
- Active development and community

### Why FFmpeg?

- Industry-standard video processing
- Excellent format support
- Efficient and reliable
- Widely available on all platforms

### Why Click for CLI?

- Clean, intuitive API
- Automatic help generation
- Type validation
- Extensible with plugins

## Performance Considerations

### Whisper Model Selection

- **tiny/base**: Fast, suitable for real-time or quick processing
- **small/medium**: Balanced speed and accuracy
- **large**: Best accuracy, but slow (requires GPU for practical use)

### Optimization Strategies

1. **Audio Preprocessing**: Extract audio once, reuse for multiple exports
2. **Caching**: Cache Whisper models to avoid reloading
3. **Parallel Processing**: Process multiple videos concurrently in batch mode
4. **GPU Acceleration**: Use CUDA for Whisper inference when available

## Code Quality Standards

### Style Guidelines

- **Black**: Code formatting (line length: 100)
- **Flake8**: Linting and style checking
- **MyPy**: Type checking for type hints
- **Docstrings**: Google-style docstrings for all public functions

### Testing Requirements

- Unit tests for all core functionality
- Integration tests for CLI commands
- Test coverage minimum: 80%
- All tests must pass before merging

### Git Workflow

- **main**: Stable, production-ready code
- **develop**: Integration branch for features
- **feature/***: Individual feature branches
- **bugfix/***: Bug fix branches

### Commit Message Convention

```
<type>(<scope>): <subject>

<body>

<footer>
```

Types: feat, fix, docs, style, refactor, test, chore

## Future Ideas

- **AI-powered subtitle editing**: Suggest corrections based on context
- **Speaker diarization**: Identify different speakers in the video
- **Emotion detection**: Add emotional cues to subtitles
- **Translation**: Automatic subtitle translation to other languages
- **Accessibility**: Generate audio descriptions for visually impaired
- **Social media optimization**: Format subtitles for Instagram, TikTok, etc.

## Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Areas Needing Help

- Testing on different platforms (Windows, macOS, Linux)
- Support for additional subtitle formats
- Performance optimization
- Documentation improvements
- Translation to other languages

## Resources

- [OpenAI Whisper Documentation](https://github.com/openai/whisper)
- [FFmpeg Documentation](https://ffmpeg.org/documentation.html)
- [SRT Format Specification](https://en.wikipedia.org/wiki/SubRip)
- [WebVTT Specification](https://www.w3.org/TR/webvtt1/)
- [ASS Format Documentation](http://www.tcax.org/docs/ass-specs.htm)

## Contact

- GitHub Issues: Report bugs and request features
- Discussions: Ask questions and share ideas
- Email: duan.lu@calterah.com

---

Last updated: 2026-04-23
