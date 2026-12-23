# Project Bootstrap Kit

This directory is a stack-neutral starter kit for a new Telar Otragh Lab project repository.

## How to use
1. Create/confirm the project repository and Project ID.
2. Read the central [Project Adoption Standard](../docs/22-project-adoption-and-conformance.md), [Risk Classification](../docs/23-risk-classification-and-lifecycle-gates.md), [Project Type Tailoring](../docs/24-project-type-tailoring.md) and [Standards Versioning](../docs/25-standards-versioning-and-adoption.md).
3. Copy only the starter files that fit the project; replace placeholders and remove optional modules that do not apply.
4. Preserve an existing documentation structure when possible; map records instead of moving files wholesale.
5. Add stack-specific CI, tests, security scans and deployment workflows only after inspecting the actual repository, runtime and hosting constraints.
6. Open an adoption Issue/PR and validate the exact candidate SHA.
7. Record the central standard version/commit and run a baseline audit.

## Kit contents
- `AGENTS.md.example`: safe agent operating instructions.
- `docs/README.md.example`: project documentation index.
- `docs/project-profile.md.example`: project identity, scope, capabilities and constraints.
- `docs/engineering/control-register.md.example`: project-specific controls and evidence.
- `docs/engineering/dependencies.md.example`: dependencies and blockers.
- `docs/engineering/event-log.md.example`: material engineering events.
- `docs/engineering/github-usage.md.example`: GitHub usage and CI budget record.
- `docs/handoff/current.md.example`: portable current state.
- `.github/ISSUE_TEMPLATE/`: task and defect intake.
- `.github/pull_request_template.md.example`: change traceability and validation.
- `SECURITY.md.example`: vulnerability reporting placeholder.

## Important
This is not a complete application scaffold and does not install dependencies, configure secrets, choose a stack, enable branch protection or deploy software. Do not copy example files unchanged into a live project. Never claim adoption or compliance before project-specific review and evidence.

## Dual Workstation onboarding additions (2026-12-23)

For the capability-based self-hosted CI contract, project handoff continuity and future-project compatibility fixture, see [Dual Workstation Project Onboarding](../project-onboarding/README.md) and the [Dual Workstation Engineering Standard](../docs/31-dual-workstation-engineering-standard.md). They add `docs/engineering/capability-manifest.json`, self-hosted workflow routing via `[self-hosted, linux-ci, <repository-name>]`, Task Lease coordination and `scripts/validate_project_onboarding.py`.
