---
title: Security Overview
source: /security/overview.md
type: Guide
tags: security, encryption, soc 2, iso 27001, sso
---
# Security Overview

Security is built into every layer of Lumina. This page summarises the controls we operate; the full security whitepaper is available to customers under NDA.

## Certifications and compliance

Lumina is SOC 2 Type II audited annually by an independent auditor and certified to ISO 27001:2022. We are GDPR and UK GDPR compliant, and we offer a Business Associate Agreement (BAA) for HIPAA workloads on the Enterprise plan. We are not PCI DSS certified because card data is handled entirely by Stripe.

## Encryption

All data is encrypted in transit using TLS 1.2 or higher and at rest using AES-256. Encryption keys are managed in AWS KMS and rotated annually. Enterprise customers can bring their own key (BYOK) so that revoking the key makes their workspace data unreadable.

## Access control

Access to production systems is restricted to authorised engineers, requires hardware security keys and is logged. Customer content is never accessed by Lumina staff unless the customer grants temporary support access, which expires automatically after 72 hours. Within a workspace, roles are Owner, Admin, Agent and Viewer.

## Single sign-on and two-factor authentication

Lumina supports SAML 2.0 single sign-on with Okta, Microsoft Entra ID (Azure AD), Google Workspace and OneLogin, plus SCIM user provisioning. SSO and SCIM are available on the Business and Enterprise plans. Two-factor authentication with an authenticator app is available to every user on every plan, and admins can make it mandatory.

## Application security

Every code change is peer reviewed and scanned with static analysis and dependency scanning. External penetration tests are carried out twice a year and the summary letter is shared with customers on request. We run a public bug bounty programme; security issues can be reported to security@lumina.app.

## AI safety controls

The Lumina AI agent only answers from the knowledge sources that a workspace admin has connected. Answers include citations to the documents used, and when no relevant source is found the agent says it does not know and offers a hand-off to a human. Prompt-injection attempts in customer messages are detected and logged.

## Business continuity

Databases are replicated across availability zones with point-in-time recovery. Our recovery point objective (RPO) is 15 minutes and our recovery time objective (RTO) is 4 hours. Disaster-recovery failover is tested every quarter.
