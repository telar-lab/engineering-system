# Repository Register and Cross-Project Baseline

**Version:** 1.0.0  
**Status:** Proposed — owner review required  
**Prepared:** 2026-12-11

This register supplements the versioned Project Engineering Profiles in `docs/projects/`. Profiles remain the source for project context; this register covers repository boundaries and cross-repository operating status only.

## 1. Repository inventory

| Repository | Visibility | Default branch | Purpose / boundary | Verified status |
|---|---|---|---|---|
| `telar-lab/engineering-system` | Private | `main` | Shared engineering standards, policy register, skills, project profiles, templates, bootstrap kit and governance. No product implementation or client secrets. | As of 2026-12-12: PRs #1, #6, #9, #11, #13 and #15 are all open, Draft, unmerged and mergeable. Their dependency chain is #1 → #6 → #9, with #11 also based on #9, #13 based on #11, and #15 based on #13. Exact-head Documentation Quality passed for #11 (`3279312...`, run #48954128809), #13 (`f417963...`, run #48954361666) and #15 (`27e2eef...`, run #48954679436). PR #11's earlier run failed due to trailing whitespace; corrected and revalidated. These are docs-only checks, not product or security validation. |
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

### Native branch protection — cross-repository verification
- Direct GitHub Branch API re-read on 2026-12-11: `engineering-system/main`, `otragh/main`, `otragh/develop`, `sania-elevator-platform/main`, and `hossein-mahdavi-services/main` all report `protected=false`, `protection.enabled=false`, and no required status checks.
- These are private repositories on the current GitHub Free account. Treat PR/review/CI as manual compensating controls only; do not describe them as technically enforced branch protection. No visibility or paid-plan change is authorized.

### Otragh
- `main` and `develop` are not natively protected.
- Fresh compare: main `4384f04ef1d15c49d7907fb74c78710365d78b42`; develop `59e0292d3c8a03f98f8b68ff7249ac6f78b7a1d3`; merge base `fe48031cdb4fdd158759512e991655fcd14b2368`; diverged, 701 ahead / 16 behind.
- PR #32 remains **BLOCKED — DO NOT MERGE**; all 16 Main-only commits and the Develop delta need deliberate reconciliation.
- PR #257 exact-head run #48619965270 exposed MySQL idempotency key-width failures (error 1406) and payment worker JSON decoding failure. Combined validation-only PR #264 later passed all three MySQL 8.4 gates on exact SHA `3af4ef32c5ace9164d2ec19bd3624cd7bc8df423`, including idempotency and payment concurrency; #264 MUST NOT be merged.
- PRs #262, #263 and #265 contain the isolated candidate fixes. The earlier full green validation run #48632436212 predates the newly surfaced Composer advisories and is not current dependency-security evidence.
- Latest exact-head PR #263 run #48659672205 failed Composer Audit: `league/commonmark` 2.10.3 is affected by three advisories. Both security lockfile branches #255 (Develop) and #259 (Main) still resolve 2.10.3; Issue #268 tracks Composer-generated lockfile remediation on both branch lineages.
- PR #267 latest exact-head run #48657379521 failed backend quality at Composer Audit. Earlier green runs for #255, #259, #265 and #266 are stale for current advisory status; rerun after remediation.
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
- PR #38 visual handoff and PR #40 implementation backlog reference ADR-0001 from PR #37; keep them unmerged until #37 is integrated, then refresh/rebase overlapping documents and rerun checks.
- PR #41 is stacked on PR #34. A duplicate WhatsApp-verification bullet was corrected on current head SHA `b6cccaae45484b460870714677f0131b37235f17`; no Actions run exists because the docs-quality workflow is not yet on its base branch. PR #37 must land before that check becomes available.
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


## 5. Engineering System status update (2026-12-12)

The following central-repository PRs were freshly read through GitHub on 2026-12-12. All remain Draft/open/unmerged and mergeable; no approval or merge is implied:

| PR | Base → head | Current head SHA | Exact-head Documentation Quality |
|---|---|---|---|
| #1 | `main` → `docs/shared-engineering-system-v1-0` | `58cb0236a4453efbfdb277ebb2911d9ff5e5a8f3` | Historical baseline run; recheck before merge |
| #6 | `docs/shared-engineering-system-v1-0` → `docs/engineering-system-minimums-v1-1-rebuild` | `6b4f72ae59a66d236c6e4dc251c871be2a372d36` | Historical baseline run; recheck before merge |
| #9 | `docs/engineering-system-minimums-v1-1-rebuild` → `docs/9-governance-reconciliation` | `6e1a2af008471f60bef5a10a1642d99a024f7c97` | Run #48833082635 passed on recorded prior head; recheck current exact head before merge |
| #11 | `docs/9-governance-reconciliation` → `docs/10-project-adoption-audit-kit` | `3279312516d1533c19699e15dae4c5f2cda1f241` | Run #48954128809 passed |
| #13 | `docs/10-project-adoption-audit-kit` → `docs/12-universal-risk-and-project-profiles` | `f417963e67a7dc6508b6ed4263da561544d67f73` | Run #48954361666 passed |
| #15 | `docs/12-universal-risk-and-project-profiles` → `docs/14-bootstrap-and-standards-lifecycle` | See live PR #15 for current head SHA | Earlier head passed; exact-head checks must be re-read after each subsequent documentation update |

Project snapshots for Otragh, Sania Elevator and Hossein Mahdavi Services above were last verified on 2026-12-11; they have not been re-audited in this update. Do not treat those snapshots as current project status.

The register and event log themselves are updated through the current PR branch. Their final candidate SHA and validation are intentionally read from the live PR/Actions state after the last commit, not hardcoded here in advance.
