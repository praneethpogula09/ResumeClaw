# Story Points Bank — C1: Bank of America (DevOps/SRE Focus)

Domain: Banking / Financial Services
Role: Site Reliability Engineer
Period: Jun 2024 – Jan 2026
Location: Charlotte, North Carolina, USA (Remote)
Key Metrics: $2B daily transactions, 99.99% uptime, 300+ servers, 500+ EC2 instances, 8 SRE team members, 12 production environments, 3 AWS regions

---

## Infrastructure & Cloud

- Built and managed infrastructure-as-code configurations for the core banking platform, defining reusable modules for networking, compute, database, and identity services that cut new environment setup time from 3 days to 4 hours, enabling the team to deploy 12 production-ready environments across the fiscal year without manual intervention
- Managed networking for the banking platform including subnets, security groups, network access control lists, and route tables across 3 regions, improving network segmentation for financial data flows and achieving full compliance with Federal Reserve network isolation requirements during a major regulatory audit
- Built modules for automated provisioning of relational database clusters used by the account management and transaction history services, implementing multi-availability-zone deployments and automated snapshot policies that achieved RPO of 15 minutes and RTO of 30 minutes for all recovery scenarios
- Migrated the bank's legacy server provisioning process from manual runbooks to infrastructure-as-code, converting 120 manually maintained servers within a 6-month window and reducing provisioning errors by 95% while improving infrastructure documentation coverage to 100%
- Maintained remote state management using object storage and state locking for the bank's shared infrastructure, preventing concurrent modifications across 8 team members and eliminating state corruption incidents that had previously caused 3 major production outages annually

## CI/CD & Automation

- Designed and maintained automated deployment workflows for payment gateway API services across dev, staging, and production environments, reducing release cycle time from 6 hours to 45 minutes and allowing the team to ship 3x more deployment cycles per sprint without increasing incident rates
- Set up CI/CD pipelines integrated with infrastructure plan-and-apply workflows for the bank's compliance reporting infrastructure, enforcing policy-as-code checks before every deployment and reducing infrastructure policy violations by 90% across all production environments over a 12-month period
- Configured multi-environment release orchestration pipelines for the bank's fraud detection platform, ensuring zero-downtime deployments across 5 regions and maintaining 99.99% uptime SLOs during critical transaction processing windows that handled over $2B in daily financial transaction volume
- Managed release schedules for quarterly compliance software deployments, coordinating releases across 6 application teams and 3 environments while maintaining a zero-defect production deployment rate across 18 consecutive quarterly release cycles
- Integrated configuration management roles with CI/CD pipelines to enforce pre-deployment validation for fraud detection servers, catching 95% of misconfigurations before they reached production and reducing fraud detection system downtime by 70% year-over-year

## Configuration Management & Server Hardening

- Implemented configuration management playbooks for hardening 300+ banking servers in compliance with PCI-DSS and SOX regulatory requirements, automating patch management and configuration drift detection that previously required 40 person-hours per week, reducing compliance audit preparation time by 65% across two consecutive annual audits
- Configured playbooks to manage configuration across the bank's server fleet running core banking applications, ensuring consistent OS hardening, NTP synchronization, and user access controls across 500+ instances with zero configuration drift detected across 3 consecutive quarterly compliance audits
- Documented and maintained configuration management inventories, credentials, and job templates for the production environment, implementing role-based access control for 25 engineers and reducing unauthorized configuration changes to zero while maintaining a complete audit trail required for SOX compliance reviews

## Monitoring & Incident Response

- Wrote automation scripts to monitor and auto-remediate instance health across the bank's production fleet, integrating with monitoring alarms to trigger self-healing workflows that resolved 85% of infrastructure incidents without human intervention and reduced mean time to recovery by 52%
- Configured monitoring dashboards and composite alarms for account management and transaction systems, setting up notification triggers that enabled the team to detect and respond to infrastructure anomalies 3x faster than the previous manual monitoring approach
- Led incident response for the SRE team using ticket-based runbooks and post-mortem workflows for Severity 1 outages, reducing mean time to detect from 18 minutes to 6 minutes and mean time to resolve from 45 minutes to 12 minutes across all production infrastructure incidents

## Scripting & Automation

- Developed scripts using serverless functions and scheduled events to automate regulatory reporting for the bank's transaction monitoring system, replacing a manual 8-hour monthly process with a fully automated pipeline that generated compliance-ready reports in under 20 minutes with 100% data accuracy
- Built automation tooling to manage identity roles and policies across the bank's multi-account organization, implementing least-privilege access controls for all team members and reducing identity-related security findings in quarterly security reports by 80%
- Resolved performance bottlenecks in payment gateway APIs by analyzing monitoring metrics and implementing auto-scaling policies for load balancer target groups, improving transaction throughput by 40% and reducing API response time from 800ms to 350ms during peak banking hours

## Compliance & Security

- Implemented nested infrastructure stacks to manage the bank's regulatory audit infrastructure, including logging, monitoring, and alerting components, reducing the time to spin up audit-compliant environments from 2 weeks to 1 day and supporting 4 concurrent regulatory reviews in a single fiscal year
- Maintained PCI-DSS and SOX compliance across all banking infrastructure by automating security baselines, access controls, and audit logging, passing two consecutive annual audits with zero corrective action items and maintaining continuous compliance for financial transaction processing systems handling $2B daily volume
