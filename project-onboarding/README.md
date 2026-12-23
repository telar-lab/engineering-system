# Dual Workstation Project Onboarding

This directory holds the onboarding contract, validator inputs and compatibility fixtures for the [Dual Workstation Engineering Standard](../docs/31-dual-workstation-engineering-standard.md).

## Contents

- `capability-manifest.schema.json` — schema reference for `docs/engineering/capability-manifest.json`.
- `examples/future-project/` — structural fixture used by compatibility tests; not an application scaffold and not a real repository.
- `current-projects/` — capability manifests recorded for current repositories:
  - `engineering-system/capability-manifest.json`
  - `otragh/capability-manifest.json`
  - `dama/capability-manifest.json`
  - `sania/capability-manifest.json`
- `../scripts/validate_project_onboarding.py` — structural validator.
- `../scripts/evaluate_runner_capabilities.py` — runner routing simulator against an inventory snapshot.

## Onboarding checklist

1. Confirm Project ID, repository/default branch, owner roles, scope and risk class in the project profile.
2. Copy/adapt `examples/future-project/docs/engineering/capability-manifest.json` to the project's `docs/engineering/capability-manifest.json` and replace every placeholder.
3. Add self-hosted workflow(s) from `../templates/workflows/` using `[self-hosted, linux-ci, <repository-name>]`.
4. Record runner name/ID/labels/status from a read-only `gh api repos/<owner>/<repo>/actions/runners` call in evidence (never tokens).
5. Run `python3 scripts/toolchain_check.py --check --profile <profile>` on the target self-hosted host.
6. Run `python3 scripts/validate_project_onboarding.py --root <project-root>`.
7. Run `python3 scripts/evaluate_runner_capabilities.py --manifest <manifest> --runners <inventory>` and record any jobs with zero eligible runners as blockers.
8. Claim a Task Lease when shared edits/coordination are needed; follow `docs/32-task-lease-standard.md`.
9. Open a branch + PR; keep all existing tests/gates; never push directly to default branches; record exact-SHA evidence and update the project handoff.
10. Owner review/merge and any activation (secrets, deployment, Production/Staging) remain separate explicit approvals.

## Important

Structural validation does not prove runner existence, workflow execution, application quality or project compliance. Mac/UTM, Docker daemon, MySQL and Playwright capabilities remain unverified as recorded in the final report and baseline audit.
