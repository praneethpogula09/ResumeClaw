# Story Points Bank — C3: lululemon (DevOps/SRE Focus)

Domain: Retail / E-commerce
Role: Sr. DevOps Engineer
Period: Aug 2022 – Jan 2023
Location: Texas, USA (Remote)
Key Metrics: 2.5M+ daily active users, 85K concurrent users, 400K+ daily transactions, $95K annual cost savings, 80+ EC2 instances, 48 deployments/month, 99.97% CDN uptime

---

## Infrastructure & Cloud

- Built infrastructure configurations for the e-commerce storefront on cloud, managing content delivery distributions, auto-scaling groups, and load balancer target groups that supported 2.5M+ daily active users during peak retail seasons, reducing infrastructure provisioning time for new regional deployments from 5 days to 6 hours
- Maintained infrastructure modules for static asset storage and CDN layer, implementing cache invalidation automation and origin failover that improved global page load times by 35% and maintained 99.97% content delivery uptime across North America and Europe during the holiday retail season
- Managed infrastructure for the order management and payment transaction systems on relational databases, configuring multi-availability-zone deployments and read replicas that supported 400K+ daily purchase transactions with database query response times under 50ms during Black Friday and Cyber Monday peak events

## CI/CD & Automation

- Implemented CI/CD pipelines for shopping cart and order management microservices, automating build, test, and blue-green deployment workflows that achieved zero-downtime releases and cut deployment time from 90 minutes to 15 minutes across all production regions
- Set up CI/CD workflows for product catalog and inventory management APIs, integrating automated tests and deployment gates that reduced production defect rates by 72% and enabled the engineering team to deploy updates 5x per week without impacting the online shopping experience

## Configuration Management & Server Hardening

- Configured playbooks to manage the storefront application server fleet, automating web server configuration, SSL certificate renewals, and application dependency updates across 80+ instances, reducing configuration management overhead by 60% and eliminating 4 production incidents caused by configuration drift
- Used configuration roles to automate patch management and OS hardening for retail infrastructure servers, maintaining consistent security baselines across all instances and completing monthly patch cycles in 4 hours versus the previous 3-day manual process, achieving 100% patch compliance before the annual PCI-DSS audit

## Scripting & Automation

- Developed automation scripts integrated with auto-scaling APIs to dynamically adjust compute capacity during flash sale events, pre-scaling storefront infrastructure by 300% ahead of major sale days and handling peak loads of 85,000 concurrent users without performance degradation or checkout failures
- Wrote scripts to automate cloud cost optimization workflows, identifying idle compute instances, unattached storage volumes, and over-provisioned databases, and implementing rightsizing recommendations that saved $95K annually in cloud infrastructure costs across all retail environments

## Project Management & Tracking

- Tracked infrastructure release tasks and defect resolution in the project tracking system for the DevOps team, coordinating deployment schedules across 4 engineering squads and enabling the team to complete 48 production deployments per month with a 98.5% success rate and no major retail service outages
