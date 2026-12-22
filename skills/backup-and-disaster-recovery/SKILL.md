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
