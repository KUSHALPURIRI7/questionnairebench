# Kestrel Logistics Systems — Information Security Policy

> **SYNTHETIC BENCHMARK DOCUMENT:** Kestrel Logistics Systems is a fictional company created for QuestionnaireBench v1.0. Do not cite as a real organization.

- **Company ID:** kestrel-logistics
- **Policy Code:** SEC
- **Version:** 2.1
- **Effective Date:** 2026-08-01

---

## [SEC-1.1] Security Management & Policy Cadence

Kestrel Logistics Systems operates an Information Security Management System led by the Head of Information Security. Policies are reviewed and re-approved annually.

## [SEC-1.2] Certifications & Audit Scope

Kestrel Logistics Systems is certified to ISO/IEC 27001:2022 for its cloud fleet-management platform. Kestrel does not currently maintain a SOC 2 Type II report or PCI-DSS certification.

## [SEC-1.3] Encryption at Rest

All customer fleet telemetry, shipment manifests, and database backups stored in Microsoft Azure are encrypted at rest using AES-256 via Azure Key Vault platform-managed keys. Customer-managed keys (BYOK) are not currently supported.

## [SEC-1.4] Encryption in Transit & IoT Telemetry Security

Web and REST API traffic uses TLS 1.2 or TLS 1.3. Fleet IoT gateways authenticate to Azure IoT Hub using unique per-device X.509 certificates over mutual TLS (mTLS).

## [SEC-1.5] Cloud & Environment Separation

Production workloads run in Microsoft Azure (West Europe and East US). Development and QA environments reside in separate Azure subscriptions; anonymized synthetic telemetry is used for testing rather than live customer data.

## [SEC-1.6] Network Security & Segmentation

Azure Front Door WAF and Azure DDoS Protection Standard safeguard public APIs. IoT ingestion pipelines are isolated in dedicated Virtual Networks (VNets) with private endpoints to storage and databases.

## [SEC-1.7] Corporate Endpoint Controls

Corporate Windows and MacOS laptops are managed via Microsoft Intune with BitLocker/FileVault disk encryption, Microsoft Defender for Endpoint, and 10-minute idle screen lock.

## [SEC-1.8] Security Logging & Retention

Platform access, Azure activity logs, and security alerts are aggregated in Microsoft Sentinel and retained for 180 days.

## [SEC-1.9] Data Residency

European customers are provisioned in Azure West Europe and Americas customers in Azure East US; cross-region telemetry aggregation occurs only when explicitly enabled by multi-region fleet operators.

## [SEC-1.10] Security Awareness & Background Checks

Employees complete annual cybersecurity awareness training. Pre-employment reference and identity verification checks are performed; criminal background checks are conducted only for infrastructure administrators where permitted by local law.

## [SEC-1.11] Physical & Warehouse Gateway Security

Cloud servers are hosted in Microsoft Azure data centers. Physical fleet gateways installed in customer vehicles are tamper-evident and store zero historical trip data locally once transmitted.

## [SEC-1.12] AI Route Optimization & Data Use

Kestrel uses aggregated, anonymized road-speed and transit-time statistics to improve route-optimization models; identifiable customer shipment manifests and driver personal data are excluded from shared model training.
