"""Detect 3D video format (side-by-side, top-bottom, or 2D)."""

from enum import Enum
from typing import Tuple

import cv2


class VideoFormat(Enum):
    """Video format types."""

    FORMAT_2D = "2D"
    FORMAT_SBS = "SBS"  # Side-by-side
    FORMAT_TB = "TB"  # Top-bottom


class Video3DDetector:
    """Detect 3D video format from video file."""

    def __init__(self, aspect_ratio_threshold: float = 0.1):
        self.aspect_ratio_threshold = aspect_ratio_threshold

    def detect(self, video_path: str) -> Tuple[VideoFormat, dict]:
        """Detect video format and return metadata.

        Args:
            video_path: Path to video file

        Returns:
            Tuple of (VideoFormat, metadata dict)
        """
        cap = cv2.VideoCapture(video_path)

        if not cap.isOpened():
            raise ValueError(f"Cannot open video file: {video_path}")

        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = cap.get(cv2.CAP_PROP_FPS)
        frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

        cap.release()

        aspect_ratio = width / height

        metadata = {
            "width": width,
            "height": height,
            "fps": fps,
            "frame_count": frame_count,
            "aspect_ratio": aspect_ratio,
        }

        video_format = self._determine_format(aspect_ratio)
        metadata["format"] = video_format.value

        if video_format == VideoFormat.FORMAT_SBS:
            metadata["eye_width"] = width // 2
            metadata["eye_height"] = height
        elif video_format == VideoFormat.FORMAT_TB:
            metadata["eye_width"] = width
            metadata["eye_height"] = height // 2
        else:
            metadata["eye_width"] = width
            metadata["eye_height"] = height

        return video_format, metadata

    def _determine_format(self, aspect_ratio: float) -> VideoFormat:
        """Determine video format based on aspect ratio.

        Args:
            aspect_ratio: Width / height ratio

        Returns:
            VideoFormat enum
        """
        # Side-by-side: aspect ratio ~3.56 (for 16:9 content doubled horizontally)
        if abs(aspect_ratio - 3.56) < self.aspect_ratio_threshold:
            return VideoFormat.FORMAT_SBS

        # Top-bottom: aspect ratio ~0.89 (for 16:9 content doubled vertically)
        if abs(aspect_ratio - 0.89) < self.aspect_ratio_threshold:
            return VideoFormat.FORMAT_TB

        # Standard 2D: aspect ratio ~1.78 (16:9)
        return VideoFormat.FORMAT_2D
