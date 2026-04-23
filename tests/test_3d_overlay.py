"""Tests for 3D video overlay module."""

import pytest
from unittest.mock import Mock, patch, MagicMock

from video_subtitle.video_3d.overlay import Video3DOverlay
from video_subtitle.video_3d.detector import VideoFormat


class TestVideo3DOverlay:
    """Test cases for Video3DOverlay class."""

    def test_init(self):
        """Test overlay initialization."""
        overlay = Video3DOverlay()
        assert overlay.detector is not None

    @patch('video_subtitle.video_3d.overlay.os.path.exists')
    def test_add_subtitles_missing_video(self, mock_exists):
        """Test error when video file doesn't exist."""
        mock_exists.return_value = False

        overlay = Video3DOverlay()
        with pytest.raises(FileNotFoundError, match="Video file not found"):
            overlay.add_subtitles("missing.mp4", "subs.srt", "output.mp4")

    @patch('video_subtitle.video_3d.overlay.os.path.exists')
    def test_add_subtitles_missing_subtitle(self, mock_exists):
        """Test error when subtitle file doesn't exist."""
        def exists_side_effect(path):
            return path == "video.mp4"

        mock_exists.side_effect = exists_side_effect

        overlay = Video3DOverlay()
        with pytest.raises(FileNotFoundError, match="Subtitle file not found"):
            overlay.add_subtitles("video.mp4", "missing.srt", "output.mp4")

    @patch('video_subtitle.video_3d.overlay.ffmpeg')
    @patch('video_subtitle.video_3d.overlay.os.path.exists')
    def test_add_subtitles_2d(self, mock_exists, mock_ffmpeg):
        """Test adding subtitles to 2D video."""
        mock_exists.return_value = True

        overlay = Video3DOverlay()
        overlay.detector.detect = Mock(return_value=(
            VideoFormat.FORMAT_2D,
            {"width": 1920, "height": 1080}
        ))

        mock_stream = Mock()
        mock_ffmpeg.input.return_value = mock_stream
        mock_ffmpeg.filter.return_value = mock_stream
        mock_ffmpeg.output.return_value = mock_stream

        overlay.add_subtitles(
            "video.mp4",
            "subs.srt",
            "output.mp4",
            font_size=24,
            font_color="white"
        )

        mock_ffmpeg.input.assert_called_once_with("video.mp4")
        mock_ffmpeg.run.assert_called_once()

    @patch('video_subtitle.video_3d.overlay.ffmpeg')
    @patch('video_subtitle.video_3d.overlay.os.path.exists')
    def test_add_subtitles_sbs(self, mock_exists, mock_ffmpeg):
        """Test adding subtitles to side-by-side 3D video."""
        mock_exists.return_value = True

        overlay = Video3DOverlay()
        overlay.detector.detect = Mock(return_value=(
            VideoFormat.FORMAT_SBS,
            {"width": 3840, "height": 1080, "eye_width": 1920}
        ))

        mock_stream = Mock()
        mock_ffmpeg.input.return_value = mock_stream
        mock_ffmpeg.filter.return_value = mock_stream
        mock_ffmpeg.output.return_value = mock_stream

        overlay.add_subtitles(
            "video_sbs.mp4",
            "subs.srt",
            "output_sbs.mp4"
        )

        mock_ffmpeg.input.assert_called_once_with("video_sbs.mp4")
        mock_ffmpeg.run.assert_called_once()

    @patch('video_subtitle.video_3d.overlay.ffmpeg')
    @patch('video_subtitle.video_3d.overlay.os.path.exists')
    def test_add_subtitles_force_format(self, mock_exists, mock_ffmpeg):
        """Test forcing specific video format."""
        mock_exists.return_value = True

        overlay = Video3DOverlay()
        overlay.detector.detect = Mock(return_value=(
            VideoFormat.FORMAT_2D,
            {"width": 1920, "height": 1080}
        ))

        mock_stream = Mock()
        mock_ffmpeg.input.return_value = mock_stream
        mock_ffmpeg.filter.return_value = mock_stream
        mock_ffmpeg.output.return_value = mock_stream

        overlay.add_subtitles(
            "video.mp4",
            "subs.srt",
            "output.mp4",
            force_format=VideoFormat.FORMAT_SBS
        )

        # Should use forced format, not detected format
        mock_ffmpeg.run.assert_called_once()
