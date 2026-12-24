## ghcr.io/home-assistant/home-assistant

Tags are date versions `year.month.patch`, e.g. `2026.12.3` (`^\d{4}\.\d{1,2}\.\d+$`).
`latest` and `stable` point to the newest release, and `2026.12` to the newest patch of that month.

A new version comes out on the first Wednesday of each month, followed by several patches.
Breaking changes are announced in the release notes, but there is no written rule that patches are free of them.
Security fixes often arrive in patch releases.

Policy: date-high-risk. Last checked 2026-12-22.

## ghcr.io/esphome/esphome

Tags are date versions `year.month.patch`, e.g. `2026.12.2` (`^\d{4}\.\d{1,2}\.\d+$`).
`latest` and `stable` point to the newest release.
ESPHome switched to date versions after `1.20.4`. The old `1.x` tags still exist, but they are older releases.

A new version comes out mid-month, followed by a few patches. Breaking config changes are common, but a bad version only affects compiling and flashing. Devices that are already flashed keep running.

Policy: date-low-risk. Last checked 2026-12-22.
