## robtme/satisfactory-server

Tags are semver with a `v` prefix, e.g. `v1.10.0` (`^v\d+\.\d+\.\d+$`). The image was renamed from `wolveix/`.
`latest`, `v1` and `v1.10` move only on releases. `dev` is built from main.
Releases are irregular, mostly patches, with gaps of up to a year.

The image is only a wrapper. SteamCMD updates the game on every container start,
so the image tag says nothing about the game version.

Policy: semver-low-risk. Last checked 2026-12-22.
