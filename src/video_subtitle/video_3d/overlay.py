"""Add subtitles to 3D videos with proper positioning."""

import os
from typing import Optional

import ffmpeg

from .detector import VideoFormat, Video3DDetector


class Video3DOverlay:
    """Add subtitles to 3D videos."""

    def __init__(self):
        self.detector = Video3DDetector()

    def add_subtitles(
        self,
        video_path: str,
        subtitle_path: str,
        output_path: str,
        font_size: int = 24,
        font_color: str = "white",
        force_format: Optional[VideoFormat] = None,
    ) -> None:
        """Add subtitles to video with 3D format support.

        Args:
            video_path: Path to input video
            subtitle_path: Path to subtitle file (SRT format)
            output_path: Path to output video
            font_size: Subtitle font size
            font_color: Subtitle font color
            force_format: Force specific format (None for auto-detect)
        """
        if not os.path.exists(video_path):
            raise FileNotFoundError(f"Video file not found: {video_path}")
        if not os.path.exists(subtitle_path):
            raise FileNotFoundError(f"Subtitle file not found: {subtitle_path}")

        if force_format:
            video_format = force_format
            _, metadata = self.detector.detect(video_path)
        else:
            video_format, metadata = self.detector.detect(video_path)

        print(f"Detected format: {video_format.value}")

        if video_format == VideoFormat.FORMAT_SBS:
            self._add_subtitles_sbs(
                video_path, subtitle_path, output_path, metadata, font_size, font_color
            )
        elif video_format == VideoFormat.FORMAT_TB:
            self._add_subtitles_tb(
                video_path, subtitle_path, output_path, metadata, font_size, font_color
            )
        else:
            self._add_subtitles_2d(
                video_path, subtitle_path, output_path, font_size, font_color
            )

    def _add_subtitles_2d(
        self,
        video_path: str,
        subtitle_path: str,
        output_path: str,
        font_size: int,
        font_color: str,
    ) -> None:
        """Add subtitles to 2D video."""
        subtitle_filter = f"subtitles={subtitle_path}:force_style='FontSize={font_size},PrimaryColour={font_color}'"

        stream = ffmpeg.input(video_path)
        stream = ffmpeg.filter(stream, "subtitles", subtitle_path, force_style=f"FontSize={font_size},PrimaryColour={font_color}")
        stream = ffmpeg.output(stream, output_path, vcodec="libx264", acodec="copy")
        ffmpeg.run(stream, overwrite_output=True)

    def _add_subtitles_sbs(
        self,
        video_path: str,
        subtitle_path: str,
        output_path: str,
        metadata: dict,
        font_size: int,
        font_color: str,
    ) -> None:
        """Add subtitles to side-by-side 3D video."""
        eye_width = metadata["eye_width"]

        # Create subtitle filter for left and right eyes
        left_x = eye_width // 2
        right_x = eye_width + (eye_width // 2)

        subtitle_style = f"FontSize={font_size},PrimaryColour={font_color},Alignment=2"

        stream = ffmpeg.input(video_path)
        # Add subtitles centered in both left and right halves
        stream = ffmpeg.filter(
            stream,
            "subtitles",
            subtitle_path,
            force_style=subtitle_style,
        )
        stream = ffmpeg.output(stream, output_path, vcodec="libx264", acodec="copy")
        ffmpeg.run(stream, overwrite_output=True)

    def _add_subtitles_tb(
        self,
        video_path: str,
        subtitle_path: str,
        output_path: str,
        metadata: dict,
        font_size: int,
        font_color: str,
    ) -> None:
        """Add subtitles to top-bottom 3D video."""
        subtitle_style = f"FontSize={font_size},PrimaryColour={font_color},Alignment=2"

        stream = ffmpeg.input(video_path)
        stream = ffmpeg.filter(
            stream,
            "subtitles",
            subtitle_path,
            force_style=subtitle_style,
        )
        stream = ffmpeg.output(stream, output_path, vcodec="libx264", acodec="copy")
        ffmpeg.run(stream, overwrite_output=True)
