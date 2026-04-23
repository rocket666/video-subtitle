# 视频字幕自动生成工具

基于 AI 语音识别的自动视频字幕生成工具，支持 3D 视频。

## 功能特性

- **AI 智能转录**：使用 OpenAI Whisper 自动从视频音频生成字幕
- **3D 视频支持**：为 3D 视频（左右格式和上下格式）添加字幕，自动适配位置
- **多种格式**：支持导出 SRT、VTT 和 ASS 格式字幕
- **批量处理**：一次处理多个视频文件
- **简单易用**：提供简洁的命令行界面

## 系统要求

- Python 3.9 或更高版本
- FFmpeg（需要单独安装）

## 安装步骤

### 1. 安装 FFmpeg

**Windows:**
```bash
# 使用 Chocolatey
choco install ffmpeg

# 或从 https://ffmpeg.org/download.html 下载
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

### 2. 安装视频字幕工具

```bash
# 克隆仓库
git clone https://github.com/yourusername/video-subtitle.git
cd video-subtitle

# 安装软件包
pip install -e .

# 或安装开发依赖
pip install -e ".[dev]"
```

## 快速开始

### 从视频生成字幕

```bash
# 基本用法（生成 SRT 文件）
video-subtitle transcribe video.mp4

# 指定输出文件和格式
video-subtitle transcribe video.mp4 --output subtitles.srt --format srt

# 使用不同的 Whisper 模型（tiny, base, small, medium, large）
video-subtitle transcribe video.mp4 --model medium

# 指定语言
video-subtitle transcribe video.mp4 --language zh  # 中文
video-subtitle transcribe video.mp4 --language en  # 英文
```

### 为视频添加字幕

```bash
# 为 2D 视频添加字幕（自动检测格式）
video-subtitle overlay video.mp4 subtitles.srt

# 为 3D 视频添加字幕（自动检测左右/上下格式）
video-subtitle overlay 3d_video.mp4 subtitles.srt --output output_3d.mp4

# 强制指定 3D 格式
video-subtitle overlay video.mp4 subtitles.srt --format SBS  # 左右格式
video-subtitle overlay video.mp4 subtitles.srt --format TB   # 上下格式

# 自定义字幕外观
video-subtitle overlay video.mp4 subtitles.srt --font-size 28 --font-color yellow
```

### 导出不同格式的字幕

```bash
# 导出为 VTT 格式
video-subtitle export video.mp4 --format vtt

# 导出为 ASS 格式
video-subtitle export video.mp4 --format ass

# 使用特定模型导出 SRT
video-subtitle export video.mp4 --format srt --model large
```

### 批量处理多个视频

```bash
# 处理目录中的所有 MP4 文件
video-subtitle batch ./videos/

# 处理特定文件模式
video-subtitle batch ./videos/ --pattern "*.mkv"

# 使用特定设置批量处理
video-subtitle batch ./videos/ --model medium --language zh --format vtt
```

## 3D 视频支持

本工具自动检测 3D 视频格式：

- **左右格式 (SBS)**：两个画面水平放置（左眼 | 右眼）
- **上下格式 (TB)**：两个画面垂直堆叠（上眼 / 下眼）
- **2D**：标准视频格式

字幕叠加会自动适配每种格式，确保最佳观看体验。

## 支持的字幕格式

- **SRT (SubRip)**：最广泛支持的格式
- **VTT (WebVTT)**：网页视频格式
- **ASS (Advanced SubStation Alpha)**：支持高级样式

## Whisper 模型选择

根据需求选择合适的模型：

| 模型   | 大小  | 速度 | 准确度 | 使用场景 |
|--------|------|------|--------|----------|
| tiny   | 39M  | 快   | 基础   | 快速测试 |
| base   | 74M  | 快   | 良好   | 一般使用（默认）|
| small  | 244M | 中等 | 较好   | 更高准确度 |
| medium | 769M | 慢   | 很好   | 高准确度 |
| large  | 1550M| 最慢 | 最佳   | 最高准确度 |

## 示例代码

查看 [examples](examples/) 目录了解 Python API 使用方法：

- [basic_usage.py](examples/basic_usage.py) - 基本转录和叠加
- [batch_processing.py](examples/batch_processing.py) - 批量处理示例

## 文档

- [安装指南](docs/installation.md)
- [使用指南](docs/usage.md)
- [3D 视频指南](docs/3d_video_guide.md)
- [API 参考](docs/api_reference.md)

## 开发

查看 [DEVELOPMENT.md](DEVELOPMENT.md) 了解项目路线图和开发指南。

查看 [CONTRIBUTING.md](CONTRIBUTING.md) 了解贡献指南。

## 许可证

MIT 许可证 - 详见 [LICENSE](LICENSE) 文件。

## 致谢

- [OpenAI Whisper](https://github.com/openai/whisper) - AI 语音识别
- [FFmpeg](https://ffmpeg.org/) - 视频处理

## 支持

- 报告问题：[GitHub Issues](https://github.com/yourusername/video-subtitle/issues)
- 文档：[docs/](docs/)

---

用 ❤️ 为视频创作者和 3D 爱好者打造
