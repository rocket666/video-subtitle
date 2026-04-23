"""Speech-to-text transcription using OpenAI Whisper."""

from typing import Dict, List, Optional

import whisper
from tqdm import tqdm


class Transcriber:
    """Transcribe audio to text using Whisper AI."""

    def __init__(
        self,
        model_name: str = "base",
        device: Optional[str] = None,
        language: Optional[str] = None,
    ):
        """Initialize transcriber.

        Args:
            model_name: Whisper model size (tiny, base, small, medium, large)
            device: Device to run on (cuda, cpu, or None for auto)
            language: Language code (zh, en, etc.) or None for auto-detect
        """
        self.model_name = model_name
        self.device = device
        self.language = language
        self.model = None

    def load_model(self) -> None:
        """Load Whisper model."""
        if self.model is None:
            print(f"Loading Whisper {self.model_name} model...")
            self.model = whisper.load_model(self.model_name, device=self.device)

    def transcribe(self, audio_path: str, verbose: bool = True) -> Dict:
        """Transcribe audio file to text with timestamps.

        Args:
            audio_path: Path to audio file
            verbose: Show progress bar

        Returns:
            Dictionary with transcription results including segments
        """
        self.load_model()

        options = {
            "language": self.language,
            "task": "transcribe",
            "verbose": verbose,
        }

        result = self.model.transcribe(audio_path, **options)
        return result

    def get_segments(self, audio_path: str) -> List[Dict]:
        """Get timestamped transcript segments.

        Args:
            audio_path: Path to audio file

        Returns:
            List of segments with start, end, and text
        """
        result = self.transcribe(audio_path, verbose=False)
        return result.get("segments", [])
