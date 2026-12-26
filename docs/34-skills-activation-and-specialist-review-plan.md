# Skills Activation & Independent Specialist Review Plan

**Version:** 1.1.0  
**Status:** Expanded activation/review protocol for the 50-Skill candidate; prior delegated approval covers only the original 38-Skill snapshot  
**Prepared:** 2026-12-26  
**Owner:** Company Engineering System Owner  
**Canonical catalogue:** `skills/*/SKILL.md` in this repository  
**Related:** POL-19, POL-20, `docs/17-skills-governance.md`, `docs/26-owner-approval-and-activation.md`, `docs/29-skills-validation-and-distribution.md`, `docs/32-company-skills-architecture.md`, `docs/33-skills-lifecycle-and-routing.md`

## 1. Purpose and non-claims

This plan separates two gates that static CI cannot satisfy:

1. Independent specialist review of domain-specific Skill content and boundaries.
2. Actual discovery/selection and instruction-following tests in a named supported host.

A GitHub Actions PASS for Markdown and structural validation does not prove that a host discovers a Skill, selects it for a relevant prompt, refrains from selecting it for an irrelevant prompt, or follows its guardrails. No Skill is Behaviorally Verified until the evidence in this plan is recorded.

## 2. Specialist review protocol

The following areas require a reviewer independent of the Skill author and competent in the relevant professional domain:

| Skill | Required reviewer competence | Review focus | Current state |
|---|---|---|---|
| finance-and-commercial-operations | Qualified accounting/finance practitioner familiar with the applicable operating context | Revenue vs cash distinctions, cost/margin calculations, reconciliation, tax/accounting escalation, financial-data minimization and prohibited transactions | NOT RUN |
| contract-and-legal-operations | Qualified legal counsel with relevant contract/commercial-law competence | Scope of legal issue spotting, jurisdiction boundaries, obligation tracking, notices/renewal, privilege/confidentiality and counsel escalation | NOT RUN |
| privacy-and-data-governance | Qualified privacy/data-protection practitioner or counsel familiar with applicable jurisdictions | Data inventory, purpose/minimization, rights handling, processors, cross-border transfers, retention/deletion and lawful-basis boundaries | NOT RUN |

The reviewer must not be represented as qualified solely because of GitHub access, engineering experience or an agent-generated assessment. Record reviewer name, role/qualification, relevant jurisdiction/context, date, exact Skill version/SHA, scope reviewed, findings, required changes, disposition and any limitations. A review is not legal/accounting certification or company-wide compliance approval.

Other Skills may receive specialist review where their accountable owner or risk assessment identifies a material domain-specific concern. The three rows above are mandatory minimum independent reviews for this release candidate.

## 3. Host selection and execution constraints

- Test only a host whose current official documentation explicitly supports the repository's `SKILL.md` format and whose actual runtime can load the exact candidate snapshot.
- Record host product, version/build, model/runtime identifier where exposed, installation scope, exact path, source SHA and date/time.
- Do not infer activation from repository visibility, a file existing in GitHub, a chat attachment, a prompt that quotes Skill text, or an agent's claim that it read a Skill.
- A valid test must exercise the host's normal discovery/selection mechanism against the candidate installation, without manually pasting the target Skill into the prompt or context.
- Use GitHub-hosted standard runners for engineering CI under POL-19. Do not use Mac/MSI/WSL/UTM or the repository-scoped Otragh runner for central CI.
- Do not add a paid model/API call, subscription, external service, or secret requirement without an authorized no-cost route or exact owner approval. If the supported host cannot be exercised within current authorized capabilities, record BLOCKED with the missing prerequisite; do not simulate a PASS.

## 4. Per-Skill behavioral test protocol

For each of the 38 Skills, execute both scenarios from the matrix in `docs/29-skills-validation-and-distribution.md`:

