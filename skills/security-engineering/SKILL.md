---
name: security-engineering
version: 1.0.1
description: "Use for threat modeling, security reviews, privacy/data-flow assessment, authorization, dependency/supply-chain risk, vulnerability remediation or secure design."
owner: Technical Lead / Security Owner
standards: "POL-07; POL-08"
reviewed: 2026-12-26
---
# Security Engineering
## Required inputs
- Authorized assessment scope
- assets and data classifications
- architecture/data-flow information
- identities and trust boundaries
- applicable contracts and security requirements.


## Workflow
1. Identify assets, actors, trust boundaries, entry points and abuse cases.
2. Classify data and map collection, processing, storage, sharing and deletion.
3. Apply least privilege, secure defaults, server-side authorization and secret management.
4. Review injection, XSS, CSRF, SSRF, access control, dependency and supply-chain risks.
5. Threat-model sensitive flows: auth, payment, uploads, admin, tenant isolation and AI tools.
6. Define logging, alerting, incident response and vulnerability remediation.
7. Verify fixes with tests/evidence; record residual risk and owner.

## Required outputs
Asset and trust-boundary map; threat scenarios; control assessment; findings and remediation evidence; residual-risk record with named human owner.


## Guardrails
 Do not test systems outside authorized scope. Never disclose secrets. Agents cannot accept risk, approve exceptions or declare legal compliance.

## Completion criteria
Assets, trust boundaries, threat scenarios, applicable controls, findings, remediation evidence and residual risks are documented with an accountable human risk owner. No out-of-scope testing or autonomous risk acceptance occurs.
