# Policy Register & Review Calendar

**Register version:** 1.5.0  
**Baseline:** Telar Otragh Lab Shared Engineering System v1.0.0  
**Status:** APPROVED — EFFECTIVE 2026-12-12; POL-19 v1.0.0 APPROVED — EFFECTIVE 2026-12-16; GHU-13 addendum APPROVED — EFFECTIVE 2026-12-18  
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
| POL-19 | GitHub Usage and CI Budget Control | Company Engineering System Owner + Technical Authority | ACCEPTED v1.0.0 | 2026-12-16 | 2027-03-16 |
| POL-19 / GHU-13 | Controlled Self-hosted Runner Security Baseline (scoped Otragh pilot) | Company Engineering System Owner + Technical Authority | ACCEPTED v1.1.0 addendum | 2026-12-18 | 2027-03-16 |

## Related implementation standards

- POL-16: `docs/23-risk-classification-and-lifecycle-gates.md`
- POL-17: `docs/24-project-type-tailoring.md`
- POL-18: `docs/25-standards-versioning-and-adoption.md` and `project-bootstrap/`
- POL-19: `docs/30-github-usage-and-ci-cost-control.md` v1.1.0, `docs/31-self-hosted-runner-security-baseline.md`, `templates/github-usage-checklist.md` and `project-bootstrap/docs/engineering/github-usage.md.example`

## Decision record

| Baseline | Decision | Approver / authority | Decision date | Effective date | Scope / exceptions | Next review |
|---|---|---|---|---|---|---|
| Shared Engineering System v1.0.0; POL-00–POL-18 | ACCEPTED | Mohammad Goli Talari, Company Owner; approval exercised through explicit delegation to the engineering reviewer in this conversation | 2026-12-12 | 2026-12-12 | Company-wide engineering baseline; project-specific adoption, client contracts and R3 approvals remain distinct | 2027-03-12 |
| Shared Engineering System v1.0.0; POL-19 (GitHub Usage and CI Budget Control) | ACCEPTED | Mohammad Goli Talari, Company Owner; approval exercised through explicit delegation to the engineering reviewer in the 2026-12-16 conversation | 2026-12-16 | 2026-12-16 | Company-wide GitHub usage and CI budget control; project adoption, required PR gate exceptions and R3 approvals remain distinct | 2027-03-16 |
| POL-19 v1.1.0 / GHU-13 (Controlled Self-hosted Runner Security Baseline) | ACCEPTED — scoped Otragh pilot only | Mohammad Goli Talari, Company Owner; approval exercised through standing delegation to the engineering reviewer | 2026-12-18 | 2026-12-18 | One repository-level runner for `telar-lab/otragh`; trusted CI only; no production, secret-bearing or cross-repository use; long-term VM stability remains an open gate | 2027-03-16 |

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


GHU-13 approval note (2026-12-18): Under the Company Owner's standing delegation for routine engineering review and approval, the reviewer approved only the initial repository-level Otragh self-hosted runner pilot and its security guardrails. The approval is restricted to `telar-lab/otragh`; it does not authorize shared runners, other repositories, production deployment, secret-bearing jobs, or expansion before the reliability gates pass. This is a record of delegated approval, not a cryptographic signature or legal opinion.
