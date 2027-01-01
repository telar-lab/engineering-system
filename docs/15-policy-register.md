# Policy Register & Review Calendar

**Register version:** 1.9.0  
**Baseline:** Telar Otragh Lab Shared Engineering System v1.0.0  
**Status:** APPROVED — EFFECTIVE 2026-12-12; POL-19 v1.2.0 addendum APPROVED — EFFECTIVE 2027-01-01; POL-20 v1.1.0 addendum APPROVED — EFFECTIVE 2027-01-01; POL-21 addendum APPROVED — EFFECTIVE 2027-01-01; POL-07 Public Repository Exposure Boundary addendum APPROVED — EFFECTIVE 2027-01-01  
**Decision date:** 2026-12-12  
**Approving authority:** Mohammad Goli Talari, Company Owner / Business & Product Lead  
**Decision method:** The owner explicitly delegated the review and approval of the complete policy set to the engineering reviewer in the current conversation and expressly confirmed that the reviewer's approval constitutes the owner's approval. The reviewer completed a cross-functional review and recorded the decisions below. This records the delegation truthfully; it is not a cryptographic signature or legal opinion.

## Approval rules
- Approval applies to the exact baseline and policy versions listed below.
- Approval does not waive project-specific contracts, applicable law, client approvals, or exact human approvals required for R3 actions.
- Merge, CI, tag or document creation alone is not approval; approval is recorded here independently.
- Changes after this decision follow versioned change control and do not inherit approval automatically.
- No effective date is backdated. This baseline is effective 2026-12-12.
- Project adoption and conformance remain separate from central policy approval.

## Policy inventory and decisions

| ID | Policy / document | Accountable owner role | Decision | Decision date | Next review |
|---|---|---|---|---|---|
| POL-00 | Charter | Company Owner / Business & Product Lead | ACCEPTED | 2026-12-12 | 2027-03-12 |
| POL-01 | Governance | Company Owner / Business & Product Lead | ACCEPTED | 2026-12-12 | 2027-03-12 |
| POL-02 | Lifecycle | Product + Technical Lead | ACCEPTED | 2026-12-12 | 2027-03-12 |
| POL-03 | Architecture | Technical Authority | ACCEPTED | 2026-12-12 | 2027-03-12 |
| POL-04 | Development | Technical Authority | ACCEPTED | 2026-12-12 | 2027-03-12 |
| POL-05 | Quality Engineering | Technical Authority | ACCEPTED | 2026-12-12 | 2027-03-12 |
| POL-06 | Release & Operations | Technical Authority + System Owner | ACCEPTED | 2026-12-12 | 2027-03-12 |
| POL-07 | Security & Privacy | Company Owner + Technical Authority | ACCEPTED | 2026-12-12 | 2027-03-12 |
| POL-08 | Incident & Vulnerability | Technical Authority | ACCEPTED | 2026-12-12 | 2027-03-12 |
| POL-09 | AI Engineering | Product + Technical Authority | ACCEPTED | 2026-12-12 | 2027-03-12 |
| POL-10 | Project & Client Delivery | Company Owner / Business & Product Lead | ACCEPTED | 2026-12-12 | 2027-03-12 |
| POL-11 | Documentation & Knowledge | Engineering System Owner | ACCEPTED | 2026-12-12 | 2027-03-12 |
| POL-12 | Controls & Evidence | Engineering System Owner + Technical Authority | ACCEPTED | 2026-12-12 | 2027-03-12 |
| POL-13 | Metrics & Improvement | Product + Technical Authority | ACCEPTED | 2026-12-12 | 2027-03-12 |
| POL-14 | Project Engineering Profile | Project Owner | ACCEPTED | 2026-12-12 | 2027-03-12 |
| POL-15 | Product Design, UX & UI Engineering | Product + Design + Technical Authority | ACCEPTED | 2026-12-12 | 2027-03-12 |
| POL-16 | Risk Classification and Lifecycle Gates | Product + Technical + Risk Owner | ACCEPTED | 2026-12-12 | 2027-03-12 |
| POL-17 | Project Type Capability Profiles and Tailoring | Product + Technical Authority | ACCEPTED | 2026-12-12 | 2027-03-12 |
| POL-18 | Standards Versioning, Adoption and Compatibility | Engineering System Owner + Project Owners | ACCEPTED | 2026-12-12 | 2027-03-12 |
| POL-19 | GitHub Usage and CI Budget Control | Company Engineering System Owner + Technical Authority | ACCEPTED | 2026-12-16 | 2027-03-16 |
| POL-20 | Agent Operating, Documentation-First and API Efficiency | Company Engineering System Owner + all agent/tool operators | ACCEPTED | 2026-12-18 | 2027-04-01 |
| POL-21 | Company Project Operations & Portfolio Management | Company Engineering System Owner + Product Lead + Technical Authority | ACCEPTED | 2027-01-01 | 2027-04-01 |

