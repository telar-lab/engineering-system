# Project Engineering Profile — Otragh
**ID:** OTRAGH-CORE | **Version:** 0.1.0 | **Prepared:** 2026-12-10  
**Status:** HANDOFF COMPLETE — PAUSED (owner instruction)  
**Repository:** https://github.com/telar-lab/otragh

## Identity & scope
Existing restaurant operations software product; owner history states it is in production and used by Morgh Beriyan Otragh. Known modules: Store, Admin, Orders, Customers, SMS, POS, Reports. Named production/system owner and support contact: Not verified here.

## Technical baseline
- Prior known working branch: `develop`; exact current HEAD/default branch must be re-verified before any future work.
- Frontend context: React/Next.js/JavaScript/TypeScript ecosystem. Backend was previously described as "other"; exact framework/runtime/version require inspection.
- Data model, tenancy, API contracts, integrations and architecture ADRs: Not verified.
- Prior hosting context included cPanel and reported SSH limitations; verify current facts. These constraints are Otragh-specific and must not be generalized.

## Operations & controls
Production use is known from owner history; current health, release SHA, CI, tests, deployment, backups, restore, monitoring and incident readiness are not verified. SMS/POS/customer/order data require elevated review for any future change. Data classification, access controls, provider configuration, secret handling, retention, support hours and RPO/RTO: Not verified.

## Authorization
No code changes, refactors, redesigns, deployments or operational actions are authorized now. Resume only under a separate explicit owner scope. Any future work begins with current-state inspection, risk classification and exact authorization.
