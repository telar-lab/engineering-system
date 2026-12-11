# Repository Register and Cross-Project Baseline

**Version:** 1.0.0  
**Status:** Proposed — owner review required  
**Prepared:** 2026-12-11

This register supplements the versioned Project Engineering Profiles in `docs/projects/`. Profiles remain the source for project context; this register covers repository boundaries and cross-repository operating status only.

## 1. Repository inventory

| Repository | Visibility | Default branch | Purpose / boundary | Verified status |
|---|---|---|---|---|
| `telar-lab/engineering-system` | Private | `main` | Shared engineering standards, policy register, skills, project profiles, templates and governance. No product implementation or client secrets. | PR #1 establishes the v1.0 baseline; PR #6 extends policy register, skills and project profiles. Both remain Draft/open as of 2026-12-11. |
| `telar-lab/otragh` | Private | `main`; `develop` also exists | Otragh product source, tests, product docs and its own deployment topology. | Active production product. Main/Develop histories diverged; multiple dependent PRs remain open. |
| `telar-lab/sania-elevator-platform` | Private | `main` | Discovery, approved requirements, UX, architecture and later implementation after scope approval. | Discovery preparation complete; client responses pending; MVP and implementation not approved. |
| `telar-lab/hossein-mahdavi-services` | Private | `main` | Dama Gostar / Hossein Mahdavi service website, client content, design, implementation and release evidence. | Documentation/UX/architecture work in progress; documentation CI exists; application-code coverage must be evaluated separately. |

## 2. Project boundaries

- Product source, customer data, issues, secrets, environments and deployment credentials stay in their owning project.
- Shared standards may be referenced by projects; project-specific exceptions must be recorded in the relevant project decision/change log.
- Otragh's Laravel, payment, SMS, cPanel, no-SSH or deployment topology must not be assumed for another project.
- Sania scope must come from its Discovery and approved requirements, not other elevator businesses or repositories.
- Dama Gostar/Hossein client facts and assets must not be reused elsewhere without explicit permission.
- Engineering System is a governance hub, not an umbrella repository for unrelated application code.

## 3. Cross-project status snapshot (2026-12-11)

### Otragh
- `main` and `develop` are not natively protected.
- Fresh compare: main `4384f04ef1d15c49d7907fb74c78710365d78b42`; develop `59e0292d3c8a03f98f8b68ff7249ac6f78b7a1d3`; merge base `fe48031cdb4fdd158759512e991655fcd14b2368`; diverged, 701 ahead / 16 behind.
- PR #32 remains **BLOCKED — DO NOT MERGE**; all 16 Main-only commits and the Develop delta need deliberate reconciliation.
- PR #257 exact-head CI failed MySQL idempotency (error 1406 on prefixed keys) and payment worker JSON decoding; do not merge.
- PR #263 exact-head quality CI failed Composer Audit due to three `league/commonmark` advisories with locked version 2.10.3. Issue #268 tracks remediation.
- PR #264 is validation-only and must never be merged.
- Production remains FROZEN / NO TOUCH unless explicitly authorized.

### Sania Elevator
- PR #2 and PR #3 were merged on 2026-12-11; project status records merge commits `19b0430...` and `c29619a...`.
- Client Discovery responses remain pending.
- MVP, architecture, estimate and implementation are not approved.
- No feature coding before Discovery and scope approval.
- Branch protection is off; CI/CD was deferred pending architecture and delivery needs.

### Hossein Mahdavi Services / Dama Gostar
- `main` is not natively protected.
- PR #37 documentation-integrity run #48562421038 passed on exact head SHA `61bfc74e3a275fe8189cb3be143d689e0f274724`.
- This workflow validates documentation only, not application build/test coverage.
- PR #37 corrects stale wording that `main` is protected; base `main` remains older until the PR is reviewed and merged.
- Multiple open PRs require refreshed heads and dependency ordering before review/merge.
- No Production deployment is authorized.

### Engineering System
- PR #1 is the v1.0 governance baseline, based on main.
- PR #6 extends that baseline with policy-register controls, company Skills and project profiles; it is stacked on PR #1.
- Both remain Draft/open and are not yet authoritative/merged.
- This addendum is intentionally based on PR #6 and must be reviewed as the next layer in that chain.

## 4. Freshness requirements

Before acting on any branch, PR, workflow or project status:
1. Fetch current repository metadata and branch HEAD.
2. Fetch current PR head/base SHA and state.
3. Fetch latest relevant workflow run and jobs.
4. Read current project profile/status and linked Issue.
5. Update this register through a reviewed change when status materially changes.

Never infer that a PR merged because its description says ready, approved or complete.
