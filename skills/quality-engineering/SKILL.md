---
name: quality-engineering
version: 1.0.0
owner: Technical Lead / QA
---
# Quality Engineering
## Workflow
1. Derive tests from risks, requirements and critical user journeys.
2. Choose the lowest effective layer: unit, component, integration, contract, E2E.
3. Define deterministic fixtures, isolation, cleanup and stable assertions.
4. Test boundaries, invalid input, permissions, concurrency and recovery.
5. Run targeted tests, required suite, lint/typecheck/build and security checks as applicable.
6. Capture exact commit SHA, commands, results, environment and known gaps.
7. Triage defects by impact, likelihood, exposure and workaround.
8. Verify fixes and regression coverage before closure.
## Guardrails
Do not claim tests ran when they did not. Do not hide flaky tests or weaken assertions to get green CI. Mocks do not prove external integration. Production verification needs separate approval.
