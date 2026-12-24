## ghcr.io/open-webui/open-webui

Tags are semver with a `v` prefix, e.g. `v0.14.0` (`^v\d+\.\d+\.\d+$`). The same images are also tagged without the `v`.
`latest` and `main` are built from the main branch, we pin releases.

A new minor comes about every six weeks, followed by several patches, often same-day hotfixes.
The project is still on 0.x, and even patch releases can migrate the database.
Downgrades are not supported, so rolling back means restoring a backup.

Policy: semver-medium-risk. Last checked 2026-12-22.
