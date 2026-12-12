# Engineering Control Catalog & Evidence Rules

**نسخه:** Draft v1.0 — Ready for Owner Review

## Status model
Not Assessed؛ Planned؛ Implemented؛ Verified؛ Exception؛ Not Applicable. Implemented بدون Evidence، Verified نیست.

## Core controls
| ID | Control | Owner role | Evidence |
| --- | --- | --- | --- |
| GOV-01 | Project Profile، Owner، Scope و source of truth | Product Lead | Profile |
| GOV-02 | Risk classification برای هر تغییر | Work Owner | Issue/Change |
| GOV-03 | R3 exact approval | Authorized Owner | Action/Target/Env/SHA approval |
| GOV-04 | Exception دارای mitigation و expiry | Risk Owner | Exception record |
| GOV-05 | Central standard version/immutable reference and compatibility review recorded | Project Owner | Project Profile / adoption record |
| GOV-06 | Applicable project capability profiles and exclusions declared | Product Lead | Project Profile |
| GOV-07 | Requirement-to-Issue/PR/SHA/check/release traceability retained | Work Owner | Issue/PR/release evidence |
| GOV-08 | Independent baseline or periodic conformance audit recorded | Project Owner | Audit report |
| DATA-01 | Data inventory, classification, ownership and lifecycle documented | Data Owner | Data inventory |
| QA-04 | Material NFRs are measurable and have acceptance evidence | Product + Technical | NFR record / test report |
| OPS-05 | Operational readiness and go/no-go evidence completed before applicable release | System Owner | Operational readiness review |
| AI-03 | Agent autonomy, tool permissions and human approval boundary verified | AI Use-case Owner | Permission matrix / evaluation report |
| ARC-01 | ADR برای تصمیم پایدار | Technical Lead | ADR |
| ARC-02 | R2/R3 design/failure review | Technical Lead | Design review |
| DEV-01 | Issue/Branch/PR برای تغییر کد | Technical Lead | Issue/PR/SHA |
| DEV-02 | Review مستقل متناسب با ریسک | Technical Lead | Review record |
| DEV-03 | CI روی SHA دقیق | Technical Lead | Check run |
| DEV-04 | Secret/data restricted handling | Technical Lead | Scan/review |
| DEV-05 | Dependency audit/patch | Technical Lead | Audit/PR |
| QA-01 | Acceptance/Test plan | Product + Technical | Test plan |
| QA-02 | Critical regression coverage | Technical Lead | Test report |
| QA-03 | PASS/FAIL/BLOCKED/NOT RUN تفکیک | QA owner in profile | QA report |
| SEC-01 | Data classification/access owner | Technical Lead | Inventory |
| SEC-02 | Least privilege/MFA/access review | Account owner | Access review |
| SEC-03 | Threat review R2/R3 | Technical Lead | Threat model |
| SEC-04 | Vulnerability owner/severity/evidence | Technical Lead | Security issue |
| OPS-01 | Release tied to SHA/artifact | Technical Lead | Release record |
| OPS-02 | Backup/restore tested | System Owner | Restore report |
| OPS-03 | Health/logs/alerts/runbook | Technical Lead | Ops evidence |
| OPS-04 | Incident timeline/postmortem | Incident Lead | Incident record |
| DOC-01 | Context/handoff refreshed | Doc Owner | Commit/page |
| DOC-02 | Runbook owner/review date | System Owner | Runbook review |
| AI-01 | Agent scope/tool permissions/approval | AI use-case owner | Permission matrix |
| AI-02 | Evaluation/cost/latency | Product + Technical | Evaluation report |
| DEL-01 | Scope/acceptance/change control | Product Lead | Proposal/Contract/CR |
| DEL-02 | Customer handover/exit | Growth Ops + Technical | Handover record |
| UX-01 | User roles, jobs and critical journeys identified | Product Lead | Discovery / journey record |
| UX-02 | Information architecture, navigation and terminology reviewed | Product + Design Owner | Sitemap / IA review |
| UX-03 | User-facing forms and record semantics reviewed | Product + Design Owner | UX/UI review / acceptance |
| UX-04 | Product visual tokens and reusable component patterns documented | Design + Technical Lead | Design system / component docs |
| UX-05 | Responsive behavior checked at project viewports | Frontend + QA | Viewport evidence |
| UX-06 | Accessibility baseline checked for critical journeys | Frontend + QA | Accessibility report / checklist |
| UX-07 | Empty, loading, error, success and permission states covered | Frontend + Product | UI state review / tests |
| UX-08 | Design-to-code deviations and visual regressions reviewed | Frontend + QA | Visual diff / review evidence |
| UX-09 | Critical UX defects resolved or time-bounded exception approved | Product Owner | Issue / exception record |
| UX-10 | Design source, version and handoff ownership recorded | Product / Design Owner | Project Profile / design link |

## Evidence quality
Evidence must identify source, date, version/SHA, environment, result and owner. A screenshot without context, old report or verbal statement alone is insufficient.

## Review cadence
Per PR/Release for applicable controls; monthly for dependency/access/incident/backup/AI cost; quarterly for full catalog and exceptions; immediate review after incident or architecture change.

## Project application
Status is per project and control. Otragh evidence does not establish that another project complies. Not Applicable requires reason and approval. Exceptions require risk, mitigation, owner and expiry.
