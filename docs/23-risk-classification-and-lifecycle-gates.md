# Risk Classification and Lifecycle Gate Standard

**Version:** 1.0.0  
**Status:** Proposed — owner review required  
**Applies to:** All current and future company projects; tailor by actual impact, not project label.

## 1. Purpose

This standard provides a common risk language for deciding how much discovery, design, review, testing, security assurance, approval and operational evidence a change requires. Risk class is not a measure of developer effort or project prestige. It reflects the potential impact of failure, misuse, data exposure, financial loss, service interruption, contractual breach and difficulty of recovery.

A project may have a baseline risk profile and each change receives its own change risk class. A small change in a high-risk system can still be R3.

## 2. Risk dimensions

Assess and record:
- **Business impact:** revenue, customer operations, contractual commitments, reputation.
- **User impact:** number and vulnerability of affected users; criticality of the user journey.
- **Data impact:** public/internal/confidential/restricted data; integrity, confidentiality, retention and deletion.
- **Security and abuse:** authentication, authorization, privilege, public exposure, fraud, prompt/tool injection, misuse.
- **Financial impact:** payments, pricing, balances, purchasing, payroll, tax or financial reporting.
- **Operational impact:** availability, recovery complexity, data loss, external integrations and provider dependency.
- **Change blast radius:** number of modules, tenants, customers, environments and backward compatibility.
- **Reversibility:** ability to rollback, restore, replay or correct safely.

Record facts, assumptions and unknowns separately. If a material dimension is unknown, do not silently assign a lower risk.

## 3. Change risk classes

| Class | Typical triggers | Minimum controls |
|---|---|---|
| **R0 — Documentation / low-impact maintenance** | Text-only docs, typo, non-operative metadata; no behavior, access, data or runtime impact | Issue or lightweight change record, diff review, link/format validation, event/handoff update where material |
| **R1 — Bounded product change** | Isolated UI, copy, presentation, non-critical logic, low-risk internal refactor with no sensitive data/schema/auth/payment/runtime effect | Acceptance criteria, dedicated branch/PR, review, relevant unit/component/regression tests, UX/UI review for user-facing changes, exact-SHA CI |
| **R2 — Material system change** | API, database schema, data flow, external integration, authentication/authorization, permissions, background jobs, important business rules, multi-tenant boundaries, dependency/runtime change | ADR/design review as needed, threat/data review, migration/compatibility/recovery plan, integration/contract/security tests, staging evidence, independent review, exact-SHA CI |
| **R3 — Critical or high-impact operation/change** | Production deployment or config, destructive/irreversible migration, payment/money movement, real SMS/email/customer messaging, data export/deletion/restore, secret/access change, public release, high-risk AI tool autonomy, major availability/security/data-integrity impact | Explicit human approval for exact action/target/environment/SHA, complete risk and rollback/recovery plan, independent technical review, pre/post checks, audit trail, monitoring and post-action verification |

R3 is triggered by the nature of the operation even if the code diff is small. A production deploy is R3 by operation; not every code change destined for a future release is automatically R3 at development time.

## 4. Escalation rules

- If any dimension meets a higher class, use the higher class.
- If evidence is insufficient to classify a material risk, mark **BLOCKED / classification pending** until clarified.
- A change touching auth, restricted data, payments, tenant isolation, destructive data operations or external side effects must be at least R2; the actual production action may be R3.
- Security Critical/High findings, data-integrity uncertainty, missing rollback for a destructive operation, unapproved spend or customer commitment are stop conditions.
- Risk class can be raised during implementation; record why and repeat affected gates.
- Lowering a risk class requires a written rationale and approval from the authorized project risk owner.

## 5. Lifecycle gates and evidence

| Gate | Decision | Minimum evidence |
|---|---|---|
| G0 Intake | Is request legitimate and owned? | Request/source, requester, business owner, Project ID |
| G1 Discovery | Do we understand the problem and affected users? | User/customer evidence, workflows, constraints, alternatives, assumptions |
| G2 Definition | Is scope testable and viable? | Scope/non-goals, acceptance, NFR, risk class, estimate/confidence, dependencies |
| G3 Design | Is the proposed solution safe and coherent? | UX/IA for user-facing work; architecture/data/API; ADR; threat/failure review proportional to risk |
| G4 Build | Is implementation traceable and reviewable? | Issue, branch, PR, code/config/docs, review evidence |
| G5 Verify | Does exact candidate meet acceptance and quality gates? | Exact SHA, CI, tests, security/UX/QA reports, known issues |
| G6 Release | Is this version authorized for the target? | Version/artifact, explicit approval, release plan, rollback/recovery, target and operator |
| G7 Operate | Is service behavior observable and supportable? | Health/monitoring, logs, alerts, support ownership, backup/restore evidence, incident path |
| G8 Change/Retire | Can change/exit occur safely? | Impact analysis, migration/export/retention/deletion, access revocation, closure evidence |

A gate may be skipped only when formally Not Applicable with rationale and authorized approval. A gate marked Blocked cannot be represented as passed.

## 6. Human approval contract

For any R3 action, approval must identify:
- exact action (what will happen);
- target repository/system/customer/account;
- environment (local/test/staging/production);
- exact version, artifact or SHA where applicable;
- scope, timing/window and expected side effects;
- backup/rollback/recovery plan and operator;
- approver identity and timestamp.

General statements such as "continue", "finish everything" or "do the next steps" do not authorize a newly discovered destructive, external, financial or production action. Approval is specific to the action and target.

## 7. Definition of Ready / Done by risk

**Ready:** problem, owner, scope, non-goals, acceptance, risk class, data/security implications, dependencies and validation plan are known. R2/R3 also require relevant architecture/threat/recovery decisions before build.

**Done:** acceptance and required tests pass on exact candidate SHA; reviews and approvals are recorded; defects and limitations are dispositioned; documentation and handoff are updated. Done does not mean merged, released, deployed or customer-accepted.

## 8. Exceptions

An exception is not a way to relabel a failed gate. It must state control, reason, risk, affected target, compensating mitigation, risk owner, approver, start date, expiry and review. Critical legal/security/data risks may be non-acceptable under contract or law; obtain appropriate specialist advice rather than assuming an exception is valid.

## 9. Review and tailoring

Use the smallest control set that adequately addresses real risk. The project profile may add stricter requirements, never silently weaken an accepted company policy. Reassess after incidents, major scope changes, new data classes, new external integrations, tenant model changes or material architecture changes.
