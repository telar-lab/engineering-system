# Task Lease Standard

**Standard ID:** DWS-002
**Version:** 1.0.0 (draft for owner review)
**Prepared:** 2026-12-23
**Implementation:** `scripts/task_lease.py`
**Tests:** `tests/test_task_lease.py`
**Parent standard:** [Dual Workstation Engineering Standard](31-dual-workstation-engineering-standard.md)

## 1. Problem

Two workstations (MSI WSL2 and Mac UTM) or two agents on one workstation may attempt the same shared task at the same time: editing the same branch, preparing the same release artifact, moving a shared task state, or taking over work after a crash. A lock that relies on a comment, a local file, a timestamp check or an external cloud service is either racy, non-auditable or violates the "no external compute" rule.

## 2. Design

Each task lease is stored on its own branch:

```text
refs/heads/task-leases/<task-key>
```

Every accepted state transition is an append-only commit containing a single file `lease.json`:

- **Claim:** create the ref only if it does not exist, or replace an expired/released ref, using `git push --force-with-lease=<ref>:<expected-parent>` (empty expected parent for creation).
- **Atomicity:** the Git server accepts only one compare-and-swap update for a given ref. Two independent processes racing on the same task produce one success and one conflict (exit code `10`). No external database, cloud lock or REST polling loop is involved.
- **Single writer:** only the holder of the current fencing token can heartbeat or release. A wrong token, stale token, released lease or expired lease is rejected before any push.
- **Fencing:** each claim generates a random 256-bit token with `secrets.token_hex(32)`. Only `SHA-256(token)` is stored in `lease.json`. The token is returned once in the claim JSON output and may optionally be written to a `0600` file with `--token-out`. The token is never written to Git or printed in logs by the script.
- **Heartbeat:** extends `expires_at` using the current holder's token, increments `revision`, and appends a new commit.
- **Expiry takeover:** when an active lease's `expires_at` is in the past, a new claimant may take over. `lease_generation` increments, `previous_holder` records the prior owner/agent/session/timestamps/revision/generation, and the old token becomes invalid for heartbeat/release.
- **Release:** marks `status: released`, records `released_at` and `release_reason`, increments `revision`, and appends a commit. After release, a new claim starts the next lease generation and the old token cannot release or heartbeat.
- **Audit:** `git log` on the lease ref is the full accepted transition history (claim/heartbeat/release). Rejected operations never create commits.
- **Rate-limit compatibility:** one operation performs only bounded Git protocol calls (`ls-remote`, `fetch`, `push`); no GitHub REST polling, no external API, no recursion. Network/auth failures are distinct from conflict (`exit 3` vs `exit 10`), so callers can retry transport errors without stealing a lease.

## 3. State schema

`lease.json` fields (`schema_version: 1`):

| Field | Meaning |
| --- | --- |
| `task_key` | Stable repository-scoped key matching `^[a-z0-9][a-z0-9._-]{1,100}$` (for example `otragh--issue-295`) |
| `repository` | `owner/name` target repository |
| `task_id` | Issue/PR/task identifier (for example `issue-295`) |
| `branch` | Intended work branch |
| `owner_device` | `msi-wsl` or `mac-utm` (or explicit operator-approved identifier) |
| `agent_id` | Agent/operator identity |
| `session_id` | Session/run identity |
| `status` | `active` or `released` |
| `started_at`, `last_heartbeat_at`, `expires_at` | UTC timestamps (`YYYY-MM-DDTHH:MM:SSZ`) |
| `ttl_seconds` | Lease duration, `1..86400` |
| `revision` | Increments on every accepted transition |
| `lease_generation` | Increments on every new claim/takeover |
| `claim_reason`, `release_reason` | Audit explanation |
| `previous_holder` | Public fields of prior holder when a claim reuses a ref |
| `token_hash` | SHA-256 digest of the fencing token (never exposed by status/list) |

Public `status` output strips `token_hash` and computes `expired` for active leases.

## 4. CLI usage

