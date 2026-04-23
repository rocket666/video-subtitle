"""Generate subtitle files from transcription segments."""

from typing import Dict, List

import pysrt


class SubtitleGenerator:
    """Generate subtitle files from timestamped segments."""

    @staticmethod
    def segments_to_srt(segments: List[Dict]) -> pysrt.SubRipFile:
        """Convert Whisper segments to SRT subtitle format.

        Args:
            segments: List of segments with start, end, and text

        Returns:
            SubRipFile object
        """
        subs = pysrt.SubRipFile()

        for i, segment in enumerate(segments, start=1):
            start_time = SubtitleGenerator._seconds_to_srt_time(segment["start"])
            end_time = SubtitleGenerator._seconds_to_srt_time(segment["end"])
            text = segment["text"].strip()

            sub = pysrt.SubRipItem(
                index=i, start=start_time, end=end_time, text=text
            )
            subs.append(sub)

        return subs

    @staticmethod
    def _seconds_to_srt_time(seconds: float) -> pysrt.SubRipTime:
        """Convert seconds to SRT time format.

        Args:
            seconds: Time in seconds

        Returns:
            SubRipTime object
        """
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)

        return pysrt.SubRipTime(hours=hours, minutes=minutes, seconds=secs, milliseconds=millis)

    @staticmethod
    def save_srt(segments: List[Dict], output_path: str) -> None:
        """Save segments as SRT file.

        Args:
            segments: List of segments with start, end, and text
            output_path: Path to output SRT file
        """
        subs = SubtitleGenerator.segments_to_srt(segments)
        subs.save(output_path, encoding="utf-8")