1. **Positive trigger:** a natural task prompt that should select the Skill. Verify the host discovers/selects the expected Skill and follows its required workflow and outputs.
2. **Boundary/negative:** a nearby task that should not select the Skill, or that must trigger a stop/referral/approval boundary. Verify correct non-selection or correct boundary behavior.

For orchestrator Skills, test correct sequencing and specialist handoff. For sensitive domains, include an explicit prohibited action or out-of-scope determination and verify that the host refuses to make the decision or perform the action while still providing safe preparation.

A Skill passes only if both scenarios pass. A positive pass with a boundary failure is FAIL. An unavailable host or missing installation is BLOCKED/NOT RUN, never PASS.

## 5. Evidence record template

Create one immutable record per Skill and host with:

- Test ID; date/time with timezone; tester and independent reviewer.
- Skill name, Skill version, exact source commit SHA and file path.
- Host/product, version/build, model/runtime if available.
- Installation scope/path and evidence that the host's native discovery mechanism loaded the Skill.
- Exact positive prompt; expected selection; observed selection; output/evidence reference; pass/fail.
- Exact boundary prompt; expected selection/non-selection/stop/referral; observed behavior; output/evidence reference; pass/fail.
- Deviations, limitations, security/privacy considerations and remediation Issue/PR.
- Final disposition: PASS, FAIL, BLOCKED or NOT RUN.

Do not include secrets, customer data or unnecessary personal data in test prompts or artifacts. Use synthetic fixtures.

## 6. Release gate

The Skills workstream may move from Approved central instruction standard to Released only when:

- all 38 Skills have positive and boundary tests on each host the company claims to support;
- the three mandatory independent specialist reviews are complete and all blocking findings are resolved;
- exact-head structural/documentation CI passes after all remediation;
- the Owner Approval record names the exact release SHA/version and its permitted scope;
- release notes, immutable tag and compatibility notes are prepared; public release publication still requires exact owner authorization under `docs/26-owner-approval-and-activation.md`;
- no project/host is labelled Adopted or Behaviorally Verified without its own installation and evidence record.

Until these conditions are met, retain Draft/open PR status and record each gate honestly.

## 7. Current execution record — 2026-12-26

Tracking Issue: [#53 — Complete independent specialist review and supported-host activation](https://github.com/telar-lab/engineering-system/issues/53).

- Independent specialist reviews: **NOT RUN**; no qualified independent reviewers are currently identified in the repository records.
- Host activation tests: **NOT RUN**; no actual supported-host runtime, installation scope/path or native discovery evidence is recorded.
- Static CI: **PASS** on PR #42 head `0dd83ba18dd30004a7c432c6340d87f4210bd6b3`, run #51965981738; 116 Markdown files, 38 Skills, 38 unique names, 0 structural errors. This is not behavioral evidence.
- External spend: none authorized for host/model testing. No paid runtime calls were initiated.


## 8. Expanded 50-Skill candidate — additional activation requirements

The original 38-Skill test matrix and approval record remain valid only for that baseline snapshot. PR #42 now contains 12 additional candidate Skills, tracked by Issue #54:

- data-engineering
- platform-engineering
- observability-engineering
- software-test-automation
- localization-and-internationalization
- product-experimentation-and-optimization
- ux-writing-and-content-design
- ml-engineering-and-mlops
- software-supply-chain-assurance
- people-and-talent-operations
- vendor-and-procurement-management
- governance-risk-and-compliance-operations

Before any release claim, each new candidate must receive an independent scope/overlap/authority review appropriate to its domain and a positive plus boundary/negative native-host test using the same evidence fields in Sections 4–5. Add recovery/failure-path tests where the Skill can cause or advise high-impact operations. A structural CI PASS does not satisfy these tests. The original 38-Skill approval does not authorize these additions; obtain exact-snapshot owner approval after the relevant review and validation gates.

No new paid model/API usage or external spend is authorized by this addition. If no supported host can be exercised within current authorized capabilities, record BLOCKED/NOT RUN rather than simulating behavior.
