## qmcgaw/gluetun

Tags are semver with a `v` prefix, e.g. `v3.41.3` (`^v\d+\.\d+\.\d+$`).
`latest` is rebuilt daily from master and regresses often, so we pin releases.
`v3` and `v3.41` exist but only moves when a release is published.

Releases are irregular, with gaps of 4 to 11 months, and are mostly patch backports.
Release images are never rebuilt, so base image fixes only arrive with a new release.

The other containers in this stack use gluetun's network, so a broken gluetun takes all of them offline.

Policy: semver-medium-risk. Last checked 2026-12-22.

## ghcr.io/seerr-team/seerr

Tags are semver with a `v` prefix, e.g. `v3.5.2` (`^v\d+\.\d+\.\d+$`).
Releases come every one to three months.

Policy: semver-medium-risk. Last checked 2026-12-22.

## ghcr.io/flaresolverr/flaresolverr

Tags are semver with a `v` prefix, e.g. `v3.5.2` (`^v\d+\.\d+\.\d+$`).
`latest` points to the newest release. Releases are irregular, from weeks to six months apart.

Policy: semver-medium-risk. Last checked 2026-12-22.

## lscr.io/linuxserver/prowlarr

Tags are semver without a prefix, e.g. `3.1.0` (`^\d+\.\d+\.\d+$`).
Prowlarr's own version numbers have a fourth part, a build number, which the image tags leave out.
`latest` points to the newest stable release. `develop` and `nightly` are pre-releases.
LinuxServer often rebuilds the current version, which shows up as digest updates.

Policy: semver-medium-risk. Last checked 2026-12-22.

## lscr.io/linuxserver/sonarr

Tags are semver without a prefix, e.g. `4.0.20` (`^\d+\.\d+\.\d+$`).
`latest` points to the newest stable release.
LinuxServer often rebuilds the current version, which shows up as digest updates.
Stable has only had 4.0.x patches since early 2024. The old `5.14` tag is a 2021 build, not a newer version, even though the number is higher.

Policy: semver-medium-risk. Last checked 2026-12-22.

## lscr.io/linuxserver/radarr

Tags are semver without a prefix, e.g. `7.0.3` (`^\d+\.\d+\.\d+$`).
`latest` points to the newest stable release.
LinuxServer often rebuilds the current version, which shows up as digest updates.
Stable gets a new minor or major every one to two months. The old `5.14` tag is a 2020 build of version 0.2.

Policy: semver-medium-risk. Last checked 2026-12-22.
