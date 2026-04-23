---
name: video-subtitle
description: Video subtitle project development assistant
version: 0.1.0
---

# Video Subtitle Development Skill

This skill helps developers work efficiently on the video subtitle automation project.

## Commands

### /video-subtitle check

Run all quality checks (tests, linting, type checking, formatting).

**Usage:**
```
/video-subtitle check
```

**What it does:**
1. Runs Black to check code formatting
2. Runs Flake8 for linting
3. Runs MyPy for type checking
4. Runs pytest with coverage

### /video-subtitle test-3d

Run 3D video processing tests specifically.

**Usage:**
```
/video-subtitle test-3d
```

**What it does:**
1. Runs tests in `tests/test_3d_overlay.py`
2. Runs tests in `tests/test_detector.py`
3. Shows detailed output for 3D-specific functionality

### /video-subtitle add-format <format>

Scaffold a new subtitle format exporter.

**Usage:**
```
/video-subtitle add-format sbv
```

**What it does:**
1. Creates `src/video_subtitle/exporters/<format>_exporter.py`
2. Adds boilerplate code with proper structure
3. Updates CLI to support the new format
4. Creates test file `tests/test_<format>_exporter.py`
5. Updates documentation

**Arguments:**
- `format`: The subtitle format name (e.g., sbv, sub, txt)

### /video-subtitle docs

Update documentation after code changes.

**Usage:**
```
/video-subtitle docs
```

**What it does:**
1. Scans for new CLI commands and updates README
2. Updates API reference documentation
3. Checks for outdated examples
4. Suggests documentation improvements

### /video-subtitle fix-imports

Fix import statements and organize them properly.

**Usage:**
```
/video-subtitle fix-imports
```

**What it does:**
1. Runs isort to organize imports
2. Fixes relative vs absolute imports
3. Removes unused imports
4. Groups imports by standard/third-party/local

## Workflow Examples

### Adding a New Feature

```
1. /video-subtitle check          # Ensure starting point is clean
2. [Implement your feature]
3. /video-subtitle check          # Verify code quality
4. /video-subtitle docs           # Update documentation
5. git commit -m "feat: your feature"
```

### Adding a New Subtitle Format

```
1. /video-subtitle add-format sbv
2. [Implement the format-specific logic]
3. /video-subtitle check
4. git commit -m "feat(exporters): add SBV format support"
```

### Working on 3D Video Features

```
1. [Make changes to 3D detection or overlay]
2. /video-subtitle test-3d        # Run 3D-specific tests
3. /video-subtitle check          # Full quality check
4. git commit -m "fix(3d): improve format detection"
```

## Troubleshooting

### FFmpeg Issues

If you encounter FFmpeg-related errors:

1. Check FFmpeg installation: `ffmpeg -version`
2. Verify FFmpeg is in PATH
3. On Windows, restart terminal after installing FFmpeg

### Whisper Model Issues

If Whisper models fail to load:

1. Check internet connection (first download)
2. Verify disk space (~1-3GB needed)
3. Clear cache: `rm -rf ~/.cache/whisper/`

### Import Errors

If you see import errors:

1. Ensure you're in the project root
2. Reinstall in development mode: `pip install -e .`
3. Run `/video-subtitle fix-imports`

## Project Structure Reference

```
src/video_subtitle/
├── core/              # Core transcription functionality
│   ├── audio_extractor.py
│   ├── transcriber.py
│   └── subtitle_generator.py
├── video_3d/          # 3D video support
│   ├── detector.py
│   └── overlay.py
├── exporters/         # Subtitle format exporters
│   ├── srt_exporter.py
│   ├── vtt_exporter.py
│   └── ass_exporter.py
├── cli.py            # Command-line interface
└── config.py         # Configuration management
```

## Best Practices

1. **Always run checks before committing**: Use `/video-subtitle check`
2. **Test 3D features thoroughly**: Use `/video-subtitle test-3d`
3. **Keep documentation updated**: Run `/video-subtitle docs` after changes
4. **Follow the style guide**: Black, Flake8, MyPy must pass
5. **Write tests for new features**: Maintain >80% coverage

## Quick Reference

| Command | Purpose |
|---------|---------|
| `/video-subtitle check` | Run all quality checks |
| `/video-subtitle test-3d` | Test 3D video features |
| `/video-subtitle add-format <fmt>` | Add new subtitle format |
| `/video-subtitle docs` | Update documentation |
| `/video-subtitle fix-imports` | Organize imports |

---

**Note**: This skill is designed to work with Claude Code. Make sure you're in the project root directory when using these commands.
