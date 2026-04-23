"""Command-line interface for video subtitle automation."""

import os
from pathlib import Path

import click

from video_subtitle.core.audio_extractor import AudioExtractor
from video_subtitle.core.transcriber import Transcriber
from video_subtitle.exporters.srt_exporter import SRTExporter
from video_subtitle.exporters.vtt_exporter import VTTExporter
from video_subtitle.exporters.ass_exporter import ASSExporter
from video_subtitle.video_3d.overlay import Video3DOverlay
from video_subtitle.config import Config


@click.group()
@click.version_option(version="0.1.0")
def main():
    """Video Subtitle - Automatic video subtitle generation with 3D support."""
    pass


@main.command()
@click.argument("video_path", type=click.Path(exists=True))
@click.option(
    "--output",
    "-o",
    type=click.Path(),
    help="Output subtitle file path (default: video_name.srt)",
)
@click.option(
    "--model",
    "-m",
    default="base",
    type=click.Choice(["tiny", "base", "small", "medium", "large"]),
    help="Whisper model size",
)
@click.option("--language", "-l", help="Language code (zh, en, etc.)")
@click.option("--format", "-f", default="srt", type=click.Choice(["srt", "vtt", "ass"]), help="Output format")
def transcribe(video_path, output, model, language, format):
    """Generate subtitles from video audio using AI transcription."""
    click.echo(f"Processing video: {video_path}")

    # Extract audio
    click.echo("Extracting audio...")
    extractor = AudioExtractor()
    audio_path = extractor.extract(video_path)

    # Transcribe
    click.echo(f"Transcribing with Whisper {model} model...")
    transcriber = Transcriber(model_name=model, language=language)
    segments = transcriber.get_segments(audio_path)

    # Determine output path
    if not output:
        video_stem = Path(video_path).stem
        output = f"{video_stem}.{format}"

    # Export
    click.echo(f"Exporting to {format.upper()} format...")
    if format == "srt":
        SRTExporter.export(segments, output)
    elif format == "vtt":
        VTTExporter.export(segments, output)
    elif format == "ass":
        ASSExporter.export(segments, output)

    click.echo(f"✓ Subtitles saved to: {output}")

    # Clean up temp audio
    if os.path.exists(audio_path):
        os.remove(audio_path)


@main.command()
@click.argument("video_path", type=click.Path(exists=True))
@click.argument("subtitle_path", type=click.Path(exists=True))
@click.option(
    "--output",
    "-o",
    type=click.Path(),
    help="Output video file path (default: video_name_subtitled.mp4)",
)
@click.option("--font-size", default=24, help="Subtitle font size")
@click.option("--font-color", default="white", help="Subtitle font color")
@click.option(
    "--format",
    "-f",
    type=click.Choice(["auto", "2D", "SBS", "TB"]),
    default="auto",
    help="Force video format (auto-detect by default)",
)
def overlay(video_path, subtitle_path, output, font_size, font_color, format):
    """Add subtitles to video with 3D format support."""
    click.echo(f"Adding subtitles to: {video_path}")

    # Determine output path
    if not output:
        video_stem = Path(video_path).stem
        video_ext = Path(video_path).suffix
        output = f"{video_stem}_subtitled{video_ext}"

    # Add subtitles
    overlay_engine = Video3DOverlay()

    force_format = None
    if format != "auto":
        from video_subtitle.video_3d.detector import VideoFormat
        force_format = VideoFormat(format)

    click.echo("Processing video...")
    overlay_engine.add_subtitles(
        video_path,
        subtitle_path,
        output,
        font_size=font_size,
        font_color=font_color,
        force_format=force_format,
    )

    click.echo(f"✓ Video with subtitles saved to: {output}")


@main.command()
@click.argument("video_path", type=click.Path(exists=True))
@click.option(
    "--format",
    "-f",
    default="srt",
    type=click.Choice(["srt", "vtt", "ass"]),
    help="Export format",
)
@click.option(
    "--output",
    "-o",
    type=click.Path(),
    help="Output file path",
)
@click.option(
    "--model",
    "-m",
    default="base",
    type=click.Choice(["tiny", "base", "small", "medium", "large"]),
    help="Whisper model size",
)
@click.option("--language", "-l", help="Language code (zh, en, etc.)")
def export(video_path, format, output, model, language):
    """Export subtitle text from video in specified format."""
    click.echo(f"Exporting subtitles from: {video_path}")

    # Extract audio
    click.echo("Extracting audio...")
    extractor = AudioExtractor()
    audio_path = extractor.extract(video_path)

    # Transcribe
    click.echo(f"Transcribing with Whisper {model} model...")
    transcriber = Transcriber(model_name=model, language=language)
    segments = transcriber.get_segments(audio_path)

    # Determine output path
    if not output:
        video_stem = Path(video_path).stem
        output = f"{video_stem}.{format}"

    # Export
    click.echo(f"Exporting to {format.upper()} format...")
    if format == "srt":
        SRTExporter.export(segments, output)
    elif format == "vtt":
        VTTExporter.export(segments, output)
    elif format == "ass":
        ASSExporter.export(segments, output)

    click.echo(f"✓ Subtitles exported to: {output}")

    # Clean up temp audio
    if os.path.exists(audio_path):
        os.remove(audio_path)


@main.command()
@click.argument("directory", type=click.Path(exists=True))
@click.option(
    "--pattern",
    "-p",
    default="*.mp4",
    help="File pattern to match (e.g., *.mp4, *.mkv)",
)
@click.option(
    "--model",
    "-m",
    default="base",
    type=click.Choice(["tiny", "base", "small", "medium", "large"]),
    help="Whisper model size",
)
@click.option("--language", "-l", help="Language code (zh, en, etc.)")
@click.option(
    "--format",
    "-f",
    default="srt",
    type=click.Choice(["srt", "vtt", "ass"]),
    help="Output format",
)
def batch(directory, pattern, model, language, format):
    """Process multiple videos in a directory."""
    from glob import glob

    video_files = glob(os.path.join(directory, pattern))

    if not video_files:
        click.echo(f"No files matching '{pattern}' found in {directory}")
        return

    click.echo(f"Found {len(video_files)} video(s) to process")

    for i, video_path in enumerate(video_files, 1):
        click.echo(f"\n[{i}/{len(video_files)}] Processing: {Path(video_path).name}")

        try:
            # Extract audio
            extractor = AudioExtractor()
            audio_path = extractor.extract(video_path)

            # Transcribe
            transcriber = Transcriber(model_name=model, language=language)
            segments = transcriber.get_segments(audio_path)

            # Export
            video_stem = Path(video_path).stem
            output = os.path.join(directory, f"{video_stem}.{format}")

            if format == "srt":
                SRTExporter.export(segments, output)
            elif format == "vtt":
                VTTExporter.export(segments, output)
            elif format == "ass":
                ASSExporter.export(segments, output)

            click.echo(f"✓ Saved: {output}")

            # Clean up temp audio
            if os.path.exists(audio_path):
                os.remove(audio_path)

        except Exception as e:
            click.echo(f"✗ Error processing {video_path}: {str(e)}", err=True)

    click.echo(f"\n✓ Batch processing complete!")


if __name__ == "__main__":
    main()
