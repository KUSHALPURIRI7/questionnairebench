# Kestrel Logistics Systems — Incident Response & Business Continuity Policy

> **SYNTHETIC BENCHMARK DOCUMENT:** Kestrel Logistics Systems is a fictional company created for QuestionnaireBench v1.0. Do not cite as a real organization.

- **Company ID:** kestrel-logistics
- **Policy Code:** IR
- **Version:** 1.9
- **Effective Date:** 2026-08-01

---

## [IR-1.1] Incident Response Plan

Kestrel maintains a documented Incident Response Plan covering cloud infrastructure and IoT fleet compromise scenarios. Critical incidents are triaged within 1 hour during 24/7 on-call coverage.

## [IR-1.2] Breach Notification Timeline

Kestrel notifies affected customers without undue delay and within 72 hours of confirming a personal data breach or unauthorized disclosure of customer fleet data.

## [IR-1.3] IRP Testing

Incident response tabletop exercises are conducted annually.

## [IR-1.4] Backup Policy

Production Azure SQL and telemetry databases are backed up daily with AES-256 encryption and geo-redundant storage (GRS), retained for 14 days.

## [IR-1.5] RTO & RPO Objectives

Kestrel maintains a Recovery Time Objective (RTO) of 8 hours and a Recovery Point Objective (RPO) of 1 hour for core dispatch and tracking services.

## [IR-1.6] Backup & DR Testing

Backup restoration tests are performed quarterly, and a disaster recovery failover exercise is executed annually.

## [IR-1.7] Availability SLA

Kestrel targets 99.5% monthly uptime on Standard plans and 99.9% monthly uptime on Enterprise plans.

## [IR-1.8] Post-Incident Reviews

Post-incident reports summarizing root cause and remediation steps are provided to affected Enterprise customers within 10 business days.

## [IR-1.9] IoT Fleet Compromise Containment

If a vehicle gateway certificate is suspected compromised, Kestrel can revoke the individual device X.509 certificate in Azure IoT Hub within 15 minutes without disrupting the rest of the customer fleet.

## [IR-1.10] Business Continuity

Kestrel Business Continuity Plan covers cloud region failover, remote workforce continuity, and critical supplier contingencies, reviewed annually.
