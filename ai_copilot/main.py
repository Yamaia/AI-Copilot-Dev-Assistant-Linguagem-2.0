#!/usr/bin/env python3
"""
AI Copilot — Assistente inteligente para desenvolvimento de software.
Ponto de entrada principal da aplicação.
"""

import sys
from core.cli import CopilotCLI


def main():
    cli = CopilotCLI()
    cli.run()


if __name__ == "__main__":
    sys.exit(main())
