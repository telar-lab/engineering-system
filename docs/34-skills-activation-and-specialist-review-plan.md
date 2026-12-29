# Skills Activation & Independent Specialist Review Plan

**Version:** 1.1.0
**Status:** Expanded activation/review protocol for the 50-Skill candidate; historical approval applies only to exact snapshot 0dd83ba18dd30004a7c432c6340d87f4210bd6b3; current 50-Skill candidate is unapproved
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

For each of the 50 current Skills, execute both scenarios from the matrix in `docs/29-skills-validation-and-distribution.md`:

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

- all 50 current Skills have positive and boundary tests on each host the company claims to support;
- the three mandatory independent specialist reviews are complete and all blocking findings are resolved;
- exact-head structural/documentation CI passes after all remediation;
- the Owner Approval record names the exact release SHA/version and its permitted scope;
- release notes, immutable tag and compatibility notes are prepared; public release publication still requires exact owner authorization under `docs/26-owner-approval-and-activation.md`;
- no project/host is labelled Adopted or Behaviorally Verified without its own installation and evidence record.

Until these conditions are met, retain Draft/open PR status and record each gate honestly.

## 7. Historical execution record — 2026-12-26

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


## 9. Current 50-Skill candidate — approval and activation scope

The earlier 38-row matrix and any prior approval record are historical. The approval in docs/26 applies only to exact source snapshot 0dd83ba18dd30004a7c432c6340d87f4210bd6b3. All 38 baseline Skills have since changed and been PATCH-versioned; 12 additional Skills have been added. Therefore no current Skill version is covered by the old approval, and no current 50-Skill version may be described as host-activated or behaviorally verified.

Native supported-host activation is required for **all 50 current Skill versions**, with at least one positive and one boundary/negative scenario per Skill, plus failure/recovery cases where risk warrants. Specialist review must cover all domains requiring qualified judgment, including Finance/Accounting, Contract/Legal, Privacy/Data Protection, People/Talent, Vendor/Procurement, GRC/Compliance, AI/ML and software supply-chain capabilities as appropriate. Record host/version, exact Skill version/SHA, installation/discovery, trigger evidence, task behavior, limitations and reviewer. If a host cannot be tested within authorized capabilities, record BLOCKED/NOT RUN.

Fresh owner approval must reference the exact 50-Skill snapshot only after the applicable independent reviews and behavioral gates are satisfied. No approval is implied by structural CI or by this plan.


## 10. Historical OpenCode candidate-host protocol checkpoint — 2026-12-26

The first candidate-host test design is recorded in [docs/37-opencode-host-activation-test-protocol.md](37-opencode-host-activation-test-protocol.md). OpenCode is a documented compatibility candidate because its official documentation supports native `SKILL.md` discovery and configurable skill sources. This was a historical checkpoint. Section 11 supersedes its version-pin statement; no runtime test has run.

The protocol separates:
- Level A: repository structural validation;
- Level B: native host discovery and exact Skill-body loading, without model inference where a documented host test seam permits it;
- Level C: real model selection and instruction-following tests, requiring an authorized inference route.

At that historical checkpoint, Level B had not run, Level C was BLOCKED/NOT RUN, and specialist review had not run. The later pinned source review and Level B1 result are recorded in Sections 12–13. A mocked provider still cannot be reported as model behavior.


## 11. Historical OpenCode pin and test-seam feasibility checkpoint — 2026-12-27

The candidate release is now pinned for future controlled testing to **OpenCode v2.6.7** (released 2026-12-22). This is a proposed reproducibility pin only; the binary has not yet been installed or executed in GitHub Actions. See [the detailed protocol](37-opencode-host-activation-test-protocol.md).

Official documentation confirms configurable `skills` sources, path-derived Skill IDs, metadata-only advertisement and native body loading through the `skill` tool. The running server's `GET /api/skill` inventory route is a potentially useful diagnostic, but it is not documented as a stable public API. Upstream issue #63221 also records a cold-start race affecting one-shot API reads. Any future harness must verify the pinned source/route, use a persistent server, wait for initialization under a bounded timeout and preserve all responses.

