# Project Engineering Profile — Dama Gostar Service Platform

**Project ID:** HM-SERVICE-001  
**Profile version:** 1.1.0  
**Status:** PARTIAL — active frontend/backend candidates and automated evidence exist on open PR branches; project conformance, integration, security, operations and release gates remain open  
**Last verified:** 2027-01-01 (UTC+03:30)  
**Repository:** https://github.com/telar-lab/hossein-mahdavi-services  
**Default branch:** main  
**Main HEAD at verification:** a03d92bcb0641ef04a9918cb415603df199d483a  
**Central Engineering System:** v1.0.0 — Approved baseline, untagged  
**Immutable central baseline:** 66d6cc02784a8145c165dcae26908dd74da2dedc  
**Central main observed:** 584fd058583c9cb16449302694009cc468d05386

> This is a dated portfolio snapshot, not a live project dashboard. Re-read the project repository before acting. Open PR branches are candidates and do not become canonical implementation until merged.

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
2. Visitor submits a service request with required name, phone, service, city and area; optional address, description, image and preferred contact time remain optional, subject to the accepted request contract and upload policy.
3. Administrator securely accesses the panel, reviews a request and updates its status under approved transition rules.
4. Administrator manages approved public service, portfolio, blog and general-settings content.

Phase 1 includes Home, About, Services, Service Detail, Portfolio, Portfolio Detail, Blog, Article Detail, Contact, Service Request; admin Login, Dashboard, Requests/Details, Services, Portfolio, Blog and General Settings; server-validated request intake, content management, technical SEO, responsive implementation and a separately authorized Production release.

Explicit exclusions: full CRM, customer accounts, technician dispatch/work orders, scheduling, accounting, inventory, ecommerce, payments, automated SMS delivery, automatic WhatsApp ingestion, mobile app, AI/advanced automation, ongoing SEO services and advertising. A provider-neutral, fail-closed notification outbox/worker candidate exists, but no provider or live messaging is approved. The signed/final agreement takes precedence over repository summaries.

## 3. Capability tailoring and risk

Applicable profiles: corporate/content website; public lead and service-request intake; internal admin operations; file upload/private attachment handling only if approved and supported by verified hosting/storage controls.

Not applicable in Phase 1: ecommerce/payment, SaaS/multi-tenant, AI agent autonomy, accounting/inventory and live automated customer messaging.

Project baseline risk: **R2** because the intended system handles personal contact/request data and includes administrator authentication, authorization and private request access. This is a planning baseline, not a claim that those controls are implemented.

Per-change classification: isolated presentation-only changes may be R1; API/database/auth/privacy/upload changes are at least R2; actual Production release, destructive data operations, access/secret changes or external customer messaging are R3. R3 operations require exact human authorization for action, target, environment, SHA, timing, operator and recovery plan.

## 4. Approved architecture and implementation state

ADR-0001 was merged through PR #37:
- Modular Monolith.
- Frontend: Next.js App Router + TypeScript with SSR/SSG/ISR for public routes.
- Backend: Laravel 13 + PHP 8.4.
- Database: MySQL 8.
- REST JSON API under /api/v1.
- Laravel Sanctum SPA/session authentication.
- Target hosting direction: AzarOnline cPanel.

The purchased hosting plan's exact Node/Passenger/Next SSR support, PHP/MySQL extensions and limits, worker/cron feasibility, storage, isolation, deployment topology and restore path remain partially unverified. Hosting compatibility remains a deployment gate; do not silently replace the approved stack.

### Current GitHub snapshot

- Main HEAD: `a03d92bcb0641ef04a9918cb415603df199d483a`; branch metadata reports `protected=false`. Native required-check enforcement is not established.
- Main contains a partial Next.js application foundation and documentation. The more complete public/admin application and Laravel backend are represented by open PR candidates; do not describe them as merged or canonical.
- PR #79 (public frontend candidate) is open/Draft/unmerged, based on main.
- PR #87 (admin console) and PR #88 (public CMS integration) are stacked behind PR #79/#87.
- PR #85 (API contract) → PR #86 (Laravel request-domain backend) → PR #89 (notification worker) is a separate dependent chain.
- PRs #106/#107/#110 and the later content-governance PRs form additional branches; reconcile base/head ancestry before any merge. Do not merge children before parents or assume mergeable status proves safe integration.

### Exact-head evidence rechecked on 2027-01-01

- PR #110 head `8fac79f9598d9cff0b2b4dfb9e2f05e515ebec63`: Web Quality #52941649839, Browser Quality #52941649824 and Documentation Integrity #52941649831 all SUCCESS. This is automated candidate evidence only, not live Laravel/MySQL/Sanctum integration, manual UX acceptance or release approval.
- PR #86 head `ab7fe13a5f031403a9dcd3722b57fd2440bc2471`: PHP 8.4 domain checks, MySQL 8 integration tests and Documentation Integrity all SUCCESS. **Merge blocker:** `apps/api/composer.lock` is absent and CI uses `composer update`; deterministic installation from a committed lockfile is not proven.
- PR #113 head `084921ff18e88e92757d16d51bf4a34c59fa29c4`: PHP 8.4, MySQL 8 and Documentation checks SUCCESS.
- PR #115 head `c27c5abbd15444e47633b54fc0903b6976349a0d`: Web, Browser and Documentation checks SUCCESS.
- PR #116 head `30f6388f08a1825251a007f792cb6fce1fb74c20`: PHP 8.4, MySQL 8 and Documentation checks SUCCESS.
- PR #106 head `15e87d6495f9c0300c482293ed05ec22fd4b4940`: Web and Browser checks SUCCESS; recorded browser result 95 passed / 4 expected skips.
- A pass applies only to the exact SHA and checks listed. Any later commit/base update requires fresh exact-head validation.

