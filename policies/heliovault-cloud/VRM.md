# Heliovault Cloud Ltd. — Vendor Risk, SDLC & Change Management Policy

> **SYNTHETIC BENCHMARK DOCUMENT:** Heliovault Cloud Ltd. is a fictional company created for QuestionnaireBench v1.0. Do not cite as a real organization.

- **Company ID:** heliovault-cloud
- **Policy Code:** VRM
- **Version:** 1.1
- **Effective Date:** 2026-10-15

---

## [VRM-1.1] Code Review & Branch Protection

All production code and Terraform infrastructure changes require signed commits, passing CI checks, and approval from at least one senior engineer other than the author.

## [VRM-1.2] CI/CD Security Scanning

GitHub Actions pipelines run Semgrep SAST, Dependabot/Trivy dependency and container scanning, and Gitleaks secret scanning on every pull request.

## [VRM-1.3] Vulnerability Patching SLAs

Critical vulnerabilities (CVSS >= 9.0) are remediated within 48 hours, High vulnerabilities within 14 days, and Medium vulnerabilities within 45 days.

## [VRM-1.4] Penetration Testing

Heliovault Cloud commissions an independent third-party penetration test annually covering its API, cryptographic implementation, and web console. The most recent test was completed in September 2026 with zero unresolved critical or high findings.

## [VRM-1.5] Bug Bounty & Coordinated Disclosure

Heliovault Cloud operates a public Coordinated Vulnerability Disclosure policy via security.txt and a private paid bug bounty program on HackerOne.

## [VRM-1.6] Production Deployments

Deployments are fully automated via GitOps (ArgoCD) with immutable container digests and instant rollback capabilities; developers cannot manually deploy containers from laptops.

## [VRM-1.7] Vendor Risk Review

New SaaS vendors handling customer or source-code data require CTO security review (checking SOC 2 report and DPA availability) prior to procurement, with annual re-review of critical infrastructure vendors.

## [VRM-1.8] Open-Source Dependency Policy

Only actively maintained open-source dependencies under permissive licenses (MIT, Apache-2.0, BSD) are permitted in production services; GPL/AGPL libraries are blocked in CI.

## [VRM-1.9] SBOM Generation

Heliovault Cloud does not currently publish customer-facing SBOMs, though internal container vulnerability inventories are maintained via Trivy.

## [VRM-1.10] Infrastructure Asset Tracking

Because all production infrastructure is provisioned via Terraform, GCP Asset Inventory serves as the single source of truth for cloud assets.
