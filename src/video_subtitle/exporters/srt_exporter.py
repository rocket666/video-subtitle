"""Export subtitles in SRT format."""

from typing import List, Dict

import pysrt


class SRTExporter:
    """Export subtitles in SRT format."""

    @staticmethod
    def export(segments: List[Dict], output_path: str) -> None:
        """Export segments to SRT file.

        Args:
            segments: List of segments with start, end, and text
            output_path: Path to output SRT file
        """
        subs = pysrt.SubRipFile()

        for i, segment in enumerate(segments, start=1):
            start_time = SRTExporter._seconds_to_srt_time(segment["start"])
            end_time = SRTExporter._seconds_to_srt_time(segment["end"])
            text = segment["text"].strip()

            sub = pysrt.SubRipItem(
                index=i, start=start_time, end=end_time, text=text
            )
            subs.append(sub)

        subs.save(output_path, encoding="utf-8")

    @staticmethod
    def _seconds_to_srt_time(seconds: float) -> pysrt.SubRipTime:
        """Convert seconds to SRT time format."""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)

        return pysrt.SubRipTime(
            hours=hours, minutes=minutes, seconds=secs, milliseconds=millis
        )
