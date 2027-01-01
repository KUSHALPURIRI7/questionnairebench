# Kestrel Logistics Systems — Vendor Risk, SDLC & Change Management Policy

> **SYNTHETIC BENCHMARK DOCUMENT:** Kestrel Logistics Systems is a fictional company created for QuestionnaireBench v1.0. Do not cite as a real organization.

- **Company ID:** kestrel-logistics
- **Policy Code:** VRM
- **Version:** 1.8
- **Effective Date:** 2026-08-01

---

## [VRM-1.1] Peer Code Review

All application and firmware updates require peer code review and automated build checks in Azure DevOps prior to merge.

## [VRM-1.2] Security Scanning

Automated dependency scanning (SCA) and SAST run in CI pipelines; external infrastructure vulnerability scans are executed quarterly.

## [VRM-1.3] Vulnerability Patching SLAs

Critical vulnerabilities are remediated within 7 days, High vulnerabilities within 30 days, and Medium vulnerabilities within 90 days.

## [VRM-1.4] Annual Penetration Test

An independent external penetration test covering the web portal, REST APIs, and sample IoT gateway firmware is performed annually.

## [VRM-1.5] Vulnerability Reporting

External researchers can report vulnerabilities to security@kestrellogistics.example; Kestrel does not run a paid bug bounty program.

## [VRM-1.6] Change Control

Production releases follow scheduled weekly release windows with documented change tickets and tested rollback scripts; emergency fixes require Head of Engineering approval.

## [VRM-1.7] Vendor Risk Assessment

Critical suppliers and subprocessors undergo security questionnaire and ISO 27001/SOC 2 review at onboarding and every 12 months thereafter.

## [VRM-1.8] Firmware Signing

All over-the-air (OTA) firmware updates pushed to fleet IoT gateways are cryptographically signed and verified by the device bootloader before installation.

## [VRM-1.9] Asset Management

Cloud subscriptions, corporate devices, and deployed IoT gateway serials are tracked in an asset inventory reviewed quarterly.

## [VRM-1.10] SBOM Availability

Kestrel generates internal SBOMs for IoT gateway firmware releases; cloud SaaS SBOMs are not currently generated.
