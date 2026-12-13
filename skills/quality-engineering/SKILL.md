---
name: quality-engineering
description: "Use for risk-based verification, tests, regression checks, accessibility checks, browser validation, visual regression, defect triage and release-quality evidence. Invoke visual-design-qa for changes with material visual impact."
version: 1.1.0
owner: Technical Lead / QA
reviewed: 2026-12-13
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
