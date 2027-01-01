# Northstar Ledger Inc. — Vendor Risk, SDLC & Change Management Policy

> **SYNTHETIC BENCHMARK DOCUMENT:** Northstar Ledger Inc. is a fictional company created for QuestionnaireBench v1.0. Do not cite as a real organization.

- **Company ID:** northstar-ledger
- **Policy Code:** VRM
- **Version:** 2.4
- **Effective Date:** 2026-09-01

---

## [VRM-1.1] Secure SDLC & Peer Code Review

All production code changes require pull requests with mandatory peer review by at least one qualified engineer who is not the author, and direct pushes to main branches are blocked at the repository level.

## [VRM-1.2] Automated Security Testing in CI/CD

Every build pipeline runs Static Application Security Testing (SAST), Software Composition Analysis (SCA) for third-party dependencies, container image scanning, and secret detection. Builds with critical vulnerabilities are automatically blocked from deployment.

## [VRM-1.3] Vulnerability Management & Patching SLAs

Authenticated vulnerability scans run weekly across all cloud infrastructure and container registries. Remediation SLAs are: Critical (CVSS >= 9.0) within 24 hours, High (7.0-8.9) within 7 days, Medium (4.0-6.9) within 30 days, and Low within 90 days.

## [VRM-1.4] Third-Party Penetration Testing

An independent CREST-accredited security firm conducts a comprehensive gray-box web application and API penetration test at least annually and after major architectural releases. Executive summary letters are shared with customers upon request.

## [VRM-1.5] Vulnerability Disclosure & Bug Bounty

Northstar Ledger maintains a public security.txt vulnerability disclosure policy (security@northstarledger.example) with a 48-hour initial acknowledgement SLA. Northstar Ledger does not currently operate a public paid bug bounty program.

## [VRM-1.6] Change Management & Rollback Controls

All production deployments follow automated CI/CD pipelines with canary rollouts, documented change tickets, and automated rollback triggers if error rates exceed defined thresholds.

## [VRM-1.7] Third-Party Vendor Security Assessment

All vendors processing customer data or integrating with production systems undergo a pre-onboarding security and privacy review (evaluating SOC 2/ISO 27001 reports, encryption, and breach SLAs) and are re-assessed annually.

## [VRM-1.8] Vendor Contractual Safeguards

Contracts with critical and high-risk subprocessors must include data protection terms, confidentiality clauses, minimum security controls, and a maximum 48-hour security incident notification requirement.

## [VRM-1.9] Software Bill of Materials (SBOM)

Northstar Ledger generates CycloneDX Software Bill of Materials (SBOM) artifacts automatically on every production release and retains them for 24 months to enable rapid zero-day impact analysis.

## [VRM-1.10] Asset Inventory

All cloud resources, endpoints, and SaaS applications are tracked in an automated asset inventory reconciled daily against AWS Organizations and MDM records.
