# Skills Reference

Available Claude Code skills (slash commands) and when to use each.

---

## Built-in Skills

### `/commit`
**When:** You want to commit your current changes.
**Usage:** Just say `/commit` or "commit this"
**What happens:** Claude stages specific files, writes a proper commit message, confirms before executing.

### `/simplify`
**When:** After writing or modifying code, you want a second pass for quality.
**Usage:** `/simplify` after finishing a feature or fix.
**What happens:** Claude reviews changed code for reuse, quality, efficiency — then fixes issues.

### `/model [haiku|sonnet|opus|default]`
**When:** You want to switch Claude's model for speed vs. capability tradeoffs.
- `haiku` — Fast, cheap. Good for simple edits, file searches, quick questions.
- `sonnet` / `default` — Balanced. Good for most coding tasks.
- `opus` — Most capable. Use for complex architecture, hard bugs, planning.

**Usage:** `/model haiku` to go fast, `/model default` to go back.

### `/keybindings-help`
**When:** You want to customize keyboard shortcuts in Claude Code.
**Usage:** `/keybindings-help` then describe what you want to rebind.

---

## Agent Types (via Agent tool)

Claude uses these internally — useful to know when asking for help:

| Agent | Best For |
|-------|----------|
| `Explore` | Quick codebase searches, "find all API endpoints", "how does X work" |
| `Plan` | Designing implementation strategy before writing code |
| `general-purpose` | Multi-step research, complex multi-file tasks |

---

## Skill Patterns (Things to Say)

| What You Want | What to Say |
|---------------|-------------|
| Start a project | "Start [name] — [goal]" |
| Continue work | "Continue [name]" |
| Fix a bug | "Bug: [describe it]" |
| Review code | "Review [file/feature]" |
| Explain code | "Explain [file or selection]" |
| Refactor | "Refactor [X] to [Y]" |
| Add a feature | "Add [feature] to [project]" |
| Commit | "Commit this" or `/commit` |
| Remember something | "Remember that [X]" |
| Forget something | "Forget [X]" |
| Check my memory | "What do you know about me/this project?" |
| Switch model | `/model haiku` or `/model opus` |

---

## When to Use Which Model

| Task | Model |
|------|-------|
| File search, quick edits | haiku |
| Normal coding, bug fixes | sonnet (default) |
| Architecture, hard problems | opus |
| Planning a new project | opus |
| Writing docs/comments | sonnet |