## Related implementation standards

- POL-16: `docs/23-risk-classification-and-lifecycle-gates.md`
- POL-17: `docs/24-project-type-tailoring.md`
- POL-18: `docs/25-standards-versioning-and-adoption.md` and `project-bootstrap/`
- POL-19: `docs/30-github-usage-and-ci-cost-control.md`, `templates/github-usage-checklist.md` and `project-bootstrap/docs/engineering/github-usage.md.example`
- POL-20: `docs/31-agent-operating-and-api-efficiency.md`, `docs/35-autonomous-continuous-development.md` and `skills/agent-operating-protocol/SKILL.md`; project adoption requires updating each repository's `AGENTS.md` and handoff/index.
- POL-21: `docs/34-project-operations-management.md` and `templates/project-status-report.md`; project adoption requires GitHub Projects configuration, Issue/PR traceability and a project-local Portfolio link/status reference. This policy does not imply that any board has already been created or adopted.

## Decision record

| Baseline | Decision | Approver / authority | Decision date | Effective date | Scope / exceptions | Next review |
|---|---|---|---|---|---|---|
| Shared Engineering System v1.0.0; POL-00–POL-18 | ACCEPTED | Mohammad Goli Talari, Company Owner; approval exercised through explicit delegation to the engineering reviewer in this conversation | 2026-12-12 | 2026-12-12 | Company-wide engineering baseline; project-specific adoption, client contracts and R3 approvals remain distinct | 2027-03-12 |
| Shared Engineering System v1.0.0; POL-19 v1.0.0 (GitHub Usage and CI Budget Control) | ACCEPTED | Mohammad Goli Talari, Company Owner; approval exercised through explicit delegation to the engineering reviewer in the 2026-12-16 conversation | 2026-12-16 | 2026-12-16 | Company-wide GitHub usage and CI budget control; project adoption, required PR gate exceptions and R3 approvals remain distinct | 2027-03-16 |
| Shared Engineering System v1.0.0; POL-19 v1.1.0 (GitHub-hosted-only execution) | ACCEPTED | Mohammad Goli Talari, Company Owner; explicit company-wide instruction on 2026-12-25 | 2026-12-25 | 2026-12-25 | All company engineering execution must use GitHub Actions on GitHub-hosted standard runners; former workstation/third-party CI tasks must be migrated or retired; no self-hosted exception | 2027-03-25 |
| Shared Engineering System v1.0.0; POL-19 v1.2.0 (public-repository Actions billing baseline) | ACCEPTED | Mohammad Goli Talari, Company Owner; explicit clarification that all company repositories are public and none are private on 2027-01-01 | 2027-01-01 | 2027-01-01 | Standard GitHub-hosted runners on public repositories are free and do not consume private-repository included compute; Larger Runners remain billable/prohibited; self-hosted remains prohibited; if any repo becomes private, reassess billing controls | 2027-04-01 |
| Shared Engineering System v1.0.0; POL-20 (Agent Operating, Documentation-First and API Efficiency) | ACCEPTED | Mohammad Goli Talari, Company Owner; explicit implementation direction under standing delegated engineering-rule approval | 2026-12-18 | 2026-12-18 | Company-wide read-first, autonomous in-scope execution, no-repeat-question, communication and API/token-efficiency rules; project adoption and R3 approval boundaries remain distinct | 2027-03-18 |
| Shared Engineering System v1.0.0; POL-21 (Company Project Operations & Portfolio Management) | ACCEPTED | Mohammad Goli Talari, Company Owner; approval exercised under standing delegated authority for company operating standards | 2027-01-01 | 2027-01-01 | Company-wide GitHub Projects/Issues execution model, weekly planning, two-week iterations, evidence-based reporting and client transparency; no automatic board creation, Production authorization or client commitment | 2027-04-01 |

POL-19 delegation note (2026-12-16): the owner explicitly instructed the engineering reviewer to review and approve whatever required owner approval, and confirmed that the reviewer's approval constitutes the owner's approval. The reviewer reviewed the standard, checklist and project record template and recorded ACCEPTED above. This is a truthful record of delegated approval; it is not a cryptographic signature or legal opinion.

## Company role assignments and boundaries

- **Company Engineering System Owner:** Mohammad Goli Talari — owns the central baseline, policy decisions and company-level exceptions.
- **Business / Product decision owner:** Mohammad Goli Talari — owns product priorities, scope, commercial commitments and client-facing decisions.
- **Technical Authority:** Amirhossein Movahedi Qolzam — technical architecture, backend/database, technical security, CI/CD and operational engineering, subject to project-specific confirmation.
- **Growth & Business Operations:** Sina Altafi — marketing, CRM/provider coordination, onboarding and business operations within approved scope.
- **Project/System Owner:** must be identified and verified separately in each Project Profile.
- **Security/Privacy accountability:** Company Owner; technical assessment and remediation led by Technical Authority. Specialist/legal review is required where the risk exceeds team competence.
- **Data Owner/Custodian:** designated per project and data domain; never inferred from repository access.
- **Release/Production approval:** Company Owner or explicitly named Project/System Owner; technical readiness is assessed by Technical Authority. Approval must name the exact action, target, environment and version/SHA.
- **Incident lead:** Technical Authority for technical containment and recovery; Company Owner coordinates business decisions and authorized external communication.
- **Client acceptance:** the named client representative under the applicable contract.

