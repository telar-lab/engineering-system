---
name: customer-success-and-support
description: "Use when designing onboarding, support operations, service-level expectations, customer health, feedback loops, renewals, issue escalation or knowledge-base workflows."
version: 1.0.1
owner: Customer Success / Support Lead
reviewed: 2026-12-26
standards: "POL-10; POL-11; POL-12"
---
# Customer Success & Support

## Required inputs
Customer segments and promises; product/service scope; support channels; contract/SLA terms; known incidents; privacy and escalation rules.

## Workflow
1. Map onboarding, first value, ongoing use, support, renewal and offboarding journeys.
2. Translate only approved commercial promises into measurable service expectations.
3. Define support categories, severity, response/restore targets, ownership and escalation.
4. Create intake forms and knowledge articles that minimize sensitive data collection.
5. Define customer health indicators from observable usage, outcomes and support signals.
6. Establish feedback capture, root-cause routing and product-learning loops.
7. Design handoff between sales, delivery, support and engineering with traceable context.
8. Test access controls, escalation paths, data export/deletion and outage communications.
9. Review recurring issues, resolution quality, churn signals and knowledge freshness.

## Required outputs
Onboarding checklist; support taxonomy; escalation matrix; approved service expectations; customer-health definitions; knowledge-base plan; feedback loop.

## Guardrails
Do not promise response times, uptime, refunds, remedies or features beyond an approved contract. Never expose customer secrets or sensitive data. Do not send customer communications or alter contracts without authorization.

## Completion criteria
Customers have a clear, owned path to first value and issue resolution; service expectations are traceable to approved commitments; escalations and learning are auditable.


## Customer lifecycle and service design
- Map onboarding, first value, recurring use, support, renewal and offboarding by customer segment.
- Translate signed and approved promises into service processes; distinguish target, best effort and contractual SLA.
- Define severity by impact, affected users, data/security risk and business criticality.
- Design support intake to collect only the minimum diagnostic data; provide secure escalation paths for sensitive cases.
- Feed recurring issues into product, UX, documentation and reliability backlogs with evidence.

## Required artifacts
Customer journey; onboarding checklist; support taxonomy/severity matrix; SLA/OLA reference; escalation tree; knowledge base; customer health definition; feedback and renewal record.

## Quality gates
Every support case has an owner, status, next action and appropriate severity. Customer communications contain verified facts and approved commitments. Sensitive data is minimized and access-controlled. Critical incidents route to incident management.

## Failure modes
Avoid promising uncontracted response times, hiding recurring defects in support tickets, measuring health from vanity usage, asking customers to send secrets and closing cases without confirming resolution.

## Metrics
Time to first value, onboarding completion, first response/resolution time by severity, reopen rate, customer effort, retention, support contact rate and recurring issue trend.

## References and maintenance
Apply docs/10-project-client-delivery.md, POL-10, POL-11 and incident-management. Review after contract/SLA changes, major incidents or customer journey changes.

## Tooling and verification
Use approved CRM/ticketing/knowledge-base systems with role-based access, retention and audit history. Link tickets to product defects/incidents without copying unnecessary customer secrets or personal data into engineering systems.
