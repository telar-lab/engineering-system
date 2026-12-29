---
name: security-engineering
version: 1.0.3
description: "Use for threat modeling, security reviews, privacy/data-flow assessment, authorization, dependency/supply-chain risk, vulnerability remediation or secure design."
owner: Technical Lead / Security Owner
standards: "POL-07; POL-08"
reviewed: 2026-12-27
---
# Security Engineering

## Scope
Own product/application security architecture, threat modeling, secure engineering controls, vulnerability triage and authorized security verification. `software-supply-chain-assurance` owns the dedicated dependency inventory, SBOM, build provenance, artifact signing and release-integrity evidence; coordinate shared risks without duplicating ownership.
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
4. Review injection, XSS, CSRF, SSRF, access control and application security risks; route SBOM/provenance/signing controls to software-supply-chain-assurance.
5. Threat-model sensitive flows: auth, payment, uploads, admin, tenant isolation and AI tools.
6. Define logging, alerting, incident response and vulnerability remediation.
7. Verify fixes with tests/evidence; record residual risk and owner.

## Required outputs
Asset and trust-boundary map; threat scenarios; control assessment; findings and remediation evidence; residual-risk record with named human owner.


## Guardrails
 Do not test systems outside authorized scope. Never disclose secrets. Agents cannot accept risk, approve exceptions or declare legal compliance.

## Completion criteria
Assets, trust boundaries, threat scenarios, applicable controls, findings, remediation evidence and residual risks are documented with an accountable human risk owner. No out-of-scope testing or autonomous risk acceptance occurs.


## Threat-modeling method
Use a structured method appropriate to system complexity (e.g. data-flow and trust-boundary analysis, STRIDE-style threat enumeration or abuse-case analysis). Identify assets, actors, entry points, privileged operations, external dependencies and security assumptions. Threat models must be updated when flows or trust boundaries change.

## Secure engineering controls
- Define identity lifecycle, session/token handling, MFA where applicable, authorization policy and object-level checks.
- Apply secure input handling, output encoding, parameterized queries, safe file upload/download, SSRF protections and CSRF controls where applicable.
- Protect secrets with approved secret storage, scoped identities, rotation ownership and leakage detection.
- Harden configuration, headers, transport, cryptography and error handling using supported current platform guidance.
- Review dependencies, CI permissions, build artifacts and release provenance with software-supply-chain-assurance.
- Define vulnerability intake, severity triage, remediation deadlines, disclosure and incident handoff.

## Verification artifacts
Threat model; security requirements; authorization matrix; abuse-case tests; dependency findings; security test report; vulnerability/remediation log; approved exception record and retest evidence.

## Quality gates
No critical/high finding remains unresolved without explicit authorized risk-owner disposition. Security checks cover authentication, authorization, tenant isolation, data exposure, injection, file handling, secrets, dependency and build pipeline risks as applicable. Penetration testing is conducted only by authorized testers within a defined scope.

## Failure modes
Watch for IDOR/BOLA, privilege escalation, tenant crossover, SSRF, XSS, injection, insecure direct file access, secret leakage, weak recovery flows, unsafe deserialization, vulnerable dependencies and overbroad service credentials.

## Metrics
Critical/high vulnerability age, remediation SLA, repeat finding rate, security test coverage of critical flows, secret exposure incidents, dependency risk and time from disclosure to mitigation.

## References and maintenance
Apply docs/07-security-privacy.md, docs/08-incident-vulnerability.md, NIST SSDF SP 800-218 v1.1, OWASP ASVS 5.0.0 and OWASP SAMM. Track drafts/retired references separately. Re-review after new threat intelligence, major architecture changes, incidents or security-standard updates.

## Tooling and verification
Use authorized SAST, DAST, SCA, secret scanning, container/IaC scanning, threat-modeling and penetration-testing tools according to scope. Verify scanner coverage and false negatives; only authorized security testers may probe systems, and tools do not replace expert review.


For LLM/generative-AI threat enumeration, also consult the current OWASP GenAI LLM Top 10 2026 release (https://github.com/GenAI-Security-Project/GenAI-LLM-Top10). Treat it as awareness guidance and translate applicable risks into product-specific controls and tests; it is not a certification.
