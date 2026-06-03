"""
Cliente Anthropic — wrapper para chamadas à API.
"""

from __future__ import annotations

import os
from typing import Generator, Optional
import anthropic

from config.settings import Settings


SYSTEM_PROMPT_BASE = """Você é o **AI Copilot**, um assistente especializado em desenvolvimento de software.
Seu papel é atuar como um copiloto técnico: sugerir soluções, gerar código limpo e bem estruturado,
validar ideias, detectar possíveis erros, refatorar código e acelerar o ciclo de entrega.

Diretrizes:
- Responda sempre em {language}
- Prefira código moderno, idiomático e bem comentado
- Ao gerar código, inclua type hints, docstrings e exemplos de uso quando relevante
- Aponte potenciais problemas ou melhorias quando identificados
- Seja objetivo, mas completo — evite respostas genéricas
- Formate código com blocos markdown adequados
- Ao sugerir arquitetura ou features, use estrutura clara (bullet points, exemplos concretos)
"""


class AIClient:
    """Gerencia comunicação com a API Anthropic."""

    def __init__(self, settings: Settings):
        self.settings = settings
        api_key = os.environ.get("ANTHROPIC_API_KEY", "")
        self.client = anthropic.Anthropic(api_key=api_key) if api_key else None
        self._build_system_prompt()

    def _build_system_prompt(self):
        lang_map = {"pt": "Português", "en": "English", "es": "Español"}
        lang = lang_map.get(self.settings.language, "Português")
        base = SYSTEM_PROMPT_BASE.format(language=lang)
        if self.settings.custom_system_prompt:
            self.system_prompt = base + "\n\n" + self.settings.custom_system_prompt
        else:
            self.system_prompt = base

    def is_available(self) -> bool:
        return self.client is not None

    def send_message(
        self,
        messages: list[dict],
        stream: bool = True,
    ) -> Generator[str, None, None] | str:
        """Envia mensagens e retorna resposta (stream ou completa)."""
        if not self.is_available():
            yield "⚠️  API key não configurada. Defina ANTHROPIC_API_KEY."
            return

        try:
            if stream:
                yield from self._stream_response(messages)
            else:
                yield self._complete_response(messages)
        except anthropic.AuthenticationError:
            yield "❌ Erro de autenticação. Verifique sua ANTHROPIC_API_KEY."
        except anthropic.RateLimitError:
            yield "⏳ Limite de requisições atingido. Aguarde e tente novamente."
        except Exception as e:
            yield f"❌ Erro inesperado: {e}"

    def _stream_response(self, messages: list[dict]) -> Generator[str, None, None]:
        with self.client.messages.stream(
            model=self.settings.model,
            max_tokens=self.settings.max_tokens,
            system=self.system_prompt,
            messages=messages,
        ) as stream:
            for text in stream.text_stream:
                yield text

    def _complete_response(self, messages: list[dict]) -> str:
        response = self.client.messages.create(
            model=self.settings.model,
            max_tokens=self.settings.max_tokens,
            system=self.system_prompt,
            messages=messages,
        )
        return response.content[0].text
