# Master Resume — Praneeth Pogula

<!--
  SOURCE OF TRUTH — Do not delete or modify unless updating real experience.
  Claude will ONLY use content from this file. Nothing is invented.
  Tailoring (reordering, rewriting) happens via the /resume skill.
-->

---

## Contact

- **Name:** Praneeth Pogula
- **Email:** praneethpogula0618@gmail.com
- **Phone:** +91-9398769016
- **LinkedIn:** https://www.linkedin.com/in/praneeth-p-2a96451b6/
- **Location:** Hyderabad, India

---

## Summary

Site Reliability Engineer with 6+ years of experience managing AWS cloud infrastructure, building Terraform-based IaC pipelines, and automating operational workflows using Python, Ansible, and GitHub Actions across banking, healthcare, retail, and e-commerce domains. Deep expertise in multi-environment AWS provisioning (VPC, EC2, RDS, IAM), CI/CD pipeline design with GitHub Actions and CloudBees CDRO, and Ansible Tower-managed server hardening at scale. Consistent track record of achieving enterprise compliance standards (PCI-DSS, HIPAA, SOX) and driving measurable improvements in deployment frequency, incident recovery, and infrastructure cost.

---

## Skills

### Programming Languages
Python, Bash, Shell, Go, PowerShell

### Frameworks & Libraries
boto3, Flask, FastAPI, Pandas, PyYAML, Jinja2

### Cloud Platforms & Services
AWS — EC2, S3, RDS, Lambda, EKS, ECS, CloudWatch, VPC, IAM, Route53, CloudFront, Auto Scaling, ALB/ELB, SNS, SQS, Secrets Manager, Systems Manager, CloudTrail, ECR, CodePipeline

### Containers & Orchestration
Kubernetes, Docker, Helm, EKS, ECS

### Infrastructure as Code
Terraform, Ansible, CloudFormation, Pulumi

### CI/CD & Automation
GitHub Actions, CloudBees CDRO, Jenkins, ArgoCD, GitLab CI, CircleCI

### Databases & Storage
PostgreSQL, MySQL, DynamoDB, Redis, RDS, S3

### Messaging & Streaming
SQS, SNS, Kafka, RabbitMQ

### Monitoring & Observability
CloudWatch, Prometheus, Grafana, Datadog, ELK Stack, PagerDuty, New Relic

### Security & Compliance
IAM, HIPAA, PCI-DSS, SOX, SOC 2, AWS Secrets Manager, HashiCorp Vault, RBAC

### Web Services & APIs
REST APIs, JSON, YAML, AWS API Gateway

### Testing & QA
pytest, unittest, Terratest, Selenium

### Version Control
Git, GitHub, GitLab, Bitbucket

### Build Tools
Maven, Gradle, Make, npm

### Methodologies
Agile, Scrum, Kanban, ITIL, SRE, Jira, CDETS

---

## Experience

### Site Reliability Engineer — Bank of America
**Jun 2024 – Jan 2026** | Charlotte, North Carolina, USA (Remote)