Role assignment does not create employment status, equity, legal signing authority, or acceptance by another team member. Each project must confirm its actual owners and delegated authorities.

## Approval boundaries that remain mandatory

This policy approval does not grant an agent autonomous authority to:
- deploy to Production or change Production configuration;
- run destructive migrations, restore/delete/export sensitive data;
- alter access, credentials, secrets, DNS, billing, plan or account ownership;
- send real customer messages, initiate payments or incur external spend;
- publish externally or make legal, contractual or customer commitments;
- accept R2/R3 residual risk on behalf of a human owner.

Such actions require exact human approval for the specific action, target, environment, version/SHA, scope and recovery plan. Normal internal documentation, analysis, reversible engineering preparation and low-risk validation may proceed under the standing delegation and project-specific scope.

## Review calendar
- Monthly: active exceptions, incidents, dependency exposure and control gaps.
- Quarterly: all policies, ownership, access and evidence.
- Immediate: critical incident, material legal/contract change, material architecture/security change or provider change.

Project-specific SLAs/SLOs, RPO/RTO, legal requirements, provider allowlists and support commitments belong in the relevant Project Profile and contract, not guessed globally.


## POL-19 v1.1.0 approval record — 2026-12-25

The Company Owner explicitly directed that all project engineering execution, including tasks previously assigned to Mac, MSI, UTM, WSL, local databases/runners and other CI providers, be completed through GitHub Actions/GitHub-native automation. No local machine or self-hosted runner may remain an execution dependency. This decision is company-wide and applies regardless of repository visibility. Standard GitHub-hosted runners are mandatory; no self-hosted exception path is permitted. Every former workstation task must be migrated into reproducible GitHub Actions or retired with a documented reason. The owner explicitly confirmed that public repository visibility is intentional during the current development period to use GitHub-hosted Actions; agents must not change visibility automatically.

POL-20 delegation note (2026-12-18): the Company Owner explicitly directed company-wide implementation of documentation-first autonomous execution and API/token efficiency under the standing delegated engineering-rule approval. This records the actual instruction and delegation; it is not a cryptographic signature or legal opinion.


## POL-20 v1.1.0 approval record — 2027-01-01

The Company Owner requested a reusable operating mechanism so agents continue the approved development path after each completed Issue, PR or Sprint rather than waiting for another “continue” instruction. Under the standing delegated authority for company operating standards, POL-20 v1.1.0 and ACDP-01 were reviewed and accepted on 2027-01-01. The addendum requires live queue reconciliation, next-work selection, duplicate prevention, cohesive PR boundaries and exact-SHA resumable checkpoints. It does not authorize background execution, infinite runtime, Production operations, permission changes or client acceptance.

## POL-21 approval record — 2027-01-01

The Company Owner requested a full review and implementation of a company-wide project operations model. Under the standing delegated authority for routine company standards, POL-21 was reviewed and accepted on 2027-01-01. It operationalizes the existing POL-02 lightweight Kanban / weekly planning / two-week delivery model and POL-10 client delivery controls; it does not replace them. GitHub Projects board creation and project-level adoption remain separate implementation tasks and are not asserted as complete by this policy approval.


## POL-19 v1.2.0 approval record — 2027-01-01

The Company Owner clarified that every company repository is public and there are no private repositories. GitHub metadata was independently checked for the four canonical repositories in the company register: `engineering-system`, `otragh`, `hossein-mahdavi-services`, and `sania-elevator-platform`; all returned `visibility=public` and `private=false`. POL-19 v1.2.0 therefore removes private-repository monthly Actions-minute thresholds from the active baseline for standard GitHub-hosted runners on public repositories. Larger GitHub-hosted runners remain billable and prohibited; self-hosted runners remain prohibited. This update does not change required CI gates, repository visibility, or approval boundaries.


## POL-07 Public Repository Exposure Boundary addendum — 2027-01-01

The Company Owner confirmed that all company repositories are Public and none are Private. The Company Owner approved a binding company-wide public repository data-handling addendum at `docs/36-public-repository-data-handling.md`. It defines prohibited content, publication review, public Issue/PR visibility, customer-report sanitization, backup/archive review and incident response. It does not change repository visibility or authorize history rewriting, deletion of public assets, credential rotation, or customer communication without the specific approvals required by the incident and change-control policies. Initial exposure audit is tracked in [Issue #67](https://github.com/telar-lab/engineering-system/issues/67).
