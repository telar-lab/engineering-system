# Repository Register and Cross-Project Baseline

**Version:** 1.1.0  
**Status:** Approved operational register  
**Prepared:** 2026-12-12

This register supplements the versioned Project Engineering Profiles in `docs/projects/`. Profiles remain the source for project context; this register covers repository boundaries and cross-repository operating status only.

## 1. Repository inventory

| Repository | Visibility | Default branch | Purpose / boundary | Verified status |
|---|---|---|---|---|
| `telar-lab/engineering-system` | Private | `main` | Shared engineering standards, policy register, Skills, Project Profiles, templates, bootstrap kit and governance. No product implementation or client secrets. | As of 2026-12-12: PRs #1, #6, #9, #11, #13 and #15 are merged. Policy baseline POL-00–POL-18 is approved and effective. Final main SHA: `66d6cc02784a8145c165dcae26908dd74da2dedc`; post-merge Documentation Quality run #48958172534 passed. |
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

### Engineering System — current central state (2026-12-12)
- PR #1 merged: `ed18a485684158c713a0fbba7836c6df34c9ac58`.
- PR #6 merged: `aae59a41ca99fb769f077c639858671e3094814c`.
- PR #9 merged: `dd7e29ba389e474aef9bb370d2cd9334ff492539`.
- PR #11 merged: `0eca51e97429872cc4030b58103aa7be57923584`.
- PR #13 merged: `bcf02616886817fe095e755b7a1517f9eb92327c`.
- PR #15 merged the final central bootstrap, standards lifecycle and activation baseline as `66d6cc02784a8145c165dcae26908dd74da2dedc`.
- POL-00 through POL-18 are accepted and effective 2026-12-12. Project adoption and compliance remain separate and unassessed until project-level evidence exists.

## 4. Freshness requirements

Before acting on any branch, PR, workflow or project status:
1. Fetch current repository metadata and branch HEAD.
2. Fetch current PR head/base SHA and state.
3. Fetch latest relevant workflow run and jobs.
4. Read current project profile/status and linked Issue.
5. Update this register through a reviewed change when status materially changes.

Never infer that a PR merged because its description says ready, approved or complete.


## Central Engineering System merge reconciliation (2026-12-12)

- PR #1 merged to `main` by squash; resulting commit: `ed18a485684158c713a0fbba7836c6df34c9ac58`.
- PR #6 merged to `main` by squash; resulting commit: `aae59a41ca99fb769f077c639858671e3094814c`.
- PR #9 is the current governance addendum candidate; it is being reconciled against the updated `main` and must pass exact-head Documentation Quality before merge.
- PRs #11, #13 and #15 remain dependent on the governance chain and will be reconciled in order.

- PR #11 merged to main on 2026-12-12 by squash; resulting commit: `0eca51e97429872cc4030b58103aa7be57923584`. Project adoption/audit kit is now part of the central baseline; no project has been audited merely by merging it.


## 5. Portfolio adoption baseline (2026-12-12)

The initial seven Project Profiles are an inventory, not proof of adoption. Current adoption disposition:
- Dama Gostar: not yet assessed in the portfolio adoption pass; continue its dedicated workflow.
- Otragh: not yet assessed; explicitly paused by owner instruction. No product implementation work is authorized.
- Sania Elevator: not yet assessed; Discovery/client inputs and approved scope remain the governing prerequisites.
- Banoye Shomal: not yet assessed; reconcile current repository and scope in its dedicated workflow.
- ResearchOS: not yet assessed; reconcile current PRD, product definition and repository evidence in its dedicated workflow.
- Sheypoor Shomal: blocked pending verified identity, scope and repository mapping.
- Hossein Mahdavi: blocked pending verified identity/relationship and repository mapping.

No project is declared compliant. Future projects must receive a Project ID, Project Profile, capability selection and adoption record during intake. Pilot selection remains portfolio-first, not automatically Dama Gostar.


## 6. Approved central baseline reference

- Version: Telar Otragh Lab Shared Engineering System v1.0.0.
- Approval: POL-00 through POL-18 accepted on 2026-12-12.
- Canonical immutable main SHA: `66d6cc02784a8145c165dcae26908dd74da2dedc`.
- Post-merge Documentation Quality: run #48958172534 — success.
- GitHub tag/release object: not published. Projects may adopt this approved baseline by pinning the exact SHA and labelling it `Approved baseline — untagged`.