- Built and managed Terraform Enterprise configurations for Bank of America's core banking infrastructure, defining reusable modules for VPC, EC2, RDS, and IAM that cut new environment setup time from 3 days to 4 hours, enabling the SRE team to deploy 12 production-ready AWS environments across the fiscal year without any manual intervention.
- Designed and maintained GitHub Actions workflows for automated deployment of payment gateway API services across dev, staging, and production AWS environments, reducing release cycle time from 6 hours to 45 minutes and allowing the SRE team to ship 3x more deployment cycles per sprint without increasing incident rates.
- Implemented Ansible Tower playbooks for hardening 300+ banking servers in compliance with PCI-DSS and SOX regulatory requirements, automating patch management and configuration drift detection that previously required 40 person-hours per week, reducing compliance audit preparation time by 65% across two consecutive annual audits.
- Configured CloudBees CDRO pipelines for multi-environment release orchestration of Bank of America's fraud detection platform, ensuring zero-downtime deployments across 5 AWS regions and maintaining 99.99% uptime SLOs during critical transaction processing windows that handled over $2B in daily financial transaction volume.
- Wrote Python boto3 automation scripts to monitor and auto-remediate AWS EC2 instance health across Bank of America's production fleet, integrating with CloudWatch alarms to trigger self-healing workflows that resolved 85% of infrastructure incidents without human intervention and reduced mean time to recovery by 52%.
- Managed AWS VPC networking for Bank of America's banking platform including subnets, security groups, NACLs, and route tables across 3 AWS regions, improving network segmentation for financial data flows and achieving full compliance with Federal Reserve network isolation requirements during a major regulatory audit.
- Built Terraform modules for automated provisioning of AWS RDS PostgreSQL clusters used by the account management and transaction history services, implementing multi-AZ deployments and automated snapshot policies that achieved RPO of 15 minutes and RTO of 30 minutes for all database recovery scenarios.
- Set up GitHub Actions CI/CD pipelines integrated with Terraform plan and apply workflows for Bank of America's compliance reporting infrastructure, enforcing policy-as-code checks before every deployment and reducing infrastructure policy violations by 90% across all production AWS environments over a 12-month period.
- Configured Ansible playbooks to manage configuration across Bank of America's Linux server fleet running core banking applications, ensuring consistent OS hardening, NTP synchronization, and user access controls across 500+ EC2 instances with zero configuration drift detected across 3 consecutive quarterly compliance audits.
- Developed Python scripts using AWS Lambda and CloudWatch Events to automate regulatory reporting for Bank of America's transaction monitoring system, replacing a manual 8-hour monthly process with a fully automated pipeline that generated compliance-ready reports in under 20 minutes with 100% data accuracy.
- Maintained Terraform remote state management using AWS S3 and DynamoDB locking for Bank of America's shared infrastructure, preventing concurrent state modifications across 8 SRE team members and eliminating state corruption incidents that had previously caused 3 major production outages annually.
- Implemented CloudFormation nested stacks to manage Bank of America's regulatory audit infrastructure, including logging, monitoring, and alerting components, reducing the time to spin up audit-compliant environments from 2 weeks to 1 day and supporting 4 concurrent regulatory reviews in a single fiscal year.
- Resolved performance bottlenecks in Bank of America's payment gateway APIs by analyzing AWS CloudWatch metrics and implementing EC2 auto-scaling policies for load balancer target groups, improving transaction throughput by 40% and reducing API response time from 800ms to 350ms during peak banking hours.
- Integrated Ansible roles with GitHub Actions pipelines to enforce pre-deployment configuration validation for Bank of America's fraud detection servers, catching 95% of misconfigurations before they reached production and reducing fraud detection system downtime by 70% year-over-year.
- Led incident response for Bank of America's SRE team using Jira-based runbooks and post-mortem workflows for Severity 1 outages, reducing mean time to detect from 18 minutes to 6 minutes and mean time to resolve from 45 minutes to 12 minutes across all production infrastructure incidents.
- Built Python automation tooling to manage AWS IAM roles and policies across Bank of America's multi-account AWS organization, implementing least-privilege access controls for all SRE team members and reducing IAM-related security findings in quarterly AWS Security Hub reports by 80%.
- Configured CloudWatch dashboards and composite alarms for Bank of America's account management and transaction systems, setting up SNS-triggered notifications that enabled the SRE team to detect and respond to infrastructure anomalies 3x faster than the previous manual monitoring approach.
- Migrated Bank of America's legacy server provisioning process from manual runbooks to Terraform-managed infrastructure-as-code, converting 120 manually maintained EC2 servers within a 6-month window and reducing provisioning errors by 95% while improving infrastructure documentation coverage to 100%.
- Managed CloudBees CDRO release schedules for Bank of America's quarterly compliance software deployments, coordinating releases across 6 application teams and 3 AWS environments while maintaining a zero-defect production deployment rate across 18 consecutive quarterly release cycles.
- Documented and maintained Ansible Tower inventories, credentials, and job templates for Bank of America's production environment, implementing role-based access control for 25 SRE engineers and reducing unauthorized configuration changes to zero while maintaining a complete audit trail required for SOX compliance reviews.

