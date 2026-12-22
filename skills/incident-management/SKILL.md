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
