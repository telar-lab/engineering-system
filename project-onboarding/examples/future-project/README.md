# Future Project — Onboarding Compatibility Fixture

This directory is a structural example of how a future Telar Otragh Lab project is onboarded to the Dual Workstation Engineering Standard. It is a fixture for automated compatibility tests; it is not an application scaffold and does not authorize deployment, secrets, spending or Production actions.

The manifest in `docs/engineering/capability-manifest.json` declares capability-based self-hosted jobs. The workflow in `.github/workflows/docs-quality.yml` routes only with shared capability labels (`self-hosted`, `linux-ci`, `future-project`) and never names a device or a hosted runner.

See `docs/project-profile.md`, `docs/engineering/github-usage.md`, `docs/engineering/control-register.md` and `docs/handoff/current.md`.
