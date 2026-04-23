# Contributing to Video Subtitle

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers and help them learn
- Focus on constructive feedback
- Respect different viewpoints and experiences

## Getting Started

### 1. Fork and Clone

```bash
# Fork the repository on GitHub, then clone your fork
git clone https://github.com/yourusername/video-subtitle.git
cd video-subtitle

# Add upstream remote
git remote add upstream https://github.com/originalowner/video-subtitle.git
```

### 2. Set Up Development Environment

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode with dev dependencies
pip install -e ".[dev]"

# Install pre-commit hooks
pre-commit install
```

### 3. Create a Branch

```bash
# Update your main branch
git checkout main
git pull upstream main

# Create a feature branch
git checkout -b feature/your-feature-name
```

## Development Workflow

### Code Style

We use automated tools to maintain code quality:

- **Black**: Code formatting (line length: 100)
- **Flake8**: Linting
- **MyPy**: Type checking

Run all checks:

```bash
# Format code
black src/ tests/

# Check linting
flake8 src/ tests/

# Type checking
mypy src/
```

### Writing Code

1. **Follow existing patterns**: Look at existing code for style and structure
2. **Add type hints**: Use Python type hints for function parameters and returns
3. **Write docstrings**: Use Google-style docstrings for all public functions
4. **Keep it simple**: Avoid over-engineering; prefer clarity over cleverness

Example:

```python
def process_video(video_path: str, output_format: str = "srt") -> str:
    """Process video and generate subtitles.

    Args:
        video_path: Path to input video file
        output_format: Subtitle format (srt, vtt, or ass)

    Returns:
        Path to generated subtitle file

    Raises:
        FileNotFoundError: If video file doesn't exist
        ValueError: If output format is not supported
    """
    # Implementation here
    pass
```

### Testing

Write tests for all new functionality:

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src/video_subtitle --cov-report=term-missing

# Run specific test file
pytest tests/test_transcriber.py
```

**Testing requirements:**
- All new features must have tests
- Bug fixes should include regression tests
- Maintain >80% code coverage
- Tests must pass before submitting PR

### Commit Messages

Use clear, descriptive commit messages following this format:

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples:**

```
feat(transcriber): add support for custom Whisper models

Allow users to load custom fine-tuned Whisper models by providing
a model path instead of just model names.

Closes #123
```

```
fix(overlay): correct subtitle positioning in TB format

Subtitles were appearing too high in top-bottom 3D videos.
Adjusted vertical positioning to center in each eye's frame.

Fixes #456
```

## Pull Request Process

### 1. Before Submitting

- [ ] Code follows style guidelines (Black, Flake8, MyPy pass)
- [ ] All tests pass
- [ ] New tests added for new functionality
- [ ] Documentation updated (if needed)
- [ ] Commit messages are clear and descriptive

### 2. Submit Pull Request

1. Push your branch to your fork
2. Open a pull request against the `main` branch
3. Fill out the PR template with:
   - Description of changes
   - Related issue numbers
   - Testing performed
   - Screenshots (if UI changes)

### 3. PR Review

- Respond to review comments promptly
- Make requested changes in new commits
- Don't force-push after review has started
- Be open to feedback and suggestions

### 4. After Merge

```bash
# Update your main branch
git checkout main
git pull upstream main

# Delete your feature branch
git branch -d feature/your-feature-name
```

## Types of Contributions

### Bug Reports

When reporting bugs, include:

- Clear, descriptive title
- Steps to reproduce
- Expected vs actual behavior
- System information (OS, Python version)
- Error messages and stack traces
- Sample video file (if applicable)

### Feature Requests

When requesting features, include:

- Clear description of the feature
- Use cases and benefits
- Possible implementation approach
- Willingness to contribute implementation

### Documentation

Documentation improvements are always welcome:

- Fix typos and grammar
- Clarify confusing sections
- Add examples and tutorials
- Translate to other languages

### Code Contributions

Areas where contributions are especially welcome:

- **New subtitle formats**: Add support for additional formats
- **Performance optimization**: Improve processing speed
- **Platform testing**: Test on different OS and configurations
- **3D format detection**: Improve accuracy of format detection
- **Error handling**: Better error messages and recovery

## Development Tips

### Testing with Sample Videos

Create a `test_videos/` directory (gitignored) for testing:

```bash
mkdir test_videos
# Add your test videos here
```

### Debugging

Use Python's built-in debugger:

```python
import pdb; pdb.set_trace()
```

Or use VS Code's debugger with launch configurations.

### Performance Profiling

Profile code to find bottlenecks:

```python
import cProfile
import pstats

profiler = cProfile.Profile()
profiler.enable()

# Your code here

profiler.disable()
stats = pstats.Stats(profiler)
stats.sort_stats('cumulative')
stats.print_stats(20)
```

## Questions?

- Open a [GitHub Discussion](https://github.com/yourusername/video-subtitle/discussions)
- Check existing [Issues](https://github.com/yourusername/video-subtitle/issues)
- Email: duan.lu@calterah.com

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to Video Subtitle! 🎉
