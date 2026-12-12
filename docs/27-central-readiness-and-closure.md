# Central Readiness, Pilot Execution and Portfolio Closure Gates

**Record ID:** CENTRAL-READINESS-2026-12-12  
**Prepared:** 2026-12-12  
**Applies to:** All current and future Telar Otragh Lab projects  
**Approved policy baseline:** v1.0.0 — `66d6cc02784a8145c165dcae26908dd74da2dedc`  
**Live central main at preparation:** `bfc718183bde4e68ac41dd1c8292a2fa760fd694`  
**Latest post-merge Documentation Quality evidence:** run `48960363117` — success on the live main SHA.

## 1. Decision

The central Engineering System design and policy-approval prerequisite is complete. POL-00–POL-18 and the supporting adoption, risk, tailoring and lifecycle standards are approved and effective. No further central policy redesign is a prerequisite for starting project work.

The remaining central Issues are execution/portfolio tracking records, not a request to create another central framework:

- Issue #3 tracks execution and retrospective of the two selected complementary adoption pilots.
- Issue #16 tracks adoption coverage across the complete current and future project portfolio.

Neither Issue may be closed merely because the central standards, templates or this record exist.

## 2. Current authoritative state

- Immutable approved policy baseline: `66d6cc02784a8145c165dcae26908dd74da2dedc`.
- Live `main` at preparation: `bfc718183bde4e68ac41dd1c8292a2fa760fd694`.
- PR #18 (portfolio baseline audit) merged: `e4a6fb02bb5b4f7391a3dea3e95ecf2179d06a03`.
- PR #20 (process-deviation reconciliation) merged: `78ede032c15141f5616699cd6e6210ae526b91be`.
- PR #21 (final deviation-closure bookkeeping and README audit navigation) merged: `bfc718183bde4e68ac41dd1c8292a2fa760fd694`.
- PR #21 exact-head Documentation Quality run #48960310291 passed on `66def594f6ee79be10d5b8b17fd33dc209551be0`; post-merge run #48960363117 passed on current main.
- Native branch protection remains unavailable/not enabled for this private GitHub Free repository; `main.protected=false`. The documented manual branch → PR → review → exact-head CI → merge → post-merge verification procedure is compensating process, not platform enforcement.
- No GitHub tag/release has been published for v1.0.0; adoption uses the exact immutable baseline SHA above.
- The direct-push deviation after PR #18 remains transparently recorded as a process deviation; PRs #20 and #21 completed its documented reconciliation. It is not retroactively described as PR-reviewed or CI-validated.

## 3. Pilot portfolio and boundaries

| Project | Pilot role | Current disposition | Authorized next work |
|---|---|---|---|
| Dama Gostar / HM-SERVICE-001 | Delivery-engineering pilot | PARTIAL | Dedicated workflow: refresh repo/PR/CI state, complete local adoption records, verify architecture/hosting/environment gates, then bounded R1 work only when authorized. |
| Sania Elevator / SANIA-ELEVATOR | Discovery-governance pilot | PARTIAL | Dedicated workflow: map existing governance records, add local control/dependency records, obtain authorized client Discovery responses and MVP decision. No feature implementation before approval. |
| Otragh / OTRAGH-CORE | Excluded while paused | NOT ASSESSED | No code, PR, issue, deployment or configuration change without a new explicit owner instruction. |
| Banoye Shomal | Portfolio profile | BLOCKED | Resolve canonical repository and write authority; do not choose between similarly named repositories by inference. |
| ResearchOS | Portfolio profile | BLOCKED | Verify canonical repository and authority; product context/PRD does not prove a repository mapping. |
| Sheypoor Shomal | Portfolio profile | BLOCKED | Verify project identity, scope, owner and canonical repository. |
| Separate Hossein Mahdavi profile | Portfolio profile | BLOCKED | Resolve whether this is independent from Dama; do not merge identities/scopes by assumption. |

The initial evidence and audit limitations remain in [the portfolio baseline audit](adoption/2026-12-12-portfolio-baseline-audit.md) and [the repository register](20-repository-register.md). Project-specific execution must occur in each project's own repository and dedicated workflow.

