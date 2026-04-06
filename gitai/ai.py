import os
from groq import Groq
from gitai import config
from gitai.scanner import RepoState

def generate_commands(user_prompt: str, repo_state: RepoState, chat_history: list = None) -> tuple[list[str], str, list]:
    """
    Generate git commands using Groq based on user input and repo state.
    Returns a list of commands, the reasoning plan, and the updated chat history.
    """
    api_key = config.get("api_key")
    if not api_key:
        print("Error: API Key not found in config.")
        return [], "", chat_history or []

    client = Groq(api_key=api_key)
    
    # Construct context for the AI
    sys_prompt = f"""You are 'gitai', an expert assistant that converts natural language to git commands.

REPOSITORY STATE:
- Current branch: {repo_state.current_branch}
- Tracking remote: {repo_state.tracking_remote or 'none'}
- All branches: {', '.join(repo_state.all_branches) if repo_state.all_branches else 'none'}
- Staged files: {', '.join(repo_state.staged_files) if repo_state.staged_files else 'none'}
- Unstaged (modified) files: {', '.join(repo_state.unstaged_files) if repo_state.unstaged_files else 'none'}
- Untracked (new) files: {', '.join(repo_state.untracked_files) if repo_state.untracked_files else 'none'}
- Commits ahead of remote: {repo_state.commits_ahead}
- Commits behind remote: {repo_state.commits_behind}
- Recent commits: {chr(10).join(repo_state.recent_commits[:5]) if repo_state.recent_commits else 'none'}
- Detected stack: {', '.join(repo_state.detected_stack) if repo_state.detected_stack else 'unknown'}

RULES:
1. Always output your response using the exact format below, with <plan> and <commands> tags.
2. In the <plan> section, write a brief 1-2 sentence reasoning about what to do.
3. In the <commands> section, list ONLY the raw executable shell commands, one per line. If the request has nothing to do with git, output exactly COMM_ERROR inside the <commands> tag.
4. Think step-by-step: if a task is complex, break it into safe logical steps. NEVER generate an infinite loop of commands. Maximum 10 commands.
5. EXTREMELY IMPORTANT: NEVER use interactive commands or flags that open a text editor (e.g., absolutely NO `git rebase -i`). If the user asks to "drop" or "remove" a commit from history, use `git rebase --onto <commit>^ <commit> HEAD`. Do not use `git revert` unless they explicitly ask to revert it.
6. If the user asks to "squash" commits, DO NOT use rebase. Use `git reset --soft HEAD~N` followed by `git commit -m "..."`.
7. Remember: 'git reset --soft HEAD~1' removes the last commit but keeps the files staged. 'git reset --hard HEAD~1' removes the commit AND deletes the changes. Use caution!
8. SAFETY FIRST: If your suggested commands are DESTRUCTIVE (e.g. `reset --hard`, `clean -f`, `push -f`, `branch -D`), you MUST start the <plan> section with "⚠️ WARNING:" and explicitly explain what data will be lost.

Format:
<plan>
I will do XYZ...
</plan>
<commands>
git command 1
git command 2
</commands>
"""

    messages = [{"role": "system", "content": sys_prompt}]
    
    if chat_history:
        messages.extend(chat_history)
        
    messages.append({"role": "user", "content": user_prompt})

    try:
        completion = client.chat.completions.create(
            messages=messages,
            model="llama-3.3-70b-versatile",
            temperature=0,
            max_completion_tokens=500, # prevent runaways
        )
        response = completion.choices[0].message.content.strip()
        
        new_history = chat_history.copy() if chat_history else []
        new_history.append({"role": "user", "content": user_prompt})
        new_history.append({"role": "assistant", "content": response})
        
        # Parse the <plan> and <commands> blocks
        import re
        commands_match = re.search(r'<commands>\s*(.*?)\s*</commands>', response, re.DOTALL)
        plan_match = re.search(r'<plan>\s*(.*?)\s*</plan>', response, re.DOTALL)
        
        plan_text = plan_match.group(1).strip() if plan_match else ""
        
        if commands_match:
            cmd_text = commands_match.group(1).strip()
            if cmd_text == "COMM_ERROR":
                return [], plan_text, new_history
            commands = [c.strip() for c in cmd_text.splitlines() if c.strip() and not c.strip().startswith('#')]
            return commands, plan_text, new_history
        else:
            return [], plan_text, new_history
    except Exception as e:
        print(f"Error calling Groq API: {e}")
        return [], "", chat_history or []
