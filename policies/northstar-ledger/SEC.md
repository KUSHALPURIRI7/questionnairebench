# Northstar Ledger Inc. — Information Security Policy

> **SYNTHETIC BENCHMARK DOCUMENT:** Northstar Ledger Inc. is a fictional company created for QuestionnaireBench v1.0. Do not cite as a real organization.

- **Company ID:** northstar-ledger
- **Policy Code:** SEC
- **Version:** 3.2
- **Effective Date:** 2026-09-01

---

## [SEC-1.1] Governance & Security Leadership

Northstar Ledger Inc. maintains a formal Information Security Management System (ISMS) overseen by the Chief Information Security Officer (CISO). Security policies are reviewed and approved by executive leadership at least annually and after any material architectural or regulatory change.

## [SEC-1.2] Independent Certifications & Audits

Northstar Ledger maintains an active SOC 2 Type II attestation covering Security, Availability, and Confidentiality Trust Services Criteria, as well as ISO/IEC 27001:2022 certification. External surveillance audits are conducted annually by an accredited independent assessor, and reports are made available to customers under NDA.

## [SEC-1.3] Encryption at Rest

All customer production data, database volumes, object storage buckets, and automated backups are encrypted at rest using AES-256 via AWS Key Management Service (KMS) with customer-isolated key hierarchies. Cryptographic keys are automatically rotated every 90 days.

## [SEC-1.4] Encryption in Transit

All external client-to-service and internal service-to-service network communications are encrypted in transit using TLS 1.3 (with TLS 1.2 permitted only for legacy webhook integrations using AEAD cipher suites). Weak protocols including SSLv3, TLS 1.0, and TLS 1.1 are disabled at the load balancer.

## [SEC-1.5] Network Segmentation & Cloud Architecture

Production workloads run exclusively in AWS across us-east-1 and eu-central-1 inside isolated Virtual Private Clouds (VPCs). Production, staging, and development environments are logically separated into distinct AWS accounts with no shared IAM roles or production data replication into non-production environments.

## [SEC-1.6] Firewall, WAF & DDoS Protection

All public ingress endpoints are protected by a managed Web Application Firewall (WAF) enforcing OWASP Core Rule Set protections and automated rate limiting. Volumetric and protocol-layer DDoS mitigation is enabled continuously at the edge.

## [SEC-1.7] Endpoint Security & Device Management

All corporate laptops and workstations are enrolled in centralized Mobile Device Management (MDM) enforcing full-disk encryption (FileVault or BitLocker), automatic screen lock after 5 minutes of inactivity, endpoint detection and response (EDR) agents, and mandatory OS security patching within 14 days.

## [SEC-1.8] Security Logging & SIEM Monitoring

Authentication events, privileged administrative actions, API access logs, and infrastructure changes are streamed in real time to a centralized SIEM. Security logs are stored in immutable, append-only storage for 365 days and monitored 24/7 by automated alerting rules.

## [SEC-1.9] Data Residency & Multi-Tenant Isolation

Enterprise customers may select either US (us-east-1) or EU (eu-central-1) data residency at provisioning. Tenant isolation is enforced at the database layer using strict tenant_id row-level security policies and per-tenant encryption contexts.

## [SEC-1.10] Security Awareness Training & Background Checks

All employees and contractors complete mandatory security and privacy awareness training during onboarding and annually thereafter, with phishing simulations conducted quarterly. Pre-employment criminal and employment-history background checks are completed for all full-time hires where permitted by local law.

## [SEC-1.11] Physical Data Center Security

Northstar Ledger does not operate on-premises or company-owned data centers; all production infrastructure is hosted in AWS facilities whose physical access controls, biometric entry, and CCTV monitoring are verified through AWS SOC 2 and ISO 27001 reports.

## [SEC-1.12] AI & Customer Data Training Prohibition

Northstar Ledger does not use customer accounting, payroll, or financial data to train or fine-tune foundation or third-party machine learning models.
