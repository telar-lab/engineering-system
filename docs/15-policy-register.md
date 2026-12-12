# Policy Register & Review Calendar
**Register version:** 1.2.0 | **Prepared:** 2026-12-10  
**Baseline:** Shared Engineering System v1.0 (proposed)  
**Status:** READY FOR OWNER DECISION — NOT EFFECTIVE  
**Effective date:** NOT SET. The authorized owner must explicitly select it after approval.

## Approval rules
- A policy becomes Accepted only after an explicit recorded decision by the authorized company owner.
- Merge, successful CI, document creation or agent recommendation is not approval.
- Never infer or backdate an approver, decision, effective date, exception or review date.
- Until approval, standards are proposed guidance; existing project-specific approvals and contracts remain controlling.

## Policy inventory
| ID | Document | Accountable owner role | State | Review trigger |
|---|---|---|---|---|
| POL-00 | Charter | Business/Product + Technical Lead | Ready for Owner Decision | Strategy/team change |
| POL-01 | Governance | Business/Product Lead | Ready for Owner Decision | Role/authority change |
| POL-02 | Lifecycle | Product + Technical Lead | Ready for Owner Decision | Pilot findings |
| POL-03 | Architecture | Technical Lead | Ready for Owner Decision | Architecture change |
| POL-04 | Development | Technical Lead | Ready for Owner Decision | Repo/toolchain change |
| POL-05 | Quality Engineering | Technical Lead | Ready for Owner Decision | Test/defect trend |
| POL-06 | Release & Operations | Technical Lead + System Owner | Ready for Owner Decision | Environment/incident change |
| POL-07 | Security & Privacy | Technical Lead + System Owner | Ready for Owner Decision | Data/provider/incident change |
| POL-08 | Incident & Vulnerability | Technical Lead | Ready for Owner Decision | Incident/contract change |
| POL-09 | AI Engineering | Technical + Product Lead | Ready for Owner Decision | Model/provider/tool/data change |
| POL-10 | Project & Client Delivery | Business/Product Lead | Ready for Owner Decision | Contract/delivery change |
| POL-11 | Documentation & Knowledge | Technical Lead / Doc Owner | Ready for Owner Decision | Source-of-truth change |
| POL-12 | Controls & Evidence | Technical Lead | Ready for Owner Decision | Control audit |
| POL-13 | Metrics & Improvement | Product + Technical Lead | Ready for Owner Decision | Baseline/metric change |
| POL-14 | Project Engineering Profile | Project Owner | Ready for Owner Decision | Project lifecycle change |
| POL-15 | Product Design, UX & UI Engineering | Product + Design + Technical Lead | Ready for Owner Decision | Usability/accessibility/redesign |
| POL-16 | Risk Classification and Lifecycle Gates | Product + Technical Lead + Risk Owner | Ready for Owner Decision | Risk model / gate change |
| POL-17 | Project Type Capability Profiles and Tailoring | Product + Technical Lead | Ready for Owner Decision | New capability / project type |
| POL-18 | Standards Versioning, Adoption and Compatibility | Engineering System Owner + Project Owners | Ready for Owner Decision | New central release / deprecation |

## Related implementation standards\n\n- POL-16: `docs/23-risk-classification-and-lifecycle-gates.md`\n- POL-17: `docs/24-project-type-tailoring.md`\n- POL-18: `docs/25-standards-versioning-and-adoption.md` and `project-bootstrap/`\n\n## Decision ledger
| Policy/version | Decision | Approver/authority | Decision date | Effective date | Scope/exceptions | Next review |
|---|---|---|---|---|---|---|
| Shared baseline v1.0 | Pending | Not recorded | — | — | No accepted exceptions recorded | Set on approval |

Record Accept / Reject / Changes Requested per policy. For every Accepted policy, record approver, authority, decision date, effective date, scope, exceptions and next review. Do not mark the entire baseline Accepted by implication.

## Review calendar
- Monthly: active exceptions, incidents, dependency exposure and control gaps.
- Quarterly: all policies, ownership, access and evidence.
- Immediate: critical incident, material legal/contract change, material architecture/security change or provider change.

## Owner approval checklist
- [ ] Each policy reviewed and decision recorded.
- [ ] Risk acceptance, Production approval and customer acceptance authorities confirmed.
- [ ] Policy owners and next review dates recorded.
- [ ] Exceptions include scope, mitigation, approver and expiry.
- [ ] Effective date explicitly selected by owner.
- [ ] PR reviewed and merged under repository governance.

Project-specific SLAs/SLOs, RPO/RTO, legal requirements, provider allowlists and support commitments belong in the relevant Project Profile and contract, not guessed globally.
