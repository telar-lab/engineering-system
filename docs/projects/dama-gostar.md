# Project Engineering Profile — Dama Gostar
**ID:** HM-SERVICE-001 | **Version:** 0.1.0 | **Prepared:** 2026-12-10  
**Status:** Partially populated — discovery/readiness only  
**Repository:** https://github.com/telar-lab/hossein-mahdavi-services  
**Brand branch:** `assets/dama-gostar-brand` | **Known draft PR:** [#32](https://github.com/telar-lab/hossein-mahdavi-services/pull/32)

## Identity & governance
- Client project / business website and service platform.
- Customer approver, business owner, technical owner, support contact: Not verified; confirm in project workspace.
- Business hours: 08:00–20:00 (confirmed).
- Requirements/design documentation exists. Prior project record reports ~36 documents; reconcile current repository before relying on count/completeness.
- Exact approved scope, non-goals and contract acceptance reference: verify in project workspace.

## Product & architecture
- Proposed backend baseline from prior planning: Laravel 13, PHP 8.4, MySQL 8, Sanctum, REST `/api/v1`, Modular Monolith.
- Proposed frontend: Next.js / TypeScript with SSR/SSG/ISR.
- These are proposed decisions to reconcile, not verified deployed runtime facts or approved ADRs.
- Current repository tree, default branch, commit SHA, runnable source, API/data contracts and integrations: re-verify in dedicated project conversation.

## Environment & release
- Hosting plan/provider, cPanel Node.js support, runtime versions, PHP extensions, SSH/Composer, process manager and deployment: Unknown / not verified.
- Domain/DNS/SSL, storage/uploads, DB access, cron, queues/workers, backups and restore: Unknown / not verified.
- Application CI, automated tests, Staging and Production deployment: Not evidenced as implemented.
- Production release: Not authorized by this profile.

## Security, quality & operations
Auth/security design is documented in project artifacts; implementation review requires repo verification. Data classification, retention/deletion, secrets, MFA, threat model, tests, monitoring, incident contacts, support SLA, RPO/RTO: Not verified. No production AI automation scope verified.

## Readiness gates
1. Verify repository and reconcile project documents.
2. Confirm hosting/runtime capability with provider/control-panel evidence.
3. Approve ADRs for frontend/backend topology, auth/session, storage, deployment and background jobs.
4. Define CI, automated tests and Staging.
5. Complete security, data, backup/restore and operational ownership.
6. Obtain explicit implementation and separate Production approvals.

## Risks & next review
Hosting may not support the proposed stack; runtime/process constraints remain unknown; runnable app/CI/test/Staging evidence is absent from current record; accountable owners and acceptance authority need confirmation. Next review after repo + hosting verification.
