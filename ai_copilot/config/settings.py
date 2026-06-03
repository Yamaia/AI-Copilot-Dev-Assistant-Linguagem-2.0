"""
Configurações centrais do AI Copilot.
"""

import os
from dataclasses import dataclass, field
from pathlib import Path

CONFIG_DIR = Path.home() / ".ai_copilot"
HISTORY_FILE = CONFIG_DIR / "history.json"
SETTINGS_FILE = CONFIG_DIR / "settings.json"

DEFAULT_MODEL = "claude-sonnet-4-20250514"
MAX_TOKENS = 4096
MAX_HISTORY = 50


@dataclass
class Settings:
    model: str = DEFAULT_MODEL
    max_tokens: int = MAX_TOKENS
    temperature: float = 0.7
    language: str = "pt"
    auto_save_history: bool = True
    show_token_usage: bool = True
    theme: str = "dark"
    custom_system_prompt: str = ""
    tags: list = field(default_factory=list)

    def save(self):
        import json
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        with open(SETTINGS_FILE, "w") as f:
            json.dump(self.__dict__, f, indent=2)

    @classmethod
    def load(cls) -> "Settings":
        import json
        if SETTINGS_FILE.exists():
            try:
                with open(SETTINGS_FILE) as f:
                    data = json.load(f)
                return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})
            except Exception:
                pass
        return cls()
