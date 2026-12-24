## ghcr.io/elio42/homelab-backup

Our own image, tagged with semver without a `v`, e.g. `1.0.0` (`^\d+\.\d+\.\d+$`).
There is no `latest`. Each build also gets a `sha-<commit>` tag.
A release only happens when a `backup-v*` git tag is pushed or the build workflow is run by hand.
Script or Alpine changes don't reach the server until then.

The package is private, so Renovate can't read it yet and the pin has no digest.

Policy: semver-high-risk. Last checked 2026-12-22.

## alpine

Base of the backup image (`image/Dockerfile`). Tags are semver without a `v`, e.g. `3.25.1` (`^\d+\.\d+\.\d+$`).
`3.25`, `3` and `latest` move with each release, so we pin the full version.
Merging an update changes nothing until a new backup image is released.

Policy: semver-high-risk. Last checked 2026-12-22.
