## matrixdotorg/synapse

Tags are semver with a `v` prefix, e.g. `v1.167.1` (`^v\d+\.\d+\.\d+$`).
`latest` follows the newest release but is pushed separately, so its digest differs.
The same images are published as `ghcr.io/element-hq/synapse`.

A minor comes out about every two weeks, and security fixes often ship as patch releases in between.
Minors sometimes remove config options or raise the minimum Postgres version, so check the upgrade notes if Synapse fails to start.

Policy: semver-low-risk. Last checked 2026-12-22.
