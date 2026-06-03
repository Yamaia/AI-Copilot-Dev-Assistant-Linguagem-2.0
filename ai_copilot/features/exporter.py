"""
Exporta sessões de conversa para arquivo Markdown.
"""

from __future__ import annotations

from pathlib import Path
from datetime import datetime

from core.session import Session


def export_to_markdown(session: Session, output_dir: Path = Path(".")) -> Path:
    """Exporta a sessão como arquivo Markdown."""
    filename = f"copilot_{session.session_id}.md"
    output_path = output_dir / filename

    lines = [
        f"# AI Copilot — {session.title}\n",
        f"> Sessão: `{session.session_id}`  \n",
        f"> Exportado em: {datetime.now().strftime('%d/%m/%Y %H:%M')}  \n",
        f"> Mensagens: {session.message_count}\n\n",
        "---\n\n",
    ]

    for msg in session.messages:
        role = "**Você**" if msg["role"] == "user" else "**AI Copilot**"
        lines.append(f"### {role}\n\n")
        lines.append(msg["content"])
        lines.append("\n\n---\n\n")

    output_path.write_text("".join(lines), encoding="utf-8")
    return output_path
