from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import print as rprint

from gitai.scanner import RepoState
from gitai.i18n import t

console = Console()


def _status_icon(count: int, warn_threshold: int = 1) -> str:
    if count == 0:
        return "✅"
    if count >= warn_threshold:
        return "⚠️ "
    return "📝"


def display_scan(state: RepoState, lang: str = "en") -> None:
    console.print()

    # ── Header ──────────────────────────────────────────────────────────────
    branch_label = f"[bold cyan]{state.current_branch}[/bold cyan]"
    remote_label = (
        f"[dim]→ {state.tracking_remote}[/dim]"
        if state.tracking_remote
        else "[dim](no remote tracking)[/dim]"
    )
    stack_label = (
        ", ".join(state.detected_stack)
        if state.detected_stack
        else "unknown"
    )

    console.print(
        Panel.fit(
            f"📁  Branch: {branch_label}  {remote_label}\n"
            f"🛠   Stack:  [dim]{stack_label}[/dim]",
            border_style="cyan",
            padding=(0, 2),
        )
    )

    # ── Sync status ──────────────────────────────────────────────────────────
    console.print()
    if not state.tracking_remote:
        console.print("[yellow]⚠️  Branch chưa có remote tracking — chưa thể push.[/yellow]" if lang == "vi"
                      else "[yellow]⚠️  No remote tracking branch — can't push yet.[/yellow]")
    else:
        if state.commits_behind > 0:
            console.print(
                f"[red]⬇  Branch đang chậm hơn remote {state.commits_behind} commit — nên pull trước.[/red]"
                if lang == "vi" else
                f"[red]⬇  Your branch is {state.commits_behind} commit(s) behind remote — consider pulling first.[/red]"
            )
        if state.commits_ahead > 0:
            console.print(
                f"[green]⬆  Có {state.commits_ahead} commit chưa push lên remote.[/green]"
                if lang == "vi" else
                f"[green]⬆  You have {state.commits_ahead} commit(s) ready to push.[/green]"
            )
        if state.commits_ahead == 0 and state.commits_behind == 0:
            console.print(
                "[green]✅ Branch đang đồng bộ với remote.[/green]"
                if lang == "vi" else
                "[green]✅ Branch is in sync with remote.[/green]"
            )

    # ── Working tree ─────────────────────────────────────────────────────────
    console.print()
    table = Table(show_header=False, box=None, padding=(0, 1))
    table.add_column(width=4)
    table.add_column()

    staged_count   = len(state.staged_files)
    unstaged_count = len(state.unstaged_files)
    untracked_count = len(state.untracked_files)

    if lang == "vi":
        table.add_row(_status_icon(staged_count),   f"[bold]{staged_count} file đã stage[/bold] (sẵn sàng commit)")
        table.add_row(_status_icon(unstaged_count),  f"[bold]{unstaged_count} file đã sửa[/bold] (chưa stage)")
        table.add_row(_status_icon(untracked_count), f"[bold]{untracked_count} file mới[/bold] (chưa track)")
    else:
        table.add_row(_status_icon(staged_count),   f"[bold]{staged_count} staged[/bold] (ready to commit)")
        table.add_row(_status_icon(unstaged_count),  f"[bold]{unstaged_count} modified[/bold] (not staged)")
        table.add_row(_status_icon(untracked_count), f"[bold]{untracked_count} untracked[/bold] (new files)")

    console.print(table)

    # ── Recent commits ───────────────────────────────────────────────────────
    if state.recent_commits:
        console.print()
        label = "Commit gần đây:" if lang == "vi" else "Recent commits:"
        console.print(f"[dim]{label}[/dim]")
        for commit in state.recent_commits:
            console.print(f"  [dim]· {commit}[/dim]")

    # ── Health warnings ──────────────────────────────────────────────────────
    warnings = []
    if not state.has_gitignore:
        warnings.append("Chưa có .gitignore — có thể commit nhầm file rác." if lang == "vi"
                        else "No .gitignore — you might accidentally commit unwanted files.")
    if not state.has_readme:
        warnings.append("Chưa có README — người khác sẽ không biết project này làm gì." if lang == "vi"
                        else "No README — others won't know what this project does.")
    if state.has_env_file and not state.has_env_example:
        warnings.append("Có .env nhưng chưa có .env.example — người khác clone về sẽ thiếu config." if lang == "vi"
                        else "Found .env but no .env.example — teammates won't know what env vars are needed.")

    if warnings:
        console.print()
        label = "⚠️  Repo đang thiếu:" if lang == "vi" else "⚠️  Repo health issues:"
        console.print(f"[yellow]{label}[/yellow]")
        for w in warnings:
            console.print(f"  [yellow]· {w}[/yellow]")

    # ── Scan errors (debug) ──────────────────────────────────────────────────
    if state.errors:
        console.print()
        for err in state.errors:
            console.print(f"[dim red]  ! {err}[/dim red]")

    console.print()
