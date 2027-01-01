# Heliovault Cloud Ltd. — Access Control & Identity Policy

> **SYNTHETIC BENCHMARK DOCUMENT:** Heliovault Cloud Ltd. is a fictional company created for QuestionnaireBench v1.0. Do not cite as a real organization.

- **Company ID:** heliovault-cloud
- **Policy Code:** AC
- **Version:** 1.3
- **Effective Date:** 2026-10-15

---

## [AC-1.1] Least Privilege & Infrastructure-as-Code IAM

All GCP IAM bindings and Kubernetes RBAC roles are managed strictly via Terraform pull requests following least privilege. Manual console IAM edits trigger immediate drift alerts.

## [AC-1.2] Workforce MFA

Hardware security keys (YubiKey / FIDO2) are required for all employees accessing Google Workspace, GitHub, GCP, and Cloudflare. Password-only or SMS MFA logins are blocked.

## [AC-1.3] Customer SSO & Provisioning

SAML 2.0 SSO is available on Team and Enterprise plans; SCIM automated directory sync is available on Enterprise plans only. Free-tier users authenticate with email/password or GitHub/Google OAuth plus optional TOTP MFA.

## [AC-1.4] Password & API Token Security

Customer passwords require a minimum of 14 characters and are hashed with bcrypt (cost factor 12). Machine service tokens are scoped to specific environments and projects, support configurable TTLs, and are stored only as SHA-256 hashes.

## [AC-1.5] IP Allowlisting & Session Expiry

Enterprise workspaces can enforce CIDR IP allowlisting for both web UI and CLI/API access. Web sessions expire after 30 minutes of inactivity.

## [AC-1.6] Production Break-Glass Access

Direct SSH to production nodes is disabled. Emergency break-glass access to production GKE clusters requires dual approval from the CTO and an on-call lead, is logged to an immutable Slack/SIEM channel, and expires after 2 hours.

## [AC-1.7] Access Reviews

Privileged GCP and GitHub access is reviewed semi-annually (every 6 months) by the CTO and Head of Infrastructure Security.

## [AC-1.8] Employee Offboarding

Departing employees have Google Workspace, GitHub, and GCP access revoked within 4 hours of termination notice (and immediately for involuntary separations).

## [AC-1.9] Internal Secrets Hygiene

Internal engineering secrets are stored in an isolated internal Heliovault instance; automated GitHub secret scanning with push protection blocks commits containing credentials.

## [AC-1.10] Support Access Restriction

Heliovault support engineers cannot decrypt or read customer secret values under any circumstances; troubleshooting is restricted to non-sensitive metadata and logs.
