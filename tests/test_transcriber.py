"""Tests for transcriber module."""

import pytest
from unittest.mock import Mock, patch, MagicMock

from video_subtitle.core.transcriber import Transcriber


class TestTranscriber:
    """Test cases for Transcriber class."""

    def test_init_default(self):
        """Test transcriber initialization with defaults."""
        transcriber = Transcriber()
        assert transcriber.model_name == "base"
        assert transcriber.device is None
        assert transcriber.language is None
        assert transcriber.model is None

    def test_init_custom(self):
        """Test transcriber initialization with custom parameters."""
        transcriber = Transcriber(
            model_name="medium",
            device="cuda",
            language="zh"
        )
        assert transcriber.model_name == "medium"
        assert transcriber.device == "cuda"
        assert transcriber.language == "zh"

    @patch('video_subtitle.core.transcriber.whisper.load_model')
    def test_load_model(self, mock_load_model):
        """Test model loading."""
        mock_model = Mock()
        mock_load_model.return_value = mock_model

        transcriber = Transcriber(model_name="base")
        transcriber.load_model()

        mock_load_model.assert_called_once_with("base", device=None)
        assert transcriber.model == mock_model

    @patch('video_subtitle.core.transcriber.whisper.load_model')
    def test_load_model_only_once(self, mock_load_model):
        """Test that model is only loaded once."""
        mock_model = Mock()
        mock_load_model.return_value = mock_model

        transcriber = Transcriber()
        transcriber.load_model()
        transcriber.load_model()  # Second call

        mock_load_model.assert_called_once()

    @patch('video_subtitle.core.transcriber.whisper.load_model')
    def test_transcribe(self, mock_load_model):
        """Test transcription."""
        mock_model = Mock()
        mock_result = {
            "text": "Hello world",
            "segments": [
                {"start": 0.0, "end": 1.5, "text": "Hello"},
                {"start": 1.5, "end": 3.0, "text": "world"}
            ]
        }
        mock_model.transcribe.return_value = mock_result
        mock_load_model.return_value = mock_model

        transcriber = Transcriber(language="en")
        result = transcriber.transcribe("test.wav", verbose=False)

        assert result == mock_result
        mock_model.transcribe.assert_called_once()

    @patch('video_subtitle.core.transcriber.whisper.load_model')
    def test_get_segments(self, mock_load_model):
        """Test getting segments."""
        mock_model = Mock()
        mock_segments = [
            {"start": 0.0, "end": 1.5, "text": "Hello"},
            {"start": 1.5, "end": 3.0, "text": "world"}
        ]
        mock_model.transcribe.return_value = {"segments": mock_segments}
        mock_load_model.return_value = mock_model

        transcriber = Transcriber()
        segments = transcriber.get_segments("test.wav")

        assert segments == mock_segments