**Environment:** Terraform Enterprise, Ansible Tower, GitHub Actions, CloudBees CDRO, Python, boto3, AWS EC2, S3, RDS, VPC, IAM, Route53, ELB, CloudWatch, CloudFormation, DynamoDB, Lambda, SNS, PagerDuty, Jira

---

### DevOps Technical Lead — Johnson & Johnson
**Jan 2023 – May 2024** | New Brunswick, New Jersey, USA (Remote)

- Led the design and implementation of Terraform infrastructure modules for Johnson & Johnson's HIPAA-compliant AWS EKS clusters hosting patient health record processing services, reducing environment provisioning time by 75% and ensuring all infrastructure met HITECH and HIPAA technical safeguard requirements across 3 production AWS regions.
- Built GitHub Actions CI/CD pipelines for Johnson & Johnson's clinical data pipeline services, incorporating automated HIPAA compliance checks, Docker image vulnerability scans, and AWS ECR pushes, reducing deployment lead time from 3 days to 4 hours and enabling the DevOps team to release 40% more features per quarter.
- Developed Ansible playbooks for HIPAA server hardening across Johnson & Johnson's EHR application fleet, enforcing encryption at rest, audit logging, and user access controls on 200+ AWS EC2 instances, achieving a 100% HIPAA compliance score across two consecutive HHS audit reviews with zero corrective action items.
- Managed Terraform state files in AWS S3 with DynamoDB locking for Johnson & Johnson's healthcare infrastructure, coordinating safely across 5 DevOps engineers and enabling parallel infrastructure changes across patient data processing, insurance claims, and prescription management environments without state corruption.
- Wrote Python boto3 scripts to automate AWS CloudTrail log analysis for Johnson & Johnson's HIPAA audit trail requirements, identifying unauthorized access events across patient health data systems and generating compliance reports that reduced audit preparation time from 3 weeks to 2 days each quarter.
- Configured GitHub Actions workflows with Terraform plan and apply gates for Johnson & Johnson's clinical infrastructure, requiring security team approval for any changes to patient data storage in AWS S3 and RDS, reducing unauthorized infrastructure changes to zero and passing all SOC 2 Type II controls for change management.
- Set up Ansible Tower for configuration management of Johnson & Johnson's medication tracking application servers, maintaining consistent runtime environments across dev, staging, and production and reducing environment-related deployment failures by 85% over a 12-month period.
- Implemented CloudBees CDRO release pipelines for Johnson & Johnson's FDA-regulated medical device software, enforcing gated approvals and automated test execution before production releases, reducing release cycle time from 3 weeks to 5 days while maintaining full FDA 21 CFR Part 11 compliance documentation.
- Built and maintained AWS Lambda functions using Python to process Johnson & Johnson's insurance claims data, automating extraction, validation, and routing of 500,000+ claims per day from EHR systems to insurance provider APIs, improving processing accuracy to 99.8% and reducing manual processing costs by $120K annually.
- Designed a Terraform and CloudFormation hybrid infrastructure for Johnson & Johnson's HIPAA data lake on AWS, using CloudFormation for account-level guardrails and Terraform for application resources, enabling the security team to enforce data residency controls with zero cross-region patient data leakage incidents.
- Configured AWS Secrets Manager integration with Ansible playbooks to manage database credentials for Johnson & Johnson's patient record systems, eliminating hardcoded credentials from 15 legacy configuration files and receiving a clean finding in the annual HIPAA technical safeguards audit for secrets management.
- Tracked and resolved 200+ DevOps infrastructure defects in Jira for Johnson & Johnson's healthcare platform, categorizing by severity and SLA, coordinating fixes across 3 engineering teams, and reducing average defect resolution time from 9 days to 3 days while improving sprint velocity by 30%.
- Maintained GitHub Actions pipelines for Johnson & Johnson's Docker container builds targeting AWS ECR, implementing multi-stage builds and layer caching that cut average build times from 22 minutes to 7 minutes and reduced container image sizes by 45% across 12 microservices in the clinical data platform.
- Automated AWS Systems Manager patch management using Python scripts and Ansible roles for Johnson & Johnson's EC2 fleet, scheduling monthly patching windows for 350+ healthcare servers and achieving 100% patch compliance within 72 hours of each release cycle, eliminating 6 previously unpatched critical CVEs.
- Reviewed and updated Terraform infrastructure plans for Johnson & Johnson's EKS cluster version upgrades, coordinating migrations across 4 Kubernetes environments, validating compatibility with healthcare workloads, and completing 3 cluster upgrades with zero patient data service disruptions and maintenance windows under 10 minutes.

