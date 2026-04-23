"""Export subtitles in ASS (Advanced SubStation Alpha) format."""

from typing import List, Dict

import ass


class ASSExporter:
    """Export subtitles in ASS format."""

    @staticmethod
    def export(
        segments: List[Dict],
        output_path: str,
        font_name: str = "Arial",
        font_size: int = 20,
    ) -> None:
        """Export segments to ASS file.

        Args:
            segments: List of segments with start, end, and text
            output_path: Path to output ASS file
            font_name: Font name for subtitles
            font_size: Font size for subtitles
        """
        doc = ass.Document()

        # Create default style
        style = ass.Style(
            name="Default",
            fontname=font_name,
            fontsize=font_size,
            primary_color=ass.Color(r=0xFF, g=0xFF, b=0xFF, a=0x00),
            secondary_color=ass.Color(r=0xFF, g=0x00, b=0x00, a=0x00),
            outline_color=ass.Color(r=0x00, g=0x00, b=0x00, a=0x00),
            back_color=ass.Color(r=0x00, g=0x00, b=0x00, a=0x80),
            bold=False,
            italic=False,
            underline=False,
            strike_out=False,
            scale_x=100.0,
            scale_y=100.0,
            spacing=0.0,
            angle=0.0,
            border_style=1,
            outline=2.0,
            shadow=2.0,
            alignment=2,
            margin_l=10,
            margin_r=10,
            margin_v=10,
            encoding=1,
        )
        doc.styles.append(style)

        # Add events (subtitles)
        for segment in segments:
            start_time = ASSExporter._seconds_to_ass_time(segment["start"])
            end_time = ASSExporter._seconds_to_ass_time(segment["end"])
            text = segment["text"].strip()

            event = ass.Dialogue(
                start=start_time, end=end_time, text=text, style="Default"
            )
            doc.events.append(event)

        with open(output_path, "w", encoding="utf-8-sig") as f:
            doc.dump_file(f)

    @staticmethod
    def _seconds_to_ass_time(seconds: float) -> float:
        """Convert seconds to ASS time format (centiseconds).

        Args:
            seconds: Time in seconds

        Returns:
            Time in centiseconds
        """
        return seconds
