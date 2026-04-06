import subprocess
import os
from pathlib import Path
from dataclasses import dataclass, field


# ── Low-level git helpers ────────────────────────────────────────────────────

def _git(cmd: list[str], cwd: str | None = None) -> tuple[str, str, int]:
    """Run a git command, return (stdout, stderr, returncode)."""
    result = subprocess.run(
        ["git"] + cmd,
        capture_output=True,
        text=True,
        cwd=cwd or os.getcwd(),
    )
    return result.stdout.strip(), result.stderr.strip(), result.returncode


# ── Repo data structure ──────────────────────────────────────────────────────

@dataclass
class RepoState:
    # Branch info
    current_branch: str = ""
    all_branches: list[str] = field(default_factory=list)
    tracking_remote: str = ""          # e.g. "origin/main"

    # Remote
    remote_name: str = ""              # e.g. "origin"
    remote_url: str = ""

    # Status
    staged_files: list[str] = field(default_factory=list)
    unstaged_files: list[str] = field(default_factory=list)
    untracked_files: list[str] = field(default_factory=list)

    # Sync state vs remote
    commits_ahead: int = 0             # local ahead of remote
    commits_behind: int = 0            # local behind remote

    # Recent history
    recent_commits: list[str] = field(default_factory=list)   # last 5 oneline

    # Health flags
    has_gitignore: bool = False
    has_readme: bool = False
    has_env_file: bool = False
    has_env_example: bool = False

    # Stack detection
    detected_stack: list[str] = field(default_factory=list)

    # Errors encountered during scan
    errors: list[str] = field(default_factory=list)


# ── Stack detection ──────────────────────────────────────────────────────────

STACK_MARKERS = {
    "package.json":       "Node.js",
    "requirements.txt":   "Python",
    "pyproject.toml":     "Python",
    "Pipfile":            "Python",
    "pom.xml":            "Java (Maven)",
    "build.gradle":       "Java (Gradle)",
    "Cargo.toml":         "Rust",
    "go.mod":             "Go",
    "*.csproj":           ".NET",
    "composer.json":      "PHP",
    "Gemfile":            "Ruby",
}

def _detect_stack() -> list[str]:
    detected = []
    root = Path(os.getcwd())
    for marker, label in STACK_MARKERS.items():
        if "*" in marker:
            ext = marker.replace("*", "")
            if any(root.glob(f"*{ext}")):
                detected.append(label)
        elif (root / marker).exists():
            detected.append(label)
    return detected


# ── Individual scan functions ────────────────────────────────────────────────

def _scan_branch(state: RepoState) -> None:
    out, _, rc = _git(["branch", "--show-current"])
    if rc == 0:
        state.current_branch = out or "HEAD (detached)"

    out, _, _ = _git(["branch", "-a", "--format=%(refname:short)"])
    state.all_branches = [b for b in out.splitlines() if b]

    # Tracking remote
    out, _, rc = _git([
        "rev-parse", "--abbrev-ref",
        f"{state.current_branch}@{{upstream}}"
    ])
    if rc == 0:
        state.tracking_remote = out


def _scan_remote(state: RepoState) -> None:
    out, _, rc = _git(["remote"])
    if rc == 0 and out:
        state.remote_name = out.splitlines()[0]
        url_out, _, _ = _git(["remote", "get-url", state.remote_name])
        state.remote_url = url_out


def _scan_status(state: RepoState) -> None:
    out, _, _ = _git(["status", "--short"])
    for line in out.splitlines():
        if len(line) < 3:
            continue
        index_status = line[0]
        work_status  = line[1]
        filepath     = line[3:]
        if index_status != " " and index_status != "?":
            state.staged_files.append(filepath)
        if work_status not in (" ", "?"):
            state.unstaged_files.append(filepath)
        if index_status == "?" and work_status == "?":
            state.untracked_files.append(filepath)


def _scan_sync(state: RepoState) -> None:
    if not state.tracking_remote:
        return
    # Fetch quietly so numbers are accurate
    _git(["fetch", "--quiet"])

    ahead_out, _, _ = _git([
        "rev-list", "--count",
        f"{state.tracking_remote}..HEAD"
    ])
    behind_out, _, _ = _git([
        "rev-list", "--count",
        f"HEAD..{state.tracking_remote}"
    ])
    try:
        state.commits_ahead  = int(ahead_out)
        state.commits_behind = int(behind_out)
    except ValueError:
        pass


def _scan_history(state: RepoState) -> None:
    out, _, rc = _git(["log", "--oneline", "-5"])
    if rc == 0:
        state.recent_commits = out.splitlines()


def _scan_health(state: RepoState) -> None:
    root = Path(os.getcwd())
    state.has_gitignore   = (root / ".gitignore").exists()
    state.has_readme      = any(root.glob("README*"))
    state.has_env_file    = (root / ".env").exists()
    state.has_env_example = (root / ".env.example").exists()


# ── Setup .gitai folder ──────────────────────────────────────────────────────

def _setup_gitai_folder() -> None:
    """Create .gitai/ in repo and ensure it's in .gitignore."""
    gitai_dir = Path(os.getcwd()) / ".gitai"
    gitai_dir.mkdir(exist_ok=True)

    gitignore_path = Path(os.getcwd()) / ".gitignore"
    entry = "\n# gitai local session (auto-generated)\n.gitai/\n"

    if gitignore_path.exists():
        content = gitignore_path.read_text()
        if ".gitai/" not in content:
            with open(gitignore_path, "a") as f:
                f.write(entry)
    else:
        gitignore_path.write_text(entry.strip() + "\n")


# ── Public API ───────────────────────────────────────────────────────────────

def scan() -> RepoState:
    """
    Scan the current git repo and return a RepoState.
    Call this from main.py after confirming we're inside a git repo.
    """
    state = RepoState()

    try:
        _scan_branch(state)
    except Exception as e:
        state.errors.append(f"branch scan: {e}")

    try:
        _scan_remote(state)
    except Exception as e:
        state.errors.append(f"remote scan: {e}")

    try:
        _scan_status(state)
    except Exception as e:
        state.errors.append(f"status scan: {e}")

    try:
        _scan_sync(state)
    except Exception as e:
        state.errors.append(f"sync scan: {e}")

    try:
        _scan_history(state)
    except Exception as e:
        state.errors.append(f"history scan: {e}")

    try:
        _scan_health(state)
    except Exception as e:
        state.errors.append(f"health scan: {e}")

    try:
        state.detected_stack = _detect_stack()
    except Exception as e:
        state.errors.append(f"stack detect: {e}")

    try:
        _setup_gitai_folder()
    except Exception as e:
        state.errors.append(f"gitai folder: {e}")

    return state
