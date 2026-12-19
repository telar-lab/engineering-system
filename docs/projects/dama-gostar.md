# Project Engineering Profile — Dama Gostar Service Platform

**Project ID:** HM-SERVICE-001  
**Profile version:** 1.0.0  
**Status:** PARTIAL — project-local adoption records merged; applicable controls and dependencies remain unverified  
**Repository:** https://github.com/telar-lab/hossein-mahdavi-services  
**Default branch:** main  
**Main SHA at latest project verification:** 33907cfbfaf1c43c4113af0ccab1c00b4fbdd73a  
**Central Engineering System:** v1.0.0 — Approved baseline, untagged  
**Immutable central baseline:** 66d6cc02784a8145c165dcae26908dd74da2dedc  
**Central main observed:** df110635a40baf91b601a75497623dbf42658a27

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

At the latest source-read assessment (2026-12-14; see project PR #49 and `docs/engineering/MAINLINE-DRIFT-RECONCILIATION-2026-12-14.md`):
- main at `33907cfbfaf1c43c4113af0ccab1c00b4fbdd73a` contains only a partial source footprint: `src/app/about/page.tsx` and `tests/editorial-activity-layout.test.mjs`; no package manifest/lockfile, Web/Browser workflows or complete frontend application are on main.
- Two commits after prior main `7a9251fce64948454b7a66eb9c5fb9ce48b5b3fe` have no associated PRs in GitHub's commit-to-PR endpoint. Their origin/approval is UNKNOWN; they are recorded as unlinked mainline commits and a process deviation pending attribution.
- PR #45 remains Draft/open at `863a42e79ab88b879759bb9e8ba09314cf3de989`. It contains the Next.js foundation, package.json/package-lock, Web/Browser workflows and tests. Its base SHA is `7a9251f...`; current main has two commits absent and GitHub reports `mergeable_state=dirty` / `mergeable=false`.
- Historical green code evidence at `165ab6fac15ebd5feba79cf639ab4e4e04f69d5e` does not apply to current PR #45 head. Current exact-head jobs fail before steps/logs; NOT VERIFIED.
- PR #48 is Draft/open at `b366b44f6bbb47700f2f6ecf7f441f332b7fb662`, stacked on PR #45. It contains material Art Direction v2 UI changes and provisional local Skills; G4 design handoff remains BLOCKED and no further material UI work should proceed until accepted handoff.
- PR #43 is Draft/open at `7b647760036b46856249d899ab993f0393595db9`; DB/API contract reconciliation remains branch-only. Contract freeze is BLOCKED.
- No Laravel application, migrations, live API, admin authentication, request persistence, Staging evidence or authorized Production release is established on main.
- Main Documentation Quality #321 and current PR #43/#45/#48 workflows failed before exposing executable steps/logs. No current exact-head test/build/browser/accessibility PASS is established.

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
- PR #45 / Issue #44: frontend foundation remains Draft; lockfile, npm ci and browser/accessibility QA remain.
- Purchased hosting plan, domain/DNS/SSL, Staging, monitoring, backups and support ownership remain unverified.

Overall outcome remains **PARTIAL**. The project is not declared compliant or Production-ready. Next review after the above dependencies change and exact evidence is refreshed.


## Live source and PR reconciliation — 2026-12-14

The project repository was freshly re-read after the previous profile snapshot. Main advanced from `7a9251fce64948454b7a66eb9c5fb9ce48b5b3fe` to `33907cfbfaf1c43c4113af0ccab1c00b4fbdd73a` through two commits with no associated PRs: `50bdc5b8f4caa60432bccdc61e6dcfa48443a0fc` and `33907cfbfaf1c43c4113af0ccab1c00b4fbdd73a`. Their origin and approval remain UNKNOWN. The new mainline source/test footprint is incomplete and is not a runnable application snapshot.

PR #45 is dirty/non-mergeable against current main; PR #48 is stacked on #45 and G4 design handoff remains blocked; PR #43 contract changes remain unmerged. Exact-head Actions on current branches fail before steps/logs. The project main branch remains unprotected. See the project R0 audit PR #49 and its detailed evidence record.

The previous statement that PR #45 had no package lock is superseded: `package-lock.json` and `npm ci` exist on the PR branch, not on main. The previous statement that no application source existed anywhere is also superseded: partial source exists on main, and the complete frontend foundation exists on the unmerged PR #45 branch. Neither fact establishes an accepted, merged or verified application.


## PR #43 exact-head update — 2026-12-14

The contract branch received a final append-only Event Log correction for the canonical admin route. Current head is `7b647760036b46856249d899ab993f0393595db9`. Documentation Quality #432 (`49277905573`) failed before steps/logs; no validator execution is evidenced. PR #43 remains Draft/open and contract freeze remains BLOCKED.


## Latest project PR head refresh — 2026-12-14

- PR #43: `7b647760036b46856249d899ab993f0393595db9`; Documentation Quality #442 (`49278799637`) failed before steps/logs.
- PR #48: `0dca3a9afca2f63cd82a3421927f4064d4052faf`; Web #383 (`49278666744`), Docs #438 (`49278666835`), Browser #297 (`49278666914`) failed before steps/logs.
- Project audit PR #49: `0a27c7b091b2f3c7f2ded3b91bfa209baa9d503d`; Docs #445 (`49278991852`) failed before steps/logs.
- All job records expose no executable steps or logs. Exact-head validation remains NOT VERIFIED; no PASS is claimed.


## PR #48 handoff refresh — 2026-12-14

PR #48 current head is `0dca3a9afca2f63cd82a3421927f4064d4052faf`. The branch handoff was corrected to state that public UI source changes are present but unaccepted while G4 remains blocked. No workflow run has yet been returned for this new exact head; previous Web #383, Docs #438 and Browser #297 failed before steps/logs. Do not claim validation PASS.


## Phase 1 owner decision pack — latest project head

PR #43 current head `7b647760036b46856249d899ab993f0393595db9` includes an unsent draft `docs/04-architecture/PHASE-1-CLIENT-DECISION-REQUEST-2026-12-14.md`. It is not sent or approved. Documentation Quality #449 (`49279275542`) failed before steps/logs; no validator execution is evidenced. Project audit PR #49 current head is `ed2c92e28fd40ebf10f028da403c9cd4d4b94240`; no workflow run has yet been returned for this new head.
