"""
Gerenciador de sessão e histórico de conversas.
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Optional

from config.settings import HISTORY_FILE, MAX_HISTORY, CONFIG_DIR


class Session:
    """Representa uma sessão de conversa."""

    def __init__(self, session_id: Optional[str] = None):
        self.session_id = session_id or datetime.now().strftime("%Y%m%d_%H%M%S")
        self.messages: list[dict] = []
        self.created_at = datetime.now().isoformat()
        self.title: str = "Nova sessão"
        self.tags: list[str] = []

    def add_message(self, role: str, content: str):
        self.messages.append({"role": role, "content": content})
        if len(self.messages) == 2:
            words = content.split()[:6]
            self.title = " ".join(words) + ("..." if len(content.split()) > 6 else "")

    def to_dict(self) -> dict:
        return {
            "session_id": self.session_id,
            "title": self.title,
            "created_at": self.created_at,
            "tags": self.tags,
            "messages": self.messages,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Session":
        s = cls(session_id=data["session_id"])
        s.messages = data.get("messages", [])
        s.created_at = data.get("created_at", "")
        s.title = data.get("title", "Sessão")
        s.tags = data.get("tags", [])
        return s

    @property
    def message_count(self) -> int:
        return len(self.messages)

    @property
    def context_messages(self) -> list[dict]:
        """Retorna mensagens formatadas para a API."""
        return self.messages[-MAX_HISTORY:]


class HistoryManager:
    """Persiste e gerencia múltiplas sessões."""

    def __init__(self):
        self._ensure_dir()
        self.sessions: dict[str, Session] = {}
        self._load()

    def _ensure_dir(self):
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)

    def _load(self):
        if HISTORY_FILE.exists():
            try:
                with open(HISTORY_FILE) as f:
                    data = json.load(f)
                for item in data:
                    s = Session.from_dict(item)
                    self.sessions[s.session_id] = s
            except Exception:
                self.sessions = {}

    def save(self):
        sessions_list = [s.to_dict() for s in self.sessions.values()]
        with open(HISTORY_FILE, "w") as f:
            json.dump(sessions_list, f, indent=2, ensure_ascii=False)

    def add_session(self, session: Session):
        self.sessions[session.session_id] = session

    def get_recent(self, limit: int = 10) -> list[Session]:
        sorted_sessions = sorted(
            self.sessions.values(),
            key=lambda s: s.created_at,
            reverse=True,
        )
        return sorted_sessions[:limit]

    def delete_session(self, session_id: str) -> bool:
        if session_id in self.sessions:
            del self.sessions[session_id]
            self.save()
            return True
        return False
