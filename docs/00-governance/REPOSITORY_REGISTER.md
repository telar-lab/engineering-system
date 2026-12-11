# Repository Register

**Version:** 1.0.0  
**Status:** Proposed baseline — Issue #7 / PR #8  
**Last verified:** 2026-12-11

## 1. Inventory

| Repository | Visibility | Default branch | Purpose | Verified status |
|---|---|---|---|---|
| telar-lab/engineering-system | Private | main | Shared engineering governance, reusable standards, templates, and cross-project register. No product implementation or client secrets. | Baseline created from README-only repository. |
| telar-lab/otragh | Private | main; develop also exists | Otragh product source, tests, deployment automation, and product documentation. | Active production product; Main/Develop divergence and dependent open PRs require controlled reconciliation. |
| telar-lab/sania-elevator-platform | Private | main | Sania discovery, requirements, UX, architecture, and later implementation after approvals. | Discovery preparation complete; client responses pending; MVP and implementation not approved. |
| telar-lab/hossein-mahdavi-services | Private | main | Dama Gostar / Hossein Mahdavi website, service platform, project docs, design, implementation, and release evidence. | Documentation/UX/architecture work in progress; multiple open PRs; no Production deployment authorized. |

## 2. Separation rules
- Product source, issues, secrets, environments, customer data, and deployment credentials stay in their owning project.
- Shared standards may be referenced by projects; project-specific exceptions must be recorded in that project's decision/change log.
- Otragh Laravel, payment, SMS, cPanel, or deployment topology must not be assumed for another project.
- Sania scope must not be inferred from other elevator manufacturers or unrelated repositories.
- Hossein/Dama Gostar client facts and assets must not be reused elsewhere without permission.
- Engineering System is the governance hub, not an umbrella repository for unrelated application code.

## 3. Cross-project status snapshot (2026-12-11)

### Otragh
- Main and develop are not natively protected.
- Open PRs include dependency/security, payment reservation, idempotency, MySQL integration/validation, migration rollback, release evidence, and release governance changes.
- Fresh compare on 2026-12-11: main 4384f04ef1d15c49d7907fb74c78710365d78b42; develop 59e0292d3c8a03f98f8b68ff7249ac6f78b7a1d3; merge base fe48031cdb4fdd158759512e991655fcd14b2368; diverged, 701 ahead / 16 behind. PR #32 remains BLOCKED — DO NOT MERGE; 16 Main-only commits and the full Develop delta require deliberate reconciliation.
- PR #257 exact-head Main CI failed MySQL idempotency and payment-reservation concurrency gates; do not merge.
- PR #263 exact-head quality CI failed Composer Audit due to three league/commonmark advisories; lockfile version observed was 2.10.3. Issue #268 tracks update to a fixed Composer-resolved version and a fresh audit. Other reported stages in that run passed.
- PR #264 is validation-only and must never be merged.
- Production remains frozen/no-touch unless explicitly authorized.

### Sania Elevator
- PR #2 and PR #3 were merged on 2026-12-11; governance/handoff baseline is on main.
- Client Discovery responses are pending.
- MVP, architecture, estimate, and implementation are not approved.
- No feature coding before discovery and scope approval.
- Branch protection is off; CI/CD was deferred pending architecture and deployment needs.

### Hossein Mahdavi Services / Dama Gostar
- main is not natively protected.
- PR #37 contains a documentation-integrity workflow and validator; exact-head run #29 (run ID 48562421038) passed on SHA 61bfc74e3a275fe8189cb3be143d689e0f274724.
- That workflow validates documentation only, not application build/test coverage.
- PR #37 corrects stale wording that main is protected; the base main file remains older until that PR is reviewed and merged.
- Multiple open PRs exist for content, UX/design, architecture/backlog, and brand assets. Refresh heads and dependency ordering before review/merge.
- No Production deployment is authorized.

### Engineering System
- Default branch initially contained only a minimal README.
- This PR establishes the first shared governance baseline; it is not authoritative until reviewed and merged.

## 4. Evidence freshness
This snapshot becomes stale. Before acting on any PR, branch, workflow, or project status:
1. Fetch current repository metadata and branch HEAD.
2. Fetch current PR head/base SHA and state.
3. Fetch latest relevant workflow run and jobs.
4. Read current project status and linked issue.
5. Update this register through a reviewed change when status materially changes.

Never infer that a PR merged because its description says ready, approved, or complete.
