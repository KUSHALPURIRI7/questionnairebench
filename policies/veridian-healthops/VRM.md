# Veridian HealthOps Corp. — Vendor Risk, SDLC & Change Management Policy

> **SYNTHETIC BENCHMARK DOCUMENT:** Veridian HealthOps Corp. is a fictional company created for QuestionnaireBench v1.0. Do not cite as a real organization.

- **Company ID:** veridian-healthops
- **Policy Code:** VRM
- **Version:** 3.1
- **Effective Date:** 2026-11-01

---

## [VRM-1.1] Secure SDLC & Segregation of Duties

Development, testing, and production deployment duties are strictly segregated. Code authors cannot approve their own pull requests or deploy directly to production without automated CI/CD gates.

## [VRM-1.2] Application Security Testing

CI/CD pipelines enforce SAST, SCA, Infrastructure-as-Code scanning, secret detection, and Dynamic Application Security Testing (DAST) in staging prior to every production release.

## [VRM-1.3] Vulnerability Remediation SLAs

Authenticated scans run daily on container images and weekly on cloud hosts. Patching SLAs: Critical within 24 hours, High within 7 days, Medium within 30 days, Low within 90 days.

## [VRM-1.4] Penetration Testing Frequency

Independent third-party penetration testing (covering web, mobile, FHIR APIs, and cloud configuration) is conducted semi-annually (twice per year). Attestation letters are shared with customers under NDA.

## [VRM-1.5] Vulnerability Disclosure Program

Veridian maintains a public Coordinated Vulnerability Disclosure program via security.txt with a 24-hour acknowledgement target. Veridian does not operate a public paid bug bounty program due to strict ePHI testing boundaries.

## [VRM-1.6] Change Management & Emergency Patches

All production changes require a linked change ticket, automated test pass, and CAB or engineering lead approval. Emergency security patches follow an expedited approval path with post-implementation review within 24 hours.

## [VRM-1.7] Tiered Third-Party Risk Management

Vendors are classified into Tier 1 (ePHI/production access), Tier 2 (internal confidential data), and Tier 3 (low risk). Tier 1 vendors require annual SOC 2 Type II or HITRUST verification, BAA execution, and penetration test review.

## [VRM-1.8] SBOM & Supply Chain Integrity

SPDX SBOMs are generated for every production build, container images are cryptographically signed using Sigstore Cosign, and only signed images may run in production clusters.

## [VRM-1.9] Secure Coding Training

All software engineers complete annual OWASP Top 10 and secure healthcare API coding training.

## [VRM-1.10] Asset & CMDB Management

All hardware, cloud assets, and software components are tracked in a real-time CMDB audited monthly.
