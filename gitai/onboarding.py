import time
from typing import Optional
from groq import Groq
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich import print as rprint

from gitai import config
from gitai.i18n import t

console = Console()


def _divider():
    console.print("─" * 50, style="dim")


def choose_language() -> str:
    console.print()
    console.print(f"[bold]{t('step_lang', 'en')} / {t('step_lang', 'vi')}[/bold]")
    _divider()
    console.print(f"  [cyan][1][/cyan] Tiếng Việt")
    console.print(f"  [cyan][2][/cyan] English")
    console.print()

    while True:
        choice = Prompt.ask("→", choices=["1", "2"], default="1")
        if choice == "1":
            return "vi"
        return "en"


def validate_groq_key(api_key: str) -> bool:
    try:
        client = Groq(api_key=api_key)
        client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": "hi"}],
            max_tokens=5,
        )
        return True
    except Exception:
        return False


def setup_api_key(lang: str) -> Optional[str]:
    console.print()
    console.print(f"[bold]{t('step_key', lang)}[/bold]")
    _divider()
    console.print(t("groq_explain", lang))
    console.print(f"[underline blue]{t('groq_link', lang)}[/underline blue]")
    console.print()
    console.print(t("groq_steps", lang))
    _divider()

    while True:
        api_key = Prompt.ask(t("key_prompt", lang), password=True)

        if not api_key.strip():
            continue

        console.print(t("key_validating", lang))

        if validate_groq_key(api_key.strip()):
            console.print(f"[green]{t('key_valid', lang)}[/green]")
            return api_key.strip()
        else:
            retry = Prompt.ask(
                f"[red]{t('key_invalid', lang)}[/red]",
                choices=["y", "n"],
                default="y"
            )
            if retry == "n":
                return None


def run_onboarding() -> bool:
    """
    Returns True if onboarding completed successfully.
    """
    console.print()
    console.print(
        Panel.fit(
            f"[bold white]{t('welcome_title', 'vi')}[/bold white]\n"
            f"[dim]{t('welcome_subtitle', 'vi')}[/dim]",
            border_style="cyan",
            padding=(1, 3),
        )
    )
    console.print()
    console.print(f"[yellow]{t('first_run_notice', 'vi')}[/yellow]")

    # Step 1 — Language
    lang = choose_language()

    # Step 2 — API Key
    api_key = setup_api_key(lang)

    if not api_key:
        console.print(f"\n[dim]{t('setup_cancelled', lang)}[/dim]")
        return False

    # Save config
    config.save_config({
        "lang": lang,
        "groq_api_key": api_key,
    })

    # Done message
    console.print(f"[bold green]{t('setup_done', lang)}[/bold green]")
    _divider()

    try_now = Prompt.ask(t("try_now", lang), choices=["y", "n"], default="y")
    return try_now == "y"
