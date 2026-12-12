# Operational Readiness Review

## Release / service identity
- Project ID:
- Service / product:
- Release version / artifact:
- Exact source SHA:
- Target environment:
- Proposed release window:
- Technical owner / operator:
- Business approver:
- Risk class:

## Readiness evidence
| Area | Requirement | Evidence reference | Status (PASS / FAIL / BLOCKED / NOT RUN / N/A) | Owner / finding |
|---|---|---|---|---|
| Build | Reproducible build/artifact tied to SHA | | | |
| Tests | Required tests pass on candidate SHA | | | |
| Security | Findings reviewed; secrets/access checked | | | |
| Data | Migration, compatibility, backup and recovery plan | | | |
| UX | Critical journeys, accessibility and responsive states | | | |
| Configuration | Environment-specific settings verified without exposing secrets | | | |
| Observability | Health, logs, metrics and alerts usable | | | |
| Support | Owner, escalation and runbook available | | | |
| Capacity | Workload assumptions and limits reviewed | | | |
| Dependencies | Providers, DNS, certificates, queues and jobs ready | | | |
| Rollback | Tested or credible rollback/recovery path and decision point | | | |
| Customer | Acceptance and communication responsibilities clear | | | |

## Go / No-Go
- Open Critical / High findings:
- Explicit exceptions and expiry:
- Rollback trigger:
- Post-release smoke checks:
- Monitoring window / owner:
- Customer communication / support plan:
- Decision: GO / NO-GO / BLOCKED
- Approver, exact target/SHA/action and timestamp:

GO is not authorization for an action unless the approver explicitly authorizes that exact action and target. Production-impacting actions remain separately approval-gated.
