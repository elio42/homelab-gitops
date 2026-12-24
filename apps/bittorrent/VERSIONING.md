## qmcgaw/gluetun

Tags are semver with a `v` prefix, e.g. `v3.41.3` (`^v\d+\.\d+\.\d+$`).
`latest` is built daily from the development branch and regresses often, so we pin releases.
`v3` and `v3.41` also exist and point to the newest release within that version.

Releases are irregular, with gaps of 4 to 11 months, and are mostly patch backports.
Release images are never rebuilt, so base image fixes only arrive with a new release.
Transmission runs inside gluetun's network, so a broken gluetun stops all torrents.

Policy: semver-medium-risk. Last checked 2026-12-22.

## lscr.io/linuxserver/transmission

Tags are plain semver, e.g. `4.1.5` (`^\d+\.\d+\.\d+$`), and `latest` points to the newest of them.
LinuxServer rebuilds the current version every week, so digest updates arrive regularly.
LinuxServer also publishes the same image under specific tags, e.g. `4.1.5-r0-ls374` and `amd64-4.1.5`.
Renovate ignores them because their format differs from the pinned tag.

Policy: semver-low-risk. Last checked 2026-12-22.
