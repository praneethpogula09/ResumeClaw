# Workflows

How Sidhu and Claude work together in this workspace.

---

## 1. Starting a New Project

```
1. Copy templates/new-project/ → projects/[name]/
2. Edit projects/[name]/CLAUDE.md with:
   - What the project does (1-2 sentences)
   - Tech stack
   - Key constraints or preferences
3. Say: "Start [project name]"
4. Claude reads CLAUDE.md, asks clarifying questions if needed, then begins
```

---

## 2. Daily Work Session

```
1. Open terminal in e:/Projects/Phase 2/
2. Run: claude
3. Say: "Continue [project name]" or describe the task
4. Claude checks memory and project CLAUDE.md for context
5. Work through tasks — Claude uses TodoWrite to track progress
```

---

## 3. Debugging Session

```
1. Describe the bug: what you expected vs. what happened
2. Share the error message or screenshot
3. Claude will:
   a. Read relevant files first
   b. Identify root cause
   c. Propose a fix
   d. Apply it only after you confirm
```

---

## 4. Code Review

```
1. Say: "Review [file or feature]"
2. Claude reads the code
3. Gives structured feedback:
   - Correctness issues (bugs)
   - Security issues
   - Simplification opportunities
   - Style violations
4. Apply fixes you agree with
```

---

## 5. Finishing a Task

```
1. Claude marks todos as complete
2. Summarize what changed and why
3. If committing: say "commit this"
   Claude will stage specific files (not git add -A)
   and write a proper commit message
4. If pushing: say "push" — Claude confirms before doing it
```

---

## 6. Updating Memory

After meaningful work, Claude updates memory files with:
- New patterns discovered
- Architectural decisions made
- Preferences confirmed

You can also say: "Remember that [X]" at any time.

---

## 7. Starting Fresh / Switching Projects

```
1. Say: "Switch to [project name]"
2. Claude reads that project's CLAUDE.md
3. Previous context is dropped — only CLAUDE.md and memory persist
```
