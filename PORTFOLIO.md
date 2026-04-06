# gitai — Portfolio Reference

## Project Name
**gitai** — AI-Powered Git Assistant

## Tagline
> Free AI Git assistant that understands plain language — no syntax needed. Built for designers, analysts, and developers who just want Git to work.

## Short Description (1–2 sentences for portfolio cards)
A terminal CLI tool that lets you control Git with natural language (English or Vietnamese). Powered by a free LLM via Groq API, it translates your intent into Git commands, shows you the plan, and waits for your approval before doing anything.

## Long Description
Most people who work with code aren't Git experts — designers push to the wrong branch, analysts accidentally delete files, and junior devs fear `git rebase`. **gitai** fixes this by putting a conversational AI layer on top of Git.

You just type `gitai` inside any project, describe what you want in plain language, and it handles the rest. It scans your repository first (branches, staged files, sync status, tech stack), then uses that context to generate precise Git commands tailored to your situation. You see the plan before anything runs.

The project targets non-developer users — it's bilingual (English + Vietnamese), uses a completely free API, and has a guided first-run onboarding so anyone can get started in under 5 minutes.

## GitHub
https://github.com/Huyhoclaptrinh/gitai

---

## Tags

### Category
- Developer Tooling
- CLI / Terminal Tool
- AI Application
- Open Source

### Techniques
- Natural Language Processing (NLP)
- Prompt Engineering
- LLM Integration
- Context-Aware Command Generation
- Error Recovery with AI (auto-fix suggestions)
- Internationalization (i18n)
- Interactive REPL Design
- Git Repository State Analysis

### Tools & Technologies
| Layer | Stack |
|---|---|
| Language | Python 3.9+ |
| LLM Provider | Groq API (free tier) |
| AI Model | LLaMA 3.3-70B Versatile |
| CLI Framework | Typer (built on Click) |
| Terminal UI | Rich |
| Config Storage | JSON (`~/.gitai/config.json`) |
| VCS Integration | Git (via subprocess) |
| Packaging | pyproject.toml / pipx |
| i18n | Custom dictionary (EN + VI) |

---

## What Makes It Unique

1. **Completely free** — uses Groq's free LLM API, not OpenAI
2. **Bilingual** — works in both English and Vietnamese natively
3. **Safe by design** — always shows commands before executing; warns on destructive operations
4. **Conversational loop** — you can push back ("no, change the message to X") and it adapts
5. **Auto error recovery** — when a command fails, AI analyzes the error and proposes a fix
6. **Context-aware** — scans your repo state first, so generated commands are always relevant

---

## Key Features (for bullet points)
- Natural language → Git commands translation
- Repository state scanner (branches, sync status, health checks)
- Confirmation step before every execution
- Conversational feedback loop — argue with the AI until it gets it right
- Auto error analysis and fix suggestions
- Guided first-run onboarding
- English + Vietnamese language support
- Works on Windows and macOS

---

## Challenges & What I Learned
- **Prompt engineering at depth**: Getting an LLM to reliably output structured command lists (not prose) required precise system prompts and output format enforcement
- **Safe subprocess execution**: Preventing interactive editors (`vim`, `less`) from hanging the terminal meant injecting `GIT_EDITOR=true`, `GIT_PAGER=cat` into every subprocess environment
- **Stateful conversation**: Maintaining `chat_history` across turns so the AI understands follow-up corrections without re-explaining the full repo context
- **Cross-platform packaging**: Getting `pipx install -e .` to work cleanly on macOS and `pip install -e .` on Windows required careful `pyproject.toml` configuration

---

## Steps Taken to Build This

1. **Project scaffold** — Set up Python package with `pyproject.toml`, entry point, and module structure
2. **Onboarding flow** (`onboarding.py`) — First-run wizard: language selection, API key collection, config write to `~/.gitai/config.json`
3. **Config module** (`config.py`) — Persistent JSON config with get/set helpers
4. **i18n system** (`i18n.py`) — Translation dictionary for all UI strings in EN and VI
5. **Repository scanner** (`scanner.py`) — Git state extraction: current branch, staged/unstaged files, sync status vs remote, recent commits, tech stack detection, repo health metrics
6. **Display module** (`display.py`) — Rich terminal UI: colored panels showing repo health, branch info, file changes
7. **AI module** (`ai.py`) — Groq API wrapper with system prompts that enforce output format (command list + plan), safety rules for destructive commands, and chat history management
8. **Main loop** (`main.py`) — Interactive REPL orchestrating scan → display → user input → AI generation → confirmation → execution → error recovery → re-scan
9. **Python 3.9 compatibility** — Refactored type hints to use `Optional[X]` / `List[X]` instead of `X | None` / `list[X]`
10. **README** — Bilingual documentation targeting non-developer users (designers, data analysts)
11. **Published to GitHub** at `https://github.com/Huyhoclaptrinh/gitai`
