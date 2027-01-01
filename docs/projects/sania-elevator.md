# Project Engineering Profile — Sania Elevator
**ID:** SANIA-ELEVATOR | **Version:** 0.1.0 | **Prepared:** 2026-12-10  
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


## Company Portfolio & Project Operations — 2027-01-01

- Company Portfolio record: https://app.notion.com/p/448b73a448ec814d89b9c01be3315fc4
- Company operating standard: [POL-21 — Project Operations & Portfolio Management](../34-project-operations-management.md).
- GitHub Project Discovery view: **NOT CREATED / NOT VERIFIED** as of 2027-01-01; follow central [Issue #58](https://github.com/telar-lab/engineering-system/issues/58).
- Discovery is the only authorized lifecycle stage until scope and implementation authority are confirmed. Keep the existing Issue #1 as the canonical discovery record; do not create duplicate discovery tasks.
- POL-20/POL-21 local adoption [PR #9](https://github.com/telar-lab/sania-elevator-platform/pull/9) and ACDP [PR #10](https://github.com/telar-lab/sania-elevator-platform/pull/10) merged to main at `7694f211354edf14036b673cded6c98772075e14`; exact-head and post-merge Documentation Quality PASS.
- Discovery Issue #1 remains the canonical work item; client response and authorized decision-maker confirmation are pending. No implementation is authorized.
- GitHub Discovery Project view remains NOT CREATED / NOT VERIFIED; central adoption tracker is Issue #58.


## Public Repository Exposure Boundary — 2027-01-01

- Repository visibility: **PUBLIC** (verified through GitHub metadata on 2027-01-01; `private=false`).
- Apply central [POL-07 Public Repository Data-Handling Standard](../36-public-repository-data-handling.md) to all source files, Git history, Issues, PRs, comments, releases, assets and artifacts.
- Do not place secrets, personal contact data, customer records, client-confidential requirements/contracts, private infrastructure details or unapproved client-identifying information in this repository or its public Issues/PRs.
- Internal GitHub Projects should remain Private; this does not privatize linked public-repository content.
- Company-wide public-exposure review is open in [Engineering System Issue #67](https://github.com/telar-lab/engineering-system/issues/67). Findings are not yet fully audited; do not infer repository safety from the absence of filename-pattern matches.
