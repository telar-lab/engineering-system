# Project Adoption, Conformance and Independent Audit

**Version:** 1.0.0  
**Status:** Proposed — owner review required  
**Prepared:** 2026-12-12  
**Applies to:** All Telar Otragh Lab project repositories, with documented tailoring.

## 1. Purpose

This standard explains how a project adopts the shared Engineering System and how another engineer or agent can independently verify conformance using project artifacts and GitHub evidence.

The central `engineering-system` repository defines shared policy, standards, Skills and templates. Each project repository remains the source of truth for its own implementation, requirements, architecture, Issues, PRs, tests, releases, operations and project-specific exceptions.

Adoption does not mean copying every central file or imposing one stack, branching topology, design system or deployment provider on every project.

## 2. Required project identity and minimum records

Every project must have a stable Project ID and a project-local documentation index. The minimum records are:

| Record | Minimum location | Purpose |
| --- | --- | --- |
| Project documentation index | `docs/README.md` | Navigation, owners, source-of-truth links and current status |
| Project Engineering Profile | `docs/project-profile.md` or linked canonical profile | Identity, scope, owners, stack, environments, risks and tailoring |
| Control register | `docs/engineering/control-register.md` | Applicable controls, owner, status, evidence, review date |
| Architecture decision records | `docs/architecture/adr/` | Material architecture decisions and supersession |
| Engineering event log | `docs/engineering/event-log.md` | Append-only material engineering events |
| Dependency and blocker register | `docs/engineering/dependencies.md` | External/internal dependencies, blockers and owners |
| Current handoff | `docs/handoff/current.md` | Portable current state and next safe action |

Additional directories are created when applicable: `docs/product/`, `docs/ux/`, `docs/api/`, `docs/data/`, `docs/security/`, `docs/qa/`, `docs/operations/`, `docs/releases/`, `docs/incidents/` and `docs/client/`.

A project may retain an established structure instead of moving files. Its index must map the required record to the actual canonical location. Do not duplicate competing sources of truth.

## 3. Mandatory traceability chain

For every material change, preserve this chain where applicable:

1. **Outcome / requirement:** user or business need, source, scope and acceptance criteria.
2. **Issue:** unique GitHub Issue or equivalent approved tracker record; Project ID, risk, owner, dependencies and acceptance criteria.
3. **Branch:** dedicated branch linked to the Issue; record base branch and starting SHA.
4. **Pull Request:** links the Issue, explains scope/non-goals, lists changed behavior and risks, and identifies test/rollback plans.
5. **Commit and validation:** exact candidate SHA, commands, workflow/check run URLs, environment, results and known gaps.
6. **Review and approval:** reviewer identity, review outcome, required owner/client approval and decision timestamp.
7. **Merge:** resulting merge/canonical SHA and post-merge checks. Merge is not release or deployment.
8. **Release/deployment:** version/artifact, source SHA, target environment, authorized operator, approval, smoke evidence, monitoring and rollback reference.
9. **Closure and handoff:** acceptance, residual risks, follow-up Issues, event-log entry and refreshed handoff.

Not every documentation-only change requires a release record. If a link is not applicable, state why rather than silently omitting traceability.

## 4. Change and branch conventions

Use the project's existing approved branch topology. Where none exists, use the shared naming convention:

- `feature/<issue>-<short-name>`
- `fix/<issue>-<short-name>`
- `docs/<issue-or-short-name>`
- `chore/<issue-or-short-name>`
- `test/<issue-or-short-name>`

Never assume `main`, `develop`, release branches or deployment behavior are interchangeable between projects. Every PR must identify its exact base and current head SHA.

## 5. Control register and evidence model

Each project must tailor the central Control Catalog into a project-local register. Each applicable control records:

