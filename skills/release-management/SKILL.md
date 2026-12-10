---
name: release-management
version: 1.0.0
owner: Technical Lead + Authorized System Owner
---
# Release Management
## Workflow
1. Confirm release scope, target environment, version/SHA and release owner.
2. Verify acceptance criteria, review independence, CI and required tests.
3. Review security, migrations, dependencies, configuration and operational readiness.
4. Confirm monitoring, backup/restore, rollback and incident contact.
5. Obtain explicit approvals for the exact target/environment/version/action.
6. Execute only authorized steps; record operator, time and evidence.
7. Verify smoke tests, key journeys, logs and health.
8. Communicate outcome, known issues and rollback decision; close with evidence.
## Guardrails
A green build is not release approval. Never infer approval from a previous release. Do not publish, deploy, migrate data, send real messages or payments without current explicit authorization.
