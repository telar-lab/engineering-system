# Project Engineering Profile & Standards Tailoring

**نسخه:** Draft v1.0 — Ready for Owner Review

Copy this profile for every project. Mark unknown facts as Unknown / Not verified.

## Identity & governance
Project ID/name؛ Product/Client/Internal؛ Business Owner؛ Technical Owner؛ Authorized System Owner؛ Customer Approver؛ Support/Incident Contact؛ Stage؛ Scope/Non-goals؛ Contract/Acceptance reference.

## Product & architecture
Problem/users؛ domain/modules؛ stack/runtime/version؛ repository/default branch؛ architecture/ADR؛ API contracts؛ data stores/owners؛ tenant model/isolation؛ integrations/provider owners.

## Environment & release
Environments؛ CI workflows/required checks؛ branching/review policy؛ artifact provenance؛ deploy method/operator؛ release approver؛ rollback/recovery؛ DB migration؛ feature flags؛ health/smoke.

## Security & data
Classification؛ personal/financial/sensitive data؛ AuthN/AuthZ؛ secret location/owner (no values)؛ MFA/access review؛ retention/export/deletion؛ backup encryption/retention؛ AI provider data policy؛ threat review.

## Quality & operations
Critical journeys؛ test layers/E2E؛ browser/device matrix؛ performance expectations؛ SLI/SLO/alerts؛ cron/queue/worker؛ logs/monitoring/tracing؛ restore drill؛ incident escalation؛ support hours/SLA؛ cost budget/owner.

## AI & automation
Agent/model/provider؛ purpose/tools؛ prohibited actions؛ approval gates؛ evaluation dataset/version؛ cost/latency budget؛ fallback/disable؛ audit/redaction.

## Tailoring & evidence
Applicable controls؛ N/A + reason؛ exceptions + expiry؛ open risks/assumptions؛ next review date؛ source links.

## Minimum baseline
Owner, scope, source of truth, risk classification, version control, access/secret handling, acceptance/test, review/evidence, production release/recovery owner, incident contact, customer data exit path.

## Exit / handoff
Deliverables and versions؛ acceptance evidence؛ account ownership transfer؛ secret rotation؛ data export/retention/deletion؛ backup/runbooks؛ access revocation؛ support/warranty boundary؛ final sign-off.

Otragh's cPanel/no-SSH limitation, Laravel stack, branch model and Cron inventory are project-specific and must not be copied as generic requirements.
