# Project Engineering Profile — Otragh
**ID:** OTRAGH-CORE | **Version:** 0.3.0 | **Updated:** 2026-12-23
**Status:** ACTIVE — OWNER-AUTHORIZED DEVELOPMENT; RELEASE / PRODUCTION FROZEN
**Repository:** https://github.com/telar-lab/otragh
**Engineering System baseline:** Approved v1.0.0, pinned SHA `66d6cc02784a8145c165dcae26908dd74da2dedc`

## Identity & scope
Otragh is a vertical restaurant operations product, currently used by the initial customer, مرغ بریان اتراق. Its scope includes online store/menu, Admin, orders, customers, SMS, POS, reports and related restaurant workflows. Product strategy is a modular, repeatable core for food and restaurant businesses; it is not a general ERP and must not absorb unrelated industry workflows without product/domain review.

The owner explicitly authorized resuming Otragh product development on 2026-12-15. This supersedes the earlier owner-directed development pause for the bounded development scope recorded in the project repository. It does not authorize merge, deployment, production changes, real payment/SMS, data migration, spending or access changes.

## Technical baseline — verified from repository
- Frontend: React 19, TypeScript, Vite 6 SPA.
- Backend: Laravel 13 / PHP 8.4 API.
- Database: MySQL 8 / InnoDB; MySQL-specific concurrency/idempotency tests must run against MySQL, not SQLite.
- Architecture: Modular Monolith + REST API + SPA; backend is canonical for financial, payment, order, authorization and validation rules.
- Deployment model: single-tenant per business deployment; do not introduce multi-tenant SaaS complexity without a separate ADR and validated product need.
- Frontend test commands: `npm ci`, `npm test`, `npm run lint`, `npm run build`.
- Backend quality gate includes static checks, migration fresh/rollback/re-migrate, PHPUnit and MySQL-specific test suites. See project-local `AGENTS.md`, `docs/AI_CONTEXT.md`, quality policy and CI scripts for exact current commands.

## Current repository and work state — 2026-12-15
- Canonical development branch: `develop`; verified HEAD at reactivation: `59e0292d3c8a03f98f8b68ff7249ac6f78b7a1d3`.
- Active UI bug task: Otragh Issue/PR #272, Draft, head `4e04e5d839c1d9e35f6f4ef8534f587611161264`; limited to POS quantity-card layout. Exact-head Backend quality run #49535088544 failed before steps because runner allocation returned `runner_id=0`, empty runner name and `steps=[]`. No test step ran. Frontend tests/lint/build and visual/Staging QC remain NOT RUN / NOT VERIFIED.
- PR #278 (courier motorcycle icon) remains Draft / NOT READY; tests and visual QC are not verified.
- CI continuity work is tracked separately in Engineering System Issue #29. This does not block implementation work, but unexecuted tests must never be reported as PASS.
- Current native GitHub branch protection was not enabled in the latest recorded checks; manual compensating controls apply. Do not claim Required Checks or native branch protection are active without fresh evidence.

## Operational environment & constraints
- Production use is known from owner history, but current Production health/runtime identity must not be inferred from old release records.
- Latest previously recorded production package was built from source `f4f0c9c19be380e145de57523004a31ec090b365` with package branch SHA `bcf21678f2268abaea0b6fdab5a3d7e8663bc81a`; this is historical evidence, not proof of current runtime.
- Otragh shared cPanel has no usable owner Terminal/SSH. Never ask the owner to run CLI/SSH commands. Use only documented cPanel UI surfaces and existing approved workflows.
- Shared cPanel is not an appropriate CI/self-hosted runner host.
- Production and `deploy/production` are FROZEN / NO TOUCH. No production deploy, DB write, migration, restore, Cron/env change, real payment, real SMS or customer communication without separate exact owner approval.
- Staging is separate from Production and must follow project-local release handoff/preflight/approval/QC controls. No Staging action is authorized by the 2026-12-15 development resumption.

## Quality, UX and delivery controls
- Follow repository `AGENTS.md` and AI Agent Handoff Protocol before every change.
- Test-first; keep tests and security/audit gates intact. If Runner is unavailable, record test state as NOT RUN / NOT VERIFIED and preserve the tests.
- All changes use a focused branch, Issue, PR, independent review and exact-SHA evidence. Keep Draft while required checks or visual/runtime QC are pending.
- No feature is Done solely because code or a PR exists. Require test evidence, appropriate visual/behavioral QC, docs and handoff.
- Preserve established UX, brand and business behavior; responsive layout, touch targets, accessibility and usability are acceptance criteria for user-facing work.
- GitHub remains the canonical source of code/issues/PRs/CI. Notion is the continuity log, not a replacement for repository evidence.

## Authorization
**Authorized now:** bounded Otragh product development, beginning with Issue/PR #272, under the above controls.

**Not authorized:** merge, release packaging, Staging deployment/QC dispatch, Production promotion/deploy, Production DB/backup/restore changes, cPanel/Cron/env changes, real payment/SMS, external spending, public publication, access/permission changes or secret rotation.

Any such action requires separate owner approval identifying the exact action, target environment, version/SHA and scope.

## Dual Workstation baseline — 2026-12-23

Snapshot from read-only GitHub/git inspection; refresh before decisions.

- Remote state: `develop` = `32b75892b03302dca680eb81665aaecdd812bc77`; `main` = `f5dc318fea84b5a448dd99b1025d8f078aa25cff`.
- Open PRs observed: #296 (MSI runner smoke, CLEAN), #294 (auth_socket progress, CLEAN), #293 (trusted-ref workflow boundaries, UNSTABLE), #290 (Draft private-runner native MySQL quality, gated by Issue #286), plus product PRs #288/#287/#283 (Draft/UNSTABLE).
- Open Issues: #286 (UTM/QEMU clocksource instability and runner idle behavior; 28 comments); #295 (Composer advisories; patched lockfile artifact SHA-256 `81cc58e2613fd93fa4e0806feef8ca05c90fd503528beda6ab229aa7005802ae`; run `51021473944` SUCCESS; lockfile not committed; no PR).
- Runner state: `msi-wsl-otragh` online/idle with labels `self-hosted, Linux, X64, otragh, telar-msi, linux-ci, msi`; Mac-associated `telar-private-ci-otragh` offline with labels `self-hosted, Linux, X64, otragh`.
- Capability manifest (central fixture): `project-onboarding/current-projects/otragh/capability-manifest.json`. Frontend-quality routes to `msi-wsl-otragh`; backend-quality has zero eligible runners because Docker daemon/MySQL capability is not verified for the CI user. Develop workflows remain on hosted `ubuntu-latest` and are billing-blocked.
- Toolchain note: repository `composer.json` requires PHP `^8.3` and Laravel `^13.8`; MSI has PHP 8.5.4 and Composer 2.9.5. Existing profile text listing PHP 8.4 is historical; treat lockfile/platform requirements as canonical.
- Handoff: [Otragh Handoff 2026-12-23](../handoffs/otragh-handoff-2026-12-23.md).
- No Otragh file, workflow, lockfile, environment, deployment or credential was changed in the 2026-12-23 dual-workstation mission.
