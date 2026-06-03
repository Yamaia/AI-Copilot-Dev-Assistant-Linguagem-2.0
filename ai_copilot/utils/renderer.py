"""
Renderizador de interface de terminal usando Rich.
"""

from __future__ import annotations

from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.text import Text
from rich.table import Table
from rich.style import Style
from rich.syntax import Syntax
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.rule import Rule
from rich import box
from datetime import datetime

from core.session import Session


console = Console()

# Paleta de cores
COLORS = {
    "primary": "#00D4FF",
    "secondary": "#7C3AED",
    "accent": "#10B981",
    "warning": "#F59E0B",
    "error": "#EF4444",
    "muted": "#6B7280",
    "user": "#60A5FA",
    "assistant": "#34D399",
}


def banner():
    """Exibe o banner de boas-vindas."""
    art = Text()
    art.append("\n  ╔═══════════════════════════════════════╗\n", style=f"bold {COLORS['primary']}")
    art.append("  ║  ", style=f"bold {COLORS['primary']}")
    art.append("🤖  AI COPILOT", style="bold white")
    art.append("  ─  Dev Assistant     ║\n", style=f"bold {COLORS['primary']}")
    art.append("  ╚═══════════════════════════════════════╝\n", style=f"bold {COLORS['primary']}")
    console.print(art)
    console.print(
        f"  [dim]Modelo:[/dim] [bold {COLORS['accent']}]Claude Sonnet 4[/bold {COLORS['accent']}]"
        f"  [dim]│[/dim]  [dim]v1.0.0[/dim]"
        f"  [dim]│[/dim]  [dim]{datetime.now().strftime('%d/%m/%Y')}[/dim]\n"
    )


def help_panel():
    """Exibe painel de comandos disponíveis."""
    table = Table(
        box=box.ROUNDED,
        border_style=COLORS["muted"],
        show_header=True,
        header_style=f"bold {COLORS['primary']}",
        padding=(0, 1),
    )
    table.add_column("Comando", style="bold white", min_width=18)
    table.add_column("Descrição", style="dim white")

    commands = [
        ("/help", "Exibe esta ajuda"),
        ("/feature <desc>", "Gera uma nova feature completa"),
        ("/review <código>", "Revisão e sugestões de melhoria"),
        ("/test <código>", "Gera testes unitários"),
        ("/refactor <código>", "Refatora o código fornecido"),
        ("/explain <código>", "Explica o que o código faz"),
        ("/debug <erro>", "Analisa e sugere correção para erros"),
        ("/arch <descrição>", "Sugere arquitetura de sistema"),
        ("/history", "Lista sessões anteriores"),
        ("/clear", "Limpa o histórico da sessão atual"),
        ("/export", "Exporta conversa atual como Markdown"),
        ("/settings", "Exibe configurações atuais"),
        ("/quit", "Encerra o AI Copilot"),
    ]
    for cmd, desc in commands:
        table.add_row(cmd, desc)

    console.print(Panel(table, title="[bold]Comandos disponíveis[/bold]", border_style=COLORS["secondary"]))


def user_message(text: str):
    """Renderiza mensagem do usuário."""
    console.print(f"\n[bold {COLORS['user']}]  Você[/bold {COLORS['user']}]")
    console.print(f"  [white]{text}[/white]\n")


def assistant_header():
    """Renderiza cabeçalho do assistente antes do streaming."""
    console.print(f"[bold {COLORS['assistant']}]  Copilot[/bold {COLORS['assistant']}]")


def render_markdown(text: str):
    """Renderiza texto como Markdown rich."""
    md = Markdown(text, code_theme="monokai")
    console.print(md)
    console.print()


def render_syntax(code: str, language: str = "python"):
    """Renderiza bloco de código com syntax highlighting."""
    syntax = Syntax(code, language, theme="monokai", line_numbers=True, word_wrap=True)
    console.print(Panel(syntax, border_style=COLORS["muted"]))


def error(msg: str):
    console.print(f"\n[bold {COLORS['error']}]✗ Erro:[/bold {COLORS['error']}] {msg}\n")


def success(msg: str):
    console.print(f"\n[bold {COLORS['accent']}]✓[/bold {COLORS['accent']}] {msg}\n")


def info(msg: str):
    console.print(f"\n[{COLORS['primary']}]ℹ[/{COLORS['primary']}]  {msg}\n")


def warning(msg: str):
    console.print(f"\n[bold {COLORS['warning']}]⚠[/bold {COLORS['warning']}]  {msg}\n")


def separator():
    console.print(Rule(style=f"dim {COLORS['muted']}"))


def session_list(sessions: list[Session]):
    """Exibe tabela de sessões anteriores."""
    if not sessions:
        info("Nenhuma sessão encontrada.")
        return

    table = Table(
        box=box.SIMPLE_HEAD,
        border_style=COLORS["muted"],
        header_style=f"bold {COLORS['primary']}",
        padding=(0, 1),
    )
    table.add_column("#", style="dim", width=4)
    table.add_column("ID", style=f"{COLORS['muted']}", width=18)
    table.add_column("Título", style="white")
    table.add_column("Msgs", justify="right", style=COLORS["accent"], width=6)
    table.add_column("Data", style="dim", width=16)

    for i, s in enumerate(sessions, 1):
        dt = s.created_at[:16].replace("T", " ") if s.created_at else "—"
        table.add_row(str(i), s.session_id, s.title, str(s.message_count), dt)

    console.print(Panel(table, title="[bold]Histórico de sessões[/bold]", border_style=COLORS["secondary"]))


def settings_panel(settings):
    """Exibe painel de configurações."""
    table = Table(box=box.SIMPLE, show_header=False, padding=(0, 2))
    table.add_column("Chave", style=f"bold {COLORS['primary']}")
    table.add_column("Valor", style="white")

    for k, v in settings.__dict__.items():
        table.add_row(k, str(v))

    console.print(Panel(table, title="[bold]Configurações[/bold]", border_style=COLORS["secondary"]))


def prompt_input() -> str:
    """Lê input do usuário com prompt estilizado."""
    try:
        return console.input(f"[bold {COLORS['user']}]❯[/bold {COLORS['user']}] ")
    except (KeyboardInterrupt, EOFError):
        return "/quit"
