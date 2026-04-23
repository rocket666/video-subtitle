"""Export subtitles in WebVTT format."""

from typing import List, Dict

import webvtt


class VTTExporter:
    """Export subtitles in WebVTT format."""

    @staticmethod
    def export(segments: List[Dict], output_path: str) -> None:
        """Export segments to VTT file.

        Args:
            segments: List of segments with start, end, and text
            output_path: Path to output VTT file
        """
        vtt = webvtt.WebVTT()

        for segment in segments:
            start_time = VTTExporter._seconds_to_vtt_time(segment["start"])
            end_time = VTTExporter._seconds_to_vtt_time(segment["end"])
            text = segment["text"].strip()

            caption = webvtt.Caption(start_time, end_time, text)
            vtt.captions.append(caption)

        vtt.save(output_path)

    @staticmethod
    def _seconds_to_vtt_time(seconds: float) -> str:
        """Convert seconds to VTT time format (HH:MM:SS.mmm)."""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)

        return f"{hours:02d}:{minutes:02d}:{secs:02d}.{millis:03d}"