- Control ID and requirement.
- Applicability: Applicable / Not Applicable / Pending decision.
- Implementation status: Not Assessed / Planned / Implemented / Verified / Exception.
- Enforcement mode: GitHub/platform-enforced / CI-enforced / application-enforced / manual process / absent / unknown.
- Responsible owner and independent verifier where appropriate.
- Evidence URL/path, exact SHA, environment, date and result.
- Exception/risk reference, mitigation, approver and expiry.
- Next review date.

**Implemented is not Verified.** A control is Verified only when current evidence demonstrates its intended operation. A written rule is not a technical enforcement mechanism. A passing documentation workflow does not verify application behavior, security, database integrity or deployment.

Not Applicable requires a rationale and authorized approval. Exceptions require a named risk owner, scope, mitigation, approver and expiry; expired exceptions return to open control gaps.

## 6. Dependency and blocker management

Every material dependency or blocker must have an ID, description, category, affected scope, owner, status, due/review date, impact, unblock condition and evidence. A blocker is not closed because someone acknowledged it; the stated unblock condition must be verified.

Dependencies include people/decisions, customer inputs, hosting/runtime, external providers, credentials/access, packages, APIs, data migrations, environments, legal/contractual approvals and other PRs.

## 7. Independent audit procedure

An auditor who did not implement the change should:

1. Confirm repository identity, visibility, default branch and current HEAD SHA.
2. Read `AGENTS.md`, `docs/README.md`, Project Profile, control register and current handoff.
3. Inspect the linked Issue/PR/ADR/release graph and verify references resolve.
4. Re-read GitHub branch protection and ruleset state; never infer enforcement from documentation.
5. Inspect current workflow configuration and exact-head check runs; reject stale SHA evidence.
6. Sample critical requirements and trace them to code/configuration, tests and runtime evidence as appropriate.
7. Verify unresolved dependencies, open risks, exceptions, owners and expiry.
8. Record findings with severity, evidence, impact, owner and corrective action.
9. Publish an audit result and next review date; append the audit event to the project event log.

### Audit outcome

- **PASS:** all mandatory in-scope controls are Verified; no unresolved critical/high findings; exceptions are explicitly approved and current.
- **PARTIAL:** material controls remain Planned, Implemented but unverified, or have bounded non-critical findings.
- **FAIL:** a mandatory control is absent or violated, evidence is contradicted, or an unapproved critical/high risk remains.
- **BLOCKED:** the audit cannot proceed because required access, evidence, owner decisions or environment facts are unavailable.
- **NOT ASSESSED:** no audit was performed. This must never be presented as PASS.

A project must not be labelled compliant solely because its profile or documentation exists.

## 8. Adoption sequence

1. Inventory the live repository and existing documentation; do not assume the profile is current.
2. Confirm Project ID, product/client identity, owners, scope, data classification and source of truth.
3. Map existing records to the minimum records in Section 2; record gaps rather than bulk-rewriting.
4. Create/adapt the project-local control register, dependency register, event log and handoff.
5. Reconcile architecture decisions and identify superseded or undocumented material decisions.
6. Verify branch/PR/check enforcement facts from GitHub; record manual controls honestly.
7. Add project-specific CI/test/security/release evidence requirements based on risk and stack.
8. Open a dedicated adoption PR and validate it on its exact head SHA.
9. Obtain project owner review; do not merge or change production settings without authorization.
10. Run the first independent baseline audit and create corrective Issues for gaps.

## 9. Cross-project governance boundaries

- Central standards are maintained only in `engineering-system`.
- Project implementation and project evidence remain in the owning project repository.
- Project-specific exceptions are recorded in both the project record and the central exception/governance index when they affect company-wide policy.
- Never copy secrets, customer data or project-specific confidential material into the central repository.
- A project may use a different stack, UI library, hosting provider, database or release topology when supported by its own approved ADR and profile.
- Otragh remains paused unless its owner separately authorizes work; this standard does not authorize product changes.

## 10. Review

Review this standard after the first two project adoption pilots, after a material GitHub plan/platform change, or when an audit finds that the process is impractical or insufficient. Proposed changes require a branch, PR, evidence and owner review.