**Environment:** Terraform, Ansible Tower, GitHub Actions, CloudBees CDRO, Python, boto3, AWS Lambda, EKS, ECR, Secrets Manager, CloudTrail, Systems Manager, S3, RDS, Docker, CloudFormation, DynamoDB, Jira

---

### Sr. DevOps Engineer — lululemon
**Aug 2022 – Jan 2023** | Texas, USA (Remote)

- Built Terraform configurations for lululemon's e-commerce storefront infrastructure on AWS, managing CloudFront distributions, Auto Scaling groups, and ALB target groups that supported 2.5M+ daily active users during peak retail seasons, reducing infrastructure provisioning time for new regional deployments from 5 days to 6 hours.
- Implemented GitHub Actions pipelines for lululemon's shopping cart and order management microservices, automating build, test, and blue-green deployment workflows to AWS that achieved zero-downtime releases and cut deployment time from 90 minutes to 15 minutes across all production regions.
- Configured Ansible playbooks to manage lululemon's storefront application server fleet, automating web server configuration, SSL certificate renewals, and application dependency updates across 80+ EC2 instances, reducing configuration management overhead by 60% and eliminating 4 production incidents caused by configuration drift.
- Developed Python automation scripts integrated with AWS Auto Scaling APIs to dynamically adjust lululemon's compute capacity during flash sale events, pre-scaling storefront infrastructure by 300% ahead of major sale days and handling peak loads of 85,000 concurrent users without performance degradation or checkout failures.
- Maintained Terraform modules for lululemon's AWS S3 static asset storage and CloudFront CDN layer, implementing cache invalidation automation and origin failover that improved global page load times by 35% and maintained 99.97% content delivery uptime across North America and Europe during the holiday retail season.
- Set up GitHub Actions CI/CD workflows for lululemon's product catalog and inventory management APIs, integrating automated tests and AWS deployment gates that reduced production defect rates by 72% and enabled the engineering team to deploy updates 5x per week without impacting the online shopping experience.
- Used Ansible roles to automate patch management and OS hardening for lululemon's retail infrastructure servers, maintaining consistent security baselines across all EC2 instances and completing monthly patch cycles in 4 hours versus the previous 3-day manual process, achieving 100% patch compliance before the annual PCI-DSS audit.
- Wrote Python scripts using boto3 to automate lululemon's AWS cost optimization workflows, identifying idle EC2 instances, unattached EBS volumes, and over-provisioned RDS databases, and implementing rightsizing recommendations that saved $95K annually in cloud infrastructure costs across all retail environments.
- Managed Terraform-based infrastructure for lululemon's order management and payment transaction systems on AWS RDS, configuring multi-AZ deployments and read replicas that supported 400K+ daily purchase transactions with database query response times under 50ms during Black Friday and Cyber Monday peak events.
- Tracked infrastructure release tasks and defect resolution in Jira for lululemon's DevOps team, coordinating deployment schedules across 4 engineering squads and enabling the team to complete 48 production deployments per month with a 98.5% success rate and no major retail service outages.

**Environment:** Terraform, Ansible, GitHub Actions, Python, boto3, AWS CloudFront, Auto Scaling, ALB, EC2, S3, RDS, EBS, CloudWatch, Jira

---

### DevOps Engineer — Flipkart
**Jan 2021 – Aug 2022** | India

