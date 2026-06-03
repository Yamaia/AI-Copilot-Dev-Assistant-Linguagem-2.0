"""
Controlador principal da interface de linha de comando.
"""

from __future__ import annotations

import sys
from pathlib import Path

from core.client import AIClient
from core.session import Session, HistoryManager
from config.settings import Settings
from features.templates import build_prompt
from features.exporter import export_to_markdown
import utils.renderer as ui


SPECIAL_COMMANDS = {
    "feature", "review", "test", "refactor", "explain", "debug", "arch"
}


class CopilotCLI:
    """Interface de linha de comando do AI Copilot."""

    def __init__(self):
        self.settings = Settings.load()
        self.client = AIClient(self.settings)
        self.history_manager = HistoryManager()
        self.session = Session()
        self.history_manager.add_session(self.session)
        self._response_buffer = ""

    def run(self):
        """Loop principal da aplicação."""
        ui.banner()

        if not self.client.is_available():
            ui.warning(
                "ANTHROPIC_API_KEY não encontrada.\n"
                "  Defina a variável de ambiente para usar o AI Copilot:\n"
                "  [bold]export ANTHROPIC_API_KEY='sua-chave'[/bold]"
            )

        ui.info("Digite [bold]/help[/bold] para ver os comandos disponíveis.")
        ui.info("Para conversar livremente, basta digitar sua mensagem.\n")

        while True:
            try:
                user_input = ui.prompt_input().strip()
            except (KeyboardInterrupt, EOFError):
                self._quit()
                break

            if not user_input:
                continue

            if user_input.lower() in ("/quit", "/exit", "/q"):
                self._quit()
                break

            self._handle_input(user_input)

    def _handle_input(self, raw_input: str):
        """Roteador de input — comandos especiais ou chat livre."""
        if raw_input.startswith("/"):
            self._handle_command(raw_input)
        else:
            self._chat(raw_input)

    def _handle_command(self, raw: str):
        """Processa comandos que começam com /."""
        parts = raw[1:].split(" ", 1)
        cmd = parts[0].lower()
        arg = parts[1].strip() if len(parts) > 1 else ""

        if cmd == "help":
            ui.help_panel()

        elif cmd == "history":
            sessions = self.history_manager.get_recent(15)
            ui.session_list(sessions)

        elif cmd == "clear":
            self.session = Session()
            self.history_manager.add_session(self.session)
            ui.success("Sessão limpa. Nova conversa iniciada.")

        elif cmd == "export":
            path = export_to_markdown(self.session)
            ui.success(f"Conversa exportada: [bold]{path}[/bold]")

        elif cmd == "settings":
            ui.settings_panel(self.settings)

        elif cmd in SPECIAL_COMMANDS:
            if not arg:
                ui.warning(f"Uso: /{cmd} <sua descrição ou código>")
                return
            prompt = build_prompt(cmd, arg)
            self._chat(prompt, display_input=f"/{cmd} {arg[:80]}{'...' if len(arg) > 80 else ''}")

        else:
            ui.error(f"Comando desconhecido: /{cmd}  —  Digite [bold]/help[/bold] para ver a lista.")

    def _chat(self, message: str, display_input: str | None = None):
        """Envia mensagem e exibe resposta em streaming."""
        ui.user_message(display_input or message)
        ui.assistant_header()

        self.session.add_message("user", message)
        self._response_buffer = ""

        try:
            for chunk in self.client.send_message(self.session.context_messages, stream=True):
                self._response_buffer += chunk
                ui.console.print(chunk, end="", markup=False)

            ui.console.print()  # nova linha após streaming
            ui.console.print()

            if self._response_buffer:
                self.session.add_message("assistant", self._response_buffer)
                if self.settings.auto_save_history:
                    self.history_manager.save()

        except Exception as e:
            ui.error(f"Falha na comunicação: {e}")

    def _quit(self):
        """Encerra a aplicação salvando histórico."""
        if self.settings.auto_save_history:
            self.history_manager.save()
        ui.console.print(
            f"\n[dim]Até logo! Sessão salva com {self.session.message_count} mensagens.[/dim]\n"
        )
