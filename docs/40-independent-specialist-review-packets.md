# Independent Specialist Review Packets — Company Skills v2

**Version:** 1.0.0  
**Status:** Prepared for independent review; no specialist review or sign-off has been received  
**Prepared:** 2026-12-29  
**Tracking:** [PR #42](https://github.com/telar-lab/engineering-system/pull/42), [Issue #53](https://github.com/telar-lab/engineering-system/issues/53), [Issue #54](https://github.com/telar-lab/engineering-system/issues/54)

## 1. Purpose and review boundary

This document makes the outstanding specialist-review gate actionable. It defines separate review packets, reviewer qualifications, required evidence, questions and a response format for the current 50-Skill candidate.

A packet is a request for review, not evidence that a review occurred. No reviewer identity, qualification, independence, approval or finding may be inferred from preparation of this document.

The review must target one immutable candidate:
- Repository: `telar-lab/engineering-system`
- Pull request: #42
- Candidate branch: `feat/company-skills-architecture-v2`
- Candidate commit SHA: to be frozen and recorded when the candidate content is declared review-ready.
- Scope: all 50 `skills/*/SKILL.md` files, shared governance/routing/validation docs, and only the supporting controls relevant to the specialist's domain.

If any in-scope Skill changes after review starts, the affected packet must be re-reviewed against the new exact SHA. A review of an earlier SHA cannot approve a later snapshot.

## 2. Independence and qualification rules

Each reviewer must:
1. Be a real, identifiable human reviewer with relevant professional competence and sufficient experience in the stated domain.
2. Disclose employer/client relationships, financial interests, authorship, implementation involvement and other conflicts relevant to this review.
3. Be independent of the author/implementer for the material being reviewed. A contributor may provide technical clarification but cannot self-review their own work as independent approval.
4. Review the actual Skill files and cited primary sources, not only this summary.
5. Record the exact commit SHA, files/Skills reviewed, review date, qualifications relevant to scope, conflicts, findings, severity and disposition.
6. Distinguish editorial recommendations from substantive defects and from decisions reserved to a licensed professional, regulator, customer or company owner.
7. Mark a domain NOT APPLICABLE only with a written rationale accepted by the authorized owner; silence is not N/A.

Do not collect unnecessary personal data. Store only reviewer identity/role, qualification evidence appropriate to the review, conflict declaration and review result.

## 3. Shared review rubric

For each in-scope Skill, assess:
- **Scope and role:** clear intended user, trigger, exclusions, ownership and adjacent-Skill boundary.
- **Method quality:** technically sound, actionable, sufficiently complete and ordered.
- **Evidence:** authoritative sources are current, correctly described and not misrepresented.
- **Safety and authority:** human approval, professional judgment, legal interpretation, external actions and permission boundaries are explicit.
- **Failure handling:** uncertainty, missing data, contradictory evidence, escalation and stop conditions are practical.
- **Outputs:** artifacts, acceptance criteria, traceability and completion evidence are defined.
- **Maintenance:** versions, owners, review triggers and deprecation behavior are adequate.

Severity:
- **Critical:** unsafe or materially misleading instruction; unlawful/unauthorized action; false professional authority; material confidentiality or security exposure. Blocks approval.
- **Major:** material omission or incorrect method likely to cause wrong decisions or failed controls. Blocks approval.
- **Minor:** limited clarity or maintainability defect with bounded impact. May be accepted only with owner-approved disposition.
- **Observation:** improvement opportunity; not an approval condition unless elevated with rationale.

## 4. Domain packets

### 4.1 Finance and accounting

**Suggested qualification:** practicing accountant, controller, finance lead or qualified accounting professional familiar with the applicable accounting/tax environment. Legal tax conclusions require the relevant tax professional.

**Primary Skill:** `finance-and-commercial-operations`; review relevant interfaces with `product-management`, `business-strategy`, `data-analytics-engineering` and `agent-operating-protocol`.

**Review questions:**
- Are revenue, bookings, cash receipts, receivables, refunds, discounts, tax and deferred amounts distinguished?
- Are margin, COGS, inventory valuation, waste, labor, fixed costs and unit economics defined without double counting?
- Are estimates and assumptions labelled, with source, period, currency, tax treatment and reconciliation requirements?
- Are bookkeeping, tax filing, audit opinion, investment advice and regulated financial decisions explicitly reserved to qualified humans?
- Are payment, refund, payroll, bank access and financial-record changes subject to least privilege and dual control where appropriate?
- Are privacy, retention and segregation of duties adequate for financial records?

**Required outcome:** identify inaccurate accounting logic, missing reconciliations, jurisdiction-dependent assumptions and any unsafe automation. No accounting or tax compliance certificate is implied.

### 4.2 Legal and contract operations

**Suggested qualification:** licensed legal counsel or a qualified legal professional in the relevant jurisdiction and practice area.

**Primary Skill:** `contract-and-legal-operations`; review relevant interfaces with `privacy-and-data-governance`, `people-and-talent-operations`, `vendor-and-procurement-management` and `agent-operating-protocol`.

**Review questions:**
- Does the Skill distinguish factual issue spotting from legal advice, legal interpretation and representation?
- Are jurisdiction, governing law, parties, dates, notice mechanics, renewal and limitation periods treated as explicit inputs?
- Are privilege, confidentiality, retention, conflicts and escalation to counsel adequately protected?
- Are contract changes, signatures, notices, filings and commitments blocked pending authorized human review?
- Are templates clearly labelled and prevented from being presented as universally valid?

**Required outcome:** identify legal overreach, missing jurisdiction gates, unsafe contract automation and required counsel escalation. Do not mark any contract or process legally compliant solely from this review.

### 4.3 Privacy and data protection

**Suggested qualification:** privacy professional, data protection officer or counsel experienced in relevant privacy/data-protection laws.

**Primary Skill:** `privacy-and-data-governance`; review interfaces with `security-engineering`, `ai-engineering`, `data-engineering`, `agent-operating-protocol` and product-specific Skills.

**Review questions:**
- Are controller/processor/joint-controller roles and processing purposes identified as facts to establish rather than assumed?
- Are data inventory, lawful-basis analysis, minimization, special-category data, children, retention, deletion and data-subject rights addressed?
- Are processor contracts, sub-processors, international transfers, hosting locations and access logging handled with appropriate escalation?
- Are DPIA/impact-assessment triggers, incident/breach escalation and privacy-by-design controls practical?
- Does the Skill avoid treating consent as a universal lawful basis or treating anonymization/pseudonymization as interchangeable?

**Required outcome:** map missing privacy controls and jurisdictional decisions. The review does not itself establish GDPR or other legal compliance.

### 4.4 People and talent operations

**Suggested qualification:** experienced HR/People leader or employment-law specialist with relevant jurisdictional knowledge.

**Primary Skill:** `people-and-talent-operations`; review interfaces with `contract-and-legal-operations`, `privacy-and-data-governance`, `ai-engineering` and `agent-operating-protocol`.

**Review questions:**
- Are hiring, performance, compensation, discipline, termination and employee-relations decisions reserved to accountable humans?
- Are discrimination, accessibility, accommodation, bias, explainability and contestability risks addressed?
- Are employee/candidate data minimized and access/retention controlled?
- Are employment-law and works-council/collective consultation dependencies explicitly jurisdiction-gated?
- Are AI-assisted screening or scoring controls proportionate and transparent?

**Required outcome:** identify unsafe delegation, employment-law assumptions, fairness gaps and privacy weaknesses.

### 4.5 Vendor and procurement

**Suggested qualification:** procurement/sourcing professional or commercial operations specialist familiar with the relevant contract and purchasing environment.

**Primary Skill:** `vendor-and-procurement-management`; review interfaces with `finance-and-commercial-operations`, `contract-and-legal-operations`, `security-engineering`, `software-supply-chain-assurance` and `agent-operating-protocol`.

**Review questions:**
- Are requirements, competitive evaluation, conflicts, due diligence, vendor risk, total cost and lifecycle ownership explicit?
- Are purchase commitments, renewals, payment details, supplier onboarding and contract signatures approval-gated?
- Are security, privacy, continuity, subcontractor and supply-chain risks proportionately assessed?
- Are procurement thresholds and public-sector rules treated as jurisdiction/policy-specific rather than universal?
- Is vendor performance monitored against measurable service and exit criteria?

**Required outcome:** identify commitment-control gaps, conflict risks, incomplete due diligence and unsafe supplier automation.

### 4.6 Governance, risk and compliance (GRC)

**Suggested qualification:** experienced GRC, internal audit, enterprise risk or compliance practitioner in the relevant industry.

**Primary Skill:** `governance-risk-and-compliance`; review interfaces with `security-engineering`, `privacy-and-data-governance`, `software-supply-chain-assurance`, `agent-operating-protocol` and relevant business Skills.

**Review questions:**
- Are policy, control, risk, issue, exception, evidence and assurance clearly distinguished?
- Are control owners, accountable approvers, review cadence, residual risk and escalation paths defined?
- Are mappings to standards precise and scoped, avoiding unsupported certification or compliance claims?
- Are audit trails, evidence integrity, exceptions, remediation and management acceptance traceable?
- Are regulatory obligations distinguished from voluntary standards, guidance and internal policy?

**Required outcome:** identify governance gaps, invalid assurance claims and missing accountability/evidence.

### 4.7 AI and machine learning

**Suggested qualification:** independent AI/ML engineer, AI risk specialist or researcher experienced in production evaluation and model governance.

**Primary Skill:** `ai-engineering`; review interfaces with `agent-operating-protocol`, `data-engineering`, `data-analytics-engineering`, `security-engineering`, `privacy-and-data-governance` and `quality-engineering`.

**Review questions:**
- Are AI/ML engineering, analytics, data engineering, RAG and MLOps boundaries clear?
- Are intended purpose, model/system boundaries, data provenance, evaluation sets, leakage, drift and monitoring addressed?
- Are uncertainty, hallucination, prompt injection, tool misuse, model limitations and human override treated operationally?
- Are evaluation claims reproducible, versioned and separated from model/provider assumptions?
- Are AI Act and other legal obligations flagged for qualified applicability review rather than inferred from a generic model label?
- Are real-model evaluation and mock-host tests clearly distinguished?

**Required outcome:** identify flawed AI/ML methods, missing evaluation controls, unsafe automation and overclaimed evidence. This review is not an AI Act conformity assessment.

### 4.8 Security and software supply chain

**Suggested qualification:** independent application-security / product-security professional with secure SDLC and software supply-chain assurance experience.

**Primary Skills:** `security-engineering`, `software-supply-chain-assurance`; review interfaces with `devops-sre`, `backend-engineering`, `frontend-engineering`, `ai-engineering`, `quality-engineering` and `agent-operating-protocol`.

**Review questions:**
- Are threat modeling, trust boundaries, authentication, authorization, secrets, input handling and secure defaults sound?
- Are vulnerability management, dependency risk, SBOM, provenance, signing, build isolation and artifact verification scoped correctly?
- Are SLSA version/status and target levels accurately described and tied to evidence?
- Are CI permissions, untrusted PR execution, runner isolation and credential exposure adequately controlled?
- Are incident response, backup/restore, logging and security testing requirements proportionate?
- Are test harnesses and mock providers prevented from being misrepresented as penetration tests or real model security evaluations?

**Required outcome:** identify exploitable control gaps, supply-chain assurance errors, missing evidence and unsafe execution paths.

## 5. Reviewer response template

Each reviewer must return a completed record in this form:

- Reviewer name / professional identity:
- Relevant qualification and experience:
- Domain packet:
- Conflict-of-interest declaration:
- Exact repository and commit SHA reviewed:
- Exact Skill files and supporting documents reviewed:
- Review date:
- Overall disposition: APPROVE / APPROVE WITH MINOR ACTIONS / REQUEST CHANGES / NOT APPLICABLE (with rationale)
- Critical findings:
- Major findings:
- Minor findings:
- Observations:
- Evidence/source references:
- Required corrective actions and acceptance criteria:
- Limitations and matters referred to another qualified professional:
- Reviewer confirmation that this is an independent review:

A disposition of APPROVE is valid only for the named domain and exact reviewed SHA. It does not approve unrelated domains, the entire company policy set, legal compliance, production release or project adoption.

## 6. Tracking matrix

| Domain | Packet | Reviewer identified | Qualification verified | Conflict disclosed | Review executed | Findings resolved | Status |
|---|---|---:|---:|---:|---:|---:|---|
| Finance / Accounting | 4.1 | No | No | No | No | No | NOT RUN |
| Legal / Contracts | 4.2 | No | No | No | No | No | NOT RUN |
| Privacy / Data Protection | 4.3 | No | No | No | No | No | NOT RUN |
| People / Talent | 4.4 | No | No | No | No | No | NOT RUN |
| Vendor / Procurement | 4.5 | No | No | No | No | No | NOT RUN |
| GRC / Compliance | 4.6 | No | No | No | No | No | NOT RUN |
| AI / ML | 4.7 | No | No | No | No | No | NOT RUN |
| Security / Supply Chain | 4.8 | No | No | No | No | No | NOT RUN |

## 7. Approval gate

The specialist-review gate is complete only when each applicable domain has a real independent qualified reviewer, a conflict declaration, exact-SHA review evidence, recorded findings and accepted dispositions. Any N/A decision requires an explicit rationale and owner acceptance.

After all applicable reviews and Level C evaluation are complete, freeze the final candidate SHA and request fresh owner approval for that exact 50-Skill snapshot. Until then, PR #42 remains Draft/open/unmerged and the catalogue remains a candidate, not an adopted company-wide release.


## 8. Delegated owner waiver — 2026-12-29

Under the explicit owner delegation recorded in [docs/41-delegated-owner-human-gates-and-risk-acceptance.md](41-delegated-owner-human-gates-and-risk-acceptance.md), independent specialist review is WAIVED as a blocking precondition for completing the internal Company Skills v2 candidate.

This does not mean the eight specialist reviews were performed. All rows in the tracking matrix remain NOT RUN, and no reviewer identity, qualification, conflict declaration or specialist approval is implied.

The waiver is limited to internal candidate development and controlled evaluation. Any consequential real-world legal, accounting, tax, employment, privacy, regulated-finance, procurement, security or other high-consequence decision still requires the appropriate qualified professional and accountable human approval before action.
