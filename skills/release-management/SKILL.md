---
name: release-management
version: 1.0.2
description: "Use when preparing, approving, executing or reviewing a release, rollout, rollback, deployment readiness, release notes or handoff."
owner: Technical Lead + Authorized System Owner
standards: "POL-06"
reviewed: 2026-12-26
---
# Release Management
## Required inputs
- Release scope and owner
- exact source SHA/version
- target environment
- acceptance and check results
- review status
- operational, monitoring and rollback details
- required approvals.


## Workflow
1. Confirm release scope, target environment, version/SHA and release owner.
2. Verify acceptance criteria, review independence, CI and required tests.
3. Review security, migrations, dependencies, configuration and operational readiness.
4. Confirm monitoring, backup/restore, rollback and incident contact.
5. Obtain explicit approvals for the exact target/environment/version/action.
6. Execute only authorized steps; record operator, time and evidence.
7. Verify smoke tests, key journeys, logs and health.
8. Communicate outcome, known issues and rollback decision; close with evidence.

## Required outputs
Release record; exact source/version and target; test/review/approval evidence; rollout and rollback plan; post-release verification and known limitations.


## Guardrails
 A green build is not release approval. Never infer approval from a previous release. Do not publish, deploy, migrate data, send real messages or payments without current explicit authorization.

## Completion criteria
A release record identifies exact source SHA/version, target, checks, review, approvals, operational readiness, rollback and post-release evidence. If authorization or evidence is missing, report BLOCKED / NOT READY and do not execute the external action.


## Release strategy
- Define release unit, versioning, compatibility, target environments, rollout strategy and release owner.
- Verify the exact source SHA and immutable build artifact; prefer promotion of the same artifact rather than rebuilding differently per environment.
- Review functional acceptance, security, accessibility, performance, data migration, backup/restore, monitoring, support and documentation gates.
- Prepare release notes, customer impact, feature flags, staged rollout, rollback and post-release verification.
- Treat readiness as a recommendation, not authorization to deploy or publish.

## Required artifacts
Release manifest; exact source/artifact digests; check and review evidence; change summary; migration/compatibility plan; rollout/rollback runbook; release notes; post-release verification.

## Quality gates
All mandatory checks pass on the exact candidate. Blocking defects are resolved or formally dispositioned by authorized owner. Artifact provenance is recorded. Rollback and operational ownership are credible. External/public/production release has exact approval.

## Failure modes
Avoid releasing from a moving branch, assuming a green build means acceptance, untested migrations, missing customer communication approval, mutable artifacts and rollback plans that cannot restore data.

## Metrics
Change failure rate, deployment frequency, change lead time, recovery time, rollback frequency, release defect escape and post-release verification completion.

## References and maintenance
Apply docs/06-release-operations.md, docs/18, docs/19, docs/23, POL-19, POL-20 and software-supply-chain-assurance. Review after release incidents, platform changes or new contractual release obligations.

## Tooling and verification
Use CI checks, artifact registries, provenance/signature verification, deployment controls, feature flags and release dashboards supported by the actual target platform. Pin artifact digests and capture post-release health; do not assume a deployment UI status proves user-facing success.
