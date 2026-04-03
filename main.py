import shutil
import typer
from rich.console import Console

from gitai import config
from gitai.onboarding import run_onboarding
from gitai.i18n import t

app = typer.Typer(add_completion=False)
console = Console()


def check_git_installed() -> bool:
    return shutil.which("git") is not None


def check_is_git_repo() -> bool:
    import os
    return os.path.exists(".git")


@app.command()
def main():
    # 0. Git installed?
    if not check_git_installed():
        lang = config.get("lang", "en")
        console.print(f"[red]{t('git_not_installed', lang)}[/red]")
        raise typer.Exit(1)

    # 1. First run — onboarding
    if not config.config_exists():
        should_continue = run_onboarding()
        if not should_continue:
            raise typer.Exit(0)

    # 2. Load config
    cfg = config.load_config()
    lang = cfg.get("lang", "en")

    # 3. Must be inside a git repo
    if not check_is_git_repo():
        console.print(f"[yellow]{t('not_git_repo', lang)}[/yellow]")
        raise typer.Exit(1)

    # 4. TODO: Scan phase → Interactive phase
    console.print("[dim]Scanning repo...[/dim]")
    # scanner.run() ← next module


if __name__ == "__main__":
    app()
