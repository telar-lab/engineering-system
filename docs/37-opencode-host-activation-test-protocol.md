# Supported Host Activation Test Protocol — OpenCode

**Version:** 1.0.0  
**Status:** Proposed test design; not executed; no host activation or behavioral verification claimed  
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

## 8. Current execution status — 2026-12-26

- OpenCode official format support: **DOCUMENTED** (official Skills documentation; not yet runtime-tested).
- Exact OpenCode version/build pinned for this candidate: **NOT SET**.
- Level A repository structural validation: **PASS** on the exact PR head recorded in the latest CI evidence; structural scope only.
- Level B native discovery/loading for 50 Skills: **NOT RUN**.
- Level C model/task behavior for at least 100 scenarios: **BLOCKED / NOT RUN** pending an authorized no-cost inference route and a reproducible host harness.
- Independent specialist reviews: **NOT RUN**.
- Fresh owner approval for the current 50-Skill snapshot: **NOT GRANTED**.
- Merge, release, installation, project adoption and production use: **NOT AUTHORIZED / NOT DONE**.

This protocol defines a testable route; it is not itself test evidence or an approval.
