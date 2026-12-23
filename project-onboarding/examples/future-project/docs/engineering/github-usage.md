# GitHub Usage and CI Record — Future Project Fixture

- Repository: `telar-lab/future-project`
- Runner model: private repository-scoped self-hosted runners on company hardware only.
- Shared labels: `self-hosted`, `linux-ci`, `future-project`.
- Device labels such as `msi` or `mac` are informational runner labels and are forbidden in shared workflow `runs-on` lists.
- Hosted labels such as `ubuntu-latest`, `ubuntu-24.04`, `windows-*` and `macos-*` are forbidden.
- If no self-hosted runner is online, jobs queue; there is no hosted fallback.
- Secret-bearing, release and deployment jobs are restricted to trusted refs and are never triggered by `pull_request`.
- Documentation-only changes skip application, heavy and browser workflows.
