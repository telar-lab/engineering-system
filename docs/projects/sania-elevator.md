# Project Engineering Profile — Sania Elevator
**ID:** SANIA-ELEVATOR | **Version:** 0.2.0 | **Prepared:** 2026-12-10 | **Updated:** 2026-12-22  
**Status:** Discovery / intake — private repository exists for governance/discovery records only; no implementation authorization implied  
**Repository:** https://github.com/telar-lab/sania-elevator-platform (private)  
**Observed main SHA (2026-12-22):** `6c6c5dee6c613baf473d503ff156b07abca48ab5`

## Known context
The owner has referenced a project for a large elevator manufacturing company, with a substantial corporate website and broad functionality including online sales. The conversation context is titled “Sania Elevator”; legal company name and approved brand spelling must be confirmed from customer materials.

## Governance
Customer approver, business owner, project owner, technical owner, support contact, contract, budget and acceptance criteria: Unknown / not verified.

## Product scope
Known high-level need: large corporate website with multiple capabilities and online sales. Product catalog, product variants, quote/request workflows, checkout/payment, customer accounts, content management, integrations, inventory/ERP, logistics, localization and post-sale service are discovery topics—not approved requirements.

## Technical baseline
Application stack, architecture, data stores, payment provider, integrations, hosting, environments, tests, security classification and deployment: Unknown / not verified. The verified repository currently contains governance and discovery documentation only; no application source or package manifest is present on `main`.

## Repository and CI evidence — 2026-12-22
- PR #5 (documentation updates) is OPEN/non-draft/CLEAN at head `ee65037913e91a2884bfbce81f146d67e0337b70`; PR #6 (private Linux runner smoke workflow) is OPEN/non-draft/CLEAN at head `d4dada282cb55c2c16377ce3c9ce077282a3ab42`.
- PR #6 adds `.github/workflows/runner-smoke.yml` targeting `[self-hosted, linux-ci, sania-elevator-platform]`; no secrets are used and permissions are read-only. Self-hosted runs `50778930361` and `50778930801` on exact head `d4dada282c` completed SUCCESS.
- MSI runner `msi-wsl-sania-elevator-platform` is online/idle with labels `self-hosted, Linux, X64, linux-ci, msi, sania-elevator-platform`. This proves runner availability only; it is not application CI or implementation authorization.
- Native branch protection and project-local Engineering System adoption remain unverified / PARTIAL.

## Readiness gates
1. Confirm customer identity, brand and decision-makers.
2. Run structured discovery and map user roles/journeys.
3. Separate corporate content, catalog/commerce and service workflows.
4. Define data, payment, integration, security and compliance requirements.
5. Inspect repository/hosting constraints and document architecture ADRs.
6. Establish UX/UI system, acceptance criteria, QA, CI/Staging and release governance.

## Next review
Continue discovery in the dedicated project conversation; update this profile only from confirmed requirements and repository evidence.
