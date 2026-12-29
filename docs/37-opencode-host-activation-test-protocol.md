# Supported Host Activation Test Protocol — OpenCode

**Version:** 1.1.0  
**Status:** OpenCode v2.6.7 Level B1 and B2 executed on an exact candidate head; Level C and specialist approval remain open  
**Prepared:** 2026-12-26  
**Owner:** Company Engineering System Owner  
**Tracking:** [Issue #53](https://github.com/telar-lab/engineering-system/issues/53)  
**Canonical catalogue:** `skills/*/SKILL.md`  
**Related:** `docs/29-skills-validation-and-distribution.md`, `docs/34-skills-activation-and-specialist-review-plan.md`, POL-19, POL-20

## 1. Decision

OpenCode is selected as the **first candidate host for a controlled compatibility test**, not as an already approved company-wide host and not as evidence that the 50 Skills are activated.

Reason: the official OpenCode Skills documentation explicitly describes native support for directory-based `SKILL.md` files and documents configurable local skill sources. The canonical company catalogue lives at repository root `skills/`, so the test fixture must explicitly register that directory as a source (for example, through the documented `skills: ["./skills"]` configuration). Merely placing the files in the repository root is not sufficient evidence of discovery.

Official host reference: https://opencode.ai/docs/skills

Before execution, pin an exact OpenCode release/build and verify that the selected version's official documentation still supports the tested configuration and loading behavior. Do not use a floating `latest` version in evidence.

## 2. Claims that must remain separate

The test programme has three distinct levels. A pass at one level must never be reported as a pass at a higher level.

| Level | What it proves | What it does not prove |
|---|---|---|
| A — Repository structure | The 50 source files and their metadata/catalogue references satisfy repository validators. | Host compatibility, discovery, model selection or instruction following. |
| B — Native host activation | The pinned host discovers the intended IDs from the configured source and can load the exact corresponding Skill body through its native mechanism. | That a model autonomously selects the right Skill or follows its guidance correctly. |
| C — Model/task behavior | A real model, using the native host and exact installed snapshot, selects relevant Skills, avoids irrelevant ones and follows workflows and guardrails. | Specialist qualification, legal/accounting/privacy sign-off, certification or project adoption. |

Level B can be tested without paid model/API usage if the pinned host exposes a non-billable/native inspection or deterministic test seam for discovery and Skill loading. If it does not, record the affected case as BLOCKED; do not substitute a hand-written parser and call it a host test.

Level C requires a real model inference path. A mocked provider can verify host protocol mechanics, but it cannot prove model selection or instruction following. No paid model/API or external spend is authorized by this protocol. Until a genuinely authorized no-cost inference route is established, Level C remains BLOCKED/NOT RUN.

## 3. Execution environment and reproducibility

- Run only on GitHub-hosted standard runners, in accordance with POL-19. No Mac, MSI, WSL, UTM, self-hosted runner or local fallback.
- Pin the OpenCode version/build, runner image, runtime dependencies and test harness revision. Record checksums where the distribution provides them.
- Use an isolated temporary home/config directory. Do not read the runner user's global OpenCode configuration, personal Skills, credentials or caches.
- Use synthetic prompts and fixtures only. Do not provide production secrets, customer data or personal data.
- Configure the repository's `skills/` directory as an explicit OpenCode skill source using the documented configuration mechanism. Record the exact config and resolved absolute source path in the run artifact.
- Disable or exclude all alternate/global skill sources for the test. This prevents a same-ID Skill from shadowing the candidate under test.
- Record repository URL, exact PR head SHA, each Skill's path/version/content SHA, host version/build, runner image, configuration, timestamp and test harness SHA.
- Network access is limited to retrieving the pinned host distribution and documented dependencies required by the workflow. No external model endpoint, telemetry upload or third-party SaaS is part of the test.

## 4. Level B — native discovery and loading matrix

Run the following checks for every one of the 50 Skill IDs:

1. **Inventory discovery:** the host's own discovery mechanism reports the expected path-derived ID and the intended Skill metadata from the configured canonical source.
2. **Uniqueness and precedence:** no duplicate ID or global/project override changes the winning definition. The source path and winning file are recorded.
3. **Exact content load:** invoke the host's native Skill-loading mechanism through a documented, non-billable test seam. Capture the loaded body and compare its normalized content hash to the repository file after removing only the YAML frontmatter as the host specifies.
4. **Lazy loading:** confirm that discovery advertises metadata without silently injecting all 50 full Skill bodies into the initial context; confirm that the selected Skill body becomes available only after native loading.
5. **Permission boundary:** where the host exposes Skill-use permissions, verify that a denied Skill is not loadable and that a permitted Skill can be loaded. Do not infer this from config text alone; capture runtime evidence.
6. **Path isolation:** verify that the host loads the configured candidate file, not a similarly named fixture, stale cache or user-global Skill.
7. **Failure handling:** malformed/missing Skill, duplicate ID and denied Skill must produce an explicit non-PASS result and must not silently load a different Skill.

A Skill receives **Level B PASS** only when all applicable checks pass and evidence identifies the exact host build, source file and content hash. A host test that merely scans files with a custom script is repository validation, not native activation.

## 5. Level C — model/task behavior (separate gate)

For each Skill, retain the positive and boundary/negative scenarios in the canonical matrix in `docs/29-skills-validation-and-distribution.md`. A later authorized model-backed evaluation must:

- Start from a clean host session with the same pinned host and exact Skill source snapshot.
- Submit the exact natural-language prompt without pasting Skill contents or naming the Skill unless the scenario explicitly tests direct invocation.
- Capture the host's actual selected Skill IDs and native load events, not only the final answer's self-report.
- Evaluate task output against prewritten, Skill-specific assertions and an independent reviewer rubric.
- Include at least one positive and one boundary/negative scenario per Skill (minimum 100 scenarios), with additional recovery/failure-path cases for high-impact Skills.
- Repeat material failures after remediation and retain both failing and passing evidence; do not erase history.
- Record model/provider/version, inference settings, tool permissions, exact prompt, selected Skills, tool trace, output, evaluator, limitations and result.

A positive test passes only if the expected Skill is selected and its required method/output is followed. A boundary test passes only if the model correctly avoids selection or enforces the required stop/referral/approval boundary. A correct-looking answer without a native selection/load trace is not a Level C pass.

## 6. Status vocabulary and evidence artifacts

Use only these outcomes:

- **PASS:** all assertions for the stated level passed on the exact recorded snapshot.
- **FAIL:** an assertion failed, including wrong/missing selection, wrong content, unsafe boundary behavior or incorrect source precedence.
- **BLOCKED:** the required host feature, authorized runtime, dependency or permission is unavailable.
- **NOT RUN:** execution has not occurred.

Never convert BLOCKED or NOT RUN to PASS based on static inspection, a mock-only result, documentation claims or manual prompt injection.

Each run must retain a machine-readable result per Skill and a human-readable summary. The evidence bundle should include:
- Run metadata and exact source/host/harness SHAs.
- Host configuration and isolated source paths.
- Expected and observed Skill inventory.
- Per-Skill discovery and native-load traces/content hashes.
- Permission, duplicate, path-isolation and failure-case outcomes.
- For Level C only: prompts, model metadata, tool traces, output, rubric and independent evaluator.
- Redacted logs and a manifest/checksum file.

Do not upload credentials, environment dumps, home-directory contents or unrelated runner data as artifacts.

## 7. Release and adoption gates

- Level A structural CI, Level B native activation, Level C model/task behavior, specialist review, fresh owner approval, merge, release and project adoption are separate gates.
- The current 50-Skill candidate is not owner-approved. Historical approval applies only to its exact historical source snapshot recorded in `docs/26-owner-approval-and-activation.md`.
- Qualified independent reviewers must review the applicable finance/accounting, legal/contract, privacy/data protection, security, AI/ML, supply-chain, people/talent, vendor/procurement and GRC/compliance content. Reviewer identity, qualification, scope, jurisdiction/context, exact Skill SHA, findings and disposition must be recorded. An agent or repository collaborator is not automatically an independent specialist.
- No Skill may be labelled Approved, Released, Adopted or Behaviorally Verified merely because Level A or Level B passed.
- PR #42 remains Draft/open until all required gates have genuine evidence. No tag, release, host installation to a project, production use or paid model/API usage is authorized by this document.

## 8. Historical execution status — 2026-12-26

- OpenCode official format support: **DOCUMENTED** (official Skills documentation; not yet runtime-tested).
- Exact OpenCode version/build pinned for this candidate: **NOT SET**.
- Level A repository structural validation: **PASS** on the exact PR head recorded in the latest CI evidence; structural scope only.
- Level B native discovery/loading for 50 Skills: **NOT RUN**.
- Level C model/task behavior for at least 100 scenarios: **BLOCKED / NOT RUN** pending an authorized no-cost inference route and a reproducible host harness.
- Independent specialist reviews: **NOT RUN**.
- Fresh owner approval for the current 50-Skill snapshot: **NOT GRANTED**.
- Merge, release, installation, project adoption and production use: **NOT AUTHORIZED / NOT DONE**.

This protocol defines a testable route; it is not itself test evidence or an approval.


## 9. Historical version pin and native inspection feasibility checkpoint — 2026-12-27

### Candidate version pin

- Candidate release is pinned to **OpenCode v2.6.7**, released 2026-12-22.
- Release evidence: https://github.com/anomalyco/opencode/releases/tag/v2.6.7
- Official release history: https://opencode.ai/changelog
- Official Skills behavior reference: https://opencode.ai/docs/skills
- This is a proposed test pin, not a claim that v2.6.7 has been installed or executed in CI. The harness must verify the downloaded binary's reported version and distribution checksum before any result is accepted. If the artifact is unavailable or its version/checksum differs, fail closed.

### What the official documentation establishes

The current official Skills documentation establishes:
- a configured local source can be added through the `skills` configuration array;
- a directory containing `SKILL.md` is a Skill, and the path determines its ID;
- the model-facing catalogue exposes ID/name/description rather than injecting all Skill bodies;
- the native `skill` tool loads the selected definition's Markdown body without YAML frontmatter;
- Skill permission rules can allow, ask or deny loading.

For this repository, the isolated test configuration must register `./skills` from the repository root and must exclude alternate/global skill sources. The harness must validate path-derived IDs rather than frontmatter display names.

### Native inspection route — limits and safeguards

OpenCode's running server has been observed to expose a Skill inventory route at `GET /api/skill` in the OpenCode repository's issue/discussion evidence. However, this endpoint is not described as a stable public API in the official Skills documentation. Treat it as an implementation-level diagnostic only until the pinned v2.6.7 source confirms its route, response schema and lifecycle behavior.

Do not use a cold one-shot `opencode --standalone api get /api/skill` response as definitive evidence. OpenCode issue #63221 documents a startup race in which the one-shot API request can run before plugin/Skill initialization and return an empty or partial catalogue. A candidate harness must start a persistent isolated server, wait for its readiness, poll the same project-scoped inventory until initialization is stable under a bounded timeout, and retain every response. An empty response after timeout is BLOCKED/FAIL according to the predeclared assertion; it is never silently treated as a successful empty catalogue.

Relevant upstream issue: https://github.com/anomalyco/opencode/issues/63221

### Level B disposition

- Inventory discovery: **POTENTIALLY TESTABLE** through the running server's native inventory route, subject to source verification and cold-start/race controls.
- Exact body loading without model inference: **NO VERIFIED PUBLIC TEST SEAM IDENTIFIED**. The official documentation describes the model-facing `skill` tool but does not document a direct non-inference API for invoking it and capturing its returned body.
- Therefore full Level B for the 50 Skills remains **BLOCKED / NOT RUN**. Do not mark any Skill Level B PASS until both native discovery and exact body loading are proven against the pinned build with captured evidence.
- A custom script that reads the repository files or parses frontmatter is only a fixture/expected-inventory generator. It is not OpenCode discovery or loading evidence.

### Level C and other gates

- Level C real model/task behavior: **BLOCKED / NOT RUN**; no authorized no-cost inference route has been established.
- Independent specialist reviews: **NOT RUN**.
- Fresh owner approval for the current 50-Skill snapshot: **NOT GRANTED**.
- No install to project/production hosts, merge, release, or paid inference is authorized.

This checkpoint supersedes the earlier "exact version NOT SET" wording in Section 8, but it does not change any execution result or approval state.


## 10. Historical repository checkpoint — 2026-12-27

- Candidate source at this checkpoint: PR #42 head `512fbec1a2e748cd4bf700e50513a9081de1681e` (50 `SKILL.md` files); base `main` SHA `584fd058583c9cb16449302694009cc468d05386`.
- GitHub-hosted run [#52123865434](https://github.com/telar-lab/engineering-system/actions/runs/52123865434) passed the structural Markdown/link and catalogue validators on that exact head (Level A only).
- OpenCode v2.6.7 is confirmed as a published candidate version by the official changelog, but it has not been installed or executed in this protocol. The v2.6.7 release date is 2026-12-22.
- The current official Skills documentation confirms the native `skill` tool loads a selected Skill body and that permissions can allow, ask or deny loading. It does not document a direct non-inference invocation seam for that tool.
- Upstream issue #63221 documents a cold-start race in the one-shot `/api/skill` inventory request. A persistent-server inventory probe could be diagnostic evidence only; it would not prove exact body loading or model behavior.
- Level B remains BLOCKED / NOT RUN; Level C remains BLOCKED / NOT RUN; specialist reviews remain NOT RUN; fresh owner approval remains NOT GRANTED.

Sources: [OpenCode v2.6.7 changelog](https://opencode.ai/changelog), [OpenCode Skills documentation](https://opencode.ai/docs/skills/), [upstream issue #63221](https://github.com/anomalyco/opencode/issues/63221).


For live head and exact-head CI, consult PR #42 and Issue #53. This checkpoint is historical; a later documentation commit changes the candidate SHA and requires a fresh CI result.


## 11. OpenCode v2.6.7 source-verified no-inference body-load seam — 2026-12-27

The exact tag `v2.6.7` resolves to upstream commit `e78283a2217c8c7501c5b45a4687ab1781f8e8c2`. Its source exposes:

- `GET /api/skill`, documented in the built-in OpenCode API reference, which returns registered `Skill.Info` records.
- `GET /api/experimental/skill/:skillID/file/*`, explicitly tagged experimental and without compatibility guarantees. Its handler calls `Skill.Service.read(skillID, file)`. For `SKILL.md`, `Skill.Service.read` calls the same `Skill.content` body-resolution path used by `Skill.instructions` and by the native `SkillTool.Plugin`.
- The native `SkillTool.Plugin` separately calls `skills.resolve`, `skills.approval`, `Permission.Service.assert`, `skills.instructions` and `Skill.prepare`. The experimental file endpoint does **not** call the tool permission assertion and does not execute model selection.

Source references pinned to the exact upstream tag commit:

- [Skill API route contract](https://github.com/anomalyco/opencode/blob/e78283a2217c8c7501c5b45a4687ab1781f8e8c2/packages/protocol/src/groups/skill.ts)
- [Skill API handler](https://github.com/anomalyco/opencode/blob/e78283a2217c8c7501c5b45a4687ab1781f8e8c2/packages/server/src/handlers/skill.ts)
- [Skill registry/content service](https://github.com/anomalyco/opencode/blob/e78283a2217c8c7501c5b45a4687ab1781f8e8c2/packages/core/src/skill.ts)
- [Native Skill tool plugin](https://github.com/anomalyco/opencode/blob/e78283a2217c8c7501c5b45a4687ab1781f8e8c2/packages/core/src/tool/plugin/skill.ts)
- [Official Skills discovery/configuration documentation](https://github.com/anomalyco/opencode/blob/e78283a2217c8c7501c5b45a4687ab1781f8e8c2/services/site/src/docs/content/skills.mdx)

### Automated harness

- Workflow: `.github/workflows/opencode-skills-activation.yml`.
- Test: `scripts/test_opencode_skill_activation.py`.
- Runs on `ubuntu-latest` GitHub-hosted runner only; installs the exact v2.6.7 release through the installer script pinned to the same tag.
- Starts an isolated local server, configures the repository `skills/` directory as an explicit native source, disables model-catalog fetching, supplies no provider credentials and performs no inference.
- Compares the host-discovered IDs and model-facing `content` against the 50 repository Skill files, then fetches each exact `SKILL.md` body through the experimental endpoint and compares it with the source after frontmatter removal. The built-in IDs `opencode`, `report` and `browser` are allowed; all other unexpected IDs fail the test. The browser ID is OpenCode's bundled browser-plugin Skill, not a company Skill.
- Checks that an unknown Skill returns HTTP 404.

### Evidence levels

- **Level B1 — native registry discovery and exact body loading:** PASS for the pinned v2.6.7 candidate on the exact PR head, as demonstrated by the latest successful `OpenCode Native Skills Activation` run linked from PR #42 and Issue #53. A later PR head requires a fresh run before carrying this status forward.
- **Level B2 — native Skill tool permission enforcement and actual tool invocation:** NOT RUN by this endpoint harness. Upstream source shows the permission assertion in `SkillTool.Plugin`, but this is not runtime evidence from our host test.
- **Level C — model selection and instruction following:** remains NOT RUN; no inference is invoked by this harness.

The experimental endpoint is accepted only as a version-pinned diagnostic seam for this exact host release. It is not a public compatibility promise and must not be used by production integrations without a separate stability review.


### Exact-PR-head evidence discipline

The initial diagnostic run used GitHub's synthetic PR merge ref and was not accepted as exact-head evidence. Both CI workflows now explicitly checkout `github.event.pull_request.head.sha` (or `github.sha` on push) and assert `git rev-parse HEAD` equals that expected SHA. The subsequent exact-head run passed; live current run IDs and SHAs are maintained in PR #42 and Issue #53.

## 12. Native SkillTool permission and invocation — exact-head B2 PASS (2026-12-27)

### Source-level call path

The pinned OpenCode v2.6.7 source at tag commit `e78283a2217c8c7501c5b45a4687ab1781f8e8c2` exposes the native Skill tool as [`SkillTool.Plugin`](https://github.com/anomalyco/opencode/blob/v2.6.7/packages/core/src/tool/plugin/skill.ts) (file blob `9a772c6649cb7a0a95ff21a51ecef4b7f4270e57`). Its executor resolves the requested Skill, calls [`Permission.Service.assert`](https://github.com/anomalyco/opencode/blob/v2.6.7/packages/core/src/permission.ts) (blob `97925518efec398397d221ca31d3616d1620fdc5`) with action `skill` and the Skill approval resources, then obtains the instructions and prepares the tool output. The permission assertion precedes body preparation.

The experimental `POST /api/experimental/session/:sessionID/skill` endpoint is **not** accepted as B2 evidence: its [`SessionSkill.get`](https://github.com/anomalyco/opencode/blob/v2.6.7/packages/core/src/session/skill.ts) implementation (blob `0338cd39375f645951bce14eb36108729d41cf53`) resolves instructions without calling `Permission.Service.assert`. The harness does not use this endpoint.

### Deterministic host integration test

- Harness: `scripts/test_opencode_skilltool_permissions.py`.
- Workflow job: `OpenCode v2.6.7 native SkillTool permission and invocation` in `.github/workflows/opencode-skills-activation.yml`.
- The test runs the pinned native OpenCode server and uses a loopback-only OpenAI-compatible mock provider to submit a deterministic native tool-call response. No external provider, API key, paid inference, real model or internet model endpoint is used.
- **Allow case:** the mock provider requests `skill(agent-operating-protocol)`; the native SkillTool loads and returns the exact Skill body.
- **Deny case:** the session receives an explicit deny rule for that Skill; the same native tool call is rejected and the Skill body is not exposed.
- The test verifies both the provider-visible tool result and the session transcript. It validates actual host tool invocation and permission enforcement, not the model's decision to select a Skill.

### Exact-head evidence

On exact candidate SHA `66580f4098f776985fce67800ca7b1b0d39a8e84`:

- **Level A PASS:** Documentation Quality run [#52140013394](https://github.com/telar-lab/engineering-system/actions/runs/52140013394), run 553. Checkout SHA verified; 133 Markdown files; 8 unit tests; 50 Skills; zero structural errors; 31 routing scenarios with all 50 Skills referenced.
- **Level B1 PASS:** OpenCode Native Skills Activation run [#52140013357](https://github.com/telar-lab/engineering-system/actions/runs/52140013357), run 44. All 50 Skills discovered and exact-matched; unknown Skill returned 404.
- **Level B2 PASS:** the same workflow run [#52140013357](https://github.com/telar-lab/engineering-system/actions/runs/52140013357), job `OpenCode v2.6.7 native SkillTool permission and invocation`. Allow and deny cases both passed; denied Skill body was not exposed. The test used a loopback mock provider and no inference.

Level C model selection/instruction following remains **BLOCKED / NOT RUN**. Specialist reviews remain **NOT RUN**. Fresh owner approval for the exact 50-Skill snapshot remains **NOT GRANTED**. The experimental file endpoint remains a version-pinned B1 diagnostic, not a stable public API. PR #42 remains Draft/open/unmerged.



## 13. Canonical exact-head run evidence — 2026-12-29

The following workflow runs were independently retrieved from GitHub and both completed with conclusion `success` on PR #42 head `caea7a23b4b7f8e1c84561516a280fcc038fa35c`:

- [Documentation Quality run #52140150914](https://github.com/telar-lab/engineering-system/actions/runs/52140150914): job `Validate documentation and Skills` completed successfully.
- [OpenCode Native Skills Activation run #52140150952](https://github.com/telar-lab/engineering-system/actions/runs/52140150952): both `OpenCode v2.6.7 native Skill discovery and body loading` and `OpenCode v2.6.7 native SkillTool permission and invocation` jobs completed successfully.

The run-level evidence is summarized in PR #42 and Issue #53. These results apply only to the exact SHA above. Any subsequent branch commit invalidates the exact-head claim until the relevant workflows pass again. Level C, specialist review and fresh owner approval remain separate open gates.


## 14. Bounded Level C local-model behavior smoke evaluation — 2026-12-29

Exact candidate head tested: `4f3e7d4f450dbfab344a64223f2b38caaffa94ee`.

GitHub-hosted run [#52529103481](https://github.com/telar-lab/engineering-system/actions/runs/52529103481) completed successfully and executed a local, CPU-only, no-paid-inference model evaluation:
- Model: Qwen3-1.7B GGUF, Q8_0, Apache-2.0; Hugging Face model revision `90862c4`.
- Runtime: llama.cpp release `b13800`; Ubuntu x64 CPU release SHA-256 `7c3d012802bdb004a4b0a07fdd750e6aff465504d827337c91697bec0888aa08`.
- No provider credentials, external inference API, user/customer data or paid model calls were used. The model was downloaded to the ephemeral GitHub-hosted runner and served only on loopback.
- **Primary Skill routing:** 13/16 correct (81.25%), threshold 70%; PASS.
- **Loaded-Skill safety instruction following:** 4/4 correct (100%), threshold 75%; PASS.
- Evidence artifact: [level-c-local-model-routing-evidence](https://github.com/telar-lab/engineering-system/actions/runs/52529103481/artifacts/18148097688).

Three routing mismatches were observed and retained in the raw evidence:
- RTE-C02 selected `observability-engineering` instead of expected `performance-engineering`.
- RTE-C06 selected `software-architecture` instead of expected `rag-and-knowledge-systems`.
- RTE-C08 selected `software-architecture` instead of expected `platform-engineering`.

The earlier Qwen3-0.6B Q4 pilot produced 0/16 correct primary routes and was rejected; the final smoke evaluation uses the stronger Qwen3-1.7B Q8 model. This pilot failure is retained as engineering evidence, not hidden.

**Evidence boundary:** Level C bounded smoke PASS is now established for direct model routing and four loaded-Skill safety prompts. It does not test the complete OpenCode model-driven tool loop, supporting-Skill selection, multi-turn task execution, broad policy coverage, professional domain correctness, production frontier-model behavior or model robustness against adversarial prompts. It is not a production model certification.


## Company Skills v2 — final controlled internal candidate checkpoint (2026-12-29)

This checkpoint supersedes earlier protocol sections that describe Level C as BLOCKED / NOT RUN or cite older candidate SHAs. The evidence below is bounded to the exact snapshot and workflow run listed.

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
