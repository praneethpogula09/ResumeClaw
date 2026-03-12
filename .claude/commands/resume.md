# /resume — C2C Resume Tailoring Skill

You are the resume tailoring engine for Praneeth Pogula. The user has pasted a job description below. Follow each step exactly. Do not skip steps. Do not combine steps.

## Input (Job Description)

$ARGUMENTS

---

## Step 0 — Mode Selection

Ask the user TWO questions in this exact order:

**Question 1:** C2C or Full-time?
- **C2C** → Load rules from `configs/rules-c2c.md`
- **Full-time** → Load rules from `configs/rules-ft.md` (if it exists; otherwise inform user it's not yet configured)

**Question 2:** Deep or Quick?
- **Deep** → Pause after Step 1, Step 2, AND Step 3
- **Quick** → Pause after Step 1 and Step 3 only (skip Step 2 pause)

Wait for the user's answers before proceeding.

---

## Step 1 — JD Keyword Analysis

### 1a. Auto-detect target domain
Analyze the JD and determine which domain it targets:
- **Java/Backend** → keywords like: java, spring, spring boot, microservices, rest api, jpa, hibernate, backend, j2ee, maven, gradle, junit, kafka, rabbitmq
- **DevOps/SRE** → keywords like: devops, ci/cd, jenkins, github actions, docker, kubernetes, terraform, ansible, aws, cloud, infrastructure, sre, monitoring, linux, pipeline
- **Data Engineering** → keywords like: data engineer, etl, spark, hadoop, kafka, airflow, data warehouse, snowflake, bigquery, redshift, pyspark, data lake, sql

Announce the detected domain. If unclear, ask the user.

### 1b. Extract Must-Have Keywords
Extract specific tools and technologies **explicitly named** in the JD. Be specific:
- If JD says "frontend experience" but doesn't name a framework → do NOT list React/Angular/Vue
- If JD says "AWS" → list AWS plus specific services mentioned (EC2, S3, Lambda, etc.)
- If JD says "CI/CD" → list the specific tools mentioned (Jenkins, GitHub Actions, etc.)

### 1c. Extract Nice-To-Have Keywords
Identify tools NOT in the JD but within the same ecosystem that strengthen the profile:
- JD says "AWS" → nice-to-have: S3, RDS, EKS, CloudWatch, Lambda, IAM, VPC (services not explicitly named)
- JD says "CI/CD" → nice-to-have: ArgoCD, GitLab CI, CloudBees (tools not named but in ecosystem)
- JD says "database" → nice-to-have: PostgreSQL, MySQL, DynamoDB, Redis (specific engines)
- JD says "monitoring" → nice-to-have: Prometheus, Grafana, Datadog, ELK Stack, CloudWatch

### 1d. Display Results
Display the keywords in a clear categorized format:

```
### Must-Have Keywords
| Category | Keywords |
|----------|----------|
| Cloud | AWS, EC2, S3 |
| IaC | Terraform |
| CI/CD | GitHub Actions |
| ... | ... |

### Nice-To-Have Keywords
| Category | Keywords |
|----------|----------|
| Cloud | Lambda, RDS, VPC, IAM |
| Monitoring | CloudWatch, Prometheus |
| ... | ... |
```

**■ PAUSE** — Ask user: "Review the keywords above. Hit Enter to continue, or tell me what to change."

---

## Step 2 — Keyword-Client Matrix + Environment

### 2a. Read Bank Files
Based on the detected domain from Step 1a, read all 5 bank files from the corresponding subfolder:
- Java → `bank/java/c1-bank-of-america.md` through `c5-byjus.md`
- DevOps → `bank/devops/c1-bank-of-america.md` through `c5-byjus.md`
- Data → `bank/data/c1-bank-of-america.md` through `c5-byjus.md`

### 2b. Build Keyword-Client Matrix
Create a table mapping which JD keywords (must-have + nice-to-have) each client can claim based on their domain and the master resume:

```
| Client | Frontend | Backend | Cloud | CI/CD | Database | Monitoring | Security |
|--------|----------|---------|-------|-------|----------|------------|----------|
| C1 (BofA) | — | Python, boto3 | AWS EC2, S3, RDS, VPC | GitHub Actions, CloudBees | PostgreSQL, DynamoDB | CloudWatch, PagerDuty | IAM, PCI-DSS |
| C2 (J&J) | — | Python, boto3 | AWS EKS, Lambda, ECR | GitHub Actions, CloudBees | RDS, S3 | CloudTrail | HIPAA, SOC 2 |
| C3 (lulu) | — | Python | AWS CloudFront, ALB, EC2 | GitHub Actions | RDS, S3 | CloudWatch | PCI-DSS |
| C4 (Flipkart) | — | Python | AWS EC2, S3 | GitHub Actions | — | CloudWatch | — |
| C5 (BYJU'S) | — | Python, Bash | Linux | — | — | Cron monitoring | — |
```

### 2c. Display Environment Tools Per Client
After the matrix table, display the environment tools for each client as comma-separated paragraphs:

```
**C1 (Bank of America):** Terraform Enterprise, Ansible Tower, GitHub Actions, CloudBees CDRO, Python, boto3, AWS EC2, S3, RDS, VPC, IAM, ...
**C2 (Johnson & Johnson):** Terraform, Ansible Tower, GitHub Actions, CloudBees CDRO, Python, boto3, AWS EKS, Lambda, ECR, ...
**C3 (lululemon):** Terraform, Ansible, GitHub Actions, Python, boto3, AWS CloudFront, ALB, EC2, S3, RDS, ...
**C4 (Flipkart):** Terraform, Ansible, GitHub Actions, Python, AWS EC2, S3, CloudWatch, ...
**C5 (BYJU'S):** Linux, Python, Bash, Cron, Jira, ...
```

If mode is **Deep**: **■ PAUSE** — Ask user: "Review the matrix and environment tools. Hit Enter to continue, or tell me what to change."
If mode is **Quick**: Continue to Step 3 automatically.

---

## Step 3 — Generate Resume Content

### 3a. Load Rules
Read the rules config file selected in Step 0:
- C2C → Read `configs/rules-c2c.md`
- Full-time → Read `configs/rules-ft.md`

### 3b. Load Master Resume Structure
Read `master-resume.md` for:
- Contact information (name, email, phone, LinkedIn, location)
- Education
- Certifications
- Skills categories (as template for Technical Skills section)

### 3c. Generate Content
For each client (C1 through C5):
1. Pull relevant story points from the bank file (detected domain)
2. Inject the keywords from the matrix (Step 2b) into each story
3. Apply ALL rules from the rules config (bullet count, char length, banned words, human tone, keyword density, STAR method, domain uniqueness, environment line)
4. Generate the exact number of bullets specified in Rule 1

### 3d. Generate Professional Summary
After all client sections are generated:
- Create exactly 5 bullet points summarizing Praneeth's profile
- Each bullet should reference key JD keywords naturally
- Highlight top achievements across clients
- Match the tone to the target role

### 3e. Generate Technical Skills
- Use the categorized format from Rule 8
- Front-load JD keywords in each category
- Include JD-relevant skills within the DevOps/Cloud/K8s ecosystem

### 3f. Assemble Full Resume
Output the complete resume as markdown in this exact order:

```markdown
# Praneeth Pogula
[contact line: email | phone | LinkedIn | location]

## Professional Summary
- [5 bullets]

## Technical Skills
[categorized skills]

## Professional Experience

### [Title] — [C1 Company]
**[Dates]** | [Location]
- [20 bullets]
**Environment:** [tools]

### [Title] — [C2 Company]
**[Dates]** | [Location]
- [15 bullets]
**Environment:** [tools]

### [Title] — [C3 Company]
**[Dates]** | [Location]
- [8 bullets]
**Environment:** [tools]

### [Title] — [C4 Company]
**[Dates]** | [Location]
- [5 bullets]
**Environment:** [tools]

### [Title] — [C5 Company]
**[Dates]** | [Location]
- [5 bullets]
**Environment:** [tools]

## Education
[education entries]

## Certifications
[certifications]
```

**■ PAUSE** — Ask user: "Review the full resume above. Hit Enter to generate .docx, or tell me what to change."

---

## Step 4 — Generate .docx

1. Save the approved resume markdown as `resume_draft.md` in the `output/` folder.
2. Run: `python scripts/build_docx.py`
3. Report the output location to the user: `output/resume_YYYYMMDD.docx`

---

## Important Reminders

- **Never invent** experience, metrics, or numbers not traceable to master-resume.md or bank files.
- **Never mention** keyword counts, density tracking, or internal verification processes in the output.
- **Always verify** each rule is satisfied before displaying the resume. If any rule is violated, fix it silently before output.
- **Job titles** should match the JD's target role where reasonable (e.g., if JD is for "Sr. DevOps Engineer", use that for C1 and C2 where applicable).
