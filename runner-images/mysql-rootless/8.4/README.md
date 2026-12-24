# Rootless MySQL runner image (experimental)

**Status:** Experimental host-local CI support; not an approved company-wide capability.
**Target:** Linux amd64, MySQL 8.4.13.
**Dockerfile:** `Dockerfile`
**Source SHA-256 (verified on 2026-12-24):** `ab1b4b028426cae54a04697dde225505ffee7b981d9c717197060ac51304c759`

## Why this image exists

The official MySQL 8.4 image's `mysqld` executable is installed at a path that, on the current Ubuntu 26.04 UTM host, triggers an AppArmor path-profile interaction with rootless `runc`. The host's AppArmor policy must not be weakened to work around this. This image copies the same MySQL server binary to an alternate path and provides a small `mysqld` wrapper that supplies the original installation paths. The official image entrypoint and initialization flow remain in place.

This is a narrowly scoped compatibility workaround. It does not disable AppArmor globally, alter the host MySQL service, grant the runner access to the rootful Docker socket, or add the runner to the `docker` group.

## Pinned inputs and observed build

- Base reference: `public.ecr.aws/docker/library/mysql:8.4@sha256:40cbe63f35f4ebcf8261d4bf3eceabce8a7d0043fef38b36315206a0c91a60ea`
- Observed base image ID: `sha256:40cbe63f35f4ebcf8261d4bf3eceabce8a7d0043fef38b36315206a0c91a60ea`
- Observed server version: `8.4.13`
- Observed local image tag: `telar/mysql-rootless:8.4.13-test1`
- Observed image ID / local RepoDigest: `sha256:4bb61ff7682c9b6a86010bc2a724ddf13ae50dfa8a3d9ae54c9fa71301bf336c`
- Architecture / OS: `amd64 / linux`
- Entrypoint / command: `docker-entrypoint.sh / mysqld`
- Build source checksum: recorded above.

The output image ID is evidence from one build, not a promise that a later rebuild will have the same ID. The base image digest is the pinned reproducibility input.

## Build on the intended rootless daemon

Run as the runner account (or through an explicitly configured rootless Docker client):

```bash
export XDG_RUNTIME_DIR=/run/user/1001
export DOCKER_HOST=unix:///run/user/1001/docker.sock
docker build --pull=false -t telar/mysql-rootless:8.4.13-test1 .
```

The pinned base image must already be present or be pulled from its pinned digest. Do not switch to the rootful daemon as a fallback.

## Runtime constraints and smoke-test evidence

The image was manually validated on the Mac/UTM Ubuntu host using the runner's rootless daemon:

- MySQL 8.4.13 initialized and became healthy.
- First full initialization took approximately 215 seconds in the tmpfs validation; a separate wrapper test took longer. CI health checks must allow for slow cold initialization (use a generous health start period, at least 10 minutes, and an overall job timeout that accommodates it).
- SQL returned `8.4.13`, `root@%`, and `2` for the version/user/arithmetic smoke query.
- TCP access through a loopback-only host mapping succeeded.
- `/var/lib/mysql` on tmpfs was verified with `--tmpfs /var/lib/mysql:rw,size=1500m`; Docker reported no named/anonymous volume mounts.
- Stop, start, health recovery, SQL after restart, clean stop, and removal all passed.
- A previous run used host port `13308`; the tmpfs validation used `13309`. These are test ports only. Do not assume either is free for a future job.

These were manual host tests, **not** a successful GitHub Actions workflow. They do not prove runner routing, workflow parity, queue behavior, parallel-job isolation, or company-wide support.

## Required safeguards before workflow adoption

1. Keep this capability experimental until a trusted, repository-scoped GitHub Actions job executes on the Mac/UTM runner and records exact run/job/runner evidence.
2. Keep the runner connected only to `unix:///run/user/1001/docker.sock`; never grant `github-runner` membership in the `docker` group and never use `/var/run/docker.sock`.
3. Use a unique container name, unique loopback host port, isolated tmpfs datadir, and explicit cleanup guarded by container identity/state. Do not use shared host MySQL port 3306.
4. Use a health check with a cold-start grace period of at least 10 minutes; do not treat an early `unhealthy` result as proof of initialization failure without checking logs and process state.
5. Keep MySQL test data ephemeral. Do not mount production, host, or persistent application data into this container.
6. Keep secrets out of logs, command output, artifacts, and issue comments. Use short-lived test-only credentials.
7. Do not change host AppArmor policy, disable AppArmor, modify rootful Docker, or stop/reconfigure host MySQL to make this image work.
8. Do not update project capability manifests or route existing workflows to this runner until the real GitHub Actions job passes and the owner-approved gates in Otragh Issue #286 are satisfied.

## Current decision

**Manual rootless MySQL capability: PASS. GitHub Actions execution parity: NOT VERIFIED. Production/staging use: NOT APPROVED.**