```bash
# Claim (the token is shown once; store it in an environment variable or 0600 file)
python3 scripts/task_lease.py claim \
  --remote https://github.com/telar-lab/engineering-system.git \
  --task-key engineering-system--dual-workstation-standard \
  --repository telar-lab/engineering-system \
  --task-id dual-workstation-standard \
  --branch feat/dual-workstation-engineering-standard-2026-12-23 \
  --owner-device msi-wsl \
  --agent-id opencode \
  --session-id "$SESSION_ID" \
  --ttl-seconds 1800 \
  --token-out "$HOME/.config/telar-task-lease/token"

# Use token for heartbeat/release via --token-file, or TASK_LEASE_TOKEN env var
python3 scripts/task_lease.py heartbeat --remote <url> --task-key <key> --ttl-seconds 1800 --token-file <file>
python3 scripts/task_lease.py release   --remote <url> --task-key <key> --reason "handoff complete" --token-file <file>

# Read-only inspection
python3 scripts/task_lease.py status --remote <url> --task-key <key>
python3 scripts/task_lease.py list   --remote <url>
```

Exit codes:

| Code | Meaning | Required caller behavior |
| --- | --- | --- |
| `0` | Accepted transition or successful read | Continue |
| `2` | Invalid input (bad key, missing token, invalid TTL) | Fix input; do not retry blindly |
| `3` | Git/transport failure | Retry with backoff; do not assume ownership changed |
| `10` | Conflict/fencing rejection (active lease, wrong token, expired, released, ref moved) | Do not write; re-read status and follow handoff |

## 5. Operating rules

1. Claim before editing shared task state; one task key per repository-scoped task.
2. Never commit the token, token file, environment variable or lease output containing the token.
3. Heartbeat at least every TTL/2 while working. If heartbeat fails with conflict, stop writing and re-read `status`.
4. On handoff, release the lease and include the last lease commit SHA in the handoff.
5. TTL must be short enough that a crashed workstation does not block the other host indefinitely (default 1800 seconds); a new claimant may take over only after `expires_at`.
6. A lease is coordination, not authorization. It does not grant merge, deployment, spending, credential, Production/Staging or destructive rights.
7. Do not delete lease refs to hide history; they are the audit trail. Cleanup/archival requires owner approval.

## 6. Verified local evidence (2026-12-23)

`tests/test_task_lease.py` runs against a local bare Git remote with independent processes and covers:

1. Two processes synchronized at a start barrier race for one task: exactly one gets exit `0` and one gets exit `10`; the accepted state matches the winner; `token_hash` is never exposed by `status`.
2. Wrong token heartbeat and release are rejected; valid heartbeat increments revision and TTL; release marks `released`; stale token cannot heartbeat/release after reacquire; a new claimant increments `lease_generation` and records `previous_holder`.
3. Expired lease takeover succeeds, sets `takeover-expired-lease`, and fences the previous holder's heartbeat and release.
4. Active lease rejects a second claim; invalid task keys are rejected; `list` reports lease refs.
5. The audit ref has five accepted commits in the lifecycle test (claim, heartbeat, release, reacquire, release) and no rejected operations.

Local test result on 2026-12-23: `Ran 4 tests ... OK` in the MSI WSL environment.

**Live GitHub remote smoke test (2026-12-23 09:38 UTC, PASS):** against `https://github.com/telar-lab/engineering-system.git` for `task-key=engineering-system--mission-smoke-2026-12-23` from MSI WSL2:

| Step | Result | Commit on `refs/heads/task-leases/engineering-system--mission-smoke-2026-12-23` | Revision |
| --- | --- | --- | --- |
| claim | exit 0, `new-claim`, active, TTL 600s | `8a38a526328ddf8270463aab49c814a3461439da` | 1 |
| heartbeat | exit 0, expiry extended | `59a782e1517105f6e26f57d4b579c4f82b413a96` | 2 |
| release | exit 0, `released` | `15e4dd8dea931f75e6237d87f754d964b643cf87` | 3 |

`status` showed the public state without `token_hash`; `list` reported the lease ref; `git ls-remote` showed the remote ref at `15e4dd8d...`. The temporary token file was deleted after release. This proves GitHub remote write compatibility for claim/heartbeat/release; two-process claim race atomicity is proved by the local bare-remote test.
