"""Tests for subtitle exporters."""

import pytest
import tempfile
import os

from video_subtitle.exporters.srt_exporter import SRTExporter
from video_subtitle.exporters.vtt_exporter import VTTExporter
from video_subtitle.exporters.ass_exporter import ASSExporter


class TestSRTExporter:
    """Test cases for SRT exporter."""

    def test_export_srt(self):
        """Test exporting to SRT format."""
        segments = [
            {"start": 0.0, "end": 2.5, "text": "Hello world"},
            {"start": 2.5, "end": 5.0, "text": "This is a test"},
        ]

        with tempfile.NamedTemporaryFile(mode='w', suffix='.srt', delete=False) as f:
            output_path = f.name

        try:
            SRTExporter.export(segments, output_path)

            assert os.path.exists(output_path)

            with open(output_path, 'r', encoding='utf-8') as f:
                content = f.read()

            assert "Hello world" in content
            assert "This is a test" in content
            assert "00:00:00,000" in content
            assert "00:00:02,500" in content

        finally:
            if os.path.exists(output_path):
                os.remove(output_path)


class TestVTTExporter:
    """Test cases for VTT exporter."""

    def test_export_vtt(self):
        """Test exporting to VTT format."""
        segments = [
            {"start": 0.0, "end": 2.5, "text": "Hello world"},
            {"start": 2.5, "end": 5.0, "text": "This is a test"},
        ]

        with tempfile.NamedTemporaryFile(mode='w', suffix='.vtt', delete=False) as f:
            output_path = f.name

        try:
            VTTExporter.export(segments, output_path)

            assert os.path.exists(output_path)

            with open(output_path, 'r', encoding='utf-8') as f:
                content = f.read()

            assert "WEBVTT" in content
            assert "Hello world" in content
            assert "This is a test" in content

        finally:
            if os.path.exists(output_path):
                os.remove(output_path)


class TestASSExporter:
    """Test cases for ASS exporter."""

    def test_export_ass(self):
        """Test exporting to ASS format."""
        segments = [
            {"start": 0.0, "end": 2.5, "text": "Hello world"},
            {"start": 2.5, "end": 5.0, "text": "This is a test"},
        ]

        with tempfile.NamedTemporaryFile(mode='w', suffix='.ass', delete=False) as f:
            output_path = f.name

        try:
            ASSExporter.export(segments, output_path)

            assert os.path.exists(output_path)

            with open(output_path, 'r', encoding='utf-8') as f:
                content = f.read()

            assert "[Script Info]" in content
            assert "Hello world" in content
            assert "This is a test" in content

        finally:
            if os.path.exists(output_path):
                os.remove(output_path)

    def test_export_ass_custom_font(self):
        """Test exporting to ASS with custom font settings."""
        segments = [
            {"start": 0.0, "end": 2.5, "text": "Custom font test"},
        ]

        with tempfile.NamedTemporaryFile(mode='w', suffix='.ass', delete=False) as f:
            output_path = f.name

        try:
            ASSExporter.export(
                segments,
                output_path,
                font_name="Comic Sans MS",
                font_size=28
            )

            assert os.path.exists(output_path)

        finally:
            if os.path.exists(output_path):
                os.remove(output_path)
