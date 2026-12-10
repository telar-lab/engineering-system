# Engineering Metrics & Continuous Improvement

**نسخه:** Draft v1.0 — Ready for Owner Review

## Principles
First define and baseline; then set targets. No metric is an individual productivity score. Every metric states time range, source, coverage and limitations.

## Delivery performance
- Change Lead Time.
- Deployment Frequency.
- Change Failure Rate.
- Failed Deployment Recovery Time.
- Deployment Rework Rate.

DORA metrics reflect throughput and instability. Interpret trends at service level, not as individual quotas. [DORA guide](https://dora.dev/guides/dora-metrics/).

## Quality and operations
Escaped defects، reopen rate، flaky test rate، critical-path coverage، incident severity/recurrence، SLO attainment where meaningful، restore-test success وdependency exposure.

## Client delivery
On-time acceptance، scope change rate، onboarding time، support load، response/resolution separately، cost variance وmargin from actual finance data.

## AI
Task success on versioned evaluation set، unsupported claims، tool success/unauthorized-action prevention، retrieval relevance/citation، cost per task/customer، latency، fallback وhuman override.

## Improvement loop
Baseline → identify bottleneck → choose 1–2 measurable changes → assign owner → review after period → keep/revise hypothesis. Do not manipulate metrics to improve appearance.

## Anti-patterns
Lines of code/commit counts as productivity؛ suppressing incidents؛ closing issues without evidence؛ increasing deploy frequency at cost of stability؛ coverage percentage without critical behavior؛ DORA target without product context.
