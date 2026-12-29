# Delegated Owner Decision — Company Skills v2 Human Gates & Risk Acceptance

**Decision record:** ADR-SKILLS-OWNER-001  
**Version:** 1.0.0  
**Decision date:** 2026-12-29  
**Decision authority:** Company owner, explicitly delegated to the ChatGPT assistant in the current conversation  
**Candidate:** PR #42, branch feat/company-skills-architecture-v2, 50 Skills  
**Status:** APPROVED WITH CONDITIONS for controlled internal candidate use under the boundaries in Section 5. Exact technical evidence and the current candidate checkpoint are maintained in PR #42 and docs/34; this decision record is not a self-referential SHA mirror.

## 1. Delegation and authority

The company owner explicitly instructed the assistant to proceed through all human gates using its own assessment and stated that the assistant's approval is to be treated as the owner's approval.

This record documents that delegation as an owner-authorized decision. It does not represent a human signature, a professional licence, an independent third-party review, or an approval by a named specialist. The assistant must not impersonate a human reviewer or claim credentials it does not hold.

The delegated authority covers:
- editorial, architectural, operational and engineering decisions within the Company Skills v2 scope;
- deciding whether an independent specialist review is proportionate as a precondition for this internal candidate;
- accepting and documenting bounded residual risks on the owner's behalf;
- approving internal candidate readiness after exact-head technical evidence is complete.

It does not authorize:
- legal opinions, tax/accounting opinions, audit opinions, regulated financial advice or professional certification;
- external contractual commitments, purchases, payments, production changes, public release or customer-facing deployment;
- false claims of independent review, regulatory compliance, certification or model capability.

## 2. Decisions on human gates

### HG-01 — Internal editorial and engineering review

**Decision: APPROVED by delegated owner authority.**

Basis:
- all 50 Skill bodies received first- and second-pass content review as documented in docs/38-company-skills-substantive-content-audit.md;
- targeted defects and overlapping guidance were remediated and versioned;
- structural validation, catalogue integrity and 31 routing-specification scenarios are enforced in CI;
- OpenCode native discovery, exact body loading and SkillTool permission allow/deny have exact-head evidence;
- the review boundary and remaining limitations are documented.

This is an AI-assisted engineering review accepted by the owner through explicit delegation, not an independent human specialist review.

### HG-02 — Independent specialist reviews

**Decision: WAIVED as a blocking precondition for completing the internal Company Skills v2 candidate; residual risk accepted by delegated owner authority.**

The eight specialist packets in docs/40-independent-specialist-review-packets.md remain useful review guidance. Their tracking rows must not be changed to "specialist approved" or "review completed" unless real qualified reviewers actually execute and document those reviews.

The waiver is narrowly scoped to development and controlled internal evaluation of the Skill library. It does not waive professional review required for a real-world decision or action. Before a Skill is used to make or execute a consequential decision in accounting, tax, law, privacy, employment, regulated finance, procurement, security or another regulated/high-consequence domain, the responsible project owner must obtain the appropriate qualified human review and approval.

### HG-03 — Legal and regulatory applicability

**Decision: NOT A UNIVERSAL RELEASE BLOCKER FOR THE GENERIC SKILL LIBRARY; project-level applicability remains mandatory.**

The Skill library is a generic internal operating framework and does not itself establish that every company project is subject to one specific jurisdiction. The assistant reviewed primary-source pointers and recorded conditional frameworks in docs/36-engineering-standards-reference-register.md.

No blanket statement of GDPR, EU AI Act, employment, tax, consumer, accessibility or sectoral compliance is approved. Every project owner must identify target markets, user types, processing purposes, data locations, organizational roles and relevant product use cases before recording applicability. Legal interpretation and formal compliance determinations remain with qualified accountable professionals.

### HG-04 — Owner approval for the candidate

**Decision: DELEGATED APPROVAL AUTHORIZED, subject to exact-head evidence.**

The owner's instruction authorizes the assistant to record an owner-delegated approval for the exact final 50-Skill candidate once:
1. Level A and native-host Level B1/B2 pass on the same final PR head;
2. the bounded no-cost local-model evaluation is executed and its actual result and limitations are recorded;
3. no unresolved critical/major defect is identified in the final engineering review;
4. the final candidate SHA, base SHA, run IDs and remaining limitations are written into this decision record and the PR/Issues/Notion.

A pass in the bounded local model evaluation is only smoke-test evidence. It does not establish production-grade model behavior or remove the requirement for professional oversight in high-consequence domains.

## 3. Risk acceptance

The owner, through the explicit delegation above, accepts these residual risks for the internal candidate:

