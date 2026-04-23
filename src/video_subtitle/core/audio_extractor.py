"""Audio extraction from video files."""

import os
import tempfile
from pathlib import Path
from typing import Optional

import ffmpeg


class AudioExtractor:
    """Extract audio from video files using FFmpeg."""

    def __init__(self, sample_rate: int = 16000):
        self.sample_rate = sample_rate

    def extract(self, video_path: str, output_path: Optional[str] = None) -> str:
        """Extract audio from video file.

        Args:
            video_path: Path to input video file
            output_path: Path to output audio file (optional, creates temp file if None)

        Returns:
            Path to extracted audio file
        """
        if not os.path.exists(video_path):
            raise FileNotFoundError(f"Video file not found: {video_path}")

        if output_path is None:
            temp_dir = tempfile.gettempdir()
            output_path = os.path.join(
                temp_dir, f"{Path(video_path).stem}_audio.wav"
            )

        try:
            stream = ffmpeg.input(video_path)
            stream = ffmpeg.output(
                stream,
                output_path,
                acodec="pcm_s16le",
                ac=1,
                ar=str(self.sample_rate),
            )
            ffmpeg.run(stream, overwrite_output=True, quiet=True)
        except ffmpeg.Error as e:
            raise RuntimeError(f"Failed to extract audio: {e.stderr.decode()}") from e

        return output_path
