# Northstar Ledger Inc. — Access Control & Identity Policy

> **SYNTHETIC BENCHMARK DOCUMENT:** Northstar Ledger Inc. is a fictional company created for QuestionnaireBench v1.0. Do not cite as a real organization.

- **Company ID:** northstar-ledger
- **Policy Code:** AC
- **Version:** 2.8
- **Effective Date:** 2026-09-01

---

## [AC-1.1] Role-Based Access Control & Least Privilege

Access to all production systems, customer support consoles, and internal repositories follows Role-Based Access Control (RBAC) and the principle of least privilege. Default access is deny-all until a manager-approved ticket grants a scoped role.

## [AC-1.2] Multi-Factor Authentication (MFA)

Phishing-resistant MFA (FIDO2/WebAuthn hardware keys or platform authenticators) is mandatory for all workforce access to identity providers, cloud consoles, source code repositories, and VPN gateways. SMS-based OTP is prohibited for workforce accounts.

## [AC-1.3] Customer Single Sign-On (SSO) & SCIM

Northstar Ledger supports SAML 2.0 and OpenID Connect (OIDC) Single Sign-On for all Business and Enterprise plans, along with SCIM 2.0 automated user provisioning and deprovisioning. Starter-tier customers authenticate via email/password with optional TOTP MFA.

## [AC-1.4] Password Standards

Where local passwords are used by customer accounts, passwords must be at least 12 characters long, screened against known breached-password lists, and stored using Argon2id with per-user cryptographic salts. Account lockout triggers for 15 minutes after 5 consecutive failed attempts.

## [AC-1.5] Session Management

Customer web sessions automatically expire after 60 minutes of inactivity or 12 hours maximum lifetime. Administrative production console sessions require re-authentication after 15 minutes of inactivity.

## [AC-1.6] Privileged Access & Just-In-Time Elevation

Standing administrative privileges to production databases are prohibited. Engineers must request Just-In-Time (JIT) elevated access through an audited workflow requiring peer approval, with credentials expiring automatically after 4 hours.

## [AC-1.7] Periodic Access Reviews

Quarterly access reviews are performed for all production infrastructure, cloud IAM roles, and customer-data tools. Unverified or unused privileges are revoked within 5 business days of review completion.

## [AC-1.8] Offboarding & Access Revocation

Upon employee termination or role change, SSO and VPN access are revoked immediately (and no later than 2 hours for involuntary terminations). Active session tokens and API keys issued to the user are invalidated automatically.

## [AC-1.9] Secrets Management

Production API keys, database credentials, and signing certificates are stored exclusively in AWS Secrets Manager. Hardcoding secrets in source code is prohibited and enforced via automated pre-commit and CI secret scanning.

## [AC-1.10] Customer Support Access to Tenant Data

Support personnel cannot view customer tenant records without an explicit, time-bound support grant enabled by a customer workspace administrator. Every support access session is recorded in the customer-visible audit log.