- Built Terraform scripts to provision AWS EC2 instances and S3 buckets for Flipkart's order processing and seller management services, automating creation of 30+ development and staging environments and reducing environment setup time from 2 days to 3 hours, allowing feature teams to test releases faster before production deployments.
- Set up GitHub Actions pipelines for Flipkart's e-commerce deployment workflows, automating code builds and AWS deployment steps for user login and product listing services, reducing manual deployment effort by 70% and cutting deployment errors from 8 per month to fewer than 2, improving overall release reliability significantly.
- Wrote Python automation scripts to monitor Flipkart's flash sale infrastructure health on AWS, checking EC2 instance status, auto-scaling group sizes, and load balancer health checks every 5 minutes and enabling the DevOps team to detect and respond to capacity issues 25 minutes earlier than the previous manual monitoring approach.
- Configured basic Ansible playbooks for server setup and application deployment across Flipkart's e-commerce application tier, standardizing web server and Java runtime installation across 50+ EC2 instances and reducing new server onboarding time from 6 hours to 45 minutes per server during high-traffic infrastructure expansions.
- Managed AWS EC2 and S3 resources for Flipkart's large-scale flash sale events, monitoring instance utilization and storage capacity during traffic spikes of 1.2M+ concurrent users, coordinating scale-up operations with the SRE team and preventing 3 potential service outages during major Flipkart Big Billion Days campaigns.
- Tracked and resolved 150+ infrastructure defects and deployment issues in Jira for Flipkart's DevOps team, categorizing bugs by priority and environment, coordinating fixes across application and infrastructure teams, and reducing average defect resolution time by 40% through systematic tracking across sprint cycles.

**Environment:** Terraform, Ansible, GitHub Actions, Python, Bash, AWS EC2, S3, Auto Scaling, CloudWatch, Jira

---

### Unix/Linux System Administrator — BYJU'S
**Jan 2020 – Dec 2020** | Bengaluru, Karnataka, India

- Managed Linux server administration for BYJU'S EdTech platform, maintaining 50+ Ubuntu and CentOS servers that delivered course content and video streaming to 500,000+ registered students, performing daily health checks, disk space monitoring, and process management that maintained 99.5% server availability across the full academic calendar.
- Wrote Python and Bash shell scripts to automate routine system administration tasks at BYJU'S, including log rotation, backup verification, and service restart procedures, reducing the daily sysadmin workload by 3 hours per day and allowing the team to focus on higher-priority infrastructure support and capacity planning activities.
- Handled infrastructure support tickets for BYJU'S course content delivery servers using Jira, triaging and resolving 80+ tickets per month related to server performance, application crashes, and student data access issues, maintaining an average resolution time of 4 hours for high-priority tickets and reducing backlog by 60% within 3 months.
- Monitored BYJU'S Linux application servers using shell scripting and cron-based monitoring tools, setting up automated checks for CPU, memory, and disk utilization every 15 minutes with email alerts when thresholds were breached, preventing 12 potential server overload events during peak student login and exam preparation periods.
- Maintained system documentation and runbooks for BYJU'S Linux infrastructure using Jira wikis, documenting server configurations, IP mappings, and escalation procedures for 50+ production servers, enabling new team members to onboard 50% faster and reducing repeated support tickets for known issues by 45% over the course of the year.

**Environment:** Linux (Ubuntu, CentOS), Python, Bash, Shell Scripting, Cron, Jira

---

## Education

### Master's Degree — Information Systems / Computer Science
**Central Michigan University** | May 2024

### Bachelor's Degree — Computer Science
**Mahatma Gandhi Institute of Technology** | April 2021

---

## Certifications

<!-- Add your actual certifications here. Examples: -->
- [ ] AWS Certified Solutions Architect – Associate
- [ ] AWS Certified DevOps Engineer – Professional
- [ ] Certified Kubernetes Administrator (CKA)
- [ ] HashiCorp Certified: Terraform Associate

---

## Additional

- Languages: English (professional), Telugu (native), Hindi (conversational)
