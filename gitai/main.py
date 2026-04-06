import shutil
import os
import typer
import subprocess
import readline  # Ensures backspace and arrow keys work correctly in Prompt
from rich.console import Console
from rich.prompt import Prompt, Confirm

from gitai import config, ai
from gitai.onboarding import run_onboarding
from gitai.i18n import t
from gitai.scanner import scan
from gitai.display import display_scan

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

    # 4. Scan phase
    console.print(f"[dim]{t('ai_thinking', lang)}[/dim]")
    state = scan()
    display_scan(state, lang=lang)

    # 5. Interactive phase
    chat_history = []
    
    while True:
        user_input = Prompt.ask(f"\n{t('user_prompt', lang)}")
        
        if not user_input or user_input.lower() in ["exit", "quit", "q", "thoát", "hết"]:
            break
            
        while True:
            console.print(f"[dim]{t('ai_thinking', lang)}[/dim]")
            commands, plan, chat_history = ai.generate_commands(user_input, state, chat_history)
            
            if not commands:
                console.print(f"[yellow]{t('no_command', lang)}[/yellow]")
                if plan:
                    console.print(f"  [dim]{plan}[/dim]")
                break  # Break inner loop, go back to main prompt
                
            console.print(f"\n[bold green]{t('ai_suggest', lang)}[/bold green]")
            
            # Display the AI's reasoning/plan
            if plan:
                if "⚠️ WARNING" in plan or "⚠️" in plan:
                    console.print(f"  [bold yellow]{plan}[/bold yellow]\n")
                else:
                    console.print(f"  [dim]{plan}[/dim]\n")
                    
            for cmd in commands:
                console.print(f"  [cyan]$ {cmd}[/cyan]")
                
            # Allow user to type feedback directly instead of just y/n
            response = Prompt.ask(f"\n{t('confirm_exec', lang)}")
            resp_lower = response.lower().strip()
            
            if resp_lower in ['y', 'yes', '']:
                console.print(f"[dim]{t('executing', lang)}[/dim]")
                # Prevent interactive editors from hanging the terminal
                env = os.environ.copy()
                env["GIT_PAGER"] = "cat"
                env["PAGER"] = "cat"
                env["GIT_EDITOR"] = "true"
                env["GIT_SEQUENCE_EDITOR"] = "true"
                for cmd in commands:
                    try:
                        result = subprocess.run(
                            cmd, shell=True, check=True,
                            capture_output=True, text=True, env=env,
                        )
                        if result.stdout.strip():
                            console.print(f"[dim]{result.stdout.strip()}[/dim]")
                        if result.stderr.strip():
                            console.print(f"[yellow]{result.stderr.strip()}[/yellow]")
                    except subprocess.CalledProcessError as e:
                        console.print(f"\n[red]{t('error_occurred', lang)}[/red]")
                        
                        error_output = ""
                        if e.stdout:
                            error_output += e.stdout.strip() + "\n"
                            console.print(f"[dim]{e.stdout.strip()}[/dim]")
                        if e.stderr:
                            error_output += e.stderr.strip() + "\n"
                            console.print(f"[red]{e.stderr.strip()}[/red]")
                        
                        console.print(f"\n[dim]{t('analyzing_error', lang)}[/dim]")
                        current_state = scan()
                        fix_prompt = (
                            f"The command `{cmd}` failed with this output:\n\n{error_output}\n\n"
                            "Please analyze this error and provide the commands to fix the issue."
                        )
                        fix_commands, fix_plan, fix_history = ai.generate_commands(fix_prompt, current_state)
                        
                        if fix_commands:
                            console.print(f"\n[bold green]{t('fix_suggest', lang)}[/bold green]")
                            if fix_plan:
                                console.print(f"  [dim]{fix_plan}[/dim]\n")
                            for f_cmd in fix_commands:
                                console.print(f"  [cyan]$ {f_cmd}[/cyan]")
                                
                            if Confirm.ask(f"\n{t('confirm_fix', lang)}"):
                                console.print(f"[dim]{t('executing', lang)}[/dim]")
                                for f_cmd in fix_commands:
                                    try:
                                        res = subprocess.run(
                                            f_cmd, shell=True, check=True,
                                            capture_output=True, text=True, env=env,
                                        )
                                        if res.stdout.strip():
                                            console.print(f"[dim]{res.stdout.strip()}[/dim]")
                                        if res.stderr.strip():
                                            console.print(f"[yellow]{res.stderr.strip()}[/yellow]")
                                    except subprocess.CalledProcessError as sub_e:
                                        if sub_e.stderr:
                                            console.print(f"[red]{sub_e.stderr.strip()}[/red]")
                                        break
                            else:
                                console.print(f"[dim]{t('fix_aborted', lang)}[/dim]")
                        break
                
                # Re-scan after execution
                console.print(f"\n[dim]Scanning repo...[/dim]")
                state = scan()
                display_scan(state, lang=lang)
                
                # Clear chat history after successful run to start fresh
                chat_history = []
                break # break inner loop, back to main prompt
                
            elif resp_lower in ['n', 'no']:
                console.print("[dim]Aborted.[/dim]")
                chat_history = []
                break # break inner loop, back to main prompt
                
            else:
                # The user typed conversation feedback instead of y/n!
                user_input = response
                # Loop continues back to ai.generate_commands with the updated chat_history


if __name__ == "__main__":
    app()
