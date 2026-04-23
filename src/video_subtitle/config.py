"""Configuration management for video subtitle."""

import os
from typing import Optional

import yaml


class Config:
    """Configuration manager."""

    def __init__(self, config_path: Optional[str] = None):
        self.config_path = config_path or os.path.expanduser("~/.video_subtitle.yaml")
        self.config = self._load_config()

    def _load_config(self) -> dict:
        """Load configuration from file."""
        if os.path.exists(self.config_path):
            with open(self.config_path, "r", encoding="utf-8") as f:
                return yaml.safe_load(f) or {}
        return self._default_config()

    def _default_config(self) -> dict:
        """Get default configuration."""
        return {
            "whisper": {"model": "base", "language": None, "device": None},
            "subtitle": {
                "font_size": 24,
                "font_color": "white",
                "font_name": "Arial",
            },
            "output": {"format": "srt", "directory": "./output"},
        }

    def save(self) -> None:
        """Save configuration to file."""
        os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
        with open(self.config_path, "w", encoding="utf-8") as f:
            yaml.dump(self.config, f, default_flow_style=False)

    def get(self, key: str, default=None):
        """Get configuration value."""
        keys = key.split(".")
        value = self.config
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
            else:
                return default
        return value if value is not None else default

    def set(self, key: str, value) -> None:
        """Set configuration value."""
        keys = key.split(".")
        config = self.config
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        config[keys[-1]] = value
