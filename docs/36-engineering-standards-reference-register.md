# Engineering Standards & Reference Register

**Version:** 1.0.4  
**Status:** Initial authoritative reference baseline; applicability and project tailoring required  
**Prepared / last verified:** 2026-12-29  
**Owner:** Company Engineering System Owner  
**Tracking:** [Issue #54](https://github.com/telar-lab/engineering-system/issues/54)

## 1. Purpose

This register identifies external standards and reference frameworks that inform the Company's Skills and engineering controls. It records source authority, exact edition/status where verified, intended use and limitations.

A reference is not automatically a contractual requirement. A mapping to a standard does not establish certification, legal compliance, audit assurance or product conformance. The project owner must select the applicable target, qualified reviewers and evidence.

## 2. Reference register

| Domain | Reference | Verified edition / status at 2026-12-26 | Intended use | Important limitation |
|---|---|---|---|---|
| Product quality | ISO/IEC 25010 | 2023 edition, published International Standard | Product quality model for requirements, evaluation and quality attributes. | Model reference only; does not prescribe one universal numeric score or certify a product. |
| Accessibility | W3C WCAG | WCAG 2.2, W3C Recommendation; publication history confirms Recommendation status | Web content accessibility requirements and test planning. Select target conformance level per project. | Automated scans alone do not prove conformance; jurisdiction/customer requirements may differ. |
| Application security | OWASP ASVS | Version 5.0.0, stable release published 2025-05-30 | Verifiable security requirements for web applications and services; use risk-appropriate requirement subsets. | Not a substitute for threat modeling, architecture review or authorized penetration testing. |
| Secure development maturity | OWASP SAMM | Current project listing: 2.2.0; SAMM v2 model family | Assess and incrementally improve software assurance maturity across the lifecycle. | Maturity model, not a certification or one-size-fits-all process. |
| Secure software development | NIST SP 800-218 | SSDF v1.1, final (2022-02-03) | Integrate secure development practices into the SDLC. | Baseline is version 1.1 final; SP 800-218 Rev.1 / v1.2 was listed as a draft on 2025-12-17 and must not be represented as final. |
| Generative AI secure development | NIST SP 800-218A | Final community profile (2024-07-26) | Supplement SSDF practices for generative AI and dual-use foundation model development. | Use only where the product/workflow is in scope; not a general AI product certification. |
| AI risk management | NIST AI RMF / SI RMF | AI RMF 1.0 (2023) and NIST AI 600-1 (2024) remain published baselines. Initial public draft SI RMF 2.0 released 2026-12-09; comments due 2027-02-08. | Identify, govern, map, measure and manage AI system risks using the published baseline while tracking the proposed revision. | SI RMF 2.0 is a draft, not a final replacement. Do not silently substitute draft language or claim it is an approved normative baseline. |
| AI management system | ISO/IEC 42001 | 2023 edition, published International Standard | Organizational AI management-system governance for entities developing or using AI systems. | Management-system standard; no claim of certification or conformance without formal assessment. |
| GenAI application security | OWASP GenAI LLM Top 10 | 2026 current release, published 2026-08-04 | Awareness and threat enumeration for LLM and generative-AI application risks, including agentic systems. | Awareness guidance, not a verification standard or certification; map relevant risks to concrete controls and tests. |
| Software supply chain | SLSA | Version 1.2, **Approved/current**; version 1.1 is marked **Retired**. | Use the Build and Source tracks to reason about artifact provenance, source integrity and verification; select track/level targets based on product risk and platform capability. | SLSA is one part of supply-chain assurance; it does not prove code quality, producer trust or transitive dependency safety. Verify actual attestations and platform support; do not claim a level without evidence. |
| Open-source dependency posture | OpenSSF Scorecard | Active OpenSSF project/reference | Assess selected open-source project and dependency security practices. | Scores are signals, not proof of dependency safety or an approval decision. |
| Observability | OpenTelemetry | Semantic Conventions registry v1.46.0 surfaced at verification time | Common naming and attributes for traces, metrics, logs, profiles and resources. | Pin the applicable stable conventions and instrumentation versions; do not assume every convention is stable. |
| Localization / internationalization | Unicode CLDR / UTS #35 | CLDR 49 (2026-10-22); UTS #35 version 49, stable Unicode Technical Standard | Locale identifiers, plural rules, date/time/number/currency/unit formatting, collation, script and regional conventions. | Pin the runtime/library data version actually shipped; locale coverage varies by language. Do not hand-code locale rules. |
| Search guidelines | Google Search Central | Continuously maintained official guidance; verify current page at adoption | Technical SEO, structured-data eligibility and search/content policies. | Structured data does not guarantee rich results or rankings; markup must match visible content and follow spam policies. |
| Delivery performance | DORA | Current official guide describes five delivery performance metrics: change lead time, deployment frequency, failed deployment recovery time, change fail rate and deployment rework rate. The guide references DORA's 2025 research; re-check before adoption. | Measure software delivery throughput and instability for one service at a time; use trends for system improvement. | Context matters; do not turn metrics into individual performance rankings or universal targets. |

## 3. Source links

- ISO/IEC 25010:2023 — https://www.iso.org/standard/25010
- WCAG 2.2 publication status — https://www.w3.org/WAI/news/2023-10-05/wcag22rec/
- WCAG 2.2 Recommendation history — https://www.w3.org/standards/history/WCAG22/
- OWASP ASVS — https://asvs.owasp.org/
- OWASP SAMM — https://owaspsamm.org/model/
- NIST SSDF publications — https://csrc.nist.gov/Projects/ssdf/publications
- NIST SP 800-218 final — https://csrc.nist.gov/Pubs/sp/800/218/Final
- NIST AI RMF — https://www.nist.gov/itl/ai-risk-management-framework
- NIST Generative AI Profile — https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence
- ISO/IEC 42001:2023 — https://www.iso.org/standard/42001
- OWASP GenAI LLM Top 10 2026 — https://github.com/GenAI-Security-Project/GenAI-LLM-Top10
- SLSA v1.2 (current, Approved) — https://slsa.dev/spec/v1.2/
- SLSA v1.1 (Retired historical version) — https://slsa.dev/spec/v1.1/
- OpenSSF Scorecard — https://openssf.org/scorecard/
- OpenTelemetry Semantic Conventions — https://opentelemetry.io/docs/specs/semconv/
- Unicode CLDR releases — https://cldr.unicode.org/downloads/cldr-49
- UTS #35 — https://www.unicode.org/reports/tr35/
- Google Search Central structured data policies — https://developers.google.com/search/docs/appearance/structured-data/sd-policies
- DORA — https://dora.dev/

## 4. Reference governance

For every standard/framework used by a Skill or project:
1. Record the exact source URL, issuing body, title, edition/version and publication status.
2. Distinguish final standards, drafts, retired material, guidance, community tools and legal requirements.
3. Record the specific sections/controls relevant to the Skill; avoid vague references such as "OWASP compliant".
4. Record last-verified date, reviewer and next review trigger.
5. Re-check the primary source before a material release, audit or customer assurance response.
6. Record conflicts and applicability decisions; do not silently select the most convenient reference.
7. Do not copy copyrighted standards text into Skills; summarize the operational requirement and link to the source.

## 5. Project tailoring

Project Engineering Profiles must identify applicable product quality dimensions and acceptance method; accessibility target and supported user/device/assistive-technology matrix; security verification level and threat/risk model; privacy/data-processing jurisdictions and qualified decision owner; performance, availability, recovery and observability targets; AI governance/evaluation profile where AI is present; customer, contractual, regulatory and industry-specific requirements; and evidence owner, review cadence and exception approval authority.

Unknown jurisdiction, contractual obligations or regulated status must be recorded as unknown and escalated to the authorized owner; Skills must not infer them.

## 6. Maintenance

Review this register quarterly and when an issuing body publishes a new edition, draft, retirement notice or material clarification. The primary source controls status. A draft may be tracked for awareness but must never be silently promoted to a normative baseline.


## 7. Primary-source verification pass — 2026-12-27

This is a bounded verification pass against issuing-body / project-owner sources. It does not constitute a complete revalidation of every reference in this register or a legal/compliance assessment.

| Reference | Primary-source observation on 2026-12-27 | Register disposition |
|---|---|---|
| ISO/IEC 25010:2023 | ISO catalogue identifies edition 2, publication 2023-11, status Published / International Standard. | Confirmed; keep the edition explicit. |
| ISO/IEC 42001:2023 | ISO catalogue identifies edition 1, publication 2023-12, status Published / International Standard. | Confirmed; management-system standard, not evidence of certification. |
| W3C WCAG 2.2 | W3C identifies WCAG 2.2 as a Recommendation dated 2024-12-12 and points to the latest published version. | Confirmed; project must select a target conformance level and perform applicable manual testing. |
| OWASP ASVS | Official project site lists version 5.0.0 as a stable release published 2025-05-30. | Confirmed; select risk-appropriate requirements; no conformance claim from reference alone. |
| OWASP GenAI LLM Top 10 | Official project repository identifies 2026 as the current release, published 2026-08-04. | Confirmed as awareness guidance, not a verification standard or certification. |
| SLSA | Official v1.2 specification page identifies Version 1.2 and Status: Approved. | Confirmed; do not claim a track/level without actual attestation and verification evidence. |
| NIST SP 800-218 | NIST publications register continues to list SP 800-218 Rev. 1 / SSDF 1.2 as Draft (initial public draft 2025-12-17); SP 800-218 v1.1 remains Final (2022-02-03). The draft comment period closed 2026-01-30. | Confirmed; v1.1 remains the final baseline in this register. Track v1.2 as a draft, not final. |
| NIST AI risk framework | NIST's current page records the initial public draft of SI RMF 2.0 on 2026-12-09, with comments due 2027-02-08; AI RMF 1.0 was released 2023-01-26. | Updated terminology and status; AI RMF 1.0 / AI 600-1 remain the published references, SI RMF 2.0 remains draft. |
| Unicode CLDR / UTS #35 | Unicode identifies CLDR 49, dated 2026-10-21/22; the release notes list CLDR 49 and 49.1. | Confirmed; pin the actual CLDR/runtime data release shipped by each product. |
| OpenTelemetry Semantic Conventions | Official documentation surfaced Semantic Conventions 1.46.0 at verification time. | Confirmed as a registry snapshot; pin instrumentation and convention stability per implementation. |

Primary sources:
- ISO/IEC 25010:2023: https://www.iso.org/standard/25010
- ISO/IEC 42001:2023: https://www.iso.org/standard/42001
- WCAG 2.2: https://www.w3.org/TR/WCAG22/
- OWASP ASVS: https://asvs.owasp.org/
- OWASP GenAI LLM Top 10: https://github.com/GenAI-Security-Project/GenAI-LLM-Top10
- SLSA v1.2: https://slsa.dev/spec/v1.2/
- NIST SSDF publications: https://csrc.nist.gov/Projects/ssdf/publications
- NIST SI / AI RMF: https://www.nist.gov/itl/si-risk-management-framework
- Unicode CLDR 49: https://cldr.unicode.org/downloads/cldr-49
- UTS #35: https://www.unicode.org/reports/tr35/
- OpenTelemetry Semantic Conventions: https://opentelemetry.io/docs/specs/semconv/

**Not covered by this pass:** OWASP SAMM, OpenSSF Scorecard, Google Search Central policy details, DORA, and jurisdiction-specific legal/regulatory sources. Their entries remain reference pointers requiring adoption-time verification.


## 8. Additional primary-source verification and legal-framework pointers — 2026-12-29

This supplementary pass closes the previously listed source-pointer checks for SAMM, Scorecard, Google structured-data policy and DORA. It also adds EU legal-framework pointers for project owners to assess where relevant. It is not legal advice, a jurisdictional determination, a compliance assessment or certification.

| Reference | Primary-source observation on 2026-12-29 | Register disposition |
|---|---|---|
| OWASP SAMM | OWASP project listing identifies latest version 2.2.0; the model describes five business functions and fifteen security practices with risk-driven maturity levels. | Update the register from the generic v2 label to 2.2.0; select practices and target maturity by organizational risk, not as certification. |
| OpenSSF Scorecard | Official Scorecard site describes checks for risky open-source project practices and supports GitHub Action and CLI use. No fixed normative standard edition is claimed. | Treat as a versioned tool/check signal; pin action/CLI version and inspect individual check semantics at adoption. A score is not proof of dependency safety. |
| Google Search Central structured data | Official policy says markup must represent visible, relevant page content and comply with search spam/content policies; Google does not guarantee rich-result display even for valid markup. | Confirmed as continuously maintained official guidance; re-check policy and feature-specific docs at implementation time. |
| DORA delivery performance | Official DORA metrics guide identifies five measures: change lead time, deployment frequency, failed deployment recovery time, change fail rate and deployment rework rate, grouped into throughput and instability. | Use service-level trends for learning; do not use as individual developer rankings or universal targets. |
| EU General Data Protection Regulation (GDPR), Regulation (EU) 2016/679 | EUR-Lex official text sets rules for processing personal data and its free movement; material scope is defined in Article 2 and territorial scope in Article 3. | Legal framework pointer only. A qualified privacy/legal owner must assess controller/processor roles, processing, territorial reach, national laws and project-specific obligations. |
| EU Artificial Intelligence Act, Regulation (EU) 2024/1689 | EUR-Lex consolidated text includes scope rules for providers, deployers, importers, distributors and certain product manufacturers; the Regulation's obligations and application dates vary by provision. | Legal framework pointer only. Determine role, system classification, intended purpose, territorial scope and applicable dates with qualified counsel; do not infer that every AI feature is high-risk or that the Act replaces GDPR. |

Primary sources added:
- OWASP SAMM project and version: https://owasp.org/projects/samm
- OWASP SAMM model: https://owaspsamm.org/model/
- OpenSSF Scorecard: https://scorecard.dev/
- Google Search Central structured data policies: https://developers.google.com/search/docs/appearance/structured-data/sd-policies
- DORA software delivery metrics: https://dora.dev/guides/dora-metrics/
- DORA metrics history: https://dora.dev/insights/dora-metrics-history/
- GDPR, Regulation (EU) 2016/679: https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/
- AI Act, Regulation (EU) 2024/1689: https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng

**Remaining standards/legal work:** This register now has primary-source pointers for all entries, but project-by-project applicability, exact control mapping, contractual requirements, national transposition/enforcement details, and qualified legal/privacy review remain open. No EU or other jurisdiction is assumed for every company project. The project profile must name the relevant markets, users, processing locations, roles and accountable reviewer before a legal applicability decision is recorded.


## 9. EU AI Act timeline correction — consolidated law as of 2026-12-29

The prior Section 8 AI Act entry was a general pointer. The EUR-Lex consolidated text is dated 27 July 2026 and includes the amendments to application dates. The European Commission and AI Act Service Desk state that most provisions apply from 2 August 2026, with important exceptions:
- prohibited practices and AI literacy obligations applied from 2 February 2025;
- governance and general-purpose AI model obligations applied from 2 August 2025;
- high-risk use cases under Annex III apply from 2 December 2027;
- high-risk AI systems embedded in regulated products under Annex I apply from 2 August 2028;
- certain further amended provisions have their own dates under Article 113.

This register records dates for awareness only. Applicability depends on the system, intended purpose, provider/deployer/importer/distributor role, territorial scope and the relevant amended provision. Do not rely on the original 2024 timeline without checking the consolidated text.

Primary sources checked 2026-12-29:
- EUR-Lex consolidated AI Act, current consolidated version 27 July 2026: https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=OJ%3AL_202401689
- European Commission AI regulatory framework and current implementation timeline: https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai
- AI Act Service Desk, Article 113: https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113

**Applicability remains open at project level.** No project-level legal conclusion, conformity assessment or compliance claim is made by this register.
