# Project Engineering Profile — Dama Gostar Service Platform

**Project ID:** HM-SERVICE-001  
**Profile version:** 1.1.0  
**Profile updated:** 2026-12-22  
**Status:** PARTIAL — project-local adoption records merged; applicable controls and dependencies remain unverified  
**Repository:** https://github.com/telar-lab/hossein-mahdavi-services  
**Default branch:** main  
**Main SHA at latest project verification:** 6e49e40ab1dfbee821df5b9577b42cce0fabeca3  
**Central Engineering System:** v1.0.0 — Approved baseline, untagged  
**Immutable central baseline:** 66d6cc02784a8145c165dcae26908dd74da2dedc  
**Central main observed:** 67de0bb7092fce824727f2dee9162d0d59aedb22

## 1. Identity and authority

- Project: Dama Gostar Service Platform / دما گستر.
- Client/business context: Hossein Mahdavi Services Platform. Legal entity and contract authority must be verified against the signed agreement.
- Business-content source recorded in project documentation: Amirhossein Mahdavi. This does not by itself establish client approval authority.
- Delivery organization: Telar Otragh Lab.
- Company Engineering System Owner: Mohammad Goli Talari.
- Project Product Owner/day-to-day approver: UNKNOWN / verify in project agreement.
- Client acceptance/publication authority: UNKNOWN / verify in signed agreement.
- Technical Owner/release operator: project-specific assignment pending confirmation.
- Data Owner/custodian: client ownership is the documented principle; exact contractual allocation pending.
- Support/incident contact: UNKNOWN.

Do not infer client acceptance authority, legal signing authority, data-processing responsibility or release authority from repository permissions.

## 2. Product and scope

Outcome: Persian, RTL, responsive service website with a basic single-administrator panel for service-request intake and public content management.

Critical journeys:
1. Visitor discovers a service and reads accurate information.
2. Visitor submits a service request with required name, phone, service, city and area; optional address, description, image and preferred contact time remain optional.
3. Administrator securely accesses the panel, reviews a request and updates its status under approved transition rules.
4. Administrator manages approved public service, portfolio, blog and general-settings content.

Phase 1 includes Home, About, Services, Service Detail, Portfolio, Portfolio Detail, Blog, Article Detail, Contact, Service Request; admin Login, Dashboard, Requests/Details, Services, Portfolio, Blog and General Settings; server-validated request intake, content management, technical SEO, responsive implementation and a separately authorized Production release.

Explicit exclusions: full CRM, customer accounts, technician dispatch/work orders, scheduling, accounting, inventory, ecommerce, payments, automated SMS, automatic WhatsApp ingestion, mobile app, AI/advanced automation, ongoing SEO services and advertising. The signed/final agreement takes precedence over repository summaries.

## 3. Capability tailoring and risk

Applicable profiles: corporate/content website; public lead and service-request intake; internal admin operations; file upload/private attachment handling (planned).

Not applicable in Phase 1: ecommerce/payment, SaaS/multi-tenant, AI agent autonomy, accounting/inventory and automated customer messaging.

Project baseline risk: **R2** because the intended system handles personal contact/request data and includes administrator authentication, authorization and private request access. This is a planning baseline, not a claim that those controls are implemented.

Per-change classification: isolated presentation-only changes may be R1; API/database/auth/privacy/upload changes are at least R2; actual Production release, destructive data operations, access/secret changes or external customer messaging are R3. R3 operations require exact human authorization for action, target, environment, SHA, timing, operator and recovery plan.

## 4. Approved architecture and implementation state

ADR-0001 was merged through PR #37:
- Modular Monolith.
- Frontend: Next.js App Router + TypeScript with SSR/SSG/ISR.
- Backend: Laravel 13 + PHP 8.4.
- Database: MySQL 8.
- REST JSON API under /api/v1.
- Laravel Sanctum SPA/session authentication.
- Target hosting direction: AzarOnline cPanel.

The purchased hosting plan and exact Node/PHP runtime, extensions, process model, workers, storage, DB version and deployment topology are not verified. Hosting compatibility remains a deployment gate, not permission to silently replace the approved stack.

