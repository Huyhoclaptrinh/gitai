# I Built a Free AI Git Assistant That Speaks Plain English (and Vietnamese)

*A behind-the-scenes look at how gitai works and why I built it*

---

## The Problem

I kept seeing the same thing: smart people — designers, data analysts, product managers — working with code, freezing the moment they had to touch Git.

Not because Git is genuinely hard. But because its interface is hostile. You have to know the exact flag, the exact syntax, the exact order. One wrong move and you're Googling "how to undo a git rebase" at 11pm.

What if you could just... talk to it?

```
You:    "Save my work with message 'updated the homepage hero'"
gitai:  $ git add -A
        $ git commit -m "updated the homepage hero"
        Run these? [y/n]
You:    y
gitai:  Done. ✓
```

That's the whole idea. Let me walk you through how I built it.

---

## Architecture at a Glance

```
┌─────────────────────────────────────────────────────┐
│                      gitai                          │
│                                                     │
│  ┌──────────┐   ┌──────────┐   ┌─────────────────┐ │
│  │ scanner  │──▶│   ai.py  │──▶│    main loop    │ │
│  │          │   │  (Groq)  │   │  (REPL + exec)  │ │
│  └──────────┘   └──────────┘   └─────────────────┘ │
│       │                               │             │
│  ┌──────────┐                  ┌──────────────────┐ │
│  │ display  │                  │   error recovery │ │
│  │  (Rich)  │                  │   (auto re-ask)  │ │
│  └──────────┘                  └──────────────────┘ │
└─────────────────────────────────────────────────────┘
```

The flow every time you run `gitai`:

1. **Scan** — read the current repo state
2. **Display** — show you what's going on (branch, changed files, sync status)
3. **Ask** — "What would you like to do?"
4. **Generate** — send context + your request to the LLM, get commands back
5. **Confirm** — show you the plan, wait for your `y`
6. **Execute** — run the commands
7. **Recover** — if something fails, ask the AI to fix it
8. **Loop** — scan again, ask again

---

## Step 1: Scanning the Repo

Before the AI can help, it needs to know where it is. The `scanner.py` module extracts everything relevant from the current Git repository:

```
Branch:      main  (2 commits ahead of origin/main)
Staged:      src/index.html
Modified:    src/styles.css, src/app.js
Untracked:   assets/new-logo.png
Last commit: "init project" (3 days ago)
Tech stack:  Node.js (package.json detected)
Health:      ⚠ Missing .gitignore
```

This context goes straight into the AI's system prompt. The model isn't guessing — it knows exactly what state your repo is in.

---

## Step 2: Talking to the AI

The core of gitai is a tight prompt-engineering loop. Here's the challenge: I need the LLM to output *structured commands*, not prose.

The system prompt enforces a specific output format:

```
PLAN: <one line explaining what you're about to do>
COMMANDS:
git add -A
git commit -m "updated homepage hero"
```

No markdown. No code blocks. No explanation after the commands. Just the plan line and the raw commands.

Getting this reliably required several rounds of iteration — models love to add "Note: this will..." at the end, or wrap things in backticks. The final prompt uses explicit negative instructions and a few-shot example to keep it clean.

I chose **Groq** (not OpenAI) for a specific reason: it's free. The `llama-3.3-70b-versatile` model runs at blazing speed on Groq's inference hardware. For a CLI tool where you're waiting for a response, latency matters — and Groq is consistently under 2 seconds even for complex Git scenarios.

---

## Step 3: The Conversational Loop

Here's where it gets interesting. Instead of a simple yes/no confirm:

```
Run these commands? [y/n/feedback]
```

...the user can type anything. If they type `y`, commands run. If they type feedback like *"no, use a different branch"*, that feedback becomes the next user message and the AI regenerates.

```python
response = Prompt.ask(f"\n{t('confirm_exec', lang)}")
resp_lower = response.lower().strip()

if resp_lower in ['y', 'yes', '']:
    # execute
elif resp_lower in ['n', 'no']:
    # abort
else:
    # treat as new instruction, loop back to AI
    user_input = response
```

This single `else` branch turns the tool from a one-shot command generator into a genuine back-and-forth conversation. You can argue with it, refine it, ask it to explain — all before anything runs.

