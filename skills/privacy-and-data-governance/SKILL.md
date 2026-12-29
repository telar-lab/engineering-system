---
name: privacy-and-data-governance
description: "Use when a product or company process collects, stores, shares, analyzes, exports or deletes personal or sensitive data, or needs data inventory, retention, consent, privacy-by-design and processor governance."
version: 1.0.1
owner: Privacy / Data Governance Lead; qualified counsel for legal interpretation
reviewed: 2026-12-26
standards: "POL-07; POL-08; POL-12; docs/07-security-privacy.md"
---
# Privacy & Data Governance

## Scope
Operationalize data minimization, lifecycle governance and privacy-by-design with security engineering. It does not determine legal basis, certify regulatory compliance or replace qualified privacy/legal counsel.

## Required inputs
System/process purpose; data flows and categories; data subjects and roles; storage/processing locations; recipients and processors; retention/deletion needs; security controls; approved product requirements; applicable jurisdictions as confirmed by an authorized owner.

## Workflow
1. Map the processing purpose, actors, data subjects, collection points, systems, recipients and cross-border flows.
2. Inventory data fields and classify them by sensitivity, identifiability, business need and retention requirement; mark unknown categories.
3. Challenge each collection/use against purpose limitation and data minimization; propose less intrusive alternatives.
4. Document source, purpose, access roles, storage location, retention trigger, deletion method, backups and downstream copies for each data category.
5. Identify consent/notice, access/correction/deletion, portability, objection and other rights workflows where applicable; route legal applicability to qualified counsel.
6. Review processors, subprocessors, analytics, AI/model providers, exports and integrations for data use, retention, training, residency and deletion commitments.
7. Define privacy-by-design requirements for forms, defaults, permissions, logs, telemetry, masking, anonymization/pseudonymization and user controls.
8. Coordinate with security engineering on threat models, access controls, encryption, secrets, audit logs, incident response and secure deletion.
9. Assess proposed changes for new purposes, sensitive data, profiling, automated decisions, children, large-scale monitoring or cross-border transfer; escalate material cases.
10. Maintain a data inventory, processing decision log, retention schedule and evidence of approved controls; review on material system/provider changes.
11. For suspected exposure or rights requests, preserve evidence and route through approved incident/request procedures; do not independently disclose or delete data.

## Required outputs
Data inventory and flow map; classification and purpose register; retention/deletion schedule; processor/provider review; privacy requirements and control gaps; counsel questions; change/incident handoff evidence.

## Guardrails
Never collect/export/share/delete personal data beyond documented authority. Never invent consent, lawful basis, retention periods or regulatory applicability. Do not upload sensitive data to unapproved AI or external services. Qualified counsel and the authorized data owner decide legal interpretations, notices, rights responses, cross-border transfers and risk acceptance.

## Completion criteria
Data flows and unknowns are documented; collection and retention are minimized; controls and owners are identified; legal questions are escalated; changes are traceable; no unauthorized data processing occurred.


## Privacy engineering method
- Build a data inventory and end-to-end processing map covering collection, use, storage, access, sharing, transfer, retention and deletion.
- Define purpose, data subject, data category, source, recipient, processor, location, retention owner and system of record.
- Minimize fields and access; challenge whether each data element is necessary for the stated product outcome.
- Design privacy controls into product flows: notice, preference/consent where applicable, access/correction/deletion workflows, export, retention and audit.
- Assess third-party processors, SDKs, telemetry, AI providers and cross-border flows with qualified owners.

## Required artifacts
Processing inventory; data-flow map; classification; retention/deletion schedule; processor/subprocessor register; data-subject request workflow; privacy impact questions; control and evidence map.

## Quality gates
Every personal-data flow has purpose, owner, access, retention and deletion behavior. Data exports and telemetry are minimized. Revoked access and deleted records propagate to relevant stores and indexes where required. Sensitive processing receives qualified review.

## Failure modes
Avoid collecting data "just in case", indefinite retention, logging identifiers or payloads unnecessarily, hidden SDK sharing, tenant leakage, untracked replicas and deletion that leaves derived embeddings or backups unaddressed.

## Metrics
Inventory coverage, overdue retention actions, data access exceptions, request completion time, processor review coverage, unnecessary field count and privacy incidents.

## References and maintenance
Apply docs/07-security-privacy.md, POL-07/POL-08, NIST privacy engineering guidance where applicable and the standards register. Qualified privacy/legal counsel determines legal basis, jurisdictional obligations and cross-border transfer requirements.

## Tooling and verification
Use approved data catalogues, schema discovery, access logs, retention automation and processor inventories. Verify deletion and access-request propagation across primary stores, replicas, analytics, search indexes and derived data without exposing production records.
