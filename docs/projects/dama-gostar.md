# Project Engineering Profile — Dama Gostar Service Platform

**Project ID:** HM-SERVICE-001  
**Profile version:** 1.0.0  
**Status:** PARTIAL — project-local adoption records merged; applicable controls and dependencies remain unverified  
**Repository:** https://github.com/telar-lab/hossein-mahdavi-services  
**Default branch:** main  
**Main SHA at latest project verification:** 7a9251fce64948454b7a66eb9c5fb9ce48b5b3fe  
**Central Engineering System:** v1.0.0 — Approved baseline, untagged  
**Immutable central baseline:** 66d6cc02784a8145c165dcae26908dd74da2dedc  
**Central main observed:** 0fa89419c6a5965b3920a72350006d34ce23c131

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

At the latest assessment:
- main contains documentation, ADR-0001, documentation-quality workflow and project-local adoption records; it does not yet contain the frontend application.
- PR #45 (feat/44-phase1-application-foundation) is Draft/open/unmerged. Web Quality run #48950483920 passed on exact head 4676b33f0aabbeacb82118ca68beee6a45ae6b87.
- PR #45 has no package-lock.json; its workflow uses npm install. Deterministic installation and npm ci remain outstanding.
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
- PR #45 / Issue #44: frontend foundation remains Draft; lockfile, npm ci and browser/accessibility QA remain.
- Purchased hosting plan, domain/DNS/SSL, Staging, monitoring, backups and support ownership remain unverified.

Overall outcome remains **PARTIAL**. The project is not declared compliant or Production-ready. Next review after the above dependencies change and exact evidence is refreshed.


## Company Portfolio & Project Operations — 2027-01-01

- Company Portfolio record: https://app.notion.com/p/448b73a448ec8131b7a4fa4e6abf6485
- Company operating standard: [POL-21 — Project Operations & Portfolio Management](../34-project-operations-management.md).
- GitHub Project execution board: **NOT CREATED / NOT VERIFIED** as of 2027-01-01; follow central [Issue #58](https://github.com/telar-lab/engineering-system/issues/58).
- Canonical execution records remain this repository's Issues, PRs, CI, milestones and project handoff. Do not duplicate tasks in Notion.
- Client-facing reporting must be rebuilt from live issue/PR and exact-SHA QA evidence; this central profile's historical checkpoints are not current delivery proof.
- POL-19 GitHub-hosted CI correction [PR #121](https://github.com/telar-lab/hossein-mahdavi-services/pull/121), POL-21 [PR #122](https://github.com/telar-lab/hossein-mahdavi-services/pull/122), ACDP [PR #123](https://github.com/telar-lab/hossein-mahdavi-services/pull/123) and evidence synchronization [PR #125](https://github.com/telar-lab/hossein-mahdavi-services/pull/125) merged. Current main SHA `0b9c786190e78f665ab179c241b479ba5e3934c1`; exact-head and post-merge Documentation Quality PASS.
- Issue #42 remains open for runtime/privacy/security/hosting; PR #119 Backend Quality failure and PR #110 Browser E2E remain product delivery follow-ups. No Staging/Production/client acceptance inferred.
- GitHub Project execution board remains NOT CREATED / NOT VERIFIED; central adoption tracker is Issue #58.


## Public Repository Exposure Boundary — 2027-01-01

- Repository visibility: **PUBLIC** (verified through GitHub metadata on 2027-01-01; `private=false`).
- Apply central [POL-07 Public Repository Data-Handling Standard](../36-public-repository-data-handling.md) to all source files, Git history, Issues, PRs, comments, releases, assets and artifacts.
- Do not place secrets, personal contact data, customer records, client-confidential requirements/contracts, private infrastructure details or unapproved client-identifying information in this repository or its public Issues/PRs.
- Internal GitHub Projects should remain Private; this does not privatize linked public-repository content.
- Company-wide public-exposure review is open in [Engineering System Issue #67](https://github.com/telar-lab/engineering-system/issues/67). Findings are not yet fully audited; do not infer repository safety from the absence of filename-pattern matches.