---

## Step 4: Error Recovery

Commands fail. Merges conflict. Remotes diverge. When that happens:

```
[red] Error occurred while running command [/red]
[dim] Analyzing error... [/dim]

gitai suggests:
  $ git pull --rebase origin main
  $ git push origin main
Apply fix? [y/n]
```

The error output + current repo state gets sent back to the AI with a "fix this" prompt. In practice, it handles the 80% case well: authentication errors, merge conflicts, wrong branch, detached HEAD. For the edge cases, it tells you what it doesn't understand.

---

## Step 5: Safety

A few things that make gitai safe to use even by beginners:

**1. Always shows commands before running**
Nothing executes without a confirmation step. Ever.

**2. Destructive command warnings**
If the AI generates `git reset --hard`, `git clean -f`, `git push --force`, or `git branch -D`, the plan line gets highlighted in yellow with a warning:

```
⚠️ WARNING: This will permanently delete uncommitted changes.
```

**3. No interactive editors**
Git sometimes opens `vim` mid-command for commit messages or rebase plans. That would hang the terminal silently. To prevent this:

```python
env["GIT_EDITOR"] = "true"
env["GIT_SEQUENCE_EDITOR"] = "true"
env["GIT_PAGER"] = "cat"
env["PAGER"] = "cat"
```

`true` is a Unix no-op that accepts any input and exits 0. Injecting it as `GIT_EDITOR` means editors never open.

---

## Step 6: Bilingual from the Start

gitai is designed for Vietnamese users as much as English users. Every string in the UI lives in `i18n.py`:

```python
TRANSLATIONS = {
    "en": {
        "user_prompt": "🤖 What would you like to do?",
        "ai_suggest": "Here's what I suggest:",
        "confirm_exec": "Run these commands? (y/n or give feedback)",
        ...
    },
    "vi": {
        "user_prompt": "🤖 Bạn muốn làm gì?",
        "ai_suggest": "Đây là gợi ý của tôi:",
        "confirm_exec": "Chạy các lệnh này không? (y/n hoặc phản hồi)",
        ...
    }
}
```

On first run, gitai asks which language you prefer and saves it to `~/.gitai/config.json`. The AI itself understands Vietnamese input natively — LLaMA 3.3-70B handles both languages without separate prompts.

---

## First Run Onboarding

For a non-developer audience, setup friction is the biggest killer. gitai solves this with an onboarding wizard that runs automatically the first time:

```
Welcome to gitai!
Which language do you prefer?
  [1] English
  [2] Tiếng Việt

To use gitai, you need a free Groq API key.
Get one here: https://console.groq.com/keys
Paste your key: _
```

That's it. No YAML files, no environment variable exports, no virtual environments (if you use pipx). One command to install, one key to paste, you're done.

---

## Tech Stack Summary

| What | How |
|---|---|
| Language | Python 3.9+ |
| LLM | LLaMA 3.3-70B via Groq API (free) |
| CLI framework | Typer |
| Terminal UI | Rich |
| Git integration | subprocess |
| Config | JSON at `~/.gitai/config.json` |
| Packaging | pyproject.toml + pipx |

---

## What's Next

- **`gitai explain`** — explain what any Git command does before running it
- **Branch visualization** — show a simple ASCII graph of recent commits
- **Auto-commit messages** — scan staged diff and suggest a commit message
- **GitHub/GitLab integration** — push, open PRs, check CI status from the same tool
- **More languages** — Japanese, Spanish, Indonesian

---

## Try It

```bash
# macOS
brew install pipx
pipx ensurepath
git clone https://github.com/Huyhoclaptrinh/gitai
cd gitai
pipx install -e .
gitai
```

```bash
# Windows
git clone https://github.com/Huyhoclaptrinh/gitai
cd gitai
pip install -e .
gitai
```

Get a free Groq API key at [console.groq.com/keys](https://console.groq.com/keys) — it takes 30 seconds.

---

*Built with Python, Groq, and the frustration of watching smart people panic at `git merge conflict`.*

**GitHub:** https://github.com/Huyhoclaptrinh/gitai
