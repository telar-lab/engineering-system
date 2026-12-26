# New Repository Bootstrap Standard

**Version:** 1.0.0
**Prepared:** 2026-12-26
**Status:** Approved as engineering standard for bootstrap preparation; dedicated runners remain disabled under [GHU-11](30-github-usage-and-ci-cost-control.md) until a future versioned owner-approved policy activates them.
**Companion evidence:** [2026-12-26 dual-workstation hardening report](operations/2026-12-26-dual-workstation-hardening-and-runner-readiness.md).

## 1. Purpose

Define a repeatable, non-destructive bootstrap for every new company repository so infrastructure, CI, documentation and handoff are ready on day one without leaking registration tokens or violating the current GitHub-hosted-only CI policy.

## 2. Non-negotiable rules

1. All project CI workflows MUST use standard GitHub-hosted runners (`ubuntu-24.04` or `ubuntu-latest`) under current GHU-11. Do not add self-hosted/custom labels or route Fork PR code to private runners.
2. Prepare two repository-scoped dedicated runner registrations for future activation: `telar-mac-<repo>` (labels `self-hosted,linux,x64,telar-mac,<repo>`) and `telar-msi-<repo>` (labels `self-hosted,linux,x64,telar-msi,<repo>`). GitHub canonically displays `Linux`/`X64`; keep one runner per repository and never share labels across repositories.
3. Dedicated runner services MUST be installed `disabled` and `inactive` (and GitHub status offline) until a versioned owner-approved policy explicitly activates them. Keep activation/deactivation scripts and runbooks ready.
4. Never create a runner for a repository that does not exist. Always check `gh repo view <owner>/<repo>` first.
5. Never print, commit, log, or store registration tokens. Obtain a fresh token directly into a mode-600 temporary file, use it immediately with `config.sh`, and delete it via `trap`.
6. Protect credentials: runner directory mode 700; `.runner`, `.credentials`, `.credentials_rsaparams` mode 600; parent runner root 700.
7. Preserve history: append dated addenda to existing docs; do not rewrite or delete historical evidence. No secrets or private keys in docs.

## 3. Bootstrap checklist for a new repository

### 3.1 Repository and governance baseline

- Create repository under `telar-lab` (or approved owner) with README, AGENTS.md, project profile, control register, dependency register, event log, repository-register row and `docs/handoff/current.md` (examples in `bootstrap/new-repo/`).
- Apply the base documentation workflow from `bootstrap/new-repo/.github/workflows/docs-quality.yml.example` (GitHub-hosted `ubuntu-24.04`, `permissions: contents: read`, concurrency, timeout, docs validator only; add application lint/typecheck/test/build/security workflows later as project code appears).
- Ensure branch/PR/manual review policy is recorded; no merge or production deployment is authorized by bootstrap.

### 3.2 Dedicated runner registration (disabled)

Run from a host with `gh` admin access and the actions-runner tarball. Dry-run first; apply only with explicit permission to register:

```bash
bootstrap/new-repo/provision-runner.sh.example \
  --repo telar-lab/<repo> --role telar-mac --runner-tar /path/actions-runner-linux-x64.tar.gz
# Dry-run prints intended name/labels and exits. Add --apply only after approval.
```

- Expected names: `telar-mac-<repo>`, `telar-msi-<repo>`.
- Expected labels: `telar-mac,linux,x64,<repo>` or `telar-msi,linux,x64,<repo>` (API displays self-hosted + Linux + X64 + custom labels).
- Configure host-specific systemd unit (Mac-Ubuntu VM or MSI WSL2) as `disabled`/`inactive` with `Restart=always`, `RestartSec=10`; verify `check-runner.sh` reports `EXPECTED_DISABLED_OR_DOWN`.
- Do not start the service or dispatch a smoke job while GHU-11 applies.

### 3.3 Startup, health, recovery and shutdown

- **Mac-Ubuntu VM runners:** user systemd units under `~/.config/systemd/user/actions.runner.telar-lab-<repo>.telar-mac-<repo>.service`; linger enabled; health via `check-runner.sh telar-mac-<repo>`; activation/deactivation via `activate-runner.sh`/`deactivate-runner.sh`; shutdown only when no job is active.
- **MSI WSL2 runners:** systemd unit inside WSL2 (template `bootstrap/new-repo/runner-unit.service.example`), Windows Task Scheduler task documented and left disabled until approval; recovery: verify single `Runner.Listener`, `Restart=always`, restart policy and WSL distro health; rollback: disable unit/task, verify offline; never delete VHDX/runner registration without backup and approval.
- **Recovery:** if a runner crashes, stop/disable first; inspect journal/log; never create a duplicate listener; re-register only with fresh ephemeral token if credentials are lost.
- **Health evidence:** record `systemctl is-enabled/is-active`, listener count, GitHub API status/labels, directory/file modes and last diagnostic timestamp in the repository handoff/event log.

### 3.4 Docs and handoff

- Populate `docs/handoff/current.md` with current state, owner, environment, services, ports (no secrets), test evidence, known limitations and next safe actions.
- Append an event row to `docs/21-engineering-event-log.md` and update `docs/20-repository-register.md` via PR.
- Store CI policy adoption in project control register; do not claim activation before evidence exists.

## 4. Templates

- [Bootstrap examples index](../bootstrap/new-repo/README.md)
- [Base docs workflow example](../bootstrap/new-repo/.github/workflows/docs-quality.yml.example)
- [Runner provision script template](../bootstrap/new-repo/provision-runner.sh.example)
- [Runner health check template](../bootstrap/new-repo/check-runner.sh.example)
- [Systemd unit template](../bootstrap/new-repo/runner-unit.service.example)
- [Handoff template](../bootstrap/new-repo/handoff-current.md.example)
- [Event log entry template](../bootstrap/new-repo/event-log-entry.md.example)

## 5. Validation before merge

- Run `python3 scripts/validate_docs.py` (or the project validator) locally and via GitHub-hosted Docs Quality workflow.
- Verify templates contain no real tokens, hostnames requiring secrets, or private keys.
- Verify `gh repo view` guard blocks nonexistent repositories and token handling uses a mode-600 temp file with `trap` cleanup.
