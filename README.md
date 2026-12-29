# Telar Otragh Lab — Engineering System

نظام مشترک مهندسی و تحویل نرم‌افزار برای محصولات و پروژه‌های Telar Otragh Lab.

> **وضعیت: Policy Baseline Approved & Merged — v1.0.0 (2026-12-12).** سیاست‌های POL-00 تا POL-18 تصویب و در `main` ادغام شده‌اند. مرجع تغییرناپذیر نسخه فعلی: `66d6cc02784a8145c165dcae26908dd74da2dedc`. Tag/Release رسمی GitHub هنوز منتشر نشده؛ پروژه‌ها می‌توانند با Pin کردن همین SHA فرآیند Adoption را آغاز کنند. تصویب مرکزی به معنی انطباق پروژه یا اثبات اجرای کنترل نیست. افزونه POL-19 (کنترل مصرف گیت‌هاب و بودجه CI) در 2026-12-16 تصویب و مؤثر شد؛ نسخه POL-19 v1.1.0 (اجرای صرفاً GitHub-hosted) در 2026-12-25 تصویب و مؤثر شد؛ افزونه POL-20 (عملیات مستقل Agentها، مستندات‌محور بودن و بهره‌وری API/Token) در 2026-12-18 تصویب و مؤثر شد؛ جزئیات در Policy Register نسخه 1.6.0.

## هدف
یک روش سبک، تکرارپذیر و مبتنی بر شواهد برای کشف مسئله، طراحی، توسعه، تست، امنیت، انتشار، عملیات، تحویل مشتری و سیستم‌های AI؛ بدون تحمیل Stack یا زیرساخت یک پروژه به پروژه دیگر.

## شروع سریع
1. [منشور و اصول](docs/00-charter.md)
2. [حاکمیت و حق تصمیم](docs/01-governance.md)
3. [چرخه عمر، DoR و DoD](docs/02-lifecycle.md)
4. [پروفایل مهندسی پروژه](docs/14-project-profile.md)
5. [رجیستری کنترل‌ها و شواهد](docs/12-controls-evidence.md)
6. [وضعیت و تصویب سیاست‌ها](docs/15-policy-register.md)

## استانداردها
| حوزه | سند |
| --- | --- |
| Governance | [01-governance](docs/01-governance.md) |
| Lifecycle | [02-lifecycle](docs/02-lifecycle.md) |
| Architecture | [03-architecture](docs/03-architecture.md) |
| Development | [04-development](docs/04-development.md) |
| Quality Engineering | [05-quality](docs/05-quality.md) |
| Product Design & UX Engineering | [16-product-design-ux](docs/16-product-design-ux.md) |
| Release & Operations | [06-release-operations](docs/06-release-operations.md) |
| Security & Privacy | [07-security-privacy](docs/07-security-privacy.md) |
| Incident & Vulnerability | [08-incident-vulnerability](docs/08-incident-vulnerability.md) |
| AI Engineering | [09-ai-engineering](docs/09-ai-engineering.md) |
| Project & Client Delivery | [10-project-client-delivery](docs/10-project-client-delivery.md) |
| Documentation & Knowledge | [11-documentation-knowledge](docs/11-documentation-knowledge.md) |
| Controls & Evidence | [12-controls-evidence](docs/12-controls-evidence.md) |
| Metrics & Improvement | [13-metrics](docs/13-metrics.md) |
| Project Tailoring | [14-project-profile](docs/14-project-profile.md) |
| Policy Register | [15-policy-register](docs/15-policy-register.md) |
| Skills Governance | [17-skills-governance](docs/17-skills-governance.md) |
| Branch & Merge Governance | [18-branch-protection-and-merge-policy](docs/18-branch-protection-and-merge-policy.md) |
| Change & Evidence | [19-change-and-evidence-policy](docs/19-change-and-evidence-policy.md) |
| Project Adoption & Audit | [22-project-adoption-and-conformance](docs/22-project-adoption-and-conformance.md) |
| Risk Classification & Lifecycle Gates | [23-risk-classification-and-lifecycle-gates](docs/23-risk-classification-and-lifecycle-gates.md) |
| Project Capability Profiles | [24-project-type-tailoring](docs/24-project-type-tailoring.md) |
| Standards Versioning & Adoption | [25-standards-versioning-and-adoption](docs/25-standards-versioning-and-adoption.md) |
| GitHub Usage & CI Budget Control | [30-github-usage-and-ci-cost-control](docs/30-github-usage-and-ci-cost-control.md) |
| Agent Operating & API Efficiency | [31-agent-operating-and-api-efficiency](docs/31-agent-operating-and-api-efficiency.md) |
| Company Skills Architecture | [32-company-skills-architecture](docs/32-company-skills-architecture.md) |
| Skills Lifecycle & Routing | [33-skills-lifecycle-and-routing](docs/33-skills-lifecycle-and-routing.md) |
| Company Skills Capability & Depth Audit | [35-company-skills-capability-and-depth-audit](docs/35-company-skills-capability-and-depth-audit.md) |
| Engineering Standards Reference Register | [36-engineering-standards-reference-register](docs/36-engineering-standards-reference-register.md) |
| Company Skills Substantive Content Audit | [38-company-skills-substantive-content-audit](docs/38-company-skills-substantive-content-audit.md) |

