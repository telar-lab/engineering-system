# Project Engineering Profile — Otragh

**ID:** OTRAGH-CORE  
**Version:** 0.2.0  
**Prepared:** 2026-12-14  
**Status:** ACTIVE — OWNER-AUTHORIZED BUG STABILIZATION ONLY  
**Repository:** https://github.com/telar-lab/otragh  
**Execution continuity:** https://app.notion.com/422b73a448ec81f2a8a6fbc8e5d9efd9

## 1. Identity and scope

Otragh is an existing restaurant operations product in Production and used by Morgh Beriyan Otagh (owner-reported). Known modules: Store, Admin, Orders, Customers, SMS, POS, Reports, payment links and customer account.

Current authorization is limited to the owner-reported bug stabilization and correction program recorded in Otragh Issues #97, #83, #27, #29, #158 and new Issues #269–#275. No unrelated feature expansion or broad redesign is authorized by this scope.

## 2. Verified technical baseline

| Area | Verified current context |
|---|---|
| Repository | telar-lab/otragh (private; connected GitHub session has admin/push) |
| Frontend | React + TypeScript + Vite |
| Backend | Laravel 13 / PHP |
| Database | MySQL; CI includes MySQL 8.4 |
| Main | 4384f04ef1d15c49d7907fb74c78710365d78b42 |
| Develop | 59e0292d3c8a03f98f8b68ff7249ac6f78b7a1d3 |
| Production package SHA | bcf21678f2268abaea0b6fdab5a3d7e8663bc81a |
| Production source SHA | f4f0c9c19be380e145de57523004a31ec090b365 |
| Production build run | 48371115257 |
| Production promotion run | 48378607199 |
| Hosting | cPanel deployment topology is project-specific; current production document-root/routing and runtime configuration must be reverified before any operational action. |

The branch API currently reports native branch protection disabled on main and develop. PR/review/CI rules are manual compensating controls, not platform-enforced protection.

## 3. Owner authorization — 2026-12-14

The owner explicitly authorized:
- inspect and reconcile reported bugs against existing open Issues;
- update matching Issues rather than creating duplicates;
- close only issues proven resolved, duplicate or obsolete with evidence and references;
- develop approved bug fixes on branches based on develop;
- add regression tests, run CI, and maintain GitHub/Notion/project documentation;
- prepare a version for Staging verification after development and quality gates.

This authorization does **not** authorize:
- direct pushes to develop/main/deploy branches;
- merging without required review and exact-head CI evidence;
- Staging actions that trigger real payment, real SMS, customer messaging, production data writes or external side effects;
- Production deployment, Production configuration changes, destructive migrations, real payment/refund, real SMS, secret/access changes, cPanel/Cron/env mutation or data export/deletion.

Staging runtime testing must use a pinned SHA, synthetic/test data and disabled real-money/real-message side effects. Any Staging dispatch or operation with external side effects requires a separate action-specific approval. Production requires separate explicit human approval naming exact action, target, artifact/SHA, timing and recovery plan.

Production and deploy/production remain **FROZEN / NO TOUCH** until the applicable release gates and exact approval are satisfied.

## 4. Current stabilization work

### Existing Issues updated to match owner reports
- #97 — invoice editability, reason-required audited corrections and paid-invoice financial adjustment boundary.
- #83 — customer account, payment-link access and financial status.
- #27 — stable customer identity fields in sales history.
- #29 — all-time dashboard/report correctness and payment-ledger completeness.
- #158 — date-range and filter consistency.

### New Issues
- #269 — multi-instance Workspace tabs and isolated POS drafts.
- #270 — customer receivables, receipts, partial allocation and historical reconciliation.
- #271 — horizontal and vertical table scrolling.
- #272 — POS item-card overflow for weight/count controls.
- #273 — measured performance analysis for order creation, invoice modal and general admin delays.
- #275 — replace delivery truck icon with motorcycle/scooter.

### Backlog disposition
- Issue #39 (branch protection) was closed as not planned under the current GitHub Free plan. The branches remain unprotected; this closure does not mean governance enforcement is active. The exception remains documented here and in the register.
- Issue #56 (customer Zibal/card-to-card choice) was closed as not planned for the current release because card-to-card is deferred. Existing implementation is outside this stabilization scope.
- Detailed triage report: https://github.com/telar-lab/otragh/blob/fix/97-invoice-editability-audit-corrections/docs/reports/2026-12-14-owner-bug-stabilization-triage.md

### Current implementation PR
- Otragh PR #274: https://github.com/telar-lab/otragh/pull/274
- Branch: fix/97-invoice-editability-audit-corrections
- State: Draft / not merged / not Staging-tested.
- It addresses per-invoice Snappfood source correction independently from payment method and Payment ledger, and protects invoice totals during metadata-only updates.
- The branch temporarily carries the exact Composer lockfile content from security PR #255 to make the quality gate evaluate against the patched dependency set. Do not merge #274 before #255 is merged; after #255 merges, recheck the diff and remove any redundant lockfile delta if necessary.

## 5. Confirmed findings and known risks

