# Project Engineering Profile — Sania Elevator
**ID:** SANIA-ELEVATOR | **Version:** 0.2.0 | **Prepared:** 2026-12-10 | **Updated:** 2026-12-23
**Status:** Discovery / intake — no implementation authorization implied

## Known context
The owner has referenced a project for a large elevator manufacturing company, with a substantial corporate website and broad functionality including online sales. The conversation context is titled “Sania Elevator”; legal company name and approved brand spelling must be confirmed from customer materials.

## Governance
Customer approver, business owner, project owner, technical owner, support contact, contract, budget and acceptance criteria: Unknown / not verified.

## Product scope
Known high-level need: large corporate website with multiple capabilities and online sales. Product catalog, product variants, quote/request workflows, checkout/payment, customer accounts, content management, integrations, inventory/ERP, logistics, localization and post-sale service are discovery topics—not approved requirements.

## Technical baseline
Repository, stack, architecture, data stores, payment provider, integrations, hosting, environments, CI, tests, security classification and deployment: Unknown / not verified.

## Readiness gates
1. Confirm customer identity, brand and decision-makers.
2. Run structured discovery and map user roles/journeys.
3. Separate corporate content, catalog/commerce and service workflows.
4. Define data, payment, integration, security and compliance requirements.
5. Inspect repository/hosting constraints and document architecture ADRs.
6. Establish UX/UI system, acceptance criteria, QA, CI/Staging and release governance.

## Next review
Continue discovery in the dedicated project conversation; update this profile only from confirmed requirements and repository evidence.

## Dual Workstation baseline — 2026-12-23

- Repository snapshot: `main` = `6c6c5dee6c613baf473d503ff156b07abca48ab5`; PR #6 (`ci/self-hosted-runner-smoke-2026-12-21` @ `d4dada282cb55c2c16377ce3c9ce077282a3ab42`) CLEAN with self-hosted runner smoke labels `[self-hosted, linux-ci, sania-elevator-platform]`; PR #5 (`docs/adopt-pol-20-agent-protocol` @ `ee65037913e91a2884bfbce81f146d67e0337b70`) CLEAN. No changes or merges were performed in this mission.
- Runner snapshot: `msi-wsl-sania-elevator-platform` online/idle with labels `self-hosted, Linux, X64, linux-ci, msi, sania-elevator-platform`.
- Capability manifest (central fixture): `project-onboarding/current-projects/sania/capability-manifest.json`; smoke job routes to the MSI runner. Project remains discovery-stage; smoke routing is not implementation or Production authorization.
- No legacy company/product spelling found in active repository files.
