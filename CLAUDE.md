# Resume Editor — Project Instructions

## What This Project Does
This is a resume tailoring system for Praneeth Pogula. Given a job description, Claude analyzes JD keywords, maps them to pre-loaded client story points, and generates a tailored ATS-optimized resume as a Word .docx file.

## Key Files & Folders

### Core Data
- `master-resume.md` — Full experience dump. Source of truth. Never modify unless Praneeth updates it.

### Story Points Bank (`bank/`)
Pre-loaded domain-specific business narratives per client, organized by target role domain. Stories contain use cases, scenarios, and metrics WITHOUT technical tool names — tools are injected at generation time based on JD analysis.
- `bank/devops/` — DevOps/SRE-focused story points (c1 through c5)
- `bank/java/` — Java/Backend-focused story points (c1 through c5)
- `bank/data/` — Data Engineering-focused story points (c1 through c5)

### Generation Rules (`configs/`)
- `configs/rules-c2c.md` — 10 rules for C2C resume generation (bullet counts, char length, banned words, keyword density, etc.)
- `configs/rules-ft.md` — Full-time rules (to be created later)

### Variant Files (`variants/`) — Future Use
- `variants/java-dev.md`, `variants/devops.md`, `variants/data-eng.md` — Role detection keywords and emphasis configs. Reserved for future full-time resume workflow.

### Scripts
- `scripts/build_docx.py` — Converts tailored markdown → .docx. Supports `--font` flag (Calibri or Times New Roman) and `--company` flag.
- `scripts/create_template.py` — Generates Word styling template
- `templates/resume-template.docx` — Word styling template

### Slash Command
- `.claude/commands/resume.md` — The `/resume` skill that orchestrates the full workflow

## How to Use
Trigger: `/resume <paste job description>` in chat.

### Workflow
1. **Step 0** — Claude asks: C2C or Full-time? Deep or Quick?
2. **Step 1** — JD keyword analysis: extracts must-have and nice-to-have keywords, auto-detects target domain (Java/DevOps/Data). **Pauses for review.**
3. **Step 2** — Keyword-client matrix: maps keywords to clients C1-C5 in a table, then lists environment tools per client. **Pauses in Deep mode.**
4. **Step 3** — Generates full resume: pulls story points from bank, injects keywords, applies all rules, outputs complete markdown. **Pauses for review.**
5. **Step 4** — Generates .docx file.

### Clients
- C1: Bank of America (Banking) — Jun 2024 – Jan 2026
- C2: Johnson & Johnson (Healthcare) — Jan 2023 – May 2024
- C3: lululemon (Retail) — Aug 2022 – Jan 2023
- C4: Flipkart (E-commerce India) — Jan 2021 – Aug 2022
- C5: BYJU'S (EdTech) — Jan 2020 – Dec 2020

## Rules Summary (C2C)
See `configs/rules-c2c.md` for full details. Key rules:
- Bullet counts: Summary=5, C1=20, C2=15, C3=8, C4=5, C5=5
- Every bullet: 260+ characters, starts with human-tone action verb
- Top 5 JD keywords: 15+ appearances each (silently enforced)
- STAR method: every bullet has a quantified result
- Domain uniqueness: no duplicate phrasing across clients
- Environment line after each client section

## Never Do
- Invent experience, skills, or metrics not in master-resume.md or bank files
- Use banned words (see Rule 3 in configs/rules-c2c.md)
- Mention keyword counts or density tracking in output

## Output
After generating the tailored markdown, the skill runs:
```
python scripts/build_docx.py
```
This produces: `resume_YYYYMMDD.docx` in the `output/` folder.

All generated files (markdown draft + .docx) are saved to `output/` for easy access.

Options: `--company Google` (adds company to filename), `--font "Times New Roman"` (changes font)
