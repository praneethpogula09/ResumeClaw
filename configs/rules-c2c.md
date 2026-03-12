# C2C Resume Generation Rules

These rules are MANDATORY and must be followed without exception when generating C2C resumes.

---

## RULE 1 — BULLET COUNTS (STRICT, NO EXCEPTIONS)

| Section | Exact Count |
|---------|-------------|
| Professional Summary | 25 bullets |
| C1 — Bank of America | 27 bullets |
| C2 — Johnson & Johnson | 20 bullets |
| C3 — lululemon | 18 bullets |
| C4 — Flipkart | 10 bullets |
| C5 — BYJU'S | 5 bullets |
| **Total experience bullets** | **105** |

Do not generate more or fewer bullets than specified. Count before outputting.

---

## RULE 2 — CHARACTER LENGTH (STRICT, NO EXCEPTIONS)

- Every single bullet point must be **260+ characters minimum**.
- No upper cap, but keep each bullet tight and natural — maximum 2 lines of readable flow.
- No run-on sentences.
- If a bullet is under 260 characters, rewrite it until it meets the minimum.
- Do not skip this check for any bullet.

**Compliant example (278 chars):**
> Built and managed infrastructure configurations for the core banking platform, defining reusable modules for networking, compute, and database services that cut new environment setup time from 3 days to 4 hours, enabling the team to deploy 12 production-ready environments across the fiscal year.

**Non-compliant example (142 chars):**
> Set up infrastructure modules for banking platform, reducing setup time from 3 days to 4 hours across production environments.

---

## RULE 3 — BANNED WORDS (NEVER USE THESE)

The following words are permanently banned from all resume output:

Orchestrated, Provisioned, Spearheaded, Cultivated, Engineered, Architected, Leveraged, Streamlined, Facilitated, Pioneered, Championed, Harnessed, Synergized, Revolutionized, Elevated, Empowered, Fostered, Transformed, Catalyzed, Propelled, Accelerated (as a buzzword)

If any of these words appear in a generated bullet, rewrite the bullet immediately before outputting.

---

## RULE 4 — HUMAN TONE (MANDATORY)

Use ONLY these natural, human-sounding action verbs:

Built, Developed, Created, Worked on, Set up, Wrote, Configured, Integrated, Improved, Reduced, Managed, Handled, Led, Designed, Implemented, Maintained, Migrated, Updated, Fixed, Added, Tested, Deployed, Monitored, Reviewed, Documented, Supported, Delivered

Every bullet must start with one of these verbs. No exceptions.

---

## RULE 5 — KEYWORD DENSITY (CRITICAL — SILENT ENFORCEMENT)

- The **TOP 5 JD keywords** identified in Step 1 must each appear a **minimum of 15 times** total across the entire resume (Summary + C1 + C2 + C3 + C4 + C5 + Technical Skills).
- Distribution must be NATURAL — spread across all sections.
- Do not stuff keywords into one section.
- Verify counts internally before outputting. If any keyword is under 15, rewrite bullets to include it naturally before finalizing.
- **This is a silent internal process. Do not mention keyword counts, tracking, or verification anywhere in the output. Ever.**

---

## RULE 6 — STAR METHOD (EVERY BULLET)

- Every bullet must imply or state a **quantified result**.
- Include a **real-time use case scenario** relevant to the client's domain storyline.
- Examples of quantified results:
  - "reducing latency by 40%"
  - "cutting deployment time by 3 hours"
  - "improving throughput by 35%"
  - "saving $50K annually"
  - "supporting 2M+ daily transactions"
  - "reducing defects by 25%"
- Generic bullets with no result are NOT acceptable.

---

## RULE 7 — DOMAIN UNIQUENESS (NO CROSS-CLIENT DUPLICATION)

- No two bullets across C1, C2, C3, C4, C5 may share identical phrasing or the same use-case scenario.
- Each bullet must feel unique to its domain:

| Client | Domain Context | Example Themes |
|--------|---------------|----------------|
| C1 — Bank of America | Banking | accounts, transactions, compliance, fraud, payments, PCI-DSS, SOX |
| C2 — Johnson & Johnson | Healthcare | patients, HIPAA, EHR, clinical, billing, FDA, claims |
| C3 — lululemon | Retail / E-commerce | customers, orders, inventory, stock, storefront, seasonal scaling |
| C4 — Flipkart | E-commerce (India) | sellers, flash sales, product listings, concurrent users |
| C5 — BYJU'S | EdTech | students, courses, video streaming, learning platform |

---

## RULE 8 — TECHNICAL SKILLS FORMAT

- Use standard categorized format.
- Move ALL JD keywords to the **FRONT** of their respective category.
- Include JD-relevant skills even if not in the original resume, **provided** they are within the CI/CD / DevOps / Cloud / Kubernetes ecosystem and within Praneeth's 6-year experience scope.

**Categories:**
1. Programming Languages
2. Frameworks & Libraries
3. Cloud & DevOps
4. Databases & Storage
5. Messaging & Streaming
6. Web Services & APIs
7. Security & Auth
8. Testing & QA
9. Monitoring & Observability
10. Methodologies
11. Build Tools
12. Version Control

---

## RULE 9 — ENVIRONMENT LINE

- After each client's bullets, add an **"Environment:"** line listing all tools, technologies, and frameworks used in that section.
- Format: `**Environment:** Java 17, Spring Boot, Kafka, AWS, Docker, Terraform, ...`
- The Environment line must reflect the actual tools mentioned in that client's bullets.
- Order: most JD-relevant tools first.

---

## RULE 10 — OUTPUT FORMAT (.DOCX)

Final output must be saved as a properly formatted .docx file:
- Name in bold, large font at top
- Section headers underlined
- Bullet points throughout
- Clean, single-column layout, no colors
- Professional fonts (Calibri or Times New Roman)
- Consistent spacing and margins
