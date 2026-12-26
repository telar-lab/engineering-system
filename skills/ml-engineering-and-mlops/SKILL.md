---
name: ml-engineering-and-mlops
description: "Use when developing, training, fine-tuning, deploying or operating custom machine-learning models, feature pipelines, model registries or model lifecycle automation."
version: 1.0.0
owner: ML Engineering Lead
reviewed: 2026-12-26
standards: "POL-07; POL-09; POL-12; NIST AI RMF; ISO/IEC 42001"
---
# ML Engineering & MLOps

## Scope
Own lifecycle engineering for custom or adapted machine-learning models. Simple consumption of a third-party AI API belongs to AI engineering unless custom training, model serving or lifecycle operations are required.

## Required inputs
- Business task, model role and failure impact.
- Data provenance, rights, consent, classification and retention.
- Dataset size/quality, labels, feature sources and leakage risks.
- Model candidates, compute/runtime constraints and cost ceiling.
- Evaluation criteria, deployment environment and operational owner.

## Decision framework
First test whether rules, search or an existing model/API solves the task more safely and economically. Do not train a model without a measurable baseline, legitimate data access and a maintenance owner.

## Workflow
1. Define task, users, operating context, baseline and failure taxonomy.
2. Establish data lineage, rights, minimization, quality, representativeness and labeling policy.
3. Split datasets by time/entity to prevent leakage; version immutable training/evaluation snapshots.
4. Define reproducible feature engineering and preprocessing contracts.
5. Compare simple baselines before complex models; document model and compute trade-offs.
6. Evaluate task quality, subgroup performance, robustness, calibration and safety on held-out data.
7. Track code, data, configuration, model artifact, environment and experiment lineage.
8. Package and serve models with schema validation, resource limits, authentication and rollback.
9. Monitor drift, quality proxies, latency, throughput, cost and data pipeline health.
10. Define retraining triggers, approval, validation, staged rollout and rollback; never auto-promote a model solely because training completed.
11. Retire stale models, datasets and features according to retention and reproducibility needs.

## Required outputs
Model card; data sheet/lineage; dataset and experiment registry; evaluation report; model artifact provenance; serving contract; monitoring and retraining plan; rollback evidence.

## Quality gates
No model is deployed without held-out evaluation, leakage review, reproducibility record, model owner, monitored serving path and rollback. Define acceptable performance and subgroup thresholds with the product/risk owner.

## Tooling and automation
Select experiment tracking, feature store, model registry, training and serving infrastructure by reproducibility, portability, security, scale and cost. Pin runtime and dependency versions.

## Metrics
Task quality, calibration/error distribution, subgroup performance, drift, model availability, inference latency/cost, retraining frequency and rollback rate.

## Failure modes
Watch for leakage, label bias, data rights gaps, training-serving skew, silent drift, unrepeatable runs, unsafe auto-retraining and unbounded inference cost.

## Guardrails
Do not use data without verified rights and approved purpose. High-impact or regulated decisions require qualified domain, privacy, legal and human oversight. No production model rollout or external compute spend without exact approval.

## Completion criteria
Model and data provenance are reproducible; independent evaluation supports the intended use; deployment is monitored and reversible; ownership, limits and retraining controls are documented.

## References and maintenance
Apply NIST AI RMF 1.0, NIST AI 600-1, ISO/IEC 42001, docs/09-ai-engineering.md, docs/07-security-privacy.md and the standards register. Re-review when model family, training data, deployment risk, jurisdiction or evaluation method changes.


For LLM/generative-AI threat enumeration, also consult the current OWASP GenAI LLM Top 10 2026 release (https://github.com/GenAI-Security-Project/GenAI-LLM-Top10). Treat it as awareness guidance and translate applicable risks into product-specific controls and tests; it is not a certification.
