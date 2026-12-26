---
name: sales-and-crm
description: "Use when designing or operating lead qualification, sales pipelines, proposals, CRM data, follow-up workflows, sales reporting or customer acquisition processes."
version: 1.0.0
owner: Sales / Business Development Lead
reviewed: 2026-12-19
standards: "Company Operating Model; POL-10; POL-11"
---
# Sales & CRM Engineering

## Required inputs
Target segments and offer; sales stages; lead sources; CRM/system constraints; data/privacy rules; approved pricing and commercial authority.

## Workflow
1. Map the actual sales journey from lead capture through qualification, proposal, decision, onboarding and renewal.
2. Define lifecycle stages with objective entry/exit criteria, owner, next action and aging threshold.
3. Define minimal CRM fields, validation, source attribution, consent, deduplication and retention.
4. Design qualification around fit, need, authority, timing, budget and evidence; avoid fabricated scoring certainty.
5. Standardize discovery notes, proposal inputs, objection handling and follow-up cadence.
6. Automate only deterministic, auditable tasks; define opt-out, failure handling and human ownership.
7. Create pipeline, conversion, velocity, win/loss and forecast measures with explicit denominators.
8. Test role permissions, imports/exports, duplicate handling and recovery.
9. Document playbooks, field definitions, dashboards and process owners.

## Required outputs
Pipeline model; stage definitions; CRM schema/data dictionary; sales playbook; follow-up rules; KPI definitions; privacy and access controls.

## Guardrails
Do not invent customer statements, consent, deal status or forecast certainty. Do not send external messages, change customer records at scale, set binding prices or make commitments without exact authorization. Protect personal and commercial data.

## Completion criteria
A lead can be traced through a consistent, permissioned lifecycle with clear ownership, auditable updates and reproducible sales metrics.


## Pipeline governance
- Define stages with objective entry/exit criteria, accountable owner, required evidence and next action.
- Separate qualified opportunity, proposal, verbal intent, signed contract, invoice and collected cash.
- Keep CRM data minimal, accurate, deduplicated and purpose-limited; record source and lawful communication preferences as supplied by authorized owners.
- Forecast from stage evidence and historical conversion, not optimism or arbitrary percentages.
- Reconcile proposal scope and price with delivery capacity and approved commercial authority.

## Required artifacts
Lead source map; pipeline stage definitions; qualification rubric; discovery brief; proposal inputs; forecast assumptions; follow-up policy; CRM field dictionary and data-retention rules.

## Quality gates
No proposal contains unapproved price, scope, SLA or delivery commitment. Every active opportunity has owner, next step and evidence. Contact permissions and opt-outs are respected. Sales-to-delivery handoff includes scope, exclusions, dependencies and decision history.

## Failure modes
Avoid stale pipeline, duplicate contacts, fabricated probability, unapproved discounts, mass outreach without authorization, missing handoff context and overpromising product capabilities.

## Metrics
Lead-to-qualified rate, stage conversion, sales cycle, win/loss reason, forecast accuracy, proposal turnaround and delivery handoff defects.

## References and maintenance
Apply POL-02, POL-10, POL-11, finance-and-commercial-operations and contract-and-legal-operations. Review when pricing, offer, pipeline or communication rules change.

## Tooling and verification
Use approved CRM, proposal, e-signature and communication systems with permission/consent controls and audit history. Reconcile stage movement to source evidence and signed commercial records; never bulk-export customer data to unapproved tools.