## 4. Issue #3 — pilot execution closure gate

Issue #3 may be closed only when all applicable acceptance evidence is linked from the Issue and project records:

1. Dama and Sania project-local adoption PRs have been completed through their respective review and merge processes, or a specific blocker/owner decision is documented without representing the pilot as complete.
2. Each pilot has a current owner-verified Project Engineering Profile, canonical repository/branch mapping, tailored control register, dependency/blocker register, event log and current handoff (existing records may be mapped rather than duplicated).
3. Project architecture, data/security, environment and CI gates are either evidenced as resolved or explicitly recorded as blocked with owner, impact and unblock condition.
4. One bounded R1 change has completed Intake → DoR → Issue → Branch → PR → independent review → exact-head CI → QA → merge → post-merge verification → closure, where the project owner has authorized implementation. A passing documentation workflow alone does not satisfy this criterion.
5. One R2 tabletop/sandbox exercise has been reviewed using synthetic/non-production data only; no Production or customer-data operation is implied.
6. Control Catalog status/evidence is updated with exact SHA, workflow/check URL, environment and verifier; Implemented is not treated as Verified.
7. A pilot retrospective records elapsed effort, friction, unnecessary steps, failures, lessons and proposed standard/template changes.
8. Any standards/template change resulting from the pilots is proposed through a separate branch and PR with exact-head and post-merge checks.
9. No Production, customer communication, payment, SMS, data migration, access or infrastructure change occurs without its own exact human authorization.

The selected pilots are complementary: Dama exercises delivery engineering; Sania exercises discovery governance. Dama is not a company-wide stack template; Sania's pilot does not authorize implementation.

## 5. Issue #16 — portfolio adoption closure gate

Issue #16 may be closed only when:

1. Every current project profile has a verified identity and owner, canonical repository mapping and default branch, or a clearly documented BLOCKED/UNKNOWN disposition with an explicit evidence-based unblock condition and accountable decision owner.
2. Every current project has a project-local adoption record and a baseline audit outcome: PASS, PARTIAL, FAIL, BLOCKED or NOT ASSESSED, with the evidence and limitations stated.
3. Dama and Sania pilot outcomes have been recorded and their remaining corrective actions are tracked in the owning project repositories.
4. Otragh's owner-directed PAUSED status is preserved and is not mislabeled as compliant or failed.
5. Banoye Shomal, ResearchOS, Sheypoor Shomal and the separate Hossein Mahdavi profile are either resolved with verified mapping/authority or remain explicitly BLOCKED with the required owner decision documented. No guessed repository mapping is acceptable.
6. The project intake/bootstrap process requires a Project ID, owner, scope, canonical repository, risk classification, tailored profile and adoption baseline before implementation begins.
7. A central portfolio index links to project-local records without copying code, secrets, customer data or project-specific confidential material.
8. A review date and responsible portfolio owner are recorded; future projects enter the same intake/adoption workflow.

A BLOCKED project may be represented transparently in the portfolio, but a portfolio-wide completion claim must not conceal unresolved current-project adoption or authority gaps. Issue #16 remains open while material pilot adoption records are incomplete.

## 6. Cross-project execution rules

- Central policy and shared templates live only in `engineering-system`.
- Product code, architecture, project Issues/PRs, local evidence and handoffs live in the owning project repository.
- Notion Software Business OS is the company knowledge/navigation and operational reporting layer; GitHub remains the versioned engineering source of truth.
- Do not create a second portfolio tracker or duplicate project-specific source documents.
- Every material status update must include its source, date, exact SHA or record URL, and confidence/limitation.
- Branch protection must be described as manual compensating control unless GitHub metadata proves native enforcement.
- A project is not compliant merely because it has adopted templates or pinned the central SHA.

## 7. Immediate transition

The central system is ready to be used. The next work is not another central design phase: it is project-local adoption and product delivery in the dedicated Dama and Sania workflows, while keeping Otragh paused and the other unresolved project mappings blocked. Issue #3 and Issue #16 stay open until their respective evidence gates are met.
