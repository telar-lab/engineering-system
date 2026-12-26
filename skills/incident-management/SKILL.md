---
name: incident-management
description: "Use when responding to production/service incidents, outages, security events, data integrity issues, customer-impacting degradation or post-incident learning."
version: 1.0.0
owner: Incident Commander / Operations Owner
reviewed: 2026-12-19
standards: "POL-06; POL-07; POL-08; POL-12"
---
# Incident Management

## Required inputs
Incident signal and timestamp; affected service/environment; observed impact; known changes; authorized responders; communication and escalation policy.

## Workflow
1. Confirm signal, scope, time window and evidence; distinguish confirmed impact from hypothesis.
2. Assign incident lead, technical responders, recorder and communication owner appropriate to severity.
3. Stabilize safely: protect people/data, contain blast radius and preserve evidence.
4. Establish a timeline and hypothesis log; use reversible diagnostics before risky changes.
5. Evaluate rollback, failover, feature disablement or recovery options against data-loss and safety risks.
6. Obtain exact approval for high-impact changes; communicate only verified facts through approved channels.
7. Validate service restoration with health, critical journeys, data integrity and monitoring.
8. Conduct a blameless review: trigger, contributing conditions, detection, response and customer impact.
9. Create prioritized corrective actions with owners, due dates and verification criteria.

## Required outputs
Incident record; severity/impact assessment; timeline; actions and approvals; restoration evidence; postmortem; corrective-action register.

## Guardrails
Do not delete logs, conceal impact, speculate publicly or blame individuals. Do not perform destructive recovery, production changes, customer messaging or evidence disclosure without the required authorization. Security/privacy incidents follow stricter escalation and legal obligations.

## Completion criteria
Service status and impact are verified, evidence is preserved, communications are authorized, and corrective actions have owners and measurable closure criteria.


## Incident command and response method
- Classify severity using user impact, data/security risk, revenue/operations impact and service criticality.
- Assign incident commander, technical lead, communications owner and recorder according to severity.
- Maintain a timestamped timeline, hypothesis log, action owner and evidence source.
- Prioritize safe containment and service restoration; preserve logs and forensic evidence.
- Separate confirmed facts from estimates; use approved channels and authorized spokespersons for customer/public communication.
- After stabilization, perform blameless causal analysis and track corrective actions to verified completion.

## Required artifacts
Incident record; severity/impact assessment; timeline; stakeholder/communication log; containment/recovery plan; evidence inventory; postmortem; corrective-action register.

## Quality gates
Acknowledge and assign ownership; preserve evidence; record customer/data impact with confidence; obtain approval for high-impact remediation; verify restoration; track recurrence prevention. Security incidents trigger security/privacy/legal escalation as applicable.

## Failure modes
Avoid premature root-cause claims, deleting logs, uncoordinated concurrent changes, risky fixes without rollback, blame-focused postmortems and closing an incident before customer impact and recovery are understood.

## Metrics
Time to detect, acknowledge, mitigate and recover; affected-user duration; recurrence rate; action completion; alert precision and customer communication accuracy.

## References and maintenance
Apply docs/08-incident-vulnerability.md, docs/06-release-operations.md, docs/12-controls-evidence.md and relevant security/privacy policies. Review after every material incident and recurring near miss.

## Tooling and verification
Use approved incident channels, status pages, alerting, ticketing and forensic log stores. Preserve timestamps and immutable evidence where possible. Avoid copying secrets or full personal-data payloads into broad incident channels.
