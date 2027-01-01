# Veridian HealthOps Corp. — Information Security Policy

> **SYNTHETIC BENCHMARK DOCUMENT:** Veridian HealthOps Corp. is a fictional company created for QuestionnaireBench v1.0. Do not cite as a real organization.

- **Company ID:** veridian-healthops
- **Policy Code:** SEC
- **Version:** 4.1
- **Effective Date:** 2026-11-01

---

## [SEC-1.1] Security Governance & Compliance Committee

Veridian HealthOps Corp. maintains a dedicated Security & Privacy Committee chaired by the CISO and Chief Privacy Officer (CPO), meeting monthly and reporting quarterly to the Board of Directors.

## [SEC-1.2] Certifications & Healthcare Attestations

Veridian HealthOps maintains active SOC 2 Type II (all five Trust Services Criteria), ISO/IEC 27001:2022, ISO/IEC 27701:2019, and HITRUST CSF r2 certifications. Veridian executes HIPAA Business Associate Agreements (BAAs) with covered entities.

## [SEC-1.3] Encryption at Rest & PHI Isolation

All electronic Protected Health Information (ePHI) and patient personal data are encrypted at rest using FIPS 140-3 validated AES-256 encryption with dedicated per-region AWS KMS keys rotated annually and separate envelope keys per healthcare organization.

## [SEC-1.4] Encryption in Transit

All external API, HL7/FHIR integration, and internal service traffic is encrypted using TLS 1.3 (minimum TLS 1.2 with FIPS-approved ciphers for legacy EHR connectors). Unencrypted HTTP requests are strictly rejected.

## [SEC-1.5] Regional Cloud Deployment & Data Localization

Veridian operates isolated regional production stacks in AWS us-west-2 (North America), eu-west-1 (EEA/UK), and ap-south-1 Mumbai (India). Patient records remain strictly within the customer contracted geographic region.

## [SEC-1.6] Network Defense & Intrusion Detection

Production VPCs enforce private subnets for all databases, zero public SSH/RDP exposure, AWS WAF, and continuous host-based and network Intrusion Detection Systems (IDS).

## [SEC-1.7] Endpoint Hardening & DLP

All corporate endpoints run CrowdStrike EDR, full-disk encryption, MDM enforcement, USB mass-storage blocking, and Data Loss Prevention (DLP) rules preventing export of ePHI to personal cloud drives or email.

## [SEC-1.8] Audit Logging & 6-Year Retention

In alignment with HIPAA documentation and audit requirements, all access to patient records, clinical scheduling changes, authentication events, and administrative actions are logged to an immutable SIEM and retained for 6 years.

## [SEC-1.9] Workforce Security & HIPAA Training

All employees complete mandatory HIPAA, GDPR, DPDP Act, and cybersecurity training at hire and annually, plus bi-monthly phishing simulations. Background checks and OIG exclusion screening are required for all personnel with access to healthcare environments.

## [SEC-1.10] Physical Security

Production systems run exclusively in AWS data centers. Veridian corporate offices enforce badge-controlled access, visitor sign-in logs with escort requirements, and clean-desk policies; no ePHI is stored on physical paper or local office servers.

## [SEC-1.11] AI Governance & Clinical Data

Veridian offers optional AI scheduling assistance using isolated enterprise model endpoints with zero-data-retention agreements. Patient ePHI is never used to train external or shared foundation models without explicit written opt-in and de-identification under HIPAA Safe Harbor.

## [SEC-1.12] Cryptographic Media Sanitization

Decommissioned corporate laptops and storage media are sanitized in accordance with NIST SP 800-88 Rev. 1 Purge/Destroy standards with certificates of destruction retained for 6 years.
