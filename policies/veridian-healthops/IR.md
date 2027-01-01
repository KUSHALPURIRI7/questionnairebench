# Veridian HealthOps Corp. — Incident Response & Business Continuity Policy

> **SYNTHETIC BENCHMARK DOCUMENT:** Veridian HealthOps Corp. is a fictional company created for QuestionnaireBench v1.0. Do not cite as a real organization.

- **Company ID:** veridian-healthops
- **Policy Code:** IR
- **Version:** 3.3
- **Effective Date:** 2026-11-01

---

## [IR-1.1] 24/7 Security Operations & Incident Response

Veridian operates a 24/7 Security Operations Center (SOC) with a formal Incident Response Plan. Severity-1 incidents involving potential ePHI exposure are triaged within 15 minutes.

## [IR-1.2] Breach Notification SLAs (HIPAA, GDPR, DPDP)

Veridian notifies affected healthcare customers within 24 hours of confirming a security incident involving unauthorized access to ePHI or personal data, and supports regulatory notifications within 72 hours (GDPR Art. 33 / DPDP Act Sec. 8(6)) and HIPAA Breach Notification Rule timelines.

## [IR-1.3] Semi-Annual Tabletop & Ransomware Drills

Veridian runs semi-annual incident response tabletop exercises, including dedicated healthcare ransomware containment and EHR downtime scenarios.

## [IR-1.4] Immutable Backups & Air-Gapped Vaulting

Production databases are backed up continuously (PITR) plus daily encrypted snapshots copied to a logically air-gapped AWS Backup Vault with Object Lock enabled for 90 days.

## [IR-1.5] RTO & RPO Commitments

Veridian commits to an RTO of 1 hour and an RPO of 5 minutes for Tier-1 clinical scheduling and patient notification services.

## [IR-1.6] Disaster Recovery Drills

Full regional disaster recovery failover and backup restoration tests are conducted semi-annually with documented recovery timings.

## [IR-1.7] Multi-AZ High Availability

All regional production stacks operate active-active across 3 AWS Availability Zones with a 99.99% uptime SLA for Enterprise health systems.

## [IR-1.8] Forensic Preservation & Legal Hold

Affected infrastructure snapshots, memory dumps, and audit trails are preserved in write-once legal-hold storage with documented chain of custody.

## [IR-1.9] Post-Incident Corrective Action

Formal Root Cause Analysis (RCA) reports are delivered to affected customers within 5 business days, and corrective action items are tracked to closure by the Security & Privacy Committee.

## [IR-1.10] Business Continuity Plan (BCP)

Veridian maintains an enterprise Business Continuity Plan reviewed annually to guarantee continuity of critical clinical operations during regional outages, vendor failures, or workforce disruptions.
