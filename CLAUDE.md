# Resume Editor — Project Instructions

## What This Project Does
This folder is a resume tailoring system. Given a job description, Claude reads the master resume, picks the right variant, and produces a tailored resume as a Word .docx file.

## Key Files
- `master-resume.md` — Full experience dump. Source of truth. Never modify unless Sidhu updates it.
- `variants/java-dev.md` — Emphasis config for Java/backend roles
- `variants/devops.md` — Emphasis config for DevOps/infra roles
- `variants/data-eng.md` — Emphasis config for Data Engineering roles
- `scripts/build_docx.py` — Converts tailored markdown → .docx
- `templates/resume-template.docx` — Word styling template (auto-generated if missing)

## How to Use
Trigger: `/resume` skill in chat.

Options:
- `/resume` — auto-detect role from JD, ask light/deep
- `/resume --light` — reorder and highlight only, no rewrites
- `/resume --deep` — rewrite bullets to mirror JD language
- `/resume java` / `/resume devops` / `/resume data` — force a variant

## Claude's Tailoring Rules

### Always do:
- Read `master-resume.md` first
- Read the matching variant file for emphasis rules
- Keep bullet points to 1 line, starting with a strong action verb
- Match keywords from the JD directly (ATS optimization)
- Keep the resume to 1 page for <5 years experience, 2 pages otherwise
- Output the tailored resume as clean markdown in chat before generating .docx

### Light edit (--light):
- Reorder bullet points so the most relevant ones appear first
- Move matching skills to the top of the Skills section
- Reframe the summary sentence to name the role title and company type

### Deep rewrite (--deep):
- Rewrite bullet points to mirror the JD's language and priorities
- Quantify impact where possible (use existing numbers from master resume)
- Reframe the summary to directly address the JD's core requirement
- Add/remove skills to match the JD (only from master-resume.md — never invent)

### Never do:
- Invent experience, skills, or metrics not in master-resume.md
- Go beyond 2 pages
- Use generic phrases ("responsible for", "worked on", "helped with")

## Output
After generating the tailored markdown, run:
```
python scripts/build_docx.py
```
This produces: `resume_YYYYMMDD.docx` in the project root.
