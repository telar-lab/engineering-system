# Multi-Device Development and Runner Standard

- **Status:** PROPOSED — tracked by [Issue #38](https://github.com/telar-lab/engineering-system/issues/38); not yet approved or adopted.
- **Prepared:** 2026-12-18
- **Applies to:** Company engineering workstations and mobile companion access.
- **Policy alignment:** POL-11, POL-12, POL-18, POL-19; especially GHU-10 and GHU-11.

## 1. Objective and terminology

Provide a portable, repeatable company development environment so work can move between the MSI Windows workstation and MacBook without splitting projects or losing context.

- **Workstation parity** means both computers can independently work on every active company repository, using the repository's declared toolchain and reproducible setup instructions.
- **Shared source of truth** means GitHub is authoritative for source code, branches, commits, issues, pull requests, workflow definitions and release evidence; the Engineering System repository is authoritative for shared engineering standards; each project repository owns its project-specific technical records; Notion provides management navigation, decisions and handoff context.
- **Mobile companion** means a phone can review and coordinate work through supported GitHub, Notion and ChatGPT experiences. It is not claimed to be a full local build, database or self-hosted-runner workstation.
- **Runner parity** means the required CI jobs are executable on the relevant operating systems with verified dependencies. It does not mean every job must run on every runner or that operating systems are interchangeable.

The goal is capability parity, not byte-for-byte identical machines. OS-specific binaries, paths, secrets, caches and generated artifacts remain local.

## 2. Device roles

| Device | Intended capability | Identity / status |
|---|---|---|
| MSI CX61 — Windows 10 Enterprise x64 | Full development workstation for all active repositories; Windows-native validation; candidate Windows self-hosted runner only after security review | msi-cx61-windows; setup in progress |
| MacBook — macOS with Ubuntu VM/UTM where required | Full development workstation for all active repositories; Linux validation through Ubuntu where supported | mac-ubuntu-ci is a proposed runner label/identity only; actual host and runner state must be verified |
| Mobile phone | Review, planning, issue/PR/CI monitoring, documentation and assistant handoff | Companion access; not a full build host |

No project is assigned exclusively to one device. The same repository can be developed on either workstation.

## 3. Source-of-truth and synchronization model

1. Each workstation has its own local clone of each required repository.
2. GitHub is the shared source of truth for committed source and collaboration state; local folders are working copies, not synchronization authorities.
3. Before starting or resuming work, run git status --short --branch, inspect the current branch and uncommitted changes, then git fetch --all --prune.
4. Pull only when the working tree is clean and the current branch can be safely fast-forwarded. Prefer git pull --ff-only; if histories diverge, stop and inspect rather than resetting.
5. Never use git reset --hard, git clean -fdx, force-push, or destructive overwrite as a synchronization shortcut.
6. Commit and push coherent work to a named branch, then open/update a PR. Do not share one mutable working directory across machines.
7. Do not edit the same branch concurrently from both workstations. For parallel work, use separate branches and integrate through PRs.
8. Before switching devices, either commit and push, or deliberately preserve local work (including untracked files) and record exactly how it will be resumed. Do not assume uncommitted files exist on another device.
9. On the receiving workstation, fetch and inspect branch/status before checkout or merge. If local and remote state conflict, stop for reconciliation.
10. Record the active project, repository, branch, latest commit SHA, open PR/Issue, local-only work, tests run and next action in the project handoff record.

## 4. Portable repository/toolchain setup

- Inspect every repository's AGENTS.md, Project Profile, README, workflow files, version files, lockfiles and setup scripts before installing tools.
- Prefer repository-pinned versions (.nvmrc, .node-version, package.json engines, tool-version files, lockfiles) over global assumptions.
- Install JavaScript dependencies with the package manager and lockfile actually used by that repository (npm ci only when package-lock.json is authoritative; do not regenerate or replace lockfiles casually).
- Keep secrets in approved local secret storage or CI secret stores. Never copy secrets between devices through Git, Notion, chat, shell history or handoff reports.
- Keep .env* local and ignored unless a safe, explicitly documented example file is intended for version control.
- Do not synchronize node_modules, build outputs, caches, virtual environments, databases or OS-specific binaries through Git.
- Use .gitattributes and repository configuration to define line endings; do not make broad global Git configuration changes without a demonstrated need.
- Document Windows and POSIX command equivalents where scripts are genuinely cross-platform. A Git Bash installation alone does not prove that every Bash script, shell utility or deployment script is compatible with Windows.
- Do not install Docker, WSL, additional language runtimes or virtual machines until repository workflows and project profiles show a concrete need and the device can support them.

## 5. CI workflow portability

1. Inventory all workflows and classify each job by required OS, shell, runtime, services, filesystem assumptions, secrets and external dependencies.
2. Prefer OS-independent actions and scripts where practical; isolate OS-specific steps explicitly.
3. Use a Windows/Linux matrix only when the job is expected to pass on both platforms and the extra execution is justified by the CI budget.
4. A job that requires Bash/Linux services must target a verified Linux runner or be ported and tested; do not route it to Windows merely because Git Bash is installed.
5. Preserve every test, audit, security scan, quality gate and evidence requirement. Portability work must not weaken acceptance criteria.
6. Keep triggers narrow, concurrency controlled and timeouts bounded in accordance with POL-19.
7. Use explicit labels and OS constraints. Do not apply a generic shared label to different runner operating systems unless the workflow is deliberately OS-agnostic.
8. Record exact runner OS/version, tool versions, workflow run URL, commit SHA and job result as evidence.

## 6. Self-hosted runner security gate

No runner may be installed or registered until the requirements in POL-19 GHU-11 and this review are satisfied.

- Record explicit owner approval for the specific host and intended repositories. Issue #38 records the current owner request to prepare the MSI runner; it does not waive the security review.
- Review whether workflow code from pull requests, contributors or dependencies could execute untrusted commands on the host. Self-hosted runners are not safe for arbitrary untrusted PR workloads.
- Restrict runner-group and repository access to the minimum required repositories.
- Use a dedicated, non-administrator runner account where feasible; restrict local permissions and interactive access.
- Never store long-lived PATs or deployment secrets in runner configuration, workspace files or logs. Use the runner registration token only for registration and follow GitHub's supported lifecycle.
- Assess network egress, inbound exposure, firewall, remote access, patching, endpoint protection, disk encryption, backups and incident response.
- Define job cleanup and workspace isolation. Treat persistent workspaces and caches as potentially contaminated by prior jobs.
- Keep the machine off the runner pool when it is being used for unrelated personal or sensitive work if isolation cannot be guaranteed.
- Record runner name, OS, labels, group, repository access, service identity, installation version, update process, owner, review date and removal procedure.
- Do not add paid plans, paid runners or external services under this standard.

### Host-specific preconditions

**MSI Windows host**
- Verify current Windows 10 Enterprise 22H2 servicing and ESU status from authoritative system evidence before persistent runner exposure. The device's recorded build alone does not prove ESU enrollment.
- Confirm available disk/RAM and prevent runner workloads from destabilizing the workstation.
- Validate Windows-native jobs first. Do not assume Linux workflow compatibility.

**MacBook / Ubuntu VM**
- Verify the actual Mac model, macOS support state, Ubuntu release, VM resource allocation, patch state and whether a runner is already registered before making changes.
- Ensure the VM's runner identity and repository scope are distinct from the MSI runner.
- Do not assume that a runner or VM exists merely because UTM/Ubuntu was discussed.

## 7. Mobile continuity and handoff

Mobile access should support:
- reviewing Issues, PRs, diffs, Actions runs and release status;
- reading/updating Notion management records and project handoff notes;
- communicating next actions to ChatGPT or another authorized assistant;
- inspecting repository state and requesting changes through approved workflows.

Mobile access does not imply local execution of full builds, browser automation, database services or self-hosted runners. Any work performed from mobile must be recorded in the same GitHub/Notion source-of-truth chain.

## 8. Standard handoff record

Every device switch or assistant handoff for active development should include:

| Field | Required value |
|---|---|
| Project / repository | Exact project ID and owner/repo |
| Device | MSI / Mac / mobile |
| Branch and commit | Branch name and exact SHA |
| Git state | Clean / modified / untracked / ahead / behind |
| Issue / PR | Exact identifiers and URLs |
| Local-only changes | Paths and preservation method; never include secret values |
| Environment | OS, runtime and package-manager versions relevant to the task |
| Verification | Commands, outcomes and evidence links |
| Blockers | Dependency, permission, security or infrastructure blocker |
| Next action | One concrete next action and its owner |

## 9. Adoption and acceptance gates

This standard remains **PROPOSED** until reviewed and approved through the Engineering System change process.

- [ ] Inventory all four current company repositories on both workstations.
- [ ] Verify each local clone, remote, branch and working-tree state without destructive cleanup.
- [ ] Inventory all workflow files, scripts, runtime declarations and lockfiles.
- [ ] Establish repeatable workstation setup instructions and safe switching tests.
- [ ] Verify Windows 10 servicing/ESU status.
- [ ] Complete and record host-specific runner security review.
- [ ] Verify required workflow jobs on Windows and Ubuntu using exact commit SHAs.
- [ ] Register runners only after the above gates; verify unique identities, labels and repository restrictions.
- [ ] Update each project profile, control register, dependency register and handoff with actual evidence.
- [ ] Update the Notion rollout hub and append the event log after material milestones.

## 10. Current implementation snapshot — 2026-12-18

Verified on MSI:
- Windows 10 Enterprise 22H2 x64, build 19045.6456.
- MSI CX61 2PC, Intel Core i7-4710MQ, 8 GB RAM and a 1 TB HDD.
- Git 2.47.0.windows.2, Node.js 24.7.0, npm 11.5.1.
- GitHub CLI 2.108.0 executes from C:/Program Files/GitHub CLI/gh.exe; the current Git Bash session required a temporary PATH export.
- gh auth status showed the telar-lab account, HTTPS and an automatically refreshed expiring credential managed by gh.
- D: had approximately 106 GB free. D:/TelarOtaghLab did not exist at the last confirmed check.
- The four private repositories were visible through gh repo list telar-lab: engineering-system, otragh, hossein-mahdavi-services, sania-elevator-platform.

Not yet verified:
- The workspace and four clones have not been confirmed.
- The permanent PATH change has not been made.
- The repository workflow inventory and Windows compatibility are not yet assessed.
- Windows ESU status is unknown.
- The actual Mac/Ubuntu host configuration and runner registration state have not been reverified in this task.
- No MSI runner has been installed or registered.

## 11. Change history

- 2026-12-18: Initial proposal created under Issue #38 to formalize multi-device parity, safe Git synchronization, mobile companion scope, workflow portability and runner security gates.
