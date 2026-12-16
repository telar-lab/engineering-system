# Company CI Platform and Secure Runner Architecture

- **Document ID:** CI-PLATFORM-ARCH-001
- **Version:** 0.1.0
- **Status:** Draft — design proposal; not an authorization to provision infrastructure
- **Prepared:** 2026-12-16
- **Owner:** Company Engineering System Owner
- **Technical authority:** Technical Authority / DevOps-SRE
- **Related Issue:** [#33 — Design the private company CI platform and secure runner architecture](https://github.com/telar-lab/engineering-system/issues/33)
- **Central baseline:** Telar Otragh Lab Shared Engineering System v1.0.0, immutable approved baseline `66d6cc02784a8145c165dcae26908dd74da2dedc`
- **Applicable policies:** POL-05 Quality Engineering; POL-06 Release & Operations; POL-07 Security & Privacy; POL-16 Risk Classification; POL-19 GitHub Usage and CI Budget Control.

> This document is a design proposal. It does not install software, change host security, create a VM, register a runner, change project workflows, authorize spending, expose secrets or authorize a deployment.

## 1. Executive decision

Adopt a three-plane CI model:

1. **Local CI Engine** — a portable, developer-invoked orchestrator for fast checks on a trusted local working copy. It reports local evidence and never claims to replace authoritative CI.
2. **Authoritative Linux CI** — GitHub Actions on GitHub-hosted Linux when the account allowance is available, or another explicitly approved Linux execution environment. Linux is the reference platform for Docker service containers, MySQL-backed integration, PHP/Composer and browser automation.
3. **Private Linux self-hosted runner — required target capability.** The company will establish a zero-purchase, self-hosted Linux runner for trusted CI workloads. The existing Intel Mac is the first VM-host candidate; it must not run a generic macOS self-hosted runner for company workflows. Runner activation remains gated by host-security, isolation and pilot evidence.

The current Mac is suitable for local Node/documentation-oriented work after each tool's compatibility is verified. It is not currently a safe general-purpose runner host; it may host an isolated Linux runner VM only after the security and feasibility gates pass.

### 1.1 Why this model

- Projects use different stacks and deployment topologies; the company standard must define common evidence and controls, not force a common runtime.
- macOS Big Sur 11.7.11 is too old for Node 24-based JavaScript Actions that require newer macOS. A runner service starting successfully would not prove that current Actions can execute.
- Docker container actions and service containers require a Linux runner with Docker.
- The GitHub Actions account usage limit has previously blocked runs before runner allocation. Such a run is not a test result. Current quota/reset status must be rechecked in GitHub Billing before assuming hosted CI is available.
- The existing Mac is an interactive workstation with FileVault Off. It must not be trusted with runner credentials or confidential artifacts until host security and isolation are addressed.

## 2. Current host inventory and disposition

| Item | Verified state | Design consequence |
|---|---|---|
| Hardware | MacBookPro11,2; Intel Core i7, 4 cores; 16 GB RAM | A single light Linux VM may be feasible; sustained parallel CI is not assumed. |
| OS | macOS 11.7.11 Big Sur, x86_64 | Do not assume compatibility with current macOS JavaScript Actions or modern virtualization packages. |
| Virtualization | `kern.hv_support=1`; no VM tool installed | Hardware support exists; VM software and guest feasibility remain unverified. |
| Disk | 98 GiB free of 234 GiB | Enough for a bounded VM proof of concept, not evidence of sustainable capacity. |
| Node | Node 22.23.3, npm 10.9.9 | Candidate local runtime for Node 22 projects; preserve existing version until project compatibility is confirmed. |
| Python | Python 3.8.9, pip 20.2.3 | Legacy runtime; validate scripts and tool requirements before relying on it. |
| PHP | macOS system PHP 7.3.29 | Not suitable for current Laravel project requirements; do not use as project runtime. |
| Composer / MySQL / Docker | Not installed | PHP/MySQL/Docker integration cannot currently run natively on the host. |
| Homebrew | 3.2.15, core tap last updated 2021 | Do not perform bulk upgrades or installs through this stale package manager without a compatibility plan. |
| FileVault | Off | Host data-at-rest protection is an unresolved security prerequisite. |
| Xcode CLT | 13.2 | Existing developer tools are old; do not infer support for current native build toolchains. |

### 2.1 Host disposition

- **Allowed now:** read-only inventory; manually invoked, non-secret local checks after compatibility confirmation; documentation and design work.
- **Not allowed yet:** runner registration, persistent CI credentials, VM provisioning, automated background execution, untrusted PR execution, production access, secret-bearing workflows or build artifact retention on this host.
- **Security prerequisite:** evaluate a verified backup and FileVault enablement/recovery procedure before using the Mac as a persistent confidential CI host. The recovery key must remain outside source control, Notion and chat.
- **Workstation boundary:** do not run a self-hosted runner as the everyday interactive macOS user.

## 3. CI execution planes

### 3.1 Plane A — Local CI Engine

The Local CI Engine is a portable command-line orchestrator maintained as shared company tooling. It should use the existing Node.js runtime only where compatible, avoid a large dependency tree, and provide explicit project adapters rather than guessing commands from repository contents.

**Proposed interface (not implemented):**

```text
ci doctor --repo <path>
ci plan  --repo <path> --profile <profile>
ci run   --repo <path> --profile <profile> [--task <task>]
ci report --run <run-id>
```

- `doctor` reports host and project prerequisites; it does not install or upgrade tools.
- `plan` prints the exact task graph and commands without executing them.
- `run` executes only tasks declared in the reviewed project profile.
- `report` renders the evidence for one local run.
- No command may deploy, publish, merge, push, dispatch a GitHub workflow, alter a branch, or access Production.

**Project profile contract (proposed):**

Each adopting repository supplies a versioned profile containing:
- Project ID and repository identity.
- Profile schema version and pinned central Engineering System baseline SHA.
- Supported operating systems and architectures.
- Required runtime/tool versions and package-manager/lockfile identity.
- Explicit named tasks (for example docs, lint, typecheck, unit, integration, build, security, browser).
- Per-task command arguments, working directory, timeout, prerequisites, network requirement and supported platform.
- Environment/service dependencies and synthetic test-data rules.
- Evidence classification and known limitations.

The engine must not infer that a missing script means a passing task. A task not supported on the host is **BLOCKED** or **NOT APPLICABLE** with a reason, never silently skipped as PASS.

**Execution safety:**
- No automatic dependency installation or network access by default.
- No automatic reading, copying or printing of `.env` files or environment-variable values.
- No full environment dump. Logs must not include secrets; output capture is opt-in and redacted.
- Execute declared commands with argument arrays (no shell interpolation by default); validate working directories remain inside the repository.
- Treat repository scripts and dependency lifecycle hooks as executable code. Run only trusted, reviewed working copies; do not automatically execute fork or untrusted PR content.
- Record dirty/clean working-tree state. A dirty local run must not be represented as exact-commit validation.
- Never upload local logs/artifacts automatically.
- Store evidence outside the repository by default with user-only permissions; provide an explicit export operation for a sanitized report.

**Local evidence schema (minimum):**
- Run ID, UTC timestamp and local timezone.
- Repository URL/identity, project ID, branch, full HEAD SHA.
- Working-tree clean/dirty state and whether uncommitted changes were included.
- Host OS/version/architecture and relevant tool versions.
- Profile version and central baseline SHA.
- Task IDs, exact commands (without secret values), start/end time, exit code and status.
- Skipped/blocked/not-applicable reasons.
- Artifact paths and cryptographic hashes where artifacts are produced.
- Engine version, warnings, known limitations and reviewer/operator identity where available.

**Status vocabulary:** PASS, FAIL, BLOCKED, NOT RUN, NOT APPLICABLE. Local PASS is explicitly **Local PASS**, not GitHub CI PASS, Release PASS or Production verification.

### 3.2 Plane B — Authoritative Linux CI

Linux is the reference execution environment for tasks requiring:
- Docker container actions or service containers.
- MySQL 8.4 / InnoDB integration.
- PHP 8.3+ / Composer and Laravel test suites.
- Linux build parity and Playwright browser dependencies.
- Multi-service integration and reproducible release packaging.

When GitHub-hosted Linux is available, retain the existing repository workflows as the source of authoritative CI evidence. If the account allowance is exhausted, record the run as BLOCKED before runner allocation; local checks may provide diagnostic evidence but do not replace the missing CI gate.

Do not buy a plan, paid runner or external service under this design. Any future paid option requires a separate business decision.

### 3.3 Plane C — Private Linux self-hosted runner (required target)

A private Linux self-hosted runner is a required company capability because GitHub-hosted Actions may be unavailable under the strict zero-purchase constraint. The first implementation candidate is a Linux VM hosted on the existing Intel Mac, not a macOS runner. UTM is a verified free/open-source VM candidate: its official macOS installation documentation identifies v4.7.5 as the last version supporting macOS 11; obtain the release from the official GitHub releases page, not a paid store. This establishes a compatible candidate, not proof that the VM will perform adequately. [UTM macOS installation](https://docs.getutm.app/installation/macos/)

No paid plan, paid runner, paid VM product, external compute service or account spending-limit increase is permitted. The runner must use the existing hardware and free/open-source software. Ordinary existing internet connectivity is assumed; any new recurring cost is out of scope.

**Indicative proof-of-concept ceiling:**
- One VM, x86_64 Linux.
- 2 virtual CPUs.
- 4–6 GB RAM.
- 40–50 GB virtual disk.
- One job at a time; no parallel runner capacity assumed.
- No Production secrets, no production deployment labels and no customer data.
- No use of cPanel/shared hosting as a runner host.

These are initial test limits, not a validated performance recommendation. Benchmark CPU pressure, memory pressure, disk growth, browser runtime, Docker overhead, thermal behavior and host responsiveness before any persistent use.

**Runner eligibility:**
- Repository-level or otherwise narrowly scoped registration; never expose a company runner to arbitrary public repositories.
- No `pull_request` or `pull_request_target` execution of untrusted fork/user code.
- Prefer manually dispatched workflows from a reviewed canonical branch, with a restricted repository/workflow allowlist and explicit human operator.
- Do not rely solely on an `if:` expression in a PR-editable workflow as a security boundary.
- No Production, staging publisher, secret rotation, migration, payment, SMS/email or deployment credentials.
- `GITHUB_TOKEN` permissions read-only unless a separately reviewed task requires more.
- Pin Actions to immutable commit SHAs; use `persist-credentials: false` where checkout credentials are not required.
- Set job timeouts and concurrency; avoid concurrent jobs on this host.
- Runner user must be dedicated, non-interactive and least-privileged. Do not run as the daily macOS user or as root.
- A Docker-capable runner grants powerful access to the guest. Keep Docker and the runner inside the VM trust boundary; do not mount the Mac home directory, SSH agent, keychain, personal folders or host Docker socket into the guest.
- Rebuild/restore a clean guest state after each job or use an ephemeral runner lifecycle. If clean reset cannot be demonstrated, do not use the VM for code from less-trusted contributors.
- Monitor runner version, OS security updates, disk use, job logs and registration lifecycle. Remove stale runner registrations and credentials on retirement.

A persistent runner is not inherently isolated merely because it runs in a VM. VM compromise, shared folders, host integration, Docker privileges, network access and stale workspaces must be considered.

## 4. Project CI responsibility matrix

This is a capability allocation, not a claim that current project workflows are all green or that every project has adopted the Local CI Engine.

| Repository | Verified project characteristics | Local CI role | Authoritative CI role |
|---|---|---|---|
| `engineering-system` | Markdown standards, Python documentation validator, small central workflow | Documentation validator and link/format checks after Python compatibility verification | Documentation Quality on Linux; exact-SHA evidence when Actions quota permits |
| `otragh` | Laravel backend under `backend/`, React/Vite frontend, PHP 8.4.1 Composer platform configuration, Node 22, MySQL 8.4/InnoDB integration; multiple distinct release branches | Fast frontend/unit/static checks where installed dependencies and host compatibility are verified; no Production operations | Linux CI for PHP/Composer, MySQL/InnoDB, Docker, security audits and complete build/test gates |
| `hossein-mahdavi-services` (Dama Gostar) | Next.js 16 / React 19, Node 22 workflow, Playwright Chromium/Firefox/WebKit and accessibility/browser suite | Narrow Node checks where exact Node/package/browser compatibility is confirmed; no claim that macOS browser coverage equals Linux E2E | Linux CI for canonical Web Quality and Browser Quality workflows; exact-head evidence |
| `sania-elevator-platform` | Discovery/governance stage; no approved application stack or implementation | Documentation/governance validation only | No application CI profile until architecture, MVP and stack are approved |

### 4.1 Otragh branch and release topology — preserve exactly

Otragh's project-specific flow is not a company-wide default:

1. Issue-scoped feature/fix branch.
2. PR to the intended integration target; complete review, tests and exact-head evidence.
3. Merge completed work into **`develop`**, the integration/development branch.
4. After the integration gate, manually run the approved staging publisher from `develop`; it creates/updates the staging release artifact on **`deploy/staging`**.
5. Staging verification is separate from code merge.
6. Production promotion uses the exact already-staged commit and requires the separate R3 human approval.
7. **`main`** remains a distinct canonical branch. **`deploy/frontend`** remains a distinct historical/artifact branch and is not the active standalone publisher for the current cPanel topology. **`deploy/production`** remains separately gated/frozen except for an explicitly authorized release operation.

The Local CI Engine must never reinterpret `main` as `develop`, dispatch staging automatically, or push to deployment branches.

### 4.2 Project adoption rule

Each project must adopt the company profile schema through its own Issue/PR and record:
- exact project repository and canonical branch map;
- supported tasks and platform matrix;
- workflows, triggers, path filters, concurrency, timeout and permissions;
- exact required gates and any approved exception;
- runner assignment and trust classification;
- evidence location and handoff format.

Do not copy one project's workflow or deployment model into another project without a project-specific design review.

## 5. GitHub Actions budget controls — POL-19

All implementation must comply with [POL-19](30-github-usage-and-ci-cost-control.md):

- Keep explicit, narrow triggers and avoid duplicate validation runs.
- Documentation-only changes must not start application, browser, database, packaging or deployment workflows.
- Heavy integration, browser E2E, staging smoke, migration, publish and deployment workflows remain manual or narrowly gated as approved.
- Keep the existing tests, audits, scans and quality gates intact. Reduce unnecessary triggers, not the validation itself.
- Use concurrency cancellation and explicit job timeouts.
- Set minimal workflow permissions and pin third-party Actions by full commit SHA.
- Do not add a schedule or workflow file without owner approval recorded in an Issue/PR.
- Recheck account usage/reset status before dispatch. Failed-before-allocation runs are BLOCKED, not PASS or FAIL test results.
- Record usage, run count, cancelled/retried runs, storage and pre-allocation failures in the project usage record.

## 6. Security model and threat boundaries

### Assets
Private source code, CI tokens, dependency credentials, build artifacts, logs, signing material, test data, runner registration tokens and the host's personal/company files.

### Trust boundaries
- Developer workstation vs project working copy.
- GitHub control plane vs execution runner.
- Trusted canonical branch vs untrusted PR/fork code.
- Runner guest vs macOS host.
- Synthetic test data vs customer/Production data.
- Local evidence vs authoritative CI and release evidence.

### Mandatory controls
- Least privilege and MFA on the GitHub account.
- No secret values in Git, Issue, PR, Notion, logs, terminal transcripts or local evidence.
- No Production secrets on local or self-hosted runners.
- No personal SSH keys, keychain, home directory or browser session mounted into a runner VM.
- Separate runner identity and credentials; revoke registration and credentials on compromise or retirement.
- Keep runner network access minimal; do not expose inbound services to the public internet.
- Keep build/test data synthetic and disposable.
- Treat Actions, package lifecycle scripts and repository workflows as executable code.
- Preserve audit logs and record the exact workflow, SHA, runner, actor and environment.
- Define a containment procedure: disable runner, revoke registration, isolate VM, preserve relevant logs, rotate affected credentials through the approved owner process, rebuild from a trusted image and document the incident.

## 7. Decision gates before implementation

| Gate | Required evidence | Current status |
|---|---|---|
| G0 — Host inventory | macOS, CPU, RAM, disk, tools, FileVault | <span>Completed — 2026-12-16 inventory</span> |
| G1 — Architecture | This document reviewed; project responsibilities and trust boundaries reconciled | Draft in progress |
| G2 — Host security | Verified backup; approved FileVault/recovery process; dedicated host account; patching plan | BLOCKED — FileVault Off |
| G3 — VM feasibility | VM software supported on Big Sur; guest boots; resource/thermal/network benchmark; encrypted guest storage | NOT RUN |
| G4 — Runner security | Dedicated identity, scoped repository/workflow access, no secrets, reset/cleanup demonstrated, incident/retirement plan | NOT RUN |
| G5 — Controlled pilot | One non-production, trusted, low-risk task; exact SHA evidence; manual operator; independent review | NOT RUN |
| G6 — Project adoption | Per-repository profile, approved Issue/PR, exact-head validation and handoff | NOT RUN |

No gate is considered passed based on a plan or successful VM boot alone.

## 8. Phased implementation plan

### Phase 0 — Discovery and architecture
- Record host inventory and current constraints.
- Refresh repository, branch, workflow and billing facts.
- Approve the architecture and document project adapters.
- **Status:** inventory completed; architecture draft in progress. Zero-cost Linux runner is a required outcome.

### Phase 1 — Local CI Engine specification and MVP
- Define a versioned project profile schema.
- Implement `doctor`, `plan`, `run` and `report` with no third-party dependencies where feasible.
- Add a central documentation-only adapter first.
- Add strict status semantics, safe logging, exact SHA/dirty-tree metadata and evidence export.
- Validate on macOS Big Sur with the existing Node 22 runtime; do not upgrade the host toolchain as a side effect.
- **Status:** not started.

### Phase 2 — Linux reference execution
- Reconfirm GitHub Actions quota and reset.
- Preserve the existing Linux workflows and all tests.
- Resume exact-SHA authoritative validation only when the account can allocate runners.
- **Status:** GitHub-hosted allowance is blocked/unavailable; no purchase or limit increase. The private self-hosted Linux runner is the zero-cost execution path being established.

### Phase 3 — Host security readiness
- Verify a current backup and recovery path.
- Review FileVault enablement and recovery-key custody.
- Create a dedicated host account and define host update/maintenance responsibilities.
- **Status:** BLOCKED pending verified backup and FileVault/recovery readiness; no runner credentials or VM provisioning before this gate.

### Phase 4 — Free Linux VM proof of concept
- Use UTM v4.7.5 as the first free candidate for macOS 11 Big Sur; confirm the downloaded release signature/checksum and Intel x64 compatibility before installation.
- Complete the host-security gate first: verified backup, FileVault/recovery-key procedure and dedicated host account.
- Provision one Ubuntu LTS x86_64 guest with encrypted guest storage, no shared folders, no personal-data mounts and no host credential forwarding.
- Start with a bounded 2-vCPU / 4–6-GB RAM / 40–50-GB disk allocation and one job at a time.
- Benchmark CPU, memory, disk, thermals, network and host responsiveness with a disposable non-production workload.
- Verify snapshot/rebuild cleanup and guest isolation before installing runner credentials.
- **Status:** UTM candidate identified; host-security gate BLOCKED; VM not installed.

### Phase 5 — Self-hosted runner setup and pilot
- Create a dedicated non-root Linux account inside the VM; install the official GitHub Actions runner from GitHub's runner release and verify its checksum.
- Register at repository scope first, beginning with `engineering-system`; do not create an organization-wide runner until the pilot passes.
- Restrict labels, repositories and workflow dispatch to reviewed trusted branches; never execute fork/untrusted PR code.
- Grant read-only `GITHUB_TOKEN` permissions; add no secrets, deployment credentials, staging publisher credentials or Production access.
- Run one manual, non-production documentation-validation job against a reviewed exact SHA.
- Verify job evidence, VM reset/cleanup, runner removal and registration-token revocation before widening scope.
- Only after a successful pilot, onboard Otragh, Dama Gostar and Sania through separate project Issues/PRs and explicit workflow changes.
- **Status:** required; not installed or registered. Blocked by G2 host security and G3 VM proof.

### Phase 6 — Project adoption and operations
- Adopt profiles one repository at a time.
- Keep project-specific Issues/PRs and deployment approvals.
- Review budget, runner patching, access, evidence retention, incidents and capacity monthly.
- **Status:** not started; this phase follows the runner pilot.

## 9. Open risks and decisions

| ID | Risk / unknown | Mitigation or unblock condition | Status |
|---|---|---|---|
| CI-R01 | FileVault is Off on the Mac host | Verified backup and owner-approved encryption/recovery procedure | OPEN |
| CI-R02 | Big Sur cannot be assumed to run current Node 24 JavaScript Actions | Use Linux guest/hosted runner for current Actions; no generic macOS runner | ACCEPTED DESIGN CONSTRAINT |
| CI-R03 | Homebrew is five years out of date | Do not bulk-upgrade; choose individually verified installation paths only after approval | OPEN |
| CI-R04 | VM capacity is unproven | One-job benchmark, monitor host pressure and thermal behavior | OPEN |
| CI-R05 | Persistent self-hosted runners can retain malicious workspace state | Ephemeral job lifecycle or demonstrated clean snapshot reset | OPEN |
| CI-R06 | Docker access in a runner is highly privileged | Keep Docker inside isolated guest; no host mounts/socket; no secrets | OPEN |
| CI-R07 | GitHub Actions quota may block hosted validation | Recheck billing/reset; local evidence remains explicitly non-authoritative | OPEN |
| CI-R08 | Project workflows and branch states change independently | Refresh exact repository/branch/PR/workflow state before each adoption | OPEN |

## 10. Evidence and status reporting

Every CI report must distinguish:
- **Local validation:** executed by Local CI Engine on a named host.
- **GitHub-hosted CI:** executed by GitHub-hosted runner for exact workflow and SHA.
- **Self-hosted CI:** executed by a named, scoped self-hosted runner and recorded runner version.
- **Staging verification:** tested against the actual staging environment and release artifact.
- **Production verification:** only after separately approved production operation and post-deploy checks.

A green local result is not a GitHub check. A successful build is not a deployment. A merged PR is not a release. A deployed artifact is not Production-verified until the relevant smoke, health and monitoring evidence exists.

The portable handoff must include repository, branch, full SHA, workflow/run URL or local run ID, runner/OS, profile version, commands/tasks, status, timestamps, artifact hashes, blockers, known limitations and next action.

## 11. References

- [GitHub Self-hosted runners](https://docs.github.com/en/actions/hosting-your-own-runners/about-self-hosted-runners)
- [GitHub Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use)
- [GitHub Service containers](https://docs.github.com/en/actions/using-containerized-services/about-service-containers)
- [POL-19 — GitHub Usage and CI Budget Control](30-github-usage-and-ci-cost-control.md)
- [Branch Protection and Merge Policy](18-branch-protection-and-merge-policy.md)
- [Change Control and Evidence Policy](19-change-and-evidence-policy.md)
- [Risk Classification and Lifecycle Gates](23-risk-classification-and-lifecycle-gates.md)
- [DevOps & SRE Skill](../skills/devops-sre/SKILL.md)
- [Security Engineering Skill](../skills/security-engineering/SKILL.md)
- [Project Bootstrap Kit](../project-bootstrap/README.md)
