# Veridian HealthOps Corp. — Access Control & Identity Policy

> **SYNTHETIC BENCHMARK DOCUMENT:** Veridian HealthOps Corp. is a fictional company created for QuestionnaireBench v1.0. Do not cite as a real organization.

- **Company ID:** veridian-healthops
- **Policy Code:** AC
- **Version:** 3.6
- **Effective Date:** 2026-11-01

---

## [AC-1.1] Clinical RBAC & Minimum Necessary Standard

Access to patient records enforces granular Role-Based Access Control (RBAC) aligned with the HIPAA Minimum Necessary Standard, separating clinical staff, billing administrators, and platform engineers.

## [AC-1.2] Mandatory MFA

MFA is mandatory for 100% of Veridian workforce accounts (hardware FIDO2 keys) and is enforced by default for all healthcare organization administrator and clinician accounts.

## [AC-1.3] Enterprise SSO & Directory Sync

Veridian supports SAML 2.0, OIDC, and SMART on FHIR authentication, plus SCIM 2.0 automated provisioning across all customer tiers.

## [AC-1.4] Password Complexity & Lockout

Local passwords must be at least 12 characters with complexity checks, checked against compromised password feeds, hashed with Argon2id, and locked for 30 minutes after 5 failed login attempts.

## [AC-1.5] Strict Session Timeouts

Clinical web and tablet sessions automatically lock and expire after 15 minutes of inactivity to prevent unauthorized viewing at shared hospital workstations.

## [AC-1.6] Break-Glass Emergency Access

Emergency break-glass access to production clinical environments requires dual approval, automatically alerts the CISO and Privacy Officer in real time, records full terminal session video, and expires within 2 hours.

## [AC-1.7] Quarterly Access Certification

All workforce access to production AWS accounts, EHR integration pipelines, and support tools is certified quarterly; stale accounts inactive for 30 days are automatically disabled.

## [AC-1.8] Immediate Offboarding

Upon employee separation, all identity provider, VPN, and clinical support credentials are revoked within 1 hour.

## [AC-1.9] Customer Tenant Support Isolation

Veridian support staff cannot access live patient ePHI unless a healthcare organization explicitly grants a time-limited support session (maximum 4 hours), which is logged and visible in the customer HIPAA audit trail.

## [AC-1.10] Service Account & API Key Rotation

All internal service accounts use short-lived IAM roles rather than static keys. Customer EHR integration keys must rotate at least every 90 days.