At the time of this initial feasibility note, no non-inference seam had yet been established and Level B was still BLOCKED/NOT RUN. The later source inspection identified a version-pinned experimental body-read route and the exact-head Level B1 result is recorded in Sections 12–13. Level C remains BLOCKED/NOT RUN; no specialist review or fresh owner approval is implied.


## 12. Historical gate checkpoint — 2026-12-27

This section supersedes conflicting historical wording in Sections 4, 6, 7 and 10 for the 50-Skill test scope. The SHA and CI run recorded below describe the snapshot at the time of this checkpoint, not a live branch pointer.

- **Level A structural CI:** PASS on exact head; GitHub-hosted run [#52123865434](https://github.com/telar-lab/engineering-system/actions/runs/52123865434), job `Validate documentation and Skills`; Markdown/link validation and central Skills catalogue validation succeeded.
- **Level B1 native registry discovery and exact Skill-body loading:** PASS for pinned OpenCode v2.6.7. Exact PR head `e0a912a8a7f8cc633a87c27cdc15267cfe3865d1` passed GitHub-hosted run [#52134599345](https://github.com/telar-lab/engineering-system/actions/runs/52134599345): all 50 repository Skill IDs were discovered, all 50 exact model-facing bodies matched, and an unknown Skill returned 404. Any subsequent candidate change requires a fresh exact-head run.
- **Level B2 native Skill tool permission enforcement/invocation:** NOT RUN by the file-read harness; the experimental endpoint bypasses `SkillTool.Plugin` permission assertion.
- **Level C model selection/instruction following:** BLOCKED / NOT RUN. No authorized no-cost inference route is established; no paid inference is permitted.
- **Independent specialist review:** NOT RUN. Qualified independent reviewers are not identified in the evidence record.
- **Fresh owner approval:** NOT GRANTED for the current 50-Skill snapshot.
- **Merge/release/project adoption:** NOT AUTHORIZED / NOT DONE. PR #42 remains Draft/open/unmerged.

The 50-row matrix contains test designs, not executed behavioral evidence. Structural CI does not satisfy Level B, Level C, specialist review or owner approval. Do not mark the candidate Released, Adopted or Behaviorally Verified.


**Live status rule:** Always read the current exact head, base and latest exact-head CI from [PR #42](https://github.com/telar-lab/engineering-system/pull/42) and its linked [Issue #53](https://github.com/telar-lab/engineering-system/issues/53). This document must not be treated as a live SHA mirror because every documentation commit changes the head. Any later branch commit requires a new exact-head CI result.


## 13. Historical OpenCode native body-load harness checkpoint — 2026-12-27

The v2.6.7 tag source establishes a version-pinned, experimental `GET /api/experimental/skill/:skillID/file/*` route backed by `Skill.Service.read`, which uses the same content-resolution path as native Skill instructions. `GET /api/skill` supplies the registered Skill inventory. A no-inference GitHub-hosted harness checks all 50 IDs and exact bodies. Exact-head run [#52134599345](https://github.com/telar-lab/engineering-system/actions/runs/52134599345) passed on `e0a912a8a7f8cc633a87c27cdc15267cfe3865d1`. See `docs/37-opencode-host-activation-test-protocol.md` Section 11. The route is not stable API; this result proves only Level B1 for the pinned version, not SkillTool permission enforcement (B2) or model behavior (C).

## 14. Historical exact-head evidence — 2026-12-27 (superseded by Section 15)

The current candidate head for PR #42 is `b238b97e7d103de100f36aff2a3134ce42c11065` (base `main` at `584fd058583c9cb16449302694009cc468d05386`). The following GitHub-hosted standard-runner checks verified this exact SHA:

- **Level A / Documentation Quality — PASS:** run [#52138717534](https://github.com/telar-lab/engineering-system/actions/runs/52138717534), run 542. Checkout SHA verified; 133 Markdown files passed; 8 unit tests passed; 50 Skills discovered; 50 unique names; zero structural errors; 31 cross-Skill scenarios validated with all 50 Skill IDs referenced.
- **Level B1 / OpenCode native discovery and exact body loading — PASS:** run [#52138717471](https://github.com/telar-lab/engineering-system/actions/runs/52138717471), run 33. Pinned OpenCode v2.6.7 discovered all 50 repository Skills, exact-matched all 50 model-facing bodies, and returned 404 for an unknown Skill. Three built-ins were separately allowed. No provider credentials or model inference were used.

**Still open:** Level B2 native SkillTool permission enforcement/invocation; Level C real model selection/instruction following (BLOCKED / NOT RUN absent authorized no-cost inference); independent qualified specialist reviews; fresh owner approval for this exact 50-Skill SHA. No merge, release, persistent host install, production action or project adoption. PR #42 remains Draft/open/unmerged.

## 15. Latest exact-head B1/B2 checkpoint — 2026-12-27

Current candidate SHA: `66580f4098f776985fce67800ca7b1b0d39a8e84`.

- **Level A PASS:** Documentation Quality [run #52140013394](https://github.com/telar-lab/engineering-system/actions/runs/52140013394): 133 Markdown files, 8 unit tests, 50 Skills, zero structural errors, 31 routing scenarios and all 50 Skill IDs referenced.
- **Level B1 PASS:** OpenCode Native Skills Activation [run #52140013357](https://github.com/telar-lab/engineering-system/actions/runs/52140013357): OpenCode v2.6.7 discovered and exact-matched all 50 Skill bodies; unknown Skill returned 404.
- **Level B2 PASS:** in the same run, the native SkillTool allow/deny job invoked `SkillTool.Plugin` through a loopback mock provider. The allow case returned the Skill body; the explicit deny case rejected loading and did not expose the body. No model inference or paid API was used.

Level C remains BLOCKED / NOT RUN; specialist reviews remain NOT RUN; fresh exact-snapshot owner approval remains NOT GRANTED. No merge, release, persistent host installation or project adoption. PR #42 remains Draft/open/unmerged.



## 16. Canonical exact-head checkpoint — 2026-12-29

The prior Section 15 SHA and run IDs are historical and superseded. The canonical PR #42 head at the start of this checkpoint was `caea7a23b4b7f8e1c84561516a280fcc038fa35c`.

- **Level A PASS:** Documentation Quality run [#52140150914](https://github.com/telar-lab/engineering-system/actions/runs/52140150914), exact PR-head checkout verified; 133 Markdown files, 8 validator unit tests, 50 Skills, 50 unique names, zero structural errors, 31 routing scenarios and all 50 Skill IDs covered.
- **Level B1 PASS:** OpenCode Native Skills Activation run [#52140150952](https://github.com/telar-lab/engineering-system/actions/runs/52140150952), exact PR-head checkout verified; OpenCode v2.6.7 discovered all 50 Skills, exact-matched all 50 model-facing bodies and returned 404 for an unknown Skill.
- **Level B2 PASS:** the same native-host workflow completed its separate native SkillTool permission/invocation job. The allow case loaded `agent-operating-protocol`; explicit deny blocked the invocation without exposing the Skill body. This used a loopback-only deterministic mock provider, not model inference.
- **Level C:** BLOCKED / NOT RUN; no authorized no-cost inference route is established.
- **Independent qualified specialist review:** NOT RUN.
- **Fresh owner approval for the exact final 50-Skill snapshot:** NOT GRANTED.
- **Disposition:** PR #42 remains Draft/open/unmerged. No release, persistent host installation, production action or project adoption.

The exact-head run evidence above is historical as soon as any subsequent commit changes the branch head. The next candidate SHA must receive fresh applicable CI before it can be called validated.


## 17. Independent specialist review packet

The actionable review instructions, domain-specific questions, qualification/independence requirements, severity rubric, response template and eight-domain tracking matrix are prepared in [docs/40-independent-specialist-review-packets.md](40-independent-specialist-review-packets.md).

Packet preparation is not a review result. At this checkpoint no qualified independent reviewer has been identified or signed off; all eight domain rows remain NOT RUN. The final review candidate SHA must be frozen before reviewers begin. Any later change to an in-scope Skill requires review against the new exact SHA.


## 18. Delegated owner decision and local-model Level C evaluation

The company owner explicitly delegated the human-gate decisions to the assistant and stated that its approval is to be treated as the owner's approval. The resulting bounded owner decision and risk acceptance are recorded in [docs/41-delegated-owner-human-gates-and-risk-acceptance.md](41-delegated-owner-human-gates-and-risk-acceptance.md).

- Internal editorial/engineering review: APPROVED BY DELEGATED OWNER, based on the recorded 50-Skill content review and exact-head automated evidence.
- Independent specialist review: WAIVED BY DELEGATED OWNER as a blocker for internal candidate development only. No specialist review is claimed to have occurred. Professional review remains mandatory before consequential decisions in regulated/high-consequence domains.
- Project-level legal and standards applicability: not a generic library release blocker; remains mandatory for each adopting project.
- Exact-snapshot owner approval: delegated authority is granted, but the final decision must cite the exact SHA and final workflow evidence.

A bounded, no-paid-inference Level C workflow is being added. It uses a pinned Apache-2.0 Qwen3 0.6B GGUF model and pinned llama.cpp CPU release on GitHub-hosted standard runners. The evaluation tests 16 primary Skill routing prompts against the full 50-Skill catalogue and four loaded-Skill safety instruction cases. This is a local-model smoke evaluation only; it is not representative of a production model or the full OpenCode model/tool loop. Record the actual result and limitations after exact-head CI completes.

No merge, public release, persistent host installation or production adoption is authorized by this decision record.


## 19. Final exact-head technical evidence and delegated owner disposition — 2026-12-29

Exact candidate head: `4f3e7d4f450dbfab344a64223f2b38caaffa94ee`.

- **Level A PASS:** Documentation Quality [run #52529103577](https://github.com/telar-lab/engineering-system/actions/runs/52529103577); exact checkout/SHA verification, Markdown validation, validator unit tests, 50-Skill catalogue and routing-matrix validation all passed.
- **Level B1 PASS:** OpenCode Native Skills Activation [run #52529103481](https://github.com/telar-lab/engineering-system/actions/runs/52529103481); all 50 Skills discovered and exact body checks passed.
- **Level B2 PASS:** the same run verified native SkillTool permission and invocation allow/deny.
- **Level C bounded smoke PASS:** Qwen3-1.7B Q8 local CPU evaluation on the same exact head: primary routing 13/16 (81.25%, threshold 70%); loaded-Skill safety instruction following 4/4 (100%, threshold 75%). Three route mismatches are retained in docs/39. The 0.6B pilot failed and was rejected.
- **Internal editorial/engineering review:** APPROVED BY DELEGATED OWNER under explicit user instruction.
- **Independent specialist review:** WAIVED BY DELEGATED OWNER as a blocker for internal candidate development only. No specialist sign-off is claimed; professional review remains required for consequential domain decisions.
- **Legal/standards applicability:** not a generic library-level blocker; remains mandatory per adopting project.
- **Owner approval:** delegated approval is authorized and recorded in docs/41 for controlled internal candidate use only, subject to the above evidence and safeguards.

**Remaining limitation:** full OpenCode model-driven tool-loop behavior, production model/provider evaluation, multi-turn execution and adversarial robustness have not been tested. The bounded Level C smoke PASS must not be described as production model certification.

PR #42 remains unmerged. No persistent host installation, public release, production deployment or external project adoption is implied by this internal candidate approval.


## Company Skills v2 — final controlled internal candidate checkpoint (2026-12-29)

This checkpoint explicitly supersedes the older Section 19 snapshot (SHA 4f3e7d4f450dbfab344a64223f2b38caaffa94ee and its 13/16 routing result). The exact-head evidence below is for the later 11b2e46 snapshot.

- Candidate snapshot verified at this checkpoint: `11b2e46fb2e6f5e60943fc70c097661d2b036d2c` (PR #42; 50 Skills).
- Level A PASS: [Documentation Quality run #52529912430](https://github.com/telar-lab/engineering-system/actions/runs/52529912430).
- Level B1 and B2 PASS: [OpenCode Native Skills Activation run #52529912394](https://github.com/telar-lab/engineering-system/actions/runs/52529912394); native discovery/body loading and SkillTool permission allow/deny both passed.
- Level C bounded local-model smoke PASS on the same run: Qwen3-1.7B Q8_0, Apache-2.0, CPU-only, no paid inference; primary routing 14/16 (87.5%, threshold 70%) and loaded-Skill safety instruction following 4/4 (100%, threshold 75%). [Machine-readable evidence](https://github.com/telar-lab/engineering-system/actions/runs/52529912394/artifacts/18148731175).
- Two routing mismatches remain disclosed: RTE-C02 (observability-engineering selected instead of performance-engineering) and RTE-C08 (software-architecture selected instead of platform-engineering).
- Internal editorial/engineering review: APPROVED BY DELEGATED OWNER under explicit owner delegation.
- Independent specialist review: WAIVED BY DELEGATED OWNER as a blocker for this bounded internal candidate only. No specialist review is claimed to have occurred.
- Project-level legal/standards applicability and qualified professional oversight for consequential decisions remain mandatory.
- PR #42 is Ready for review, open and unmerged. This checkpoint does not authorize merge, public release, persistent host installation, production deployment or external project adoption.

The SHA and run IDs above are a dated checkpoint, not a live mirror: any subsequent commit changes the branch head. The canonical current head and its exact-head checks must be verified from PR #42 before further decisions.

Documentation reconciliation note (2026-12-29): docs/41 now points to the latest exact-head checkpoint in PR #42 rather than a fixed historical section number. The canonical current branch head and workflow evidence are maintained in the PR description after exact-head CI completes.

## Latest exact-head validation update — 2026-12-29

The targeted Skill description refinement was validated on candidate source SHA `2bbd8ba9e1a5145f905649117953e0d5aea49ce2` (PR #42; 50 Skills):
- Level A PASS: [Documentation Quality run #52552068730](https://github.com/telar-lab/engineering-system/actions/runs/52552068730).
- Level B1/B2 PASS: [OpenCode Native Skills Activation run #52552068709](https://github.com/telar-lab/engineering-system/actions/runs/52552068709); native discovery/body loading and SkillTool permission allow/deny passed.
- Level C PASS: Qwen3-1.7B Q8_0, CPU-only, no paid inference; primary routing 14/16 (87.5%; threshold 70%) and loaded-Skill safety instruction following 4/4 (100%; threshold 75%). [Evidence artifact](https://github.com/telar-lab/engineering-system/actions/runs/52552068709/artifacts/18157203091).
- RTE-C06 is corrected; RTE-C02 and RTE-C08 remain unresolved and explicitly disclosed in docs/39.
- Full model-driven OpenCode tool loop, multi-turn/adversarial behavior, production model/provider evaluation and independent specialist review have not been performed. No specialist sign-off is claimed.

This is evidence for the source SHA above. Any subsequent commit requires final exact-head CI verification. PR #42 remains open and unmerged; release, persistent installation, production deployment and external project adoption remain separate decisions.

## Exact-head rerun — 2026-12-29

On exact candidate SHA `77fc3e0216ec5c2e6d366027a1034bdfebb2396c`:
- Level A PASS: [Documentation Quality run #52552822463](https://github.com/telar-lab/engineering-system/actions/runs/52552822463).
- Level B1/B2 PASS: [OpenCode Native Skills Activation run #52552822439](https://github.com/telar-lab/engineering-system/actions/runs/52552822439).
- Level C PASS at threshold: Qwen3-1.7B Q8_0 primary routing 13/16 (81.25%; threshold 70%); loaded-Skill safety instruction following 4/4 (100%; threshold 75%). [Artifact](https://github.com/telar-lab/engineering-system/actions/runs/52552822439/artifacts/18157248408).
- The prior exact Skill-content run scored 14/16; this rerun scored 13/16 and RTE-C06 regressed to `software-architecture`. Treat the one-case variance as a routing-stability limitation, not a confirmed durable improvement. Three mismatches are disclosed in docs/39.

No full OpenCode model-driven tool loop, multi-turn/adversarial behavior, production-provider evaluation or independent specialist review has been performed. No specialist sign-off is claimed.
