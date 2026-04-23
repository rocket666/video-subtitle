"""Batch processing example for multiple videos."""

import os
from pathlib import Path
from typing import List

from video_subtitle.core.audio_extractor import AudioExtractor
from video_subtitle.core.transcriber import Transcriber
from video_subtitle.exporters.srt_exporter import SRTExporter
from video_subtitle.exporters.vtt_exporter import VTTExporter


def process_video(
    video_path: str,
    output_dir: str,
    transcriber: Transcriber,
    output_format: str = "srt"
) -> None:
    """Process a single video file.

    Args:
        video_path: Path to video file
        output_dir: Directory for output files
        transcriber: Transcriber instance (reused for efficiency)
        output_format: Output subtitle format (srt or vtt)
    """
    print(f"Processing: {Path(video_path).name}")

    try:
        # Extract audio
        extractor = AudioExtractor()
        audio_path = extractor.extract(video_path)

        # Transcribe
        segments = transcriber.get_segments(audio_path)

        # Export
        video_stem = Path(video_path).stem
        output_path = os.path.join(output_dir, f"{video_stem}.{output_format}")

        if output_format == "srt":
            SRTExporter.export(segments, output_path)
        elif output_format == "vtt":
            VTTExporter.export(segments, output_path)

        print(f"✓ Saved: {output_path}")

        # Clean up temp audio
        if os.path.exists(audio_path):
            os.remove(audio_path)

    except Exception as e:
        print(f"✗ Error: {str(e)}")


def batch_process(
    video_dir: str,
    output_dir: str,
    pattern: str = "*.mp4",
    model: str = "base",
    language: str = None,
    output_format: str = "srt"
) -> None:
    """Process multiple videos in a directory.

    Args:
        video_dir: Directory containing videos
        output_dir: Directory for output subtitle files
        pattern: File pattern to match (e.g., *.mp4, *.mkv)
        model: Whisper model size
        language: Language code (None for auto-detect)
        output_format: Output subtitle format
    """
    from glob import glob

    # Find video files
    video_files = glob(os.path.join(video_dir, pattern))

    if not video_files:
        print(f"No files matching '{pattern}' found in {video_dir}")
        return

    print(f"Found {len(video_files)} video(s) to process")
    print(f"Model: {model}, Language: {language or 'auto'}, Format: {output_format}")
    print("-" * 60)

    # Create output directory
    os.makedirs(output_dir, exist_ok=True)

    # Initialize transcriber once (reuse for all videos)
    transcriber = Transcriber(model_name=model, language=language)
    transcriber.load_model()  # Pre-load model

    # Process each video
    for i, video_path in enumerate(video_files, 1):
        print(f"\n[{i}/{len(video_files)}]")
        process_video(video_path, output_dir, transcriber, output_format)

    print("\n" + "=" * 60)
    print(f"✓ Batch processing complete! Processed {len(video_files)} videos.")


def main():
    """Demonstrate batch processing."""

    # Example 1: Process all MP4 files in a directory
    print("Example 1: Batch process MP4 files")
    print("=" * 60)

    batch_process(
        video_dir="./videos",
        output_dir="./subtitles",
        pattern="*.mp4",
        model="base",
        language="en",
        output_format="srt"
    )

    # Example 2: Process MKV files with different settings
    print("\n\nExample 2: Batch process MKV files with VTT output")
    print("=" * 60)

    batch_process(
        video_dir="./videos",
        output_dir="./subtitles_vtt",
        pattern="*.mkv",
        model="medium",
        language="zh",
        output_format="vtt"
    )


if __name__ == "__main__":
    main()