At the latest assessment (2026-12-22):
- `main` at `6e49e40ab1dfbee821df5b9577b42cce0fabeca3` contains documentation, ADR-0001, documentation-quality workflow and project-local adoption records; it does not yet contain the frontend application.
- PR #61 (`ci/docs-quality-self-hosted-2026-12-21`, head `4d2edbd5fe4f8b33be56bf5d8f00aee87e7f949f`) is OPEN/non-draft/UNSTABLE. Its self-hosted Documentation integrity check succeeded; the remaining UNSTABLE status comes from the external Vercel preview deployment reporting blocked, not from a documentation-validator failure.
- PR #45 (`feat/44-phase1-application-foundation`, head `863a42e79ab88b879759bb9e8ba09314cf3de989`) is Draft/OPEN and mergeStateStatus `DIRTY` (conflicting; needs rebase/resolution). It contains the Next.js 16 / React 19 / TypeScript 5.9 foundation with `package-lock.json`; the earlier statement that no lockfile exists is obsolete. Hosted quality checks remain FAILURE because of the GitHub-hosted billing/spending-limit block recorded on 2026-12-12.
- Local snapshot verification of PR #45 head `863a42e79a` with Node.js `24.24.0` / npm `11.21.3` (2026-12-22): `npm ci` PASS (75 s); `npm test` PASS — 25 tests / 0 failed (162 ms; `MODULE_TYPELESS_PACKAGE_JSON` warning); `npm run lint` (ESLint) PASS (5 s; deprecated ESLint 9.39.5 warning); `npm run typecheck` PASS (2 s); `npm run build` (Next.js) PASS (30 s; 11 routes); `npm audit` 0 vulnerabilities. This is local snapshot evidence on a conflicted Draft branch, not a merge/release approval.
- Browser, responsive, keyboard, screen-reader and visual QA have not been evidenced.
- No Laravel application, migrations, live API, admin authentication, Staging environment or Production deployment is evidenced on main.

## 5. Data, security and operations

Planned request data includes full name, phone, service, city and area; optional address, description, image and preferred contact time. Admin account/session data will also be processed. Treat request records and attachments as confidential personal data; do not copy real customer records into Git or test fixtures.

Retention, deletion, anonymization, export, backup retention and incident-notification responsibilities remain PENDING OWNER/CONTRACT DECISION. Admin auth, session topology, CSRF/CORS, cookies, rate limits, upload constraints, private attachment authorization and recovery remain open under Issue #42 / PR #43.

No production personal data or secrets were inspected in the baseline audit. Hosting plan, domain/DNS/SSL, monitoring, backups/restore, support ownership and incident response remain unverified. No Production authorization is granted.

## 6. Engineering System adoption evidence

The project-local adoption records are canonical in the project repository:
- Project Profile: docs/project-profile.md
- Control Register: docs/engineering/control-register.md
- Dependency Register: docs/engineering/dependencies.md
- Engineering Event Log: docs/engineering/event-log.md
- Current Handoff: docs/handoff/current.md

Adoption PR #46 merged as 2ef150310348c7b585989d79f9edb0cfd68868ef. Exact-head Documentation Integrity run #48964921908 and post-merge run #48965037651 succeeded.

Follow-up bookkeeping PR #47 merged as 7a9251fce64948454b7a66eb9c5fb9ce48b5b3fe. Exact-head run #48965117288 and post-merge run #48965166007 succeeded.

The project pins central v1.0.0 immutable baseline SHA 66d6cc02784a8145c165dcae26908dd74da2dedc, labelled Approved baseline — untagged. No central policy exception is requested.

## 7. Current blockers and next gates

- Issue #33: main branch protection remains disabled; current GitHub metadata reports protected=false. Manual PR/review/CI is not platform enforcement.
- Issue #35 / PR #38: UX/design audit and final palette, typography, contrast and rendered QA remain open.
- Issue #42 / PR #43: DB/API/privacy/security contract decisions remain open; backend, migrations and auth implementation must wait.
- PR #32, #34 and stacked PR #41: approved brand/content changes remain in open PRs and are not yet canonical on main.
- PR #45 / Issue #44: frontend foundation remains Draft and DIRTY; the lockfile is present and local `npm ci`/lint/typecheck/test/build pass on the snapshot, but conflict resolution, exact-head CI, browser/accessibility/visual QA and review remain.
- PR #61: self-hosted documentation integrity passes, while the external Vercel preview status is blocked; owner must decide whether to resolve or accept that external check before any merge review.
- Purchased hosting plan, domain/DNS/SSL, Staging, monitoring, backups and support ownership remain unverified.

Overall outcome remains **PARTIAL**. The project is not declared compliant or Production-ready. Next review after the above dependencies change and exact evidence is refreshed.