## 5. Data, security and operations

Planned request data includes full name, phone, service, city and area; optional address, description, image and preferred contact time. Admin account/session data will also be processed. Treat request records and attachments as confidential personal data; do not copy real customer records into Git or test fixtures.

Issue #42 remains OPEN / BLOCKING. Required evidence includes:
- lawful basis, privacy notice, controller/processor responsibilities, retention/deletion/export and incident handling;
- Sanctum session/cookie, CSRF, CORS, trusted proxy, login abuse/rate limits, session expiry/recovery and admin bootstrap;
- Dama/Otragh process, filesystem, secrets, database, network and resource isolation on shared hosting;
- exact AzarOnline Node/Passenger/Next SSR, PHP/MySQL/runtime limits and deployment/rollback method;
- private media storage, access, MIME/size/dimension policy, scanning/processing, retention and restore;
- notification worker/provider ownership and controls (no live provider or send);
- backup/restore, monitoring/logging, incident response and rollback.

A host capability dossier in project records reports cPanel 136.0.28, PHP 8.4, MySQL 8.0.34, memory_limit 128 MB, no usable SSH/Terminal, Git HTTPS, File Manager, backups and a one-minute cron minimum. This does **not** establish Dama-specific Next.js SSR, process/filesystem isolation, private storage, worker viability or successful restore. Verify those independently before deployment.

No Production personal data or secrets were inspected. No Production authorization is granted.

## 6. Engineering System adoption evidence

The project-local adoption records are canonical in the project repository:
- Project Profile: `docs/project-profile.md`
- Control Register: `docs/engineering/control-register.md`
- Dependency Register: `docs/engineering/dependencies.md`
- Engineering Event Log: `docs/engineering/event-log.md`
- Current Handoff: `docs/handoff/current.md`

Adoption PR #46 merged as `2ef150310348c7b585989d79f9edb0cfd68868ef`. Follow-up PR #47 merged as `7a9251fce64948454b7a66eb9c5fb9ce48b5b3fe`. The project pins central v1.0.0 immutable baseline SHA `66d6cc02784a8145c165dcae26908dd74da2dedc`, labelled Approved baseline — untagged.

Central POL-19 and POL-20 are effective addenda. POL-19 requires GitHub-hosted runners only; POL-20 requires documentation-first, targeted reads, exact evidence, autonomous reversible work within scope, and human approval for high-impact actions. Relevant central Skills include agent-operating-protocol, product-management, software-architecture, ux-ui-engineering, frontend-engineering, backend-engineering, quality-engineering, security-engineering, devops-sre, release-management and documentation-engineering.

Project-local Skill adoption and the exact set pinned in the canonical project main must be verified from the current project repository; a Skill copy on an unmerged PR branch is not proof of canonical adoption. Do not silently replace the existing project pilot or sync unapproved central Skills.

Project conformance remains **PARTIAL** pending independent evidence for applicable controls. A merged adoption record does not mean all controls are Verified.

## 7. Current delivery governance and next gates

- **Issue #76** is the overarching quality-first Phase 1 roadmap (M0–M7); no fixed Production date is promised.
- **Issue #94** is the active local-first frontend conformance sprint and remains OPEN / NOT ACCEPTED.
- **Issue #105** is the 28-row Phase 1 requirement-to-implementation/evidence matrix; each row must be reconciled against source, test, exact SHA, manual and client/owner evidence.
- **Issue #42** is the independent P0 release/security/runtime/hosting blocker.
- **Issue #33** tracks main branch protection; main currently reports `protected=false`.

Execution order:
1. Reconcile stale mainline Project Status, handoff, control/dependency/event registers and Sprint #94 regression baseline against current live GitHub state. Preserve history and append superseding evidence.
2. Complete Sprint #94's independent frontend review: #109/#111 request/dashboard acceptance; #104 owner-device reproduction; #112 page/editor/content/SEO/redirect conformance; #105 traceability; #108 qualified revision-bound technical review before article publication.
3. Resolve PR #85 → #86 → #89 safely. Generate a real Composer lockfile in a controlled GitHub-hosted workflow; commit it, require it in CI, use `composer install`, and rerun exact-head PHP/MySQL/Docs. Never fabricate the lockfile.
4. Close Issue #42's privacy, hosting, isolation, auth, private media, worker/provider, backup/restore, monitoring and rollback gates with named owners and evidence.
5. Integrate real Laravel/MySQL/Sanctum vertical slices only after their contracts and security decisions are accepted.
6. Staging requires separate explicit owner go-ahead after prerequisites. Production requires successful Staging tests, independent/client acceptance and a separate exact SHA/target/operator/timing approval.

### Deployment and branch-push boundary

The project has an explicit owner restriction: no new Vercel Preview or Production deployment, alias change or project-setting mutation without explicit owner approval. Branch pushes may trigger Preview builds; the Preview-suppression setting has not been independently verified. Do not push a new SHA or trigger deployment until the owner authorizes the exact action/SHA or suppression is verified. This restriction does not block read-only audit, issue/Notion planning, detached preparation, or other safe non-deployment work.

Overall outcome remains **PARTIAL**. No merge, Staging activation, Production deployment, DNS/alias/hosting mutation, provider activation or public intake activation is implied by this profile.
