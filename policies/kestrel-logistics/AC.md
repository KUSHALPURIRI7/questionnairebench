# Kestrel Logistics Systems — Access Control & Identity Policy

> **SYNTHETIC BENCHMARK DOCUMENT:** Kestrel Logistics Systems is a fictional company created for QuestionnaireBench v1.0. Do not cite as a real organization.

- **Company ID:** kestrel-logistics
- **Policy Code:** AC
- **Version:** 2.0
- **Effective Date:** 2026-08-01

---

## [AC-1.1] Role-Based Access Control

Platform and Azure infrastructure access follows Role-Based Access Control (RBAC) through Microsoft Entra ID with manager approval required for elevated roles.

## [AC-1.2] Multi-Factor Authentication

MFA via Microsoft Authenticator or FIDO2 security keys is mandatory for all Kestrel employees. Customer accounts support optional TOTP MFA on Standard plans and enforced MFA/SSO on Enterprise plans.

## [AC-1.3] Customer SSO Support

Kestrel supports SAML 2.0 Single Sign-On (Microsoft Entra ID, Okta) on Enterprise plans. SCIM automated provisioning is not currently supported.

## [AC-1.4] Password Policy

Local customer passwords must be at least 10 characters long, include mixed character classes, and are stored using PBKDF2-SHA256. Five consecutive failed login attempts trigger a 15-minute lockout.

## [AC-1.5] Session Timeout & IP Allowlisting

Web portal sessions expire after 8 hours of inactivity. Enterprise accounts may configure static IP allowlists for API access.

## [AC-1.6] Privileged Identity Management

Production Azure administrative access uses Microsoft Entra Privileged Identity Management (PIM) with time-bound activation up to 8 hours and justification logging.

## [AC-1.7] Access Reviews

Privileged production and database access is reviewed semi-annually (every 6 months) by system owners.

## [AC-1.8] Offboarding Controls

User accounts in Entra ID are disabled within 24 hours of voluntary departure and within 1 hour of involuntary termination.

## [AC-1.9] Secrets & Certificate Management

Application secrets and IoT signing CAs are stored in Azure Key Vault with automated expiry alerts 30 days prior to expiration.

## [AC-1.10] Support Access

Customer support engineers have read-only access to diagnostic telemetry metadata by default; write or manifest-level access requires a logged customer support ticket.
