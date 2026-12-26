---
name: backup-and-disaster-recovery
description: "Use when defining or testing backup, restore, business continuity, disaster recovery, data-loss tolerance or recovery-time objectives."
version: 1.0.0
owner: Platform / Data Operations Owner
reviewed: 2026-12-19
standards: "POL-06; POL-07; POL-12"
---
# Backup & Disaster Recovery

## Required inputs
Systems and data inventory; criticality; provider/storage topology; retention and privacy rules; recovery owners; approved RPO/RTO targets.

## Workflow
1. Inventory data, configurations, secrets references, dependencies and recovery order.
2. Classify criticality and define business-approved RPO/RTO; do not invent targets.
3. Specify backup frequency, consistency, encryption, access, retention, immutability and geographic separation.
4. Verify backup job success and integrity signals; monitor failures and storage capacity.
5. Design restore procedures, dependencies, credentials, key custody and rollback.
6. Run restore drills only in authorized isolated/non-production environments with synthetic or approved data.
7. Measure actual recovery time, data loss, completeness and operational friction.
8. Record gaps, remediation owners and retest dates.
9. Keep runbooks and dependency maps current after material architecture changes.

## Required outputs
Data/asset inventory; approved RPO/RTO; backup matrix; restore runbook; drill report; gap register.

## Guardrails
A successful backup job is not proof of recoverability. Never overwrite production or restore/delete/export real data without exact human approval. Protect backup credentials and treat backups as sensitive data.

## Completion criteria
Backup coverage and restore procedures are evidenced; at least one authorized representative restore drill is documented for systems claimed recoverable; untested components remain explicitly NOT VERIFIED.


## Recovery engineering method
- Classify systems and data by business criticality, dependencies, recovery order and owner.
- Obtain approved RPO/RTO targets; do not invent them from provider defaults.
- Define backup consistency, frequency, encryption, immutable/offline copies, geographic separation, retention and key custody.
- Include configuration, infrastructure definitions, identity dependencies and restore prerequisites—not only database dumps.
- Test restoration in isolated authorized environments and measure actual data loss, integrity and elapsed time.

## Required artifacts
Asset/data inventory; backup policy; retention schedule; restore runbook; dependency/recovery order; RPO/RTO approval; drill plan/results; evidence and remediation log.

## Quality gates
Backup success is monitored, but only restore drills prove recoverability. Verify integrity, completeness, access, encryption and recovery credentials. Document gaps and retest after remediation. Production restore or overwrite requires exact approval.

## Failure modes
Avoid untested backups, same-credential/same-domain compromise, incomplete key recovery, inconsistent snapshots, untracked SaaS data, missing restore dependencies and false RPO/RTO claims.

## Metrics
Backup success/failure, restore test pass rate, measured RPO/RTO, backup age, data integrity findings, storage growth and remediation age.

## References and maintenance
Apply docs/06-release-operations.md, docs/07-security-privacy.md, docs/12-controls-evidence.md and the current provider's official backup/restore guidance. Re-test after schema, provider, key, retention or architecture changes.

## Tooling and verification
Use provider-native backup APIs, integrity checks, encryption/key-management controls and isolated restore environments. Verify backup timestamps, checksums, consistency and restore dependencies; do not rely only on a provider dashboard's green status.
