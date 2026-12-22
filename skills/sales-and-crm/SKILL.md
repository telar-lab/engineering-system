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
