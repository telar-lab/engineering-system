# Controlled Self-hosted GitHub Actions Runner Security Baseline

**Version:** 1.0.0  
**Status:** APPROVED — EFFECTIVE 2026-12-18  
**Policy:** POL-19 / GHU-13  
**Scope:** Company repositories using GitHub Actions  
**Initial approved implementation:** Otragh-only limited pilot, `telar-lab/otragh`

## 1. Purpose

This addendum defines minimum security and operational controls for any approved private self-hosted GitHub Actions runner. A self-hosted runner executes repository workflow code on infrastructure controlled by the company; it therefore creates a trust boundary beyond the GitHub-hosted runner environment.

This standard does not authorize a shared runner, production deployment, secret exposure, paid services, account changes, or use by other repositories.

## 2. GHU-13 — Mandatory controls

1. **Explicit approval and review:** No self-hosted runner may be installed, registered, expanded, or attached to another repository without recorded Company Owner approval and a documented security/capacity review.
2. **Repository isolation:** Default to repository-level registration for one private repository. Do not register an organization-wide runner or share a runner across repositories unless a separate architecture and threat review explicitly approves it.
3. **Trusted code only:** Never execute code from public forks, untrusted contributors, unreviewed external pull requests, or untrusted workflow inputs on a self-hosted runner. Use GitHub-hosted runners for untrusted PR validation.
4. **Dedicated OS identity:** Run the service as a dedicated non-login/non-admin operating-system account with no sudo and no membership in privileged groups. Do not run it as the interactive administrator.
5. **Least privilege:** Set workflow permissions to the minimum required (normally `contents: read`). Do not expose secrets to smoke tests or untrusted jobs. Secrets and deployment credentials require a separate workflow-specific review and approval.
6. **Action integrity:** Pin third-party Actions to immutable full commit SHAs; include the corresponding release tag as a comment for readability.
7. **Resource controls:** Every job must set `timeout-minutes`; use concurrency limits appropriate to host capacity; monitor CPU, RAM, disk, swap and queue behavior. Keep the runner work directory disposable.
8. **Host security:** Keep the VM patched, restrict administrative access, preserve a recovery console/path, and do not co-host unrelated services or persistent business data on the runner.
9. **Operational evidence:** Record runner identity, repository scope, labels, service unit, host resources, smoke-test run IDs, incidents and unresolved reliability risks in the project repository and central event log.
10. **Deployment boundary:** A successful smoke test does not authorize deployment or prove production readiness. Do not route production deployment, destructive migration, data restore, payment, SMS or other sensitive jobs to a pilot runner without a separate readiness review and exact approval.
11. **Incident handling:** If a runner or host becomes stuck, preserve service/kernel logs and inspect process state before repeated restarts or signals. A process in uninterruptible kernel sleep may not respond to signals; use a controlled recovery plan and verify the host before resuming CI.
12. **Expansion gate:** Do not expand use until repeated smoke runs, idle resource behavior, clock progression, patch/reboot recovery and host stability are evidenced over a reasonable observation period.

## 3. Initial Otragh pilot — approved scope and current status

The following scoped implementation is recorded as the initial exception under GHU-11 and the first application of GHU-13:

| Item | Recorded state |
| --- | --- |
| Repository | `telar-lab/otragh` only |
| VM | `telar-private-ci`, Ubuntu 26.04.1 LTS, QEMU/UTM |
| Runner | `telar-private-ci-otragh`, version 2.339.1 |
| Labels | `self-hosted`, `Linux`, `X64`, `otragh` |
| OS account | `github-runner`, no sudo |
| systemd | `actions.runner.telar-lab-otragh.telar-private-ci-otragh.service` |
| Smoke evidence | Otragh PR #284 merged; run #50325234143 attempt 2 SUCCESS |
| Project runbook | `otragh/docs/operations/SELF_HOSTED_CI_RUNNER_FA.md` (PR #285 at time of record) |
| Limitation | Limited CI pilot only; no production deployment or secret-bearing job |

The first smoke attempt hung in kernel RCU synchronization after TSC calibration failures; the VM was rebooted and the second attempt passed. The kernel reported TSC unstable and the active clocksource is `acpi_pm`. Root cause and sustained VM stability remain unverified. Therefore, the current Otragh runner is not approved for production deployment, critical release gates, secret-bearing workflows, or use by other repositories.

## 4. Review and expiry

- Review this addendum at the next POL-19 quarterly review and immediately after a runner incident, material host/kernel change, repository scope change, or change in GitHub plan.
- The initial Otragh pilot remains limited until its outstanding reliability checks pass and are recorded.
- Any additional repository, label, workflow class, secret access, deployment use, or increase in concurrency requires a new documented review and approval.
- The approval recorded here is limited to the initial Otragh pilot and these minimum guardrails; it is not blanket approval for future runners.
