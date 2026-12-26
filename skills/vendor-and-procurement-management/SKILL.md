---
name: vendor-and-procurement-management
description: "Use when evaluating, selecting, onboarding, renewing or offboarding software vendors, cloud providers, contractors, agencies, APIs or other company suppliers."
version: 1.0.0
owner: Company Operations / Procurement Lead
reviewed: 2026-12-26
standards: "POL-02; POL-07; POL-10; POL-19; POL-20"
---
# Vendor & Procurement Management

## Scope
Coordinate supplier evaluation and lifecycle evidence. Contract interpretation belongs to qualified legal counsel; financial approval belongs to the authorized budget owner; security/privacy acceptance belongs to designated reviewers.

## Required inputs
- Business need, requester and budget owner.
- Requirements, alternatives and expected lifecycle cost.
- Data types, access scope, integrations and hosting locations.
- Vendor terms, SLA, security/privacy evidence and support model.
- Renewal dates, exit requirements and migration constraints.

## Decision framework
Evaluate total cost of ownership, fit, reversibility, lock-in, support, security, privacy, reliability, accessibility, portability and exit cost. Prefer the least complex supplier that meets verified needs.

## Workflow
1. Confirm business need, owner, scope, budget envelope and decision authority.
2. Define functional, technical, security, privacy, support and exit requirements before vendor selection.
3. Compare alternatives using weighted criteria and evidence; label assumptions and unknowns.
4. Perform proportionate security, privacy, data-location, subprocessor and business-continuity due diligence.
5. Review pricing model, usage limits, renewal, termination, data export/deletion and service commitments.
6. Route contractual clauses and legal risks to qualified counsel; route data processing to privacy/security reviewers.
7. Obtain explicit budget and procurement approval before purchase or paid trial.
8. Record account owner, administrator, access roles, integration identities and secret custody.
9. Track spend, service quality, incidents, contract obligations and renewal/notice windows.
10. Plan portability, export, deletion confirmation and access revocation during exit.

## Required outputs
Vendor decision record; due-diligence checklist; total-cost comparison; approved contract/obligation references; vendor register; access inventory; renewal and exit plan.

## Quality gates
No supplier is onboarded without a business owner, approved spend, access model, data/security review where applicable, contract status and exit plan. Renewal decisions use actual usage and service evidence.

## Tooling and automation
Use approved procurement, finance, contract and access systems. Do not create paid accounts or trials merely to evaluate a vendor without approval.

## Metrics
Spend vs approved budget, renewal exposure, vendor incidents, unused license rate, service availability, due-diligence completion and exit readiness.

## Failure modes
Avoid shadow IT, shared administrator accounts, auto-renewal surprises, unreviewed subprocessors, hidden overage fees and supplier lock-in without an exit strategy.

## Guardrails
No purchase, paid subscription, trial conversion, contract signature, account creation or access grant without the required exact human approval.

## Completion criteria
Supplier choice and due diligence are evidenced; spend and contract authority are clear; access is controlled; service ownership, renewal and exit responsibilities are assigned.

## References and maintenance
Apply POL-02, POL-07, POL-10, POL-19, POL-20, finance-and-commercial-operations, contract-and-legal-operations and the current vendor's official security/privacy documentation. Re-review on renewal, pricing, subprocessor, data-location or access changes.
