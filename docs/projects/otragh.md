# Project Engineering Profile — Otragh
**ID:** OTRAGH-CORE | **Version:** 0.3.0 | **Updated:** 2026-12-22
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
- MSI Runner toolchain (verified 2026-12-22): PHP `8.5.4` (extensions `bcmath`, `ctype`, `curl`, `dom`, `exif`, `gd`, `intl`, `mbstring`, `mysqli`, `mysqlnd`, `openssl`, `pdo_mysql`, `pdo_sqlite`, `sqlite3`, `xml`, `xsl`, `zip`), Composer, Node.js `24.24.0` LTS / npm `11.21.3`, Docker `29.1.3` / Compose `2.40.3`. The standard backend workflow sets up PHP 8.4 on hosted runners; the self-hosted remediation workflow accepts PHP 8.3–8.x and passed on PHP 8.5.4.
- Backend quality gate includes static checks, migration fresh/rollback/re-migrate, PHPUnit and MySQL-specific test suites. See project-local `AGENTS.md`, `docs/AI_CONTEXT.md`, quality policy and CI scripts for exact current commands.

## Current repository and work state — 2026-12-22
- Live default branch `main`: `f5dc318fea84b5a448dd99b1025d8f078aa25cff`; canonical development branch `develop`: `32b75892b03302dca680eb81665aaecdd812bc77` (remote heads read 2026-12-22).
- Authorized self-hosted MySQL acceptance branch: `security/remediate-composer-advisories` at `cf9f575646c58e37804aef85919e2ff812e142cd`; run [51021473944](https://github.com/telar-lab/otragh/actions/runs/51021473944), job `157522296083`, SUCCESS on 2026-12-22. It passed 397 non-MySQL tests (2386 assertions) and all three MySQL gates (Gate 1: 4 tests/22 assertions; Gate 2: 1/9; Gate 3: 2/14) with the disposable MySQL tmpfs configuration. The remediation `composer.lock` is intentionally not committed; Issue #295 remains OPEN and needs a separate, reviewed PR.
- PR #296 (private runner smoke) is OPEN/CLEAN at head `0e886ebd79b701f490778e65710e2b188bc93f57`; PR #294 (CI auth docs) is OPEN/CLEAN at `1c0f96bd9ec3ad419210dbbd1ca887acf3093d35`; PR #293 (restrict secret-bearing/release workflows to trusted refs) is OPEN/UNSTABLE at `23783a0bc05f8db99ca79558dd3d85c3b5fce5a6`. The PR #293 failing checks are the GitHub-hosted billing/spending-limit annotation, not test failures.
- Historical UI PRs #272 (POS quantity card) and #278 (courier motorcycle icon) are MERGED; they are no longer active Draft tasks. Release, Staging and Production controls remain frozen as recorded below.
- MSI runner `msi-wsl-otragh` is online/idle with labels `self-hosted, Linux, X64, otragh, telar-msi, linux-ci, msi`; the Mac runner `telar-private-ci-otragh` remains offline. Keep `telar-msi` pins until Mac parity and runner labels are verified.
- Frontend local validation on the `cf9f575` branch snapshot using Node.js `24.24.0` / npm `11.21.3` (2026-12-22): `npm ci` PASS (29 s); `npm run lint` (`tsc --noEmit`) PASS (9 s); `npm test` PASS — 181 tests / 42 suites / 0 failed (5.37 s); `npm run build` PASS (13.35 s, `dist` 4,318,238 bytes; Vite chunk-size warnings only); `npm audit` = 3 moderate, 0 high/critical. This is local snapshot evidence only; it does not approve merge/deploy and does not replace exact-head CI checks.
- CI continuity work is tracked separately in Engineering System Issue #29. This does not block implementation work, but unexecuted tests must never be reported as PASS.
- Current native GitHub branch protection was not verified as enabled in the latest recorded checks; manual compensating controls apply. Do not claim Required Checks or native branch protection are active without fresh evidence.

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
**Authorized now:** bounded Otragh product development under the above controls, on focused branches/PRs; the current task, Issue/PR and exact scope must be recorded in the repository.

**Not authorized:** merge, release packaging, Staging deployment/QC dispatch, Production promotion/deploy, Production DB/backup/restore changes, cPanel/Cron/env changes, real payment/SMS, external spending, public publication, access/permission changes or secret rotation.

Any such action requires separate owner approval identifying the exact action, target environment, version/SHA and scope.
