# Story Points Bank — C1: Bank of America (Data Engineering Focus)

Domain: Banking / Financial Services
Role: Senior Data Engineer
Period: Jun 2024 – Jan 2026
Location: Charlotte, North Carolina, USA (Remote)
Key Metrics: $2B daily transactions, 99.99% pipeline uptime, 12 data environments, 3 AWS regions, RPO 15 min, RTO 30 min, 85% auto-remediation rate

---

## ETL & Data Pipelines

- Designed and built ETL pipelines for the bank's transaction monitoring system that ingested, transformed, and loaded financial transaction data from multiple source systems, replacing a manual 8-hour monthly regulatory reporting process with an automated pipeline that generated compliance-ready reports in under 20 minutes with 100% data accuracy
- Developed data extraction and transformation workflows for the payment gateway that processed over $2B in daily financial transactions, implementing data validation rules, deduplication logic, and schema enforcement that maintained 99.99% data quality during peak banking hours
- Built automated data quality monitoring pipelines that checked transaction data integrity across the bank's production data stores, integrating with alerting systems to trigger self-healing workflows that resolved 85% of data pipeline incidents without human intervention and reduced mean time to recovery by 52%
- Created data transformation modules for the fraud detection platform that processed real-time transaction streams against historical patterns, delivering enriched data to downstream analytics services across 5 regions with zero-downtime during critical processing windows handling $2B daily volume

## Data Warehousing & Storage

- Designed and implemented the data storage layer for account management and transaction history, building data models on relational database clusters with multi-availability-zone deployments and automated snapshot policies that achieved RPO of 15 minutes and RTO of 30 minutes for all data recovery scenarios
- Built data partitioning and archival strategies for the payment processing data warehouse, implementing time-based partitioning, compression, and lifecycle policies that managed petabyte-scale transaction data while maintaining sub-50ms query response times for recent records
- Developed data state management using distributed storage and locking mechanisms for shared data infrastructure, preventing concurrent pipeline modifications across 8 team members and eliminating data corruption incidents that had previously caused 3 major pipeline outages annually
- Created data catalog and metadata management processes for the banking data platform, documenting data lineage, schema evolution, and access controls for 12 production data environments with 100% documentation coverage

## Real-Time Streaming & Event Processing

- Implemented real-time data streaming pipelines for transaction alert processing and payment notification routing, building data consumer and producer modules that ingested millions of transaction events daily with guaranteed delivery and zero data loss
- Developed event-driven data processing workflows for compliance audit streams, building data consumers that parsed, validated, and stored audit trail events from multiple banking source systems with end-to-end processing latency under 500ms

## Data Governance & Compliance

- Built data governance frameworks for PCI-DSS and SOX compliance, implementing data encryption-at-rest, data access audit logging, and data masking across all financial data stores, passing two consecutive annual audits with zero corrective action items
- Developed data access control policies across the bank's multi-account organization, implementing least-privilege data access patterns for all team members and reducing data access security findings in quarterly reports by 80%
- Implemented data lineage tracking and audit infrastructure for regulatory requirements, including data logging, monitoring, and alerting components, reducing the time to spin up audit-compliant data environments from 2 weeks to 1 day and supporting 4 concurrent regulatory reviews
- Managed data flow network segmentation across 3 regions, implementing data routing controls that achieved full compliance with Federal Reserve data isolation requirements during a major regulatory audit

## Data Pipeline Orchestration & Automation

- Designed and maintained automated data pipeline deployment workflows across dev, staging, and production environments, reducing data pipeline release cycle time from 6 hours to 45 minutes and enabling the team to ship 3x more pipeline updates per sprint
- Built data pipeline infrastructure-as-code configurations for the core banking data platform, defining reusable modules for data compute, storage, and networking that cut new data environment setup time from 3 days to 4 hours across 12 production data environments
- Migrated legacy batch data processing from manual scripts to orchestrated data pipelines, converting 120 manually maintained data jobs within 6 months and reducing data processing errors by 95%

## Data Monitoring & Incident Response

- Built data quality dashboards and composite alerts for account and transaction data systems, setting up notifications that enabled the data team to detect and respond to data anomalies 3x faster than the previous manual monitoring approach
- Led data pipeline incident response using runbooks and post-mortem workflows for Severity 1 data outages, reducing mean time to detect data issues from 18 minutes to 6 minutes and mean time to resolve from 45 minutes to 12 minutes
- Managed quarterly data pipeline release schedules, coordinating data deployments across 6 application teams and 3 environments while maintaining a zero-defect production data deployment rate across 18 consecutive quarterly release cycles
