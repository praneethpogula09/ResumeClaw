# Story Points Bank — C1: Bank of America (Java/Backend Focus)

Domain: Banking / Financial Services
Role: Senior Software Engineer
Period: Jun 2024 – Jan 2026
Location: Charlotte, North Carolina, USA (Remote)
Key Metrics: $2B daily transactions, 99.99% uptime, 12 microservices, 3 AWS regions, API response 350ms, 40% throughput improvement, 500+ concurrent API consumers

---

## Backend Services & API Development

- Developed and maintained backend microservices for the core banking payment gateway that processed over $2B in daily financial transactions across 3 regions, implementing request validation, transaction routing, and response handling logic that maintained 99.99% uptime during peak banking hours
- Built RESTful API endpoints for the account management platform that served 500+ concurrent internal and external consumers, implementing pagination, filtering, and caching strategies that reduced API response time from 800ms to 350ms and improved transaction throughput by 40%
- Designed and implemented the fraud detection scoring service that evaluated real-time transaction patterns against historical data models, processing each transaction within 200ms SLA and flagging suspicious activity for the compliance team with a 95% detection accuracy rate
- Developed backend automation services for regulatory reporting that replaced a manual 8-hour monthly process, building data extraction, transformation, and report generation modules that produced compliance-ready outputs in under 20 minutes with 100% data accuracy
- Created backend services for identity and access management across the bank's multi-account organization, implementing role-based authorization logic that enforced least-privilege access controls and reduced security findings in quarterly reports by 80%
- Built self-healing service monitoring modules that integrated with cloud monitoring to detect and auto-remediate application health issues, resolving 85% of service incidents without human intervention and reducing mean time to recovery by 52%

## Database & Data Access Layer

- Designed and implemented the data access layer for account management and transaction history services using relational database clusters with multi-availability-zone deployments, achieving RPO of 15 minutes and RTO of 30 minutes for all database recovery scenarios
- Built database connection pooling and query optimization modules for the payment processing backend, implementing prepared statements, batch inserts, and read replica routing that handled $2B daily transaction volume with sub-50ms query response times
- Developed state management services using object storage and distributed locking for shared banking infrastructure, preventing concurrent data modifications across 8 team members and eliminating corruption incidents that had previously caused 3 major production outages annually
- Created monitoring dashboards and alerting services for account management and transaction database systems, building health check endpoints and anomaly detection logic that enabled the team to respond to database issues 3x faster than manual monitoring

## Messaging & Event Processing

- Implemented event-driven messaging services for real-time transaction alerts and payment notification routing across the banking platform, building consumer and producer modules that processed millions of transaction events daily with guaranteed delivery and zero message loss
- Developed asynchronous processing services for compliance audit event streams, building consumer groups that parsed, validated, and stored audit trail events from multiple banking applications with end-to-end processing latency under 500ms

## Application Security & Compliance

- Built server-side security modules for PCI-DSS and SOX compliance, implementing encryption-at-rest, audit logging, and input validation across all payment processing endpoints, passing two consecutive annual audits with zero corrective action items
- Developed configuration validation services that ran pre-deployment checks on application settings for the fraud detection platform, catching 95% of misconfigurations before production and reducing system downtime by 70% year-over-year
- Implemented service-to-service authentication and authorization for financial data flows across 3 regions, achieving full compliance with Federal Reserve network isolation requirements during a major regulatory audit

## Testing & Quality

- Built comprehensive unit and integration test suites for payment gateway microservices, achieving 90%+ code coverage and implementing contract testing between services that prevented API breaking changes from reaching production
- Led incident response and post-mortem analysis for Severity 1 production outages, reducing mean time to detect from 18 minutes to 6 minutes and mean time to resolve from 45 minutes to 12 minutes across all production incidents

## Deployment & Release Management

- Managed release coordination for quarterly compliance software deployments across 6 application teams and 3 environments, maintaining a zero-defect production deployment rate across 18 consecutive quarterly release cycles
- Migrated legacy application deployment processes from manual runbooks to automated CI/CD pipelines, converting 120 manually deployed services within 6 months and reducing deployment errors by 95%
- Configured multi-environment release orchestration for the fraud detection platform, ensuring zero-downtime deployments across 5 regions and maintaining 99.99% uptime during critical transaction processing windows
