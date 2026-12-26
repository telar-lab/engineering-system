# Engineering Standards & Reference Register

**Version:** 1.0.3  
**Status:** Initial authoritative reference baseline; applicability and project tailoring required  
**Prepared / last verified:** 2026-12-26  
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
| Secure development maturity | OWASP SAMM | SAMM v2 model | Assess and incrementally improve software assurance maturity across the lifecycle. | Maturity model, not a certification or one-size-fits-all process. |
| Secure software development | NIST SP 800-218 | SSDF v1.1, final (2022-02-03) | Integrate secure development practices into the SDLC. | Baseline is version 1.1 final; SP 800-218 Rev.1 / v1.2 was listed as a draft on 2025-12-17 and must not be represented as final. |
| Generative AI secure development | NIST SP 800-218A | Final community profile (2024-07-26) | Supplement SSDF practices for generative AI and dual-use foundation model development. | Use only where the product/workflow is in scope; not a general AI product certification. |
| AI risk management | NIST AI RMF | AI RMF 1.0 (2023) and Generative AI Profile NIST AI 600-1 (2024) | Identify, govern, map, measure and manage AI system risks. | NIST states AI RMF is being revised; a draft SI RMF 2.0 appeared in December 2026. Track drafts separately and do not treat them as final requirements. |
| AI management system | ISO/IEC 42001 | 2023 edition, published International Standard | Organizational AI management-system governance for entities developing or using AI systems. | Management-system standard; no claim of certification or conformance without formal assessment. |
| GenAI application security | OWASP GenAI LLM Top 10 | 2026 current release, published 2026-08-04 | Awareness and threat enumeration for LLM and generative-AI application risks, including agentic systems. | Awareness guidance, not a verification standard or certification; map relevant risks to concrete controls and tests. |
| Software supply chain | SLSA | Version 1.2, **Approved/current**; version 1.1 is marked **Retired**. | Use the Build and Source tracks to reason about artifact provenance, source integrity and verification; select track/level targets based on product risk and platform capability. | SLSA is one part of supply-chain assurance; it does not prove code quality, producer trust or transitive dependency safety. Verify actual attestations and platform support; do not claim a level without evidence. |
| Open-source dependency posture | OpenSSF Scorecard | Active OpenSSF project/reference | Assess selected open-source project and dependency security practices. | Scores are signals, not proof of dependency safety or an approval decision. |
| Observability | OpenTelemetry | Semantic Conventions registry v1.46.0 surfaced at verification time | Common naming and attributes for traces, metrics, logs, profiles and resources. | Pin the applicable stable conventions and instrumentation versions; do not assume every convention is stable. |
| Localization / internationalization | Unicode CLDR / UTS #35 | CLDR 49 (2026-10-22); UTS #35 version 49, stable Unicode Technical Standard | Locale identifiers, plural rules, date/time/number/currency/unit formatting, collation, script and regional conventions. | Pin the runtime/library data version actually shipped; locale coverage varies by language. Do not hand-code locale rules. |
| Search guidelines | Google Search Central | Continuously maintained official guidance; verify current page at adoption | Technical SEO, structured-data eligibility and search/content policies. | Structured data does not guarantee rich results or rankings; markup must match visible content and follow spam policies. |
| Delivery performance | DORA | Current DORA guides and capability research; exact revision must be checked at adoption | Measure software delivery performance and identify system-level improvement capabilities. | Metrics are for learning and system improvement, not individual developer ranking or universal targets. |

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
