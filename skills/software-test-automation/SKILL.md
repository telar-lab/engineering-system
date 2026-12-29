---
name: software-test-automation
description: "Use when designing or implementing automated unit, component, integration, contract, end-to-end, visual, accessibility or regression test systems and CI test feedback."
version: 1.0.0
owner: Test Automation / Quality Engineering Lead
reviewed: 2026-12-26
standards: "POL-05; POL-15; NIST SSDF SP 800-218"
---
# Software Test Automation

## Scope
Own automation architecture and reliable automated verification. Quality engineering owns the overall quality strategy, risk model and release acceptance; this Skill owns test-system design and maintainability.

## Required inputs
- Requirements, acceptance criteria, risk classification and critical journeys.
- Repository, language/runtime, build system and existing tests.
- Exact target SHA, supported environments and CI policy.
- Test data sensitivity, external dependencies and execution budget.
- Defect history and current test reliability.

## Decision framework
Select the lowest test layer that provides meaningful confidence. Use unit tests for isolated logic, component tests for UI behavior, integration/contract tests for boundaries, E2E for critical journeys and visual tests for approved visual baselines. Do not maximize test count at the expense of signal quality.

## Workflow
1. Map requirements and risks to test layers, owners and expected evidence.
2. Inspect existing conventions and identify gaps before introducing a framework.
3. Design deterministic fixtures, factories, synthetic data and environment isolation.
4. Implement unit/component tests with clear behavior-focused assertions.
5. Add API, schema and provider contract tests; use sandbox or controlled fakes for external systems.
6. Automate critical user journeys with stable selectors, accessible queries and explicit state setup.
7. Add visual regression only with approved, versioned baselines and controlled rendering conditions.
8. Control flaky tests through root-cause analysis; never hide flakiness with broad retries or silent skips.
9. Integrate parallelism, sharding, caching and test selection without compromising isolation or evidence.
10. Capture artifacts, logs, screenshots and failure diagnostics while redacting sensitive data.
11. Track coverage as a diagnostic; prioritize uncovered critical behavior and mutation/contract quality over a vanity percentage.
12. Re-run affected suites on exact candidate SHA and record environment/tool versions.

## Required outputs
Test architecture; test-to-requirement map; reusable fixtures; automated suites; CI integration; flake register; test data policy; diagnostic artifact links and exact-SHA report.

## Quality gates
Tests are deterministic, isolated, readable, maintainable and meaningful. Critical business rules and failure paths have coverage. External effects are sandboxed or mocked. A green test suite cannot replace acceptance, security or production-readiness evidence.

## Tooling and automation
Choose test runners, browser automation, API clients, visual diff and coverage tools based on ecosystem support, accessibility, CI compatibility and maintenance burden. Pin tool/browser versions where reproducibility requires it.

## Metrics
Critical requirement coverage, defect escape rate, flaky-test rate, suite duration, failure diagnosis time, test maintenance effort and confidence by risk tier.

## Failure modes
Watch for tests that assert implementation details, shared mutable fixtures, time-dependent behavior, real customer messages/payments, broad snapshots and tests that pass while critical requirements remain untested.

## Guardrails
Never run destructive or load-intensive tests against production without explicit authorization. Do not use real customer data or trigger real payments/messages in tests. Follow POL-19 for CI execution.

## Completion criteria
Test architecture and evidence map exist; critical suites run reliably on the exact candidate SHA in the permitted CI environment; failures are actionable and no critical tests are silently skipped.

## References and maintenance
Apply docs/05-quality.md, docs/12-controls-evidence.md, docs/23-risk-classification-and-lifecycle-gates.md, POL-19, NIST SSDF SP 800-218 v1.1 and WCAG 2.2 where relevant. Re-review after test framework, browser, CI policy or risk-profile changes.
