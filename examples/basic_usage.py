"""Basic usage example for video subtitle generation."""

from video_subtitle.core.audio_extractor import AudioExtractor
from video_subtitle.core.transcriber import Transcriber
from video_subtitle.exporters.srt_exporter import SRTExporter
from video_subtitle.video_3d.overlay import Video3DOverlay


def main():
    """Demonstrate basic video subtitle workflow."""

    # Example 1: Generate subtitles from video
    print("Example 1: Generate subtitles from video")
    print("-" * 50)

    video_path = "sample_video.mp4"

    # Step 1: Extract audio
    print("Extracting audio...")
    extractor = AudioExtractor()
    audio_path = extractor.extract(video_path)

    # Step 2: Transcribe audio
    print("Transcribing audio with Whisper...")
    transcriber = Transcriber(model_name="base", language="en")
    segments = transcriber.get_segments(audio_path)

    # Step 3: Export to SRT
    print("Exporting to SRT format...")
    SRTExporter.export(segments, "output.srt")
    print("✓ Subtitles saved to output.srt")

    # Example 2: Add subtitles to video
    print("\nExample 2: Add subtitles to video")
    print("-" * 50)

    overlay = Video3DOverlay()
    overlay.add_subtitles(
        video_path="sample_video.mp4",
        subtitle_path="output.srt",
        output_path="video_with_subtitles.mp4",
        font_size=24,
        font_color="white"
    )
    print("✓ Video with subtitles saved to video_with_subtitles.mp4")

    # Example 3: Process 3D video
    print("\nExample 3: Process 3D video")
    print("-" * 50)

    overlay.add_subtitles(
        video_path="3d_video_sbs.mp4",
        subtitle_path="output.srt",
        output_path="3d_video_with_subtitles.mp4",
        font_size=28,
        font_color="yellow"
    )
    print("✓ 3D video with subtitles saved to 3d_video_with_subtitles.mp4")


if __name__ == "__main__":
    main()
