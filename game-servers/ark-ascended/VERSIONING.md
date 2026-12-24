## sknnr/ark-ascended-server

Tags are semver with a `v` prefix, e.g. `v1.5.2` (`^v\d+\.\d+\.\d+$`). Tags before 1.3.0 had no prefix.
`latest` is the newest release.
The image only contains the startup scripts and Proton. SteamCMD updates the game itself on every container start.

There has been no release since August 2024, so Renovate is unlikely to find updates.
If a game patch breaks the server, a fixed image may never come.

Policy: semver-low-risk. Last checked 2026-12-22.