1. The invoice-edit Snappfood checkbox was hard-disabled in AdminDashboard and UpdateAdminOrderRequest rejected source changes. The owner has superseded the old immutable-source rule: manual per-invoice correction is allowed with a valid reason, optimistic version control and Audit. It must not change payment_method or existing Payment rows.
2. OrderService previously recalculated subtotal/total even for metadata-only edits. PR #274 changes recalculation to financial edits only and adds Backend/Frontend regression tests.
3. Paid invoice financial edits remain a separate financial-ledger capability. Payment rows must remain immutable; corrections require an adjustment/credit/debit record and customer balance reconciliation. Issue #270 tracks this. Until implemented, do not imply this capability is available.
4. Historical POS orders with payment_method=online and no Payment ledger may currently be counted as outstanding, because the legacy-unknown classifier only covers cash/pos and the existing Snappfood card-to-card exception. This may explain false customer debt if online was used before gateway activation, but it does not prove every such order was paid. Do not guess a cutoff or backfill; reconcile with production evidence only under separate authorization.
5. Customer account purchase history currently lacks an authenticated, owner-scoped way to recover an active stored payment-link URL after the SMS is deleted. Issue #83 tracks this. Never expose another customer's token or payment details.
6. OrderResource's nested customer payload lacks customer/membership codes; the admin history table relies on a separate customers array for these values. Issue #27 tracks stable identity fields.
7. Dashboard all-time date windows are server-side, but paid_amount/by_method are Payment-ledger-only. Historical orders without ledger rows are omitted from paid method breakdowns. Do not synthesize payments.
8. AdminDashboard performs full-history pagination for orders; DashboardService returns unbounded top-item groups in all-time mode. These are performance candidates, not proven root causes. Invoice modal delay must be measured by API/transaction, React render and modal mount separately.
9. Sales history table has horizontal overflow only and no bounded vertical scroll; POS item cards may overflow their own bounds. Issues #271/#272 track UI correction.

## 6. Risk classification

| Work | Baseline risk | Escalation |
|---|---|---|
| Invoice source/metadata correction | R2 (financial record integrity and audit) | Any financial adjustment/payment is R3 when executed against real money/data |
| Customer payment link/account behavior | R2 (auth, ownership, payment integration) | Real payment or customer messaging is R3 |
| Customer receivables and historical reconciliation | R2 design/build | Production data mutation/backfill is R3 |
| Multi-instance POS drafts | R2 (order state, idempotency, session isolation) | Production release is R3 |
| All-time reports/customer identity | R2 (financial/report integrity) | Production data repair is R3 |
| Table scroll/item card/icon | R1 unless shared navigation/state changes increase blast radius | Production release remains R3 |
| Performance instrumentation/optimization | R2 when payment/order/backend paths are affected | Production profiling/config changes require separate R3 approval |

## 7. Quality and release gates

For each change:
1. Map the owner report to existing Issue(s); update the matching Issue or create a new one only when no match exists.
2. Record current behavior, expected behavior, root-cause evidence, risk, acceptance criteria and dependencies.
3. Create a dedicated branch from the verified develop SHA.
4. Add a failing regression test where practical before implementation; do not claim a test failed unless it actually executed and failed for the expected assertion.
5. Implement the smallest safe change; preserve API, data, payment and customer-history contracts.
6. Run targeted tests, full project CI and exact-head checks. A workflow job with runner_id=0 and no steps is **not** a test result.
7. Obtain independent review and record it; native branch protection is unavailable under the current plan.
8. Prepare a pinned Staging candidate and synthetic-data QC only after build/CI gates. No real payment/SMS.
9. Complete Staging acceptance and release readiness. Production promotion remains blocked until exact action-specific owner approval.
10. Update GitHub Issues/PRs, project docs, AI_CONTEXT, changelog, release handoff, Notion continuity page and this central profile/register/event log.

## 8. Current CI and operational disposition

- PR #274 Actions jobs currently complete as failure before runner allocation: runner_id=0, runner_name empty and steps=[]; one rerun showed the same behavior. The central engineering-system PR #28 shows the same runner_id=0 / steps=[] failure, so this is not isolated to Otragh. GitHub Status currently reports Actions operational and no current incident; exact cause remains unverified. Account-level included compute/budget or runner provisioning must be checked before inferring code failure. No test suite result can be inferred from these runs.
- The PR must remain Draft until a real runner executes the workflow and all quality gates pass.
- No Staging dispatch/runtime QC, real payment, SMS, Production deployment, DB write, cPanel/Cron/env change or Production mutation has been performed under this authorization.
- Existing security PRs #255 (Develop Composer lockfile) and #259 (Main Composer lockfile) remain separate dependencies and must not be bypassed.

## 9. Handoff and continuity

- Project execution log: https://app.notion.com/422b73a448ec81f2a8a6fbc8e5d9efd9
- Current issue/PR evidence is in the Otragh repository.
- Future assistants must read this profile, Otragh AGENTS.md, docs/AI_CONTEXT.md, payment/financial contracts, release handoff and relevant Issue/PR history before acting.
- No assumption about Production credentials, cPanel paths, payment provider configuration or historical payment state is authorized without current evidence.
