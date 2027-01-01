# Heliovault Cloud Ltd. — Incident Response & Business Continuity Policy

> **SYNTHETIC BENCHMARK DOCUMENT:** Heliovault Cloud Ltd. is a fictional company created for QuestionnaireBench v1.0. Do not cite as a real organization.

- **Company ID:** heliovault-cloud
- **Policy Code:** IR
- **Version:** 1.2
- **Effective Date:** 2026-10-15

---

## [IR-1.1] Incident Response & On-Call Rotation

Heliovault Cloud maintains a documented Incident Response Plan and a 24/7 engineering on-call rotation via PagerDuty. Critical security alerts have a 30-minute acknowledgement target.

## [IR-1.2] Customer Breach Notification

In the event of a confirmed security breach affecting customer data or vault integrity, Heliovault Cloud notifies affected customers within 48 hours of confirmation via email and status page advisories.

## [IR-1.3] IRP Testing Frequency

Incident response tabletop exercises are conducted annually by the engineering leadership and on-call team.

## [IR-1.4] Backup & Point-in-Time Recovery

Cloud SQL production databases have automated daily encrypted snapshots retained for 35 days plus 7-day continuous point-in-time recovery (PITR) logs replicated across multiple GCP zones in us-central1.

## [IR-1.5] RTO & RPO Targets

Heliovault Cloud targets an RTO of 2 hours and an RPO of 5 minutes for the core secrets retrieval API.

## [IR-1.6] Backup Restoration Testing

Automated restore verification tests run monthly against an isolated recovery GCP project.

## [IR-1.7] Post-Mortem Process

Every Sev-1 security or availability incident produces an internal post-mortem within 72 hours and a customer-facing incident summary within 5 business days.

## [IR-1.8] High Availability & Uptime

The secrets delivery API runs across 3 availability zones in us-central1 with a 99.9% uptime SLA for Enterprise customers. Multi-region active-active failover is not currently implemented.

## [IR-1.9] Log Preservation During Incidents

Upon declaring a security incident, relevant Cloud Audit Logs and GKE telemetry are exported to a locked forensic Cloud Storage bucket retained for at least 1 year.

## [IR-1.10] External Communications

Only the CEO or CTO is authorized to issue public or regulatory statements regarding a confirmed security incident.
