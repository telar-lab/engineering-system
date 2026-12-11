# Telar Otragh Lab — Engineering System

Shared engineering governance, delivery standards, templates, and cross-project coordination for the private Telar Otragh Lab repositories.

**Status:** Initial governance baseline proposed in [Issue #7](https://github.com/telar-lab/engineering-system/issues/7) and [PR #8](https://github.com/telar-lab/engineering-system/pull/8). This repository is not authoritative until the PR is reviewed and merged.

## Start here

1. [Agent Operating Rules](AGENTS.md)
2. [Branch Protection and Merge Policy](docs/00-governance/BRANCH_PROTECTION_AND_MERGE_POLICY.md)
3. [Repository Register](docs/00-governance/REPOSITORY_REGISTER.md)
4. [Change Control and Evidence Policy](docs/00-governance/CHANGE_AND_EVIDENCE_POLICY.md)
5. [Pull Request Template](.github/PULL_REQUEST_TEMPLATE.md)
6. [Engineering Event Log](docs/00-governance/EVENT_LOG.md)

## Governance principles

- Project repositories remain separate and private.
- Issues define scope and acceptance criteria; PRs carry reviewable changes.
- Exact-head CI and review evidence are required by process.
- GitHub Free does not enforce native branch protection/rulesets on these private repositories; manual procedures are compensating controls, not technical enforcement.
- Merge, deployment, production, database, payment, SMS, and infrastructure actions have separate authorization gates.
- Evidence and status must be current, attributable, and precise.

## Repository boundaries

- **Otragh:** product source, tests, and its own deployment topology.
- **Sania Elevator:** discovery, approved requirements, design, architecture, and implementation only after scope approval.
- **Hossein Mahdavi Services / Dama Gostar:** its own client facts, UX, application, and delivery evidence.
- **Engineering System:** shared standards and coordination only; no client secrets or unrelated product code.

See the Repository Register for the dated baseline and project-specific boundaries.
