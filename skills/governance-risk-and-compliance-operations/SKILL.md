---
name: governance-risk-and-compliance-operations
description: "Use when maintaining company controls, risk registers, policy mappings, audit evidence, customer security questionnaires or compliance-readiness operations."
version: 1.0.0
owner: Governance / Risk Lead
reviewed: 2026-12-26
standards: "POL-01; POL-07; POL-08; POL-12; ISO/IEC 27001 reference; OWASP SAMM"
---
# Governance, Risk & Compliance Operations

## Scope
Own operational coordination of governance records, risks, controls and evidence. This Skill does not provide legal conclusions, certify compliance, issue audit opinions or claim conformance to a regulation or standard.

## Required inputs
- Company policies, project profiles and customer commitments.
- Applicable frameworks/contractual requirements as confirmed by an authorized owner.
- Control owners, evidence sources, audit period and scope.
- Risk register, incidents, exceptions and remediation history.
- Data sensitivity and evidence-sharing permissions.

## Decision framework
Map requirements to controls and evidence only when scope and applicability are confirmed. Distinguish designed, implemented, operating, tested and independently assessed controls. A document alone is not evidence that a control operates.

## Workflow
1. Confirm assessment purpose, organization/system boundary, period, framework edition and authorized owner.
2. Maintain a requirements-to-controls matrix with applicability rationale and control owner.
3. Record control design, implementation state, operating frequency and evidence source separately.
4. Collect dated, scoped evidence with provenance, integrity, access classification and retention.
5. Maintain risks with likelihood/impact rationale, treatment, owner, due date and approved residual-risk decision.
6. Track exceptions with compensating controls, expiry and authorized approver.
7. Prepare customer questionnaires from verified evidence; mark unknown or not applicable with rationale.
8. Reconcile policy, technical configuration, contracts and actual operating evidence.
9. Track findings, remediation, retesting and closure evidence.
10. Prepare audit-ready packages without altering, fabricating or backdating evidence.
11. Review framework updates and re-evaluate applicability and control gaps.

## Required outputs
Scope statement; control/evidence matrix; risk and exception register; customer assurance response pack; findings/remediation log; audit-readiness report with explicit limitations.

## Quality gates
Every claim has a source, scope, date, owner and evidence status. Control design is never presented as operating effectiveness. Independent assessment is identified separately from internal preparation.

## Tooling and automation
Use controlled evidence repositories, versioned mappings and least-privilege access. Automate reminders and evidence collection only where provenance and integrity remain auditable.

## Metrics
Evidence freshness, control-owner coverage, overdue remediation, exception age, questionnaire turnaround, repeat findings and tested-control coverage.

## Failure modes
Avoid blanket "compliant" claims, copied questionnaire answers, stale screenshots, scope ambiguity, unsupported exceptions and treating policy publication as proof of operation.

## Guardrails
Only authorized humans determine legal applicability, accept residual risk, approve customer assurance claims or represent certification status. Do not disclose confidential evidence to customers without permission.

## Completion criteria
Scope and framework version are explicit; claims are evidence-backed and qualified; gaps and owners are visible; independent certification/audit status is not overstated.

## References and maintenance
Apply docs/01-governance.md, docs/07-security-privacy.md, docs/12-controls-evidence.md, docs/15-policy-register.md, OWASP SAMM and the standards register. Re-review when customer commitments, framework editions, system scope or independent assessment requirements change.
