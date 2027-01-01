# Heliovault Cloud Ltd. — Information Security Policy

> **SYNTHETIC BENCHMARK DOCUMENT:** Heliovault Cloud Ltd. is a fictional company created for QuestionnaireBench v1.0. Do not cite as a real organization.

- **Company ID:** heliovault-cloud
- **Policy Code:** SEC
- **Version:** 1.4
- **Effective Date:** 2026-10-15

---

## [SEC-1.1] Security Ownership & Policy Review

The CTO serves as the executive owner of Heliovault Cloud security program, supported by the Head of Infrastructure Security. Security policies are reviewed annually.

## [SEC-1.2] Compliance Certifications Status

Heliovault Cloud holds a SOC 2 Type I report (Security criteria only) completed in August 2026 and is currently in its SOC 2 Type II observation window. Heliovault Cloud is not ISO 27001 certified and does not hold PCI-DSS or FedRAMP authorizations.

## [SEC-1.3] Zero-Knowledge Envelope Encryption at Rest

Customer secrets stored in Heliovault are encrypted using AES-256-GCM envelope encryption with per-workspace Data Encryption Keys (DEKs) wrapped by Cloud KMS Key Encryption Keys (KEKs). KEKs rotate every 180 days; Enterprise customers may optionally enable Bring-Your-Own-Key (BYOK) via GCP Cloud KMS or AWS KMS.

## [SEC-1.4] Encryption in Transit & mTLS

All external API and dashboard traffic requires TLS 1.3 exclusively (TLS 1.2 and older are rejected). Internal microservice-to-microservice traffic inside Kubernetes uses mutual TLS (mTLS) with short-lived SPIFFE certificates rotated every 24 hours.

## [SEC-1.5] Cloud Architecture & Environment Isolation

Production services run on Google Cloud Platform (GCP) in us-central1 using Google Kubernetes Engine (GKE) Autopilot. Production and staging reside in separate GCP projects; customer production secrets are never copied into development or staging environments.

## [SEC-1.6] Edge Protection & DDoS

All public endpoints sit behind Cloudflare Enterprise WAF and L3/L4/L7 DDoS protection with strict API rate limiting per organization token.

## [SEC-1.7] Workstation & Endpoint Controls

All company-issued MacOS and Linux laptops enforce full-disk encryption, MDM enrollment, automatic screen lock after 5 minutes, and automated OS updates. Personal BYOD devices are prohibited from accessing production GCP consoles or Git repositories.

## [SEC-1.8] Audit Logging & Retention Tiers

Every secret read, write, rotation, and IAM change generates a structured audit log. Audit logs are retained for 30 days on the Free plan, 90 days on the Team plan, and 365 days on the Enterprise plan, with SIEM streaming (Datadog/Splunk/S3) available on Enterprise only.

## [SEC-1.9] Data Residency Limitations

All Heliovault Cloud production data is currently hosted exclusively in the United States (GCP us-central1). EU-only data residency is not currently available.

## [SEC-1.10] Security Training & Screening

All employees complete security onboarding training and annual refreshers. Background checks are conducted for engineering and infrastructure hires; formal phishing simulations are not currently run.

## [SEC-1.11] Physical Security

Heliovault Cloud is a fully remote company with no physical corporate offices or self-managed server rooms; all compute and storage run in GCP data centers.

## [SEC-1.12] Model Training & Telemetry

Heliovault Cloud does not run AI features over customer vault contents and never uses customer secrets or metadata to train machine learning models.
