# Workstation Readiness and Private CI Checkpoint — 2026-12-19

## Purpose

Record the verified state of the existing Mac-hosted private GitHub Actions runner and prepare the next work session to complete the MSI Windows/WSL development workstation. Product implementation should continue in each project's dedicated conversation; this document is an infrastructure handoff, not a product-development gate.

## Mac private runner — verified

| Control | Observed state |
| --- | --- |
| Runner | `telar-private-ci-otragh` |
| Repository scope | `telar-lab/otragh` only |
| Runner ID | `21` |
| Version | `2.339.1` |
| Platform | Linux x64 |
| Labels | `self-hosted`, `Linux`, `X64`, `otragh` |
| GitHub state | `online`, `busy=false` |
| systemd | Enabled; service active/running |
| Listener | Connected to GitHub; `Listening for Jobs` |
| Prior smoke tests | Two `Verify private runner` jobs succeeded |

The existing runner is operational. Do not reinstall, re-register, or broaden its repository scope as part of routine setup.

### Runner security boundary

- Keep this runner repository-scoped to Otragh until a separate security review approves any change.
- Use only for trusted, controlled validation jobs.
- Never route fork/untrusted PR code, secrets-bearing jobs, deployments, migrations, or Production operations to it.
- Keep deployment and Production workflows on their separately controlled execution path.
- A short successful smoke test proves connectivity and basic job execution, not long-term host stability. Continue monitoring the previously observed host/runtime anomaly separately.

## GitHub Actions — open diagnostic

Two recent `Frontend CI and cPanel release` runs on Otragh `main` were reported as failed on 2026-12-18. The failed-step logs have not yet been retrieved in this checkpoint, so root cause is unknown.

Next:
1. Retrieve the latest failed run's failed-step logs.
2. Determine whether failure happened before job steps (runner allocation/startup) or inside a workflow step.
3. Make only a scoped correction supported by evidence.
4. Re-run a validation-only workflow and record exact run ID, head SHA, jobs, steps, and conclusion.

Do not run cPanel publish/deploy, Production promotion, destructive migrations, or production mutations while diagnosing CI. The private runner smoke test is verified; the complete Otragh workflow matrix and other repositories are not yet certified complete.

## MSI Windows / WSL — current evidence

Previously observed:
- Windows 10 Enterprise 22H2; WSL2 installed.
- WSL package upgraded to 3.0.5.
- Ubuntu is installed as the default WSL2 distribution; its `ext4.vhdx` exists.
- Ubuntu provisioning reached the prompt to create a default Unix user. Intended username: `ciadmin`.
- Provisioning completion and the resulting Linux identity have not yet been confirmed with `whoami` and `id`.
- Windows-side Git, Node.js/npm, and GitHub CLI are installed.
- Windows GitHub CLI had an authenticated `telar-lab` HTTPS session. WSL authentication is independent and must be checked separately.
- MSI hardware has 8 GB RAM; avoid installing heavy services such as Docker/MySQL without a demonstrated project requirement.

No password, token, private key, credential file, or secret value belongs in this report.

## Next-session execution checklist — MSI

### 1. Confirm WSL provisioning

Run inside Ubuntu:

```bash
whoami
id
uname -a
cat /etc/os-release
df -h /
free -h
nproc
```

Expected username: `ciadmin`. If provisioning is still incomplete, finish the existing Ubuntu setup; do not reinstall or unregister the distribution.

### 2. Establish Linux-side Git and GitHub access

- Inspect `git --version`, `git config --show-origin --list` (redact any credential-bearing values before sharing output).
- Set the correct Git author identity if missing.
- Verify GitHub CLI exists in WSL and authenticate independently.
- Verify GitHub access from WSL using the chosen SSH or HTTPS method.
- Never paste tokens, passwords, private keys, or credential contents into chat.

### 3. Establish a safe Linux workspace

- Use `~/workspace` for active repositories.
- Keep active Git worktrees on the Linux filesystem rather than Windows-mounted `/mnt/c` or `/mnt/d`.
- Do not let Windows and WSL mutate the same checkout simultaneously.
- Before any fetch/pull/checkout/merge, inspect current branch, remotes, dirty state, and ahead/behind status. Preserve existing work.

### 4. Install project-specific toolchains from evidence

Inventory repository manifests and lockfiles first. Then install only the required tools and compatible versions, for example Node.js, PHP/Composer, Python, and database clients as the manifests demand. Do not install MySQL Server, Docker, or unrelated global tooling speculatively.

### 5. Verify development capability

For each intended repository:
- Confirm dependency installation is consistent with its lockfile.
- Run safe version checks, lint/typecheck, unit tests, and build commands where supported.
- Record actual pass/fail/not-run results and exact versions.
- Do not run deployment, publishing, Production promotion, destructive migrations, or real database mutations.

### 6. Preserve parity between devices

MacBook and MSI must both remain full development workstations. Do not reserve an exclusive class of development work for either device. The Mac VM runner is an execution resource for controlled CI, not a replacement for local development on either machine.

## Definition of done

- [ ] Existing Ubuntu WSL provisioning confirmed; expected `ciadmin` user verified.
- [ ] Git and GitHub CLI verified independently inside WSL.
- [ ] GitHub authentication/access verified without exposing credentials.
- [ ] SSH or HTTPS Git transport tested from WSL.
- [ ] Linux-native workspace established.
- [ ] Repository manifests/lockfiles inventoried before toolchain installation.
- [ ] Required runtimes/toolchains installed with versions recorded.
- [ ] Safe local quality commands executed and evidence recorded per repository.
- [ ] No credential leakage, repository data loss, or unintended deployment/Production action.
- [ ] Final MSI setup and troubleshooting notes synchronized to Notion and the relevant repository documentation.

## Closeout decision

The existing Mac private Otragh runner is online and does not require reinstallation. The remaining work is to diagnose the failed Frontend workflow from its logs and complete the MSI WSL workstation checklist. Product development can proceed now in the dedicated project chats; this infrastructure work should not block it.
