# Project Engineering Profile

## Identity & governance
- Project ID / Name:
- Product / Client / Internal:
- Business Owner:
- Technical Owner:
- Authorized System Owner:
- Customer Approver:
- Support / Incident Contact:
- Status / Stage:
- Scope / Non-goals:
- Contract / Acceptance reference:

## Product & architecture
- Problem / Target users:
- Domain boundaries / Modules:
- Stack / Runtime / Version:
- Repository / Default branch:
- Repository visibility (verified metadata): PUBLIC / PRIVATE / UNKNOWN:
- Internal GitHub Project URL / visibility (default PRIVATE):
- Architecture diagram / ADR index:
- API contracts:
- Data stores / Data owners:
- Tenant model / Isolation:
- Third-party integrations / Provider owner:

## Environment & release
- Environments and purpose:
- CI workflows / Required checks:
- Branching / Review policy:
- Artifact / Build provenance:
- Deploy method / Operator:
- Release approver:
- Rollback / Recovery:
- DB migration method:
- Feature flags / Kill switch:
- Health / Smoke checks:

## Security & data
- POL-07 public-exposure review: date / reviewer / evidence:
- Public Issues/PR/comments/logs sanitized before publication: YES / NO / UNKNOWN
- Approved public client-identifying references (exact approval): NONE / reference:
- Data classification:
- Personal / financial / sensitive data:
- Authentication / Authorization:
- Secrets location and owner (never secret value):
- MFA / Access review:
- Retention / Export / Deletion:
- Backup encryption / Retention:
- AI Provider data policy:
- Threat model / Security review:

## Quality & operations
- Critical user journeys:
- Test layers / E2E:
- Browser/device matrix:
- Performance expectations:
- SLI/SLO / Alert:
- Cron / Queue / Worker:
- Logs / Monitoring / Trace:
- Backup / Restore drill:
- Incident severity / Escalation:
- Support hours / Contract SLA:
- Cost budget / Cost owner:

## AI & automation
- Agent / Model / Provider:
- Purpose / Allowed tools:
- Prohibited actions:
- Human approval gates:
- Evaluation dataset / version:
- Cost and latency budget:
- Disable/fallback:
- Audit and redaction:

## Tailoring and evidence
- Applicable controls:
- Not Applicable controls + reason:
- Exceptions + expiry:
- Open risks / assumptions:
- Next review date:
- Source-of-truth links:

## Public repository publication boundary

When repository visibility is Public, treat all reachable Git history, branches, source files, Issues, pull requests, comments, releases, assets, Actions logs and artifacts as publicly accessible. Never publish credentials, personal/customer data, client-confidential contracts or requirements, private infrastructure details, production exports or unapproved client-identifying information. Apply [POL-07 Public Repository Data-Handling Standard](../docs/36-public-repository-data-handling.md). A Private GitHub Project controls Project visibility only; it does not make linked public-repository content private.
