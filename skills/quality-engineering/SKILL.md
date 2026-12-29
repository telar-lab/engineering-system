---
name: quality-engineering
description: "Use for risk-based verification, tests, regression checks, accessibility checks, browser validation, visual regression, defect triage and release-quality evidence. Invoke visual-design-qa for changes with material visual impact."
version: 1.1.1
owner: Technical Lead / QA
reviewed: 2026-12-26
standards: "POL-05; POL-15"
---
# Quality Engineering

## Required inputs
- Observable acceptance criteria
- risk classification
- critical user journeys
- repository/test stack and exact target SHA
- environment and required evidence.

## Workflow
1. Derive verification from requirements, risk classification, acceptance criteria and critical user journeys.
2. Inspect the existing test stack and choose the lowest effective layer: unit, component, integration, contract, E2E or manual.
3. Define deterministic fixtures, isolation, cleanup and stable assertions.
4. Test boundaries, invalid input, permissions, concurrency, error handling and recovery.
5. For user-facing changes, include responsive/browser checks, keyboard/accessibility checks and visual-design-qa evidence as applicable.
6. Run targeted tests, required suites, lint, typecheck, build and security checks supported by the project.
7. Capture exact commit SHA, commands, results, environment, artifacts and known gaps.
8. Triage defects by impact, likelihood, exposure and workaround; verify fixes and regression coverage before closure.
9. Report PASS / FAIL / BLOCKED / NOT RUN distinctly; never infer a pass from missing logs or an unallocated CI runner.

## Guardrails
Do not claim tests ran when they did not. Do not hide flaky tests or weaken assertions to get green CI. Mocks do not prove external integration. Production verification needs separate approval. A green build does not prove visual fidelity, usability or accessibility.

## Completion criteria
Acceptance criteria and risk-based checks are mapped to evidence on the exact commit. Each check is reported as PASS, FAIL, BLOCKED or NOT RUN; defects, limitations and retest outcomes are recorded. Missing CI logs never count as a pass.


## Risk-based verification strategy
- Derive test depth from user harm, financial/data impact, security exposure, change size, reversibility and failure detectability.
- Map each requirement and critical journey to one or more verification methods and an evidence owner.
- Select test layers to minimize cost while preserving confidence; avoid duplicating the same assertion at every layer.
- Include negative, boundary, abuse, accessibility, performance, compatibility, migration and recovery tests when risk requires them.

## Test design and release evidence
Maintain a test strategy, requirement-to-test traceability, environment matrix, test-data policy, defect register, coverage gaps and exact-SHA result record. Use software-test-automation for automation architecture; use visual-design-qa for approved visual comparisons.

## Quality gates
Critical requirements have explicit acceptance criteria and evidence. High-risk changes include security and privacy verification, authorization-negative tests and rollback/recovery checks. Test results are tied to the exact source SHA and environment. Flaky or skipped tests are visible and dispositioned. Missing logs, unallocated runners and incomplete evidence are BLOCKED/NOT RUN, never PASS.

## Defect management
Classify defects by severity, likelihood, exposure, user impact, data integrity, exploitability and workaround. Record reproduction, affected versions, root cause, fix, regression test and retest evidence. Escalate recurring defect patterns into architecture or process improvements.

## Failure modes
Avoid equating line coverage with quality, relying only on happy paths, using production data in fixtures, asserting implementation details, suppressing flakes, treating mocks as provider verification or allowing a green build to override failed acceptance criteria.

## Metrics
Defect escape rate, critical journey coverage, flaky-test rate, test feedback time, release-blocking defect age, regression recurrence, escaped security/accessibility issues and verification cost by risk tier.

## References and maintenance
Apply docs/05-quality.md, docs/12-controls-evidence.md, docs/23-risk-classification-and-lifecycle-gates.md, ISO/IEC 25010:2023, OWASP ASVS 5.0.0 where relevant and the current Skill test-automation guide. Review after incidents, escaped defects, major test-stack changes or changes in risk.

## Tooling and verification
Select test frameworks, browser/device automation, security scanners, accessibility tools and test management based on risk, maintainability and CI compatibility. Pin versions where reproducibility matters and preserve logs/artifacts without sensitive data.
