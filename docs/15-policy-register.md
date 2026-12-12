# Policy Register & Review Calendar

**نسخه:** Draft v1.0 — Ready for Owner Review

## Approval states
Draft → Ready for Review → Accepted → Deprecated/Archived. Accepted requires explicit decision by the authorized company owner. A merged PR or page creation is not approval.

## Register
| Document | Owner role | Status | Review trigger |
| --- | --- | --- | --- |
| Charter | Business/Product + Technical Lead | Ready for Review | Strategy/team change |
| Governance | Business/Product Lead | Ready for Review | Role/authority change |
| Lifecycle | Technical + Product Lead | Ready for Review | Pilot findings |
| Architecture | Technical Lead | Ready for Review | Stack/architecture change |
| Development | Technical Lead | Ready for Review | Repo/toolchain change |
| Quality | Technical Lead | Ready for Review | Test/defect trend |
| Product Design & UX Engineering | Product + Design + Technical Lead | Ready for Review | Usability findings, product redesign or accessibility change |
| Release & Operations | Technical Lead + System Owner | Ready for Review | Environment/incident change |
| Security & Privacy | Technical Lead + System Owner | Ready for Review | Data/provider/incident change |
| Incident & Vulnerability | Technical Lead | Ready for Review | Incident/contract change |
| AI Engineering | Technical + Product Lead | Ready for Review | Model/provider/tool/data change |
| Project Delivery | Business/Product Lead | Ready for Review | Contract/delivery change |
| Documentation | Technical Lead / Doc Owner | Ready for Review | Source-of-truth change |
| Controls & Evidence | Technical Lead | Ready for Review | Control audit |
| Metrics | Product + Technical Lead | Ready for Review | Baseline/metric change |
| Project Profile | Project Owner | Ready for Review | Project lifecycle change |

## Review cadence
Monthly review of active exceptions, incidents, dependency exposure and control gaps. Quarterly review of all standards, ownership, access and evidence. Immediate review after critical incident, legal/contract change, material architecture change or provider change.

## Approval record
Policy ID/version؛ decision (Accepted/Rejected/Changes Requested)؛ approver/authority؛ date؛ effective date؛ scope؛ exceptions؛ next review. Do not invent approver identity or effective date.

## Current limitations
This register is a draft. No standard is yet Accepted. Project-specific SLAs, SLOs, RPO/RTO, legal requirements and provider allowlists must be set in the corresponding Project Profile/contract, not guessed globally.