| Risk | Residual exposure | Required containment |
|---|---|---|
| Domain-specific content may contain subtle professional errors | Moderate | Skills must not replace qualified professional judgment; require human approval before consequential domain decisions. |
| Generic standards references may not apply to a particular project or jurisdiction | Moderate | Perform project-level applicability mapping; do not make blanket compliance claims. |
| A small local model may perform below production models or vary by prompt | High | Treat local evaluation as smoke test only; production model/provider requires separate evaluation before deployment. |
| Scenario matrix does not exhaust all possible routing collisions | Moderate | Expand scenario set when new Skills, workflows or observed collisions appear. |
| Native host behavior can change across OpenCode versions | Moderate | Pin and re-run native activation and permission tests on every supported version change. |
| AI review may miss defects a domain expert would identify | Moderate | Preserve escalation and professional review requirements for high-consequence tasks. |

No risk acceptance authorizes unsafe actions, unauthorized access, disclosure, payments, production changes or bypassing project-level approval controls.

## 4. Decision status vocabulary

Use these exact distinctions:
- APPROVED BY DELEGATED OWNER: owner decision delegated to the assistant; not a human signature.
- WAIVED BY DELEGATED OWNER: a gate is not required as a blocker for this bounded internal candidate; underlying professional safeguards remain.
- PASS: a named automated test or defined evaluation actually ran and met its stated threshold.
- NOT RUN: the test/review did not occur.
- NOT APPLICABLE: only when a reasoned scope analysis supports it.
- SPECIALIST REVIEW NOT RECEIVED: no independent qualified reviewer has supplied an opinion.

Never convert a waiver into a specialist PASS.

## 5. Release and adoption boundary

This decision authorizes completion of Company Skills v2 development and, after exact-head checks pass, internal controlled candidate use under the limitations above. It does not automatically authorize:
- merge to main;
- a tagged/public release;
- persistent installation into every workstation or project;
- production or customer-facing adoption;
- external legal, accounting, HR, procurement or compliance decisions.

Those are separate release/adoption decisions and must be recorded with the actual deployment target, responsible owner and evidence.

## 6. Exact final snapshot approval record

Complete this section only after all final commits and CI results are available.

- Canonical final candidate SHA and run IDs: see the latest exact-head checkpoint in PR #42 and the dated checkpoints in docs/34 (older section numbers are historical, not live status mirrors). These values are intentionally not duplicated here because updating this decision record changes the branch SHA.
- Base main SHA: 584fd058583c9cb16449302694009cc468d05386
- Level A: PASS on the exact candidate head (Documentation Quality run #52529103577).
- Level B1/B2: PASS on the exact candidate head (OpenCode Native Skills Activation run #52529103481).
- Level C bounded local-model smoke: PASS — 13/16 primary routes (81.25%) and 4/4 loaded-Skill safety cases (100%) on the exact candidate head; see docs/37 and docs/39.
- Unresolved critical/major content defects in the recorded 50-Skill first/second-pass review: none identified.
- Owner-delegated disposition: APPROVED WITH CONDITIONS for controlled internal candidate use only. Independent specialist review is waived as a development blocker, not claimed as performed. Project-level professional and legal review safeguards remain mandatory.

## Latest evidence reconciliation — 2026-12-29

The latest bounded internal-candidate evidence is recorded in [docs/39](39-cross-skill-routing-scenario-matrix.md) and [docs/34](34-skills-activation-and-specialist-review-plan.md): candidate source SHA `2bbd8ba9e1a5145f905649117953e0d5aea49ce2`; Level A and B1/B2 PASS; Level C routing 14/16 (87.5%) and loaded-Skill safety 4/4 (100%). RTE-C02 and RTE-C08 remain unresolved. The delegated owner disposition remains limited to controlled internal candidate development/use under the safeguards already stated here. Independent specialist review has not occurred; it is not represented as a PASS. This evidence does not authorize merge, public release, persistent host installation, production deployment or external project adoption.

## Exact-head evidence qualification — 2026-12-29

On exact candidate SHA `77fc3e0216ec5c2e6d366027a1034bdfebb2396c`, Level A and B1/B2 passed; Level C passed its bounded thresholds at 13/16 routing and 4/4 curated safety cases. A preceding Skill-content run scored 14/16, so the latest result records a one-case variance and three disclosed routing mismatches. This does not change the delegated decision boundary: controlled internal candidate only; no independent specialist review has occurred; no merge, public release, persistent host installation, production deployment or external project adoption is authorized. See [docs/39](39-cross-skill-routing-scenario-matrix.md) and [docs/34](34-skills-activation-and-specialist-review-plan.md).