## Templates
- [Issue](templates/issue.md)
- [Pull Request](templates/pull-request.md)
- [ADR](templates/adr.md)
- [Release Readiness](templates/release-readiness.md)
- [Incident & Postmortem](templates/incident.md)
- [Exception / Risk Acceptance](templates/exception.md)
- [Project Engineering Profile](templates/project-profile.md)
- [Security Review](templates/security-review.md)
- [AI Evaluation](templates/ai-evaluation.md)
- [Change Request](templates/change-request.md)
- [Client Acceptance & Handover](templates/client-acceptance.md)
- [UX/UI Review & Design Handoff](templates/ux-ui-review.md)

## Source of truth
- این Repository: نسخه‌بندی و تاریخچه استانداردهای مشترک مهندسی، کنترل‌ها و Templateها.
- Notion Software Business OS: تصمیم‌های راهبردی شرکت، صفحه‌های راهنما، وضعیت اجرا و پیوند به منابع.
- مخزن هر پروژه: کد، Issue، PR، CI، Release و مستندات فنی اختصاصی.
- Word/PDF: اسناد رسمی مشتری، پیشنهاد، قرارداد و صورت‌جلسه تحویل.
- ابزار مالی مصوب: سوابق رسمی مالی.

اگر نسخه Notion و GitHub تعارض داشتند، تعارض باید ثبت و حل شود؛ هیچ‌کدام بی‌صدا بازنویسی دیگری نیست.

## مرزهای مهم
- Production، داده واقعی، Migration، Restore، پرداخت/SMS/Email واقعی، انتشار عمومی، هزینه‌کرد و تغییر دسترسی نیازمند مجوز انسانی مستقل و دقیق‌اند.
- AI Agent اختیار Approval، پذیرش ریسک یا ارتقای مجوز خود را ندارد.
- Otragh یک نمونه پروژه‌ای است؛ محدودیت‌های cPanel، بدون SSH، Branchها و Cron آن به سایر پروژه‌ها تعمیم داده نمی‌شوند.
- این نظام ادعای گواهی ISO، NIST یا OWASP و انطباق حقوقی رسمی ندارد.

