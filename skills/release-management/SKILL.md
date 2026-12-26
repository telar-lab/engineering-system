---
name: release-management
version: 1.0.1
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
