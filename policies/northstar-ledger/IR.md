# Northstar Ledger Inc. — Incident Response & Business Continuity Policy

> **SYNTHETIC BENCHMARK DOCUMENT:** Northstar Ledger Inc. is a fictional company created for QuestionnaireBench v1.0. Do not cite as a real organization.

- **Company ID:** northstar-ledger
- **Policy Code:** IR
- **Version:** 2.5
- **Effective Date:** 2026-09-01

---

## [IR-1.1] Incident Response Plan & Triage SLAs

Northstar Ledger maintains a documented Incident Response Plan (IRP) covering preparation, detection, containment, eradication, recovery, and post-incident review. Severity-1 security incidents are acknowledged within 15 minutes and assigned an Incident Commander 24/7.

## [IR-1.2] Customer Breach Notification SLA

Northstar Ledger notifies affected customers without undue delay and no later than 24 hours after confirming a Personal Data Breach or unauthorized access to customer production data, including initial scope, indicators, and containment actions.

## [IR-1.3] Regulatory Breach Reporting

Where legally required under GDPR Article 33 or India DPDP Act Section 8(6), Northstar Ledger coordinates with customers (and reports directly where acting as a Controller/Data Fiduciary) within 72 hours of becoming aware of a notifiable breach.

## [IR-1.4] Tabletop Exercises & IRP Testing

The Incident Response Plan is tested through cross-functional tabletop exercises at least semi-annually (twice per year), incorporating ransomware, credential compromise, and supply-chain scenarios.

## [IR-1.5] Forensic Evidence Preservation

During any Severity-1 or Severity-2 incident, affected cloud instances are snapshotted and logs are exported to a write-once forensic bucket with SHA-256 chain-of-custody hashes before remediation.

## [IR-1.6] Backup Strategy & Encryption

Production relational databases perform continuous point-in-time recovery (PITR) with automated daily encrypted snapshots replicated across geographically distinct AWS availability zones and a secondary region within the same residency boundary. Backups are immutable via Object Lock for 30 days.

## [IR-1.7] Recovery Time & Recovery Point Objectives (RTO / RPO)

Northstar Ledger maintains a Recovery Time Objective (RTO) of 4 hours and a Recovery Point Objective (RPO) of 15 minutes for core production accounting and payroll services.

## [IR-1.8] Disaster Recovery Testing

Automated backup restoration checks run weekly, and a full Disaster Recovery failover drill is executed and documented annually with results reviewed by engineering leadership.

## [IR-1.9] Post-Incident Root Cause Analysis

Within 5 business days of closing any Severity-1 or customer-impacting incident, Northstar Ledger publishes a blameless Root Cause Analysis (RCA) detailing timeline, root cause, and tracked preventive action items.

## [IR-1.10] Service Status & High Availability

Core application tiers run active-active across at least 3 AWS Availability Zones targeting 99.95% monthly uptime, with real-time service health published on a public status page.