## منابع روش‌شناختی
- [DORA metrics](https://dora.dev/guides/dora-metrics/)
- [DORA continuous delivery](https://dora.dev/capabilities/continuous-delivery/)
- [NIST SSDF SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final)
- [OWASP SAMM](https://owaspsamm.org/model/)

## مشارکت و تغییر

- [راهنمای مشارکت](CONTRIBUTING.md)
- Pull Request template: [.github/pull_request_template.md](.github/pull_request_template.md)
- GitHub Issue templates: [.github/ISSUE_TEMPLATE](.github/ISSUE_TEMPLATE/engineering-task.md)
هر تغییر استاندارد از Branch و PR انجام می‌شود. PR باید دلیل، دامنه، اثر، ریسک، شواهد، مهاجرت سند و اثر بر پروژه‌های موجود را توضیح دهد. سیاست‌های POL-00 تا POL-20 در Policy Register به وضعیت Approved و Effective رسیده‌اند؛ هر تغییر بعدی نیازمند نسخه‌بندی و PR است.


## Company Engineering Skills
The proposed 50-Skill company library (all current versions pending fresh exact-snapshot owner approval) is governed by [Skill Governance](docs/17-skills-governance.md), organized by [Company Skills Architecture](docs/32-company-skills-architecture.md), indexed in [skills/](skills/README.md), and routed by [Skills Lifecycle & Routing](docs/33-skills-lifecycle-and-routing.md). [Product Design Workflow](docs/28-product-design-workflow.md) defines the design-to-code lifecycle; [Skills Validation & Distribution](docs/29-skills-validation-and-distribution.md) defines structural, specialist, behavioral and host-adoption gates. The canonical library is not automatically activated in every host; consult the lifecycle and exact release evidence before claiming adoption.

## Project Engineering Profiles
See [Project Profiles](docs/projects/README.md) for current known projects. Profiles distinguish verified facts from unknowns and must be reconciled with each project's live repository and customer approvals.


## Operational Governance Addenda

The v1.0 standards, Policy Register, Skills catalogue and Project Engineering Profiles remain the foundational baseline. These supplemental documents record verified cross-repository operating constraints:

- [Branch Protection and Merge Policy](docs/18-branch-protection-and-merge-policy.md)
- [Change Control and Evidence Policy](docs/19-change-and-evidence-policy.md)
- [Repository Register and Cross-Project Baseline](docs/20-repository-register.md)
- [Engineering Event Log](docs/21-engineering-event-log.md)

These addenda are approved and effective where recorded in the Policy Register. The Policy Register remains the authoritative approval ledger; adding or merging a document alone does not make it effective.

## Project Adoption & Independent Audit

- [Central Readiness, Pilot Execution and Portfolio Closure Gates — 2026-12-12](docs/27-central-readiness-and-closure.md)
- [Portfolio Baseline Audit — 2026-12-12](docs/adoption/2026-12-12-portfolio-baseline-audit.md)

- [Project Adoption, Conformance and Independent Audit](docs/22-project-adoption-and-conformance.md)
- [Project Control Register template](templates/project-control-register.md)
- [Dependency and Blocker Register template](templates/project-dependency-register.md)
- [Project Engineering Event Log template](templates/engineering-event-log.md)
- [Independent Project Audit template](templates/project-audit-report.md)
- [Portable Agent Handoff template](templates/agent-handoff.md)

These materials define how each project adopts the shared standards locally and how an independent reviewer verifies actual evidence. They do not imply that any project has already adopted or passed an audit.

## Universal Risk, Lifecycle and Project Tailoring

- [Risk Classification and Lifecycle Gate Standard](docs/23-risk-classification-and-lifecycle-gates.md)
- [Project Type Capability Profiles and Tailoring](docs/24-project-type-tailoring.md)
- [Project Start and Adoption Checklist](templates/project-start-checklist.md)
- [Non-Functional Requirements template](templates/non-functional-requirements.md)
- [Project Data Inventory template](templates/data-inventory.md)
- [Operational Readiness Review template](templates/operational-readiness.md)

These standards provide risk-based gates and composable capability profiles for all current and future projects. They do not mandate a shared technology stack or assert that any project has passed the gates.

## Standards Versioning and Project Bootstrap

- [Standards Versioning, Adoption and Compatibility Lifecycle](docs/25-standards-versioning-and-adoption.md)
- [Project Bootstrap Kit](project-bootstrap/README.md)

The bootstrap kit is stack-neutral and intentionally does not install dependencies, configure secrets, enable platform protection or deploy applications. Select and adapt only applicable records after inspecting the actual project.

## Engineering System Maintenance
- [GitHub usage and CI budget control](docs/30-github-usage-and-ci-cost-control.md)
- [Agent operating and API efficiency](docs/31-agent-operating-and-api-efficiency.md)
- [Agent Operating Protocol Skill](skills/agent-operating-protocol/SKILL.md)

- [Standards versioning and adoption](docs/25-standards-versioning-and-adoption.md)
- [Project bootstrap kit](project-bootstrap/README.md)
- [Repository and PR status register](docs/20-repository-register.md)
- [Engineering event log](docs/21-engineering-event-log.md)
- [Cross-project adoption portfolio — Issue #16](https://github.com/telar-lab/engineering-system/issues/16)

The repository register is a dated snapshot, not a live dashboard. Refresh GitHub state before making decisions. Project-specific status must be reverified in the owning repository.

## Owner Approval and Activation

- [Owner Approval and Engineering System Activation](docs/26-owner-approval-and-activation.md)
- [Policy Decision Record template](templates/policy-decision-record.md)

These documents separate authored, validated, reviewed, approved, merged, released, adopted and verified states. They do not authorize merges or account/platform changes by themselves.


## Company Skills v2 — governance and review

- [Independent specialist review packets](docs/40-independent-specialist-review-packets.md)
- [Delegated owner human-gate decisions and risk acceptance](docs/41-delegated-owner-human-gates-and-risk-acceptance.md)
- [50-Skill substantive content audit](docs/38-company-skills-substantive-content-audit.md)
- [Cross-Skill routing scenario matrix](docs/39-cross-skill-routing-scenario-matrix.md)

Owner delegation may waive independent review as a blocker for internal candidate development; it does not create a specialist opinion, legal determination, certification or production authorization.
